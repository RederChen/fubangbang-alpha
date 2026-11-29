# Fubangbang Sprint 4 Final Verification and Delivery Records

**Planned sprint period:** November 27–28, 2026  
**Local execution and consolidation:** November 23, 2026

Sprint 4 accepts the Alpha delivery through final regression, fresh installation/build/startup verification and evidence consolidation. The original real execution timestamps remain in the records.

| Record | Contents |
| --- | --- |
| [Implementation and delivery](01-implementation.md) | Eight delivery-related file changes and source/build identity |
| [Automated checks](02-automated-checks.md) | Regression, fresh-environment and compiled-browser results |
| [Browser acceptance](03-browser-acceptance.md) | Core workflows, fresh setup and restart persistence |
| [Issue review and final acceptance](04-issue-review.md) | Resolved findings and A10–A12 acceptance |
| [Screenshot gallery](SCREENSHOTS.md) | Twelve original running images with English captions |
| [Startup guide](STARTUP-GUIDE.md) | Installation and both local entry points |

| Scope | Accepted result |
| --- | --- |
| A10 — Final regression | 21 acceptance groups passed |
| A11 — Delivery build/startup | 5 acceptance groups passed |
| A12 — Evidence/archive consolidation | 2 acceptance groups passed |
| Sprint 4 engineering tasks | **3/3** |
| Alpha engineering task register | **12/12** |

The 28 acceptance groups are verification groupings; they are distinct from test-case counts and the three engineering tasks. Backend regression is 158 passed and 3 PostgreSQL-only cases skipped. The fresh environment also passed 12 delivery-integrity and 4 deployment-entry checks, plus 16 complete browser scenario groups on the compiled application.

The selected source snapshot is `aaeae59792448dc8168b30f1ce511f3e50e068de226780926ef5e2b92295ee5c`, based on parent commit `38912740e22f20d3b4e718bff6ef814c08050da2` and including the recorded uncommitted source. The verified standalone application export contains that source, its export manifest and the tested compiled site. This Git repository maintains the current application source under `source/CampusLink/`; rebuild after cloning or updating, following the [source startup instructions](../../../source/README.md). The standalone ZIP startup is also described in the linked guide.

Evidence is grouped under `evidence/regression/` and `evidence/delivery/`. Paths in copied text/JSON logs use placeholders and JUnit hostnames are omitted; outcomes, dates, source hashes and screenshots are retained. [Acceptance results](evidence/acceptance-results.json), [consolidation checks](evidence/CONSOLIDATION-CHECKS.json) and [the sprint file manifest](evidence/FILE-MANIFEST.json) connect the records. The consolidation checks describe the separately preserved frozen final archive. Its root FINAL-MANIFEST.json belongs to that archive, not to the current Git tree. [The source identity map](evidence/SOURCE-COMMIT-MAP.json) connects all 207 originally tested source files with this Git submission; original logs and screenshots are preserved.
