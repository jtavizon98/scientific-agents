# Git coordination

Git remotes are the source of truth. Git is also the normal machine-handoff
mechanism. Synchronize when ownership or review needs to move; do not maintain
continuous lockstep between otherwise independent checkouts.

## Start a writing task

1. Identify the owning repository and read its instructions.
2. Inspect `status -sb`, branches, worktrees, and remotes.
3. Assign one owner, branch, and worktree for the task by default.
4. Record the checkout and starting commit in session state.

## Update safely

Pull manually rather than from cron. Fetch only when remote access is
intended, inspect divergence, then fast-forward when safe. Never silently
reset, force-push, overwrite, or merge around unknown work.

## Commit and hand off

1. Check [authority](consequential-actions.md#git-handoff) and tests. Resolve
   the actual push destination (`git remote get-url --push --all <remote>`)
   and exact ref. Verify host, namespace, owner and visibility from current
   forge metadata or the user's current confirmation for that destination.
   Match the project and branch to the recorded authority. A personal fork
   can be public. Write access alone proves neither ownership nor privacy.
   Stop on unknown, conflicting or unexpected targets, including extra URLs.
2. Classify content for that destination before staging. Stage explicit
   owned paths or hunks. Check the entire index and staged diff, including
   binaries and LFS pointers. Leave unrelated work intact. Never commit a
   mixed index. Keep commits small.
3. Check the live target tip and every commit the push would introduce,
   including intermediate changes and new branch history. Hold on unrelated
   commits, divergence or uncertain coverage. For public destinations record
   public classification and a clean leak scan of that whole range, including
   commit messages and files. Check for secrets and private or restricted
   material. Record the tool, range and result without sensitive matches.
   Missing coverage, errors or findings block the push.
4. Recheck the target before an ordinary push of that one ref. Verify and
   report the remote commit. After interruption check what landed before
   retrying. Record checks, gaps and recovery steps in the session.
5. Keep unique edits on durable storage until an authorized push succeeds.
   Never edit code through a network mount or in a deployment copy.

Parallel software changes and overlapping document edits use separate
worktrees. A shared coordination checkout may be used when sessions own
non-overlapping state paths, one integrator owns staging and publication, and
every participant preserves unknown dirty state. If two tasks need the same
report or policy file, serialize them or appoint one writing owner. The user
may override this default for a specific coordinated task.

## Material you must not publish

A private remote is not blanket approval. Do not add confidential, embargoed or
collaboration-internal text until its classification and the repository's
suitability are explicitly approved. Prefer a provenance pointer when copying
source material is unnecessary. Never stage credentials, tokens, certificates,
harness transcripts or personal material.
