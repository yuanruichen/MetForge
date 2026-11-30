# Install and update MetForge

## Codex

From your MetForge checkout, run `bash scripts/install-codex-skills.sh` in a Bash environment with `rsync` and `diff`. The script installs the five independent skills in `${CODEX_HOME:-$HOME/.codex}/skills` by default. Pass `--dest PATH` to target a different Codex skill directory. Open a fresh Codex chat after installation or updates.

Run these commands from your existing checkout to update and verify it.

```bash
git pull --ff-only
bash scripts/install-codex-skills.sh --prune
bash scripts/install-codex-skills.sh --check
```

Use the same `--dest PATH` for both installer commands if you set one during installation. `--prune` removes obsolete entries tracked by this installer, including the retired `metforge-model-diagnose` entry. Use `$metforge-analysis` for model diagnosis. Keep any custom changes to a managed skill in your source checkout before syncing its installed copy.

## Claude Code

```text
/plugin marketplace add yuanruichen/MetForge
/plugin install metforge@metforge
```

Invoke the installed skills with names such as `/metforge:metforge-project`. [Marketplace manifest](../.claude-plugin/marketplace.json)

## Hermes

```bash
hermes skills tap add yuanruichen/MetForge
hermes skills install yuanruichen/MetForge/skills/metforge-project
```

Use the same install form for the other skills, replacing `metforge-project` with the desired directory name. [Skill directories](../skills/)
