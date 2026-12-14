# How we work: branches and pull requests

Two people, one rule: **nobody pushes straight to `main`.** Every change goes through a branch and a pull request (PR).

## Branches

| Branch | What it is | Who pushes |
| --- | --- | --- |
| `main` | Always working, demo-ready. Only updated by merging `develop` at a milestone | Nobody directly |
| `develop` | Shared working version; every feature branch merges here first | Nobody directly, PRs only |
| `agrima/<topic>` | Agrima's work, e.g. `agrima/real-ai-test` | Agrima |
| `izzy/<topic>` | Izzy's work, e.g. `izzy/german-prompts` | Izzy |
| `docs/<topic>` | Documentation only, e.g. `docs/interview-notes` | Either |

Keep branches small and short: one topic, merged within a few days.

## Who owns which folder

Conflicts happen when two people edit the same file. Stay in your own area; ask before editing someone else's.

| Folder / file | Owner |
| --- | --- |
| `src/privacy_guard/`, `config/policy.json`, `apps/` | Agrima |
| `eval/prompts/german.jsonl`, `eval/prompts/business.jsonl`, `tests/` (new test files) | Izzy |
| `docs/`, `interviews/`, `research/` | Agrima |
| `eval/evaluate.py`, `Makefile`, `pyproject.toml` | Agrima: change only after telling Izzy |

New test prompts always go in a **new file** in `eval/prompts/`, never in someone else's file.

## Daily workflow

```bash
# 1. Start from the latest develop
git checkout develop
git pull origin develop

# 2. Make a branch for one topic
git checkout -b izzy/german-prompts

# 3. Work, then save often
git add .
git commit -m "Add 20 German test prompts"

# 4. Before pushing, take in others' changes (fixes conflicts early, on your branch)
git pull origin develop

# 5. Push and open a pull request into develop on GitHub
git push -u origin izzy/german-prompts
```

Then on GitHub: **Compare & pull request** -> base `develop` -> the other person reviews -> tests go green -> **Merge**.

## At each milestone (e.g. M2 on 8 Jan)

Open a PR from `develop` into `main`. When it is merged, `main` is the new demo version.

## If you get a conflict anyway

```bash
git pull origin develop          # git marks the conflicting lines with <<<<<<< and >>>>>>>
# open the file, keep the right lines, delete the markers
git add <file>
git commit
git push
```

If unsure, stop and ask the other person; don't force-push.

## Commit messages

Short, present tense, say what changed: "Add German phone number test", "Fix vague date false alarm".
