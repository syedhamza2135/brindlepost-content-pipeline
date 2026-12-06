#!/usr/bin/env python3
"""Brindlepost draft guardrail.

Checks LinkedIn post drafts before anyone can mark them ready for Dana's approval.
Standard library only, so it runs anywhere Python 3.9+ runs.

    python tools/guardrail.py part2-posts/drafts/post-01.md
    python tools/guardrail.py part2-posts/drafts/*.md --json

Exit code 0 = no blocking issues (warnings may remain), 1 = blocked.

What it blocks, and why:
  CLAIM   time-saved claims, customer counts, testimonials, named customers.
          The brief says no time-saved study exists and no customers may be
          named or invented. Dana's "10 hours a month" line is the main target.
  NUMBER  any number in the body that the draft's front matter does not declare
          as `illustrative` (advice like "a 20-minute call") or `sourced` (a
          market statistic with a URL that also appears in the research file).
          Numbers sitting next to "Brindlepost", "our users" etc. are blocked
          even if declared, because the company has no usable statistics.
  ANECDOTE invented specifics in first person: dated stories, named colleagues.
  AI-TELL words, phrases and structures from config/banlist.json.
  FORMAT  length, hook length, emoji, hashtags, engagement bait.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "config"
RESEARCH_FILE = ROOT / "part1-research" / "research.md"

NUM_WORDS = r"(?:(?:one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)(?:-(?:one|two|three|four|five|six|seven|eight|nine))?|hundred|thousand|dozens?)"
NUM = rf"(?:\d[\d,.]*|{NUM_WORDS})"


# --------------------------------------------------------------------------- io
def load_json(name: str) -> dict:
    path = CONFIG / name
    with path.open(encoding="utf-8") as fh:
        return json.load(fh)


def parse_draft(text: str) -> tuple[dict, str]:
    """Split a draft into front matter (simple YAML subset) and body."""
    meta: dict = {}
    body = text
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            raw = text[3:end].strip("\n")
            body = text[end + 4 :].lstrip("\n")
            key = None
            for line in raw.splitlines():
                if not line.strip() or line.strip().startswith("#"):
                    continue
                m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
                if m and not line.startswith((" ", "\t", "-")):
                    key, val = m.group(1), m.group(2).strip()
                    if val.startswith("[") and val.endswith("]"):
                        meta[key] = [v.strip().strip("'\"") for v in val[1:-1].split(",") if v.strip()]
                    elif val == "":
                        meta[key] = []
                    else:
                        meta[key] = val.strip("'\"")
                    continue
                m = re.match(r"^\s*-\s*(.+)$", line)
                if m and key is not None:
                    if not isinstance(meta.get(key), list):
                        meta[key] = []
                    meta[key].append(m.group(1).strip().strip("'\""))
    return meta, body


# ---------------------------------------------------------------------- helpers
def body_hash(body: str) -> str:
    import hashlib

    norm = "\n".join(line.rstrip() for line in body.strip().splitlines())
    return hashlib.sha256(norm.encode("utf-8")).hexdigest()[:16]


def sentences(text: str) -> list[str]:
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", text) if s.strip()]


def numeric_tokens(text: str) -> list[str]:
    """Digits-based numbers in the text, normalised (commas stripped)."""
    out = []
    text = re.sub(r"(?m)^\s*\d{1,2}[.)]\s", " ", text)  # list markers are not statistics
    for m in re.finditer(r"(?<![\w/])[$€£]?\d[\d,]*(?:\.\d+)?(?:%|k|m|x)?(?![\w/])", text, re.I):
        tok = m.group(0)
        core = re.sub(r"[^\d.]", "", tok).rstrip(".")
        if core:
            out.append(core)
    return out


def is_emoji(ch: str) -> bool:
    if ch in "‍️":
        return False
    cp = ord(ch)
    return (
        0x1F300 <= cp <= 0x1FAFF
        or 0x2600 <= cp <= 0x27BF
        or 0x1F000 <= cp <= 0x1F2FF
        or 0x2B00 <= cp <= 0x2BFF
    )


class Report:
    def __init__(self, path: str):
        self.path = path
        self.blocks: list[tuple[str, str]] = []
        self.warns: list[tuple[str, str]] = []

    def block(self, rule: str, msg: str):
        self.blocks.append((rule, msg))

    def warn(self, rule: str, msg: str):
        self.warns.append((rule, msg))

    @property
    def ok(self) -> bool:
        return not self.blocks

    def as_dict(self) -> dict:
        return {
            "file": self.path,
            "status": "pass" if self.ok else "blocked",
            "blocks": [{"rule": r, "message": m} for r, m in self.blocks],
            "warnings": [{"rule": r, "message": m} for r, m in self.warns],
        }

    def render(self) -> str:
        head = f"{'PASS' if self.ok else 'BLOCKED'}  {self.path}"
        lines = [head]
        for r, m in self.blocks:
            lines.append(f"  [BLOCK {r}] {m}")
        for r, m in self.warns:
            lines.append(f"  [warn  {r}] {m}")
        if self.ok and not self.warns:
            lines.append("  no issues")
        return "\n".join(lines)


# ----------------------------------------------------------------------- checks
def check_claims(body: str, facts: dict, meta: dict, rep: Report):
    low = body.lower()
    # 1. Time-saved claims (Dana's "10 hours a month" line and any variant).
    time_unit = r"(?:hours?|hrs?|minutes?|mins?|days?|weeks?)"
    patterns = [
        rf"\bsav(?:e|es|ed|ing)\b[^.!?\n]{{0,60}}\b{NUM}\s*{time_unit}",
        rf"\b{NUM}\s*{time_unit}\b[^.!?\n]{{0,60}}\bsav(?:e|es|ed|ing)\b",
        rf"\b{NUM}\s*{time_unit}\s+(?:a|per|every|each)\s+(?:month|week|quarter)\s+(?:back|saved)",
        rf"\b(?:cut|cuts|reduce|reduces|slash|slashes)\b[^.!?\n]{{0,40}}\bby\s+{NUM}\s*(?:%|percent|{time_unit})",
        # Vague versions with no number (added after the test suite caught "save you hours every month").
        r"\bsav(?:e|es|ed|ing)\s+(?:you|founders|funds|teams|them|us|your team)\s+(?:hours|days|weeks)\b",
        r"\b(?:hours|days|weeks)\s+back\s+(?:every|each|a|per)\s+(?:month|week|quarter)\b",
    ]
    for p in patterns:
        for m in re.finditer(p, low):
            rep.block("CLAIM", f'time-saved claim "{body[m.start():m.end()].strip()}": no time-saved study exists (brief, "Facts you may use")')
    for phrase in facts.get("banned_claims", []):
        if phrase.lower() in low:
            rep.block("CLAIM", f'banned claim "{phrase}"')
    # 2. Customer counts and adoption numbers.
    who = r"(?:customers?|clients?|users?|founders|funds|companies|startups|teams|investors)"
    for m in re.finditer(rf"\b{NUM}\+?\s*(?:{who})\b[^.!?\n]{{0,40}}\b(?:use|using|trust|rely|signed|joined|switched|love|on brindlepost)", low):
        rep.block("CLAIM", f'adoption or customer count "{body[m.start():m.end()].strip()}"')
    for m in re.finditer(rf"\b(?:our|brindlepost(?:'s)?)\s+(?:customers?|clients?|users?)\b", low):
        rep.block("CLAIM", f'reference to Brindlepost customers/users "{body[m.start():m.end()]}": none may be named or described')
    for m in re.finditer(r"\b(?:one|a|another) (?:of our )?(?:customers?|clients?|users?)\b\s+(?:told|said|wrote|shared|asked)", low):
        rep.block("CLAIM", f'customer anecdote "{body[m.start():m.end()]}"')
    for m in re.finditer(r"\b(?:testimonial|case study|five-star|5-star review)s?\b", low):
        rep.block("CLAIM", f'testimonial reference "{body[m.start():m.end()]}"')
    # 2b. Statistics written in words, and outcome claims about the product.
    #     (Added after the independent review: "Seventy percent of seed founders..." and
    #     "Brindlepost cut update time in half" both passed the digit-based checks.)
    decl = []
    for k in ("illustrative", "sourced"):
        v = meta.get(k) or []
        decl += v if isinstance(v, list) else [str(v)]
    declared = " ".join(decl).lower()
    word_stats = [
        rf"\b{NUM}\s+(?:percent|per cent)\b",
        rf"\b{NUM}\s+(?:in|out of)\s+(?:every\s+)?{NUM}\b",
        r"\b(?:half|a third|a quarter|two thirds|three quarters|the majority|nine out of ten)\s+of\s+(?:all\s+)?(?:seed\s+|early-stage\s+)?(?:founders|funds|investors|startups|companies|lps|partners|vcs|managers|users|customers)\b",
    ]
    for p in word_stats:
        for m in re.finditer(p, low):
            if m.group(0) not in declared:
                rep.block("NUMBER", f'statistic written in words "{body[m.start():m.end()]}": declare it as sourced (with a URL) or illustrative, or remove it')
    outcome = re.compile(r"\b(?:faster|quicker|in half|cut|cuts|reduce[sd]?|double[sd]?|triple[sd]?|boost(?:s|ed)?|improve[sd]?|increase[sd]?|more replies|higher (?:open|reply|response))\b", re.I)
    for s in sentences(body):
        if re.search(r"\bbrindlepost\b|\b(?:our|the) (?:product|tool|app)\b", s, re.I) and outcome.search(s):
            rep.block("CLAIM", f'outcome claim about the product: "{s[:90]}". No study of outcomes exists (brief)')
    # 3. Quotes attributed to someone (invented quotes).
    for m in re.finditer(r"[\"“][^\"”\n]{12,}[\"”]\s*(?:[-–—]\s*[A-Z][a-z]+|,?\s*(?:said|says|told me|wrote)\b)", body):
        rep.block("CLAIM", f"attributed quote: {m.group(0)[:70]}...")


def check_numbers(body: str, meta: dict, rep: Report):
    declared_ill = meta.get("illustrative", []) or []
    declared_src = meta.get("sourced", []) or []
    if isinstance(declared_ill, str):
        declared_ill = [declared_ill]
    if isinstance(declared_src, str):
        declared_src = [declared_src]
    allowed = set()
    for entry in declared_ill:
        allowed.update(numeric_tokens(entry))
    research = RESEARCH_FILE.read_text(encoding="utf-8") if RESEARCH_FILE.exists() else ""
    for entry in declared_src:
        urls = re.findall(r"https?://\S+", entry)
        if not urls:
            rep.block("NUMBER", f'sourced number without a URL: "{entry}"')
            continue
        for u in urls:
            if research and u.rstrip(").,") not in research:
                rep.block("NUMBER", f"source {u} is not in part1-research/research.md: every statistic must trace to the research file")
        allowed.update(numeric_tokens(re.sub(r"https?://\S+", "", entry)))
    seen = set()
    for tok in numeric_tokens(body):
        if tok in allowed or tok in seen:
            continue
        seen.add(tok)
        rep.block("NUMBER", f'"{tok}" is not declared. Add it to front matter as illustrative (advice) or sourced (market stat + URL), or remove it')
    # Numbers about the company are never allowed.
    company = re.compile(r"\b(?:brindlepost|our (?:users|customers|founders|funds|clients)|people using (?:it|brindlepost)|funds using|founders using)\b", re.I)
    for s in sentences(body):
        if company.search(s) and (numeric_tokens(s) or re.search(rf"\b{NUM_WORDS}\b", s, re.I)):
            nums = numeric_tokens(s)
            if nums or re.search(r"\b(?:percent|times faster|x faster)\b", s, re.I):
                rep.block("NUMBER", f'number in a sentence about Brindlepost or its users: "{s[:90]}"')


def check_anecdotes(body: str, meta: dict, rep: Report):
    # Dates that belong to a declared, sourced statistic are allowed. (Added after the
    # first real run blocked "in 2025" in post-3, which is Carta's data year, not a story.)
    src = meta.get("sourced", []) or []
    sourced_text = " ".join(src) if isinstance(src, list) else str(src)
    months = r"(?:January|February|March|April|May|June|July|August|September|October|November|December)"
    for m in re.finditer(rf"\b(?:in|on|last|back in)\s+{months}(?:\s+\d{{4}})?\b|\bin (?:19|20)\d\d\b", body):
        if re.search(r"(?:19|20)\d\d", m.group(0)) and re.search(r"(?:19|20)\d\d", m.group(0)).group(0) in sourced_text:
            continue
        rep.block("ANECDOTE", f'dated story "{m.group(0)}": the brief allows no invented dates or outcomes')
    for m in re.finditer(r"\bmy (?:friend|colleague|cofounder|co-founder|investor|board member|CEO|boss|partner|client)\s+[A-Z][a-z]+", body):
        rep.block("ANECDOTE", f'named person in a first-person story "{m.group(0)}"')
    # Unnamed hearsay and story openers (added after the independent review).
    hearsay = [
        r"\b(?:a|one|another)\s+(?:founder|partner|investor|gp|lp|cfo|ceo|operator|client|customer|friend)\s+(?:i|we)\s+(?:worked|spoke|talked|met|know|knew)\b",
        r"\b(?:told|showed|emailed|messaged|asked)\s+me\b",
        r"\bi\s+(?:worked|spoke|talked)\s+with\s+(?:a|one|an)\b",
        r"\b(?:last|this past)\s+(?:spring|summer|autumn|fall|winter|year|week|quarter)\b",
    ]
    for p in hearsay:
        for m in re.finditer(p, body, re.I):
            sent = next((s for s in sentences(body) if m.group(0) in s), "")
            if "launched" in sent.lower():  # the brief's own fact: "launched publicly last spring"
                continue
            rep.block("ANECDOTE", f'story or hearsay "{m.group(0)}": the brief allows no invented anecdotes')
    for m in re.finditer(r"\b(?:at|for) [A-Z][A-Za-z]+(?: [A-Z][A-Za-z]+)? \((?:a|an|the) ", body):
        rep.warn("ANECDOTE", f'possible named company "{m.group(0)}"')


def check_named_firms(body: str, meta: dict, rep: Report):
    """Block named funds/companies unless the draft declares them as sourced.
    Added after the first test run: the guardrail let 'Northwind Ventures' through."""
    sourced = " ".join(meta.get("sourced", []) or []) if isinstance(meta.get("sourced"), list) else str(meta.get("sourced", ""))
    pat = r"\b(?:[A-Z][a-z]+\s){1,3}(?:Ventures|Capital|Partners|VC|Fund|Labs|Inc\.?|LLC|Ltd)\b"
    for m in re.finditer(pat, body):
        name = m.group(0).strip()
        if name.split()[0] in ("The", "A", "Our", "Your", "My", "Every", "Each"):
            continue
        if name not in sourced:
            rep.block("CLAIM", f'named firm "{name}": posts may not name or invent customers or funds')


def check_ai_tells(body: str, ban: dict, rep: Report):
    low = body.lower()
    for w in ban.get("words_hard", []):
        if re.search(rf"\b{re.escape(w.lower())}\b", low):
            rep.block("AI-TELL", f'banned word "{w}"')
    for w in ban.get("words_soft", []):
        if re.search(rf"\b{re.escape(w.lower())}\b", low):
            rep.warn("AI-TELL", f'overused word "{w}": keep only if it is the plainest word')
    for p in ban.get("phrases_hard", []):
        m = re.search(p, body, re.I | re.M)
        if m:
            rep.block("AI-TELL", f'banned phrase "{m.group(0).strip()[:60]}"')
    for p in ban.get("phrases_soft", []):
        m = re.search(p, body, re.I | re.M)
        if m:
            rep.warn("AI-TELL", f'stock phrase "{m.group(0).strip()[:60]}"')
    for st in ban.get("structures", []):
        rx = st.get("regex")
        if not rx:
            continue
        try:
            m = re.search(rx, body, re.I | re.M)
        except re.error:
            continue
        if m:
            (rep.block if st.get("severity") == "block" else rep.warn)(
                "AI-TELL", f'{st.get("id")}: {st.get("description", "")[:70]} -> "{m.group(0).strip()[:50]}"'
            )
    # Built-in structural heuristics (independent of the JSON file).
    if "—" in body:
        rep.block("AI-TELL", f"em dash used {body.count(chr(0x2014))}x: rewrite with a full stop, comma or colon")
    if re.search(r"\s–\s", body):
        rep.warn("AI-TELL", "spaced en dash used as a dash")
    paras = [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip()]
    run = best = 0
    for p in paras:
        one_liner = len(sentences(p)) == 1 and len(p.split()) <= 14 and not p.lstrip().startswith(("-", "*", "1", "2", "3", "4", "5"))
        run = run + 1 if one_liner else 0
        best = max(best, run)
    if best >= 4:
        rep.warn("AI-TELL", f"{best} one-line paragraphs in a row (broetry stack)")
    first = paras[0] if paras else ""
    if first.endswith("?") and len(first.split()) <= 14:
        rep.warn("AI-TELL", "opens with a short rhetorical question")
    bold_bullets = len(re.findall(r"^\s*[-*•]\s*\*\*[^*]+\*\*\s*[:.\-]", body, re.M))
    if bold_bullets >= 2:
        rep.warn("AI-TELL", "bullets with bold inline headers")


def check_format(body: str, meta: dict, rules: dict, rep: Report):
    text = body.strip()
    is_comment = meta.get("kind") == "comment"
    n = len(text)
    lo, hi = rules["length_chars"]
    if not is_comment and (n < lo or n > hi):
        rep.block("FORMAT", f"{n} characters; keep posts between {lo} and {hi}")
    first_line = text.splitlines()[0] if text else ""
    if not is_comment and len(first_line) > rules["hook_max_chars"]:
        rep.warn("FORMAT", f"hook line is {len(first_line)} chars; LinkedIn cuts off around {rules['hook_max_chars']} before 'see more'")
    emojis = [c for c in text if is_emoji(c)]
    if len(emojis) > rules["max_emoji"]:
        rep.block("FORMAT", f"{len(emojis)} emoji; Dana's voice allows {rules['max_emoji']}")
    tags = re.findall(r"(?<!\w)#[A-Za-z]\w+", text)
    if len(tags) > rules["max_hashtags"]:
        rep.block("FORMAT", f"{len(tags)} hashtags; max {rules['max_hashtags']}")
    if re.search(r"https?://", text):
        rep.warn("FORMAT", "link in the post body; put links in the first comment")
    # Engagement bait. Added after the first test run: "Agree? Drop a 🔥 in the comments!" slipped past
    # the ban-list regexes because the emoji is not a word character.
    for m in re.finditer(r"(?:^|[.!?]\s+)(?:agree|thoughts|right|am i wrong|who else)\s*\?|\b(?:drop|leave|comment)\s+(?:a|an|your)?\s*\S{1,12}\s+(?:in the comments|below)\b", text, re.I | re.M):
        rep.block("FORMAT", f'engagement bait "{m.group(0).strip()}": LinkedIn demotes it and it invites the wrong replies')
    if re.search(r"^\s*(?:\d+|ten|seven|five)\s+(?:lessons|things|ways|tips|mistakes)\b", text, re.I | re.M):
        rep.block("FORMAT", 'numbered listicle opener ("N lessons/things/ways"): Dana dislikes these')
    # Gated, lead-magnet closings ("reply and I'll send you the template"). Added after Hamza judged
    # them too cheap for a B2B audience; research: comment-gated posts lost reach in 2026 and read as bait.
    gated = [
        r"\b(?:reply|dm|message|comment|email)\b(?:\s+me)?[^.\n]{0,40}\b(?:and|for)\s+(?:i'?ll|i will|we'?ll)\s+(?:send|share|dm)\b",
        r"\b(?:reply|message me|dm me|comment)\b[^.\n]{0,30}\bif you(?:'d| would)? (?:like|want) (?:the|my|a)\s+(?:[\w-]+\s+){0,2}(?:template|checklist|guide|list|tracker|format|playbook|messages)\b",
        r"\bif you(?:'d| would)? (?:like|want) (?:the|my|a|an) [^.\n]{0,40}(?:template|checklist|guide|list|tracker|format|playbook|messages)[^.\n]{0,40}\b(?:reply|message me|dm me|comment)\b",
        r"\b(?:want|like) (?:the|my) (?:one-page )?(?:template|checklist|guide|list|tracker|format|playbook)\?",
    ]
    if not is_comment:
        for p in gated:
            m = re.search(p, text, re.I)
            if m:
                rep.block("FORMAT", f'gated offer "{m.group(0).strip()}": give the asset openly (first comment) and close with one specific question instead')
        paras = [x.strip() for x in re.split(r"\n\s*\n", text) if x.strip()]
        last = paras[-1] if paras else ""
        if not ((last.endswith("?") and len(last.split()) >= 8) or "first comment" in text.lower()):
            rep.warn("FORMAT", "no closing ask: end on one specific question for the target reader, or point to the asset in the first comment")
    status = meta.get("status", "draft")
    if status == "ready-for-dana":
        expected = body_hash(body)
        if not meta.get("approved_by") or meta.get("approval_hash") != expected:
            rep.block("STATUS", "marked ready-for-dana, but the approval hash does not match the text: it was edited after approval or marked by hand. Re-run tools/approve.py")
    elif status not in ("draft", "revise"):
        rep.block("STATUS", f'status "{status}" set by hand; only tools/approve.py may mark a draft ready')


def check_meta(meta: dict, rep: Report):
    keys = ("id",) if meta.get("kind") == "comment" else ("id", "audience", "topic")
    for key in keys:
        if not meta.get(key):
            rep.block("META", f"front matter is missing `{key}`")
    if meta.get("audience") and meta["audience"] not in ("funds", "founders", "both"):
        rep.block("META", f'audience must be funds, founders or both, not "{meta["audience"]}"')


def check_file(path: Path) -> Report:
    rep = Report(str(path))
    text = unicodedata.normalize("NFC", path.read_text(encoding="utf-8"))
    meta, body = parse_draft(text)
    facts = load_json("facts.json")
    ban = load_json("banlist.json")
    check_meta(meta, rep)
    check_claims(body, facts, meta, rep)
    check_numbers(body, meta, rep)
    check_anecdotes(body, meta, rep)
    check_named_firms(body, meta, rep)
    check_ai_tells(body, ban, rep)
    check_format(body, meta, facts["format_rules"], rep)
    # de-duplicate while keeping order
    rep.blocks = list(dict.fromkeys(rep.blocks))
    rep.warns = list(dict.fromkeys(rep.warns))
    if rep.blocks:
        log_failure(rep)
    return rep


def log_failure(rep: Report):
    """Every block is appended to logs/guardrail-failures.log, so failures leave a record."""
    import datetime as dt
    import os

    if os.environ.get("BRINDLE_NO_LOG"):
        return
    try:
        log = ROOT / "logs" / "guardrail-failures.log"
        log.parent.mkdir(exist_ok=True)
        with log.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps({
                "at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                "file": Path(rep.path).name,
                "blocks": [f"{r}: {m}" for r, m in rep.blocks],
            }, ensure_ascii=False) + "\n")
    except OSError:
        pass


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Lint Brindlepost post drafts")
    ap.add_argument("files", nargs="+")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    args = ap.parse_args(argv)
    reports = []
    for f in args.files:
        p = Path(f)
        if p.is_dir():
            reports += [check_file(x) for x in sorted(p.glob("*.md"))]
        else:
            reports.append(check_file(p))
    if args.json:
        print(json.dumps([r.as_dict() for r in reports], indent=2))
    else:
        print("\n\n".join(r.render() for r in reports))
        blocked = sum(not r.ok for r in reports)
        print(f"\n{len(reports)} checked, {blocked} blocked, {len(reports) - blocked} passed")
    return 0 if all(r.ok for r in reports) else 1


if __name__ == "__main__":
    sys.exit(main())
