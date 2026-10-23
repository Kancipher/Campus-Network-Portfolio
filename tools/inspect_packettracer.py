"""Inspect this project's saved Packet Tracer 8.2.2 containers offline.

This is a read-only extractor, not a simulator or Packet Tracer file writer.
Container format reference: mircodz/pka2xml include/pka2xml.hpp,
blob da9184c3d956f5ad02400bb0294278c012794d6e (BSD-2-Clause).
The algorithm is independently implemented against system libgcrypt's EAX API.
Raw XML, profiles, command history and credentials are never exported.
"""
from __future__ import annotations

import argparse
import ctypes as C
import ctypes.util
import hashlib
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import zlib

ROOT = Path(__file__).resolve().parents[1]
MAX_XML = 50_000_000


def decode(data: bytes) -> bytes:
    """Authenticate and decode the modern container; bound decompression size."""
    if not 32 <= len(data) <= 10_000_000:
        raise ValueError("Unsupported container size")
    library = ctypes.util.find_library("gcrypt")
    if not library:
        raise RuntimeError("libgcrypt is required (Debian/Ubuntu: libgcrypt20)")
    lib = C.CDLL(library)
    lib.gcry_check_version.argtypes = [C.c_char_p]
    lib.gcry_check_version.restype = C.c_char_p
    lib.gcry_strerror.argtypes = [C.c_uint]
    lib.gcry_strerror.restype = C.c_char_p
    lib.gcry_cipher_open.argtypes = [C.POINTER(C.c_void_p), C.c_int, C.c_int, C.c_uint]
    lib.gcry_cipher_open.restype = C.c_uint
    for name in ("setkey", "setiv", "checktag"):
        fn = getattr(lib, "gcry_cipher_" + name)
        fn.argtypes = [C.c_void_p, C.c_void_p, C.c_size_t]
        fn.restype = C.c_uint
    lib.gcry_cipher_decrypt.argtypes = [
        C.c_void_p, C.c_void_p, C.c_size_t, C.c_void_p, C.c_size_t
    ]
    lib.gcry_cipher_decrypt.restype = C.c_uint
    lib.gcry_cipher_close.argtypes = [C.c_void_p]
    lib.gcry_cipher_close.restype = None
    if not lib.gcry_check_version(b"1.9.0"):
        raise RuntimeError("libgcrypt >= 1.9 with EAX support is required")

    def check(code: int) -> None:
        if code:
            raise ValueError("Container authentication/decryption failed: "
                             + lib.gcry_strerror(code).decode())

    length = len(data)
    stage1 = bytes(data[-1-i] ^ ((length-i*length) & 255) for i in range(length))
    cipher, tag = stage1[:-16], stage1[-16:]
    handle = C.c_void_p()
    # libgcrypt public enums: Twofish128=303, EAX=14.
    check(lib.gcry_cipher_open(C.byref(handle), 303, 14, 0))
    try:
        # Format constants, not user/device authentication credentials.
        check(lib.gcry_cipher_setkey(handle, bytes([137])*16, 16))
        check(lib.gcry_cipher_setiv(handle, bytes([16])*16, 16))
        clear = C.create_string_buffer(len(cipher))
        check(lib.gcry_cipher_decrypt(handle, clear, len(cipher), cipher, len(cipher)))
        check(lib.gcry_cipher_checktag(handle, tag, len(tag)))
        packed = bytes(v ^ ((len(cipher)-i) & 255) for i, v in enumerate(clear.raw))
    finally:
        lib.gcry_cipher_close(handle)
    expected = int.from_bytes(packed[:4], "big")
    if not 1 <= expected <= MAX_XML:
        raise ValueError("Invalid uncompressed length")
    stream = zlib.decompressobj()
    xml = stream.decompress(packed[4:], expected+1)
    if (len(xml) != expected or not stream.eof
            or stream.unused_data or stream.unconsumed_tail):
        raise ValueError("Compressed length/stream mismatch")
    return xml


def config_lines(engine: ET.Element, kind: str) -> list[str]:
    return [x.text or "" for x in engine.findall(f"./{kind}/LINE")]


def redact(lines: list[str]) -> list[str]:
    """Sanitize the observed IOS families; not a general-purpose secret scanner."""
    output = []
    certificate = False
    for line in lines:
        s = line.strip()
        if s.startswith("crypto pki certificate chain"):
            certificate = True
        if certificate:
            if s == "quit":
                certificate = False
            continue
        if re.search(r"\b(password|secret|key|community|username)\b", s, re.I):
            if s not in ("service password-encryption", "no service password-encryption"):
                output.append("! REDACTED credential-bearing configuration line")
                continue
        if s.startswith("license udi") or re.search(r"\b(?:[0-9a-f]{4}\.){2}[0-9a-f]{4}\b", s, re.I):
            output.append("! REDACTED device identifier")
            continue
        output.append(line.rstrip())
    return output


def fields(node: ET.Element, names: tuple[str, ...]) -> dict:
    return {name: node.findtext(name) or "" for name in names}


def snapshot(path: Path) -> dict:
    data = path.read_bytes()
    xml = decode(data)
    if b"<!ENTITY" in xml.upper():
        raise ValueError("XML entity declarations are unsupported")
    root = ET.fromstring(xml)
    if root.tag != "PACKETTRACER5":
        raise ValueError("Unexpected XML root")
    devices, refs = [], {}
    for index, element in enumerate(root.findall("./NETWORK/DEVICES/DEVICE")):
        e = element.find("ENGINE")
        if e is None:
            raise ValueError("Missing device engine")
        ident = f"d{index:02d}"
        ref = e.findtext("SAVE_REF_ID")
        if not ref or ref in refs:
            raise ValueError("Missing/duplicate device reference")
        refs[ref] = ident
        kind = e.findtext("TYPE")
        device = {"id": ident, "name": e.findtext("NAME"), "type": kind,
                  "model": e.find("TYPE").get("model", "")}
        if kind in ("Router", "Switch"):
            running = config_lines(e, "RUNNINGCONFIG")
            startup = config_lines(e, "STARTUPCONFIG")
            device.update(running=redact(running), startup=redact(startup),
                          running_equals_startup=running == startup,
                          vlans=[{"id": int(v.get("number")), "name": v.get("name")}
                                 for v in e.findall("./VLANS/VLAN")])
        if kind in ("Server", "Pc", "Laptop", "WirelessLanController"):
            device["ipv4_ports"] = [fields(p, ("NAME", "IP", "SUBNET"))
                                    for p in e.findall("./MODULE//PORT")
                                    if p.find("IP") is not None]
            device["gateway"] = e.findtext("GATEWAY") or ""
        if kind == "Server":
            device["dhcp_enabled"] = e.findtext("./DHCP_SERVERS//DHCP_SERVER/ENABLED") or ""
            device["dhcp_pools"] = [fields(p, ("NAME", "NETWORK", "MASK", "DEFAULT_ROUTER",
                "START_IP", "END_IP", "DNS_SERVER", "WLC_ADDRESS"))
                for p in e.findall("./DHCP_SERVERS//POOL")]
            device["dns_enabled"] = e.findtext("./DNS_SERVER/ENABLED") or ""
        if kind == "WirelessLanController":
            device["wlans"] = [fields(p, ("NAME", "SSID", "VLAN", "ENABLED",
                "WLAN_SWITCH_MODE", "WLAN_AUTHEN_MODE")) for p in e.findall(".//WLAN_CONFIG")]
            device["management_ip"] = e.findtext(".//MANAGEMENT_INTERFACE//IP") or ""
        devices.append(device)
    links = []
    for element in root.findall("./NETWORK/LINKS/LINK"):
        cable = element.find("CABLE")
        if cable is None:
            raise ValueError("Unsupported link without CABLE")
        ports = cable.findall("PORT")
        if len(ports) != 2:
            raise ValueError("Unexpected cable endpoint count")
        links.append({"from": refs[cable.findtext("FROM")], "from_port": ports[0].text,
                      "to": refs[cable.findtext("TO")], "to_port": ports[1].text})
    return {"schema": 1, "source": path.name, "sha256": hashlib.sha256(data).hexdigest(),
            "packet_tracer_version": root.findtext("VERSION"),
            "evidence": "saved configuration, not executed simulation",
            "devices": devices, "links": links}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare regenerated sanitized evidence")
    args = parser.parse_args()
    names = {"Project.pkt": "project", "Project (1).pkt": "project-1", "Project Copy.pkt": "project-copy"}
    destination = ROOT / "evidence"
    if not args.check:
        destination.mkdir(exist_ok=True)
    try:
        for name, label in names.items():
            result = snapshot(ROOT / name)
            target = destination / f"{label}.json"
            text = json.dumps(result, indent=2, ensure_ascii=True) + "\n"
            if args.check:
                if target.read_text() != text:
                    raise ValueError(f"Evidence differs: {target.name}")
            else:
                target.write_text(text)
            print(f"PASS {name}: {len(result['devices'])} devices, {len(result['links'])} cables")
    except (OSError, ValueError, RuntimeError, ET.ParseError, zlib.error) as error:
        print(f"FAIL: {error}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
