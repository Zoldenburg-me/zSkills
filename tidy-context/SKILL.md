---
name: tidy-context
description: Keep everything an agent writes for later readers stating only what is true now. Covers agent context and memory (AGENTS.md, CLAUDE.md, SOUL.md, USER.md, MEMORY.md, custom instructions), Notion pages and database entries, docs, specs, READMEs, runbooks, wikis, tickets, PR descriptions and code comments. Outdated facts are replaced, not annotated, and audit-relevant changes get one changelog line elsewhere. Use whenever writing or updating any of these, when a page or file has grown, or when asked to clean up, prune, compact or de-duplicate. Triggers on "update 30.09", "überholt", "outdated", "used to", "no longer", "previously", "retired", "superseded", "see below", "EDIT", strikethrough, dated change entries, or two lines that contradict each other.
---

# Tidy context

Anything you write that someone reads later (another agent, a teammate, you
in the next session) describes how things **are now**. Several agents may
read the same page. Every stale line costs tokens every time it is loaded,
and a stale line read as current leads to wrong actions.

**The page says what is true now. The history lives in a separate place**
(git, a changelog, page version history, the daily log), never next to the fact.

## What this covers

| Covered: the state layer | Not covered: already history |
|---|---|
| Agent context and memory files, custom instructions, bot memory | Changelogs and release notes |
| Notion pages and database entries, wikis | Meeting notes, minutes, transcripts |
| Docs, specs, READMEs, runbooks, how-tos | Decision records (ADRs) |
| Ticket and issue descriptions, PR descriptions | Daily logs, journals, ticket comment threads |
| Status pages, task lists, open-question lists | Legal records, signed documents, bookkeeping kept for retention (e.g. GoBD) |
| Code comments | Anything the owner marked keep |

You may add a line to the history side. Never rewrite or prune it unless the
owner asks.

## Core rule: replace, don't annotate

When a fact changes, rewrite the line to the new truth and delete the old one.
Never put the update next to the old line.

- ✗ `Stammkapital noch nicht eingezahlt — überholt / Update 30.09: eingezahlt`
- ✓ `Stammkapital eingezahlt (30.09.2026).`
- ✗ `The Safe uses a 2-of-2 co-signer. UPDATE: co-signer removed, the app can no longer sign.`
- ✓ `The passkey is the Safe's only owner. The app cannot sign.`

**Forbidden:** "Update:", "UPDATE", "EDIT", "überholt", "outdated", "previously",
"formerly", "used to", "no longer", "retired", "is gone", "was replaced by",
"was X, now Y", "as of", "new:", "see below for latest", strikethrough, several
dated notes stacked on one fact, "Old" or "Archive" toggles left on a live page.

## When you write

1. **Search before you write.** Look for the existing entry on the subject
   (title, key, alias, database row). Never create a second entry for the same subject.
2. **Find what the new fact breaks.** Look for every line it contradicts or makes
   irrelevant, including ones that depend on it. Example: once the capital is paid
   in, "register after capital is paid in" is no longer a pending condition.
   It becomes the next step.
3. **Rewrite in place.** Remove dependent stale lines, finished tasks and resolved
   questions. Replace each resolved question with its answer.
4. **One fact, one place.** If the fact already lives in another file or page,
   link to it or leave it out.
5. **Present tense, as few words as it takes.** No change story.
6. **Dates only when the date is the fact.** Use absolute dates ("Lease ends
   2026-12-01", "checked against the API, Sep 2026"), never "since last week".
   Add "since <date>" only when the date matters.
7. **Durable facts only, in memory and context files.** Save preferences,
   decisions, constraints, corrections, environment quirks and pointers. Leave
   out session outcomes, work logs and "today I did X".
8. **No empty placeholders.** No "TBD", "(to fill)", or headings with nothing under them.
9. **Unsure whether something is still true?** Don't delete it silently. Mark it
   `[VERIFY]` and ask the owner once.
10. **Audit-relevant change?** Add one changelog line (see below).

## Keep the past only if it still does work

A past-tense line stays on the state page only when one of these is true:

- **The old thing still exists:** old data, a migration, a legacy account,
  an old address people still send to.
- **It stops a repeat:** "Don't suggest X; the owner rejected it because Y."
  Write it as a rule, not as a story.
- **It is the reason for a rule:** one clause of *why*, never *when*.
- **The date is evidence:** when something was verified, not when it changed.

Anything else is history. Move it to the changelog if it is audit-relevant,
otherwise delete it.

## Changelog: the history layer

Write a changelog line only for changes that matter in an audit: money, legal or
company status, keys, signers and permissions, contracts, deadlines. Other
changes get none.

Format, append-only, one line per change:

```
YYYY-MM-DD · subject · old → new · source
```

Agents don't read the changelog by default, only for audits or "when did X change?"
questions. Where it lives:

| Where the state lives | Where its history goes |
|---|---|
| Files in a git repo | The commit message. Add a `CHANGELOG.md` only if the repo already has one |
| Notion | A separate Changelog page or database linked from the state page, never on it. Notion's page history keeps old versions |
| Agent memory (Hermes, OpenClaw, Claude Code memory) | The daily log, session search or git |
| A ticket or issue | Its comment thread. The description stays current |
| A single instruction box (Grok, custom GPTs) | Nowhere. Keep the box current |

## Notion

- **One subject, one page or one database row.** Search by title before
  creating. Update the existing row's properties (Status, Owner, Date, Amount)
  instead of adding a new row or a text note about the change.
- **Properties carry state.** If a Status or Date property exists, change it.
  Don't write "done on 30.09" in the body.
- **No callouts, comments or toggles saying "Update" or "Old".** Rewrite the
  block. Move old content that must be kept to an archive page.
- **Finished to-dos come off active lists.** Delete them, or move them to a
  done view or database status. Don't leave them ticked on a live page.
- **Linked pages:** when a fact lives on another page, link it with a mention
  instead of copying it.

## Docs, tickets and code

- **Specs and READMEs** describe the system as it is. Write migration notes only
  while the old thing still exists, and delete them when it's gone.
- **Ticket and PR descriptions** state the current scope and final change, not
  the path to it. Discussion goes in the comments.
- **Code comments** explain the current code. Delete dead code and outdated
  comments instead of commenting them out. Git keeps the history.

## Cleanup pass (on request, weekly, or when a page has grown)

1. **List the files or pages in scope** and their sizes. For agents, start with
   what loads every session (see the platform table).
2. **Find the narration:**
   ```
   retired|no longer|used to|previously|formerly|outdated|is gone|was (deleted|removed)|
   legacy|superseded|replaced by|renamed from|see below|UPDATE|EDIT|update \d+\.\d+|
   überholt|nicht mehr|noch nicht|erledigt|bisher|ehemals|~~.+~~|
   \((Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* 20\d\d\)
   ```
   Also look for pairs of lines that contradict each other, facts repeated across
   pages, "Current state (date)" sections next to older ones, finished tasks,
   answered questions, abandoned plans, and sections marked STALE, HISTORICAL or SUPERSEDED.
3. **Sort every hit into one of four:**
   - **Wrong now:** it describes a removed thing as present. Fix these first.
   - **History only:** delete it, or fold it into the current fact. Add a
     changelog line if it is audit-relevant.
   - **Duplicate:** keep the copy in the place that owns that kind of fact, drop the rest.
   - **Keep:** it passes the "still does work" test.
4. **Rewrite as the current fact** in as few words as it takes.
5. **For agent memory, promote then prune.** Move durable facts out of daily
   logs into the memory files. Old logs can stay on disk but shouldn't be loaded.
6. **Show the owner the diff before saving:** what you removed, what you
   rewrote, and what you kept on purpose and why. Apply it after approval, then
   report the size before and after.

## Platforms

| Agent | Loaded every session | Durable facts | History |
|---|---|---|---|
| **Claude Code** | CLAUDE.md / AGENTS.md, memory `MEMORY.md` index | one file per memory | git, commit messages |
| **Codex CLI / OpenCode** | AGENTS.md | AGENTS.md | git |
| **OpenClaw** (`~/.openclaw/workspace`) | AGENTS.md, SOUL.md, USER.md, IDENTITY.md, TOOLS.md, today and yesterday of `memory/` | MEMORY.md, USER.md | `memory/YYYY-MM-DD.md`, git |
| **Hermes** (`~/.hermes`) | MEMORY.md and USER.md, as a snapshot taken at session start | the same, entries separated by `§` | session search |
| **Grok and other chat bots** | custom or project instructions | the same text | nowhere: keep it current |

- **Hermes** has hard character limits on MEMORY.md and USER.md, so a stale
  entry pushes out a live one. Use the memory tool's replace or remove on the old
  entry instead of adding a new one next to it.
- **Hermes and OpenClaw** load a snapshot at session start, so a fix shows up in the next session.
- **OpenClaw:** SOUL.md is persona and tone, not facts. Don't let facts pile up there.
- **A single instruction box** is loaded whole every time. Rewrite it. Never keep
  adding "Edit: …" lines at the bottom.
- **An agent that can't load skills:** paste the short version below into its
  system prompt or instructions.

## Short version to paste into any agent

> Everything you write for later readers (memory, instructions, Notion pages
> and database entries, docs, specs, READMEs, tickets, code comments) states
> what is true now. Before writing, search for the existing entry. If a fact
> changed, rewrite that line and delete the old one; never add "Update:",
> "überholt", "previously", "was X, now Y", strikethrough or dated notes next
> to it. Remove finished tasks and replace answered questions with the answer.
> One fact, one place. Keep the past only if the old thing still exists, the
> note stops a repeat, or it is the one-clause reason for a rule. For changes
> to money, legal status, keys, signers, contracts or deadlines, add one line
> `YYYY-MM-DD · subject · old → new · source` to a separate changelog, not
> the page. If unsure whether something is still true, mark it [VERIFY] and
> ask once. Never delete changelogs, meeting notes, legal records, signed
> documents or retained bookkeeping.
