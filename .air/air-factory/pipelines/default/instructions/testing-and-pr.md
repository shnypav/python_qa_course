# Testing and pull request

Read the Planning and Implementation reports. Fetch the reported branch from `origin`, confirm its tip matches the reported commit, and test that commit in a clean checkout. Review the diff against the reported base branch and verify the spec's acceptance criteria.

Check the affected homework's test configuration and dependencies. Start with the narrowest relevant pytest target, then run the affected suite when applicable. Use `.air/cloud/run-tests.sh` for suites it supports and record the exact commands and results. If a check fails or an environment prerequisite blocks verification, report the cause on the Factory task and leave PR creation pending.

After verification passes, open a GitHub PR from the tested branch to the reported base using the connected GitHub tooling or `gh`. Reuse an open PR for that same head and base if the step is retried. Include a short summary and the verification results in the PR body. Report the PR URL and tested commit in the Factory step report.
