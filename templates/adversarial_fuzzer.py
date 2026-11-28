"""Differential fuzzing & minimal counterexample shrinker against a reference oracle."""
import random


def differential_fuzz(gen_instance_fn, oracle_fn, candidate_fn, shrink_fn=None, trials=200, seed=0):
    """Compare candidate against exact oracle; return None if all pass or first/shrunk counterexample."""
    rng = random.Random(seed)
    for idx in range(trials):
        inst = gen_instance_fn(rng)
        expected = oracle_fn(inst)
        actual = candidate_fn(inst)
        if actual != expected:
            counterexample = inst
            if shrink_fn:
                for smaller in shrink_fn(inst):
                    if candidate_fn(smaller) != oracle_fn(smaller):
                        counterexample = smaller
                        break
            return {
                "failed_at_trial": idx,
                "counterexample": counterexample,
                "expected": expected,
                "actual": actual,
            }
    return None
