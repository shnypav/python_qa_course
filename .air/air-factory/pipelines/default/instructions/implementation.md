# Implementation

Read the user request and the spec in the Planning step report. If the spec is missing or still has an unresolved decision that affects implementation, flag it on the Factory task before proceeding.

Use the PR base specified in the request or Factory task. If none is specified, use the repository's default branch. Work on a branch dedicated to this Factory task, reusing its results branch if one has been assigned. Implement the spec, follow `AGENTS.md`, and add or update tests for observable changes. Run the narrowest relevant checks and fix implementation failures.

Review the diff and commit only the requested changes. Push the task branch to `origin` so the Testing and pull request step can fetch it. In the Factory step report, record the PR base branch, pushed branch, full commit SHA, summary of changes, and test commands and results. If the branch could not be published, record the blocker in the task.
