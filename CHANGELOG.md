# Changelog

## Unreleased

- Refresh the Aeries contract from the current upstream articles: 108
  operations, up from 79, including a new `alerts` namespace and the scheduling
  course-request and section, staff, contact, supplemental and test-score
  writes.
- Deprecate `grades.get_student_grades` and `students.get_update_test_scores`.
  Both sent GET to endpoints Aeries documents only as POST. They now warn with
  `DeprecationWarning` and forward to `grades.update_grades` and
  `students.update_test_scores`, which send the documented POST request. The
  old names will be removed in a future release.
- Name the alert operation `alerts.send` (`POST /api/v5/SendAlert`, with the
  alert in the JSON body) instead of `alerts.create_alerts`. Its override was
  keyed on an operation ID the parser no longer produced, so it was ignored.
  `make sync-contracts` now fails when an override matches no parsed
  operation.

- Fix two failing GitHub Actions workflows: the live workflow gated its job on
  the `secrets` context, which is unavailable in a job-level `if` and made the
  file invalid, and the pages workflow deployed on a `v*` tag, which the
  `github-pages` environment rejects and which cancelled main's own deploy
  through the shared concurrency group.

## 0.2.0 - 2026-09-28

- Initial project scaffolding for the Aeries SIS Python SDK.
- Bump the default user agent to `aeries-sis-sdk-python/0.2.0`.
- Add equivalent sync and async streaming response limits, with a 32 MiB default
  and a typed `AeriesResponseTooLargeError` for oversized bodies.
- Sanitize exception context so it contains query-free contract paths and only
  bounded provider messages that are safe to retain.
- Move the development test stack to patched pytest 9 and pytest-asyncio 1
  releases so the release audit does not retain a known pytest vulnerability.
- Close review-discovered retention and retry gaps by bounding httpx chunks,
  checking response size before retries, releasing streams before backoff,
  detaching unsafe exception causes, and sanitizing actual request values.
- Preserve `ErrorContext.url` compatibility while exposing the same query-free
  value through the preferred `ErrorContext.path` alias.
- Require identity content encoding and count raw response bytes so compressed
  content cannot expand before the configured limit; reject encoded responses
  without reading their bodies.
- Remove request, response, client, and body objects from SDK error tracebacks,
  and suppress provider details that echo generated path identifiers.
- Align identifiers across omitted optional path placeholders, detach generated
  model-validation failures from their input documents, and scrub partial sync
  and async bodies when custom response streams fail.
- Add a `make audit` target that runs `pip check` and `pip-audit`, pin
  `pip-audit` in the dev extra, and run the target in CI so the release
  security gate is reproducible instead of depending on ad hoc local installs.
- Require `pip>=26.2.0` in the dev extra so the release audit gate does not
  resolve a pip release affected by PYSEC-2026-3721.
- Match the Go SDK's response hardening: a 32 MiB default limit with a 1 TiB
  ceiling, structured `limit` and `retryable` attributes on
  `AeriesResponseTooLargeError`, a typed `AeriesResponseDecodeError` that keeps
  the observed status, blank success bodies reported as empty results, and no
  provider detail retained for requests that carried a JSON body.
