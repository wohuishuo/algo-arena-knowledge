# Hanzo Python SDK #55 Streaming, Models/Account/Balance API Drift Fix & Transport Suite

- **Category**: `bounty-pr`
- **Type**: `breakthrough`
- **Recorded**: `2026-11-29 16:19:04`
- **Metric**: 150 passed (2 deselected @integration) in 25.31s, 8/8 examples AST gate PASS, ruff check PASS, live api.hanzo.ai 552 models & base=ok PASS
- **Artifact Ref**: `maven-paid-work/outputs/pr-ready-1129/hanzoai-python-sdk-55.patch`

## Summary

Reproduced live openapi.json schema drift on api.hanzo.ai across models, account keys, billing balance, and budget examples; added pkg/hanzoai/stream.py (iter_sse, aiter_sse, ToolCallAccumulator, stream_chat_completions, astream_chat_completions, stream_responses, astream_responses), examples/chat and examples/base, plus transport-level ThreadingHTTPServer + respx tests.
