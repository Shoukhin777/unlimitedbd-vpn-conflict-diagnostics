# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from unittest.mock import patch,MagicMock
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_specific(self):
        self.assertEqual(run(E)["issues"][0]["kind"],"more_specific_candidate")
    def test_same(self):
        d=copy.deepcopy(E);d["routes"][1]["prefix"]="192.0.2.0/24";self.assertEqual(run(d)["issues"][0]["kind"],"competing_prefix")
    def test_missing(self):
        d=copy.deepcopy(E);d["routes"]=[];self.assertEqual(run(d)["issues"][0]["kind"],"expected_route_missing")
    def test_correct(self):
        self.assertEqual(run(dict(E,routes=E["routes"][:1]))["issues"],[])
    def test_invalid(self):
        d=copy.deepcopy(E);d["routes"][0]["prefix"]="bad";self.assertRaises(ValueError,run,d)
    def test_ipv6(self):
        d=copy.deepcopy(E);d["routes"].append(dict(prefix="2001:db8::/32",interface="tun-b",table="main",metric=1));self.assertEqual(len(run(d)["issues"]),1)
