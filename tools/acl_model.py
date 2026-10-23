"""Small, strict IPv4 extended-ACL model for this lab's regression cases.

Supports ip/tcp/udp/icmp, any/host/wildcard addresses and eq service ports.
Unsupported syntax raises ValueError; this is not an IOS/network simulator.
"""
from dataclasses import dataclass
from ipaddress import IPv4Address

PORTS = {"www": 80, "domain": 53, "bootps": 67, "bootpc": 68, "snmp": 161}


@dataclass(frozen=True)
class Packet:
    source: str
    destination: str
    protocol: str = "tcp"
    source_port: int = 45000
    destination_port: int = 443

    def __post_init__(self):
        IPv4Address(self.source)
        IPv4Address(self.destination)
        if self.protocol not in ("tcp", "udp", "icmp"):
            raise ValueError("Unsupported packet protocol")
        if not all(0 <= p <= 65535 for p in (self.source_port, self.destination_port)):
            raise ValueError("Invalid port")


def blocks(lines: list[str], prefix: str) -> dict[str, list[str]]:
    result, current = {}, None
    for line in lines:
        text = line.strip()
        if line.startswith(prefix):
            current = line[len(prefix):].strip()
            if current in result:
                raise ValueError("Duplicate configuration block")
            result[current] = []
        elif line and not line[0].isspace():
            current = None
        elif current is not None and text:
            result[current].append(text)
    return result


def address(tokens: list[str], offset: int):
    if offset >= len(tokens):
        raise ValueError("Missing ACL address")
    if tokens[offset] == "any":
        return (0, 0xffffffff), offset+1
    if tokens[offset] == "host":
        if offset+1 >= len(tokens):
            raise ValueError("Missing ACL host")
        return (int(IPv4Address(tokens[offset+1])), 0), offset+2
    if offset+1 >= len(tokens):
        raise ValueError("Missing ACL wildcard")
    return (int(IPv4Address(tokens[offset])), int(IPv4Address(tokens[offset+1]))), offset+2


def port(tokens: list[str], offset: int):
    if offset < len(tokens) and tokens[offset] == "eq":
        if offset+1 >= len(tokens):
            raise ValueError("Missing eq port")
        text = tokens[offset+1]
        value = PORTS.get(text)
        if value is None:
            value = int(text)
        if not 0 <= value <= 65535:
            raise ValueError("Invalid ACL port")
        return value, offset+2
    return None, offset


def compile_rule(line: str):
    t = line.split()
    if t and t[0].isdigit():
        t = t[1:]
    if t and t[0] == "remark":
        return None
    if len(t) < 4 or t[0] not in ("permit", "deny") or t[1] not in ("ip", "tcp", "udp", "icmp"):
        raise ValueError("Unsupported ACL syntax")
    src, i = address(t, 2)
    sport, i = port(t, i)
    dst, i = address(t, i)
    dport, i = port(t, i)
    if i != len(t) or (t[1] in ("ip", "icmp") and (sport is not None or dport is not None)):
        raise ValueError("Unsupported ACL options")
    return t[0], t[1], src, sport, dst, dport


def evaluate(lines: list[str], packet: Packet) -> str:
    # Compile every rule first so unsupported later syntax cannot be hidden by a match.
    rules = [compile_rule(line) for line in lines]
    for rule in rules:
        if rule is None:
            continue
        action, proto, src, sport, dst, dport = rule
        match_address = lambda value, pair: (int(IPv4Address(value)) & ~pair[1]) == (pair[0] & ~pair[1])
        if (proto in ("ip", packet.protocol)
                and match_address(packet.source, src) and match_address(packet.destination, dst)
                and (sport is None or sport == packet.source_port)
                and (dport is None or dport == packet.destination_port)):
            return action
    return "deny"


def ingress(lines: list[str], interface: str, packet: Packet) -> str:
    interfaces = blocks(lines, "interface ")
    if interface not in interfaces:
        raise ValueError("Unknown ingress interface")
    bindings = [x.split()[2] for x in interfaces[interface]
                if x.startswith("ip access-group ") and x.endswith(" in")]
    if not bindings:
        return "permit"  # No ingress ACL: no ACL-layer filtering, not proof of reachability.
    if len(bindings) != 1:
        raise ValueError("Ambiguous ingress binding")
    acls = blocks(lines, "ip access-list extended ")
    if bindings[0] not in acls:
        raise ValueError("Undefined ACL; model refuses to infer IOS behavior")
    return evaluate(acls[bindings[0]], packet)
