# Algo Arena Knowledge Bank · 算法工程与形式化验证知识库

[English](README.md) · [简体中文](README.zh-CN.md)

**面向自主工程代理与算法研究的可复利知识库：沉淀可复用启发式模板、Lean 4 形式化不变量、对抗 Fuzzing 脚手架与已验证反例。**

每次算法优化、稀疏矩阵内核调优或形式化证明中踩过的真实性能陷阱与反例，都会经 PII 自动脱敏后沉淀到索引库中，确保后续科研或竞赛波次不再从零试错。

## 目录结构

| 目录 | 核心内容 |
|---|---|
| `playbooks/` | 覆盖问题建模、组合启发式、稀疏线性代数 / LDPC / QAIA、多代理检索、Lean 4 证明与防作弊基准的 6 份领域指南 |
| `templates/` | 经过单元测试的独立 Python & Lean 4 模板（`benchmark_harness.py`、`fast_sa_beam.py`、`adversarial_fuzzer.py`、`lean4_spec_template.lean`） |
| `failures/` | 已验证的性能退化与反例档案（记录看似合理但在未见随机种子上退化的优化） |
| `tools/` | `ingest_knowledge.py` —— 带路径/邮箱/Token 自动脱敏的知识卡片 CLI（`ingest` / `list` / `search`） |
| `tests/` | 独立单元测试套件 |

## 快速开始

```bash
# 录入一条经基准验证的新结论或反例
python tools/ingest_knowledge.py ingest \
  --title "Fixed-stride ELL beats CSR on uniform row-degree matrices" \
  --category "sparse-linear" \
  --summary "Fixed-stride ELL eliminates indirection; verify across >=3 unseen seeds before adopting." \
  --metric "latency -18%, zero bit-level mismatch"

# 检索知识卡片与运行测试
python tools/ingest_knowledge.py search --query "ELL"
python -m unittest discover -s tests -v
```
