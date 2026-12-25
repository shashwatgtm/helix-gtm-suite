# Changelog

The manifest version in `gemini-extension.json` equals the release tag. Gemini CLI installs from the Latest GitHub release.

## 1.3.2 (prepared 24 December 2026, not yet tagged or released)

Branch: `claude/gemini-suite-restart-20261224`, cut from `main` at `8b8a121` (v1.3.1).

### Merged
- PR #1 (`guard-region-scope-20261205`, `d14ea31`): Helix region scope and sectors in the five GUARD skills.
- `c15e8fe` (`codex/t26-suite-advisories-20261209`): npm advisories in the competitive intelligence skill cleared (12 packages to 0), unused Python imports and variables removed, byte order marks removed from `.cursor/mcp.json` and `.vscode/mcp.json`, `state.json` and `SESSION-LOG.md` removed, `.gitignore` added, `T26-REPORT.md` added. Its changes to `pulsemcp-submission.json` and `mcp-registry-servers/` were held back.
- `c96fb27` (`codex/fix2-suite-1-20261212`): regional and sector coverage in the five GUARD skills, CRLF aware ZIP build and archive test, new `tests/test_guard_scope.py`. Its GUARD wording supersedes PR #1 where the two overlap.

### Changed
- Updated Hono to 4.13.28 in the lockfile, rebuilt the affected skill ZIP, removed four internal files and added ignore rules for local caches and system files.
- Connector skills now match the live tool lists: `helix-mcp-craft-gtm` 10 tools (adds `scale_paid_check` and `segment_and_seat_cut_check`), `helix-mcp-craft-content` 9 tools (adds `customer_result_to_content`), `helix-mcp-impact-positioning` 9 tools (adds `impact_build_segment_message`).
- Five customer success skills (`account-health-check`, `onboarding-plan`, `qbr-prep`, `renewal-save-plan`, `upsell-and-expansion`) synced from `shashwatgtm/b2b-customer-success`.
- Repaired an earlier find and replace error in 64 skill files: "scoring scoring methodology" is "scoring rubric" again, and the banned word list in five GUARD `input-rules.md` files is restored.
- Skill ZIPs in `claude-ai-skill-zips/` rebuilt and `tests/archive-inventory.json` updated.
- Version 1.3.2 in `gemini-extension.json` and `.claude-plugin/plugin.json` (the Claude plugin file said 1.3.0).

### Unchanged
- The six connector addresses and the counts 3, 10, 9, 9, 9 and 12 (52 tools).
- `mcp-registry/`, `mcp-registry-servers/` and `pulsemcp-submission.json`.
