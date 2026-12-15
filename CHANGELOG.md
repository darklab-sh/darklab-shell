# Changelog

All notable changes to darklab_shell are documented here.

Entries favor clear outcomes first, then implementation and test details when they help future maintainers understand why the change matters.

## Archives

- [3.x releases](docs/changelog/3.x.md) - versions 3.0.0 through 3.1.0
- [2.x releases](docs/changelog/2.x.md) - versions 2.0 through 2.9.2
- [1.x releases](docs/changelog/1.x.md) - versions 1.0 through 1.7

---

## [3.1.3] - Unreleased

### Changed

- **Download commands keep their settings explicit.** The shell accepts `http` and `https` for curl's `--proto-default` and blocks custom curl configuration files, including shorthand forms. Wget skips startup files and blocks custom configuration, link conversion, and encoding overrides. Normal downloads and Files destinations still work.

- **Dependency versions are updated.** Updated `hypothesis` from `==6.173.2` to `==6.173.3`; `jsonschema-rs` from `==0.65.0` to `==0.66.0`; `schemathesis` from `4.35.3` to `4.36.0`; `schemathesis` from `==4.35.3` to `==4.36.0`.

- **Dependency versions are updated.** Updated `eslint` from `^10.16.0` to `^10.17.0`; `hypothesis` from `==6.170.43` to `==6.173.2`; `jsdom` from `^31.2.0` to `^31.3.0`; `minimatch` from `11.0.12` to `11.0.13`; `re2js` from `2.10.0` to `2.11.0`.

- **Dependency versions are updated.** Updated `@playwright/test` from `^1.65.2` to `^1.66.0`; `hypothesis` from `==6.170.36` to `==6.170.43`; `idna` from `==3.21` to `==3.22`; `jsdom` from `^31.0.1` to `^31.2.0`; `ruff` from `==0.17.6` to `==0.17.7`.

- **Dependency versions are updated.** Updated `@playwright/test` from `^1.65.1` to `^1.65.2`; `authlib` from `==1.9.10` to `==1.9.11`; `brace-expansion` from `5.1.2` to `5.1.4`; `github.com/getkin/kin-openapi` from `v0.153.0` to `v0.154.0`; `github.com/projectdiscovery/httpx` from `v1.12.0` to `v1.13.1`; `github.com/projectdiscovery/katana` from `v1.8.0` to `v1.9.0`; `github.com/projectdiscovery/naabu/v2` from `v2.7.0` to `v2.8.0`; `golang` from `1.27.4` to `1.27.5`; `golang.org/x/crypto` from `v0.59.0` to `v0.61.0`; `golang.org/x/net` from `v0.63.0` to `v0.65.0`; `hadolint/hadolint` from `2.15.1` to `2.16.1`; `hypothesis` from `==6.170.26` to `==6.170.36`; `idna` from `==3.20` to `==3.21`; `js-yaml` from `5.5.0` to `5.6.0`; `jsonschema-rs` from `==0.63.2` to `==0.65.0`; `projectdiscovery/tlsx` from `v1.5.1` to `v1.5.2`; `psycopg` from `>=3.3.9,<4` to `>=3.3.10,<4`; `python` from `3.14.10-slim` to `3.14.11-slim`; `schemathesis` from `4.34.4` to `4.35.3`; `schemathesis` from `==4.34.4` to `==4.35.3`; `sqlmapproject/sqlmap` from `1.10.11` to `1.10.12`; `stylelint` from `^18.1.0` to `^18.2.0`.

- **Bundled OpenSSL includes the latest 4.1 security fixes.** Updated OpenSSL from `4.1.0` to `4.1.1` with its verified release-archive checksum, fixing CVE-2026-120665 and the other advisories covered by the patch release. The container vulnerability threshold and sslscan's separate Debian OpenSSL libraries are unchanged.

- **npm security updates cover the JavaScript dependency tree.** Updated `cross-spawn` from `7.0.6` to `7.1.2`, `dompurify` from `3.4.17` to `3.5.1`, and the ESLint-scoped `minimatch` override from `11.0.9` to `11.0.12` to resolve the reported command-injection, template-sanitization, and matcher-cache advisories. The audit threshold and local `braces` security patch are unchanged.

- **Dependency versions are updated.** Updated `cryptography` from `==50.0.2` to `==51.0.1`.

- **Dependency versions are updated.** Updated `brace-expansion` from `5.1.0` to `5.1.2`; `hypothesis` from `==6.170.23` to `==6.170.26`; `projectdiscovery/tlsx` from `v1.5.0` to `v1.5.1`.

- **Dependency versions are updated.** Updated `@vitest/coverage-v8` from `^5.1.1` to `^5.1.2`; `eslint` from `^10.15.0` to `^10.16.0`; `hypothesis` from `==6.170.17` to `==6.170.23`; `jsonschema-rs` from `==0.63.1` to `==0.63.2`; `pyrate-limiter` from `==4.5.1` to `==4.6.0`; `schemathesis` from `4.34.2` to `4.34.4`; `schemathesis` from `==4.34.2` to `==4.34.4`; `vitest` from `^5.1.1` to `^5.1.2`.

- **Dependency versions are updated.** Updated `postgres` from `18-alpine` to `19-alpine`.

- **Dependency versions are updated.** Updated `packaging` from `==26.3` to `==26.4`; `schemathesis` from `4.34.0` to `4.34.2`; `schemathesis` from `==4.34.0` to `==4.34.2`; `trufflesecurity/trufflehog` from `v3.100.0` to `v3.100.1`.

- **Dependency versions are updated.** Updated `@vitest/coverage-v8` from `^5.1.0` to `^5.1.1`; `PyYAML` from `==6.0.3` to `==6.0.4`; `authlib` from `==1.9.8` to `==1.9.10`; `brace-expansion` from `5.0.13` to `5.1.0`; `certifi` from `==2026.10.23` to `==2026.11.20`; `charset-normalizer` from `==3.5.2` to `==3.5.3`; `golang.org/x/net` from `v0.62.0` to `v0.63.0`; `harfile` from `==0.6.0` to `==0.7.1`; `hypothesis` from `==6.170.15` to `==6.170.17`; `hypothesis-graphql` from `==0.13.6` to `==0.13.7`; `jsonschema-rs` from `==0.61.2` to `==0.63.1`; `markdownlint-cli2` from `^0.24.1` to `^0.24.2`; `minimatch` from `11.0.8` to `11.0.9`; `projectdiscovery/tlsx` from `v1.4.6` to `v1.5.0`; `pydantic` from `>=2.14.3,<3` to `>=2.14.4,<3`; `pyyaml` from `==6.0.3` to `==6.0.4`; `redis` from `==8.1.0` to `==8.2.0`; `ruff` from `==0.17.5` to `==0.17.6`; `schemathesis` from `4.33.4` to `4.34.0`; `schemathesis` from `==4.33.4` to `==4.34.0`; `stylelint` from `^18.0.0` to `^18.1.0`; `trufflesecurity/trufflehog` from `v3.99.9` to `v3.100.0`; `vitest` from `^5.1.0` to `^5.1.1`; `wpscan` from `4.2.0` to `4.2.1`.

- **Compatible Schemathesis updates qualify their reports before advancing the parser version.** Renovate preparation and CI share a production-Python helper that tests the proposed source with isolated dependencies and disposable APIs. Every enabled check, GET/HEAD, OpenAPI 3.0/3.1, privacy, incomplete reports, and evidence persistence are covered. Failed, skipped, stale, or incomplete qualification leaves the parser pin unchanged; major releases, downgrades, and parser-rule changes require review. Saved qualification evidence records versions, platform, input hashes, and test results.

- **Dependency versions are updated.** Updated `@playwright/test` from `^1.65.0` to `^1.65.1`; `authlib` from `==1.9.5` to `==1.9.8`; `eslint` from `^10.9.0` to `^10.15.0`; `gunicorn` from `==27.0.0` to `==27.0.1`; `jsdom` from `^31.0.0` to `^31.0.1`; `jsonschema-rs` from `==0.61.1` to `==0.61.2`; `markdownlint-cli2` from `^0.24.0` to `^0.24.1`; `projectdiscovery/tlsx` from `v1.4.5` to `v1.4.6`; `psycopg` from `>=3.3.8,<4` to `>=3.3.9,<4`; `rbsec/sslscan` from `2.2.3` to `2.2.4`; `ruff` from `==0.17.4` to `==0.17.5`; `schemathesis` from `4.33.2` to `4.33.4`; `schemathesis` from `==4.33.2` to `==4.33.4`; `trufflesecurity/trufflehog` from `v3.99.8` to `v3.99.9`.

- **Dependency versions are updated.** Updated `brace-expansion` from `5.0.12` to `5.0.13`; `docker/dockerfile` from `1.28` to `1.29`; `github.com/jackc/pgx/v5` from `v5.12.0` to `v5.13.0`; `golang.org/x/crypto` from `v0.58.0` to `v0.59.0`; `minimatch` from `11.0.7` to `11.0.8`.

- **Dependency versions are updated.** Updated `github.com/andybalholm/brotli` from `v1.2.8` to `v1.3.0`; `golang` from `1.27.3` to `1.27.4`; `jsonschema-rs` from `==0.60.3` to `==0.61.1`; `markdown-it-py` from `==4.2.0` to `==4.3.0`; `minimatch` from `11.0.5` to `11.0.7`; `projectdiscovery/tlsx` from `v1.4.4` to `v1.4.5`; `re2js` from `2.9.1` to `2.10.0`; `schemathesis` from `4.33.1` to `4.33.2`; `schemathesis` from `==4.33.1` to `==4.33.2`.

- **Dependency versions are updated.** Updated `croniter` from `==6.2.4` to `==7.0.0`; `gunicorn` from `==26.2.0` to `==27.0.0`.

- **CI runs on disposable AWS workers with separate native compatibility checks.**
  - **Before:** Ordinary Docker jobs used a worker socket, and ARM64 release jobs used a GitLab-hosted runner.
  - **After:** AMD64 and ARM64 Docker jobs use version-matched Docker-in-Docker over TLS with bounded readiness checks. Scheduled SELinux and rootless Podman builds and optional release gates use `aws-spot-selinux` and `aws-spot-podman`, preserving native host policy and bind mounts. The retired `beleth` build and temporary worker qualification jobs are removed.
  - **Tests:** CI contracts check runner routing, inherited Docker settings, nested scanner TLS access, native host exceptions, and readiness success and failure. CI configuration changes also require deterministic container smoke coverage. Contributor and architecture guidance describe the runner boundaries.

- **Dependency versions are updated.** Updated `jsdom` from `^30.1.3` to `^31.0.0`.

- **Dependency updates include preparation and compatibility evidence.** Project-owned checks keep generated assets, complete browser license notices, scanner constraints, and changelog summaries aligned. Production and CI Python resolutions remain separate from isolated scanners. CI exercises real Schemathesis reports against disposable APIs and audits installed scanner dependencies alongside app and development requirements. Hadolint uses one release/checksum manifest. Preparation reports identify independent parser, patch, license, and major-version reviews without claiming target CI has passed.

- **Bundled tool versions are discoverable by the central Renovate report.** Explicit Dockerfile annotations identify upstream packages and version schemes. Central preparation keeps linked scanner constraints and configured integrity pins together, while build compatibility and license review remain part of the project checks.

- **Application dependencies, bundled tools, and CI images use current releases.** Python packages, Playwright, Vitest 5, Stylelint 18, Markdownlint, and the packaged scanners are updated, along with checksums, exact scanner dependencies, and WPScan license records. CI uses Python 3.15.2, Node 26.13.0, Docker 29.9.2, and the digest-pinned GitLab CLI 1.128.0. Production Python stays at 3.14.10 for SSLyze compatibility, and the local `braces` security patch remains in place. Lint overrides include the RE2JS security fix.

- **TLS tools use compatible OpenSSL libraries.** The standalone command uses OpenSSL 4.1 and retains its legacy provider. sslscan 2.2.3 builds against Debian's OpenSSL 3 libraries, preserving the protocol APIs it still needs.

- **The daily build publishes a `nightly` image to GitLab.** One tag covers Linux AMD64 and ARM64. It updates after both native builds and the SELinux and rootless Podman checks succeed.

### Fixed

- **Bundled tools use patched Go libraries.** Chaos, dnsx, Nuclei, and Subfinder use klauspost/compress 1.21.0. Nuclei also uses go-git 5.19.4, go-jose 4.1.9, and gRPC-Go 1.86.0. The image keeps Debian's system certificate support without installing a second copy of Requests and urllib3.

- **Browser unit tests restore media-query properties after mobile scenarios.** The app harness preserves the original `matchMedia` descriptor, so mobile tests don't leave a read-only mock that breaks later desktop tests with jsdom 31.2.

- **Container builds accept the HTTPx browser-launch refactor.** Refreshed the patch context for HTTPx 1.13.1 while keeping its temporary `leakless` helper disabled, preserving screenshots with non-executable `/tmp` storage. A regression test applies the patch with real Git and checks that only the intended setting changes.

- **Schemathesis update qualification preserves findings and request bounds.**
  - **Root cause:** Generated parameter names containing control characters caused report rejection. Schemathesis 4.34 also enables failure shrinking, which adds requests beyond the reviewed case limit.
  - **Fix:** Non-printable or oversized parameter names become stable SHA-256 labels, while readable names and the parameter-count limit stay unchanged. Reviewed commands explicitly disable shrinking; report limits and the independently qualified version pin remain enforced.
  - **Tests:** Regressions cover path, query, and body names, private-value omission, and the count boundary. Real-scanner checks separate startup capability probes from operation requests and compare those requests with the reviewed limit and report evidence.

- **Public-network smoke checks accept changing DNS names, runner addresses, and quiet OpenSSL output.** Ping checks recognize resolved hostnames, the IP-service check accepts a valid IPv4 response, and OpenSSL 4.1's quiet mode must exit successfully without visible output. Domain WHOIS probes use IANA delegation records without following referrals to the registry endpoint unreachable from AWS runners; timeouts and missing records still fail.

- **CI runner tests use the current scheduled build names.** The job inventory maps `docker-build-amd64` and `docker-build-arm64` to their AWS runner tags explicitly. SELinux and rootless Podman builds remain covered by native-host checks, while Docker jobs retain the inherited TLS, certificate-sharing, and readiness assertions.

- **Generated dependency changelog entries keep valid Markdown spacing.** Preparation inserts one blank line around new entries and newly created Changed sections without altering published history. Regression coverage checks repeated updates and empty sections.

- **Routine dependency updates use the build pins in version checks.** Production-image tests check exact pins, wiring, constraints, and release evidence without duplicating current dependency versions. Gau and Schemathesis smoke version expectations read the Dockerfile defaults. Reviewed security minimums, compatibility contracts, and the independent Schemathesis parser version remain enforced; regression coverage accepts routine updates and rejects downgrades and stale binary output.

- **Bundled Go scanners use patched Brotli decoding.** Shared builds require Brotli 1.2.7 or newer and reject stale or replaced embedded copies, addressing the vulnerability scan findings across gau, ffuf, Chaos, and the affected ProjectDiscovery tools. The image includes the module's MIT license, and the fixed-Critical vulnerability gate remains in place.

- **Schemathesis rejection fixtures pass editor type checks.** The report helper explicitly accepts a null failure message so tests can verify that malformed reports are rejected.

- **Dockerfile linting rejects failed or damaged Hadolint downloads during setup.** CI uses the correct release asset name, pins Hadolint 2.15.1 and its SHA-256, retries failed downloads, and checks the installed tool before running the linters. The Linux contributor setup uses the same verified release.

- **Schemathesis 4.33.2 scans and reports remain compatible with reviewed Assessments.**
  - **Root cause:** Updating the scanner and its `jsonschema-rs` validator left the independently reviewed report version behind, so valid reports were rejected.
  - **Fix:** The parser accepts the reviewed 4.33.2 runtime paired with `jsonschema-rs` 0.61.1. Complete scanner dependency resolution replaces the obsolete separate `<0.61.0` Renovate cap. Deterministic commands, lowercase phase names, empty failure descriptions, exact provenance, approved operations, evidence limits, and private-data handling remain enforced.
  - **Tests:** Real scans against disposable APIs cover clean responses, server errors, response-schema violations, and private-data redaction. Regression checks keep the packaged version, isolated constraints, parser contract, and smoke expectations aligned and reject reports from the preceding release.

- **Container helpers handle file paths and module loading explicitly.** The Shodan patch uses a writable filesystem path, and security tests reject missing module loaders before importing helpers, resolving the reported editor type errors.

- **Container vulnerability scan cleanup passes CI shell linting.** The scan removes its temporary container directly in the exit trap, avoiding a false unreachable-code warning while preserving cleanup and scanner exit status.

- **Container dependencies include the critical security fixes.** Python 3.14.10, Go 1.27.3, the shared Go networking dependency, and Debian Brotli use patched releases. SSLyze runs in an isolated environment with compatible dependencies, and the pinned Shodan CLI uses standard Python package metadata. Builds check Python dependency consistency and Debian certificate trust; vulnerability scans retain the critical gate with one path-scoped exception for Debian certifi, which delegates to the patched system trust store.

- **Access recovery tests allow authentication redirects to finish.** Cookie-loss coverage arms its recovery request before removing the cookie and deliberately checks denied reads after navigation. Saved-credential coverage restores into a new page after the previous shell stops polling, preventing navigation from interrupting storage setup under load.

- **Mobile chart preview actions stay reachable after scrolling.** Status Monitor brings a selected preview into view before the next tap. Its own scroll event keeps the preview open; subsequent scrolling still dismisses it without launching a run or opening History. Regression coverage opens a preview from a partially scrolled chart.

- **Shell-chrome unit tests release their browser listeners between cases.** Mocked requests settle on the next event-loop turn without accumulating real timer delays, and document/window listeners no longer retain previous fixtures. The long Project interaction test keeps its existing timeout and assertions.

- **Frontend inventory checks reuse syntax-tree structure.** The inventory reuses each parsed node's child list across its analysis passes, reducing cold-scan work without changing the reported browser boundaries, checks, or test timeouts.

- **JavaScript dependencies include the reported security fixes.** Vitest and its coverage package use patched releases, and the lockfile updates DOMPurify, fast-uri, Undici, and Vite. Markdownlint supplies patched Markdown and TOML parsers, with scoped overrides for math rendering, regular-expression matching, and ESLint glob matching. The local `braces` security patch remains in use.

- **Repeated UI setup releases the previous select observer.** Shared select enhancement keeps one active observer, preventing old observers from processing later DOM updates. Regression coverage checks observer replacement, browser-global inventory runs in Node, and provider-only credential checks wait for Access data and select enhancement before interacting with the editor.

- **Python dependencies include the security fixes for sign-in, certificate trust, and package installation.** Authlib and joserfc use patched releases, the application and isolated Schemathesis scanner share the updated certifi bundle, and development, container, and CLI builds require patched setuptools. The scanner also uses patched GraphQL-core, urllib3, and Werkzeug dependencies. Token-exchange logging follows Authlib's response validation while preserving HTTP status and keeping provider data out of logs.

- **Container builds retain Python 3.14 compatibility with SSLyze.** The production base and image metadata use Python 3.14.10, with matching license notice paths. SSLyze 6.3.1 requires nassl 5.4.x, which doesn't publish Python 3.15 distributions. Installation checks require an exact slim-image version that matches the metadata, so dependency updates no longer require a second hardcoded test pin.

---

## [3.1.2] - 2026-10-06

**Upgrade note:** This release retains the v3 access model: pseudonymous principals have stable personal workspaces, portable credentials sign browsers in, and scoped PATs authenticate API and CLI requests. Legacy `tok_` values remain intentionally invalid, and databases with retired identity schemas are rejected. Private deployments can require credentials, OIDC, or either sign-in method. Before upgrading, complete the [operator preflight](CONFIGURATION.md#upgrade-preflight), verify a working sign-in and explicit operator grant, and preserve a tested backup of the database, matching secrets key, Files, and operator configuration. These access requirements were introduced in earlier v3 releases; 3.1.2 fixes workspace identity and cleanup handling.

### Changed

- **3.1.2 is the stable release.** Application, npm, container, deployment, license-inventory, OpenAPI, and production-install expectations use the final version. Installation and signing examples select its exact tag. The dated changelog section is included in the published-text integrity baseline.

### Fixed

- **Development dependencies resolve the reported npm security advisories.** Markdown linting uses patched KaTeX and TOML parsing, while CSS linting and browser tests use patched selector and source-map parsing. The dependency updates preserve the existing Markdownlint release and local `braces` security patch.

- **Browser readiness and terminal confirmation tests stay reliable when startup or stream processing yields.**
  - **Root cause:** The browser helper could stop waiting before its test hooks existed. Runner unit tests could leave exit events queued against the next test's tab state, and mobile body classes could affect later focus checks.
  - **Fix:** Hook readiness uses a synchronous polling condition. Finite-stream tests wait for terminal completion, runner fixtures clean up streams and timers, and each case starts with fresh body classes.
  - **Tests:** Browser coverage holds test hooks back after the shell is ready, and runner coverage forces a stream to yield between output and exit.

- **Expired browser sessions no longer produce workspace cleanup errors or postpone maintenance.**
  - **Root cause:** A public request with a rejected browser cookie claimed the worker's cleanup interval before resolving its owner. Authentication then raised inside the cleanup block, which logged an ERROR without attempting cleanup.
  - **Fix:** Cleanup reads the cached authentication result and quietly skips rejected identities before claiming the interval. The next eligible request can run cleanup immediately. Valid owners stay excluded, genuine cleanup failures retain their ERROR traceback and five-minute retry interval, and SQLite checkpoints remain independent.
  - **Tests:** SQLite and Postgres regressions cover expired, revoked, malformed, and disabled browser identities in open and restricted profiles, public and protected responses, owner exclusions, actual expired-directory removal, retry timing, and text/GELF logging.

- **Cleanup protects the current workspace after it has been kept.**
  - **Root cause:** Cleanup derived the directory to exclude by hashing the owner id. Keeping an anonymous workspace changes its owner id but preserves its original directory, so cleanup could remove that current workspace when its activity timestamp was old.
  - **Fix:** The exclusion uses the shared workspace path resolver and its stored directory name.
  - **Tests:** SQLite and Postgres checks keep an anonymous workspace through the production service, age its directory, and verify that cleanup preserves its files while removing another expired workspace.

- **Workspace requests without an identity return an authentication response instead of a server error.**
  - **Root cause:** Open-profile requests without an anonymous identity or browser session could pass an empty owner id to preferences, starred commands, and the active Project, causing HTTP 500 responses.
  - **Fix:** Workspace helpers require an owner and return HTTP 401 with `credential_required` when none is available. Public content and open-profile run permalinks keep their optional identity behavior, including private-metadata filtering, and invalid credentials retain their specific rejection. A browser that loses its session cookie can sign in again and recover its saved workspace.
  - **Tests:** SQLite and Postgres checks cover missing and rejected identities, owner isolation, public routes and run permalinks, and sampled text/GELF warnings. Desktop and mobile browser checks cover cookie loss and recovery, including a background request starting sign-in before the test's explicit request, alongside the four-profile source/bundle qualification matrix.

---

## [3.1.1] - 2026-10-03

**Upgrade note:** This release retains the v3 access model: pseudonymous principals own personal workspaces, portable credentials sign browsers in, and scoped PATs authenticate API and CLI requests. Legacy `tok_` values are intentionally invalid, and databases with retired identity schemas are rejected. Private deployments can require credentials, OIDC, or either sign-in method over HTTPS. Operators must complete the [upgrade preflight](CONFIGURATION.md#upgrade-preflight), verify their explicit operator grant and recent browser verification, and preserve a tested backup of the database, matching secrets key, Files, and operator configuration before changing the image. These access requirements were introduced in earlier v3 releases.

### Changed

- **3.1.1 is the stable release.** Application, npm, container, deployment, license-inventory, OpenAPI, and production-install expectations use the final version. Installation and signing examples select its exact tag. The dated changelog section is included in the published-text integrity baseline.

### Fixed

- **Mobile chart scrolling tests work on Linux CI runners as well as macOS.** They send native touch start, move, and end events while still checking that charts scroll and swipes don't open runs or History.

- **Signing in stays on the restored workspace when an older request finishes late.** Authentication errors from an anonymous request or a previous browser session no longer interrupt a successful sign-in, including when access changes across tabs.

- **Mobile Status Monitor charts stay readable and let you scroll without opening runs or History.** Constellation and Command Territory legends wrap above their charts. Tap a star or territory to preview it, then use **Open run** or **View history** in the pop-up. Desktop interactions stay the same.

- **Mobile sign-in avoids zooming when you tap the credential field.** The field uses 16px text on small screens, including when verifying operator access.

- **JavaScript dependencies resolve the reported npm security advisories.** The dependency tree uses patched brace-expansion, DOMPurify, fast-uri, js-yaml, Markdown parsing, and Undici releases. Markdownlint's patch release supplies its corrected dependencies without the old overrides. Markdown and CSS linting use a reviewed local `braces` patch that bounds recursive nesting for GHSA-vfj7-8cjw-p6xm. The audit command verifies that patched dependency with security regressions before running the existing high/critical registry audit.

- **Credential lifecycle checks stay valid as the calendar advances.** The workspace-stability test uses a future expiry relative to its run date, preserving the final-credential lockout checks.
