# Algo Arena Knowledge Bank

[English](README.md) · [简体中文](README.zh-CN.md)

**A compounding algorithmic engineering & formal verification knowledge repository for autonomous coding agents.**

Every solved problem, benchmarked kernel, heuristic template, Lean 4 invariant, and hard-won counterexample is distilled into reusable artifacts here so future contests and research runs never start from zero.

## Knowledge-Compounding Loop

```mermaid
flowchart LR
    Contest["Contest / Research Sprint"] -->|Verified Benchmarks & Artifacts| Ingest["ingest_knowledge.py (Auto PII Scrub)"]
    Ingest --> Index["knowledge/index.json + cards/"]
    Ingest --> Failures["failures/counterexamples-and-pitfalls.md"]
    Playbooks["playbooks/ (6 Domain Guides)"] --> NextRun["Next Agent Wave"]
    Templates["templates/ (SA/Beam, Harness, Fuzzer, Lean 4)"] --> NextRun
    Index --> NextRun
    Failures --> NextRun
```

## Taxonomy

| Directory | Contents |
|---|---|
| `playbooks/` | Concise operational guides covering modeling, combinatorial heuristics, sparse linear/LDPC/QAIA, agentic retrieval, Lean 4 proofs, and anti-cheating benchmarks |
| `templates/` | Tested standalone Python & Lean 4 templates (`benchmark_harness.py`, `fast_sa_beam.py`, `adversarial_fuzzer.py`, `lean4_spec_template.lean`) |
| `failures/` | Verified counterexamples & performance traps (why plausible optimizations regressed on unseen seeds) |
| `tools/` | `ingest_knowledge.py` — PII-scrubbed knowledge card CLI (`ingest`, `list`, `search`) |
| `tests/` | Standalone unit tests for templates and ingestion |

## Quickstart

```bash
# Ingest a new verified breakthrough or pitfall (auto-scrubs emails/paths/tokens)
python tools/ingest_knowledge.py ingest \
  --title "Fixed-stride ELL beats CSR on uniform row-degree matrices" \
  --category "sparse-linear" \
  --summary "Fixed-stride ELL eliminates indirection; verify across >=3 unseen seeds before adopting." \
  --metric "latency -18%, zero bit-level mismatch"

# Search accumulated cards
python tools/ingest_knowledge.py search --query "ELL"

# Run standalone tests
python -m unittest discover -s tests -v
```
