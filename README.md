# Personal standards

The optional `explain-and-quiz` workflow lets a learner choose a question about a completed code change. The agent explains the chosen topic, asks a follow-up, and can record what the answer demonstrates.

During development the plugin follows commits on `main`. Give it a version and a Git tag when making a release.

## Try it

Give an agent the workflow file and the path of the stack's local standards checkout. With this repository selected as a plugin in Claude Code or Codex, ask for `explain-and-quiz` by name. An explicit project preference can also select the workflow for future completed tasks. [Workflow](standards/workflow/explain-and-quiz.md) · [Agent entry point](skills/explain-and-quiz/SKILL.md)

> Finish and verify the change, then use explain-and-quiz. Use my Python standards checkout at `<path-to-python-standards>` for progress.

## Learning progress

Each selected stack keeps its own `learning-progress.local.md` in the root of its local standards checkout. The repository's local Git exclude contains `/learning-progress.local.md`. The helper resolves the exclude location through Git, including for linked worktrees. Initialize a record in a chosen checkout from this repository with Git and Python 3.10 or later.

```sh
python scripts/learning_progress.py /path/to/python-standards
```

The helper prints a path that can be opened as ordinary Markdown. The workflow records one observation only after the learner answers a selected question. When packaging a stack for a local marketplace, use its tracked Git revision as the package source so an ignored progress file stays in the learner's working checkout. [Progress helper](scripts/learning_progress.py)

Run the helper's regression tests from the checkout with `python -m pytest`. They use temporary Git repositories.
