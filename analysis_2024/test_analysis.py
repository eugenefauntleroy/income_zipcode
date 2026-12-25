import csv,math,unittest
from pathlib import Path
from analysis import pct_moe,validate
ROOT=Path(__file__).resolve().parent
class TestIncomeScreen(unittest.TestCase):
    def test_subset_proportion(self):
        p,m=pct_moe(250,25,1000,20)
        self.assertEqual(p,25);self.assertAlmostEqual(m,100*math.sqrt(625-25)/1000)
    def test_ratio_fallback(self):
        p,m=pct_moe(900,1,1000,100)
        self.assertEqual(p,90);self.assertAlmostEqual(m,100*math.sqrt(1+8100)/1000)
    def test_missing(self):
        with self.assertRaises(ValueError):pct_moe(40,1,0,2)
        with self.assertRaises(ValueError):pct_moe(101,1,100,2)
        with self.assertRaises(ValueError):pct_moe(-1,1,100,2)
    def test_selected_snapshot(self):
        with (ROOT/'selected_zcta_2024.csv').open(newline='') as f: rows=list(csv.DictReader(f))
        out=validate(rows);self.assertEqual(len(out),7)
        byid={r['geography']:r for r in out}
        self.assertAlmostEqual(byid['U.S.']['share_200k_plus_pct'],13.3611,places=4)
        self.assertAlmostEqual(byid['98112']['share_200k_plus_pct'],43.6985,places=4)
        self.assertEqual(byid['98103']['income_200k_plus'],8683)
        with self.assertRaises(ValueError):validate(rows[:-1])
        corrupted=[dict(r) for r in rows];corrupted[1]['median_income']='-666666666'
        with self.assertRaises(ValueError):validate(corrupted)
if __name__=='__main__':unittest.main()
