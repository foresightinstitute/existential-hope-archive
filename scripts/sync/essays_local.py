"""Add new Substack essays from a team computer and push them to GitHub.

Substack blocks requests from GitHub's servers, so the weekly GitHub run
skips essays and a weekly scheduled task on a team member's computer runs
this script instead.

It needs no working copy of the repo (Windows can't check it out, because
some file names contain characters Windows doesn't allow). It reads the
index from git, writes any new essays into the folder this script was
extracted to, and builds the commit with git's low-level commands.

Usage:
    git -C <repo> fetch origin
    git -C <repo> archive -o <scratch>/sync.tar origin/main scripts/sync
    tar -xf <scratch>/sync.tar -C <scratch>
    python <scratch>/scripts/sync/essays_local.py <repo>

The next GitHub run refreshes the README counts and llms.txt.
"""

import os
import subprocess
import sys
from pathlib import Path

import common
import substack_essays

BOT = "foresightinstitute"
BOT_EMAIL = "271199686+foresightinstitute@users.noreply.github.com"


def git(repo, *args, data=None, env=None):
    result = subprocess.run(
        ["git", "-C", str(repo), *args], input=data, capture_output=True, env=env
    )
    if result.returncode:
        raise RuntimeError(f"git {' '.join(args)} failed:\n{result.stderr.decode(errors='replace')}")
    return result.stdout


def text(repo, *args):
    return git(repo, *args).decode().strip()


def with_file(repo, tree, parts, blob):
    """A copy of `tree` (None for a new folder) with the file at `parts` set to `blob`."""
    entries = [e for e in git(repo, "ls-tree", "-z", tree).split(b"\0") if e] if tree else []
    name = parts[0].encode()
    out, found = [], False
    for entry in entries:
        meta, entry_name = entry.split(b"\t", 1)
        mode, kind, sha = meta.split(b" ")
        if entry_name == name:
            found = True
            new = blob if len(parts) == 1 else with_file(repo, sha.decode(), parts[1:], blob)
            sha = new.encode()
        out.append(b"%s %s %s\t%s" % (mode, kind, sha, entry_name))
    if not found:
        if len(parts) == 1:
            out.append(b"100644 blob %s\t%s" % (blob.encode(), name))
        else:
            sub = with_file(repo, None, parts[1:], blob)
            out.append(b"040000 tree %s\t%s" % (sub.encode(), name))
    return git(repo, "mktree", "-z", data=b"\0".join(out) + b"\0").decode().strip()


def attempt(repo):
    """One fetch-sync-push round. Returns the titles added."""
    git(repo, "fetch", "--quiet", "origin")
    base = text(repo, "rev-parse", "origin/main")
    for path in (common.INDEX_PATH, substack_essays.CHECKED_PATH):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(git(repo, "cat-file", "-p", f"{base}:{common.rel(path)}"))

    index = common.load_index()
    before = set(index)
    added = substack_essays.sync(index)
    if not added:
        return []
    common.save_index(index)

    changed = [common.INDEX_PATH, substack_essays.CHECKED_PATH]
    changed += [common.ROOT / key for key in sorted(set(index) - before)]
    tree = text(repo, "rev-parse", f"{base}^{{tree}}")
    for path in changed:
        content = path.read_bytes().replace(b"\r\n", b"\n")  # Windows line endings
        blob = git(repo, "hash-object", "-w", "--stdin", data=content).decode().strip()
        tree = with_file(repo, tree, common.rel(path).split("/"), blob)

    noun = "essay" if len(added) == 1 else "essays"
    message = f"Add {len(added)} {noun}: {'; '.join(added)}\n"
    env = {**os.environ, "GIT_AUTHOR_NAME": BOT, "GIT_AUTHOR_EMAIL": BOT_EMAIL,
           "GIT_COMMITTER_NAME": BOT, "GIT_COMMITTER_EMAIL": BOT_EMAIL}
    commit = git(repo, "commit-tree", tree, "-p", base, data=message.encode(), env=env)
    git(repo, "push", "--quiet", "origin", f"{commit.decode().strip()}:refs/heads/main")
    return added


def main(repo):
    for tries_left in (2, 1, 0):
        try:
            added = attempt(Path(repo).resolve())
            break
        except RuntimeError as err:
            # Usually the GitHub run pushed in between; start again from the new main.
            if "push" not in str(err) or not tries_left:
                raise
            print("Push was rejected, retrying from the latest main")
    print(f"Added and pushed: {'; '.join(added)}" if added else "No new essays.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
