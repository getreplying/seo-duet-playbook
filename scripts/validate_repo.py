#!/usr/bin/env python3
"""Fail-closed, dependency-free structural checks for this instruction-only repo."""
import argparse
import hashlib
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote, urlsplit

SKILLS = {
    "seo-client-call-prep", "post-call-handoff", "seo-content-brief",
    "exec-seo-update", "seo-workflow-checkpoint", "knowledge-to-delivery",
    "deliverable-qa", "client-file-management", "franco-document-design",
    "franco-spreadsheet-design", "franco-presentation-design",
}
REQUIRED = {
    "README.md", "PLAYBOOK.md", "SECURITY.md", ".gitignore",
    ".github/workflows/qa.yml", "scripts/validate_repo.py",
    "tests/test_validation.py", "tests/README.md",
    "templates/_client-card-template.md",
    "roles/front-facing-strategist.md", "roles/content-strategist.md",
    "roles/technical-seo.md",
} | {f"skills/{name}/SKILL.md" for name in SKILLS}
# Review any template change before updating this blank-template fingerprint.
BLANK_CARD_SHA256 = "0a6fa2577e1034725ce245ac9b45295ed01d502cd71f7674eb2f2ef258f04ede"
SECRET_PATTERNS = [
    r"\bgh[pousr]_[A-Za-z0-9]{20,}\b",
    r"\bgithub_pat_[A-Za-z0-9_]{20,}\b",
    r"\bsk-(?:ant-|proj-)?[A-Za-z0-9_-]{20,}\b",
    r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b",
    r"\bAIza[A-Za-z0-9_-]{30,}\b",
    r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b",
    r"-----BEGIN (?:[A-Z ]+ )?PRIVATE KEY-----",
    r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\b",
    r"^\s*(?:api[_ -]?key|password|secret|access[_ -]?token)\s*[:=]\s*[\"']?[A-Za-z0-9_/-]{16,}",
]
SECRET = re.compile("|".join(f"(?:{p})" for p in SECRET_PATTERNS), re.I | re.M)
PRIVATE_LINK = re.compile(
    r"https?://(?:[\w.-]+\.slack\.com/archives/|(?:app\.|www\.)?notion\.(?:com|so)/[^\s)]+|docs\.google\.com/(?:document|spreadsheets|presentation)/d/|drive\.google\.com/(?:file/d/|drive/folders/)|[\w.-]+\.sharepoint\.com/)",
    re.I,
)
LOCAL_PATH = re.compile(r"(?:/(?:Users|home)/[A-Za-z0-9_.-]+|[A-Z]:\\Users\\[A-Za-z0-9_.-]+)")
LINK = re.compile(r"!?\[[^\]\n]+\]\(([^)\n]+)\)")


def tracked_paths(root):
    """Use tracked paths for a checkout, or all non-cache files in an export."""
    if (root / ".git").exists():
        raw = subprocess.check_output(["git", "-C", str(root), "ls-files", "-z"])
        return {p.decode("utf-8") for p in raw.split(b"\x00") if p}
    return {
        p.relative_to(root).as_posix()
        for p in root.rglob("*")
        if (p.is_file() or p.is_symlink())
        and not set(p.relative_to(root).parts) & {"__pycache__", ".pytest_cache", ".git"}
    }


def check_frontmatter(path, content):
    lines = content.splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        return ["missing frontmatter"]
    end = lines.index("---", 1)
    fields = {}
    errors = []
    for line in lines[1:end]:
        match = re.fullmatch(r"(name|description): (.+)", line)
        if not match or match[1] in fields:
            errors.append("invalid or duplicate frontmatter field")
            continue
        fields[match[1]] = match[2]
    name = fields.get("name", "")
    desc = fields.get("description", "")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64:
        errors.append("invalid skill name")
    if name != Path(path).parent.name:
        errors.append("skill name does not match folder")
    if not desc.strip() or len(desc) > 1024:
        errors.append("description must contain 1–1024 characters")
    # This repository uses single-line, plain YAML scalars only.
    if re.search(r":\s|\s#", desc) or desc[:1] in "[]{}&*!|>%"+chr(39)+chr(34)+"@"+chr(96):
        errors.append("description is not a supported plain YAML scalar")
    if not any(line.startswith("# ") for line in lines[end + 1:]):
        errors.append("missing skill body heading")
    return errors


def anchor_exists(target, anchor):
    slug = lambda text: re.sub(r"[^\w\s-]", "", text.lower()).replace(" ", "-")
    used = {}
    for line in target.splitlines():
        match = re.match(r"^#{1,6}\s+(.+?)\s*#*\s*$", line)
        if match:
            base = slug(match[1])
            n = used.get(base, 0)
            used[base] = n + 1
            if anchor == (base if n == 0 else f"{base}-{n}"):
                return True
    return False


def check_links(path, content, texts):
    errors = []
    for match in LINK.finditer(content):
        dest = match[1].strip()
        parsed = urlsplit(dest)
        if parsed.scheme or parsed.netloc:
            if parsed.scheme not in {"https", "http", "mailto"}:
                errors.append("unsupported link scheme")
            continue
        if parsed.path.startswith("/"):
            errors.append("absolute local link")
            continue
        # Normalize POSIX path without allowing traversal outside the repo.
        parts = list(Path(path).parent.parts)
        for part in unquote(parsed.path).split("/"):
            if part == "..":
                if not parts:
                    errors.append("relative link escapes repository")
                    break
                parts.pop()
            elif part not in {"", "."}:
                parts.append(part)
        else:
            target = "/".join(parts) if parsed.path else path
            if target not in texts:
                errors.append("broken relative link")
            elif parsed.fragment and not anchor_exists(texts[target], unquote(parsed.fragment)):
                errors.append("broken relative heading anchor")
    return errors


def validate(root, paths=None):
    root = root.resolve()
    paths = set(paths) if paths is not None else tracked_paths(root)
    errors = []
    missing = REQUIRED - paths
    if missing:
        errors.extend(f"{p}: required file missing" for p in sorted(missing))
    # Do not emit unknown filenames or matched secret strings in public CI logs.
    if paths - REQUIRED:
        errors.append(f"{len(paths - REQUIRED)} unexpected tracked path(s); names withheld; inspect locally")
    texts = {}
    for path in sorted(paths & REQUIRED):
        file = root / path
        if file.is_symlink() or not file.is_file() or not file.resolve().is_relative_to(root):
            errors.append(f"{path}: not a regular in-repo file")
            continue
        try:
            body = file.read_text(encoding="utf-8")
        except (UnicodeError, OSError):
            errors.append(f"{path}: unreadable UTF-8 text")
            continue
        texts[path] = body
        if path == "templates/_client-card-template.md" and hashlib.sha256(body.encode()).hexdigest() != BLANK_CARD_SHA256:
            errors.append(f"{path}: blank template modified; confirm it contains no populated client information before updating the fingerprint")
        for line_number, line in enumerate(body.splitlines(), 1):
            for pattern, name in [(SECRET, "possible credential"), (PRIVATE_LINK, "private-workspace link"), (LOCAL_PATH, "absolute user path")]:
                if pattern.search(line):
                    errors.append(f"{path}:{line_number}: {name}; value withheld")
        if path.startswith("skills/"):
            errors.extend(f"{path}: {err}" for err in check_frontmatter(path, body))
    for path, body in texts.items():
        if path.endswith(".md"):
            errors.extend(f"{path}: {err}" for err in check_links(path, body, texts))
    for catalog in ("README.md", "PLAYBOOK.md"):
        for skill in sorted(SKILLS):
            if f"](skills/{skill}/SKILL.md)" not in texts.get(catalog, ""):
                errors.append(f"{catalog}: missing skill link for {skill}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    errors = validate(args.root)
    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1
    print(f"PASS: {len(REQUIRED)} allowlisted files, {len(SKILLS)} skill definitions, relative links/anchors and selected sensitive-data patterns.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
