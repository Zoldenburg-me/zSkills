# zSkills

Agent skills from Zoldenburg: 57 skills, 17 agents and 4 commands. Each skill is a
folder with a `SKILL.md` (name, description, instructions) plus the scripts and
references it uses, so any harness that reads the `SKILL.md` format can load
it: Claude Code, Codex CLI, OpenCode, and hosted agents that pull a git repo.

**For agents reading this:** every skill is listed below with the path to its
`SKILL.md`. Read the frontmatter `description` to decide whether it fits, then
follow the instructions in the file. `ai-harness/` holds the current version of
every skill. The top-level folders (`repo-leak-scan/`, `skill-router/` and so
on) are older standalone copies; `tidy-context/` is the only skill that lives
only at the top level.

## Skills

### Zoldenburg

| Skill | Use it for |
|---|---|
| [repo-leak-scan](ai-harness/skills/repo-leak-scan/SKILL.md) | Scans all git history, PR heads and PR/issue text for live secrets, private data and vulnerability disclosures. |
| [skill-router](ai-harness/skills/skill-router/SKILL.md) | Finds the installed skills that fit the current task and runs them. |
| [agent-router](ai-harness/skills/agent-router/SKILL.md) | Finds the subagents that fit the current task and launches them. |
| [session-loop](ai-harness/skills/session-loop/SKILL.md) | Lead, worker and reviewer sessions working tasks from the agent-tracker board. |
| [security-fix](ai-harness/skills/security-fix/SKILL.md) | Fixes security-audit findings one per session, each proven by a failing test. |
| [gdpr-compliance](ai-harness/skills/gdpr-compliance/SKILL.md) | GDPR / DSGVO audit of a codebase with an Art. 30 data map and ranked gaps. |
| [tidy-context](tidy-context/SKILL.md) | Keeps agent memory, docs, READMEs and tickets stating only what is true now. |
| [deep-research](ai-harness/skills/deep-research/SKILL.md) | Multi-source research with citations. |
| [harness-init](ai-harness/skills/harness-init/SKILL.md) | Adds `AGENTS.md` and a `CLAUDE.md` that imports it to a project. |

### Engineering (from ECC, Ponytail, andrej-karpathy-skills, Cloudflare)

| Skill | Use it for |
|---|---|
| [ponytail](ai-harness/skills/ponytail/SKILL.md) | Smallest complete change; no code nobody asked for. |
| [ponytail-review](ai-harness/skills/ponytail-review/SKILL.md) | Review of one change: correctness, safety, load, tests, size. |
| [ponytail-audit](ai-harness/skills/ponytail-audit/SKILL.md) | Whole-repo quality audit, ranked, changes nothing. |
| [karpathy-guidelines](ai-harness/skills/karpathy-guidelines/SKILL.md) | Rules against common LLM coding mistakes. |
| [tdd-workflow](ai-harness/skills/tdd-workflow/SKILL.md) | Failing test first, smallest change to green, then refactor. |
| [verification-loop](ai-harness/skills/verification-loop/SKILL.md) | Build, types, lint, tests, security grep and diff review, with a PASS/FAIL report. |
| [eval-harness](ai-harness/skills/eval-harness/SKILL.md) | Evals defined before coding; pass@k tracking. |
| [ai-regression-testing](ai-harness/skills/ai-regression-testing/SKILL.md) | Regression tests for code that an AI writes and reviews. |
| [security-audit](ai-harness/skills/security-audit/SKILL.md) | Security review or full audit of a codebase, API or service. |
| [security-review](ai-harness/skills/security-review/SKILL.md) | Checklist for auth, user input, secrets, payments and API endpoints. |
| [search-first](ai-harness/skills/search-first/SKILL.md) | Look for an existing package, MCP server or skill before writing code. |
| [api-design](ai-harness/skills/api-design/SKILL.md) | REST naming, status codes, pagination, errors, versioning. |
| [error-handling](ai-harness/skills/error-handling/SKILL.md) | Typed errors, retries and circuit breakers in TS, Python and Go. |
| [git-workflow](ai-harness/skills/git-workflow/SKILL.md) | Branching, commit conventions, rebase vs merge, conflicts. |
| [mcp-server-patterns](ai-harness/skills/mcp-server-patterns/SKILL.md) | Building MCP servers with the Node/TypeScript SDK. |
| [agent-harness-construction](ai-harness/skills/agent-harness-construction/SKILL.md) | Designing an agent's tools, action space and observations. |
| [loop-design-check](ai-harness/skills/loop-design-check/SKILL.md) | Designing or checking an agent loop for spinning and gamed verifiers. |
| [continuous-agent-loop](ai-harness/skills/continuous-agent-loop/SKILL.md) | Autonomous loops with quality gates and recovery. |
| [iterative-retrieval](ai-harness/skills/iterative-retrieval/SKILL.md) | Refining a subagent's context over several passes. |
| [cost-aware-llm-pipeline](ai-harness/skills/cost-aware-llm-pipeline/SKILL.md) | Model routing, budgets and caching to cut LLM spend. |
| [regex-vs-llm-structured-text](ai-harness/skills/regex-vs-llm-structured-text/SKILL.md) | Regex first, LLM for the low-confidence rest, when parsing structured text. |

### Web3 (`ai-harness-web3` add-on)

| Skill | Use it for |
|---|---|
| [onchain-review](ai-harness/web3/skills/onchain-review/SKILL.md) | Wallets, contracts, transactions and Safe multisigs on any EVM chain. Read-only. |
| [governance-review](ai-harness/web3/skills/governance-review/SKILL.md) | Red-team review of DAO proposals and drafts. |
| [dao-proposal-writer](ai-harness/web3/skills/dao-proposal-writer/SKILL.md) | Writes and tightens DAO governance proposals in the DAO's own template. |
| [web3-dev](ai-harness/web3/skills/web3-dev/SKILL.md) | Apps and scripts that read chain data through the Blockscout PRO API. |

### Security (Trail of Bits, CC BY-SA 4.0)

| Skill | Use it for |
|---|---|
| [audit-context-building](ai-harness/security/audit-context-building/skills/audit-context-building/SKILL.md) | Map what each function assumes and guarantees before hunting bugs. |
| [differential-review](ai-harness/security/differential-review/skills/differential-review/SKILL.md) | Security review of a PR or diff, with blast radius and test coverage. |
| [sharp-edges](ai-harness/security/sharp-edges/skills/sharp-edges/SKILL.md) | Finds error-prone APIs and dangerous defaults. |
| [spec-to-code-compliance](ai-harness/security/spec-to-code-compliance/skills/spec-to-code-compliance/SKILL.md) | Checks code against the spec or whitepaper it implements. |
| [supply-chain-risk-auditor](ai-harness/security/supply-chain-risk-auditor/skills/supply-chain-risk-auditor/SKILL.md) | Dependency advisories, abandoned upstreams and install scripts. |
| [entry-point-analyzer](ai-harness/security/entry-point-analyzer/skills/entry-point-analyzer/SKILL.md) | Lists state-changing entry points of smart contracts. |
| [rust-review](ai-harness/security/rust-review/skills/rust-review/SKILL.md) | Rust security review: unsafe, FFI, concurrency, panics, async. |
| [property-based-testing](ai-harness/security/property-based-testing/skills/property-based-testing/SKILL.md) | Property tests with Hypothesis, fast-check, proptest, Echidna and others. |
| [harness-writing](ai-harness/security/testing-handbook-skills/skills/harness-writing/SKILL.md) | Fuzzing harnesses for C/C++ and Rust. |
| [libfuzzer](ai-harness/security/testing-handbook-skills/skills/libfuzzer/SKILL.md) | libFuzzer on C/C++. |
| [aflpp](ai-harness/security/testing-handbook-skills/skills/aflpp/SKILL.md) | AFL++ multi-core fuzzing of C/C++. |
| [libafl](ai-harness/security/testing-handbook-skills/skills/libafl/SKILL.md) | Custom fuzzers with LibAFL (Rust). |
| [cargo-fuzz](ai-harness/security/testing-handbook-skills/skills/cargo-fuzz/SKILL.md) | Fuzzing Cargo projects. |
| [atheris](ai-harness/security/testing-handbook-skills/skills/atheris/SKILL.md) | Fuzzing Python and its C extensions. |
| [ruzzy](ai-harness/security/testing-handbook-skills/skills/ruzzy/SKILL.md) | Fuzzing Ruby and gem C extensions. |
| [ossfuzz](ai-harness/security/testing-handbook-skills/skills/ossfuzz/SKILL.md) | Enrolling in and running OSS-Fuzz. |
| [address-sanitizer](ai-harness/security/testing-handbook-skills/skills/address-sanitizer/SKILL.md) | Builds and runs code under ASan. |
| [coverage-analysis](ai-harness/security/testing-handbook-skills/skills/coverage-analysis/SKILL.md) | What a fuzzing campaign actually reaches. |
| [fuzzing-dictionary](ai-harness/security/testing-handbook-skills/skills/fuzzing-dictionary/SKILL.md) | Dictionaries of tokens and magic bytes for fuzzers. |
| [fuzzing-obstacles](ai-harness/security/testing-handbook-skills/skills/fuzzing-obstacles/SKILL.md) | Patching past checksums and other fuzzing blockers. |
| [constant-time-testing](ai-harness/security/testing-handbook-skills/skills/constant-time-testing/SKILL.md) | Timing side channels in crypto code. |
| [wycheproof](ai-harness/security/testing-handbook-skills/skills/wycheproof/SKILL.md) | Crypto implementations against Wycheproof test vectors. |
| [testing-handbook-generator](ai-harness/security/testing-handbook-skills/skills/testing-handbook-generator/SKILL.md) | Generates skills from the Trail of Bits Testing Handbook. |

## Agents and commands

- 17 subagents in [`ai-harness/agents/`](ai-harness/agents/): planner,
  architect, code / security / TypeScript / Python / Rust / RAG / ML reviewers,
  silent-failure-hunter, TDD guide, TypeScript and Rust build fixers, e2e
  runner, docs lookup, loop operator and
  [vibecode-auditor](vibecode-auditor/vibecode-auditor.md) (read-only audit of
  apps built with Lovable, Bolt, v0, Replit or Cursor; its eval is in
  `ai-harness/evals/vibecode-auditor/`).
- 4 commands in [`ai-harness/commands/`](ai-harness/commands/): `/leak-check`,
  `/loop-start`, `/loop-status`, `/santa-loop`.
- [ai-harness](ai-harness/README.md) packages all of the above as a Claude
  Code plugin, with the add-ons `ai-harness-web3`, `ai-harness-board` (the
  hosted agent-tracker board) and the Trail of Bits security plugins.

## Install

Repo URL: `https://github.com/Zoldenburg-me/zSkills.git` (public, branch `main`).

### Hosted and on-demand agents

For a harness that takes a git repo in its settings and pulls it into the
agent's container, attach the repo URL above and point the skills path at
`.agents/skills/`. That folder holds one entry per skill, named after the
skill.

`.agents/skills/` is made of symlinks and covers the 33 `ai-harness` and web3
skills, not `tidy-context` or the Trail of Bits skills. If the harness doesn't
follow symlinks, or you want all 57, run this in the container (or in a
setup step) to copy every skill into one flat folder:

```bash
git clone --depth 1 https://github.com/Zoldenburg-me/zSkills.git /tmp/zSkills
mkdir -p ~/.agents/skills
for d in $(find /tmp/zSkills/ai-harness /tmp/zSkills/tidy-context -name SKILL.md -exec dirname {} \;); do cp -r "$d" ~/.agents/skills/; done
```

Change `~/.agents/skills` to the folder your harness reads. To install single
skills, copy only those folders, using the paths in the tables above.

A harness with no skill loader can still use a skill: paste the `SKILL.md`
body into the agent's instructions, or give the agent the raw URL, for example
`https://raw.githubusercontent.com/Zoldenburg-me/zSkills/main/tidy-context/SKILL.md`.
Skills that ship scripts (`repo-leak-scan`, `skill-router`, `onchain-review`,
`security-fix`, `gdpr-compliance`) need the whole folder and the tools listed
under Requirements.

### Claude Code

Copy a skill folder into `~/.claude/skills/` (all projects) or
`<repo>/.claude/skills/` (one project):

```bash
git clone https://github.com/Zoldenburg-me/zSkills.git
cp -r zSkills/ai-harness/skills/repo-leak-scan ~/.claude/skills/
```

An agent file goes into `~/.claude/agents/`:

```bash
cp zSkills/vibecode-auditor/vibecode-auditor.md ~/.claude/agents/
```

Or install everything as a plugin:

```bash
claude plugin marketplace add ./zSkills/ai-harness
claude plugin install ai-harness@ai-harness
claude plugin install ai-harness-web3@ai-harness   # optional
```

### Codex CLI and OpenCode

Both read skills from `.agents/skills/` (Codex walks up from the working
directory to the repo root; OpenCode does the same and also reads
`.claude/skills/`). Link this repo's folder into your project:

```bash
git clone https://github.com/Zoldenburg-me/zSkills.git
mkdir -p .agents
ln -sfn "$PWD/zSkills/.agents/skills" .agents/skills
```

Or copy single skills (`-L` copies the folder behind the link):

```bash
mkdir -p .agents/skills
cp -rL zSkills/.agents/skills/repo-leak-scan .agents/skills/
```

In Codex, use `$skill-name` to invoke one, or let it pick from the
description. If your project already has a `.agents/skills/` folder, copy the
skills in instead of linking the folder.

OpenCode also gets the 17 agents and 3 of the 4 commands, in
`.opencode/agents/` and `.opencode/commands/`:

```bash
mkdir -p .opencode
ln -sfn "$PWD/zSkills/.opencode/agents" .opencode/agents
ln -sfn "$PWD/zSkills/.opencode/commands" .opencode/commands
```

- The agents are subagents with the same prompts as the Claude versions. Each
  one's Claude `tools` list becomes an OpenCode `permission` map, so the
  reviewers can run shell commands but cannot edit files. No model is pinned:
  they use your OpenCode default.
- `/leak-check` looks for the scanner in `./zSkills/ai-harness`. Set
  `ZSKILLS_AI_HARNESS` to the `ai-harness` folder if you cloned elsewhere.
- `/loop-status` is left out: it reads Claude Code transcripts.

`opencode.jsonc` at the repo root configures the Context7 MCP server for
OpenCode sessions opened in this repo. The system1 server (TypeSafe scoring for
skill-router and repo-leak-scan) is listed but disabled; set `"enabled": true`
to use it. Copy the `mcp` block into your own project's config to use them
there.

Codex has no file format here for agents or commands; `AGENTS.md` (see
`harness-init`) carries project instructions for both tools.

## Multi-agent compatibility

| Platform | Skills | Agents | Commands | MCP config |
|---|---|---|---|---|
| **Claude Code** | `~/.claude/skills/` or the plugin | `~/.claude/agents/` or the plugin | the plugin | `ai-harness/.mcp.json` |
| **Codex CLI** | `.agents/skills/` | — | — | board: `board add <name> <url> --tool codex` |
| **OpenCode** | `.agents/skills/` | `.opencode/agents/` | `.opencode/commands/` | `opencode.jsonc`; board: `board add <name> <url> --tool opencode` |

The board (agent-tracker MCP, `ai-harness/board/bin/board`) works the same for
all three: an agent runs `board add`, then a human runs `board token <name>` in a
terminal, which writes the token to a mode-600 file that the config points at.
See the `ai-harness-board` section of [ai-harness/README.md](ai-harness/README.md).

`ai-harness/` is the source of truth. `.agents/skills/`, `.opencode/agents/`
and `.opencode/commands/` are generated from it by `scripts/sync-compat.py`:
run it after changing a skill, agent or command there and commit the result
(`--check` exits 1 if they are stale). Git symlinks need `core.symlinks=true`
on Windows.

## Requirements

### repo-leak-scan requirements

- git, curl, Python 3.9+ (standard library only)
- gitleaks and TruffleHog: `repo-leak-scan/scripts/install-tools.sh` downloads
  the latest releases and verifies them against the published checksums
- `TYPESAFE_API_KEY` in the environment or the scanned repo's `.env` for
  scoring; without it the agent scores through the TypeSafe MCP tool or
  reviews everything itself
- `GITHUB_TOKEN` only for private repos (PR text is read through the GitHub API)

### onchain-review requirements

- Python 3.9+ (standard library only) for `scripts/onchain.py`, or the
  Blockscout MCP connector (no key needed)
- Optional keys, read from the environment or `onchain-review/keys.env`
  (gitignored; template in `keys.env.example`): `ETHERSCAN_API_KEY`,
  `BLOCKSCOUT_PRO_API_KEY`, `SAFE_API_KEY` (needed for Safe multisig review)
- Includes Blockscout's MIT-licensed agent-skills material under
  `references/upstream/` with its licence

### skill-router requirements

- Python 3.9+ (standard library only), git
- `TYPESAFE_API_KEY` in the environment or the repo's `.env` for scoring;
  without it the agent scores through the system1 `fast_verify` MCP tool or
  judges the BM25 shortlist itself
- Optional: a local clone of the ECC skills library; set
  `SKILL_ROUTER_LIBRARY` to its `skills/` folder
- Sends the task text, file-type counts, dependency names, changed file paths
  and recent commit subjects to TypeSafe; no file contents or diffs

### gdpr-compliance requirements

- bash and grep for `scripts/pii_scan.sh` (no other dependencies)
- An agent that can run parallel read-only sub-agents for the four sweeps;
  without it, run the sweeps one after another
- Sends nothing anywhere: the scan and sweeps read the local repo only

### security-fix requirements

- Python 3.9+ (standard library only), git
- A run directory written by a `security-audit` style workflow: `findings.json`
  (records with `verdict`, `fingerprint`, `title`, `trace`, `evidence`,
  `blockers`, `validation_plan`) and `run-metadata.json` with `run_status`
- The target repo's own test runner; `fix-config.json` in the run dir records
  how to run one test file and which gitignored dirs to link into worktrees
- Optional: the Claude desktop app's task chips (`spawn_task`) to open the next
  session; without them the skill prints the prompt to paste
- Optional: `agent-router` and `skill-router` for the review pass
- Runs the repo's tests locally only; sends nothing anywhere except the PR

### session-loop requirements

- The `agent-tracker` MCP (the board; `ai-harness-board` installs it), the Claude desktop app's session tools
  (`start_session`, `SendMessage`), a GitHub repo with Devin review, and an
  authenticated `gh` CLI
- `skill-router`, `agent-router` and `git-workflow` for the reviewer and worker;
  `agent-router` and `git-workflow` ship inside `ai-harness`

### ai-harness requirements

- Claude Code with plugin support; `uv` for the bundled system1 MCP, `npx`
  for Context7
- The per-skill requirements above apply to the copies inside it. The
  copies inside `ai-harness` can be newer than the standalone folders

## License

MIT, see [LICENSE](LICENSE); `ai-harness/` carries its own copy. Third-party
material keeps its own licence, listed in `ai-harness/NOTICE.md`,
`ai-harness/web3/NOTICE.md` and `onchain-review/references/upstream/`.
