# Project to Interview

A Codex skill for **technical interview preparation from real code**. Turn a repository or project description into a study plan for a specific engineering role. Get separate estimates for explaining the project in an interview and rebuilding its core independently.

[中文说明](README.md) · [Skill instructions](SKILL.md) · [Runnable example](examples/lru_cache.py) · [MIT License](LICENSE)

## Try it in a minute

Clone this repository, open it in Codex and paste the prompt below.

```sh
git clone https://github.com/songshihua/project-to-interview-skill.git
```

```text
Follow ./SKILL.md to analyze ./examples/lru_cache.py.
I know Python dictionaries. I have seven days, two hours a day,
to prepare for a backend engineering interview. Answer in English.
```

A sample exercise asks you to trace a cache of size two. Write A, write B, read A, then write C. Which key disappears? Remove the read refresh in a practice copy, predict which assertion fails, then run `python examples/lru_cache.py -v` from the repository root. The example uses only the Python 3 standard library.

## Install for use across projects

Clone into the default personal skills directory. With a custom `CODEX_HOME`, use its `skills/project-to-interview-skill` subdirectory instead.

**Windows PowerShell**

```powershell
git clone https://github.com/songshihua/project-to-interview-skill.git "$HOME\.codex\skills\project-to-interview-skill"
```

**macOS / Linux**

```sh
git clone https://github.com/songshihua/project-to-interview-skill.git "$HOME/.codex/skills/project-to-interview-skill"
```

Start a new Codex session in the project you want to study. If the skill is missing, check that `SKILL.md` is directly inside the installed folder and restart Codex.

```text
$project-to-interview-skill Analyze this repository for an ML inference
engineer interview. I know PyTorch, have no GPU, and can study 90 minutes
per day for 10 days. Separate local exercises from hardware-only checks.
```

## What you get

1. **Time estimates** in cumulative hours and study days for understanding, reproducing, explaining and rebuilding the core.
2. **A staged roadmap** with code entry points, daily deliverables, checkpoints and interview follow-ups.
3. **A daily budget** for theory, code reading, implementation, analysis and speaking practice.
4. **A role-specific priority table** connecting topics to evidence in the project.
5. **A first action and a stopping point** for this round, with remaining work toward independent development.

The skill uses read-only analysis by default and has no runtime dependencies of its own. Timelines are estimates. Recalibrate them after completing a stage. When only a description is available, the plan should identify assumptions and verification gaps.

## Contribute

Try the [review scenarios](tests/scenarios.md) before submitting changes. For [feedback](https://github.com/songshihua/project-to-interview-skill/issues), share a sanitized prompt, the available time and one concrete mismatch. Keep private code and credentials out of public issues.
