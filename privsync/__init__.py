"""Keep a data folder in a private GitHub repository: create it private, refuse anything else, guard every push.

>>> from privsync import SyncNamespace
>>> SyncNamespace(name="ideadump", command="ideadump sync").repo_key
'ideadump.repo'

The four entry points are :func:`init`, :func:`push`, :func:`pull` and :func:`status`; an
app names itself once with a :class:`SyncNamespace` (git config key prefix, repository
description, commit messages, the commands its error messages tell people to run).
"""

from privsync.base import PrivsyncError
from privsync.sync import (
    DEFAULT,
    SyncNamespace,
    github_urls,
    init,
    pull,
    push,
    run_command,
    sole_access,
    status,
    visibility,
)

__all__ = [
    "DEFAULT",
    "PrivsyncError",
    "SyncNamespace",
    "github_urls",
    "init",
    "pull",
    "push",
    "run_command",
    "sole_access",
    "status",
    "visibility",
]
