#!/usr/bin/env python3
"""Self-check for fixqueue.merged and judge.HARNESS_FAIL: python3 -I scripts/test_fixqueue.py (exits non-zero on failure)."""
import os, subprocess, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fixqueue  # noqa: E402
import judge  # noqa: E402

# A squash/rebase merge is recognised by the whole branch name or fingerprint, never by a longer name.
repo = tempfile.mkdtemp()
git = lambda *a: subprocess.run(["git", "-C", repo, *a], check=True, capture_output=True, text=True).stdout.strip()
git("init", "-q", "-b", "main")
git("-c", "user.email=t@example.com", "-c", "user.name=t", "commit", "-q", "--allow-empty",
    "-m", "Merge branch 'x/fix-sql-injection'", "-m", "closes fp-1234567")
row = lambda branch, fp: {"Branch / PR": f"`{branch}`", "Fingerprint": fp}
assert fixqueue.merged(repo, "main", row("x/fix-sql", "fp-123")) is None
assert fixqueue.merged(repo, "main", row("x/fix-sql-injection", "")) == git("rev-parse", "--short", "HEAD")
git("-c", "user.email=t@example.com", "-c", "user.name=t", "commit", "-q", "--allow-empty",
    "-m", "fix: escape input (x/fix-sql).")
assert fixqueue.merged(repo, "main", row("x/fix-sql", "fp-123")) == git("rev-parse", "--short", "HEAD")

# A base run that fails because the code under test is missing is a harness failure, in any language.
for tail in ("ImportError: cannot import name 'sanitize' from 'app'",
             "ModuleNotFoundError: No module named 'app.sanitize'",
             "NameError: name 'sanitize' is not defined",
             "AttributeError: module 'app' has no attribute 'sanitize'",
             "./app_test.go:9:2: undefined: Sanitize",
             "error[E0425]: cannot find function `sanitize` in this scope"):
    assert judge.HARNESS_FAIL.search(tail), tail
for tail in ("AssertionError: assert '<b>' == '&lt;b&gt;'", "--- FAIL: TestSanitize", "expected 400, got 200"):
    assert not judge.HARNESS_FAIL.search(tail), tail

print("fixqueue self-check ok")
