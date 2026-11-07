---
name: ripgrep
description: Use whenever you search text with rg (ripgrep) or the Grep tool, and especially for a completeness search such as "find every file that mentions X" or a claim of "no matches". Gives the flags that reach dot-directories and git-ignored folders, the -rn trap, exit codes, and how to report a negative result.
---

# ripgrep

This skill holds reusable knowledge about `rg`.
The `Grep` tool is ripgrep underneath, so the same flags and defaults apply to it.
Facts below were checked with ripgrep 15.2.0 on Linux.

## Defaults hide files

By default `rg` skips two sets of paths.

- Hidden paths. Dot-files and dot-directories such as `.claude`, `.github`, and `.agents`.
- Ignored paths. Anything that `.gitignore`, `.ignore`, or `.rgignore` excludes.

A skipped path gives no warning.
The result looks the same as a search that found nothing.

## Flags

- `--hidden` reaches dot-files and dot-directories.
- `--no-ignore` searches git-ignored folders such as `.worktrees/`, `.scratch/`, `.artifacts/`, `bin/`, and `obj/`.
- `--hidden` alone does not search ignored folders.
- `--no-ignore` alone does not search hidden folders.
- `--glob '!<pattern>'` excludes a path on purpose.

## Completeness search

Use this command when you must show that a term appears nowhere, or find every place that it appears.

```bash
rg --no-ignore --hidden --glob '!.git/**' <pattern> <path>
```

Exclude a folder on purpose with an extra `--glob '!<folder>/**'`.
Never exclude a folder by default.
In the check on 2026-11-07, `rg --hidden` skipped a git-ignored worktree and returned a false "no matches".

## The `-rn` trap

The `-r` flag takes a value.
`rg -rn needle file` parses as `-r n`.
It replaces each match with the letter `n` and prints `n`.
The exit code is 0 and there is no warning.
Write `-n` alone for line numbers.

## Exit codes

- 0: at least one match.
- 1: no match. This is not an error.
- 2: an error, for example an invalid regex.

## Report a negative result

A "no matches" claim needs its method.
State the full command with all flags, the paths searched, and the paths excluded.
A search without `--no-ignore --hidden` proves nothing about hidden or ignored paths.

## Add new knowledge

1. Edit `ripgrep/SKILL.md` in the agent-skills repository, on a branch.
2. Verify each new flag claim with `rg` in a scratch directory. Record the `rg --version`.
3. Copy the folder to `~/.claude/skills/ripgrep/`.
4. Compare with `diff -r` to confirm that both folders are the same.
