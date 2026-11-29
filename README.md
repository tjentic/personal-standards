# Personal standards

The `personal:rules` skill covers interface changes, development migration baselines and proportionate implementation. The skill holds the full rules, so invoking it loads all of them. When this plugin is enabled in a project, its `SessionStart` hook also supplies the skill's text before the first turn and on resume, read from the installed package. Quizzes and debriefs belong to the [learning plugin](https://github.com/tjentic/learning-standards). [Engineering rules](skills/rules/SKILL.md)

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

Both native CLIs can load the plugin directly. For teams sharing rules through checked-in project instructions, the same [skill file](skills/rules/SKILL.md) can instead be selected by path at a pinned revision. Use one delivery method per project to avoid duplicating the rules. Issue tracking and bot access are independent choices.

When upgrading from the previous plugin name, change your marketplace entry and project settings from `personal-standards` to `personal`, then reinstall from the same repository.

## Learning and quizzes

Teaching and quizzing belong to the [learning plugin](https://github.com/tjentic/learning-standards): `learning:explain` teaches a concept, and `learning:quiz` asks a question, judges it against the concept's checks and records it in the learner's private record repository. After a task, ask for `learning:quiz` for a question about the work, or opt a project in through its own instructions. [Enable the learning plugin](https://github.com/tjentic/learning-standards/blob/main/docs/enable-plugin/README.md)

## Updating plugin hooks

Edit the shared command registrations in `hooks/hooks.json`. The generated Codex configuration and its Windows helper live together in `.codex-plugin/`. From the `plugin-tools` checkout at the revision pinned in CI, run `python bundle.py /path/to/this-plugin` and commit the generated bundle. CI checks the launcher and both native manifests against that revision.
