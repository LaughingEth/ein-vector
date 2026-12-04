import unittest, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from chains import chains
from greedy import maximiser

class Vector(unittest.TestCase):
    def test_the_chain_and_the_fill(self):
        res = chains(6)
        u = next(l for l in res if l[1:5] == [1, 8, 63, 496])        # the count chain, indexed from 1
        self.assertEqual(u[1:7], [1, 8, 63, 496, 3905, 30744])
        rows = maximiser(3210)
        self.assertEqual(sum(p * uu for p, uu in rows), 3210)
        self.assertEqual(rows[0][0], 6); self.assertTrue(all(p <= 7 for p, _ in rows))

    def test_the_pell_chain_runs(self):
        res = chains(4)
        x = next(l for l in res if l[:3] == [1, 4, 31])                # the Pell x's
        self.assertEqual(x[4], 1921)

    def test_the_walk_is_two_way(self):
        x, s = 1, 0
        for _ in range(6): x, s = 4 * x + 15 * s, x + 4 * s
        for _ in range(6): x, s = 4 * x - 15 * s, -x + 4 * s
        self.assertEqual((x, s), (1, 0))

if __name__ == "__main__":
    unittest.main()
