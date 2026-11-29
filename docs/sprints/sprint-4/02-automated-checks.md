# Sprint 4 Automated Check Results

**Execution date:** November 23, 2026. Windows; Node.js 24.19.0; npm 11.17.0; Python 3.13.12; Microsoft Edge.

| Verification | Actual result | Evidence |
| --- | --- | --- |
| Frontend type check and current asset build | Passed | [Types](evidence/regression/frontend-typecheck.txt), [build](evidence/regression/frontend-build.txt) |
| Final-regression backend suite | 158 passed, 3 skipped, 1 warning | [Log](evidence/regression/backend.txt), [JUnit](evidence/regression/backend-tests.xml) |
| Separate deployment-entry checks | 4 passed | [Log](evidence/regression/deployment-entry.txt) |
| Title API/browser checks | 15 passed | [Results](evidence/regression/title-suite/title-browser-results.json) |
| Cover browser checks | 14 passed, including page-error check | [Results](evidence/regression/cover-suite/cover-browser-results.json) |
| Isolated cover checks | 10 passed | [Results](evidence/regression/module-suite/cover-module-results.json) |
| Existing full browser scenarios | 16 groups passed | [Log](evidence/regression/full-browser.txt) |
| Added fresh-login persistence | Passed | [Results](evidence/regression/full-browser/full-browser-results.json) |
| Additional detail failure/retry | Recovery and page-error checks passed | [Results](evidence/regression/detail-recovery/detail-recovery-results.json) |
| Single-repository release build/package | Passed | [Build](evidence/delivery/release-build.txt), [package](evidence/delivery/package-release.txt) |
| Fresh frontend/backend installation | Passed | [npm](evidence/delivery/fresh-npm-install.txt), [Python](evidence/delivery/fresh-backend-setup.txt) |
| Independent export build/package | Passed; same compiled-file hashes | [Build](evidence/delivery/fresh-release-build.txt), [package](evidence/delivery/fresh-package-release.txt) |
| Fresh-environment backend suite | 158 passed, 3 skipped, 1 warning | [Log](evidence/delivery/fresh-backend-tests.txt) |
| Fresh delivery/deployment checks | 12 integrity + 4 deployment-entry checks passed | [Log](evidence/delivery/fresh-delivery-tests.txt) |
| Fresh Python dependency consistency | No broken requirements | [Log](evidence/delivery/fresh-pip-check.txt) |
| Full browser scenarios against compiled delivery | 16 groups passed | [Log](evidence/delivery/compiled-full-browser.txt) |

The first regression verified the inherited Sprint 3 application. Later delivery changes affect scripts/configuration/documentation; the fresh-environment and compiled-browser runs verify the resulting delivery. Counts from repeated suites are kept separate rather than added into a larger pass total.

The three skipped backend tests require PostgreSQL concurrency/migration behavior. The warning concerns the existing Starlette/httpx test client. The exact 5 MiB cover boundary is a client screening check with a stubbed response; the live browser separately verifies rejection one byte above it. An empty FileList simulates cancellation. These results apply to the recorded local SQLite environment.
