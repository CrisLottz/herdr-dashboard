# Changelog

Versions are `MAJOR.MINOR.PATCH`, newest first. The commits hold the detail.

## Unreleased

- The sidebar and the strip come back by themselves after Herdr restarts (#2).
- GPU usage on Windows counts every engine, so local AI models and other compute work show up; before, only the 3D engine did (#6).
- The README opens with the project's logo, badges and links, and the repo has its own logo and social preview card.
- The logo and the social preview card have a style of their own: an amber phosphor screen (#8).

## 0.2.0 — 2026-11-05 · herdr-dashboard

- `pcmon` becomes `herdr-dashboard`: a sidebar with the agents' CPU and RAM, the dev ports and the pane that owns each one, and the git worktrees with their branch, changes and pull request. You can jump to a pane, open or stop things from the keyboard.
- Linux support next to Windows, with tests on both in CI.
- A `status` command for Herdr's tab bar.
- Everything in English, with a Spanish section in the README (#1).

## 0.1.0 — 2026-11-05

- First version, as `pcmon`: a system monitor for the Windows terminal and Herdr.
