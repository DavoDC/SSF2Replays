# SSF2Replays - Claude Notes

## Repo layout

- `commitNewReplays.sh` - main entry point; run from repo root
- `Helper_Scripts/commitToGit.sh` - git workflow (fetch, check, commit, push)
- `Helper_Scripts/update_readme.py` - counts .ssfrec files, updates README replay count

## Two local clones

- `%USERPROFILE%\SSF2Replays` - the MAIN clone: SSF2 saves replays here by default, so it is where new replays land and where scripts run. This is the one GitHub Desktop has open.
- `%USERPROFILE%\GitHubRepos\SSF2Replays` - the clone Claude edits and commits in; the owner pushes it, then `git pull` on the main clone
- Never force push. On 2026-10-02 the main clone showed 363 ahead / 359 behind with identical files (origin history had been rewritten); fixed with `git reset origin/main` there. If a clone shows that again, compare `git diff HEAD origin/main` first: an empty diff means reset, never force push.

## OSTYPE on Windows

Old Git for Windows (Cygwin runtime): `$OSTYPE=cygwin`
Modern Git for Windows (MSYS2 runtime): `$OSTYPE=msys`

`commitToGit.sh` handles both. If a new Windows machine is added, check `echo $OSTYPE` and update the elif condition if needed.
