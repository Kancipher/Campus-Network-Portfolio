"""Reproduce static findings from sanitized saved-configuration evidence."""
import argparse
import ipaddress as ip
import json
from pathlib import Path

from acl_model import Packet, blocks, ingress

ROOT = Path(__file__).resolve().parents[1]


def audit(snapshot: dict) -> list[dict]:
    results = []
    devices = {d["id"]: d for d in snapshot["devices"]}

    def add(code, device, detail):
        results.append({"code": code, "device": device["name"], "detail": detail})

    for d in devices.values():
        lines = d.get("running", [])
        interfaces = blocks(lines, "interface ")
        if "running" in d and not d["running_equals_startup"]:
            add("SAVE_DRIFT", d, "Saved running and startup configurations differ")
        for intf, config in interfaces.items():
            if intf == "GigabitEthernet0/0.90":
                address = next((x.split()[2] for x in config if x.startswith("ip address ")), None)
                if address:
                    source = str(ip.IPv4Address(address)+19)
                    p = Packet(source, "10.20.200.10")
                    try:
                        decision = ingress(lines, intf, p)
                    except ValueError:
                        decision = "unsupported"
                        add("ACL_MODEL_UNSUPPORTED", d, f"{intf}: missing definition or unsupported ACL syntax; inspect manually")
                    if decision == "permit":
                        add("GUEST_INTERNAL_HTTPS", d, f"{intf}: ingress ACL layer permits guest HTTPS to management")
                    if not any(x.startswith("ip access-group ") and x.endswith(" in") for x in config):
                        add("GUEST_UNBOUND", d, f"{intf}: no IPv4 ingress ACL attached")
        for wlan in d.get("wlans", []):
            if wlan["ENABLED"] == "true" and wlan["VLAN"] in ("0", "200"):
                add("WLAN_ZONE", d, f"WLAN {wlan['SSID']} uses VLAN {wlan['VLAN']}; inspect untagged/management placement")
        for p in d.get("ipv4_ports", []):
            if p["IP"].startswith("169.254."):
                add("LINK_LOCAL", d, f"Saved IPv4 address {p['IP']} is link-local; DHCP success not established")
        for pool in d.get("dhcp_pools", []):
            if d.get("dhcp_enabled") != "1":
                continue
            network = ip.IPv4Network((pool["NETWORK"], pool["MASK"]), strict=False)
            start, end = ip.IPv4Address(pool["START_IP"]), ip.IPv4Address(pool["END_IP"])
            if start not in network or end not in network or start > end or start == network.network_address:
                add("DHCP_RANGE", d, f"Pool {pool['NAME']} has an invalid host range for {network}")
            for peer in devices.values():
                static = [p["IP"] for p in peer.get("ipv4_ports", []) if p["IP"]]
                if peer.get("management_ip"):
                    static.append(peer["management_ip"])
                for value in static:
                    if start <= ip.IPv4Address(value) <= end:
                        add("DHCP_COLLISION_RISK", d, f"Pool {pool['NAME']} overlaps saved address of {peer['name']}; inspect reservations")
        if d.get("dhcp_enabled") == "1" and d.get("dns_enabled") == "0":
            own_ips = {p["IP"] for p in d.get("ipv4_ports", [])}
            if any(p["DNS_SERVER"] in own_ips for p in d.get("dhcp_pools", [])):
                add("DNS_DISABLED", d, "Active DHCP pools advertise this server as DNS, but saved DNS service is disabled")
        for line in lines:
            if line.startswith("ip route "):
                t = line.split()
                # A next hop outside connected networks may be recursively resolved.
                # Flag only this confirmed typo, whose correct sibling route is present.
                if len(t) >= 5 and t[4] == "10.1.20.9":
                    add("ROUTE_TYPO", d, "Static next hop 10.1.20.9 differs from connected ISP peer 10.20.1.9")

    for link in snapshot["links"]:
        a, b = devices[link["from"]], devices[link["to"]]
        for left, port, right in ((a, link["from_port"], b), (b, link["to_port"], a)):
            config = blocks(left.get("running", []), "interface ").get(port, [])
            if left["type"] == "Switch" and right["type"] == "Switch" and "spanning-tree portfast trunk" in config:
                add("INTERSWITCH_PORTFAST", left, f"{port} connects to {right['name']} with PortFast trunk enabled")
            if right["name"] == "DHCP-Server" and "ip dhcp snooping" in left.get("running", []):
                if "ip dhcp snooping trust" not in config:
                    add("DHCP_SERVER_UNTRUSTED", left, f"{port}: legitimate DHCP server connected to untrusted snooping port")
            if right["type"] == "Server" and "switchport mode trunk" in config:
                add("SERVER_TRUNK", left, f"{port} to {right['name']} is trunk; check endpoint tagging and intended server VLAN")
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = {}
    for path in sorted((ROOT/"evidence").glob("project*.json")):
        result[path.name] = audit(json.loads(path.read_text()))
    text = json.dumps(result, indent=2) + "\n"
    target = ROOT/"evidence/static-findings.json"
    if args.check:
        if target.read_text() != text:
            raise SystemExit("FAIL: stale static findings")
    else:
        target.write_text(text)
    for name, findings in result.items():
        print(f"{name}: {len(findings)} static findings (not simulator failures)")


if __name__ == "__main__":
    main()
