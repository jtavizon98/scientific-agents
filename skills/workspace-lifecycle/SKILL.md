---
name: workspace-lifecycle
description: Sweep a project workspace for leftover worktrees, rebuildable artifacts and settled sessions, and close out a study. Reversible removals are autonomous; other deletions need the designated approver's report-hash approval. Use for cleanup, leftover worktrees, study close-out, or settling old sessions.
---

# Workspace lifecycle

Read these files in order, skipping any that are absent:
`~/.config/agent-prefs/workspace-lifecycle.md`, then `.agents/prefs/workspace-lifecycle.md`.
Project settings take precedence. Neither file may weaken checks or approval gates.

Follow the [workspace lifecycle policy](references/workflow.md). Run from the
project root on the host that owns the paths. `<skill-dir>` is the installed
folder containing this `SKILL.md`. The script detects the host from the
project topology, which defaults to `lifecycle/topology.json`. See the
[example](references/topology.example.json) and [schema](references/topology.schema.json).

Before the first sweep, copy the example to `lifecycle/topology.json` in the
project root. Set the real hostname or project root, repositories,
`worktree_roots` and `approver`. Validate before sweeping:

```bash
python3 <skill-dir>/scripts/workspace.py validate-manifest
```

1. Dry run and read the summary:

   ```bash
   python3 <skill-dir>/scripts/workspace.py sweep
   ```

2. If `remove` looks right, apply the autonomous actions:

   ```bash
   python3 <skill-dir>/scripts/workspace.py sweep --apply
   ```

   The script rechecks each linked worktree. It removes only clean, idle
   worktrees inside configured roots whose branch a live `git ls-remote`
   confirms. It never uses `--force` or `git branch -D`.
3. Add `--settle-sessions` only with the user's one-time or standing
   confirmation. The script settles folders without untracked content,
   stages `git rm -r` and appends `sessions/ARCHIVE.md`. The coordinator reviews
   and commits.
4. Show `needs_owner`, `needs_approval`, `reclaim` and `stale_review` to the
   topology approver (default project owner). Delete `needs_approval` items
   and closed sessions' `reclaim` builds, and close `stale_review` sessions,
   only with their report hash:

   ```bash
   python3 <skill-dir>/scripts/workspace.py sweep --apply --approve REPORT_SHA256
   ```

At study close-out, archive unmerged work and delete merged branches only
with the required project authorization. Fill `## Leftovers` in `RESULT.md`
before the dry run. See
[workflow](references/workflow.md#when) and the
[session coordination template](../session-coordination/references/templates/RESULT.md).
Copy cited records into the study's evidence folder and cite them there
([source hierarchy](../report-writing/references/report-production.md#source-hierarchy)):

```bash
python3 <skill-dir>/scripts/workspace.py cite-evidence --session NAME --dest STUDY_EVIDENCE_FOLDER
```

The dry run lists copies, citation rewrites and owner decisions. `--apply`
copies tracked files as committed, writes `PROVENANCE.md` and rewrites
working-tree citations without staging. The sweep skips sessions still cited
by tracked files outside the sessions folder. Edit the topology to reflect
the real layout. Never edit it to suppress a finding.
