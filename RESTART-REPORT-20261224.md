# Gemini suite restart report, 24 December 2026

Branch: `claude/gemini-suite-restart-20261224`. Status: pushed branch only. No tag, no GitHub release, no publish, no merge into `main`, no pull request, no listing or registry change.

## 1. Base

`main` was at `8b8a121` (v1.3.1, "Add 400x400 Helix logo for directory listings"), as expected, so the run went ahead. Tags present: v1.2.0, v1.3.0, v1.3.1.

## 2. Merges and conflicts

| Order | Source | Result |
|---|---|---|
| 1 | PR #1 head, `guard-region-scope-20261205` at `d14ea31` (draft, open) | Merged cleanly as `bfb4bcc`. |
| 2 | `c15e8fe` (`codex/t26-suite-advisories-20261209`) | Merged cleanly as `e0969ba`, with two parts held back (below). |
| 3 | `c96fb27` (`codex/fix2-suite-1-20261212`) | 16 conflicts, resolved as `5c9dc09`. |

Held back from `c15e8fe`, and why:
- `pulsemcp-submission.json` (byte order mark removal) and the deletion of `mcp-registry-servers/` (6 files). Tonight's instructions say not to edit the directory pack files (`mcp-registry` files and `pulsemcp-submission.json`), so these stay as they are on `main`. Everything else in `c15e8fe` is in: lockfile update (12 flagged packages to 0), lint fixes in `voice_scan.py`, `extract_brand_style.py` and its test, byte order marks removed from `.cursor/mcp.json` and `.vscode/mcp.json`, `state.json` and `SESSION-LOG.md` deleted, `.gitignore` added, `T26-REPORT.md` added, 3 ZIPs rebuilt.

Conflict resolutions in the `c96fb27` merge:
- `skills/guard-*/references/operating-principles.md` and `operating-principles-cont.md` (10 files): took the `c96fb27` text. It covers every point PR #1 makes (six regions; Africa limited to North Africa, Nigeria and Kenya; the United States only for North America; "all EU" read as a question about countries; healthcare and health technology out of scope; EU instruments named by country; UK GDPR, the DPDP Act and the UAE PDPL as examples) and adds the Western Europe country list, the Norway and Switzerland checks and the HARD STOP gate rewording. `tests/test_guard_scope.py` from `c96fb27` asserts this wording, so the PR #1 wording would fail it. One PR #1 detail is not kept: its list of example trade publications (American Banker, Supply Chain Dive, Adweek); `c96fb27` replaces it with a general description.
- `claude-ai-skill-zips/guard-*.zip` (5 files) and the 5 matching hashes in `tests/archive-inventory.json`: took the `c96fb27` side, since the ZIPs must match the chosen text. The hashes added by `c15e8fe` for 3 other ZIPs were kept. Later ZIP rebuilds replaced all of these hashes again (section 4).

`c96fb27` also changes `scripts/build_skill_zips.py` and `tests/test_archives.py` to build and check with `core.autocrlf=true` on every OS. That settles T26 open item 1: the archive test now passes on Linux with Git defaults.

## 3. Tool counts

Sources: the repository's README and GEMINI.md, the connector READMEs in `shashwatgtm` (read through public clones), and a live MCP `tools/list` call to each hosted connector on 23 December 2026 (UTC).

| Connector | Expected | Live `tools/list` | Connector repo README | Suite docs and manifests before | After |
|---|---|---|---|---|---|
| GTM Alpha | 3 | 3 | not readable (`gtm-alpha-mcp-server` not found or private) | 3 | 3 |
| CRAFT GTM | 10 | 10 | 9 (table checked 17 Nov) | 10, but `helix-mcp-craft-gtm` skill said 8 | 10 everywhere |
| CRAFT Content | 9 | 9 | 8 (table and text) | 9, but `helix-mcp-craft-content` skill said 8 | 9 everywhere |
| IMPACT | 9 | 9 | 8 (heading text and table) | 9, but `helix-mcp-impact-positioning` skill said 8 | 9 everywhere |
| ICP Intelligence | 9 | 9 | 9 | 9 | 9 |
| Revenue Enablement | 12 | 12 | 12 | 12 | 12 |
| Total | 52 | 52 | | 52 | 52 |

`gemini-extension.json`, `GEMINI.md`, `README.md`, the Antigravity `plugin.json`, `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json` already agreed (52 tools, 3, 10, 9, 9, 9, 12). The files that disagreed were the skills that `skills.sh` installs. Changes:
- `skills/helix-mcp-craft-gtm/SKILL.md`: 8 to 10 tools; added `scale_paid_check` and `segment_and_seat_cut_check` to the tool list.
- `skills/helix-mcp-craft-content/SKILL.md`: 8 to 9 tools; added `customer_result_to_content`.
- `skills/helix-mcp-impact-positioning/SKILL.md`: 8 to 9 tools; added `impact_build_segment_message`.

Not confirmed from a repository: GTM Alpha (its source repo could not be read; live count and suite docs agree on 3). The CRAFT GTM, CRAFT Content and IMPACT repository READMEs lag the live servers and need their own update.

Directory pack files, left unedited as instructed:

| File | GTM Alpha | CRAFT GTM | CRAFT Content | IMPACT | ICP | Revenue |
|---|---|---|---|---|---|---|
| `mcp-registry/*.server.json` description | 3 | 8 | 8 | 8 | 9 | 12 |
| `mcp-registry/*.server.json` version | 1.0.0 | 2.2.23 | 2.2.22 | 2.2.18 | 1.2.25 | 1.0.0 |
| `pulsemcp-submission.json` | 3 | 8 | 8 | 8 | 9 | 12 |
| `mcp-registry-servers/*.json` | no count, version 1.2.0; `craft.gtmhelix.com`, `icp.gtmhelix.com` and `revenue.gtmhelix.com` hosts have no DNS record (per T26) | | | | | |

## 4. Skills

The suite bundles 55 skill folders. 35 have a source copy in `gtm-claude-skills` (`a4624e9`) or the `b2b-*` plugin repos read tonight: `b2b-customer-success` (`4bdee97`), `b2b-deal-execution` (`4bf242f`), `b2b-events-pr-and-launches` (`6307b08`), `b2b-icp-and-customer-insight` (`108917d`), `b2b-personal-branding` (`c530991`), `b2b-research-market-and-account` (`44a1b78`), `b2b-sales-enablement` (`d61bec9`). The suite copies were last synced on 5 November; the sources changed on 19 to 21 November. The suite copies are adapted by design: `references/` paths rewritten for a standalone folder, shared reference files copied in, a security section appended and a byte order mark. The comparison below ignores those adaptations.

Versions: wherever both sides state one, they match (1.0.0 for `gtm-motion-picker`, `positioning-and-messaging`, `prompt-improver`, `competitive-intelligence`, `meeting-prep-debrief`, `sales-proposal-builder`). The other source skills state no version on either side.

| Skill group | Difference after ignoring adaptations | Action |
|---|---|---|
| `gtm-motion-picker`, `positioning-and-messaging`, `prompt-improver` and the 4 deal execution skills (`deal-review-and-close-plan`, `discovery-and-buying-group`, `negotiation-and-champion`, `sales-sequences`) | One blank line | None needed |
| `account-health-check`, `onboarding-plan`, `qbr-prep`, `renewal-save-plan`, `upsell-and-expansion` | 3 lines per file in `SKILL.md`, `health-scoring-model.md` and `input-rules.md`, all damaged by an earlier find and replace ("scoring scoring methodology"; banned word list turned into "use", "open", "examine") | Synced from source, adaptations kept |
| Events (4), ICP (5), research (4), `competitive-intelligence`, `meeting-prep-debrief`, `sales-proposal-builder`, `handcrafted-voice-audit` | 22 to 231 changed lines each, plus new method files in the source (for example `text-check-method.md`, `pmf-score-method.md`, `claims-scan-method.md`, `brand-style-method.md`). The sources swap suite scripts for method files, change "English only at v1" to "English by default", and use `${CLAUDE_PLUGIN_ROOT}` paths that do not work in a standalone skill folder | Not synced: this is a content and policy change for the owner, not a plain refresh |
| `personal-branding-authority`, `newsletter-creation-curation` | More than 500 changed lines each | Not synced; also on the hold list in `SESSION-MEMORY-FOR-CLAUDE.md` |

The same find and replace damage was in shared reference files across the suite. "scoring scoring methodology" was changed back to "scoring rubric" (the wording in the source `operating-principles.md`), and the banned word list in the five GUARD `input-rules.md` files was restored: 64 files in all. One damaged file was left alone because it is co-owned: `skills/optise-helix-fitq-audit/SKILL.md`.

Every changed skill ZIP was rebuilt with `scripts/build_skill_zips.py` (49 ZIPs; the 6 co-owned optise-helix ZIPs are not built by the script). `--check` reports 49 of 49 matching.

## 5. Version

`gemini-extension.json` 1.3.1 to 1.3.2. `.claude-plugin/plugin.json` 1.3.0 to 1.3.2 (it had fallen behind). The Antigravity `plugin.json` and `marketplace.json` state no version. `mcp-registry/` versions are per connector and were not touched. `CHANGELOG.md` added with a 1.3.2 entry. No tag created.

## 6. Validation

| Check | Result |
|---|---|
| `python3 -m pytest -q tests` after each merge and change | 7 passed, 5 subtests passed, every time |
| Full suite: `pytest --import-mode=importlib tests` plus the race audit, FITq audit and sales proposal builder tests | 152 passed, 167 subtests passed, 7 warnings (the deprecation warning noted in T26), exit 0 |
| `python3 scripts/build_skill_zips.py --check` | 49 matching, 0 out of date, exit 0 |
| `gemini extensions validate .` with Gemini CLI 0.74.1 installed by npm into a scratch folder with a throwaway HOME (no account, no install) | "successfully validated", exit 0, with 6 warnings: each server uses the deprecated `httpUrl`, and the CLI suggests `url` with `"type": "http"` |
| Every tracked JSON file parses | 0 failures |
| Paths the manifest names | `GEMINI.md` exists. `GEMINI.md` itself names `references/operating-principles.md` (exists) and `references/plugin-specific-rules.md` (missing at the root; this was already so on `main`) |

## 7. Commands and exit codes

| Command | Exit |
|---|---|
| `git fetch origin` | 0 |
| `git checkout -b claude/gemini-suite-restart-20261224 main` | 0 |
| `git merge --no-ff origin/guard-region-scope-20261205` | 0 |
| `git merge --no-ff --no-commit c15e8fe`, then `git checkout HEAD -- pulsemcp-submission.json mcp-registry-servers` and commit | 0, 0, 0 |
| `git merge --no-ff --no-commit c96fb27` | 1 (16 conflicts) |
| conflict resolution, `pytest tests`, commit | 0, 0, 0 |
| `git clone --depth 1` of 5 connector repos and 8 skill repos (read only) | 0 each; `gtm-alpha-mcp-server` and `b2b-gtm-fractionalcmo` could not be reached |
| `curl` MCP `tools/list` to 6 hosted connectors | 0 each |
| `python3 scripts/build_skill_zips.py` (3 runs) | 0; one earlier run was cut off by a broken pipe from `head` and rerun |
| `git push -u origin claude/gemini-suite-restart-20261224` | 0 |
| `npm install @google/gemini-cli` (scratch folder) | 0 |
| `gemini extensions validate /home/user/helix-gtm-suite` | 0 |
| `pytest` full suite | 0 |

## 8. What a v1.3.2 release would need

1. Owner review of this branch, then a merge into `main` (draft PR #1 can then be closed as included).
2. Decide on `httpUrl`. Gemini CLI 0.74.1 now marks it deprecated. The 1.3.1 rule was to use only `httpUrl` and `description`; changing to `url` with `"type": "http"` is a separate decision and should be checked against the gallery.
3. Tag `v1.3.2` on the merged `main` commit, so that the tag matches the manifest version, and publish a GitHub release marked Latest so Gemini picks it up.
4. Optional before release: decide on the held back directory pack cleanup (`pulsemcp-submission.json` byte order mark, `mcp-registry-servers/` removal) and the stale counts in `mcp-registry/` and `pulsemcp-submission.json` (CRAFT GTM 8 not 10, CRAFT Content 8 not 9, IMPACT 8 not 9). These feed listings and need the owner's yes.
5. Optional: sync the remaining stale skill copies (section 4), which needs a decision on the language rule, scripts versus method files, and path style.
6. Optional: add `references/plugin-specific-rules.md` at the root or change the line in `GEMINI.md` that names it.
