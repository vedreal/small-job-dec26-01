#!/usr/bin/env python3
"""Write the shift entry (<=1000 chars) to /output/entry.txt.

Parts, in order: company, job, first work, first score + lead's ask,
revised work, last score + lead's last word. Stdlib only, no network.
Locally (no /output), falls back to ./entry.txt and prints the text.
"""
import os
import sys

ENTRY = """COMPANY: SealedPage sells an offline, encrypted notebook for people who trust no cloud.
JOB: Rewrite our three error messages so a user in trouble can recover alone; there is no support desk to call.
WORK:
- Incorrect PIN. Please try again.
- Storage full. Please delete something.
- Backup damaged. Restore failed.
SHIFT LEAD (62/100): Every line names the failure and stops. Say what is still safe, and give the next step.
WORK, AGAIN:
- That PIN didn't open it. Your notes are untouched; check each digit and retry, or use your recovery phrase.
- No room to save, but your draft is still open. Delete a large attachment, then tap Save again.
- This backup file is damaged, and nothing was overwritten. Choose an older backup, or cancel and keep your current notes.
SHIFT LEAD (93/100): Failure, safety, next step, every time. You're hired."""


def validate(text):
    assert 1 <= len(text) + 1 <= 1000, len(text) + 1
    assert "http" not in text
    order = ["COMPANY:", "JOB:", "WORK:", "SHIFT LEAD (62/100):",
             "WORK, AGAIN:", "SHIFT LEAD (93/100):"]
    pos = [text.index(mark) for mark in order]
    assert pos == sorted(pos), pos
    return text


def main():
    text = validate(ENTRY)
    out = os.environ.get("ENTRY_OUT")
    if not out:
        out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(text)
    print(f"\n[{len(text) + 1} chars incl. newline -> {out}]", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
