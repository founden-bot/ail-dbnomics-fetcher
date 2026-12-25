# AIL fetcher for DBnomics

Fetch time series from [AI Layoffs (AIL)](https://ailayoffs.org/): US layoff and closing notices (WARN notices) by week
and state since January 2016.

Provider code: `AIL`. One dataset, `weekly-layoff-notices`, with one series per area and figure:

- `NOTICES_FILED`: notices filed in the week
- `WORKERS_IN_NOTICES`: workers in those notices
- `WORKERS_SCHEDULED_8W`: workers in layoffs on file that start in the next eight weeks
- `WORKERS_STARTING`: workers whose layoff starts in the week

`TOTAL` holds only the states whose lists give both dates in every year since 2016, so it compares over time and is not a
count for the whole country. Weeks run from Sunday to Saturday at the source and are filed here under the ISO week that
holds the Saturday. Weeks to come are left out; weeks younger than 60 days carry `OBS_STATUS` `P` (provisional).

Sources are the two public files of the provider (this fetcher is written and maintained by the provider), renewed every
week at the same address:

- <https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data/us-weekly-layoff-notices-total.csv>
- <https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data/us-weekly-layoff-notices-by-state.csv>

Data licence: CC BY 4.0. Attribution: "AI Layoffs, ailayoffs.org". Columns, method and limits:
<https://huggingface.co/datasets/ailayoffs/us-weekly-layoff-notices>

## Install

Pre-requisites: [uv](https://uv.astral.sh/).

Optional: [Lefthook](https://github.com/evilmartians/lefthook) and [Just](https://github.com/casey/just) if you want Git hooks that automatically run quality checks (see [Code Quality](#code-quality)).

```bash
git clone https://github.com/founden-bot/ail-dbnomics-fetcher.git
cd ail-dbnomics-fetcher
uv sync

# Optional: install Git hooks managed by Lefthook
uvx lefthook install
```

## Usage

```bash
mkdir -p source-data converted-data
uv run python download.py source-data
uv run python convert.py source-data converted-data
```

## Code Quality

Run the quality checks manually with:

```bash
just check
```

If Lefthook is installed, the same checks run automatically on each commit.

To remove hooks later:

```bash
uvx lefthook uninstall
```

The pre-commit hook is defined with [Lefthook](https://github.com/evilmartians/lefthook) and executes `just check` powered by [Just](https://github.com/casey/just).

If you use [VS Code](https://code.visualstudio.com/), you can install the [recommended extensions](.vscode/extensions.json) and benefit from automatic linting and type checking in the editor.
