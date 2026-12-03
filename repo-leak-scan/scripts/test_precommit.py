#!/usr/bin/env python3
"""Self-check for precommit.py: python3 -I scripts/test_precommit.py (exits non-zero on failure)."""
import json, os, subprocess, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import precommit as pc  # noqa: E402

LINE = "home = " + os.path.join("/", "Users", "alice", "notes")  # built at runtime so this file has no home path


def staged_repo(*config):
    repo = tempfile.mkdtemp()
    git = lambda *a: subprocess.run(["git", "-C", repo, *a], check=True, capture_output=True)
    git("init", "-q")
    for kv in config:
        git("config", *kv.split("=", 1))
    for name in ("plain.txt", "with space.txt", "naïve.txt"):
        with open(os.path.join(repo, name), "w") as fh:
            fh.write(LINE + "\n")
    git("add", ".")
    return repo


# Added lines are found whatever diff prefix or path quoting the user's git config sets.
for config in ([], ["diff.mnemonicPrefix=true"], ["diff.noprefix=true"], ["core.quotepath=on"]):
    got = sorted(pc.staged_added_lines(staged_repo(*config)))
    want = [(n, LINE) for n in ("naïve.txt", "plain.txt", "with space.txt")]
    assert got == want, (config, got)

# A gitleaks crash or config error (exit > 1) blocks instead of passing as clean.
bindir = tempfile.mkdtemp()
for code in (1, 2, 126):
    exe = os.path.join(bindir, "gitleaks")
    with open(exe, "w") as fh:
        fh.write(f"#!/bin/sh\nexit {code}\n")
    os.chmod(exe, 0o755)
    pc.BIN = bindir
    assert pc.run_gitleaks(bindir) == 1, code
with open(exe, "w") as fh:
    fh.write("#!/bin/sh\nexit 0\n")
assert pc.run_gitleaks(bindir) == 0

# Without gitleaks the hook blocks, unless the user opts out explicitly.
pc.BIN = tempfile.mkdtemp()
os.environ.pop("LEAKSCAN_NO_GITLEAKS", None)
assert pc.run_gitleaks(pc.BIN) == 1
os.environ["LEAKSCAN_NO_GITLEAKS"] = "1"
assert pc.run_gitleaks(pc.BIN) == 0
del os.environ["LEAKSCAN_NO_GITLEAKS"]

# '#' lines in a commit message are scanned (git keeps them with commit -m); the scissors part is not.
LINK = "https://claude.ai/code/" + "session_ABCDEFGH1234"
assert list(pc.message_lines(f"fix\n\n# notes {LINK}\n# ------------------------ >8 ------------------------\nx")) \
    == ["fix", "", f"# notes {LINK}"]

# .env values: an inline comment is not part of an unquoted value; quotes are removed.
env = os.path.join(tempfile.mkdtemp(), ".env")
with open(env, "w") as fh:
    fh.write("A=s3cr3tTokenValue123xyz # prod\nB=\"quoted value # kept\" # note\nexport C='x#y'\n")
assert list(pc.ec.parse(env)) == [("A", "s3cr3tTokenValue123xyz"), ("B", "quoted value # kept"), ("C", "x#y")]

# A password in a connection URL is a high finding of its own, not an email; placeholders are low.
F = pc.sp.Findings([], [])
pw = "Hunter2" + "SecretPw9"
pc.sp.scan_text(F, f"DB=postgres://admin:{pw}@db.prod.corp.io/app and postgres://u:${{PW}}@h/x", dict(file="a"))
got = {(x["kind"], x["value"], x["severity"]) for x in F.items.values()}
assert got == {("url-credential", pw, "high"), ("url-credential", "${PW}", "low")}, got

# Nothing token-shaped or URL passwords reach the scoring service.
import triage  # noqa: E402
key = "sk-proj-" + "Abc123Def456Ghi789Jkl012"
line = triage.mask_tokens(f"OPENAI_API_KEY={key} # owner dana@example.com postgres://admin:{pw}@db.prod.corp.io")
assert key not in line and pw not in line and "dana@example.com" in line, line
ev = triage.evidence_for(dict(kind="email", value="dana@example.com", snippet=f"K={key} # dana@example.com"), "o/r")
assert key not in json.dumps(ev), ev

# Every commit a gitleaks secret appears in is kept, so exposure is judged on all of them.
wd = tempfile.mkdtemp()
row = dict(File="a.py", Secret="ghp_…xyz", RuleID="github-pat", Match="t=ghp_…xyz", StartLine=3)
with open(os.path.join(wd, "gitleaks.json"), "w") as fh:
    json.dump([dict(row, Commit="aaaaaaaaaaaa1"), dict(row, Commit="bbbbbbbbbbbb2")], fh)
with open(os.path.join(wd, "reach-branches.txt"), "w") as fh:
    fh.write("bbbbbbbbbbbb2\n")
triage.merge(wd)
c = triage.load(wd)[0]
assert c["commits"] == ["aaaaaaaaaaaa", "bbbbbbbbbbbb"] and c["line"] == 3, c
assert c["exposure"].startswith("public branch"), c["exposure"]

# Issue bodies are fetched; PRs listed by the issues endpoint are not written twice.
import fetch_pr_text as fp  # noqa: E402
user = {"login": "u"}
fp.get_all = lambda path: {
    "/repos/o/r/pulls?state=all": [dict(number=1, html_url="h", user=user, title="t", body="pr")],
    "/repos/o/r/issues?state=all": [dict(number=1, html_url="h", user=user, title="t", body="pr", pull_request={}),
                                    dict(number=2, html_url="h", user=user, title="t", body="key in issue")],
}.get(path, [])
out_dir = tempfile.mkdtemp()
sys.argv = ["fetch_pr_text.py", "o/r", out_dir]
fp.main()
assert sorted(os.listdir(out_dir)) == ["issue-2-body.txt", "pr-1-body.txt"], os.listdir(out_dir)
assert "key in issue" in open(os.path.join(out_dir, "issue-2-body.txt")).read()

print("precommit self-check ok")
