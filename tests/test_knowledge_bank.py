from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "templates"))
sys.path.insert(0, str(ROOT / "tools"))

import adversarial_fuzzer as af
import benchmark_harness as bh
import fast_sa_beam as fsb
import ingest_knowledge as ik


class KnowledgeBankTests(unittest.TestCase):
    def test_benchmark_and_fuzzer_and_sa_beam(self):
        res = bh.run_benchmark(lambda n: sum(range(n)), lambda n: n * (n - 1) // 2, [100, 200, 300])
        self.assertEqual(res["n_instances"], 3)
        self.assertEqual(res["mean_score_delta"], 0.0)

        ce = af.differential_fuzz(
            lambda rng: rng.randint(0, 20),
            lambda n: n * 2,
            lambda n: n * 2 if n < 10 else n * 2 + 1,
            shrink_fn=lambda n: range(n),
            trials=50,
            seed=1,
        )
        self.assertIsNotNone(ce)
        self.assertEqual(ce["counterexample"], 10)

        best_st, best_sc, _ = fsb.simulated_annealing(
            0,
            lambda x: -(x - 5) ** 2,
            lambda x, rng: (rng.choice([-1, 1]), 0) if False else (1 if x < 5 else -1, -((x + (1 if x < 5 else -1) - 5) ** 2) + ((x - 5) ** 2)),
            lambda x, m: x + m,
            time_limit_s=0.02,
        )
        self.assertEqual(best_sc, 0)
        self.assertEqual(best_st, 5)

        b_st, b_sc = fsb.beam_search(
            0,
            lambda x: [x + 1, x + 2],
            lambda x: x,
            lambda x: x >= 6,
            beam_width=3,
            max_steps=5,
        )
        self.assertGreaterEqual(b_sc, 6)
        self.assertGreaterEqual(b_st, 6)

    def test_ingest_scrubs_pii_and_searches(self):
        with TemporaryDirectory() as td:
            root = Path(td)
            entry = ik.ingest(
                title="Test Card",
                category="heuristics",
                summary=r"Contact user@example.com at C:\Users\SecretName\proj with sk-1234567890abcdef1234",
                metric="delta +5%",
                root=root,
            )
            card_txt = (root / entry["path"]).read_text(encoding="utf-8")
            self.assertNotIn("user@example.com", card_txt)
            self.assertNotIn("SecretName", card_txt)
            self.assertNotIn("sk-1234567890abcdef1234", card_txt)
            self.assertIn("<redacted-email>", card_txt)
            self.assertIn("<redacted-user-path>", card_txt)
            self.assertIn("<redacted-secret>", card_txt)
            hits = ik.search("Test Card", root=root)
            self.assertEqual(len(hits), 1)


if __name__ == "__main__":
    unittest.main()
