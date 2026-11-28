# Personal standards

The `personal:rules` skill covers interface changes, development migration baselines and proportionate implementation. When this plugin is enabled in a project, its `SessionStart` hook supplies the full rules before the first turn and on resume. It reads the rules from the installed package. The optional quiz runs when requested or separately selected. [Engineering rules](standards/convention/rules.md) · [Skill](skills/rules/SKILL.md)

## Enable the plugin for a project

The examples use a registered marketplace named `local-standards`. Substitute your marketplace's name. The hook uses the packaged launcher and Python 3 on PATH. On Windows, Codex also needs the `pythonw` executable supplied with Python.

**Claude Code.** From the project directory, run the following command and open a new session. Local scope enables the plugin in that project for your account.

```sh
claude plugin install personal@local-standards --scope local
```

**Codex.** Install the package with `codex plugin add personal@local-standards`. That command enables the plugin at user scope. For project-only use, set its entry in your user `~/.codex/config.toml` to the following value.

```toml
[plugins."personal@local-standards"]
enabled = false
```

Enable it in the trusted project's `.codex/config.toml`.

```toml
[plugins."personal@local-standards"]
enabled = true
```

Open Codex in the project, review and trust the plugin's `SessionStart` hook when prompted or through `/hooks`, then start or resume the session. Codex skips untrusted hooks and may request another review after an update. [Codex plugin hooks](https://developers.openai.com/plugins/build/plugins#bundled-hooks)

Both native CLIs can load the plugin directly. For teams sharing rules through checked-in project instructions, the same [rules file](standards/convention/rules.md) can instead be selected by path at a pinned revision. Use one delivery method per project to avoid duplicating the rules. Issue tracking and bot access are independent choices.

When upgrading from the previous plugin name, change your marketplace entry and project settings from `personal-standards` to `personal`, then reinstall from the same repository.

## Optional learning workflow

Give an agent the workflow file and the path of the stack's local standards checkout. With this repository selected as a plugin in Claude Code or Codex, ask for `personal:explain-and-quiz` by name. An explicit project preference can also select the workflow for future completed tasks. [Workflow](standards/workflow/explain-and-quiz.md) · [Agent entry point](skills/explain-and-quiz/SKILL.md)

> Finish and verify the change, then use explain-and-quiz. Use my Python standards checkout at `<path-to-python-standards>` for progress.

During development the plugin follows commits on `main`. Give it a version and a Git tag when making a release.

## Learning progress

Each selected stack keeps its own `learning-progress.local.md` in the root of its local standards checkout. The repository's local Git exclude contains `/learning-progress.local.md`. The helper resolves the exclude location through Git, including for linked worktrees. Initialize a record in a chosen checkout from this repository with Git and Python 3.10 or later.

```sh
python scripts/learning_progress.py /path/to/python-standards
```

The helper prints a path that can be opened as ordinary Markdown. The workflow records one observation only after the learner answers a selected question. When packaging a stack for a local marketplace, use its tracked Git revision as the package source so an ignored progress file stays in the learner's working checkout. [Progress helper](scripts/learning_progress.py)

Run the helper's regression tests from the checkout with `python -m pytest`. They use temporary Git repositories.

## Updating plugin hooks

Edit the shared command registrations in `hooks/hooks.json`. The generated Codex configuration and its Windows helper live together in `.codex-plugin/`. From the `plugin-tools` checkout at the revision pinned in CI, run `python bundle.py /path/to/this-plugin` and commit the generated bundle. CI checks the launcher and both native manifests against that revision.
