"""PII-scrubbed knowledge ingestion & search CLI for Algo Arena Knowledge Bank."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import time

ROOT = Path(__file__).resolve().parents[1]
INDEX_FILE = ROOT / "knowledge" / "index.json"
CARDS_DIR = ROOT / "knowledge" / "cards"

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
WIN_USER_PATH_RE = re.compile(r"[A-Za-z]:\\Users\\[^\\\s\"']+", re.IGNORECASE)
UNIX_USER_PATH_RE = re.compile(r"/(?:Users|home)/[^/\s\"']+")
SECRET_RE = re.compile(r"(?:sk-[A-Za-z0-9]{16,}|ghp_[A-Za-z0-9]{20,}|Bearer\s+[A-Za-z0-9._-]{16,})")


def scrub_pii(text):
    if not text:
        return ""
    s = str(text)
    s = EMAIL_RE.sub("<redacted-email>", s)
    s = WIN_USER_PATH_RE.sub("<redacted-user-path>", s)
    s = UNIX_USER_PATH_RE.sub("<redacted-user-path>", s)
    s = SECRET_RE.sub("<redacted-secret>", s)
    return s


def _load_index(index_path=INDEX_FILE):
    if index_path.is_file():
        return json.loads(index_path.read_text(encoding="utf-8"))
    return {"cards": []}


def ingest(title, category, summary, metric="", artifact="", pitfall=False, root=ROOT):
    index_path = root / "knowledge" / "index.json"
    cards_dir = root / "knowledge" / "cards"
    cards_dir.mkdir(parents=True, exist_ok=True)
    index_path.parent.mkdir(parents=True, exist_ok=True)

    clean_title = scrub_pii(title).strip()
    clean_summary = scrub_pii(summary).strip()
    clean_metric = scrub_pii(metric).strip()
    clean_artifact = scrub_pii(artifact).strip()
    slug = hashlib.sha256(f"{category}:{clean_title}".encode("utf-8")).hexdigest()[:12]
    card_rel = f"knowledge/cards/{slug}.md"
    card_path = root / card_rel

    md = [
        f"# {clean_title}",
        "",
        f"- **Category**: `{category}`",
        f"- **Type**: `{'pitfall' if pitfall else 'breakthrough'}`",
        f"- **Recorded**: `{time.strftime('%Y-%m-%d %H:%M:%S')}`",
    ]
    if clean_metric:
        md.append(f"- **Metric**: {clean_metric}")
    if clean_artifact:
        md.append(f"- **Artifact Ref**: `{clean_artifact}`")
    md += ["", "## Summary", "", clean_summary, ""]
    card_path.write_text("\n".join(md), encoding="utf-8")

    idx = _load_index(index_path)
    cards = [c for c in idx.get("cards", []) if c.get("id") != slug]
    entry = {
        "id": slug,
        "title": clean_title,
        "category": category,
        "pitfall": bool(pitfall),
        "metric": clean_metric,
        "path": card_rel,
        "updated_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
    }
    cards.append(entry)
    idx["cards"] = cards
    index_path.write_text(json.dumps(idx, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return entry


def search(query, root=ROOT):
    idx = _load_index(root / "knowledge" / "index.json")
    q = query.casefold()
    matches = []
    for c in idx.get("cards", []):
        card_file = root / c["path"]
        body = card_file.read_text(encoding="utf-8", errors="replace") if card_file.is_file() else ""
        if q in c["title"].casefold() or q in c["category"].casefold() or q in body.casefold():
            matches.append(c)
    return matches


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    ing = sub.add_parser("ingest")
    ing.add_argument("--title", required=True)
    ing.add_argument("--category", required=True)
    ing.add_argument("--summary", required=True)
    ing.add_argument("--metric", default="")
    ing.add_argument("--artifact", default="")
    ing.add_argument("--pitfall", action="store_true")

    sub.add_parser("list")
    srch = sub.add_parser("search")
    srch.add_argument("--query", required=True)

    args = p.parse_args()
    if args.cmd == "ingest":
        print(json.dumps(ingest(args.title, args.category, args.summary, args.metric, args.artifact, args.pitfall), ensure_ascii=False, indent=2))
    elif args.cmd == "list":
        print(json.dumps(_load_index(), ensure_ascii=False, indent=2))
    elif args.cmd == "search":
        print(json.dumps(search(args.query), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
