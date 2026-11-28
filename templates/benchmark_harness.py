"""Reproducible multi-seed benchmark harness comparing candidate vs baseline."""
import json
import statistics
import time


def run_benchmark(baseline_fn, candidate_fn, instances, warmup=1):
    """Run paired evaluations over fixed instances and return summary stats."""
    for inst in instances[:warmup]:
        baseline_fn(inst)
        candidate_fn(inst)

    base_times, cand_times = [], []
    base_scores, cand_scores = [], []
    for inst in instances:
        t0 = time.perf_counter()
        bs = baseline_fn(inst)
        base_times.append(time.perf_counter() - t0)
        base_scores.append(float(bs))

        t1 = time.perf_counter()
        cs = candidate_fn(inst)
        cand_times.append(time.perf_counter() - t1)
        cand_scores.append(float(cs))

    def _stats(vals):
        s = sorted(vals)
        p95_idx = min(len(s) - 1, int(0.95 * (len(s) - 1)))
        return {
            "mean": round(statistics.mean(vals), 6),
            "median": round(statistics.median(vals), 6),
            "p95": round(s[p95_idx], 6),
            "min": round(s[0], 6),
            "max": round(s[-1], 6),
        }

    mean_base_t = statistics.mean(base_times)
    mean_cand_t = statistics.mean(cand_times)
    return {
        "n_instances": len(instances),
        "baseline_time_s": _stats(base_times),
        "candidate_time_s": _stats(cand_times),
        "speedup_x": round(mean_base_t / max(1e-12, mean_cand_t), 3),
        "baseline_score": _stats(base_scores),
        "candidate_score": _stats(cand_scores),
        "mean_score_delta": round(statistics.mean(cand_scores) - statistics.mean(base_scores), 6),
    }


if __name__ == "__main__":
    print(json.dumps(run_benchmark(lambda x: sum(range(x)), lambda x: x * (x - 1) // 2, [200, 400, 800, 1200]), indent=2))
