"""Reusable Simulated Annealing & Beam Search solver skeletons for heuristic contests."""
import math
import random
import time


def simulated_annealing(initial_state, score_fn, neighbor_delta_fn, apply_move_fn, time_limit_s=1.0, t_start=10.0, t_end=0.01, seed=42):
    """Generic SA with exponential cooling and periodic wall-clock checks."""
    rng = random.Random(seed)
    state = initial_state
    cur_score = score_fn(state)
    best_state = state
    best_score = cur_score
    t0 = time.monotonic()
    iters = 0
    temp = t_start

    while True:
        if (iters & 255) == 0:
            elapsed = time.monotonic() - t0
            if elapsed >= time_limit_s:
                break
            frac = min(1.0, elapsed / max(1e-9, time_limit_s))
            temp = t_start * ((t_end / max(1e-9, t_start)) ** frac)
        move, delta = neighbor_delta_fn(state, rng)
        if delta >= 0 or rng.random() < math.exp(delta / max(1e-12, temp)):
            state = apply_move_fn(state, move)
            cur_score += delta
            if cur_score > best_score:
                best_score = cur_score
                best_state = state
        iters += 1
    return best_state, best_score, iters


def beam_search(root_state, expand_fn, score_fn, is_terminal_fn, beam_width=16, max_steps=100, key_fn=None):
    """Generic diversity-deduplicated Beam Search."""
    beam = [(score_fn(root_state), root_state)]
    best = beam[0]
    for _ in range(max_steps):
        nxt = []
        seen = set()
        for _, st in beam:
            if is_terminal_fn(st):
                nxt.append((score_fn(st), st))
                continue
            for child in expand_fn(st):
                k = key_fn(child) if key_fn else repr(child)
                if k in seen:
                    continue
                seen.add(k)
                sc = score_fn(child)
                nxt.append((sc, child))
        if not nxt:
            break
        nxt.sort(key=lambda x: x[0], reverse=True)
        beam = nxt[:beam_width]
        if beam[0][0] > best[0]:
            best = beam[0]
        if all(is_terminal_fn(st) for _, st in beam):
            break
    return best[1], best[0]
