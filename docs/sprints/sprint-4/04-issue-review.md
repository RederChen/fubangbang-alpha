# Sprint 4 Findings and Final Acceptance

| Finding | Recorded problem | Final treatment | Status |
| --- | --- | --- | --- |
| S4-F01 | The old packager required independent frontend/backend Git top-level checkouts. | Select source from the shared parent repository or a verified export and verify the matching ZIP. | Resolved |
| S4-F02 | The release version helper rejected the parent repository and produced unversioned metadata. | Record the actual parent commit and actual source/asset hashes, including uncommitted snapshot identity. | Resolved |

These are local review identifiers. Their repository submission is tracked by [GitHub Issue #4](https://github.com/RederChen/fubangbang-alpha/issues/4), added on November 29 as a retrospective submission record; it does not alter the original execution dates. [Resolved findings](evidence/resolved-findings.json) and the actual single-repository/independent packaging logs provide acceptance evidence.

| Engineering task | Accepted outcome |
| --- | --- |
| A10 | Final core-flow regression passed, with actual results and running images. |
| A11 | Fresh installation/build/startup, compiled routing, restart persistence and verified packaging passed. |
| A12 | Final source/build, English records, evidence, screenshots, manifests and complete archive were consolidated and checked. |

**Sprint 4: 3/3 engineering tasks. Alpha: 12/12 engineering tasks.** The verification checklist has 28 accepted groups (21 regression, 5 delivery and 2 consolidation). These group counts are distinct from engineering task counts.

The database scope is local SQLite; the three PostgreSQL-only regression skips remain reported. The historical Sprint 1–3 records and preserved Sprint 3 ZIP are retained. Current local source identity comes from the source/build manifests; the original local consolidation preceded this Git submission. The Git submission records the final source and acceptance materials without changing those original execution records.
