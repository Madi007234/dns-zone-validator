import unittest
from dns_zone_validator.engine import analyze
from dns_zone_validator.reporting import render_html


class DNSTests(unittest.TestCase):
    def test_cname_cycle(self):
        records=[{"name":"a.x.test","type":"CNAME","value":"b.x.test","ttl":10},{"name":"b.x.test","type":"CNAME","value":"a.x.test","ttl":10}]
        self.assertTrue(any(x["rule"]=="CYCLE" for x in analyze({"zone":"x.test","records":records})["rows"]))
    def test_invalid_aaaa(self):
        r=analyze({"zone":"x.test","records":[{"name":"x.test","type":"AAAA","value":"192.0.2.1","ttl":3600}]})
        self.assertEqual(r["rows"][0]["rule"],"INVALID_ADDRESS")
