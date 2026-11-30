"""Docs must not be published with unfilled template placeholders."""
import glob
import re


def test_no_unfilled_placeholders():
    bad = []
    for f in ["README.md", "CHANGELOG.md"] + glob.glob("docs/*.md") + glob.glob("ml/*.md"):
        for n, line in enumerate(open(f), 1):
            if re.search(r"\{[a-z_]+\[['\"]", line):
                bad.append(f"{f}:{n}")
    assert not bad, bad
