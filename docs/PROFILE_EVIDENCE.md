# Evidence behind the profile
Reviewed 21 December 2026. This is a source/documentation review, not an independent security audit or test-suite rerun.

- PrepStack source snapshot: 194d5a7deb26704efc743d95df4c089202bbaa8d
  - docs/research/SCALING_REPORT.md: 24 → 122 req/s at 100 concurrent requests, one run each, 12-core laptop, in-memory MongoDB. The result is about 5.1×, not deployed-host capacity.
  - TESTING.md: local server 1,214 tests and client 218 unit tests reported passing on 19 December 2026. Retained as historical results.
  - planGenerator.js: deterministic inputs; base day budget 70% new work, 15% review, 15% slack.
  - analyzer.service.js: code checks model evidence and computes weighted scores.
- InForge snapshot: 6ae2e27ef6ad14a8cc4edc70d9a2093a3ad7eddb
  - README measured-performance table: approximately 16-second live Gmail sync, 4 October 2026.
  - safetyEngine.service.js: allow/deny/review decisions; configurable default confidence threshold 0.9. Model confidence is not measured classification accuracy.
  - actions.service.js and classify.worker.js: rule enforcement, internal state concurrency checks and asynchronous workers. No universal exactly-once claim is made.
- VaultDrive snapshot: 38f6d8e5795f48d0f4dde40f5f58c73d6342c221
  - file.controller.js: signed upload reservations, provider metadata validation and confirmation under a user lock; completed records are returned on retry.
  - Prisma schema and current docs establish PostgreSQL/Prisma rather than the outdated MongoDB text in the former profile.
- mindMesh snapshot: bb747cefc5b64d4fc81ff9973c9c6d053eaf2fd2
  - canvas.socket.js, ai.service.js and ARCHITECTURE.md support the concise collaboration description.
  - Architecture docs explicitly list remaining hardening work. The profile does not claim guaranteed uptime or complete security.

Project screenshot inputs came from public/assets/ in SahilSameer18/portfolio-2. They represent the portfolio's project previews, not a guarantee that every deployed screen remains identical. The core artwork was generated specifically for this profile.

Evidence links in README.md are pinned to the audited snapshots. Product source/demo links point to the current projects.
