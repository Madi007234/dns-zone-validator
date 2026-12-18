import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from dns_zone_validator.engine import analyze


def record(name, kind, value, ttl):
    return {"name": name, "type": kind, "value": value, "ttl": ttl}


class RecordSetTTLTests(unittest.TestCase):
    def test_same_normalized_owner_and_type_forms_one_record_set(self):
        result = analyze({
            "zone": "example.test",
            "records": [
                record("Mail.EXAMPLE.TEST.", "a", "192.0.2.10", 3600),
                record("mail.example.test", "A", "192.0.2.11", 300),
                record("mail.example.test", "A", "192.0.2.12", 900),
            ],
        })
        self.assertEqual(result["actionable"], 1)
        self.assertEqual(result["rows"][0], {
            "name": "mail.example.test", "type": "A", "rule": "INCONSISTENT_RRSET_TTL",
            "detail": "Records in this set use different TTLs: 300, 900, 3600",
        })

    def test_owner_different_record_types_have_independent_ttls(self):
        result = analyze({
            "zone": "example.test",
            "records": [
                record("example.test", "A", "192.0.2.10", 300),
                record("example.test", "AAAA", "2001:db8::10", 3600),
            ],
        })
        self.assertEqual(result["rows"], [])

    def test_invalid_ttl_does_not_pollute_the_record_set(self):
        result = analyze({
            "zone": "example.test",
            "records": [
                record("example.test", "A", "192.0.2.10", True),
                record("example.test", "A", "192.0.2.11", 300),
            ],
        })
        self.assertEqual([row["rule"] for row in result["rows"]], ["INVALID_TTL"])

    def test_uniform_ttls_on_multiple_addresses_are_allowed(self):
        result = analyze({
            "zone": "example.test",
            "records": [
                record("example.test", "A", "192.0.2.10", 300),
                record("example.test", "A", "192.0.2.11", 300),
            ],
        })
        self.assertEqual(result["actionable"], 0)

    def test_strict_cli_returns_two_for_mixed_ttls(self):
        data = {
            "zone": "example.test",
            "records": [
                record("example.test", "A", "192.0.2.10", 300),
                record("example.test", "A", "192.0.2.11", 900),
            ],
        }
        with tempfile.TemporaryDirectory() as directory:
            file = Path(directory) / "zone.json"
            file.write_text(json.dumps(data), encoding="utf-8")
            result = subprocess.run(
                [sys.executable, "app.py", str(file), "--strict"],
                cwd=Path(__file__).resolve().parents[1], capture_output=True, text=True,
            )
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertEqual(json.loads(result.stdout)["rows"][0]["rule"], "INCONSISTENT_RRSET_TTL")
