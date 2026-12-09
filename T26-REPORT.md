# T26 report: npm advisories and cleanup (finding M4)

Branch: `codex/t26-suite-advisories-20261209`, cut from `main` at `8b8a121`.
Date: 9 December 2026.
Status: draft on a branch. Nothing merged, published, version-bumped or changed in any listing or registry.

## Result in one view

| Check | Before | After |
|---|---|---|
| `npm audit`, critical | 2 | 0 |
| `npm audit`, high | 7 | 0 |
| `npm audit`, moderate | 3 | 0 |
| `npm audit`, low | 0 | 0 |
| `npm audit`, total packages flagged | 12 (79 advisories) | 0 |
| Tests passing (Git `core.autocrlf=true`, the setting the skill ZIPs are built with) | 151 of 151 | 151 of 151 |
| Tests passing (Git defaults on Linux) | 150 of 151 | 150 of 151 (same single failure, see Open item 1) |
| Real lint errors (pyflakes rules, Python) | 7 | 0 |
| JSON files that strict parsers reject (UTF-8 byte-order mark) | 9 | 0 |

## Where npm is used

The repository has one npm package: `skills/competitive-intelligence-market-research` (`package.json` and `package-lock.json`, an optional local MCP server, `server.js`, for that skill). The 6 hosted connectors (GTM Alpha, CRAFT GTM, CRAFT Content, IMPACT, ICP Intelligence, Revenue Enablement) are not built from this repository, so their servers are not affected by anything here.

## Advisories before and after

All 12 were cleared by moving the lockfile to patched versions inside the ranges `package.json` already allows. `package.json` is unchanged. No package was replaced and none needed a "not reachable" justification.

| Package | Severity | Direct or transitive | Advisories | Version before | Version after |
|---|---|---|---|---|---|
| proxy-addr | critical | transitive (express) | 1 | 2.0.7 | 2.0.8 |
| cross-spawn | critical | transitive (MCP SDK) | 3 | 7.0.6 | 7.1.2 |
| @modelcontextprotocol/sdk | high | direct | 6 | 1.27.1 | 1.32.2 |
| zod | high | direct | 1 | 4.3.6 | 4.6.7 |
| hono | high | transitive (MCP SDK) | 38 | 4.12.5 | 4.13.24 |
| fast-uri | high | transitive (ajv) | 12 | 3.1.0 | 3.1.9 |
| ip-address | high | transitive (express-rate-limit) | 6 | 10.1.0 | 10.7.7 |
| body-parser | high | transitive (express) | 2 | 2.2.2 | 2.4.0 |
| path-to-regexp | high | transitive (express router) | 2 | 8.3.0 | 8.4.2 |
| @hono/node-server | moderate | transitive (MCP SDK) | 4 | 1.19.11 | 2.1.11 |
| qs | moderate | transitive (express) | 4 | 6.15.0 | 6.17.1 |
| express-rate-limit | moderate | transitive (MCP SDK), flagged through ip-address | 0 own | 8.3.0 | 8.7.5 |

Other lockfile moves pulled in by the same update, none of them flagged: content-type 2.1.0 (new nested copy), es-object-atoms 1.1.2, hasown 2.0.4, iconv-lite 0.7.3, object-inspect 1.14.0, side-channel 1.1.1, side-channel-list 1.0.1, type-is 2.1.0.

`@hono/node-server` moves from 1.x to 2.x. That is the MCP SDK's own choice (it accepts `^1.19.9 || ^2.0.5`), and the server code does not use it directly.

`npm outdated` before the change reported every direct dependency as "MISSING", because `node_modules` is not committed. After the change the lockfile already holds the newest versions: @modelcontextprotocol/sdk 1.32.2, cors 2.8.6, express 5.3.0 (unchanged), zod 4.6.7.

All 93 lockfile entries still resolve from `registry.npmjs.org`.

### How the fix was checked

1. `npm audit fix --package-lock-only`, then `npm audit`: 0 vulnerabilities (also 0 with `--omit=dev`).
2. Two clean installs with `npm ci` in scratch copies, one from the old lockfile and one from the new.
3. Both servers started. The same MCP client connected to each over SSE, listed the tools and called every tool with the same inputs.
4. Result: the same 2 tools (`health_check`, `competitive_scenario`), identical input schemas and identical outputs, no tool errors. `/health` gives the same answer on both (24 scenario cards, 8 docs loaded). Public tool names, inputs and outputs are unchanged.

## Cleanup changes and why

| Change | Why |
|---|---|
| `skills/competitive-intelligence-market-research/package-lock.json` updated | Clears all 12 advisories (above). |
| `claude-ai-skill-zips/competitive-intelligence-market-research.zip`, `handcrafted-voice-audit.zip`, `sales-proposal-builder.zip` rebuilt; 3 hashes updated in `tests/archive-inventory.json` | `tests/test_archives.py` requires each ZIP to match its skill folder byte for byte. Rebuilt with `scripts/build_skill_zips.py` under `core.autocrlf=true`, which reproduces the other 46 ZIPs exactly. The co-owned optise-helix-* ZIPs were not touched. |
| `skills/handcrafted-voice-audit/scripts/voice_scan.py`: removed the unused `second_seen` variable | Lint error F841. It was set but never read; behaviour is unchanged. |
| `skills/sales-proposal-builder/scripts/extract_brand_style.py`: removed the unused `re` and `minidom` imports and the unused `text` variable | Lint errors F401 and F841. `minidom` (including the `defusedxml.minidom` import) was imported but never used. All XML parsing was, and still is, done with the standard `xml.etree.ElementTree`, so parsing behaviour and safety are unchanged. |
| `skills/sales-proposal-builder/scripts/test_extract_brand_style.py`: removed the unused `Path`, `patch` and `_extract_theme_colors` imports | Lint error F401. All 49 tests in the file still pass. |
| Removed the UTF-8 byte-order mark from `.cursor/mcp.json`, `.vscode/mcp.json` and `pulsemcp-submission.json` | Node's `JSON.parse` and other strict parsers reject these files as invalid JSON with the mark present. The content is unchanged. |
| Deleted `mcp-registry-servers/` (6 files) | Superseded by `mcp-registry/` and referenced nowhere. Three of its addresses (`craft.gtmhelix.com`, `icp.gtmhelix.com`, `revenue.gtmhelix.com`) have no DNS record, so the connectors cannot be reached there. Its server names are not in the public MCP registry (checked read-only), so no live listing points at these files. Six more BOM-marked JSON files went with it. |
| Deleted `state.json` and `SESSION-LOG.md` | Run-state files from the 25 October 2026 overnight run, which finished. No code, manifest or document reads them. |
| Added `.gitignore` (`__pycache__/`, `*.pyc`, `node_modules/`) | Running the tests creates `__pycache__` folders inside skill folders. Without this file they can be committed by accident, and that would break the ZIP check. |

### README check

Every connector address in `README.md` was called live with an MCP `tools/list` request. All 6 answered, and the tool counts match the README exactly:

| Connector | Address | README count | Live count |
|---|---|---|---|
| GTM Alpha | https://gtmalpha.gtmhelix.com/mcp | 3 | 3 |
| CRAFT GTM | https://craft-gtm.gtmhelix.com/mcp | 10 | 10 |
| CRAFT Content | https://craft-content.gtmhelix.com/mcp | 9 | 9 |
| IMPACT | https://impact.gtmhelix.com/mcp | 9 | 9 |
| ICP Intelligence | https://icp-intelligence.gtmhelix.com/mcp | 9 | 9 |
| Revenue Enablement | https://revenue-enablement.gtmhelix.com/mcp | 12 | 12 |

The total is 52 tools, as the README says. The same 6 addresses are used in `.mcp.json`, `mcp_config.json`, `.cursor/mcp.json`, `.vscode/mcp.json`, `gemini-extension.json`, `.claude-plugin/plugin.json` and `mcp-registry/`. The install commands name files that exist (`gemini-extension.json`, `.claude-plugin/`, `skills/`). The README needed no change.

## Tests before and after

Suite run: `tests/` plus the three skill test files (`optise-helix-race-audit`, `optise-helix-fitq-audit`, `sales-proposal-builder`), all 151 tests in one run. `--import-mode=importlib` is needed because two of the files share a name.

| Run | Before (main, 8b8a121) | After (this branch) |
|---|---|---|
| Git `core.autocrlf=true` | 151 passed, 0 failed (162 subtests passed) | 151 passed, 0 failed (162 subtests passed) |
| Git defaults on Linux | 150 passed, 1 failed (`test_archives`) | 150 passed, 1 failed (`test_archives`) |

The same 151 test IDs ran before and after, and every test that passed before still passes. There are 7 warnings, the same before and after (see Open item 3).

## Left open, with the reason

1. **`tests/test_archives.py` depends on how Git handles line endings.** The skill ZIPs contain Windows line endings. The test builds its comparison with `git archive`, so it passes only where Git converts line endings (`core.autocrlf=true`, the Windows default) and fails on Linux or macOS defaults. This was already the case before T26. It was not changed, because the fix changes what the test checks. It needs one decision: either normalise line endings inside the test, or pin them with a `.gitattributes` file and rebuild all ZIPs.
2. **`skills/competitive-intelligence-market-research` was changed only where T26 requires it.** `SESSION-MEMORY-FOR-CLAUDE.md` says the 5 older standalone skills, this one included, are not to be modified until a background check on their origin and external links is complete. The lockfile had to change, because it is the only npm package in the repository and the source of every advisory. The rest of the folder was left as it is: `server.js` keeps 6 unused constants (`ROLE_VALUES`, `JTBD_VALUES`, `VERTICAL_VALUES`, `STAGE_VALUES`, `GEO_VALUES`, `ICP_VALUES`, ESLint `no-unused-vars`), and the dead file `server.placeholder.backup.js` is still there. Both can go once that check is done.
3. **Python deprecation warning in `extract_brand_style.py` line 239.** `sp.find(...) or sp.find(...)` tests an XML element's truth value. A future Python release will change what that means. It was left as it is, because changing it can change which shape properties are read. It needs a separate fix with a test that covers an empty `p:spPr` element.
4. **Tool counts in `mcp-registry/` descriptions are out of date.** `craft-gtm.server.json` says 8 tools (10 live), `craft-content.server.json` says 8 (9 live), `impact.server.json` says 8 (9 live). This text feeds registry listings, so it was not changed here. Listing changes are the owner's yes.
5. **Copies of these skills held elsewhere.** If `handcrafted-voice-audit` or `sales-proposal-builder` are synced into this repository from another repository, that source needs the same lint fix, or the next sync will bring the 7 lint errors back.
6. **README line not checked.** The Antigravity command `/plugin install helix-gtm-suite@antigravity-plugins-official` could not be checked from a cloud container. All other README addresses and commands were checked as described above.
7. **Style-only lint findings.** A broad Ruff rule set (import order, regex aliases and similar) reports about 180 style findings across the Python files. They are not errors, and the repository has no lint configuration that asks for them, so none were changed.

## Not done, by rule

No merge to `main`, no pull request, no `npm publish`, no released version bump, and no listing or registry change.
