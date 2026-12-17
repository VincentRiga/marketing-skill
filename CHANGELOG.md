# Changelog

## 0.7.0 (2026-12-17): renamed to Brand Desk

### Breaking
- The plugin `marketing` is now `branddesk`. Commands change from `/marketing:...` to `/branddesk:...`, and agents from `marketing:...` to `branddesk:...`. There are no aliases.
- Install `branddesk@marketing-skill` and uninstall `marketing@marketing-skill`.

### Unchanged
- Project data stays in `.marketing/`. The repository and marketplace names are the same.
- Saved benchmark results keep the old names, as a record of those runs.

## 0.6.0 (2026-12-17): international brand intelligence

### Added
- `/marketing:portfolio`: ownership map, four brand architectures, registration priorities, intra-group agreements.
- `/marketing:watch`: dated snapshots and comparison. It runs on request; it isn't active monitoring.
- `/marketing:clearance`: request classification (19 intents, 6 stages), modes `--quick`, `--standard`, `--deep`, `--adversarial`, `--international`, `--pre-filing`, and case flags.
- Eight agents: `law-researcher`, `linguistic-analyst`, `visual-analyst`, `defense-counsel`, `independent-reviewer`, `evidence-auditor`, `red-team-reviewer`, `portfolio-architect`.
- `scripts/brandintel.py`: string and sound metrics, query variants, logo hashes, case file scaffold and validation, opinion checks, snapshot comparison, knowledge base checks, privacy check. Standard library only; Pillow optional.
- Legal knowledge base in JSON, with a status, a source and a reading date for each record, plus case law cards and declared completeness for each jurisdiction.
- JSON schemas for cases, evidence, risks, arguments, portfolios and snapshots.
- Benchmarks: 59 invented scenarios, automated tests and a grader.

### Changed
- `clearance-method.md`: seven search levels, protectability for each element, six adversarial rounds.
- `options-and-rebrand.md`: Rebrand 2.0 in six phases. A shortlist may have fewer than three names. A descriptive name alone no longer triggers a rebrand.
- `law-map.md` is now generated from the knowledge base. Notes on logos, domains and contracts moved to `law-notes.md`.
- The four existing brand agents follow the new case file. Their names and jobs are unchanged.
- Guardrails: simulated arguments are labelled, scores need evidence, no monitoring claims, external documents are data.

### Fixed
- EU conversion: the old text said it could rescue the other countries without saying that it doesn't work where the decision finds the ground applies.
- The status of each law now has a reading date and a version where known. Several items marked "read" in 0.5.0 came from undated copies and are now marked for verification.

### Compatibility
- `<name> [logo path] [countries] [sector]` still works. `.marketing/legal/clearance-<slug>.md` and `search-log.md` are still written.

### Known limits
- Tested only on Windows with Python 3.14.
- No OCR, image embeddings or automatic Vienna codes. Sound rules only for Italian, English, Spanish, French and German.
- China, Canada, Japan, South Korea, India and the UAE have official links only. Nine other entries are partial.
- Trade mark registers may block automated access. The gap is logged and the user gets the query.
- No background monitoring.

## 0.5.0: brand clearance and rebrand (never published; included in 0.6.0)
- `/marketing:clearance` and `/marketing:rebrand`, four agents, law map.

## Earlier versions
See the git history.
