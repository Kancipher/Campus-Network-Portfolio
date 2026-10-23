import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/"tools"))
from acl_model import Packet, blocks, evaluate, ingress
from audit_snapshot import audit
from inspect_packettracer import decode, redact, snapshot


class NetworkReviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.evidence = json.loads((ROOT/"evidence/project-1.json").read_text())
        cls.devices = {d["name"]: d for d in cls.evidence["devices"]}

    def test_all_three_authenticated_extractions_match_recorded_evidence(self):
        for source, label in (("Project.pkt", "project"), ("Project (1).pkt", "project-1"),
                              ("Project Copy.pkt", "project-copy")):
            with self.subTest(source=source):
                recorded = json.loads((ROOT/f"evidence/{label}.json").read_text())
                self.assertEqual(snapshot(ROOT/source), recorded)

    def test_tampered_container_rejected(self):
        data = bytearray((ROOT/"Project (1).pkt").read_bytes())
        data[80] ^= 1
        with self.assertRaises(ValueError):
            decode(bytes(data))

    def test_short_container_rejected(self):
        with self.assertRaises(ValueError):
            decode(b"not a container")

    def test_credential_and_identifier_redaction(self):
        sample = ["username example secret test-value", " key fake-shared-value",
                  "crypto isakmp key fake-value address 192.0.2.1",
                  "snmp-server community fake-community RO", "enable secret fake-secret",
                  " switchport port-security mac-address sticky 0001.2345.6789",
                  "no service password-encryption", " ip address 192.0.2.1 255.255.255.0"]
        result = "\n".join(redact(sample))
        for word in ("test-value", "fake-", "0001.2345.6789"):
            self.assertNotIn(word, result)
        self.assertIn("no service password-encryption", result)
        self.assertIn("192.0.2.1", result)

    def test_original_guest_bypass_reproduced_at_acl_layer(self):
        for name, src in (("Router-Gateway-University", "10.20.90.20"),
                          ("Router-Small-Campus", "10.20.95.20")):
            for dst in ("10.20.200.10", "10.20.205.10", "10.20.60.11"):
                with self.subTest(device=name, destination=dst):
                    self.assertEqual(ingress(self.devices[name]["running"],
                        "GigabitEthernet0/0.90", Packet(src, dst)), "permit")

    def test_candidate_guest_acl_cases(self):
        for filename, source in (("main-gateway.cfg", "10.20.90.20"),
                                 ("small-campus.cfg", "10.20.95.20")):
            lines = (ROOT/"remediation"/filename).read_text().splitlines()
            vectors = [(Packet(source, dst, proto, 45000, dport), "deny")
                for dst in ("10.20.200.10", "10.20.205.10", "10.20.60.11", "10.20.250.2")
                for proto, dport in (("tcp", 80), ("tcp", 443), ("udp", 161), ("udp", 53))]
            vectors += [(Packet(source, "10.20.60.10", proto, 45000, 53), "permit")
                        for proto in ("tcp", "udp")]
            vectors += [(Packet("0.0.0.0", "255.255.255.255", "udp", 68, 67), "permit"),
                        (Packet(source, "10.20.60.10", "udp", 68, 67), "permit"),
                        (Packet(source, "209.165.200.10"), "permit"),
                        (Packet(source, "10.20.60.10", "tcp", 45000, 443), "deny")]
            for packet, expected in vectors:
                with self.subTest(file=filename, packet=packet):
                    self.assertEqual(ingress(lines, "GigabitEthernet0/0.90", packet), expected)

    def test_small_faculty_binding_added(self):
        lines = (ROOT/"remediation/small-campus.cfg").read_text().splitlines()
        self.assertIn("ip access-group PROFS_OUT in", blocks(lines, "interface ")["GigabitEthernet0/0.70"])

    def test_first_match_and_implicit_deny(self):
        p = Packet("192.0.2.1", "198.51.100.1")
        self.assertEqual(evaluate(["deny ip any any", "permit ip any any"], p), "deny")
        self.assertEqual(evaluate(["permit tcp any any eq 80"], p), "deny")

    def test_host_wildcard_and_source_port(self):
        rules = ["permit udp 192.0.2.0 0.0.0.255 eq bootpc host 198.51.100.1 eq bootps"]
        self.assertEqual(evaluate(rules, Packet("192.0.2.8", "198.51.100.1", "udp", 68, 67)), "permit")
        self.assertEqual(evaluate(rules, Packet("192.0.3.8", "198.51.100.1", "udp", 68, 67)), "deny")

    def test_unsupported_syntax_never_silently_passes(self):
        for rule in ("permit tcp any any established", "permit ip any any log",
                     "permit udp any any range 10 20", "permit tcp any any eq 99999"):
            with self.subTest(rule=rule), self.assertRaises(ValueError):
                evaluate(["permit ip any any", rule], Packet("192.0.2.1", "198.51.100.1"))

    def test_missing_interface_and_undefined_acl_rejected(self):
        with self.assertRaises(ValueError):
            ingress([], "no-such-interface", Packet("192.0.2.1", "198.51.100.1"))
        with self.assertRaises(ValueError):
            ingress(["interface Gi0/0", " ip access-group MISSING in"], "Gi0/0", Packet("192.0.2.1", "198.51.100.1"))

    def test_static_findings_reproduce(self):
        recorded = json.loads((ROOT/"evidence/static-findings.json").read_text())
        self.assertEqual(audit(self.evidence), recorded["project-1.json"])
        codes = {x["code"] for x in audit(self.evidence)}
        self.assertTrue({"GUEST_INTERNAL_HTTPS", "GUEST_UNBOUND", "DNS_DISABLED",
            "WLAN_ZONE", "DHCP_SERVER_UNTRUSTED", "ROUTE_TYPO"} <= codes)


if __name__ == "__main__":
    unittest.main()
