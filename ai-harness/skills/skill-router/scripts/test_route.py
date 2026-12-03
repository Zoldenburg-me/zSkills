#!/usr/bin/env python3
"""Self-check for route.py: python3 -I scripts/test_route.py (exits non-zero on failure)."""
import os, sys, tempfile

home = tempfile.mkdtemp()
os.environ["HOME"] = home  # empty skill dirs: only the listing below feeds the catalog
os.environ["SKILL_ROUTER_LIBRARY"] = os.path.join(home, "none")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import route  # noqa: E402

# Listing lines with an alias in brackets are kept, under the invokable name.
listing = os.path.join(home, "listing.txt")
with open(listing, "w") as fh:
    fh.write("- candide-safe-passkeys (safe-passkeys): Use when integrating passkeys\n"
             "- legal:brief\n- plain: A plain skill (with brackets in the text)\n")
cat = route.build_catalog(listing)
names = {s["name"] for s in (cat.values() if isinstance(cat, dict) else cat)}
assert {"candide-safe-passkeys", "legal:brief", "plain"} <= names, names

# What goes to TypeSafe matches the documented list: no repo folder name, no branch name.
repo = route.repo_context("review this")["repo"]
assert "name" not in repo and "branch" not in repo, repo

print("route self-check ok")
