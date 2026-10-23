"""Verify the supplied snapshot identities; does not validate Packet Tracer behavior."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def verify(root, manifest):
    entries = manifest["artifacts"]
    expected = set()
    failures = []
    for entry in entries:
        name = entry["name"]
        if Path(name).name != name or name in expected or not name.endswith(".pkt"):
            raise ValueError("Manifest must contain unique, plain .pkt filenames")
        expected.add(name)
        path = root / name
        if path.is_symlink() or not path.is_file():
            failures.append(f"{name}: missing or not a regular file")
            continue
        with path.open("rb") as source:
            digest = hashlib.file_digest(source, "sha256").hexdigest()
        if path.stat().st_size != entry["size_bytes"] or digest != entry["sha256"]:
            failures.append(f"{name}: differs from the supplied snapshot")
    unexpected = {p.name for p in root.glob("*.pkt")} - expected
    failures.extend(f"{name}: unrecorded snapshot" for name in sorted(unexpected))
    return failures


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--manifest", type=Path, default=ROOT / "artifacts.json")
    args = parser.parse_args(argv)
    try:
        manifest = json.loads(args.manifest.read_text())
        failures = verify(args.root, manifest)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, f"Artifact verification failed: {error}\n")
    if failures:
        parser.exit(1, "\n".join(failures) + "\n")
    print(f"PASS: {len(manifest['artifacts'])} snapshot identities match. "
          "Packet Tracer behavior remains unverified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
