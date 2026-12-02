# Backlog dashboard

**Source of truth:** GitHub issues and pull requests. This page is a live navigation layer, not a task tracker or historical status report.

## Live issue filters

- [All open issues](https://github.com/JM-Brun/llm-lab/issues?q=is%3Aissue+state%3Aopen)
- [P0 — critical blockers](https://github.com/JM-Brun/llm-lab/issues?q=is%3Aissue+state%3Aopen+label%3AP0)
- [P1 — structural priorities](https://github.com/JM-Brun/llm-lab/issues?q=is%3Aissue+state%3Aopen+label%3AP1)
- [P2 — bounded work](https://github.com/JM-Brun/llm-lab/issues?q=is%3Aissue+state%3Aopen+label%3AP2)
- [P3 — optional and deferred work](https://github.com/JM-Brun/llm-lab/issues?q=is%3Aissue+state%3Aopen+label%3AP3)
- [Issues missing a priority](https://github.com/JM-Brun/llm-lab/issues?q=is%3Aissue+state%3Aopen+-label%3AP0+-label%3AP1+-label%3AP2+-label%3AP3)
- [Open pull requests](https://github.com/JM-Brun/llm-lab/pulls?q=is%3Apr+is%3Aopen)

The [issue-governance contract](issue-governance.md) defines classification, dependency and closure rules. Priority is not execution order: select work only after checking blockers, readiness and the latest evidence in its owning issue or PR.

## Review cadence

At the start of a work session:

1. Re-run the live filters and inspect recently updated issues and pull requests.
2. Confirm that blockers and dependencies still hold.
3. Select one active learning or engineering slice; keep parallel work bounded.
4. Record decisions and evidence in the owning issue or PR.
5. Update this page only when a live filter or governance entry point changes.

Historical handoffs and snapshots are retained under [the documentation archive](archive/README.md). They are evidence of past decisions, not statements of current status.
