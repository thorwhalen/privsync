# privsync

Keep a data folder in a **private** GitHub repository, safely. Standard library only; it shells out to `git` and `gh`.

```python
from privsync import init, push, pull, status, SyncNamespace

ns = SyncNamespace(name="myapp", command="myapp sync", subject="notes")
init("~/notes", "me/notes", namespace=ns)   # creates the repo private, refuses anything else, installs a pre-push guard
push("~/notes", namespace=ns)               # commit, rebase onto the remote, push (after re-checking visibility)
status("~/notes", namespace=ns)
```

What it guarantees: the repository is created private; `init` refuses to continue unless GitHub reports it `PRIVATE`; a `pre-push` hook (and `push`/`pull` in Python) re-checks that the push goes through `origin`, to the one recorded URL, and that the repository is still private. A conflict raises instead of committing conflict markers.

What it does **not** protect: a private repository is access control, not encryption; `git push --no-verify` skips the hook; whoever controls the folder's git config or the `gh` on `PATH` controls what the guard sees. Details are in the module docstring of `privsync/sync.py`.

A `SyncNamespace` names the app once: the git config key prefix, the repository description, the commit messages, the command error messages tell people to run, extra `.gitignore` lines, and `shared_files` that travel with a scoped push of a deleted record folder. `push(..., entities=["kind/slug"])` commits only those record folders, so one session does not sweep up another's unfinished work.

Extracted from [acquaint](https://github.com/addaix/acquaint)'s sync module, which stays a thin wrapper over it.
