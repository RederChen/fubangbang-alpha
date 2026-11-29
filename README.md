# Fubangbang Alpha Sprint Archive

Campus second-hand trading and information-sharing platform for EE308FZ Software Engineering.

## Start Here

1. [Install, rebuild and run the final application](source/README.md).
2. [Sprint 4 final implementation and verification](docs/sprints/sprint-4/README.md).
3. [Sprint 4 running images](docs/sprints/sprint-4/SCREENSHOTS.md).
4. Earlier records: [Sprint 1](docs/sprints/sprint-1/README.md), [Sprint 2](docs/sprints/sprint-2/README.md), [Sprint 3](docs/sprints/sprint-3/README.md).

## Final Engineering Progress

| Sprint | Accepted engineering tasks |
| --- | --- |
| Sprint 1 | A01–A04: baseline, automated checks, core-flow acceptance and investigation |
| Sprint 2 | A05–A07: shared title rule, implementation and regression |
| Sprint 3 | A08–A09: cover extraction and affected-flow verification |
| Sprint 4 | A10–A12: final regression, delivery verification and evidence consolidation |

**Sprint 4: 3/3. Alpha engineering plan: 12/12.** Reporting activities are outside this engineering count.

Sprint 4 records 28 accepted groups: 21 final-regression, five delivery and two consolidation groups. Backend regression was 158 passed and three PostgreSQL-only skips. The fresh installation passed 12 integrity and four deployment-entry checks, and 16 full-browser scenario groups on the compiled application.

## Directory Layout

```text
source/CampusLink/           Current frontend, backend, delivery scripts and tests
docs/sprints/sprint-1/       Preserved baseline records
docs/sprints/sprint-2/       Preserved title-validation records
docs/sprints/sprint-3/       Preserved cover-refactoring records
docs/sprints/sprint-4/       Final records, evidence and twelve running images
submission/                 Existing coursework materials
```

The independent application ZIP verified for Sprint 4 contains 207 selected source files and 61 compiled files. This repository maintains the application source and the sprint records. After cloning or updating, build the current source with `npm run build:release` before `npm run start:delivery`; historical packaged releases retain their original contents.

Local execution/consolidation occurred November 23, 2026; the planned Sprint 4 reporting period is November 27–28. Original evidence timestamps and source fingerprints remain intact. Each sprint directory has its own file manifest; historical root manifests describe the initial import. The complete frozen archive and its root FINAL-MANIFEST.json are separate delivery artifacts.
