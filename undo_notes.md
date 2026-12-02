# Undo and recovery notes

The shared calculator repository was used for this drill on 2 December 2026.
I pushed commit `0b1768e`, which accidentally made subtraction add instead:
`7 - 2` printed `9`. `git revert --no-edit 0b1768e` made the new commit
`bf00eb9`; after pushing it, `7 - 2` printed `5` again. The published bad
commit remains visible in history, so other clones can follow the repair.

I then committed a README locally with a typo in the commit message as
`542b10c`. Before pushing, `git reset --soft HEAD~1` moved the branch back one
commit while keeping README staged (`A  README.md`). I recommitted it as
`b6f31af Document calculator project` and pushed that corrected commit.

| Command | Useful when | Risk |
| --- | --- | --- |
| `git restore file` | Discard an unstaged edit to a file | The discarded working change may be lost. |
| `git revert HASH` | Undo a published commit without rewriting history | Conflicts are possible if later work changed the same lines; the old commit stays in history. |
| `git reset --soft HEAD~1` | Replace a local, unpublished commit while keeping its content staged | Moving a branch pointer after publishing would confuse other clones. |
| `git reset --hard HASH` | Reset a disposable local checkout to an exact commit | It discards local staged and working changes and can lose work. |

I did not use `git push --force`.
