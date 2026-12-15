# Tests

This directory contains the project’s test suites and the practical notes for running and extending them.

This is the main testing handbook for the repo. Keep setup, suite purposes, commands, workflow, and maintenance notes here. Keep `README.md`, `ARCHITECTURE.md`, and `DECISIONS.md` to short testing summaries with links back to this file.

## What Lives Here

- `tests/py/` - pytest coverage for backend validation, Flask routes, database helpers, and structured logging
- `tests/js/unit/` - Vitest coverage for browser-module helpers and DOM-bound client logic
- `tests/js/e2e/` - Playwright coverage for the full browser UI against a live Flask server

The suites are layered on purpose:

1. pytest checks backend rules and edge cases quickly, without a browser
2. Vitest checks client-side helper logic and browser-module failure paths in jsdom
3. Playwright checks the full UI, network behavior, and cross-module interactions in a real browser

Options coverage includes preference loads that overlap control refreshes, newer workspace loads, local edits, and the sign-in handoff to Access. The Access browser tests simulate a shrinking and panning visual viewport to check that credential fields stay visible and the backdrop still covers the header. Provider-only mobile qualification also checks backdrop dismissal after credential creation. Desktop browser emulation doesn't open an iPhone keyboard, so verify focus zoom and keyboard dismissal on an actual iPhone when changing these behaviors.

Session unit tests delay authentication failures across cookie changes and sign-in navigation, including a delayed error body, while checking that current-session failures still redirect. The Access journey holds a real anonymous denial until a later sign-in starts loading, then checks that both tabs retain the restored workspace.

Status Monitor chart coverage checks mobile preview selection, separate pop-up actions, canceled touches, scrolling, and keyboard dismissal in Vitest. Playwright checks dense legends at narrow widths, native touch scrolling over both charts and their pop-up buttons, and the resulting run and History navigation. Scroll gestures use explicit CDP touch start, move, and end events so Linux and macOS exercise the same native input path, and wait for `scrollend` before the next tap. Desktop coverage preserves direct chart actions; run these browser checks in both source and bundle asset modes.

Workspace file behavior is intentionally split across all three layers: pytest owns route/path-safety checks plus owner-scoped copy/touch/overwrite/append sinks, destination preflight, safe write failures, scheduled-run exit status, file/run source resolution, file comparison limits, and shell-style formatting; Vitest owns browser command parsing, fail-closed file-descriptor redirects, output capture, and Files browser sorting, filtering, full-row activation, parent navigation/drop targets, quota, desktop inspector, and action-menu behavior; and Playwright covers the live desktop inspector/full-view workflow plus the narrow-screen browser and focused viewer.

Project workspace behavior follows the same split: pytest owns project routes, schema, migration, assessment profiles and cycle services, the shared bounded-action registry, exact Project target resolution, IPv6-safe probe URLs, typed probe OpenAPI payloads and examples, probe-plan digests, anonymous and protected probe launches, privacy-safe probe failure logs, observed and retryable protected-material cleanup across prelaunch and run lifecycle failures, cross-cycle finding reconciliation, shared active-cycle, coverage, fix-first, finding-change handoffs, assessment-batch parent/event schema, safe-default preview compilation, exact plan deduplication and frozen-check mappings, managed Nuclei template health, scanner-prefixed validation, protected-file-safe scan locking, locked refresh, launchable rebuild enforcement, snapshot-pinned batch start, aggregate failure diagnosis, atomic confirmed-start snapshots and replay, immutable retry previews and source lineage, serialized batch/target/owner/instance claim limits, fixed concurrency and chunking limits, single-cycle fairness deferral logs, exact item revalidation, Project-linked heterogeneous child launches, notification suppression, sanitized finalization events, post-commit terminal operator milestones, cross-chunk advancement, truthful active-run cancellation, failed-signal rollups, lifecycle cancellation conflicts and fresh-request behavior, kind-isolated startup recovery, abandoned-claim release, live-run attachment, bounded missing-run retries, scope, runtime, and permission-loss settlement, deterministic progress with distinct skipped outcomes, bounded list/detail/item/event routes, latest-attempt paging, owner-isolated read cursors, owner-scoped Status Monitor projections, bounded external ZAP jobs and prepared Atlas draft reads, private OAST reservation, ready-only launch, run binding, and redacted interaction evidence, Web Surface reads, filters, and visual comparisons, overview and monitoring payloads, packages, reports, history/share integration, public CVE risk and NVD advisory storage, Project/no-Project risk projections, and persistence edge cases; Vitest owns Projects modal, Entity select-mode scroll preservation, Assessment coverage, probe parsing, terminal output, per-tab confirmation, lifecycle invalidation, and same-tab run binding, private OAST recovery, polling, confirmation, and redacted status rendering, Assessment batch Nuclei preflight, update/retry controls, in-page draft restoration, in-place planner and polling refresh, and Status Monitor rendering, ZAP plan confirmation, job recovery, and explicit Atlas import review/apply, fix-first, finding-change rendering, the Web Surface gallery with its shared filters, comparison states, grouping, and full-image navigation, shared Overview/Findings summaries, exact-cycle and priority-filter navigation, desktop/mobile Monitoring tab rendering, compact finding-risk labels, history drawer, Files metadata, and package-wizard browser behavior; Playwright covers full user flows when focus, navigation, or live browser state is the important risk, including Project Entity row selection that retains its reading position, bounded Assessment preview and template-update loading states that retain their scroll position, start, managed Nuclei preflight in source and bundle modes, Status Monitor handoff, poll-safe scroll and focus, reload, cancellation, and retry lineage, lazy mobile-width probe planning, declined and reload-invalidated confirmations, a harmless confirmed probe that streams in the same tab and reaches History and its Project, authenticated Web Surface image retrieval and decoding with keyboard-safe full view and package handoff, plus mobile risk acknowledgement that stays separate from watcher triage. Interactive PTY behavior is split between pytest service/route coverage, Vitest browser-controller coverage, and focused Playwright checks for the real terminal modal path.

---

## Table of Contents

- [What Lives Here](#what-lives-here)
- [Prerequisites](#prerequisites)
- [Local Setup](#local-setup)
- [Running the Suites](#running-the-suites)
- [Recommended Workflow](#recommended-workflow)
- [Suite Summaries](#suite-summaries)
  - [Access Profile Qualification](#access-profile-qualification)
  - [Pytest](#pytest)
  - [Vitest](#vitest)
  - [Playwright](#playwright)
- [History Seeding](#history-seeding)
- [Choosing the Right Test Layer](#choosing-the-right-test-layer)
- [Test Artifacts](#test-artifacts)
- [Testing Conventions](#testing-conventions)
- [Related Docs](#related-docs)

---

## Prerequisites

You need different local dependencies depending on the suite:

| Suite | Required locally | Notes |
| --- | --- | --- |
| `pytest` | Python, repo virtualenv, Python dev dependencies | Normal backend coverage does not require Docker |
| `Vitest` | Node.js, npm dependencies | Runs in jsdom; no Flask server required |
| `Playwright` | Node.js, npm dependencies, Playwright browsers | Uses a real browser; `.tooling/playwright.config.js` is the single-project editor/debug config and `.tooling/playwright.parallel.config.js` is the isolated parallel CLI config |
| Container Smoke Test | Docker + Docker Compose | Opt-in verification path for image/tooling changes |

Recommended local baseline:

- Python virtual environment at `.venv`
- Python deps from [app/requirements.txt](../app/requirements.txt) and [requirements-dev.txt](../requirements-dev.txt)
- Node deps from [package.json](../package.json)
- Playwright browsers installed through the project npm tooling

---

## Local Setup

For the general repo setup, use [README.md](../README.md). For test-specific local setup, the normal path is:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r app/requirements.txt -r requirements-dev.txt
npm install
npx playwright install
```

Notes:

- `npm run test:pytest` uses `.venv/bin/pytest` automatically when the repo virtualenv exists
- `npm run test:pytest:fast` skips only the scenarios marked `release_integration`; `npm run test:pytest:release` runs those release-boundary scenarios on their own
- keep the Python virtualenv active for lint and backend debugging work
- `Vitest` and `Playwright` use the repo-local npm dependencies; do not rely on global installs
- most day-to-day test work does not require Docker
- CI runs the Postgres backend lane automatically. Locally, use `npm run test:postgres` to run the Postgres smoke, route, and migration integration tests against isolated databases or schemas. The route smoke exercises browser and API Assessment reads, configured CVE feed status, protected HTTP-profile references, managed Nuclei preflight and aggregate template-failure diagnosis, and compatible completed-run reconciliation through the configured app. The configured-app startup smoke also performs a complete cold start, including migrations and the bundled EPSS/KEV baseline import, so it allows extra time for a contended shared runner without treating elapsed startup time as a performance assertion. The helper uses `DARKLAB_TEST_POSTGRES_DSN` when it is set; otherwise it starts a disposable Docker Postgres container and removes it and its anonymous volumes after the run. You can also pass `--postgres-dsn` to pytest directly, or use `bash scripts/run_postgres_tests.sh --compose` to run the same lane against the bundled Compose Postgres service without publishing the database port.
- Compose Postgres runs reuse a private dependency environment under `$DARKLAB_TEST_COMPOSE_VENV_PARENT/darklab-postgres-test-venvs` (the parent defaults to `/data`). Requirements, the preparation helper, Python/ABI, OS release, libc, and installed base-image package versions determine the cache key. A lock protects construction; interrupted installs are rebuilt, and completed environments can serve concurrent runs. Remove this test-only cache while no Compose test runs are using it to resolve dependency ranges again or reclaim old entries. The helper doesn't migrate the shared base database: fixtures own their isolated schemas or databases.
- the container smoke test is slower and is meant for Dockerfile, dependency, and toolchain validation rather than the normal fast iteration loop

---

## Running the Suites

Run the full sets before merging or releasing:

```bash
npm run test:pytest
npm run test:unit
npm run test:e2e:source
npm run test:e2e
```

For a quicker backend loop while you're editing, run:

```bash
npm run test:pytest:fast
```

The fast command covers normal backend and route behavior. The complementary
`npm run test:pytest:release` covers slower production installers,
publication, signing, and backup/restore paths. Its publisher coverage runs the
real release shell script against stubbed Docker, registry state, and runner
identity so first publication, retry, and immutable-tag conflicts stay aligned
with CI without contacting a registry. Production Compose coverage also pins
the isolated ZAP/OAST worker profiles, shared durable mounts and database
settings, fixed credential bindings, read-only runtime, health checks, and the
entrypoint's allowlisted process-role dispatch. CI runs both required serial
lanes at the same time, retains separate JUnit, slow-test, and file-timing
reports, and verifies that their node IDs are disjoint and add up to the
unchanged complete suite. `test-results/pytest-timings.json` also records collection,
setup/call/teardown, selected IDs and test-process/child CPU time. Set
`PYTEST_TIMING_JSON` to a report path to collect the same evidence locally.
Environment overrides are recorded as presence flags, with no DSNs, argument
values or captured output. Session timing begins after conftest imports; it
doesn't include dependency installation or database-server CPU.

Playwright writes per-spec/project attempt timings and successful navigation
percentiles under `test-results/timings/`, and prints a
`DARKLAB_PLAYWRIGHT_TIMINGS` JSON summary in every CI job trace. It includes
asset mode, revision, configured server count, selected projects and worker count.
Retries remain separate attempts; navigation duration is not prompt-readiness or
paint time. Full browser artifacts retain the existing failure-only policy.

The startup measurement cases record a fresh browser context and a reload
separately, without canceling welcome. They verify that the visible composer
accepts input and retain prompt latency, first paint, DOM readiness, completed
startup request counts by fixed category, and static cache hits. The server is
already ready in both samples; these aren't cold-server measurements or timing
pass/fail budgets. Unknown attachment fields and request URLs aren't retained.

Disposable Postgres pytest runs also write
`test-results/timings/postgres-container.json` and print
`DARKLAB_POSTGRES_TIMINGS`. Client CPU and cgroup v2 database-container CPU are
separate; the record includes PostgreSQL version, test-command wall time, and
container-lifetime peak memory. Unsupported container counters are `null`.
Preparation and image pulls precede that measurement. Host, Compose, and CI
service targets don't expose those container counters through this helper;
low client CPU alone doesn't identify a database wait.

Use `npm run test:pytest`, not just the fast command,
for the final local backend check.

`test_deployment_operations.py` qualifies the generated helper's access commands, exact argument forwarding, private host output, retained-file recovery, interruption cleanup, managed-file and image checks, and configuration evaluation through the real Python checker. Current-input cases honor custom local roots and replacement mounts while ignoring unused host YAML; explicit candidates still replace the selected overlay. Host identity checks cover GNU and BSD `stat`, missing or invalid metadata, matching inode numbers on different devices, and destination replacement with a regular file or symlink. Required filesystem cases extract and execute the generated helper's actual private-file transport program, changing only its `/data` root. They cover safe reads and finalization, invalid paths, directory and file permissions, symlinks and hardlinks, size bounds, empty in-flight retention, and retrievable output after rejected finalization. Its Docker stub records arguments separately and never logs credential bytes. With `DARKLAB_DEPLOY_TEST_IMAGE` set to a locally built release image, its opt-in container cases exercise SQLite and Postgres installations, stopped and unhealthy services, bootstrap and operator grants, confirmation and lockout rejection, credential retrieval, and configuration checks that preserve deployment data. Each container case removes its test project and volumes.

Backup coverage checks the optional operator Compose copy, private permissions, manifest and checksum coverage, rejection of invalid inputs before writes, and restore behavior with both older archives and existing destination overrides. Lifecycle coverage checks that the wrapper passes the override to the archive helper.

Catalog and validator coverage in `test_config_inspection.py` checks complete reviewed metadata, shared constraint bounds, fail-closed nested disclosure, sensitive count/presence summaries, bounded output, and subprocess exit behavior under broken startup configuration. The deterministic container smoke suite also invokes the installed checker with the entrypoint bypassed and invalid configuration, proving that help and sanitized validation remain available.

Configuration loader characterization in `test_config_builder.py` pins overlay and environment precedence, nested provenance, derived sizes, normalization warnings, unknown-key exclusion, and invalid-input outcomes independently of the loader implementation.

Environment example checks in `test_production_install.py` reject duplicate active or commented assignments and settings unused by the matching Compose file. They also load both templates' OIDC examples through the app's configuration loader with default and allowlist provisioning, using test credentials without contacting a provider.

Go installer checks in the same suite verify that the shared Brotli minimum is selected before a tool release. They accept patched or newer embedded versions and tools that don't use Brotli, and reject stale versions or module replacements. A fresh deterministic container smoke build checks compatibility with the packaged tools; the image SBOM and Grype scan verify the resulting vulnerability findings.

Routine container-version checks read the Dockerfile defaults through `container_version_helpers.py`. They check exact pins, build wiring, constraints, and release-evidence consistency. Independent security minimums cover the shared Go libraries, klauspost/compress for Chaos, dnsx, Nuclei, and Subfinder, and go-git, go-jose, and gRPC-Go for Nuclei. Regression cases accept routine updates and reject baseline downgrades. Fixed versions in mocked Go-tool and release-evidence inputs are controlled examples, not requirements on the installed tools.

Deterministic smoke tests check Debian's certificate path and run curl and Wget against the local HTTP fixture. They also verify that the app can import Requests and urllib3 and that Debian's Python has no duplicate copies. `test_validation.py` covers download options, including grouped flags, abbreviated names, and the `/dev/null` output exception.

The smoke corpus uses `${SCHEMATHESIS_VERSION}` and `${GAU_VERSION#v}` in version output expectations. The loader resolves these tokens from Dockerfile defaults; `#v` removes a leading `v`. Missing or unpinned versions fail rather than weakening the output assertion. A stale installed binary still fails against the resolved version. Capture helpers retain the real CLI output for review; keep these tokens when updating the JSON expectations.

Schemathesis coverage accepts reports explicitly marked with the qualified release and rejects unqualified versions. Parser regressions cover non-printable and oversized generated names in path, query, and body parameters, stable SHA-256 labels, private-value omission, and the 32-name boundary. `test_container_security.py` checks that the Dockerfile and isolated constraints match the independent parser contract. `scanner_qualification.py` runs the real scanner against disposable APIs in both preparation and CI: every enabled check, GET/HEAD, OpenAPI 3.0/3.1, private-data handling, actual operation request counts within the reviewed example budget, and incomplete reports are covered. It also runs the Schemathesis parser and evidence-persistence tests and the existing application compatibility selection. Skipped, empty, failed, or changing-input results cannot advance the pin. `test_scanner_qualification.py` covers promotion, failure retention, source isolation, major/downgrade review, and stale receipts; `test_dependency_updates.py` covers preparation/check integration and dependency triggers. The container smoke corpus separately checks the installed CLI's help and version output. See [Dependency Version Tracking](../CONTRIBUTING.md#dependency-version-tracking) for commands and qualification artifacts.

Run focused slices while iterating:

```bash
bash scripts/run_pytest.sh -c .tooling/pytest.ini --rootdir=. tests/py/test_routes.py -v
npm run test:unit -- tests/js/unit/history.test.js tests/js/unit/runner.test.js
npm run test:e2e -- tests/js/e2e/failure-paths.spec.js
bash scripts/run_playwright.sh tests/js/e2e/failure-paths.spec.js --grep "history"
```

List the live suites without running them:

```bash
bash scripts/run_pytest.sh -c .tooling/pytest.ini --rootdir=. --collect-only -q
npx vitest list --config .tooling/vitest.config.js
npx playwright test --config .tooling/playwright.parallel.config.js --list
npx playwright test --config .tooling/playwright.demo.config.js --list
npx playwright test --config .tooling/playwright.demo.mobile.config.js --list
npx playwright test --config .tooling/playwright.capture.desktop.config.js --list
npx playwright test --config .tooling/playwright.capture.mobile.config.js --list
```

The direct Playwright commands above only list dedicated suites. Use `bash scripts/run_playwright.sh ...` for actual end-to-end runs so the approved helper handles assets, ports, isolated servers, and failure logs.

The default Postgres helper runs live backend cases and Postgres operator variants.
Ordinary cases use `postgres_current` or `operator_db`, backed by a session-owned
migrated template and an independent database per test. The helper closes all
template connections and disables new connections before cloning. Roles without
`CREATEDB`, and host databases with a custom encoding or locale, retain schema
isolation. Migration, startup, schema-rejection, and initialization-failure
contracts continue using the empty `postgres_schema` fixture. Fixtures close
connections before cleanup; only names created and recorded by this invocation
can be force-dropped after an interrupted test. Template regressions qualify the
ledger, indexes, sequences, functions, triggers, foreign keys, committed-row
isolation, schema fallback, failed initialization, and cleanup.
The Postgres browser helper builds the same production-migrated template once
for the invocation and gives each selected server a separate target. Private
connection metadata stays in the helper's secret directory and is removed after
Playwright stops its servers, including failed or interrupted runs. Existing
connection options are preserved, with an explicit target search path. Pass
`--postgres-fresh` through `bash scripts/run_postgres_tests.sh --browser -- ...`
to start each server from an empty isolated schema and exercise real startup.
The dedicated pytest cold-start smoke also retains production initialization.
SQLite operator cases, SQLite FTS search, and offline backend/dialect/migration
checks run in the required fast lane. Reporting-only options keep the helper
selection; explicit pytest arguments retain their normal selection behavior.
Small unmarked operator-policy checks remain alongside live cases; excluding
only explicitly marked SQLite variants prevents a missing Postgres marker from
silently losing integration coverage. Helper regressions exercise argument
forwarding without a database or container.

Playwright notes:

- `npm run test:e2e` delegates to [`scripts/run_playwright.sh`](../scripts/run_playwright.sh), which clears the configured e2e ports, keeps local Playwright output quiet by default, captures isolated server logs under `test-results/e2e-server-logs/`, and prints server log tails only when Playwright exits non-zero. Each server keeps the shipped catalogs under `app/conf` and writes only its private settings overlay to a per-slot temporary directory. The helper uses [.tooling/playwright.parallel.config.js](../.tooling/playwright.parallel.config.js) unless a `--config` argument is supplied. Add `--debug-logs` when live app/server logs are needed, `--ci` for CI-style retries, `--serial` to force one isolated project while debugging worker contention, `--server-timeout <ms>` to give slower hosts more startup time, `--asset-bundle-mode source` to debug source-file loading instead of the default bundles, `PLAYWRIGHT_PROJECT_COUNT=N` to tune worker load, or `--force-color` when color must be forced through non-TTY output.
- Bundle-mode runs check `npm run assets:fresh` before starting servers. The recorded fingerprint includes all static inputs, build scripts, configuration, npm manifests, the installed esbuild version, and Node major compatibility. The gate checks generated-file membership and hashes plus decompressed sidecar integrity; changes require `npm run assets:sync`. CI lint still runs the full build and working-directory reproducibility checks.
- Browser CI caches package downloads and headless Chromium under a lockfile/CI-configuration key, with runner and platform separation. `npm ci` still installs the locked tree, and Playwright still installs required OS dependencies. A cold cache downloads the same pinned browser; headed local/capture workflows retain their normal browser installation.

- `npm run test:e2e:source` runs a source-mode Playwright slice against the four-profile access matrix, Project Assessment lifecycle, boot resilience, share/permalink flows, shell-output entity actions, and the high-risk lazy shell surfaces. Its lazy-surface check also runs a workflow terminal command before the Workflows controller has loaded, which keeps cold-start command lifecycle regressions covered. It is included in `npm test` and runs as a separate required GitLab job, so browser-native ESM import loading stays covered even though the full browser suite stays in bundle mode.
- The wrapper defaults `PW_DISABLE_TS_ESM=1` because the repo's current Playwright configs/specs are plain JavaScript and do not require Playwright's TypeScript/ESM loader. Set `PW_DISABLE_TS_ESM=0` only when adding TypeScript Playwright files that need the loader.
- Browser runs use `retain-on-failure` tracing, so artifacts include the original failed attempt even when its retry passes. CI retries once, but `failOnFlakyTests` keeps the job red if that retry passes. `forbidOnly` also rejects focused tests before they can quietly reduce the suite.
- plain `npx playwright test` uses [.tooling/playwright.config.js](../.tooling/playwright.config.js), the single-project config intended for VS Code Test Explorer and focused local debugging
- Spec weights come from measured CI durations, include the first open project's fixed qualification work, and warn when a new spec uses the fallback. Focused helper commands collect the requested selection first and start only its isolated servers. Project ports, profiles, and test assignment stay stable; a failed preselection falls back to the full server set and normal Playwright error reporting. Interactive UI/debug runs keep all configured servers available. Timing summaries distinguish the configured worker cap from peak busy workers.
- Each parallel project allows one browser worker and gets its own Flask server port plus isolated `APP_DATA_DIR` state. Separate projects run concurrently within the global worker limit. This applies to the normal CLI suite and the Postgres qualification matrix, keeping concurrent test workers on separate servers.
- modal interaction specs wait for app-level `data-interaction-ready` markers before driving real keyboard focus movement, keeping focus-trap coverage browser-native without fixed sleeps or synthetic key events
- Assessment preview and template-refresh fixtures hold their responses until loading-state and scroll checks finish. These checks control response timing instead of relying on a brief fixed delay to catch a busy state.
- Multi-step token, logout, and provider journeys have individual time budgets for their page loads and refreshes. Comparison anchor checks capture the highlighted row at the navigation event so a busy runner doesn't miss its brief pulse.
- Access-profile qualification waits up to 30 seconds for the shell URL and `DOMContentLoaded` after sign-in and reload, then checks prompt readiness. This keeps navigation out of the five-second URL assertion budget and avoids waiting for unrelated assets to finish loading.
- The local HTTPS provider keeps its identity in a private cookie for each browser context. New contexts, including retries, get a fresh provider identity. The linking journey also clears any operator link left by an interrupted attempt through the app's authenticated API before starting its browser flow.

---

## Recommended Workflow

Use the smallest useful layer first:

1. backend/config/route/logging changes:
   run `pytest` first
2. browser-helper or DOM-bound client logic:
   run `Vitest` first
3. browser-visible integrated behavior:
   run focused `Playwright` coverage after unit/backend checks
4. Dockerfile, base image, or packaged-tool changes:
   run the container smoke test before considering the change done

A practical local loop is usually:

1. run the narrowest relevant `pytest` or `Vitest` file while iterating
2. run the matching focused `Playwright` spec if the behavior is browser-visible
3. use `npm run test:pytest:fast` for broad backend feedback while iterating
4. run the complete suite slice for the touched layer before pushing
5. run the container smoke test only when the change can affect the built image or installed tools

---

## Suite Summaries

Operator navigation, settings controls, and verification/revocation run as independent browser journeys. Access separates credential management, restoration across tabs, and invalid-input checks; restricted sign-out starts both independent browser sessions before testing revocation. The mobile keyboard journey holds the Access module download to verify that interaction waits for the disabled control to become usable. Comparison entry points, assessment planning/monitoring/retry, output-menu input methods, and logout recovery also run independently. Fresh browser contexts avoid unnecessary identity-reset reloads. Operator navigation waits for the settings response, and managed sign-in waits for navigation and shell readiness before checking Access. The assessment monitor test holds a scheduled poll, focuses its control, then releases the response and checks focus and scroll after the old monitor is replaced. These cases keep the existing timeout limits and CI's flaky-test guard.

Backup tests cover named-volume exports for app data and Files, including successful copies and rejection of missing or inaccessible sources before an export starts. Disposable-container cleanup removes attached anonymous volumes as well as containers; smoke-test recovery also handles anonymous volumes without Compose project labels.

Operator console qualification adds shared HTTP and failed-credential budgets for denied requests, exact page/data/verification denials, expired-form recovery and provider-freshness guidance, metrics independence, PAT and Team-role rejection, grant revocation, safe disclosure, `/diag` parity, and actor attribution on SQLite and Postgres. Real isolated processes prove loaded snapshots ignore later YAML/environment edits. Vitest covers literal rendering, asynchronous group synchronization, keyboard option updates, combined filters, URL restoration through verification, clearing, category counts and expansion restoration, nested disclosure and focus state during delayed refreshes, failed refreshes, safe returns, and out-of-order responses. `operator-console.spec.js` runs desktop/mobile credential and provider journeys in both asset modes and the PostgreSQL profile matrix. Styled-menu mouse and keyboard checks cover each filter with and without search, category and value disclosures, delayed-refresh focus/scroll, and dark/light captures. Header checks follow links between all three operator pages, omit the current page, preserve mobile touch targets, and verify that desktop settings and audit menu links leave the shell open without exposing a window opener. Audit menu checks cover desktop keyboard activation, mobile touch navigation, and absence for ineligible sessions. Its local fixture tool changes only each isolated server's database; it adds no HTTP fixture endpoint.

Operator diagnostics coverage checks every route representation, shared grant and session denials, network independence, private responses, safe verification returns, CSRF, and revocation during CSV/JSON streaming, including incomplete-CSV markers, safe ERROR records for unavailable live checks, and suppression of later rows and success events. Route tests supply deterministic command rows and verify source/bundle module loading; browser unit tests exercise click, Enter, and Space expansion after the cells are replaced by a refresh. Configuration cases cover the metrics alias, canonical empty lists, per-layer precedence, single-key inspection, truthful provenance, withheld-versus-unset diagnostic rendering, and warning redaction. Desktop/mobile browser journeys cover diagnostics layout and timezone handling, explicit AI probes and fair global/per-operator quota accounting, audit-filter preservation, real Project-link audit rows and actor details, guarded downloads, and clearing data after revocation in source and bundle modes on SQLite and Postgres.

The open-profile Project journey confirms that creating and linking a Project does not open the operator audit viewer at `/audit`. Audit rendering and `/audit/export` download assertions run with a granted browser session in `operator-console.spec.js`; its local fixture seeds a completed run on the selected test backend, and ordinary authenticated requests create the Project and its audit event. Backend checks cover the canonical routes, private responses, and safe return paths that preserve audit filters after verification.

The desktop and mobile screenshot packs also use a separate restricted-profile server and a disposable operator grant for their diagnostics, settings, and audit scenes. Each operator capture applies the selected theme. The shared fixture helper revokes that grant after capture.

The default Postgres helper includes the operator diagnostics module. Its CSV and JSON export cases revoke the grant or browser session, expire verification, or fail the authority lookup between pages; later rows never escape and no completion event is emitted.

Operator verification tests run on isolated SQLite and Postgres schemas. They cover signed provider proof, credential identity, CSRF/state failures, default-closed request ordering, revocation during verification, safe warning/error classification for rejected proof versus outages, bounded repeated-denial warnings, and repeated rotations at the original absolute deadline. The Postgres lane also exercises concurrent logout against rotation.

Operator-grant qualification uses `test_operator_grants.py` on SQLite and disposable Postgres, including idempotency, disabled-principal handling, bounded local grant listing, audit rollback, and fresh CLI processes that preserve JSON stdout and log committed changes on stderr with audit storage enabled or disabled. Backup and database-migration fixtures preserve explicit grants. Schema inventories track the table and index renames used by the provider-flow upgrade, and populated upgrade tests preserve pending sign-in and linking flows.

These summaries explain what belongs in each layer. Use the live-listing commands above when you need the current test inventory.

### Access Profile Qualification

`auth-profile-qualification.spec.js` exercises **Log out** from the extended rail menu by keyboard and the mobile menu by touch across all four access profiles. It checks cancellation and focus restoration, fresh anonymous access in open deployments, and return to sign-in for managed sessions. `restricted-access.spec.js` checks failed logout and retry, rejects the old session cookie, and verifies that another browser and the saved credential remain usable. `browser_logout.test.js` covers the shared operation, duplicate activation, identity changes during confirmation, and safe error feedback.

The principal-auth regressions also check that minimal and full-scope PATs can't read or write through browser routes in any profile. API scope checks and the explicitly permitted identity and self-revocation handlers remain covered separately.

The access checks use the same four policy choices on both databases. The browser matrix gives each profile an isolated server and checks source and bundled assets at desktop and mobile widths on both SQLite and PostgreSQL. PostgreSQL request-policy checks also repeat the profile gate and PAT access without relying on a browser cookie.

| Database | Source assets | Bundled assets |
| --- | --- | --- |
| SQLite | All four profiles, desktop and mobile | All four profiles, desktop and mobile |
| PostgreSQL | All four profiles, desktop and mobile | All four profiles, desktop and mobile |

| Profile | Anonymous workspace | Browser sign-in | OIDC | PAT/API |
| --- | --- | --- | --- | --- |
| `open` | Available | Portable credential stays in the browser | Off | Scoped PAT |
| `token_required` | Denied | Portable credential becomes a protected cookie session | Off | Scoped PAT |
| `oidc_required` | Denied | Provider-backed cookie session only | Required | Scoped PAT; no PAT browser access |
| `mixed` | Denied | Portable or provider-backed cookie session | Available | Scoped PAT |

The browser smoke checks an anonymous request before sign-in, the available sign-in methods, cookie protection, protected reads for Config, Files, Projects, Atlas, History, Schedules, Watchers, Workflows, Secrets, and Notifications, plus personal and Team Project isolation, an Assessment read, a file round trip, reload, and logout. The mixed profile checks both credential and provider sign-in. Each profile runs at 375-pixel mobile width and desktop width in both asset modes. The Postgres smoke also checks a separate PAT client, so a browser cookie can't accidentally satisfy API access. The isolated browser servers skip CVE feed loading because these journeys don't use it; the PostgreSQL CI job allows 90 seconds for fresh-schema startup.

| Contract | Focused evidence |
| --- | --- |
| Anonymous, portable credential, browser session, OIDC, and fail-closed routing | `test_principal_auth.py`, `test_restricted_access_profile.py`, `test_oidc_sign_in.py`, `test_auth_redirects.py`, `test_browser_session_recovery.py`, `test_credential_session_replacement.py`, `test_pat_issuance.py`, `auth-profile-qualification.spec.js` |
| PAT scopes, API, CLI, and redaction | `test_principal_auth.py`, `test_api_v1.py`, `test_postgres_backend.py`, `test_logging.py` |
| Personal and Team ownership; Files, Projects, Assessments, Atlas, History, and shares | `test_postgres_backend.py`, `test_api_v1.py`, `test_run_history_share.py`, `team-mode.spec.js`, `assessment.spec.js`, `share.spec.js` |
| PTY, streams, schedules, watchers, workflows, notifications, and Secrets | `test_stream_authorization.py`, `test_postgres_backend.py`, `test_workflows_v2.py`, `test_notifications_channels.py`, `test_notifications_hooks.py`, `test_api_v1.py`, `output.spec.js` |
| Disablement, credential/session revocation, Team-role changes, backup/restore, SQLite-to-Postgres copy, and restart recovery | `test_principal_auth.py`, `test_restricted_access_profile.py`, `test_oidc_sign_in.py`, `test_backup_system.py`, `test_postgres_backend.py` |

`test_credential_throttle.py` covers failure limits before verification for portable credentials, PATs, browser cookies, redemption, and the sign-in form. It checks independent IP and lookup limits, reset windows, Redis and local counters, and successful requests that leave the allowance intact. Warning checks cover anonymous issuance, rejection after concurrent attempts exhaust a limit, exact HTTP status and policy fields, text/GELF redaction, concurrent sampling, bounded reason keys, and duplicate request boundaries.

`test_authentication_debug.py` checks one cached resolution and one DEBUG outcome for anonymous, portable, PAT, and cookie requests, rejected and conflicting credentials, and cookies ignored by open access. It verifies text/GELF redaction and no diagnostic records at INFO; resolver tests also check the reported credential-use write decision against actual SQL writes.

`test_missing_workspace_identity.py` checks SQLite and disposable Postgres requests without an owner across all access profiles, verifies rejection before workspace services run, and preserves public content and specific invalid-session responses. Public run permalink checks cover HTML and JSON without an identity, private-note and intel-output filtering, missing runs, rejected credentials, and restricted-profile denial. It covers cached resolution, sampled text/GELF warnings without tracebacks, and saved-state recovery with owner isolation. `access.spec.js` removes the browser session cookie on desktop and mobile, checks all three affected reads, and signs in again to recover preferences, stars, and the active Project. The test arms its recovery request before cookie removal and lets sign-in navigation finish before checking denied reads through the request client. Saved-credential restoration closes the old shell before clearing cookies and opens a fresh page, so its background requests can't interrupt storage setup. The four-profile browser matrix also checks those reads with and without identity in both asset modes and database backends.

`test_workspace_cleanup_auth.py` exercises periodic cleanup with real browser sessions and test-owned directories on SQLite and Postgres. Open and restricted profiles cover idle and absolute expiry, revocation, malformed cookies, parent-credential revocation, and disabled principals. Rejected requests keep public health responses healthy, preserve protected-route denials, and leave cleanup due for the next eligible request. Owner exclusions cover both new personal workspaces and kept anonymous workspaces that retain their original directory. The suite also checks actual expired-directory removal, successful and failed retry intervals, disabled cleanup, independent SQLite checkpoints, cached authentication resolution, and text/GELF severity, traceback, and redaction contracts.

`test_principal_active_runs.py` starts real local processes through browser and API routes in personal and Team scope. It verifies actor attribution, principal-disable cancellation, isolation from another principal's running work, and continued execution after credential revocation. Workflow launch checks retain attribution and reject disabled principals or downgraded Team roles. Direct broker fixtures pass the same explicit owner context as production callers; the standalone path-filter fixture supplies its own current ownership schema.

`test_suspended_work.py` and the PostgreSQL suspension test check the operator inventory across all nine suspended work kinds, isolation between principals, preserved user pauses, migration of existing disabled accounts, and explicit resumption. Browser unit tests cover the shared pause explanation in Schedules, Watchers, notification channels, and Project digests.

`test_credential_session_replacement.py` replays prior cookies after same-account and cross-account credential sign-in through both routes. It checks that other devices remain signed in and that invalid credentials, failed request proofs, or failed session creation preserve the current session. Repeated Team rotations keep the original absolute deadline and cap both cookies to the remaining time. Provider-linking checks enforce the same rule; fresh credential and provider sign-ins renew the lifetime.

Assessment lifecycle unit and browser checks refresh the Project while its confirmation is open, then verify that canceling restores focus to the replacement button without sending a mutation. A late-response check redraws the Assessment again and verifies focus stays on its current control.

Project Activity unit tests cover pending text, select, and date filters across desktop/mobile redraws, isolation between Projects, Apply, paging, and Clear. Its browser test refreshes the workspace after typing an event filter, then checks that Apply sends the preserved value.

`project_click_dispatch.test.js` binds the actual mobile capture and modal bubbling handlers and checks one action per click on both layouts. The mobile Projects browser journey also checks that the link confirmation stays closed after success. Pointer-refresh tests hold a desktop action through coalesced redraws, release, cancellation, and window blur; the finding-authoring browser journey waits for an actionable button and an installed pointer listener, captures the actual pointer-down target, and refreshes the workspace between pressing and releasing Create finding.

`test_anonymous_workspace_retirement.py` and the PostgreSQL counterpart exercise anonymous file reads, writes, downloads, deletion, existing download tickets, and stale owner contexts after attachment. They cover credential rotation and revocation, principal disablement, failed-attachment rollback, and credential-based browser recovery. History fallback-search coverage removes only the FTS table from the current schema, so it still exercises authentication and ownership checks. Rejected retired-identity requests do not consume the allowance for actual credential attempts; the Access browser journey restores an old anonymous ID and proves recovery in both asset modes.

The Team panel unit suite holds a list refresh open and checks that the active form, focused field, text selection, and Submit button remain usable. `team-mode.spec.js` types into the focused Team name during a delayed refresh, then exercises creation and invite redemption through real pointer input and checks the join response before reading the refreshed list.

Restricted Access browser checks exercise the local and session-wide sign-out buttons, including rejection of a second browser after session-wide sign-out. The revoked-tab journey revokes through an independent request context after starting a protected read, so an earlier background 401 can redirect the app without leaving the test clicking absent controls. It restores stale cookies on the sign-in page to verify explicit logout clears them. Unit checks cover provider-specific copy, recency-based provider controls, and recovery when link or unlink outlives the authentication window. Python request tests age the real session and verify reauthentication; the local-provider browser journey uses an older-session response fixture, then verifies real credential sign-in and return to Access.

Provider-only qualification creates an API token through Access at desktop and mobile widths. Request tests reject self-service portable issuance and both rotation modes, retain operator recovery issuance, and verify usable PAT creation and rotation.

Restricted-browser share checks verify disabled snapshot controls at desktop and mobile widths, keyboard denial without a share request, and server-message feedback for a refused request. Malformed responses retain a friendly fallback, and the HUD reads config through its module import within the existing browser-boundary budget.

Access browser journeys use separate test client IPs so anonymous issuance quotas don't leak between tests. Rate-limit checks still exercise the configured limits. Credential expiry journeys and the workspace-stability lifecycle test use dates 30 days after the runner clock, so active credentials don't become expired as the calendar advances; explicit expiry-rejection cases remain separate. Route and operator rotation checks also verify the replacement keeps the selected deadline.

The restore journey waits for the authenticated navigation and the shell and Access handlers before checking the new session. It supplies saved preferences with Access selected, waits for those preferences to appear, and checks that credential-list requests stay bounded while the workspace becomes authenticated. `app.test.js` also checks that repeated control syncs don't announce unchanged tabs, while real tab changes and focus restoration still work.

Each browser qualification case has a two-minute budget for its full sign-in, scope, and recovery journey; individual assertions still use their own deadlines. The retired-anonymous restoration case has a one-minute budget for its workspace creation, reloads, credential redemption, and restored access checks.

Run the SQLite browser matrix with `bash scripts/run_playwright.sh --asset-bundle-mode source tests/js/e2e/auth-profile-qualification.spec.js` and repeat with `--asset-bundle-mode bundle`. Run the disposable Postgres browser matrix with `bash scripts/run_postgres_tests.sh --browser -- --asset-bundle-mode source`, then repeat with `--asset-bundle-mode bundle`; CI runs both modes against its temporary Postgres service. The Postgres request-policy lane uses `bash scripts/run_postgres_tests.sh`; its credential-resolution case prints safe portable/PAT concurrency measurements when pytest output capture is disabled. For a disposable SQLite lookup measurement, run `.venv/bin/python scripts/test-support/measure_credential_resolution.py`. Both measurements check the five-minute last-used write bound and reject stored reusable credential material. The complete suite commands above remain the final regression check; the matrix smoke isn't a replacement for the deeper product journeys.

### Pytest

`test_metrics_config_alias.py` verifies removal of the old diagnostics CIDR alias: YAML warnings, strict checker failure, rejected runtime mutations, unchanged canonical precedence, and no disclosure of ignored CIDR values. Metrics endpoint and operator-console tests keep scrape permissions separate from operator access and AI quotas.

Use pytest for backend rules, Flask routes, persistence, configuration, command policy, and structured server behavior:

```bash
npm run test:pytest
```

Access panel unit tests cover disabled provider support, authentication and HTTP failures, network errors, malformed JSON and payloads, refresh recovery, and stale request suppression. `oidc-access.spec.js` exercises the retry controls on desktop and narrow screens in both asset modes and verifies safe diagnostics delivered through the real `/log` endpoint.

The OIDC cases use a deterministic local provider in `test_oidc_sign_in.py`. `test_oidc_cache.py` checks expiry, issuer and trust separation, key rotation, invalid signatures and metadata, concurrent refreshes, bounded storage, and private CA-file replacement and cleanup. They exercise authorization-code sign-in, state/nonce/PKCE and signed-token checks, provisioning policies, provider outages, credential-to-provider linking, unlinking, and session rotation without depending on a public identity provider. `test_postgres_backend.py` checks the same identity and browser-session schema on an isolated Postgres schema; use the Postgres helper above for that lane.

The trust-directory fork check runs in a fresh Python process so it doesn't inherit pytest's background threads. It exercises the real child-reset hook, verifies that the child preserves the parent's directory and that parent exit removes it, and treats deprecation warnings and child exceptions as failures. A timeout stops both processes if the check hangs.

`test_export_authorization_logging.py` checks every denied background authorization state before, during, and after package and report builds. It verifies persisted failure status, one terminal warning, separate safe errors for unavailable checks, and text/GELF privacy. Real package builds exercise typed exception propagation and ZIP cleanup, including principal disablement during the final progress callback; ordinary exporter failures retain their existing error records. Cleanup cases distinguish absent files from permission and I/O failures, verify private retry metadata and download denial, and exercise failed and successful retention and discard retries.

`test_credential_limiter_logging.py` injects Redis read, increment, conversion, and expiry failures across all fixed counter namespaces. It checks local enforcement, one warning during repeated or concurrent failures, recovery after every failed operation succeeds, fixed-size diagnostic state, quiet intentional local operation, and text/GELF privacy.

`test_oidc_link_boundaries.py` uses real signed provider tokens and a shared callback clock for request and session resolution. It checks missing or mismatched state cookies, expired flows, multi-audience authorized-party claims, subject validation, provider freshness, callback-time access changes, and exact valid boundaries. Rejected callbacks preserve existing identities, sessions, credentials, and workspace ownership. The PostgreSQL suite runs the same source-authorization and conflicting-binding matrix against its isolated database.

`test_oidc_logging.py` checks discovery and CA failures, real OAuth client response parsing and status capture, unusable signing keys, signed-token claim rejections, callback and link storage failures, warning sampling, and DEBUG stage completion. Its isolated databases keep provisioning tests independent. Text and GELF checks exclude provider details, credentials, state, responses, and exception chains.

`test_credential_lifecycle_logging.py` checks committed INFO milestones for anonymous upgrades, operator bootstrap and recovery, provider provisioning, credential creation and rotation, revocation, and principal status. Separate database connections verify that records see committed data. Commit and replacement failures emit no success records, repeated operations stay quiet, audit-disabled deployments retain milestones, and text/GELF checks exclude private input. A real PostgreSQL case checks committed visibility, concurrent revocation, and recovery rollback. Its helper verifies an authenticated context before exercising lifecycle operations; log-capture callbacks keep the `logging.Handler.emit(record)` signature.

`test_credential_lifecycle_errors.py` retires or corrupts real verifier roots before anonymous upgrades and browser-session issuance. It checks generic server errors, transaction rollback, one sanitized ERROR record, exception-chain privacy in text and GELF, and unchanged client validation responses.

`test_logging.py` imports configuration in fresh processes to verify one fatal startup record for invalid OIDC policy, scopes, allowlists, required settings, URLs, and inconsistent browser-session limits. Text and GELF cases check fixed reasons and source attribution while keeping private configuration values out of the output. Successful startup cases cover every access profile, each provisioning mode, and default or explicit sharing policy, including the session-limit values in the existing INFO summary.

`test_log_streams.py` checks every application severity and configured threshold in text and GELF, one emission after repeated configuration, exception routing, native Gunicorn output, transitions between console and file destinations, and explicit logging configuration in an isolated process. The configuration-startup cases in `test_logging.py` verify separate stdout/stderr replay and keep fatal fallback output on stderr. Deterministic container smoke checks capture both streams separately for real Gunicorn master and worker startup, a rejected HTTP request, and normal or failed notification-worker runs.

`test_browser_csrf_logging.py` exercises real browser sessions for each CSRF rejection reason, valid requests, and header-authenticated exemptions. It checks skipped verifier work, bounded warning repeats, text/GELF privacy, and DEBUG-only expired-form diagnostics that never verify the submitted credential.

`test_browser_signing_key_logging.py` simulates missing, unsupported, corrupt, and invalid persisted keys against real browser sessions. It checks generic rejection, healthy resolution after repair, exception-chain privacy, quiet invalid cookies, and bounded concurrent error sampling by key version and reason.

#### Core backend, Atlas, and CVE risk

Principal-persistence coverage exercises the SQLite and Postgres schema, one-time credential issuance, concurrent first-time SQLite upgrades under one verifier root, digest-only storage, encrypted verifier-root and browser-session signing-key rotation and rewrapping, immutable workspace keys, safe path resolution, credential, principal, and browser-session lifecycle operations, bounded last-used writes, backup and SQLite-to-Postgres copying, and rollback after injected anonymous-workspace attachment failures. Principal-access contract tests cover anonymous attachment, credential redemption, current-principal and safe-credential reads, every fail-closed credential state, the complete PAT scope set, route-level scope enforcement, PAT-only CLI configuration and self-revocation, terminal secret rejection, and container-only operator bootstrap, issuance, recovery, expiry, rotation, revocation, disable, and enable behavior. Restricted-profile cases pin the exact public allowlist, anonymous and issuance rejection, standalone sign-in, cookie flags, CSRF, fixation-safe rotation, idle and absolute expiry, logout, principal-wide revocation, parent-credential cascades, share policy, Team privilege changes, restart continuity, and open-profile compatibility. Ownership-attachment cases prove that an authenticated context owns through its personal-workspace id while retaining separate principal and credential attribution, anonymous attachment keeps its existing directory, and SQLite `runs.rowid` and FTS search remain stable. Both database backends reject retired identity schemas and preserve their credential rows when migration is refused. They also pin Team roles through principal membership, public share reads as capability-based, workspace-owned share mutations, and rotation or revocation without data movement.

Owner-query adapter coverage uses the same mixed fixture on SQLite and Postgres: two personal owners, one team owner, one `NULL` team row, and one empty-team row. It pins the exact result sets for personal-only, team-only, team-capable, token-keyed, composite-key, and attribution helpers. A separate source check keeps `.tooling/owner-query-inventory.jsonl` aligned with direct ownership SQL and its reviewed exceptions.

History/run owner-query coverage applies that fixture to the first subsystem conversion. It pins personal and team History filters, the deliberately empty-only personal run lookup, snapshot deletion's existing session-only behavior, and Postgres query parity. The review-ledger test also keeps all 28 original sites classified and requires the six remaining row-to-row correlations to stay named inventory exceptions.

Project, Assessment, and Atlas owner-query coverage applies the mixed fixture to strict empty-team personal rows, nullable historical rows, unfiltered personal-only tables, team-owned data, and flattened metadata-owner keys on both databases. The review-ledger test accounts for all 156 original sites, requires the 116 adapter conversions to remain behavior-preserving, and keeps the 40 exact relational and key-shape exceptions named and audited. Broader subsystem cases cover reads, writes, imports, exports, evidence and report persistence, cleanup, retention, and worker-triggered updates through the shared owner boundary.

Files, workflows, and secrets owner-query coverage applies the mixed fixture to nullable and empty-team personal rows, direct team rows, exact personal-and-team composite keys, personal/team secret scopes, and the older flattened team metadata owner on both databases. The review-ledger test accounts for all 40 original sites, requires 39 adapter conversions to remain behavior-preserving, and keeps the one dual-representation workspace-metadata expression named and audited. Existing focused suites cover preference, variable, recent-value, star, workflow, secret, workspace metadata, migration, cleanup, retention, and worker paths through the shared owner boundary.

Automation and notification owner-query coverage applies the mixed fixture to the connectors' empty-team-only personal rows, the automation and notification stores' nullable-or-empty personal rows, direct team rows, exact notification-event keys, and unfiltered watcher run loading on both databases. The review-ledger test accounts for all 28 original sites, requires 27 adapter conversions to remain behavior-preserving, and keeps the ZAP assessment-to-profile correlation named and audited. Existing focused suites cover schedule, watcher, channel, event, OAST, and ZAP reads, writes, import linking, cleanup, retention, archived-team pausing, and worker paths through the shared owner boundary.

Remaining-surface owner-query coverage applies the mixed fixture to AI, shell built-in, CVE risk, finding-diff, and team-storage query shapes on both databases. It includes unfiltered personal rows, nullable-or-empty personal rows, exact composite keys, and team-only tables. The final review-ledger test accounts for all 52 original sites, requires 34 adapter conversions to remain behavior-preserving, keeps 18 principal-foundation, attribution, membership-hash, exact risk-key, and backfill exceptions named, and rejects any unclassified direct ownership predicate.

`tests/py/` covers backend contracts, route behavior, persistence, loaders, configuration/theme resolution, command validation, diagnostics gating, and structured logging. Atlas exact-lookup coverage pins canonical identity detection, single-host CIDR rejection, personal/team/project isolation, team visibility through runs and imports, bounded legacy ambiguity, URL-parent fallback after both misses and unreadable matches, privacy-safe browser/API completion, rejection, ambiguity, and degraded-profile logs, migration parity, and indexed SQLite/Postgres candidate plans without invoking providers, materializing records, or writing raw submitted URLs to audit data. Shared CVE risk coverage validates the bundled EPSS/KEV manifest, feed parsers, strict full-record OSV package normalization, configured local OSV startup loading and unchanged detection, bounded exact external OSV requests, redirect rejection, query-scoped hash caching, atomic SQLite/Postgres OSV applicability replacement and last-good rollback, bounded read-only SQLite/Postgres OSV package-version correlation, backend-owned feed status through the browser command catalog, privacy-safe OSV failure and provider status, normalized NVD status/CVSS/CWE parsing, bounded local-file acceptance, capability-checked explicit persistence, hash-only positive/negative caches, last-good and no-network refresh behavior, allowlisted redirects, committed short-lived refresh leases, concurrent SQLite writers during a blocked download, stale-owner publication rejection on SQLite/Postgres, origin, age, live-refresh and freshness states in enriched findings and the browser catalog, deterministic enrichment and ordering, exact remediation grouping, explicit remediation-group search/preview/apply, stale-preview rejection, target-winner disposition, shared review and remediation-guidance state, observation-specific verification, explicit guidance clearing, observation/evidence counts, personal/team and subject isolation, credential-stable ownership, EPSS hysteresis, owner batching, retry isolation, NVD transition thresholds and source-version preservation, complete read-only NVD version-inference candidate provenance, bounded structured-Nmap and HTTPx CPE extraction, capped reject-don't-evict materialization, parser-to-command agreement, cross-tool rejection, and explicit inference persistence with immutable source decisions on SQLite/Postgres, Project projections and acknowledgements, report snapshots, complete rendered source provenance, attribution, and privacy-safe failure logs. Project finding-evidence coverage pins all supported source types, exact-line snippets, idempotency, personal/Project scope, configurable quota semantics, unavailable-source reads, package preservation, audit events, and the browser/API OpenAPI contract. Its verification coverage also pins frozen assessment origins, bounded completed-run candidates, target/tool/profile compatibility, unavailable evidence, comparison pairs, privacy-safe final actors, audit events, and credential rotation without automatic dispositions. Project assessment coverage keeps SQLite and Postgres tables and indexes aligned, validates the shipped Network, Web, API, TLS, and Combined profiles plus the local catalog, and rejects multiple active cycles, ownerless cycles, invalid lifecycle/check/evidence states, duplicate checks or evidence, archived and out-of-scope Projects, incompatible targets, and quota overflow. Service, browser-route, API v1, and CLI tests also pin immutable profile and target snapshots, personal/team isolation, team-viewer read-only access, forward-only completion and archiving, completed-cycle immutability, archived-only deletion previews, source-record preservation, lifecycle and manual check/evidence audit events, exact versus host-and-descendant target matching, command/workflow/completion/version/structured-output compatibility, unrelated and cross-scope saved-source rejection, idempotent evidence links, transactional evidence quotas, reasoned manual states with safe actor metadata, decision clearing and state re-derivation, manual exclusion protection, bounded newest-first manual-link reads, shared desktop/mobile link and unlink controls, manual-link removal without source deletion, credential rotation without assessment ownership changes, audit-failure rollback, finding-aware state derivation, manual/active and auto-promoted completed-run matching, savepoint rollback, bounded cycle/check pages and filters, owner-scoped paged Nmap service-evidence API and browser reads, cross-owner browser rejection, capped Assessment-check attachment, free-form NSE omission, safe serialization, truthful coverage denominators, unavailable-evidence rollups, read-only target-scoped Nuclei recommendations from bounded technology/CVE/service/DNS signals, intrusive-profile abstention, guarded finding-verification plans, exact digest confirmation, current-target and frozen-action revalidation, safe/standard policy enforcement, broker handoff, Project linking, reviewed ZAP preview/queue/status/cancel routes, target and HTTP-profile digest revalidation, owner and nested-check isolation, public connector-state redaction, target/command-safe audit and logging, public error envelopes, privacy-safe OpenAPI responses, CLI request/output/completion shapes, idempotent SQLite/Postgres source tombstones across single, bulk, filtered History, and automatic-retention deletion, and explicit Project cleanup. The registered-route inventory also keeps browser and API Assessment mutations paired with their limiter and capability contracts. Its role matrix covers viewer, operator, admin, and owner behavior in personal, team, active, archived, and cross-team scopes, confirms denied handlers aren't called, and proves a protected action rechecks a downgraded member before creating private launch files. The app-owned helper registry coverage pins provider registration, duplicate rejection, lazy execution context, browser/server ownership, safe two-step workspace alias resolution, the complete root and exact-alias sets, and parity across execution, discovery, rich details, search, and autocomplete. Stable route modules reuse an application with a fresh client and reset Flask config for each test; application-factory, construction-time configuration and logging, import, and extension-isolation tests still create independent applications.

Principal background-authorization coverage runs the same persisted identities through SQLite and Postgres. It proves workers don't need request state or reusable secrets, current Team roles govern later launches and retries, disabled principals stop active and queued work, anonymous upgrades retain honest attribution, and credential rotation or deletion doesn't erase the trail used by the stolen-device review flow.

External CLI coverage also creates and edits assessor-authored findings, manages their typed supporting-evidence links, pages typed Nmap service evidence, reads stored EPSS/KEV feed status, starts one explicit exact-package OSV lookup, and drives the Project Assessment lifecycle. Finding cases pin Project slug resolution, bounded file and stdin JSON objects, exact create and optimistic-edit bodies, possible-duplicate overrides, stale revisions, Team permissions, typed source validation, zero-based run lines, duplicate-link no-ops, whole-collection text/JSON/NDJSON output, and exact link-id removal without deleting the source. Independently reported command-family cases cover Assessment lifecycle, batch planning and control, HTTP profiles, findings and evidence, runs and History, risk and advisories, and Project and Atlas reads; equivalent terminal outcomes use named parameters so CI identifies the failed contract directly. The broader CLI cases distinguish stale and unavailable sources, exercise each command's supported output formats, limit OSV requests to PURL and version, reject invalid values locally, give separate guidance for Team permission, disabled mode, provider failure, and pending batch cancellation, preserve public API error status/code/details for lifecycle-aware handlers, and keep focused parser, handler, formatter, confirmation, schema, route, structured-input, and shared error modules under architecture budgets. Assessment cases pin exact create and transition payloads, server-owned delete previews, archived-only confirmation, stable confirmed JSON output, source-record preservation, and personal/team capability handling. Feed-status tests also prove Team-viewer access and no refresh or feed-row writes on SQLite and PostgreSQL, while PostgreSQL finding coverage exercises the same evidence-link lifecycle as SQLite.

HTTP-profile CLI coverage resolves active Project slugs, exercises text, JSON, and NDJSON reads, and pins exact create, optimistic-update, and confirmed-delete requests. File and stdin authoring stay within the shared byte limit; update revisions remain explicit; unknown fields, inline Secret material, credential-bearing proxy URLs, and unsafe Files paths fail before mutation. Viewer-shaped responses remain useful without protected fields, human-readable output stays on public summaries and composition counts, JSON never contains Secret values, and focused architecture budgets keep the parser, handler, formatter, mutation, and protected-input modules bounded. The PostgreSQL route test sends the same API create, update, and delete requests used by the CLI.

Workflow recovery coverage runs concurrent workers and forces a second worker to advance between the first worker's execution read and step handling. It checks one next-step launch, retained captures, and healthy execution state. PostgreSQL coverage checks the same joined recovery read before and after a completed-step transition.

#### Imports and reviewed scanning

Atlas import coverage also streams native Greenbone GMP XML through the bounded parser, rejects unsafe DTD/entity input and incomplete results, keeps NVT OIDs as stable rule identity across changing result UUIDs and report text, and verifies normal Atlas deduplication and Project mapping without contacting a scanner.

Reviewed Nuclei profile coverage pins safe, standard, and explicitly intrusive template families, tags, protocols, exclusions, callback/redirect/update boundaries, frozen-policy selection, public plan metadata, desktop/mobile confirmation details, and takeover-template isolation. Exact command-mode coverage keeps clean safe, standard, and intrusive runs from satisfying a different profile's check, including when protected HTTP placeholders are present. The intrusive launch cases also pin the default-off deployment gate, fresh warning confirmation, exact profile revalidation, and launch-time gate changes. Managed-cache coverage pins bounded manifest parsing, exact recorded-release directory matching, stable SHA-256 revisions, refresh timestamps, target-free installed-binary validation cached by binary and digest, ready/stale/missing/invalid/unreadable/incompatible states, disabled and offline operator guidance, locked staging and atomic swap, phase-specific private-output-safe refresh failures, volume-root migration, staged-manifest rebasing, last-good retention, scan-lock pinning, preview rebuild and digest change, aggregate failed-run diagnosis, immutable update-and-retry handoff, PostgreSQL query parity, launch-time drift rejection, and result provenance.

Explicit OSV API and CLI coverage also pins personal and team-operator access, team-viewer rejection before acquisition, stable disabled/provider-failure responses, exact two-field CLI requests, count-only audit records, and privacy-safe application logs.

#### Private connectors and API checks

Private OAST coverage keeps the connector disabled by default, validates its private HTTPS origin, exact callback suffix, environment-only token reference, bounded retention, and privacy acknowledgement, and proves settings reads have no provider side effects. Correlation coverage pins the default 20-character id plus 13-character nonce identity, explicit intrusive-action and confirmed-target revalidation, personal/team scope, non-secret stored identities, owner and check quotas, guarded one-run-per-check activation, closure, expiry, purge, credential-stable ownership, Project cleanup, and SQLite/PostgreSQL schema parity. Transport coverage uses local fakes to pin exact registration, encrypted polling and deregistration requests, authorization-header placement, RSA-OAEP/AES-CTR compatibility, strict callback matching, shared-scope omission, bounded responses, raw-field redaction, and fail-closed redirects without contacting a provider. Session-spool coverage proves the generated provider secret and private key are encrypted with the app key, kept under private modes, bound to the exact durable callback identity, recoverable after a restart, and rejected after tampering, key drift, path traversal, or symlink substitution. Worker coverage pins singleton ownership, bounded active-before-reserved work, exact provider-scope recovery, restart-safe polling, retryable credential and provider outages, fail-closed private-session loss, provider-side reject counts, terminal deregistration, and bounded orphan cleanup. The blind-XSS command contract separately pins one saved query parameter, the redacted app-owned callback placeholder, fixed request and time bounds, exact saved-command mode recognition, strict private callback origins, and the absence of scanner-managed OAST or broader active options. Browser/API coverage pins Web profile 1.6, provider-free preview, stale-digest rejection, the blocked generic launch path, explicit reservation, bounded redacted recovery, exact ready-state callback disclosure, ready-only launch and reuse rejection, typed private callback execution, callback-free public commands and responses, exact run binding, parameter-discovery suppression, nested owner and check isolation, safe audit details, and OpenAPI parity without resolving a token or calling a provider from the web process. Shared desktop/mobile controller coverage adds reload recovery, exact status polling, fresh prepare and launch confirmations, callback-free DOM and modal state, interaction and retention rendering, terminal handoff, and Run Details recovery.

Schemathesis contract coverage keeps local OpenAPI review and generated API traffic inside the reviewed API base URL. It pins Project and owner scope, saved size and digest checks, strict JSON parsing, internal references, fixed in-scope servers, read-operation and document limits, bounded newest-first artifact selection, reject-don't-evict overflow, exact private schema/config/report material, disabled scanner caches, bounded no-follow report reads under both app and scanner ownership, partial-file cleanup, GET/HEAD-only negative generation, deterministic request bounds, browser/API digest confirmation, safe audit metadata, and rejection of direct or drifted commands. Completion coverage accepts the tool's findings exit only from that typed private reader after a complete report contains reviewed failures; malformed, incomplete, empty, or no-failure reports, output-write failures, and other tool exits retain their normal failure meaning. SQLite integration coverage pins idempotent report and operation persistence, minimized failure data, typed active-confirmation findings and evidence links, exact target matching, schema-drift rejection, and fail-closed clean coverage. SQLite and real Postgres schema tests keep report and operation constraints, indexes, deletion previews, and Project/assessment cleanup aligned.

#### Structured run evidence

Workspace artifact and finalization coverage marks validated Nmap XML intent from separate and attached `-oX` values, rejects extension guesses, unrelated commands, and ambiguous rewritten paths, and pins successful owner-scoped reads, entity-before-inference ordering, count-only events, failed-run abstention, and optional-hook savepoint rollback. Structured NSE service coverage separately pins exact informational-script mapping, open-port and canonical-target requirements, Nmap/parser/run/time provenance, bounded structured paths and values, truncation signals, and omission of free-form output, unknown or vulnerability scripts, output-only rows, closed ports, and unsafe XML. Persistence coverage pins successful owner-scoped Nmap sources, idempotent typed rows, conflict rejection, JSON/boolean/timestamp parity, no free-form output, one artifact read shared by independent service and inference savepoints, count-only logs, and failure isolation. HTTPx screenshot coverage pins its safe relative-path metadata, one validated output directory, PNG/JPEG/WebP signatures, owner-scoped no-follow reads, aggregate Files count/byte and per-file limits, earlier-file preservation, invalid/over-limit/failed-run cleanup, and rejection of traversal paths, symlinks, ambiguous directories, and non-image content without losing other completed-run artifacts. The Project Web Surface read tests cover SQLite and Postgres-compatible query paths, bounded paging and comparison windows, image-only artifact selection, file state, source-run provenance, exact same-run URL/host links, exact URL/role prior-capture matching, changed/unchanged/incomparable/baseline states, duplicate metadata conflicts, owner isolation, and omission of captured markup and binary data.

Structured HTTPx coverage pins the maintained JSON/CPE command, exact versioned technology-to-CPE agreement, canonical target and source-run provenance, bounded event serialization, read-only stored-NVD candidate correlation, guarded and capped inference persistence on SQLite and Postgres, complete tool/parser context, and fail-closed handling for unversioned, conflicting, mismatched, credential-bearing, malformed, incomplete, cross-tool, or ambiguous rows.

Record-aware `dig` and `nslookup` coverage pins command parsing, source-line provenance, positive A/AAAA/CNAME/PTR promotion, same-domain MX/NS/SRV boundaries, owner-only CAA handling, wildcard normalization, rejected-owner address suppression, malformed-owner rejection, multi-query and explicit-class dig commands, TXT and DNSSEC suppression, IPv4 and IPv6 resolvers and reverse lookups, NXDOMAIN and NODATA handling, short output, debug output, trace and nameserver-search modes, and final Atlas materialization without changing the raw transcript.

Target-aware WHOIS coverage pins option-aware IP and domain parsing, one-time metadata on the recognized record line, and exact entity sets from full ARIN, domain-registration, and RIPE transcripts. It rejects failed, rate-limited, empty, malformed, and unrelated replies, and covers IPv4/IPv6 allocations and multiline domain fields. SQLite and Postgres integration cases carry that one target through Atlas materialization, command-target discovery, and active-Project linking, and prove failed responses leave all three empty while keeping allocation ranges, provider infrastructure, nameservers, handles, referral links, and policy URLs in the transcript only.

Structured DNSx coverage pins bounded CNAME, address, response, resolver, provider, wildcard-filter, scope, time, source-run, and parser context; unchecked-target labeling; raw and credential-bearing resolver omission; resolver-entity exclusion; conservative takeover states; and run-event serialization. Correlation coverage separately pins exact ultimate-target matching, decision-critical parser-v2 observation identities, owner-scoped run allowlists, complete bounded chains, a 24-hour evidence window, parser provenance, safe target references, and fail-closed truncated, stale, mismatched, unscoped, tampered, or transient evidence. Persisted-event review coverage pins newest-result selection, same-time conflicts, strict run ids, and whole-review rejection for oversized event or observation sets. Nuclei confirmation coverage revalidates the DNSx evidence pair and pins the immutable reviewed-template id/version/digest, safe and standard policy boundary, exact owner and hostname match, deterministic confirmation reference, timestamp requirement, and rejection of caller-made potential objects, legacy booleans, intrusive templates, credential-bearing targets, or mismatched provenance. Structured Nuclei takeover coverage separately pins trusted launch metadata, bounded JSON, normal run-event serialization, ignored version/digest/policy claims from output, parser provenance, deterministic observation identity, rejection after any event tampering, typed broker transport tied to the generated run id, fail-closed internal context, omission of caller-provided context from browser and API run routes, the checked-in template's exact digest, one-request no-redirect shape, fixed matchers, regular-file boundary, and tamper or symlink rejection, plus the maintained Web profile's dedicated check, exact canonical domain command, one-request bounds, no-credential and no-Interactsh launch, generic-Nuclei isolation, trusted-argument composition, contract-drift rejection, and template-failure logging at both launch routes. Finalization coverage pins a single deterministic high-severity finding only when an exact successful dedicated check has compatible owner- and Project-scoped DNS source and negative-target evidence within 24 hours of the Nuclei match. It also pins the three exact run-line evidence links, idempotent persistence, bounded preview review, and fail-closed behavior for failed runs, command drift, stale or partial evidence, and savepoint failures.

#### Imported evidence and reconciliation

Structured CycloneDX component coverage pins shared document bounds, separate exact PURL/version and CPE/version observations, component and import provenance, conflicting-version rejection, read-only stored-OSV and stored-NVD candidates on SQLite and Postgres, and the no-network, no-inventory-write, no-finding boundary.

Atlas CycloneDX import coverage separately pins bounded nested components, dependency edges, document provenance, vulnerability ratings and references, affected component links, every supported VEX category, durable batch evidence, team permissions, and the rule that imported dispositions don't update existing triage or verification state.

Nessus import coverage pins exact service CPE normalization, host and port context, scan-time and scanner-version provenance, malformed and wildcard rejection, bounded typed evidence, and durable preview/apply storage without treating an observed version as a confirmed vulnerability.

Nessus inference coverage re-reads owner-scoped typed evidence from an applied batch before saving. SQLite and real Postgres tests pin exact observation, target, subject signature, CPE/version, tool/parser, and timestamp matching; tampered candidates, unrelated owners, and incomplete batches fail closed, while repeated valid materialization stays idempotent. A focused identity guard keeps that imported inference separate from later active Nuclei confirmation while grouping both observations under one remediation row and counting their source evidence independently.

SARIF import coverage pins bounded tool and automation identity, rule metadata, full and partial fingerprints, direct and artifact-index locations, source regions, safe web and repository-relative provenance, and warning-backed rejection of file URIs, traversal, credentials, backslashes, and invalid references. Atlas browser coverage keeps SARIF and CycloneDX available through the existing import picker with format-appropriate file hints, evidence counts and samples, and permission-aware apply controls.

Compressed Atlas import coverage pins bounded gzip and single-report ZIP expansion, the original-upload digest, file-picker hints, and fail-closed rejection of oversized, malformed, nested, multi-report, and unsafe-path archives. Prepared-draft coverage pins owner-scoped bounded review, expiry, digest revalidation, omission of normalized rows, and the browser's explicit handoff from a ready ZAP job into the existing Atlas apply flow.

#### Findings and protected HTTP actions

Cross-cycle reconciliation coverage pins exact check, target, and evidence-rule compatibility; one-count-per-remediation rollups; new, persistent, and not-observed derivation; bounded current and earlier observation links; incomparable cleanup; the preferred active-or-latest-completed handoff; selected-finding filtering; package/report references and reasons; and the shared API/OpenAPI read shape.

Assessor-authored finding coverage pins strict fields and references, confirmed-target and owner scope, bounded initial line evidence, CVE risk links, duplicate overrides, stable identity, optimistic edits, safe actor metadata, credential-stable ownership, cleanup, audit records, OpenAPI, and real SQLite/Postgres behavior.

HTTP assessment profile coverage pins personal/team and Project scope, exact confirmed hosts, recovery from malformed confirmed entities without dropping valid scope, Secret and Files references without stored credential values, team-viewer redaction, Secret-management permissions, optimistic revisions, duplicate and quota rejection, archived-Project behavior, safe audit/log fields, credential-stable ownership, browser/API CRUD, OpenAPI, and matching SQLite/Postgres schema shapes. Protected-launch coverage also pins last-moment revision and scope checks, Curl/HTTPx/Katana/Dalfox/SQLmap adapters, Nuclei's anonymous-only boundary, Curl config escaping and request bounds, Dalfox discovery-only policy and private JSON config, redacted commands, scanner-user handoff, private file modes, output masking, cleanup after failure and completion, bounded startup recovery, unsupported-feature rejection, broker handoff, and privacy-safe audit records.

Dalfox output coverage pins the discovery-only JSONL command contract, exact canonical URL matching, documented parameter locations, tool and parser provenance, stable ids, deduplication, malformed and out-of-scope rejection, the fixed observation cap, and durable run-event serialization without creating XSS findings. The SQLite/PostgreSQL saved-evidence resolver separately rereads one exact successful owner- and Project-scoped run, rejects partial output, scope or command drift, duplicate evidence, and identity or provenance changes, and derives its active context from the stored observation rather than request data. The active-command contract accepts one URL-bound query observation, pins its location-qualified parameter plus payload, rate, worker, target, reported-request, and time bounds, and rejects unsupported location, provenance, identity, or command changes. Selection coverage caps the reviewed Project catalog, rejects whole-catalog overflow, preserves newest semantic observations, requires paired source-run and observation ids, and keeps cross-owner, cross-Project, stale, and changed evidence unavailable. Execution coverage validates the exact discovery carrier through ordinary policy before replacing only that carrier with the saved-evidence command, requires the matching typed parser context, revalidates the frozen intrusive check and deployment gate, composes protected HTTP material after replacement, and rejects caller-made contexts and carrier or evidence drift without changing direct Dalfox launches. Active-result coverage requires that reviewed context and stream summary, keeps V/A/R confidence distinct, binds proof to its source parameter observation, rejects full request/response capture, and enforces request, row, and field bounds while ordinary Dalfox commands remain discovery-only. Completion coverage accepts Dalfox's findings exit only after a valid reviewed summary and observation, keeps the raw tool code visible, lets output-write failures win, and leaves every ordinary run's exit semantics unchanged. Finding-finalization coverage then rereads the source evidence and active run, recomputes the command, reparses the complete stream, and pins separate V/A/R severity, confidence, validation, identity, and CWE-79 fields. SQLite and PostgreSQL cases cover idempotent occurrences, exact active-line and discovery-run evidence, protected-profile commands, safe summaries without raw proof, and rejection of incomplete, failed, tampered, drifted, or cross-Project output without losing the completed run.

Dalfox evidence-mode coverage recognizes only the maintained discovery, active, and blind-XSS command shapes, validates the separate Web 1.6 discovery and validation rules, and proves clean negative evidence from one mode can't satisfy another mode's check.

#### Query-plan coverage

The SQLite and PostgreSQL plan contracts seed enough Projects, cycles, checks, findings, risk events, and work items to make index choice meaningful. They run the production query builders under `EXPLAIN` and require indexed cycle paging, check filtering and evidence counts, Project risk projection, changed-CVE observation lookup, and due-work selection without depending on a backend's complete plan text.

### Vitest

Use Vitest for browser-module behavior and DOM-bound failure paths that don't require a live server:

```bash
npm run test:unit
```

The shared Vitest configuration runs at most two test files at once. This keeps
the jsdom-heavy suites responsive on high-core development and CI hosts. Tests
also have a 20-second wall-clock ceiling so a ready worker isn't mistaken for a
hung interaction when a constrained host takes longer to schedule it.

The frontend browser-global inventory suite runs in Node because it analyzes source files without using the DOM. The analyzer reuses parsed nodes' child lists across its read-only passes; weak references let those lists be released with the parsed trees. Its checks still cover the full repository and reject unregistered publishers, unresolved reads, and missing bridge handlers. Shared select coverage checks that reinitializing the UI disconnects the previous observer and still enhances newly added controls.

Shell-chrome fixtures remove their document and window listeners after each case and settle mocked requests on the next event-loop turn. Mobile Status Monitor coverage checks that revealing a preview keeps it open, a later scroll dismisses it, and the action remains reachable when the chart starts partly outside the scroll viewport.

`braces_security.test.js` checks the installed Markdown/CSS lint dependency chain against the reviewed local patch. It rejects deeply nested brace and parenthesis strings and caller-supplied ASTs, checks the depth boundary and attempts to raise it, and preserves normal brace expansion and glob matching. `npm run audit:js` runs this suite before the registry audit because npm doesn't scan linked local source. See [Linting and Security Scanning](../CONTRIBUTING.md#linting-and-security-scanning) for the package's source and maintenance contract.

#### Shared browser modules and Atlas

Access coverage keeps one-time credentials masked until requested and removes them from the DOM on close. It also exercises invalid and out-of-order responses, safe metadata for every credential state, durable-work review before revocation, replacement-first rotation, browser-storage cleanup in every profile, cookie-owned identity, and automatic CSRF headers on unsafe requests.

Provider-link UI coverage checks the safe linked/unlinked states, credential reauthentication handoff, CSRF-protected start and unlink actions, and the absence of provider tokens in normal browser state.

Manifest-cache tests verify app/path isolation, in-place edits with restored timestamps, atomic replacements, missing/malformed files, and recovery after correction. Cached state never masks an invalid deployment manifest.

Shell startup tests hold preferences and command recall independently: privacy defaults precede the first tab, while delayed or failed recall doesn't block the prompt or replace typed input. Unit cases cover out-of-order identity/Team changes and preserved recall navigation. The desktop/mobile profile qualification checks late recall on both databases and asset modes; FAQ direct opens work before startup preferences finish. Dedicated welcome-animation coverage remains independent of the shared prompt-readiness helper.

Autocomplete readiness coverage checks that a pending startup catalog becomes ready without a competing fetch and that browser checks read the shared app state. The autocomplete browser suite allows 30 seconds for startup readiness and one minute for each complete test; interaction assertions keep their normal deadlines. Startup recovery cases verify one retry after a network or server failure, one final error after persistent failure, and no retry for authorization or JSON errors. The browser case aborts the first real catalog request, then checks recovered positional hints and flags in source and bundled modes.

`tests/js/unit/` covers browser-module logic in jsdom, including shared composer state, tab/output/history behavior, welcome sequencing, autocomplete, search, and export helpers. Atlas coverage includes the lazy Quick Lookup bridge, list-free lookup mode, entry-point toggling, local validation and retry, failed-replacement recovery without stale-request overwrite, scoped request payloads, cache/provider abstention, privacy-safe events across every log level, exactly-once launch failures across the rail, mobile menu, and shortcut, shared profile tabs, New lookup navigation, stale candidate cancellation, submitted-value owner-scope refresh with stale-result invalidation, no-record actions, bounded ambiguity choices, URL-parent handoff, compact outcome controls, **Search Atlas** versus profile handoff, command prefilling without execution or option-shaped target reinterpretation, copy and explicit Intel refresh actions, exact ambiguous and hidden-record handoff into ordinary Atlas, Project round-trip restoration, all four finding buckets and profile collection pagers, Back focus on desktop and mobile, Project-scoped entity finding creation, and manual-finding edits. Finding-risk helpers keep CISA KEV, EPSS probability and percentile, positive public-exploit-reference flags, NVD CVSS/advisory state, origin, snapshot age, refresh guidance, and stale/unavailable-source labels compact and consistent across Atlas and Projects without coercing `null` values to zero or treating missing data as a no-exploit result. Provider Status coverage pins the same bundled/live source details, publication date, source and model versions, freshness, and exact live-refresh setting guidance shown by the browser catalog. Shared finding-editor coverage pins explicit remediation-group candidate search, preview, confirmation, apply, unsaved-change protection, and view-only controls, plus assessor-authored create/edit payloads, confirmed-target paging and filtering, exact source-target inference, escaped evidence previews, display-only evidence stripping, identifier/reference validation, duplicate confirmation, immutable edit targets, optimistic revisions, Project refresh wiring, final-disposition actor copy, origin/profile drift, comparable and incomparable retest runs, attachment warnings, evidence removal, original-run comparison, guarded verification preview and exact structured confirmation, exactly-once launch, terminal handoff, and the absence of an automatic verification update. Run Details coverage selects bounded saved output lines, creates a finding with source context, attaches exact-line evidence idempotently, retains selection across failures, edits manual findings, enforces view-only permissions, and renders typed Nmap service evidence without free-form output. Project Monitoring coverage pins risk-event acknowledgement, digest opt-in behavior, and readable NVD transition labels. The static button-primitive guard scans both templates and lazy HTML fragments, while Atlas assertions cover the candidate buttons built at runtime. Terminal lifecycle coverage pins normalized browser and server results, exactly-once completion and persistence, masked recents, submit-time prompt history, confirmations, and Files output piping or redirection.

#### Monitoring and Project Assessment

Project Monitoring coverage runs the same event, acknowledgement, view-only, empty, and recovery states through its desktop and mobile renderers. It keeps feed-driven CVE risk actions separate from watcher-fire triage, proves that unassigned events don't appear in a Project, shares one canonical event across linked Projects, and exercises mobile acknowledgement against both source modules and committed bundles.

Project Assessment coverage pins its lazy entry, safe cycle-profile picker, desktop/mobile rendering parity, truthful coverage states, assessment-first section order, cycle-wide target rollups across bounded check pages, target disclosures, bounded newest-first check evidence previews and cycle recent evidence on SQLite/Postgres, bounded Project-scoped service suggestions, reviewed Nmap selectors and blocked broad categories, rejection of custom NSE arguments and argument files, the fixed no-listing FTP anonymous-access check, exact typed success evidence, profile labels and typed Nmap service evidence on desktop and mobile, free-form output omission, ambiguous/conflicting-service abstention, no-launch recommendation reads, category, state, policy, and evidence-availability filters, paging, isolated check and fix-first refresh states that keep the rest of the tab visible, post-attachment per-Project scroll restoration and expansion state, poll-safe batch-monitor scroll and focus, active-tab return context, profile-driven cycle creation and final successful rendering after create and lifecycle reloads, remediation-group finding-change counts, comparison explanations, current and earlier finding links, fix-first observation disclosure state, contextual finding launches with typed check evidence, guarded recommended-action previews, exact digest confirmation, reviewed XSS parameter and OpenAPI artifact selection, one-launch terminal handoff, focus restoration, forward-only lifecycle confirmations, forced reloads that supersede stale cycle detail, lifecycle response-error handling, post-delete empty-state rendering without waiting for HTTP Profiles, preview-backed archived-cycle deletion, cancellation without mutation, touch-sized shared mobile action-sheet choices, view-only permissions, and the shared themed scrollbar on bounded ZAP target selection. The batch cases also pin effective deployment-owned limit choices, planner-selection scroll and focus preservation, the preview's state-aware sticky decision bar, always-visible Run action, count-labeled command and exclusion disclosures, single mobile sticky-action surface, owner-scoped durable Status Monitor progress, public active-command rendering, exact Project/cycle navigation, and SQLite/Postgres query parity. The finding-centered retest cases add exact target/check/action/HTTP-role grouping, mismatch explanations, the two-to-ten safe credential-free batch bound, stale digest rejection, independent evidence linking after partial failure, desktop/mobile rendering, explicit confirmation, terminal handoff, and the required human disposition. HTTP-profile browser coverage also pins the shared list and editor, reference-name availability without values, viewer redaction, recoverable load failures, superseded request generations, the Options → Secrets handoff, disabled and incomplete states, explicit role selection, and matching profile ids across preview and launch. Web Surface browser coverage pins authenticated image retrieval, the shared screenshot-preview disclosure and pressable contracts, shared status-badge tones, safe metadata and unavailable-state rendering, bounded paging, visual-change labels and explanations, comparison filtering and grouping, bounded-window notices, full-image navigation, URL and source-run navigation, object-URL cleanup, lazy loading, and matching desktop/mobile tab placement. The shared finding-change component pins the same totals, cycle link, and distinct-remediation copy across desktop Overview, desktop Findings, and the mobile Findings sheet. Browser and API route coverage separately checks that cycle lists receive only bounded profile summaries rather than complete live definitions; API and architecture coverage pin owner scope, frozen target/action revalidation, safe logging and audit fields, OpenAPI parity, and route/module inventories.

Project probe coverage pins the complete reviewed action registry, domain/IP/URL catalog filtering across the service, browser/API routes, and CLI text/JSON output, invalid target-type rejection, policy floors, supported Nmap and Nuclei profiles, feature-gated intrusive Nuclei autocomplete, the anonymous-only Nuclei HTTP boundary, the non-intrusive Dalfox boundary, feature and target failures, the versioned digest projection, stale confirmation, exact personal/team Project target resolution, viewer-safe catalog and plan routes, and anonymous and protected launch permissions. The digest matrix mutates every execution and approval field, including protected-profile revision and template provenance, while proving presentation fields and set-like list order remain stable. Browser and API boundary cases reject empty selectors, unsupported targets, same-owner entities linked only to another Project, and confirmations made after the reviewed entity is suppressed, unlinked, or changed; no rejected confirmation reaches the broker. Launch cases cover explicit Project binding, ordinary run provenance, no direct Assessment writes, compatible coverage reconciliation, protected-profile revision and scope checks, reviewable domain/IP/URL scope summaries without private references, exact safe protected role and credential audit fields, secret-safe public and audit shapes, production-owned private-file cleanup after success, preparation failure, failed spawn, unexpected start failure, repeated cleanup, or incomplete removal, bounded metrics, and SQLite/Postgres routing. The configured PostgreSQL case confirms both anonymous and protected plans through captured broker launches, checks explicit Project and origin-tab binding, inspects redacted and private command material, runs the cleanup hook, and rejects a protected confirmation after the saved profile changes. Browser and API protected-route cases both verify Project binding, private broker arguments, redacted public commands, and cleanup; safe, standard, and intrusive Nuclei profile selections with an HTTP profile stay unavailable and never call the broker. The team matrix requires secret-management permission, and the external CLI confirms a protected launch without exposing private execution fields. Observability cases drive successful, unavailable, rejected, and failed decorator outcomes through their exact log levels and metric labels, prove protected cleanup is retryable and counted once after success, reject control characters and oversized or unknown identifiers before structured fields are formatted, and keep distinctive targets, commands, secrets, and private paths out of records. They also correlate browser and API service records to the generated request and masked owner, keep the same request id in launch logs and audit rows, cover bounded exact-target success, ambiguity, and resolve metrics without target values, and scan probe services, routes, and browser-terminal event literals against the canonical logging inventory. Vitest covers terminal parsing, exact-target-to-entity resolution, readable catalog and plan output including protected role and scope, unavailable responses, disabled History and Recent-command persistence for reads, per-tab accept/decline behavior, same-tab run binding, and bounded browser diagnostics for catalog, response-shape, and confirmed-launch failures. The focused live browser journey exercises the lazy planner and confirmation through normal keyboard submission, then accepts one harmless probe and verifies the browser POST, streamed terminal result, retained preview, exact History command, same-tab behavior, and Project run link.

The external probe CLI coverage also keeps requested service recommendations visible in text output, including the action, optional Nmap profile, compatible targets, and rationale.

#### Assessment handoff and test helpers

Report and evidence-package coverage selects current and archived cycles, preserves the frozen profile, target/check snapshot, rollups, exclusions, evidence and tool provenance, fix-first rows, finding changes, screenshot and unavailable-source warnings, and redaction boundaries, then checks both readable HTML/Markdown and machine-readable archive provenance. The package and report browser controllers keep the selected cycle in their saved payloads and restore archived choices when an existing deliverable is reopened.

The shared Assessment controller coverage also sets and clears reason-required manual check decisions, renders their saved reason, privacy-safe actor, and time on desktop and mobile, checks both action paths, and keeps the control disabled for view-only members.

The app harness restores the original `matchMedia` property descriptor after mobile scenarios so later desktop tests keep the same browser API behavior.

Large jsdom setup lives in focused helper modules under `tests/js/unit/helpers/` so high-change areas such as app chrome, session identity, and Files/workspace behavior can share setup without growing individual spec files.

Runner stream tests wait for the terminal status before checking completed output or replacing a fixture. Flushing promises alone doesn't finish batches deferred to a timer. Runner fixtures close their streams, clear their timers, and reset body classes between cases so delayed exits and mobile focus state can't affect another test. The output-filter check also forces a yield before the exit event.

Package wizard tests delay preset and Assessment reads while a user types, then check field continuity, focus, cursor selection, and saved notes through the real browser creation flow.

Assessment lifecycle focus tests cancel during a held reload, check restoration when the current button returns, and preserve a user's intervening focus change.

### Playwright

Use Playwright for browser-visible behavior where focus, layout, navigation, or live server state is part of the contract:

```bash
bash scripts/run_playwright.sh --asset-bundle-mode bundle
```

#### Browser journeys

Shortcuts overlay checks wait for the asynchronously loaded rows before counting them, then verify keyboard opening and dismissal.

Operator request tests cover portable and provider sessions across all four profiles on SQLite and Postgres, including grant and session revocation, disabled principals, direct-header rejection, CSRF, verified freshness, profile transitions, and private responses. Audit export tests interrupt output after authority is lost. Cookie replacement and recovery retain the original session deadline. The local status checks distinguish grant eligibility, CLI policy, and unobserved browser verification.

Operator browser journeys run on desktop and mobile in all four profiles, using both source and bundle assets on SQLite and Postgres. Open-profile setup creates principals through the disposable fixture helper, preserving the public signup limit. Anonymous menus stay unprivileged; granted sessions exercise navigation, probes, audit filters and downloads, expired proof, and grant revocation.

The open-profile Access journey exchanges legacy saved credentials and reloads into the authenticated page, requires explicit removal before anonymous recovery, keeps an anonymous workspace in a cookie session, proves the one-time secret leaves the DOM, manages safe credential metadata, rotates replacement-first, distinguishes browser sign-out from credential revocation, uses an existing credential, and exercises current- and last-credential warnings. It also checks that only the right actions are visible for anonymous, invalid-credential, and kept-workspace states, and that the Credentials section, card contents, and existing-credential form have room around them. Its mobile path checks the shared panel, action visibility and spacing, focus, touch targets, and horizontal containment. The dedicated restricted journey starts an isolated `token_required` server with an operator-bootstrapped credential, then checks the standalone sign-in, HttpOnly cookie exchange, the masked safe credential id in the HUD and **Kept** mobile access label, script-readable storage cleanup, CSRF rejection and success, safe credential rows, logout, session-wide revocation, invalid-credential redaction, and the mobile sign-in layout.

The managed-sign-in journey starts a separate `mixed` server with a test-only HTTPS provider. It signs in with a portable credential, links the provider after both proofs, unlinks it and checks session revocation, then signs in through the provider and checks the HttpOnly cookie and `OIDC` HUD label. It waits for the provider redirect to finish before checking the linked workspace, without a second page load. It also checks a refused provider authorization. The profile matrix adds a separate `oidc_required` server and mobile checks. The provider generates a short-lived local certificate and never contacts Keycloak or the internet; run the spec in source or bundle mode through `bash scripts/run_playwright.sh --asset-bundle-mode source tests/js/e2e/oidc-access.spec.js`.

`tests/js/e2e/` covers the browser UI against a live Flask server, including mobile behavior, kill/history/search/share flows, team scope switching, browser-visible output behavior, and startup resilience. Output coverage keeps detected entity text selectable while exercising the compact action menu, canonical-value copy, real desktop pointer and mobile tap insertion, continued output scrolling with an open menu, keyboard navigation, viewport clamping, context dismissal, and Atlas handoff. Mobile Project Overview checks start from a populated Project list and verify target badges and links in the detail sheet. Project coverage creates and edits an assessor-authored finding through the shared editor against a real confirmed target, including the immutable target shown during edit, and creates another finding from selected saved Run Details lines before verifying the exact typed evidence through the live route. Focused Quick Lookup flows cover the desktop rail, mobile menu, and `Alt+Q` / `Option+Q`, hostname and IP profiles, URL-parent recovery, app and cached-provider evidence, live source-run paging, related-entity navigation, owner-scope refresh, Atlas handoff, and direct form/profile close-to-composer focus restoration without leaking an Option-key glyph. Both bundled and source asset modes exercise these paths.

`project-list-layout.spec.js` checks card containment while adding and deleting across six, seven, and eight projects, then checks a longer list with a wrapped name in tall and short desktop windows. It verifies scrolling to and selecting the last project while the create controls remain visible, plus the mobile list/detail path on a touch viewport. Run it in both source and bundle asset modes.

#### Project Assessment journeys

The focused Assessment spec runs in both bundle and source modes. It creates and removes real cycles, checks empty and derived coverage, reviews a bounded recommendation without contacting an external target, creates a saved HTTP profile with a synthetic managed Secret, selects it for a live action preview, disables and deletes it through the real browser routes, verifies missing-Secret recovery, preserves focus through destructive previews, exercises the mobile action sheet, switches personal and team scope, and confirms that archived team Project history remains readable but can't be changed. Assessment-batch service coverage pins operator ceilings, configured runtime behavior, startup recovery ordering, retry-lineage-aware retention, and preservation of ordinary child runs. The live Project handoff journeys also create a finding from selected transcript lines, attach another saved run as verification evidence, and export the Project report context.

The focused probe spec runs in bundle and source modes. It creates active Projects and confirmed targets through the live routes, submits `probe plan` and a declined `probe run` from the terminal at mobile width, and verifies the exact bounded preview, transcript confirmation, same-tab behavior, and lazy module load without contacting those targets. Unit and CLI coverage also pins active-Project slug completion and conversion to canonical route ids for list, plan, and confirmed run requests. Reloading while that approval is pending proves the old prompt can't launch afterward. A separate harmless Ping against the public test endpoint accepts the confirmation, crosses the browser launch and SSE stream paths, keeps the reviewed plan in the origin tab, and verifies the exact saved History command and Project run link.

#### Browser harness

`ensurePromptReady()` waits for the browser test hooks with a synchronous `waitForFunction` condition before checking the shell. An async predicate can stop polling when its Promise resolves to false, so it doesn't reliably wait for hooks that haven't loaded yet. `boot-resilience.spec.js` checks that missing hooks keep readiness pending even when the shell is already usable, then verifies recovery once the hooks are available.

The browser layer now uses a split config model:

- [.tooling/playwright.config.js](../.tooling/playwright.config.js) keeps a simple single-project run path for editor integration and focused debugging
- [.tooling/playwright.parallel.config.js](../.tooling/playwright.parallel.config.js) is the normal CLI path and balances the open-profile suite across 5 isolated projects by default using measured per-file runtime weights. Separate `chromium-restricted` and `chromium-oidc` projects own the credential-gated and HTTPS-provider servers so their configuration and bootstrap state can't leak into other journeys. CI currently sets `PLAYWRIGHT_PROJECT_COUNT=3` for the open-profile suite. Each project has a one-worker limit. The parallel CLI suite allows up to seven workers locally and three in CI, shared across the open and dedicated access-profile projects. `PLAYWRIGHT_PROJECT_COUNT` controls the number of open-profile shards; it doesn't set the total worker limit. `--ci` uses the CI limit locally, and Playwright's `--workers` flag can override it for a focused investigation.

Diagnostics layout and navigation checks supply `tz_offset=0` so each visit renders the page once. A separate browser check opens `/diag` in a non-UTC timezone and verifies that timezone detection redirects exactly once.

### Demo Recording

Standalone Playwright specs that record the README demo videos (`tests/js/e2e/demo.spec.js` desktop, `tests/js/e2e/demo.mobile.spec.js` mobile). **Not part of the normal test suite** — excluded from both Playwright configs, guarded by `test.skip(!process.env.RUN_DEMO, ...)`, and run only through wrapper scripts:

```bash
scripts/record_demo.sh                              # desktop OBS recording, 1600×900 app viewport
scripts/record_demo_mobile.sh                       # mobile OBS recording, 502×932 OBS canvas by default
scripts/record_demo.sh --base-url http://localhost:9000
scripts/record_demo.sh --no-arm                     # start immediately when OBS is already lined up
scripts/record_demo.sh --playback-only              # validate the full desktop flow without OBS
scripts/record_demo_mobile.sh --playback-only       # validate the full mobile flow without OBS
```

Wrappers health-check the container, create a kept demo workspace through the principal storage service, and probe `GET /workspace/files` with its portable credential so the Files segment can create `response.html`. The full tour covers live commands, Files, reusable Workflows, Project overview and details, Assessment planning, report preview, Atlas Quick Lookup, run comparison, Status Monitor, History, themes, and the desktop PTY experience. Normal recording opens a headed Chromium window and uses the grouped OBS helper to start and stop recording over its WebSocket API. By default the wrapper pauses on a holding screen first, which gives you time to select the correct Chromium window in OBS without missing the welcome animation. Use `--no-arm` when OBS is already lined up.

Use `--playback-only` before recording to run the same seeded desktop or mobile journey headlessly. It skips OBS and frame capture, but keeps the real timing, assertions, health check, identity setup, and workspace probe so stale selectors and stalled scenes fail before you start a recording session. See [DECISIONS.md](../DECISIONS.md#demo-recording-pipeline) for the rationale behind the capture pipeline.

OBS must be installed and running for a recording run, but isn't needed for `--playback-only`. Enable the WebSocket server in `Tools -> WebSocket Server Settings`; set `OBS_WS_PASSWORD` if your OBS WebSocket requires one.

Desktop OBS preset:

- `OBS -> Settings -> Video`
  - Base (Canvas) Resolution: `1600x900`
  - Output (Scaled) Resolution: `1600x900`
- `OBS -> Settings -> Output -> Recording`
  - Recording Quality: `Indistinguishable Quality, Large File Size`
  - Recording Format: `MPEG-4 (.mpg)`
  - Video Encoding: `Hardware (H.264)`
- `OBS -> Settings -> Audio -> Global Audio Devices`
  - All: `Disabled`
- `Sources -> Add Source -> Screen Capture`
  - Name: `Darklab Desktop Demo`
  - Method: `Window Capture`
  - Window: `[Google Chrome for Testing] darklab_shell`
  - Leave all source options unchecked.
- `Transform -> Edit Transform`
  - Position: `X 0.00`, `Y 0.00`
  - Size: `Width 1600 px`, `Height 900 px`
  - Bounds: `Stretch`, `Width 1600 px`, `Height 900 px`
  - Crop: `Left 0 px`, `Right 4 px`, `Top 174 px`, `Bottom 0 px`

Mobile OBS preset:

- `OBS -> Settings -> Video`
  - Base (Canvas) Resolution: `502x932`
  - Output (Scaled) Resolution: `502x932`
- `OBS -> Settings -> Output -> Recording`
  - Recording Quality: `Indistinguishable Quality, Large File Size`
  - Recording Format: `MPEG-4 (.mpg)`
  - Video Encoding: `Hardware (H.264)`
- `OBS -> Settings -> Audio -> Global Audio Devices`
  - All: `Disabled`
- `Sources -> Add Source -> Screen Capture`
  - Name: `Darklab Mobile Demo`
  - Method: `Window Capture`
  - Window: `[Google Chrome for Testing] darklab_shell`
  - Leave all source options unchecked.
- `Transform -> Edit Transform`
  - Position: `X 0.00`, `Y 0.00`
  - Size: `Width 502 px`, `Height 932 px`
  - Bounds: `Stretch`, `Width 502 px`, `Height 932 px`
  - Crop: `Left 0 px`, `Right 4 px`, `Top 174 px`, `Bottom 0 px`

Desktop and mobile demo configs share a central visual contract in [.tooling/playwright.visual.contracts.js](../.tooling/playwright.visual.contracts.js), and both specs assert that contract at startup through `tests/js/e2e/visual_guardrails.js`. That keeps viewport, pixel density, touch/mobile-mode assumptions, and `/status` health aligned with the wrapper/config setup instead of drifting silently.

Both demo specs also read from one named visual-history fixture in `tests/js/e2e/visual_history_fixture.js`, which returns realistic paginated `/history` payloads with enough rows to keep the history drawer and mobile recents sheet in their pagination state during recordings.

### UI Screenshot Capture

Standalone Playwright specs generate a curated screenshot pack for design review, theming, and visual QA (`tests/js/e2e/ui-capture.desktop.capture.js`, `tests/js/e2e/ui-capture.mobile.capture.js`). The 53 desktop and 46 mobile scenes cover the shell, workspace Access, Files, reusable Workflows, Project Overview, Monitoring and digest settings, Assessment planning, Web Surface, reports, Atlas and Quick Lookup, run comparison, History, themes, sharing, operator diagnostics, settings, and the audit viewer. They are guarded by `test.skip(!process.env.RUN_CAPTURE, ...)` and run only through the wrapper. The wrapper accepts `--asset-bundle-mode source|bundle` when a capture needs to compare local source assets with the committed release bundles.

```bash
scripts/capture_ui_screenshots.sh
scripts/capture_ui_screenshots.sh --ui desktop
scripts/capture_ui_screenshots.sh --theme apricot_sand --ui mobile
scripts/capture_ui_screenshots.sh --theme all
scripts/capture_ui_screenshots.sh --theme all --theme-variant light
```

The wrapper sets `RUN_CAPTURE=1`, routes both capture configs through the normal Playwright helper, and writes PNGs, per-UI manifest JSON files, and a static `index.html` review page to `/tmp/darklab_shell-ui-capture/`. Unset `--theme` and `--theme default` resolve to the configured app default theme slug from `app/config.py`, so default captures are stored under that real theme name instead of a duplicate `default/` folder. The review page groups scenes by UI/theme and includes a full-screen image viewer with left/right keyboard navigation. Capture runs boot an isolated temp app instance with seeded history, workspace storage enabled, a kept capture workspace, and an in-memory fake Redis client so HUD status, `/diag`, recents, history-heavy states, Files panel states, and the Status Monitor active-telemetry modal look production-like. See [`tests/ui-capture-scenes.md`](./ui-capture-scenes.md) for the reviewer companion that describes every scene (desktop + mobile) with per-scene "what to look for" notes and the cross-cutting design-system contracts each scene exercises.

The capture configs use the same shared visual contract file as the demo pipeline, and `ui_capture_shared.js` runs `visual_guardrails.js` during each `freshHome(...)` reset. That means every captured scene re-checks viewport, density, touch/mobile-mode expectations, `/status` health, the kept capture workspace, and the minimum seeded `/history` shape before screenshots are taken.

Capture theme application now waits for the requested theme name, the active theme-registry entry, and the resolved `--bg` CSS variable to agree before screenshots are taken. The wrapper also accepts `--theme-variant light|dark|all` to restrict `--theme all` runs to one color-scheme family without changing the underlying theme registry or file order.

Capture seeding uses the named `visual-flows` preset in `scripts/seed_history.py`, so the isolated app instance always starts with the same history volume and age spread instead of relying on hard-coded wrapper flags. That preset now stars only two commands so the desktop rail still shows Recent items, and its seeded commands come from the command-registry example set rather than hand-written built-in commands.

### Container Smoke Test

Public-network checks accept the hostname resolved by `ping` and a valid IPv4 response from the IP service, so DNS changes and disposable runners don't require new address fixtures. These ping examples check command output without requiring ICMP replies. OpenSSL's `-quiet` example requires a successful exit with no visible output; the other TLS examples check certificate and connection output.

The two domain WHOIS smoke cases query `whois.iana.org` with `--no-recursion` and require its `.sh` delegation record. This avoids the `.sh` registry endpoint that times out from the AWS runners, including referrals back to it. These cases check IANA delegation data, not the full `darklab.sh` registration record; the ARIN IP-allocation case remains separate. Timeouts and missing records still fail.

An expectation record can supply `run_command` for a test-only provider or target override. The source `command` stays the key for corpus coverage, pytest IDs, and `--cmd` selection; execution logs and retry evidence report the command actually run. Default browser captures use the same overrides. With `--commands-file`, list the literal commands to capture, including any provider flags. App autocomplete examples and workflows keep their normal commands.

The deterministic tier scans a disposable local TLS certificate with SSLyze to check its patched cryptography integration. Container security regressions cover Shodan plugin discovery without `pkg_resources`, fail-closed certificate-store checks, and the image scanner's critical threshold and exit status. Image builds check Python dependency consistency in the application and isolated scanner environments. The Debian certifi exception is scoped to its exact package location and backed by the built image's trust-store check; see [dependency updates](../CONTRIBUTING.md#dependency-version-tracking).

The deterministic tier also runs TruffleHog against an innocuous temporary file as the scanner user, with network access, updates, and secret verification disabled. It requires a completed scan with at least one processed chunk and no findings. The image build separately checks TruffleHog's embedded AMQP dependency version.

`scripts/container_smoke_test.sh` reuses the stable `darklab_shell-test:cache` image when it exists and still matches the Docker runtime inputs, runs every user-facing command from the shared smoke corpus through the live app, and compares each command's output against `tests/py/fixtures/container_smoke_test-expectations.json`. The wrapper uses `scripts/run_pytest.sh`, so it selects the repository virtualenv when one exists and otherwise uses the installed `pytest` command. Pass `--build` to force a cache-image rebuild; otherwise the cache refreshes itself when `Dockerfile`, `app/requirements.txt`, `entrypoint.sh`, or a container helper changes. Pass `--tier deterministic` to run image startup, test-owned service checks, permissions, workflow capture, and the network-free help/version command set in `tests/py/fixtures/container_smoke_test-deterministic-commands.txt`; this tier disables command retries so a broken packaged tool fails immediately. Pass `--tier public-network` to run only the commands, workspace cases, and interactive checks that depend on public DNS or HTTP services. Every failed attempt is appended to `test-results/container-smoke-retries.jsonl` before a retry, so a later pass doesn't erase timeout or failure evidence. The live fixture copies an app tree containing an owner-only `config.py` into the read-only development source location, starts with an ephemeral `/app`, and verifies the staged file is readable but not writable as `appuser` before exercising the app. The shared corpus includes `app/conf/commands.yaml` examples that do not require workspace setup or encrypted provider secrets, plus workflow step commands, so the smoke suite covers the commands the shell suggests directly plus the guided playbooks exposed through the workflows UI. Required-secret tools can still contribute registry-declared help examples when those examples are marked with `smoke.profile: unauthenticated`, which catches broken CLI imports without needing provider keys. The release bundled-tool pass separately checks every required executable and probes version output, including the isolated Schemathesis CLI. It also enables Files in the smoke container, fails fixture startup if the Files endpoint is unavailable, and runs the workspace-required command examples from `app/conf/commands.yaml` against `tests/py/fixtures/container_smoke_test-workspace-expectations.json`, covering session-file reads, writes, managed Amass database directories, and generated output files. Interactive PTY examples marked with `interactive: true` run through `/pty/runs` against `tests/py/fixtures/container_smoke_test-interactive-expectations.json`, so the smoke pass can catch missing PTY-only tools and broken trigger-flag wiring separately from regular `/runs` commands. Nuclei cases seed a retained workspace version marker while the managed cache is empty, warm the real templates, then require the `appuser` process to read the resulting snapshot from the scanner-owned cache before any template-backed check continues. Focused production-install coverage separately proves the startup bootstrap skips disabled and populated caches, installs an empty cache, rejects a manifest symlink, leaves startup successful after update or manifest failures, and suppresses updater stdout and stderr. Raw-packet readiness is enabled inside the isolated smoke project, where Nmap, Naabu, and Masscan scan test-owned services. The Masscan check reads the target IP and MAC from its single Docker network and passes that MAC with `--router-mac`, sending directly to the bridge peer instead of relying on the host to forward a probe addressed to the gateway. Its packet trace and required SYN-ACK show whether the scanner received the reply. The HTTP targets deliberately listen on `8888`, proving the scanner can reach that port on remote containers while both connect and raw-IP attempts against the local app stay blocked. A second app service applies a restricted CIDR to a hostname-resolved target, confirms Nmap's raw traffic is rejected while an adjacent target remains reachable, keeps Naabu in connect mode, and denies Masscan's packet-socket path. The live stack also saves a v2 playbook, captures a response from a test-owned service, feeds it into a second command, and verifies both linked runs keep their execution ancestry. The fixture removes stale `darklab_shell-test-*` Compose containers, networks, and volumes before startup and after teardown so interrupted local runs don't leave test resources behind. It catches drift between surfaced commands and actual tool behavior, including renamed flags, changed output, missing tools, broken workspace path rewriting, or lost Linux scanner capabilities. It's not part of the default fast loop; run it after Dockerfile, packaged-tool, base-image, command-registry example, workspace file-flag, interactive PTY example, or workflow command changes.

```bash
./scripts/container_smoke_test.sh                           # full run
./scripts/container_smoke_test.sh --tier deterministic      # stable local/test-owned tier
./scripts/container_smoke_test.sh --tier public-network     # public reachability tier
./scripts/container_smoke_test.sh --build                   # force cache-image rebuild, then run
./scripts/container_smoke_test.sh -k nmap                   # filter by pattern
./scripts/container_smoke_test.sh --cmd "nmap -h"           # single command
```

GitLab CI automatically requires `container-smoke-test-deterministic` when CI configuration, the Dockerfile, packaged dependencies, container helpers, command/workflow catalogs, wrapper, or smoke fixtures change. Schedules without the Docker build fanout run `container-smoke-test-public-network` with the normal retries and retain its JUnit, duration log, and JSONL retry evidence even when a later attempt passes. The broader `container-smoke-test` job remains available manually for the complete corpus.

The [daily build](../CONTRIBUTING.md#aws-docker-runners) publishes `nightly` after all four scheduled builds succeed. `tests/py/test_ci_dind.py` runs the job scripts with a local Docker stand-in and real `jq`. It checks which jobs can push, which base each platform uses, and that missing or mismatched digests keep the previous tag in place.

Ordinary branch image builds also retain a CycloneDX SBOM and full Grype report and fail on fixed Critical findings before a release tag is created. The build contract derives one runtime APT cache key per UTC day, carries the warmer's value through every scheduled Docker and Podman build, and keeps compiled-tool stages outside that invalidation boundary. Protected tags derive the same key from their recorded build time, build native AMD64 and ARM64 staging children, and run production-installation, bundled-tool, Syft, and Grype checks against each child before the canonical image index can exist. The ARM64 smoke also starts Redis and Postgres. Later evidence and signing jobs consume the retained platform contracts, SBOMs, reports, and effective build arguments. A protected branch rehearsal publishes a temporary index and repeats anonymous native pulls without promoting or creating release artifacts. Maintainers can use `release-image-recheck` to rerun production startup, bundled tools, and the scan against either an existing child digest or an index digest plus its selected platform without rebuilding it.

---

## History Seeding

`scripts/seed_history.py` populates the history database with realistic runs for a personal-workspace id or anonymous UUID. It's a manual-QA helper, not a test — use it when you want to exercise user-facing flows that only reveal themselves against a populated history: the history drawer, fuzzy history search, reverse-i-search, date/exit/star filters, and workspace-backed history views.

Seeded commands are pulled from the command-registry example catalog, so the generated history stays aligned with the user-facing command examples shown in the app. The seeder also avoids adjacent duplicate commands, which keeps Recent/history surfaces looking closer to a real session while still allowing duplicates across the broader run set.

The script must run **inside the container** so the same SQLite version that owns the DB does the writes; it refuses to write from the host by default.

```bash
docker compose -f compose.dev.yaml exec -T shell python - --new-token < scripts/seed_history.py
```

Use `--help` for the full flag list and invocation forms.

---

## Choosing the Right Test Layer

Use `pytest` when the change primarily affects:

- Flask routes
- config/theme loading
- command validation and rewrites
- persistence or retention logic
- trusted-proxy behavior
- structured logging

Use `Vitest` when the change primarily affects:

- browser helpers
- state management
- prompt/composer logic
- tab/history/search/output behavior that can be exercised in jsdom
- DOM wiring that does not need a real browser engine

Use `Playwright` when the change primarily affects:

- real browser focus and keyboard behavior
- scroll geometry or layout-dependent UI behavior
- mobile interactions
- live SSE/browser timing behavior
- integrated flows spanning multiple browser modules

Use the container smoke test when the change primarily affects:

- command-registry example commands (adding, removing, or editing examples)
- Dockerfile contents
- packaged binaries or scanners
- runtime image behavior
- compose/runtime wiring that cannot be trusted from unit tests alone

If a change touches more than one layer, still start with the cheapest one that can fail meaningfully.

---

## Test Artifacts

Local and CI test runs can write debugging output under the repo’s test-result paths.

Common artifact locations:

| Path | Produced by | Purpose |
| --- | --- | --- |
| `test-results/` | Playwright and other focused test helpers | Failed-attempt traces, browser failure context, screenshots, error markdown, and isolated server logs |
| `tests/py/fixtures/container_smoke_test-expectations.json` | smoke-test capture workflow | Stored expected command corpus output for the Container Smoke Test |
| `tests/py/fixtures/container_smoke_test-deterministic-commands.txt` | required container smoke tier | Network-free packaged-tool commands safe for a required merge gate |
| `test-results/container_smoke_test.xml` | container smoke test | JUnit-style result output when the smoke test is run directly or through its wrapper |
| `test-results/container-smoke-retries.jsonl` | public-network container smoke tier | One bounded record for every failed attempt, including timeouts later hidden by a successful retry |

Practical note:

- if a Playwright test fails, inspect `test-results/` first
- if the smoke test output changed intentionally, recapture the baseline before treating the diff as expected

---

Theme loading checks cover a usable current palette without a catalog request, shared requests, rapid selection, late preferences, invalid responses, retries, and private offline export colors. Desktop/mobile browser cases hold and fail the catalog response before retrying; theme audits await each palette before measuring its rendered colors.

## Testing Conventions

- Prefer focused tests for specific behavior regressions instead of large all-purpose integration tests.
- Set permission-test fixtures to their intended modes with `chmod` after creation. The process umask can strip permissions supplied to `mkdir`, turning a shared-directory rejection case into a valid private directory.
- Architecture, documentation, and ownership-inventory checks share a process-local syntax cache. It retains at most 64 MiB of serialized trees, checks current source contents on every read, and gives each visitor independent nodes. Syntax errors, changed files, and temporary test files retain normal diagnostics. The inventory result is checked in-process; a focused CLI case still checks the command interface.
- Use `copy_pristine_sqlite_database()` for an ordinary isolated test that only needs an empty current SQLite schema. It copies a production-built, integrity-checked template to a unique path, so test data remains isolated without replaying the migration ladder. For memory-only fixtures, `create_pristine_sqlite_connection()` backs up the same template into a fresh connection with `sqlite3.Row` rows and foreign keys enabled. The fixture owns commit, rollback, and closing; `foreign_keys=False` preserves fixtures whose existing contract disables enforcement. Clone tests cover the migration ledger, FTS triggers, deferred foreign keys, rollback, and isolation across current and later clones.
- Keep migration, schema reconciliation, startup, failure, and rollback coverage on a genuinely empty or purpose-built database through the real `db_init()` path.
- Use the shared helpers in `tests/py/identity_helpers.py` for server-side requests that need an identity. `anonymous_session_id()` creates a valid anonymous UUID, `durable_identity()` creates a real principal and personal workspace, and `identity_client()` keeps the same identity across related client requests. `principal_identity()` creates one personal workspace with a portable browser credential and a scoped PAT; use `browser_identity_headers()` for browser routes and `api_identity_headers()` for API v1 routes.
- Keep malformed, empty, unknown, and revoked identity values as readable literals only in tests that intentionally verify rejection. JavaScript tests that only check header construction don't need database-backed identities, while Playwright should continue reading its identity from the running application.
- Keep principal-authentication coverage backend-complete. The SQLite and Postgres cases should exercise every typed resolver state, portable credentials and scoped PATs, one-time secret responses, rate limits, redacted audit details, and concurrent last-credential protection through the same production services.
- Keep owner-query conversions honest. Classify the existing result set before adopting an adapter, use one fixture with two personal owners plus team, `NULL`, and empty-team rows, and refresh and check `.tooling/owner-query-inventory.jsonl` whenever direct ownership SQL moves.
- When a branch depends on a browser API or network error, make the failure deterministic in the harness instead of relying on the environment.
- For browser tests that interact with history, remember that the server is eventually consistent around run persistence. Retry or re-open the drawer when needed.
- Python and Playwright harnesses raise general app rate limits by default. Credential-issuance limits remain active, so unrelated tests shouldn't add extra issuance requests or retry failed issuance blindly.
- For tests that explicitly exercise per-IP rate-limit behavior, use `makeTestIp()` to get a deterministic `198.18.x.x` test-network address in `X-Forwarded-For`.
- For browser tests that need a long-running command, prefer a browser-side `window.fetch` mock that returns an open SSE stream, like the kill-spec coverage.
- When a browser test needs to exercise a `.catch(...)` branch, prefer aborting the request or rejecting the promise rather than returning a 500 response.
- `npm run lint:licenses` checks SPDX notices on project-owned source used by every test layer while leaving generated fixtures and third-party files under their existing terms.
- Keep the live-listing commands, compact README Repository Layout, and configuration reference current. `tests/py/test_docs.py` checks those documentation contracts along with local links, full tables of contents, runtime support, capture-scene guidance, asset references, and operator-facing defaults. Changelog checks accept three dated releases in a finalized checkout or one active `Unreleased` section followed by two dated releases during development, and preserve published sections through an integrity baseline.

---

## Related Docs

- [CONTRIBUTING.md](../CONTRIBUTING.md) - contributor setup, validation, and merge request workflow
- [ARCHITECTURE.md](../ARCHITECTURE.md#test-suite) - testing architecture and runtime boundaries
- [DOC_STANDARDS.md](../DOC_STANDARDS.md) - documentation contracts enforced by the meta-tests
- [ui-capture-scenes.md](ui-capture-scenes.md) - visual-review scenes and capture workflow

### Dependency update qualification

`test_dependency_updates.py` covers preparation contracts, changelog spacing and idempotence,
independent review boundaries, and installed scanner inventory safety. Browser tooling
checks cover complete upstream license text generation and verified Hadolint installation.

`test_ci_dind.py` checks an explicit job-to-runner mapping and effective settings across inherited
CI templates, TLS access for nested image scanners, native instance-worker exceptions,
and bounded Docker readiness with success and failure cases. Live AWS pipelines
verify provisioning and native architecture behavior separately.

`test_scanner_compatibility.py` is opt-in because it launches the real isolated scanner.
The `test-dependency-qualification` job runs it against disposable localhost APIs on
production Python and retains environment inventories and JUnit results. Locally, use
`sh scripts/release/run_dependency_qualification.sh` for committed source. For a prepared
scanner environment, set `RUN_SCANNER_COMPATIBILITY=1` and `SCHEMATHESIS_BINARY` to its
absolute executable path, then run the module through `scripts/run_pytest.sh`.
The tests cover clean responses, server errors, and response-schema violations from
the real scanner, including its `jsonschema-rs` validator. They check the expected
failure categories and exclude private response bodies and invalid response values
from parsed evidence. The independent parser version still requires review.
