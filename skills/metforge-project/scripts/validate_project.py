#!/usr/bin/env python3
"""Read-only structure and link checks for a MetForge research project."""

import argparse
import os
import re
from pathlib import Path
from typing import NamedTuple
from urllib.parse import unquote, urlsplit


class Finding(NamedTuple):
    level: str
    file: str
    line: int
    message: str


HEADING = re.compile(r"^ {0,3}#{1,6}\s+(.+?)(?:\s+#+)?\s*$")
HEADING_ANCHOR = re.compile(r"\s+\{#([^\s{}]+)(?:\s+[^{}]*)?\}$")
ENTRY_ID = re.compile(r"^(?:\[?\d{4}-\d{2}-\d{2}\]?\s*[·|:：—–-]?\s*)?\[?(D\d+)\b", re.I)
ANCHOR = re.compile(r"""<a\b[^>]*?\s(?:id|name)\s*=\s*(?:"([^"]+)"|'([^']+)'|([^\s/>]+))[^>]*>""", re.I)
FENCE = re.compile(r"^ {0,3}(```+|~~~+)(.*)$")
LINK = re.compile(
    r'!?\[(?P<label>[^\]\n]*)\]\(\s*(?:<(?P<angle>[^>\n]+)>|(?P<bare>[^\s()]+))'
    r'''(?:\s+["'][^"'\n]*["'])?\s*\)'''
)
INLINE_CODE = re.compile(r"`+[^`\n]*`+")
STATUS = re.compile(
    r"(?:^|[·|｜])\s*(?:[-*+]\s+)?(?:\*\*)?(?:文档状态|状态|document status|status)"
    r"\s*(?:\*\*)?[:：]\s*(?:\*\*)?\s*([^\s·|｜*，。]+)", re.I
)
LOCAL_EVIDENCE = re.compile(
    r"^\s*(?:[-*+]\s+)?(?:\*\*)?(?:已核验的本地证据|local evidence verified)(?=[\s:*：]|$)", re.I
)
WINDOWS_PATH = re.compile(r"^(?:[a-zA-Z]:[/\\]|\\\\)")
HPC_ROOTS = ("/gws/", "/badc/", "/home/users/", "/group_workspaces/", "/work/",
             "/scratch/", "/pscratch/", "/lustre/", "/gpfs/")


def active_lines(document):
    """Yield line numbers and Markdown outside fenced examples."""
    fence = None
    for number, line in enumerate(document.splitlines(), 1):
        marker = FENCE.match(line)
        if fence is not None:
            if (marker and marker[1][0] == fence[0]
                    and len(marker[1]) >= len(fence) and not marker[2].strip()):
                fence = None
        elif marker:
            fence = marker[1]
        else:
            yield number, line


def log_index(lines, findings):
    """Index explicit anchors, heading fragments, and stable D identifiers."""
    fragments = set()
    explicit = set()
    heading_anchors = {}
    heading_entries = {}
    entries = []
    nonblank = [(number, line) for number, line in lines if line.strip()]

    for number, line in nonblank:
        heading = HEADING.match(line)
        if heading is None:
            continue
        title = heading[1]
        custom_anchor = HEADING_ANCHOR.search(title)
        if custom_anchor:
            heading_anchors[number] = custom_anchor[1]
            title = title[:custom_anchor.start()]
        title = LINK.sub(lambda link: link["label"], title)
        title = re.sub(r"<[^>]+>", "", title)
        slug = re.sub(r"[^\w -]", "", title.lower()).strip().replace(" ", "-")
        fragment = slug
        suffix = 0
        while fragment in fragments:
            suffix += 1
            fragment = f"{slug}-{suffix}"
        fragments.add(fragment)
        stable_id = ENTRY_ID.match(title)
        if stable_id:
            heading_entries[number] = stable_id[1].casefold()
            entries.append((number, stable_id[1].casefold()))

    for index, (number, line) in enumerate(nonblank):
        anchors = [next(value for value in anchor.groups() if value is not None)
                   for anchor in ANCHOR.finditer(line)]
        if number in heading_anchors:
            anchors.append(heading_anchors[number])
        for name in anchors:
            stable_id = name.casefold() if re.fullmatch(r"D\d+", name, re.I) else None
            key = stable_id or name
            if key in explicit:
                findings.append(Finding("ERROR", "log.md", number, f"duplicate log anchor #{name}"))
            explicit.add(key)
            fragments.add(name)
            # A D-id anchor directly beside its own heading is the same entry.
            nearby = nonblank[max(0, index - 1):index + 2]
            if stable_id and not any(heading_entries.get(row[0]) == stable_id for row in nearby):
                entries.append((number, stable_id))

    seen = set()
    for number, stable_id in sorted(entries):
        if stable_id in seen:
            findings.append(Finding("ERROR", "log.md", number, f"duplicate log entry {stable_id.upper()}"))
        seen.add(stable_id)
    return fragments, seen


def check_log_link(document, number, destination, log, fragments, entries, findings):
    try:
        target = urlsplit(destination)
    except ValueError:
        return
    if target.scheme or target.netloc or not target.fragment:
        return
    path = document.parent / unquote(target.path) if target.path else document
    if Path(os.path.normpath(path)) != log:
        return
    fragment = unquote(target.fragment)
    if fragment in fragments:
        return
    if fragment.casefold() in entries:
        level, message = "WARNING", "entry exists but its link needs a matching anchor"
    else:
        level, message = "ERROR", "missing log anchor or entry"
    findings.append(Finding(level, document.name, number, f"{message} #{fragment}"))


def check_evidence(document, number, destination, findings):
    def report(level, message):
        findings.append(Finding(level, document.name, number, f"{message}: {destination}"))

    if WINDOWS_PATH.match(destination):
        path_text = unquote(destination)
    else:
        try:
            url = urlsplit(destination)
        except ValueError:
            report("UNVERIFIED", "unreadable evidence locator")
            return
        if (url.scheme not in ("", "file") or (url.netloc and url.netloc != "localhost")
                or destination.startswith("//")):
            report("UNVERIFIED", "external evidence locator")
            return
        path_text = unquote(url.path)
        if os.name == "nt" and url.scheme == "file" and WINDOWS_PATH.match(path_text[1:]):
            path_text = path_text[1:]

    if not path_text:
        report("WARNING", "evidence declaration has no file path")
        return
    foreign_path = (WINDOWS_PATH.match(path_text) and os.name != "nt"
                    or path_text.startswith("/") and os.name == "nt")
    if foreign_path:
        report("UNVERIFIED", "path may belong to another host")
        return

    try:
        (document.parent / path_text).stat()
    except (FileNotFoundError, NotADirectoryError):
        if path_text.startswith(HPC_ROOTS):
            report("UNVERIFIED", "HPC path cannot be checked here")
        else:
            report("ERROR", "declared local evidence path is missing")
    except (OSError, ValueError):
        report("UNVERIFIED", "evidence path cannot be checked here")


def validate(project):
    project = Path(project).absolute()
    project = Path(os.path.normpath(project))
    findings = []
    documents = {}
    for name in ("proj.md", "log.md"):
        path = project / name
        try:
            documents[name] = list(active_lines(path.read_text(encoding="utf-8-sig")))
        except FileNotFoundError:
            findings.append(Finding("ERROR", name, 0, "required file is missing"))
        except (OSError, UnicodeError) as error:
            findings.append(Finding("ERROR", name, 0, f"cannot read required file ({error})"))

    if "proj.md" in documents:
        state = next(((line, STATUS.search(text)) for line, text in documents["proj.md"]
                      if STATUS.search(text)), None)
        if state is None:
            findings.append(Finding("WARNING", "proj.md", 0, "no explicit document status (legacy format accepted)"))
        elif state[1][1].casefold() not in ("draft", "confirmed", "草案", "确认", "已确认"):
            findings.append(Finding("WARNING", "proj.md", state[0], f"unrecognized document status {state[1][1]!r}"))

    log = project / "log.md"
    fragments, entries = log_index(documents.get(log.name, []), findings)
    for name, lines in documents.items():
        for number, text in lines:
            links = list(LINK.finditer(INLINE_CODE.sub("", text)))
            local_evidence = LOCAL_EVIDENCE.match(text)
            if local_evidence and not links:
                findings.append(Finding("WARNING", name, number, "use a Markdown link for existing local evidence"))
            for link in links:
                destination = link["angle"] or link["bare"]
                if log.name in documents:
                    check_log_link(project / name, number, destination, log, fragments, entries, findings)
                if local_evidence:
                    check_evidence(project / name, number, destination, findings)
    return findings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="directory containing proj.md and log.md")
    parser.epilog = "Exit 1 for errors. Warnings and unverified sources do not fail the check."
    project = parser.parse_args().project
    findings = validate(project)
    for finding in findings:
        location = f"{finding.file}:{finding.line}" if finding.line else finding.file
        print(f"{finding.level} {location}: {finding.message}")
    if not findings:
        print("OK: project documents and declared links")
    return int(any(finding.level == "ERROR" for finding in findings))


if __name__ == "__main__":
    raise SystemExit(main())
