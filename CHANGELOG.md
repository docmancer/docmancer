# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]
### Fixed

- On Windows, managed-block, canonical-memory, and context writes no longer fail when syncing the parent directory. File flushes and same-directory replacement remain in place.

## [0.9.17] - 2026-08-13
### Fixed

- **Personal Sync connection no longer crashes after browser approval.** The local app now correctly returns the pending-approval state when no recovery kit was supplied, so the pairing or recovery flow can continue normally.

## [0.9.16] - 2026-08-11
### Added

- **Personal Sync can be paused without forgetting a device.** `docmancer cloud pause` stops transfer while retaining the resumable device identity, workspace key, and Cloud session.
- **Ask can answer and prepare a memory change in one turn.** Provider-backed Ask semantically separates read, mutation, and mixed intent, searches up to four bounded query variants, returns a grounded answer for the read part, and prepares at most one complete-file proposal for explicit approval.
- **Memory actions verify their requested outcome.** After an approved create, edit, pin, move, duplicate, trash, restore, or canonical exclusion, Docmancer re-reads the affected state and reports whether the expected postcondition was satisfied instead of treating a completed write as proof of success.

### Changed

- **Cloud disconnect now means disconnect.** `docmancer cloud disconnect` revokes the current registration, removes local Cloud metadata and keyring credentials, and leaves local memory, the remote encrypted workspace, and its subscription unchanged.
- **Clear is explicitly local.** `docmancer clear` now describes its actual scope as local memory indexes, models, and caches. It continues to preserve Cloud identity so a local rebuild cannot create a duplicate pending device.
- **Partial evidence produces a useful partial answer.** Retrieval sufficiency remains explicit metadata, but a weak or incomplete evidence bundle no longer becomes a generic pre-provider refusal when it can still support part of the answer.
- **Canonical forget requests preserve their evidence.** Natural-language requests to stop surfacing a project or topic strengthen the canonical exclusion rules, rebuild generated Shared Memory, and leave repositories and agent-owned source memory untouched.

### Fixed

- **Cloud approval no longer sends local-web users around the onboarding loop.** The local app opens the hosted approval page with its eight-character code already filled in, preserves that code through sign-in, and waits for the same authorization attempt to finish.
- **Large canonical files recall the relevant section.** Query-sensitive excerpts replace arbitrary leading slices, so a matching decision near the end of a generated file can still reach Ask within the token budget.
- **Expected Cloud connection outcomes are clean.** Cancellation and authorization timeout are reported as normal bounded outcomes instead of noisy background-job tracebacks.

## [0.9.15] - 2026-08-09
### Added

- **Development-preview agent backup and restore for Claude Code and Codex.** `docmancer backup` previews a secret-stripped inventory before creating an encrypted local archive, while `docmancer restore` verifies the archive, requires project mapping where needed, skips identical files, and quarantines divergent history instead of overwriting it. Optional Cloud snapshots use the same encrypted archive format and deduplicate encrypted chunks.
- **Reviewed transcript consolidation.** `docmancer consolidate` finds durable candidate decisions and constraints in Claude Code and Codex histories, preserves source evidence, and requires an explicit review and approval before it writes a memory atom. An optional configured provider receives only bounded redacted candidate spans.
- **Read-only Personal Sync estimates.** `docmancer cloud estimate` calculates the next encrypted upload, including queue state, encryption overhead, request batching, and plan limits, without queueing or sending data.
- **Workspace-key rotation.** `docmancer cloud rotate-key` prepares replacement device and recovery wrappers for an approved workspace key rotation. It refuses to rotate while an agent-backup migration would make historical snapshots unsafe.

### Fixed

- **Local SQLite connections close reliably.** Stores now share a connection helper that closes file descriptors after use, preventing a long-running local app from exhausting its file limit.
- **Passive local actions do not unlock the operating-system keyring.** Cloud credentials are read only for an explicit Cloud action, while the status command can perform an explicit keychain check when needed.

## [0.9.14] - 2026-08-05
### Added

- **Personal Sync now has a complete first-machine to VPS journey.** `docmancer cloud connect` creates the first encrypted workspace, self-tests and displays a one-time version 2 recovery kit, queues the existing machine-wide Shared Memory tree, and starts the first encrypted transfer automatically. On a VPS or another machine, the same command shows a four-word pairing code. A connected machine can approve that code, after which rerunning connect on the new machine retrieves its wrapped workspace key and memory.
- **Recovery can approve a replacement device without a surviving machine.** Version 2 recovery kits derive separate workspace-wrapping and device-approval signing keys. `docmancer cloud connect --recover` keeps the secret local, creates a five-minute approval bound to the exact pending device, and lets the service verify the public signature without receiving plaintext memory or the recovery secret.

### Changed

- **Cloud onboarding is simpler and secure by default.** First-device recovery self-testing and initial sync are automatic, four-word pairing replaces manual fingerprint comparison for the normal second-device path, and recovery commands remain advanced diagnostics rather than setup gates.
- **Machine-wide Shared Memory now syncs independently of project paths.** A newly connected VPS receives `~/.docmancer/tree` even when its checkout paths differ. Project trees remain portable through their existing project mapping.
- **Cloud status, local workbench screens, CLI help, installed skills, README, and wiki explain the same journey.** `cloud connect` is the normal onboarding command, while `cloud sync` is an explicit retry or later push and pull command.

### Fixed

- **The first encrypted upload has a bounded setup window.** The provisional workspace accepts the initial encrypted transfer before a paid entitlement is established, so browser authorization can complete the local setup without a separate billing race.

## [0.9.13] - 2026-08-05
### Changed

- **The Python upper bound was removed, so `requires-python` is now `>=3.11`.** The old `<3.14` cap meant a plain `pipx install docmancer` failed outright on any machine whose default `python3` was 3.14, because pip rejected every published version and reported no matching distribution. The cap was inherited caution rather than a real incompatibility: the full test suite passes on 3.14, and the optional `[embeddings-heavy]` path resolves and imports there too (fastembed, onnxruntime, and qdrant-client all publish 3.14 wheels). Installing no longer needs `--python python3.13`, and the CI matrix now runs 3.11, 3.12, 3.13, and 3.14 so the supported range is enforced rather than assumed.
- **`uv` is documented as an install option alongside `pipx`.** `uv tool install docmancer` puts the CLI in its own isolated tool environment, the same shape pipx provides. Note that `uv pip install` is not equivalent, because it installs into whichever virtualenv is currently active.

- **BREAKING: the three prefixed MCP tools were renamed.** `docmancer_memory_search` is now `search_evidence`, `docmancer_docs_search` is now `search_docs`, and `docmancer_memory_status` is now `evidence_status`. They were the only tools carrying a `docmancer_` prefix, and `docmancer_memory_search` sat one word-order away from `search_memory` while querying an entirely different store, which is the worst possible case for a model choosing between them. The surface now follows two conventions with no prefixes: `<verb>_<noun>` performs an operation, `<noun>_<noun>` returns a named report. Any client calling the old names must update; the tool count is unchanged at 20.
- **BREAKING: alias parameters were removed.** `path`, `content`, `target`, `memory_id`, `hash`, `new_path`, and the `query`/`budget` spellings on `ask_memory` are no longer accepted. Roughly a third of the exposed parameter surface was duplicate spellings, and reconciling them at runtime forced every genuinely required argument to be declared optional, so nine tools advertised nothing as required. Canonical names are now the only spelling, required arguments are typed as required, and a missing or misspelled one fails as a protocol-level schema error instead of an error payload the model has to parse.
- **Every MCP tool description now explains its own parameters, siblings, and return shape.** Parameter descriptions already existed in the JSON Schema, but agents read the description string far more reliably, and tools like `search_docs` shipped a single sentence covering neither their arguments nor how they differed from `search_memory`. Each of the 20 descriptions now states its purpose, side effects and cost, when not to use it and what to use instead, what each parameter means, and what comes back. A new test asserts that every parameter is named in its tool's description, so this cannot silently regress.
- **Tools declare titles, behavioural annotations, and enums.** All 20 now carry a human-readable title; the three renamed tools gained the `readOnlyHint`/`destructiveHint`/`idempotentHint`/`openWorldHint` annotations they previously lacked entirely. Closed value sets are now real schema enums rather than prose: canonical `section` (with pin and unpin correctly excluding the self-describing section), `scope`, `authority`, `ask_memory` `mode`, and `decision_timeline` `operation`.

## [0.9.12] - 2026-08-04
### Fixed

- **MCP tools describe every input parameter.** FastMCP derives JSON Schema parameter descriptions from `Annotated` type metadata rather than function docstrings. All 20 packaged tools now publish descriptions for every parameter, including shared project paths, aliases, safety hashes, result limits, and recall options. A schema regression test prevents future tools or parameters from returning undocumented inputs.

## [0.9.11] - 2026-08-04
### Changed

- **The MCP SDK is now a core dependency.** `pip install docmancer` gives a working `docmancer mcp serve` with no extra to remember. The `[mcp]` extra is retained as a no-op alias, so existing `pip install "docmancer[mcp]"` instructions keep resolving.

### Fixed

- **Cloud API endpoints are validated before connecting.** Remote Cloud URLs must use HTTPS, and URLs with embedded credentials, query strings, or fragments are rejected. Local loopback HTTP remains supported for development.
- **The MCP Registry manifest is publishable.** `server.json` had a description over the registry's 100-character limit, pointed at the wrong GitHub organisation, and declared `runtimeArguments` in a bare-string form the schema rejects. It now carries a schema-valid `packageArguments` launch contract, the correct repository, and the `mcp-name` ownership marker the registry reads from the published PyPI description. `docmancer package-check` gained assertions for each of these so the manifest cannot drift back.

## [0.9.10] - 2026-08-02
### Fixed

- **Natural-language Shared Memory retirement is now safe and explicit.** Ask recognises requests to hide, exclude, suppress, retire, shelve, or stop surfacing inactive material from Shared Memory. It prepares a narrow canonical-exclusions proposal instead of attempting to delete repositories, agent-owned source memory, or generated canonical sections.

## [0.9.9] - 2026-08-02
### Added

- **Recovery-key controls in the local app.** Cloud settings can create or replace a recovery key, display it once, and optionally verify it. Failed hosted-wrapper uploads are reported clearly, so a newly displayed key is not mistaken for a key that can recover another machine.

### Changed

- **Cloud setup is one state-aware settings surface.** Pending devices, approved devices, local key availability, recovery, billing, device approval or revocation, Team status, and remote-data controls now remain visible in the relevant state. Retired `/sync`, `/devices`, and `/team` routes redirect to that surface.
- **Recovery is created by default when a device connects.** Pending devices receive the key only after approval makes a workspace key available, and verification remains optional rather than a setup blocker.
- **Generated Shared Memory rewrites are safer.** Ask recognises requests to streamline, simplify, or shorten a generated section and offers a concise preserved pinned note instead of replacing evidence that a refresh would overwrite.

### Fixed

- **A local reset preserves Cloud identity metadata.** `docmancer clear` now leaves the local Cloud connection metadata and OS-keyring credentials in place, preventing accidental duplicate pending-device registration. `docmancer cloud disconnect` remains the explicit way to remove that link.
- **Cloud status explains pending registration.** The CLI now distinguishes a registered device awaiting approval from a disconnected machine and reports whether the local device identity and workspace key are available.
- **The agent-connection warning is dismissible.** The home-page warning stays hidden until its underlying connection state changes.

## [0.9.8] - 2026-07-31
### Changed

- **Cloud status is readable by default.** `docmancer cloud` and `docmancer cloud status` now summarise connection, recovery, queue, cursor, and the next local action instead of printing raw fields. `--json` remains available for automation.
- **Public memory language is device-neutral.** README, wiki, CLI help, and installed agent templates now describe Shared Memory as machine-wide rather than laptop-wide.

## [0.9.7] - 2026-07-31
### Removed

- **The team memory scope and its commands.** Shared team memory is a hosted product concern rather than a local capability, so the OSS package no longer ships a purpose-built team path. `docmancer memory promote --team`, the `docmancer memory team` group with its `import` and `export` subcommands, `docmancer memory share`, and the `memory_promote` MCP tool are gone, along with the `team` value for `--scope` across the memory commands.
- **The `team` scope and audience in the memory model.** Records now use only `global` and `project` scopes and a `personal` audience. The built-in `team-standards` and `team-project` context packs are no longer created.

### Changed

- **Context ranking is simpler.** With the team audience removed, pack ordering is project context first, then global context. Approved records that previously ranked above personal context by virtue of a team audience no longer do.
- **Direct Markdown edits apply immediately.** Editing, removing, or resetting canonical memory no longer routes through a review proposal, because the audience that required review no longer exists. Distillation proposals and their review flow are unchanged.

### Fixed

- **Records written by earlier releases keep working.** A record carrying a `team` scope or audience is downgraded to `project` and `personal` when it is read, rewritten in place on the next sync, and logged once. Files stay where they are, including any committed under a repository's `.docmancer/memory`, and no record is dropped, because that content belongs to the user.
- **First Personal Sync includes existing harvested memory.** Connecting a device now queues the existing graph projection as well as curated records, so the first encrypted upload does not silently omit agent memory already indexed on that machine.
- **Local Team-file approval does not imply publication.** A complete-file approval remains local until the hosted Team lifecycle can enforce separate encryption domains, membership, and publication state end to end.

## [0.9.6] - 2026-07-30
### Fixed

- **Large first-time Personal Sync uploads.** Tree-head updates now use one SQLite transaction rather than opening the sync database once per memory file, so an initial device sync can queue a large Shared Memory tree reliably.
- **Oversized encrypted upload requests.** Outbox pushes now stay below both envelope-count and request-byte limits, preserving the durable queue when one revision is too large to send safely.

## [0.9.5] - 2026-07-30
### Added

- **Approved Shared Memory actions from Ask.** A memory request can now produce one complete, hash-guarded file proposal in the CLI or a saved web conversation. The proposal shows the full change and can only be applied through an explicit approval action. Non-interactive CLI use requires `--apply`, temporary chats stay read-only, and a later "yes" message cannot apply an earlier proposal.
- **Action history for saved conversations.** The local Ask history records pending, applied, cancelled, and conflict outcomes so the workbench can safely resolve each proposal once.

### Changed

- **Clearer agent-delivery status.** Shared Memory now distinguishes automatic recall, on-demand installed skills, and managed projections instead of implying every connected agent receives one fixed projection file.
- **More precise public command guidance.** CLI help, installed skills, README, and wiki material now describe current Shared Memory, MCP, retrieval-profile, provider, and Qdrant command behavior consistently.

### Fixed

- **Shared Memory modal layout.** The add-memory dialog now keeps its explanatory subtitle clear of the divider.
- **Temporary Ask status is truthful.** A completed temporary chat now confirms that its answer was not saved, instead of showing the saved-conversation message.
- **Workbench interaction polish.** Cloud actions no longer touch, opening a Shared Memory file gives immediate feedback, the Ask composer no longer stacks competing borders and shadows, and the conversation-deletion confirmation clearly names what is removed and what remains unchanged.

## [0.9.4] - 2026-07-29
### Added

- **Shared Memory replaces the generated Context workbench.** The local app now shows the real machine-wide and project Markdown trees, their opinionated folder scaffold, file provenance, stable addresses, agent connection state, and the exact bounded projection prepared for each agent. Machine memory uses `profile/`, `principles/`, `projects/`, and `shared/`; project memory uses `decisions/`, `constraints/`, `workflows/`, and `lessons/`.
- **Safe canonical scaffold migration.** Existing top-level canonical files move into the new machine scaffold without changing their `docmancer://memory/...` identities or overwriting an existing destination. New project trees start with the standard folders and a lightweight `overview.md`.
- **Explicit local and scale retrieval profiles.** `docmancer setup --profile local` keeps the zero-daemon Model2Vec and sqlite-vec path. `--profile scale` configures Qdrant, FastEmbed dense embeddings, sparse SPLADE retrieval, hybrid fusion, and SQLite-only extracted content for larger corpora. Status reports the selected profile, vector backend, embedding provider, source versions, unit revisions, and index-job state.
- **Versioned retrieval data model.** Sources now have stable identities and immutable content versions. Documents, retrieval units, and unit revisions have separate stable identifiers, lifecycle state, and project, scope, and kind filters. Changed sources update only affected lexical rows and vector points; unchanged versions are no-ops.
- **Token-aware structural chunking.** Markdown, prose, code, and tables use token budgets with stable structural boundaries. Oversized content is split losslessly, and memory-atom identity no longer depends on line numbers.
- **Bounded embedding pipeline.** Vector synchronization streams sections in bounded batches, prunes stale vectors incrementally, and stores new cache entries in one WAL-mode SQLite database instead of one file per vector. Existing file-cache entries remain readable.

### Changed

- **Ask keeps AI generation but drops request-time maintenance.** Normal Ask retrieves from the latest committed index and calls the configured answer provider by default. It does not scan files, rewrite indexes, or reconcile canonical memory. `--fresh` explicitly waits for changed sources before answering.
- **Web startup and navigation no longer block on corpus maintenance.** The static shell and local session render before runtime initialization. Changed-source refresh and Library indexing run in the background with visible activity messages. Library and Shared Memory keep their last valid snapshots usable while the background work finishes.
- **Shared Memory uses stale-while-revalidate snapshots.** Returning to the page reuses browser-session and runtime snapshots immediately, refreshes the file tree and agent-delivery panels independently, and invalidates caches after real memory or integration mutations.
- **AI Context distillation is batched and parallel.** Several independent topics share one structured provider request, bounded requests run concurrently, unchanged topic outputs come from the per-cluster cache, and a failed batch falls back locally without discarding completed work. Stable cluster IDs survive minor membership and label changes.

### Fixed

- **Library navigation no longer freezes behind “Opening your local memory.”** Route rendering is independent of the session handshake, Library owns its readiness state, and SQLite readers no longer renegotiate journal mode while a background catalog writer holds the database.
- **Repeated Shared Memory visits no longer rescan everything.** Parsed tree metadata and integration delivery state are cached with safe invalidation, so a slow agent inspection cannot hold the canonical file tree hostage.
- **MCP 2.0 no longer breaks the packaged server.** The optional MCP and development dependency ranges now stay on the compatible 1.x SDK until Docmancer adopts the new 2.x server API.

## [0.9.3] - 2026-07-28
### Added

- **Canonical memory is visible and editable.** `docmancer memory canonical` reports the current revision, provider, evidence counts, and per-section sizes without calling a provider; `--refresh` and `--deterministic` run the reconciler deliberately, exposing two behaviours that were previously reachable only as an implicit side effect of `setup`, `web`, `ask`, `sync`, and session capture. `docmancer memory canonical show <section>` prints one section, and the home page of the local app gains a canonical memory card and a full-screen editor.
- **Pinned notes survive reconciliation.** Each canonical section is now split into a pinned zone and a generated zone. The reconciler rewrites only the generated zone and carries the pinned zone forward untouched, so a note written by a human or an agent is no longer destroyed on the next sync. Pin from the app, from `docmancer memory canonical pin|unpin`, or from the new `pin_memory` / `unpin_memory` MCP tools. Pinned text is never sent to a provider and is excluded from the evidence fingerprint, so pinning never triggers a paid rebuild.
- **`canonical_memory` MCP tool.** Agents can read the machine-wide canonical memory through their own tool layer, either as a status summary or one section at a time.
- **Canonical memory can describe itself.** The reconciler now writes `canonical-memory.md` into the tree, a deterministic entry that states what the store is called, where it lives, which file holds which section, and what is explicitly not part of it. It names every term the store answers to, including canonical memory, master memory, laptop memory, machine-wide memory, global memory, curated memory, the memory tree, and the single source of truth, so recall matches the question however it is phrased. It is never sent through the provider path, because a paraphrasing model would drop the very terms that make it findable.

### Changed

- **Context builds no longer pay a model to summarise raw session transcripts.** `ContextEngine._sources()` collected every non-generated atom, filtered only on `generated`. On a laptop-wide corpus that meant 42% of the paid input was running commentary of what an agent did turn by turn (`Raw Memories > Thread ...`, `Task Group: ...`). The laptop reconciler already refused this material, so the Context engine now applies the same test instead of keeping a second, looser notion of what deserves consolidation. Measured on a real 7,186-atom corpus: input sources drop to 4,160, provider calls from 634 to 529, and input tokens from 591k to 324k, a 45% reduction.
- **Per-cluster provider calls run concurrently.** The build issued one blocking request per cluster in a plain loop, so wall-clock time scaled linearly with cluster count and a 634-cluster build spent over an hour waiting on the network. Rendering now overlaps up to 8 requests at a time. Artifact writes stay sequential and ordered, so the manifest is unchanged.

### Fixed

- **Canonical tree commands have an explicit global target.** `read`, `edit`, and `write` normally resolve against `<project>/.docmancer/tree`. All three now take `--global` for the machine-wide tree at `~/.docmancer/tree`, and the canonical self-description uses the correct `docmancer read --global about.md` form.
- **A whole-body edit of a canonical section is refused instead of silently discarded.** `docmancer edit` and the `edit_memory` MCP tool detected nothing, accepted the write, and let the next reconcile delete it. Both now return a structured `generated_zone_readonly` error naming the pin call to use instead. Files without generated markers, which is all ordinary curated memory, keep their existing whole-body edit path.
- **Setup discloses what canonical reconciliation costs.** Context distillation is previewed and priced before it runs; canonical reconciliation calls the same class of provider on every evidence change with no disclosure at all. Both the CLI setup output and the web confirmation screen now name the provider and the triggers that rerun it.
- **A transient network fault no longer destroys an entire Context build.** A single `SSLV3_ALERT_BAD_RECORD_MAC` 27 minutes into a run discarded every completed cluster. Provider calls now retry with exponential backoff, restricted to transport and availability faults. Permanent failures such as an invalid key or a rejected request still fail on the first attempt, because retrying those only multiplies the bill.

- **A failed background job no longer erases itself.** The local web app showed every finished job for 15 seconds and then dropped it, applying the same timer to failures as to successes. Because these jobs advertise that you can walk away from them, a Context build that died 27 minutes in displayed its error to an empty screen and then removed all trace of it, leaving a page identical to one where nothing had ever run. Failures now stay until dismissed, take precedence over jobs still running, and carry a close control. This covers every job kind, not only Context builds.
- **Background job failures are written to the server log.** The job registry keeps state in memory only and previously discarded the traceback, so nothing survived the process and the terminal running `docmancer web` stayed silent. Failures now log with a full traceback.

- **`ask` no longer answers "where is my canonical memory?" with a skill file.** Nothing in the corpus previously stated in words what the store was called or where it lived, so the highest-authority near match won: an installed `SKILL.md`, which is an instruction file that discusses memory operations at length and was promoted to mandatory authority in 0.9.2. The question now has a correct, citable target. Unrelated questions do not retrieve the new entry.

- **`docmancer clear` is back.** The command that removes all local Docmancer state from a machine had been listed among the deprecated root aliases, mislabelled as a stand-in for `docmancer docs remove`, and was dropped along with that alias table during the 0.9 CLI restructure. Its implementation survived as unreachable code, while `AGENTS.md` and the Copilot instructions carried on documenting it. It is now registered as a first-class top-level command again, next to `setup`, `status`, and `doctor`.
- **`clear` honours a relocated home.** It previously hardcoded `~/.docmancer` and so missed the real state directory whenever `DOCMANCER_HOME` was set, even though the memory index, hooks, baselines, and managed Qdrant all respect that variable. It now resolves the same home the rest of the CLI uses, and names any stale default tree it deliberately leaves in place instead of deleting it silently.

### Changed

- **`clear` states its boundaries before deleting.** The confirmation now spells out that project-local `.docmancer/` directories and Cloud credentials held in the OS keyring are not removed, so a machine-wide wipe cannot be mistaken for one that also clears committed team memory or an authorized device. On completion it points at `docmancer setup` to rebuild.
- **`clear --dry-run` has been removed.** The command already prints a full itemised size table and waits on a `y/N` confirmation before touching anything, which covers the same need.

## [0.9.2] - 2026-07-27
### Added

- **Laptop-wide canonical memory.** Docmancer now reconciles source-attributed agent evidence into stable Markdown under `~/.docmancer/tree`, covering durable personal context, preferences, working principles, and active projects. A configured provider can merge and compress redacted evidence, with deterministic local generation as a safe fallback.
- **All-encompassing setup.** `docmancer setup` now presents one explicit preflight plan, installs or updates every detected agent integration, enables supported recall and capture hooks, indexes existing evidence, and reconciles laptop memory after confirmation.
- **Local Ask conversations.** The workbench stores project-scoped Ask conversations and cited answers in a local SQLite database. Users can reopen or delete saved conversations, start a new conversation, or choose a temporary chat that is never persisted.
- **In-app Cloud connect.** The local web app can now connect a device to Docmancer Cloud without dropping to a terminal. Settings shows an eight-character device code, opens the hosted authorization page, follows the local job, and lands on the connected Cloud panel. Connecting is free and does not require an active subscription; a plan is only needed before encrypted revisions can be uploaded.
- **Connected Cloud panel.** The Cloud section now renders registered devices with approve and revoke, the owner-side Team surface with members and invitations, queued upload counts, an entitlement banner when transfer is not permitted, and a disconnect control.
- **Shared connect module.** Added `docmancer.cloud.connect`, a UI-agnostic device-code flow used by both `docmancer cloud connect` and the local HTTP API, so the terminal and the browser share one implementation.
- **Local API routes.** Added `POST /api/v1/cloud/connect`, `/connect/cancel`, `/connect/recovery-key`, and `/disconnect`. The recovery key is readable exactly once and never enters the pollable job record.

### Fixed

- **`ask` can answer policy questions from your instruction files.** A recalled hit from an agent instruction or rule file (`CLAUDE.md`, `AGENTS.md`, `.cursor/rules`, and the rest) now carries mandatory authority, matching how the Context builder has always classified them. Previously that authority was only reachable through curated tree entries, so a question like "what are my rules around env files?" refused with "no mandatory-authority source" even when recall had surfaced a dozen instruction files that answered it exactly. Ordinary recalled session memory stays advisory, so a stray transcript still cannot speak as policy.
- **A failed recall query no longer reads as an empty corpus.** `ask` caught every query exception and reported "No relevant memory found.", which is indistinguishable from having nothing to say. An unreadable index (schema mismatch, corruption) now reports the underlying error and states that the results came from curated memory only. The bundle carries the reason as `recall_error`.
- **Context distillation stays in the background.** Closing the preview no longer cancels a long-running provider-backed or local Context build. The workbench keeps navigation available, reports progress through the status surface, and reloads the resulting revision when the job completes.
- **Readable synthesized Context.** Provider-generated topic bodies now supply the human title and summary shown in Context instead of falling back to an undistilled placeholder when a valid synthesized explanation exists.
- **Truthful setup counts.** Detected applications, installed integrations, pending updates, automatic installation, and manual follow-up remain separate states. Codex surfaces are collapsed into one integration family, and manual Claude Desktop steps do not inflate the automatic connection count.

### Changed

- **`--base-url` is now optional.** `docmancer cloud connect` defaults to the hosted service and accepts a `DOCMANCER_CLOUD_BASE_URL` override, so the flag is only needed for staging or self-hosted deployments.
- **Cloud entry points stay in the app.** The sidebar card, Home tiles, and Context workbench tiles now open the local Cloud settings panel instead of opening marketing pages in a new tab. Pricing and account links remain available inside that panel.
- **Home is now a memory conversation.** The primary workbench surface uses a ChatGPT-style Ask layout with saved conversations on the left, a focused reading and composer column, and compact agent, integration, and Cloud actions on the right. Source provenance stays attached but collapsed until requested.
- **Docmancer identity and responsive layout.** The packaged workbench and favicon use the project wizard mark. The visual system uses restrained pastel accents, the action rail moves below the conversation before the reading column becomes cramped, and the complete chat remains usable on mobile.
- **Concise setup guidance.** Installed skills and managed instructions now describe the shared laptop memory, deliberate writes, automatic recall, and lifecycle reconciliation consistently across Claude Code, Codex, Cursor, Copilot, and Claude Desktop.

## [0.9.1] - 2026-07-26
### Added

- **Grounded Ask answers.** `docmancer ask` can now generate streamed prose through a configured provider while preserving the providerless cited bundle. Answers carry inline citations, provider and cost metadata, and separate checks for citation validity, quote fidelity, retrieval sufficiency, evidence use, conflict coverage, and claim support. Normative questions refuse when no mandatory source was retrieved.
- **Provider catalog and settings.** Added one provider catalog, OS-keyring credential storage, explicit credential precedence, shared text-completion clients, `docmancer providers` commands, local API routes, and a Workbench settings page. Keys never enter the YAML configuration or browser responses.
- **Revisioned Context.** Added deterministic providerless topic generation, safe two-tier deduplication, contradiction holdbacks, stable cluster lineage, append-only revisions and rollback, generated-versus-authored ownership, adopt and retire controls, content-hash caching, exclusions, projections, baselines, delivery receipts, read-only MCP tools, and the `docmancer context` command group.
- **Production retrieval windows.** Conversation session, turn, and speaker identity now survive import and indexing. Fine-grained turns are ranked while overlapping surrounding windows are collapsed for return; non-conversational files retain paragraph-aware retrieval.
- **Guided local web app.** Replaced the CLI-shaped page collection with focused Home, Context, and Library experiences, plus separate Settings and Help. Home now introduces Docmancer as the local agent, connects coding agents, and makes Ask the primary human action.
- **Truthful integration inspection.** Added one normalised integration inspector for setup, Home, and Context delivery. Detection, installed skills, managed instructions, recall hooks, capture hooks, recent use, and manual follow-up are reported independently, with the Codex surfaces treated as one integration family.
- **Indexed Library.** Added a rebuildable SQLite and FTS5 catalog, cursor pagination, background refresh, stable detail loading, source-scoped documentation search, and human-readable provenance without blocking navigation on full-corpus parsing.
- **AI Context workflow.** Added preview, provider readiness, cluster and source counts, estimated calls, tokens and cost, explicit confirmation, background generation, and a separate deterministic local build.
- **Cloud product surfaces.** Restored Personal Sync and Team outcomes across Home, Context delivery, and Settings while keeping all local capabilities free.

### Changed

- **`docmancer ask` defaults to global recall.** Supporting evidence recall now spans every indexed project plus global memory by default, so cross-project questions are answered in one call. Pass `--project <path>` or `--scope project` to restrict to one project. The result payload gains a `scoped_to_project` flag.
- **`ask` reserves a bounded share of the token budget for evidence.** Curated tree memory is now compiled against the budget minus the evidence reserve, so evidence can no longer be starved. Evidence never pushes the bundle past `--token-budget`; the one exception is mandatory policy, which is always included in full and is the only content that can exceed the budget. The result reports `within_budget` and `mandatory_overflow` so that case is visible. The default `--token-budget` is now 4000 and the default `--limit` is 12. When evidence matches are retrieved but do not fit, `ask` reports how many were dropped (`evidence_truncated`) instead of silently omitting them.
- **Workbench Context and Settings.** `/context/` is a first-class Context revision surface rather than a compatibility redirect. `/settings/` configures generation defaults, complete provider model catalogs, keyring credentials, capture, and optional Cloud state.
- **Quieter visual system.** Graphite is now the primary action colour, teal communicates trusted local state, blue is reserved for documentation, and purple remains a small Docmancer identity accent.

### Fixed

- **Context planning performance.** Replaced quadratic all-pairs deduplication and clustering with deterministic candidate indexes. A real 7,063-record providerless plan fell from more than two minutes without completion to 2.52 seconds while preserving explicit collapse and holdback reports.
- **Provider call-site consistency.** Consolidation in CLI-adjacent, MCP, runtime, and tree curation paths now resolves through the shared provider factory instead of constructing OpenRouter directly.
- **Managed instruction writes.** Managed block replacement, its rolling backup, and its state record now use unique durable temporary files under a per-target lock.
- **Library navigation performance.** Removed repeated Markdown parsing and quadratic backlink scans from list loading. The last valid catalog remains interactive while stale data rebuilds in the background.
- **Human-readable details.** Context and Library modals no longer lead with raw atom addresses, hashes, absolute paths, or source bodies. Empty curated scaffolds are excluded until they contain substantive content.

### Removed

- **Legacy Context-pack browser API.** The old `/api/v1/context` pack mutation collision moved out of the Context artifact namespace. Context revisions now own that route.

## [0.9.0] - 2026-07-23
### Added

- **Installed-editor picker.** Markdown files in the local workbench can be opened in any detected graphical editor, including VS Code, Cursor, Sublime Text, Zed, TextMate, Obsidian, Typora, or the system default, through a narrow allowlisted local API.
- **Unified ask.** `docmancer ask` and MCP `ask_memory` now return one bounded local bundle containing mandatory policy, curated Markdown memory, and supporting indexed agent evidence.
- **Direct Markdown import.** `docmancer import <path>` and the workbench import panel copy explicitly selected Markdown into the project inbox without rewriting source files.
- **Public local retrieval benchmarks.** Added reproducible LoCoMo and LongMemEval-S harnesses, pinned dataset hashes, checkpointed runs, category and loss reporting, latency, and text-free checked-in result artifacts. The complete 2026-07-23 runs made zero provider calls and cost $0.
- **Encrypted tree-file continuity.** Added stable path-free project identity, device-local mappings, signed encrypted Protocol v3 tree revisions, tombstones, conflict preservation, safe local application, and multi-device convergence coverage.
- **Generated Team files.** Added local privacy filtering, cited-source selection, one complete Markdown file and diff, an exclusion report, one whole-file approval, and encrypted Team publication metadata without a per-memory review queue.
- **Shared memory view.** Added CLI `common`, MCP `common_memory`, a local API, and a workbench view that clusters equivalent memory across normalized agent scopes, excludes generated integration copies, and retains harness and source provenance without labeling recurrence as consensus.
- **Context delivery receipts.** Added CLI `delivery`, MCP `context_delivery`, and a workbench matrix showing integration mode, hook state, last successful recall, tree revision, and bundle hash for each supported agent.
- **Decision journal.** Added CLI `timeline`, MCP `decision_timeline`, and a workbench timeline over an append-only local JSONL journal of canonical tree creates, edits, moves, duplicates, trash operations, and restores with actors, sources, lineage, and readable diffs.

### Changed

- **Direct onboarding.** The primary quickstart now runs `setup`, changes into a project, and opens `web`. The workbench safely creates or adopts project memory and refreshes changed agent sources automatically.
- **Smaller public CLI.** Top-level help now focuses on `setup`, `web`, `ask`, write/read/edit/move, `import`, status/doctor, and `cloud sync`. Recovery, migration, Docs, MCP, and agent integration commands remain callable as advanced surfaces.
- **Incremental source refresh.** Source fingerprints skip graph and embedding work when registered agent files are unchanged. Changed and deleted files trigger a rebuild that reuses extraction and embedding caches and removes stale recall.
- **Structured workbench recall.** Ask results now separate mandatory policy, approved curated memory, and supporting agent evidence instead of presenting unlike sources in one undifferentiated list.
- **Project-aware source import.** Advanced `docmancer agent import-sources` previews the exact registered agent memory and instruction files associated with the current project. `docmancer import <path>` remains available for arbitrary Markdown.
- **Simplified installed guidance.** Agent templates and packaged plugins now teach `ask`, safe file operations, and `import`, while keeping documentation retrieval separate.
- **Cloud workbench surfaces.** Personal Sync now shows stable mapping and conflict state, Devices exposes explicit revocation, and Team keeps plaintext generation and review local while the hosted account UI remains ciphertext-oriented.
- **Content-derived tree revisions.** Context bundles now identify the exact canonical tree content revision instead of reporting only the number of eligible files.

### Fixed

- **Setup directory safety.** Machine-wide `setup` now installs GitHub Copilot guidance at user scope and never creates `.github`, `.vscode`, `AGENTS.md`, or `.docmancer` in the current directory.
- **Read-only tree access.** Constructing or querying a missing tree no longer creates directories as a side effect.
- **Consistent project roots.** CLI and workbench project defaults walk to the nearest Git or Docmancer marker before selecting local state.
- **Accurate project matching.** Claude project slugs containing punctuation such as dots now resolve against existing directories when no session metadata is available.
- **Stored source filtering.** Include and exclude rules now apply consistently to both live previews and already indexed source inventories.

### Removed

- **Expired 0.8 aliases.** Removed the old root `query`, `search`, `context`, `sync`, `init`, `harvest`, and relocated Docs and install aliases after their documented 0.8 compatibility window. Removed MCP `build_context`; agents now use `ask_memory`.

## [0.8.2] - 2026-07-23
### Added

- **Canonical Markdown memory tree.** Added stable `docmancer://memory/<id>` addresses, hash-guarded write, read, edit, move, duplicate, trash, and restore operations, recoverable deletion, backlinks, relations, complete-file curation previews, bounded harvesting, lifecycle capture, and rebuildable tree indexes.
- **Shared Context Compiler.** Added cited task-specific context compilation across CLI, MCP, hooks, and the local workbench, with mandatory-policy precedence, explicit token budgets, retrieval traces, and no-answer behavior.
- **Tree-first local workbench.** Added Memory tree, Ask, Agent Context, and Inbox and harvest views over the same local runtime, including clickable stable addresses and source citations.
- **Tree diagnostics and distribution checks.** Added canonical `docmancer doctor`, package artifact verification, and tree health checks for malformed files, security boundaries, and disposable index state.

### Changed

- **Installed agent guidance.** Updated Claude Code, Claude Desktop, Cursor, GitHub Copilot, and generic skill templates to distinguish curated memory commands from the separate Docs workflow.
- **Versioned compatibility window.** Legacy query, memory, and tree namespace aliases remain available through 0.8.x and are scheduled for removal in 0.9.0. Retired local web routes now issue HTTP redirects to their canonical workbench replacements.

### Fixed

- **CLI and MCP tree parity.** Added the missing CLI duplicate, trash, and restore operations and documented MCP argument aliases.

## [0.8.1] - 2026-07-22
### Added

- **Local Help guide.** Replaced the obsolete Settings route with a dedicated Help page that explains the local workflow, memory and context terminology, command equivalents, and the boundary between the free local product and optional paid Cloud services.

### Changed

- **Task-oriented web commands.** The command palette and README now use readable action names such as **Sync local memory** and **Propose Personal defaults**, while still showing the equivalent deterministic CLI commands.
- **Proposal-first context review.** Pending context proposals now appear before approved records, with clearer proposal badges and activation guidance throughout the web app and generated context copy.
- **Focused Cloud navigation.** The sidebar keeps Personal Sync, Devices, and Team under Cloud, while Help remains a separate local product guide.

### Fixed

- **Graceful optional Cloud pages.** Devices and Team now return explicit disconnected, authentication, entitlement, or unreachable states instead of allowing optional Cloud failures to break the local application.

## [0.8.0] - 2026-07-21
### Added

- **Full local web application.** Added a polished Next.js interface that is statically exported, packaged in the Python wheel, and served by `docmancer web` through an authenticated loopback-only ASGI server. Users do not need Node.js.
- **Complete local workflows.** Added Overview, Context, Memory, Sources, Docs, Audit, Intelligence, Maintenance, Personal Sync, Devices, Team, and Settings pages over the shared local runtime. Narrow allowlisted API methods support memory and context management, source-file CRUD, maintenance commands, encrypted sync, device approval, and Team review without accepting arbitrary shell commands.
- **Markdown reading and editing.** Context, memory, and source details render GitHub-flavoured Markdown, provide Write and Preview modes for editable records, and keep technical metadata collapsed behind the primary content.
- **Actionable security audit.** Secret findings now show the detected credential category, severity, exact source file and line, safely masked excerpts, affected harness and scope, and concrete remediation steps.
- **Memory Intelligence views.** Added explicit review, recent activity, orphan, and resolved views with evidence previews and a clear explanation that the sidebar badge counts unresolved conflict suggestions.
- **Consistent pagination.** Added full-width numbered pagination with Previous, Next, page buttons, and ellipses across every list surface.

### Changed

- **Browser-first human interface.** `docmancer web` is now the supported interactive interface, while bare `docmancer` prints deterministic CLI help. README guidance and screenshots now describe the local web workflow.
- **Compact memory presentation.** Context and Memory rows use semantic titles, short scope and type badges, readable excerpts, and truncated provenance paths instead of exposing long raw identifiers and paths as headings.

### Removed

- **Terminal user interface.** Removed the Textual TUI, its dependency, tests, assets, `docmancer tui` compatibility alias, and the bare-command automatic TUI launcher.
- **Hosted action relay.** Removed `docmancer cloud relay` and the Cloud-to-device action queue. Paid Cloud remains a signed encrypted revision transport and cannot request local file or memory operations.

## [0.7.9] - 2026-07-21
### Changed

- **Safer Cloud relay boundaries.** Destructive and overwrite-prone actions such as forgetting memory, resetting context, clearing indexes, editing or deleting source files, and applying generated context now stay in the local CLI or TUI, where their full confirmation flows remain visible.

### Fixed

- **Compatible relay signatures.** Relay request verification now canonicalizes timezone-aware expiry timestamps to the same UTC millisecond format used by PostgreSQL and the browser, preventing equivalent `Z` and `+00:00` timestamps from producing different signatures.

## [0.7.8] - 2026-07-21
### Added

- **Device-signed Cloud requests.** Authenticated workspace operations now carry a device timestamp, canonical body hash, and Ed25519 signature from the registered device key, so the API can verify the caller's device proof independently of its account session.
- **Keyboard-first slash commands.** The TUI command menu now preselects its first match, supports Up and Down navigation, completes with Tab, and runs highlighted argument-free commands with Enter.

### Changed

- **Visible distillation progress.** Context distillation now opens a focused non-dismissable progress overlay until the proposal is ready or the operation fails.
- **Authoritative first sync.** New Cloud clients rebuild from the ordered encrypted revision stream instead of probing the retired snapshot preflight before normal replay.
- **Accurate remote deletion wording.** Cloud disconnect and deletion help now describe remote deletion as a scheduled operation rather than implying immediate removal.

## [0.7.7] - 2026-07-21
### Added

- **Device registration management.** `docmancer cloud devices` now shows readable device IDs, trust states, fingerprints, key versions, last-seen times, enrolment times, and the current CLI registration. Individual registrations can be revoked with `--revoke <device-id>`, with confirmation by default and JSON output retained for automation.
- **Encrypted local action relay.** `docmancer cloud relay` lets the unlocked Cloud workbench request the CLI and TUI's local actions without opening a local port. Requests and results are end-to-end encrypted and signed, action names come from a fixed allowlist, and local mutations require both browser confirmation and the explicit `--allow-writes` flag.

### Changed

- **Refined terminal explorer.** The TUI now uses a quieter low-glare palette, clearer selected rows and badges, improved pane hierarchy, compact pagination controls, and a segmented status bar while retaining the existing keyboard and workflow model.

### Fixed

- **Complete cloud synchronization.** One `docmancer cloud sync` now drains the complete durable outbox in bounded protocol-specific batches and pulls every available encrypted page before rebuilding the local projection.
- **Idempotent graph publication.** Successfully published revision references are retained locally, and record plus graph envelopes are encrypted and queued in bulk. Repeated syncs no longer regenerate already-acknowledged ciphertext or open a database session for every graph object.

## [0.7.6] - 2026-07-20
### Fixed

- **Idempotent cloud connection.** Repeating `docmancer cloud connect` now resumes the configured approved or pending device instead of generating another identity. Reauthentication preserves the existing device ID and keypair, while missing, revoked, mismatched, or incomplete identities stop before local keys can be replaced.

## [0.7.5] - 2026-07-20
### Fixed

- **Cloud trial sync.** The CLI now accepts the server's `status: trialing` and `can_push: true` entitlement response, while expired accounts still pull remote ciphertext without uploading queued revisions.
- **Resilient cloud connection.** A transient local queue error no longer discards an otherwise successful account, workspace, and device connection. The CLI keeps the connection and tells the user to retry with `docmancer cloud sync`.

## [0.7.4] - 2026-07-20
### Added

- **Canonical context packs.** Added revisioned Personal defaults, Current project, Team standards, and Team project manifests above the raw memory corpus, with provenance-complete deterministic distillation, review proposals, direct Markdown reconciliation, content-free tombstones, and explicit project overrides.
- **Automatic cross-agent delivery.** Added shared context compilation for hooks and disposable managed projections, with team-project, personal-project, team-global, then personal-global precedence across supported agents.
- **Complete local memory management.** Added `memory recent` and MCP `memory_recent`, ChatGPT and Claude conversation-export import, scoped clear filters, stable `docmancer://record/<id>` references, per-harness capture controls, and a local profile record flow.
- **TUI v2 workflows.** Added `/recent`, `/settings`, `/ingest`, `/consolidate`, and `/apply`, including in-process docs ingestion, provider-aware streaming consolidation, explicit provider confirmation, and managed-block application.
- **Shared consolidation service.** CLI, MCP, and TUI consolidation now use one batching and map-reduce orchestration module with presentation callbacks.
- **Record-oriented Context management.** The TUI now paginates approved canonical statements as individually inspectable, editable, and removable rows, with confirmed Personal reset and review-gated Team reset flows.
- **CLI-first cloud bootstrap.** `docmancer cloud connect` now completes device-code authentication, selects or creates a workspace, persists server-issued device and workspace UUIDs, links the current project, and queues existing memory only after the device has a usable workspace key.

### Changed

- **Smaller public surfaces.** Reduced the root CLI to setup, sync, query, memory, docs, status, cloud, agent, and MCP; reduced canonical memory and cloud subcommands; and kept the old commands as hidden one-release compatibility aliases with replacement warnings.
- **First-class Audit tab.** Context contains packs and review, Sources combines provenance with inline warnings, Audit shows masked security findings plus automatic-context and optional new-memory-capture coverage, and Docs retains documentation browsing. The public slash-command set is sync, distill, review, add, share, status, settings, and help.
- **Conservative living-memory reconciliation.** Only explicit record lineage, exact duplicates, and concise same-scope structured claims create graph relationships. Machine contradiction suggestions never suppress memory; only deterministic lineage and persisted human choices can change lifecycle state.
- **Graph-backed recall.** Query-time lifecycle and temporal weighting read only the retrieved atom rows from the first-class graph projection. Exact-content and structured-claim buckets avoid an all-pairs relation scan without using broad semantic similarity as contradiction evidence.
- **Faster memory intelligence sync.** Near-duplicate clustering uses bounded, vectorized similarity batches, while graph reconciliation compares only exact-content buckets and matching structured claim keys. Large local corpora no longer spend minutes in Python-level pairwise loops.
- **Cleaner recall results.** Query-time residual deduplication collapses near-identical results within one scope, status expiry is evaluated at query time, and low-signal raw harvested orphans are omitted.
- **Installed agent protocol.** Skills now teach the onboarding phrase, query-before-work and record-after-work loop, recent activity, scoped clearing, local profiles, conversation import, and stable record references. Shared skill installs report other detected agents they already cover.
- **Visible TUI sync progress.** The sync modal now animates its active stage, shows the current step and elapsed time, includes graph reconciliation as a distinct stage, and records the duration of every completed step.
- **Actionable Review inbox.** The TUI separates claim groups that need review from recent changes, maintenance, and history. Ten-item numbered pages, explicit file and atom counts, and `1/N` atom navigation remove the previous mixed units and nested scrolling.

### Fixed

- **Large memory syncs.** Model2Vec now stays in-process on every surface, uses a thread-only progress lock, and reuses one loaded embedding provider across merge, graph, and index stages. This avoids the macOS `bad value(s) in fds_to_keep` failure caused by `tqdm` starting a multiprocessing resource tracker inside the TUI.
- **Concurrent TUI access.** Intelligence reads no longer rerun graph schema writes, so a second terminal can browse the last committed graph while sync rebuilds it. Transient SQLite contention now appears as an in-app warning instead of a Textual traceback.
- **Legacy conflict repair.** Graph schema v2 removes unreviewed heuristic contradiction edges and restores current lifecycle state before recall. Persisted human review overrides remain intact.
- **Fast conflict review.** Resolving a graph relation updates lifecycle state and queues its encrypted graph projection without rebuilding the full memory index.
- **Cloud development sync.** The hidden two-client sync helper calls the shared sync implementation directly instead of invoking a Click callback outside its context.
- **Cloud transport compatibility.** The Python client now uses the OpenAPI route family, parses nested API errors and authorization-pending responses, resolves workspaces after authentication, validates server-facing UUIDs, and approves devices with fingerprint-verified workspace-key wrappers. A real Python-to-Fastify contract test guards the integration.
- **Safe cloud lifecycle controls.** Incomplete export, promotion, rotation, and revocation operations are removed from the public CLI surface so the client does not claim to complete workflows that are not yet atomic end to end.
- **Idempotent distillation.** Pack evidence fingerprints and per-record source-atom lineage prevent unchanged evidence from becoming another proposal after an approved or rejected review. Personal defaults now exclude one-off task histories and global project decisions instead of consuming the raw corpus in repeated 50-item batches.

## [0.7.3] - 2026-07-20
### Added

- **First-class memory graph.** Memory atoms, relations, and durable review overrides now live in local SQLite tables. Sync detects exact revision lineage, exact derivation, and conservative contradiction suggestions without using a hosted model.
- **Memory intelligence commands.** Added `memory conflicts`, `conflicts resolve`, `relations`, `orphans`, and `recap`, plus `query --include-history` and `--expand-relations`. Matching MCP tools expose the same local operations, with explicit confirmation before conflict resolution.
- **Intelligence TUI.** The terminal explorer now has an Intelligence tab for unresolved and reviewed conflicts, revision history, seven-day recap, and orphan memories. The `/resolve` command persists reviewed conflict choices across normal index rebuilds.
- **Encrypted graph sync.** Protocol v2 can queue and apply encrypted atom, relation, and override objects alongside Protocol v1 record revisions. Imported project atoms use portable project mappings, and outbound graph payloads remove absolute paths.

### Changed

- **Lifecycle-aware recall.** Status memories use a 14-day relevance half-life and become hidden by default after 90 days. Repeated preferences receive a bounded boost, while decisions and constraints retain their original relevance.
- **Graph-aware installed guidance.** The memory skill and README now teach conflict review, relationship expansion, history queries, recap, and orphan inspection.

### Fixed

- **Python and TypeScript cloud interoperability.** Protocol v1 now uses the same padded Base64 representation, workspace-scoped opaque references, envelope fields, authenticated data, signing domain, push routes, and pull cursor shape in both implementations.
- **Cloud outbox acknowledgement.** Successful and idempotently replayed envelope IDs now remove their matching revision references from the local outbox, and Protocol v1 and v2 envelopes are pushed in separate batches.

## [0.7.2] - 2026-07-20
### Added

- **In-place source management from the TUI.** Memory, instruction, and rule inspectors now provide explicit controls to create nearby source files, edit live file-backed sources, and delete them after confirmation. Mutations rebuild the local index immediately, while search results retain separate passage suppression and team-promotion actions.

### Changed

- **Safer external file writes.** Direct edits use optimistic content-hash checks and atomic replacement so Docmancer does not overwrite concurrent changes. Managed text files are limited to supported source extensions, and environment files are explicitly excluded from TUI source management.
- **Responsive modal commands.** Modal and slash-command work now runs through Textual workers, keeping create, edit, delete, and confirmation screens responsive while asynchronous operations complete.

## [0.7.1] - 2026-07-19
### Changed

- **File-first TUI demo.** The README and website hero now show the shorter terminal recording of memory browsing, grouped search, instructions, documentation, and masked security findings instead of the older docs-query demo.

### Fixed

- **Stale inspector after a memory or instructions search.** Rebuilding the result list queues highlight events for the rows it just replaced, and those arrived after the search had already inspected its first match, so the inspector kept showing a file from the previous page. Highlight events for rows that are no longer in the current result set are now ignored.
- **Filter label on the Docs and Security tabs.** The filter dropdown kept showing "All harnesses" after switching panes, because Textual only repaints a `Select` label when its value changes and every mode reuses the `all` value. The Docs tab now shows "All sources" and the Security tab shows "All severities".

## [0.7.0] - 2026-07-19
### Added

- **Interactive local terminal explorer.** Running bare `docmancer` in a supported interactive terminal now opens a Textual-based explorer with separate Memory, Instructions & Rules, Docs, and Security modes, plain-text search, source filters, responsive layouts, and an explicit `docmancer tui` alias. Redirected and headless invocation continues to print normal CLI help without starting Textual.
- **File-first memory browsing.** The TUI paginates complete indexed source files, shows their full privacy-cleaned text in a lazy line-numbered viewer, groups search matches by file, jumps to matching passages, and keeps atom IDs out of the normal human browse flow.
- **In-process memory operations.** The TUI exposes local slash commands for search, sync progress, sources, status, masked secret audit, add, show, edit, forget, promote, retrieval mode, project scope, doctor checks, clear, and help. Destructive actions require confirmation, and no command shells out to the Docmancer CLI.
- **Writable record editing.** `MemoryAgent.edit_record` rewrites user-owned Markdown records while preserving their stable identity and rebuilds the local index so retrieval reflects the new text. Harvested memory remains read-only.
- **Shared audit results.** The CLI and TUI now use the same presentation-free secret-audit helper, which returns masked findings grouped by severity and fingerprint.
- **Automatic Security tab.** The TUI runs the local masked audit during startup, shows its current risk count in a dedicated tab, and provides severity filtering, finding search, pagination, and masked per-source evidence. Sync and `/audit` refresh the same report.
- **Expandable documentation inspection.** Selecting a documentation source now opens a page-and-section tree in the inspector. Page nodes show the complete cleaned indexed page, while section nodes provide focused passage inspection without mislabelling documentation chunks as memory atoms.
- **Encrypted cloud protocol client.** Added Protocol v1 canonical record revisions, portable project IDs, content-free deletion revisions, PyNaCl envelope encryption and signatures, OS-keyring secret storage, a durable ciphertext outbox, replay-safe cursors, explicit conflicts, recovery wrapping, snapshots, rotation helpers, entitlement caching, and privacy-preserving audit metadata.
- **Optional cloud surfaces.** Added `docmancer cloud` account, sync, status, device, recovery, conflict, export, and remote-deletion commands; explicit MCP status, sync, and conflict tools; Git team import and export; and TUI cloud status, conflict, device, recovery, audit, and promotion-review surfaces. All local memory features continue to work without cloud configuration or entitlement.

### Changed

- **Textual ships with Docmancer.** Textual 8 is now a core dependency so `pipx install docmancer` includes the interactive human interface without a separate extra.
- **Setup points humans at the explorer.** Setup output and the README now recommend bare `docmancer` for interactive use while keeping the plain CLI and MCP surfaces as the automation and agent interfaces.
- **Durable edits now preserve lineage.** Record edits append immutable revisions whose parent is the prior head. Forgetting an owned record appends an encrypted-ready, content-free deletion revision before removing the Markdown body.
- **Source snapshots are browser-ready.** Versioned memory source snapshots now retain full indexed text, stable composite source keys, hashes, timestamps, sizes, kinds, and atom counts. Memory retrieval can constrain lexical and vector candidates by source metadata before ranking.

### Fixed

- **Empty TUI searches are recoverable.** Pressing Enter in an empty search box or running `/reset` now restores the full memory-file browse list and resets scope, harness, and time filters. Empty result states explain whether the search or filters excluded indexed files.
- **TUI filters cover the complete corpus.** Harness, scope, project, source kind, and date restrictions now apply before ranking and pagination instead of filtering a fixed 30-result slice. The stale atom cache is invalidated so scope metadata is rebuilt correctly.
- **Codex provenance stays readable and in sync.** Generated rollout filenames now render as human titles with compact dates instead of long machine paths, home-directory provenance is shortened without changing the Open Original target, and stale asynchronous inspections can no longer overwrite the currently highlighted file.

## [0.6.17] - 2026-07-19
### Changed

- **Long-running CLI work stays visibly active.** `docmancer setup` and `docmancer memory sync` now show continuously updating elapsed timers and an animated loader on interactive terminals, with stable progress lines for logs and piped output. Setup also reports configuration, model warmup, memory indexing, each agent integration, and total elapsed time.

### Fixed

- **Deep documentation URLs find site-wide indexes.** GitBook, Mintlify, and generic web discovery now try the supplied path first and then the site origin for `llms-full.txt`, `llms.txt`, and sitemap discovery, so adding an individual documentation page can still index the complete site.
- **Compact `llms.txt` indexes keep every link.** Discovery now extracts multiple Markdown links from the same line instead of retaining only the first one.

## [0.6.16] - 2026-07-19
### Changed

- **Shorter memory-first README.** Reworked the primary documentation around the practical setup, recall, inspection, maintenance, hooks, MCP, docs-search, and local-data workflows while keeping the full command reference in the wiki.

### Fixed

- **Equivalent memories no longer multiply.** Manual writes now reject case- or whitespace-equivalent records in the same scope and return the existing Memory ID. Capture uses the same normalized comparison, while recall collapses equivalent legacy records so duplicate atoms do not consume result slots.
- **Project writes use an explicit scope path.** Project-scoped memories without `--project` now resolve against the current working directory before duplicate checks and persistence, keeping their durable scope stable.

## [0.6.15] - 2026-07-18
### Added

- **Checked real-workflow recall gate.** Added a twenty-case sanitised corpus derived from Claude Code, Codex, and Cursor memory workflows. CI and release validation now require at least 85 percent top-one correctness, 95 percent Hit@3, and zero failures for scope isolation, forgotten memory, and current-versus-obsolete facts.
- **Read-only capture preview.** Added `docmancer memory capture --agent <agent> --input <payload.json>` so users can inspect redacted lifecycle-memory candidates before enabling capture hooks. Preview never writes records or index state.

### Changed

- **Calibrated relevance floor.** Memory query and hook recall now share a normalized `0.05` relevance threshold, selected by the checked corpus. RRF remains the ordering signal while the public score represents retrieval strength, so irrelevant queries return no memory instead of a positional confidence placeholder.
- **Broader memory health audit.** `memory audit` now combines masked secret detection with live-versus-index drift, exact duplicate, oversized-source, and low-yield-source findings.

### Fixed

- **Expanded context survives relevance filtering.** Adjacent and page-expanded sections inherit the relevance of the result that selected them, so useful context is not discarded by the shared relevance floor.
- **Retrieval compatibility errors stay visible.** Hydration detects older third-party store signatures before calling them and no longer mistakes an internal `TypeError` for a legacy protocol.
- **Evaluation and maintenance remain complete.** Evaluation corpus records use deterministic collision-resistant IDs, while export and consolidation selection bypass the interactive relevance floor so broad maintenance queries do not silently omit requested atoms.
- **Audit findings are not double-counted.** An oversized source that produces no usable atoms is reported once as the more actionable low-yield issue.

## [0.6.14] - 2026-07-18
### Added

- **Writable, inspectable local memory.** Added durable schema-versioned Markdown records with stable record IDs, content-addressed atom versions, secret redaction, provenance, and `memory add`, `list`, `show`, `forget`, and `promote` commands.
- **Project and team scopes.** Recall can isolate a project while retaining matching team and global memory. Reviewed memories can be written or promoted into `<repo>/.docmancer/memory/` for normal Git review without automatic staging or commits.
- **Opt-in lifecycle capture.** Separate `--capture-hooks` support for Claude Code and Codex extracts durable local atoms from supported lifecycle events without storing raw transcripts or calling a hosted model.
- **Writable local MCP.** The packaged stdio server now exposes memory add, list, show, forget, and promote tools. Destructive operations require explicit confirmation.
- **Recall evaluation.** `memory eval` reports top-one correctness, Hit@3, Hit@5, MRR, failures, and p50/p95 latency from JSONL, with a checked-in synthetic regression corpus.

### Changed

- **Unified sync and trust controls.** Sync combines harvested atoms, personal records, team records, and content-free tombstones while remaining compatible with existing memory atom indexes. Hook recall uses the working directory to exclude unrelated projects.
- **Installed guidance and public documentation.** README, wiki pages, and installed memory skills now teach the complete sync, recall, remember, inspect, forget, capture, and team-promotion loop.

### Fixed

- **Durable identity survives semantic merging.** When a longer harvested atom wins a near-duplicate merge, the canonical atom retains the durable record ID and origin. Distinct durable records are kept separately addressable.
- **Capture indexing stays lightweight.** Lifecycle capture incrementally indexes only newly persisted records instead of harvesting and embedding the full memory corpus inside a ten-second hook.
- **Hook removal and MCP mutation errors are predictable.** `remove <agent> --hooks` removes both recall and capture hooks while preserving unrelated hooks, and MCP forget or promote failures return structured errors instead of uncaught exceptions.

## [0.6.13] - 2026-07-17
### Changed

- **First-class memory atoms.** `docmancer memory sync` now extracts source-attributed memory atoms and rebuilds the dedicated memory index around those records. Query, hooks, sources, status, export, consolidate, and apply now operate on memory atoms by default while keeping source files as provenance.
- **Self-contained atoms.** Extraction now keeps a bullet together with its sub-bullets and wrapped lines instead of shredding them into separate fragments, and it folds the heading breadcrumb into each atom (for example `Deployment > Production: uses Railway`) so an atom still makes sense when it is recalled far from its source file.
- **Cross-agent memory merge.** When several agents record the same fact in the same scope, sync clusters compatible near-duplicate atoms by local embedding similarity and keeps one canonical record with merged provenance (`source_count` and the contributing `merged_from` paths), so recall returns one clean answer rather than the same fact repeated per agent. Conflicting positive and negative instructions remain separate.
- **Incremental extraction.** Sync reuses cached atoms for source files whose content has not changed since the last run and only re-extracts the files that actually changed. `sync` also reports how many duplicate memories it merged and how many sources it reused versus re-read.

### Fixed

- **Repeated `memory sync` no longer breaks the vector index.** A rebuild dropped the vectors but left the embedding bookkeeping in place, so the second sync onward skipped re-embedding and then failed a consistency check reporting zero indexed points. The rebuild now clears that bookkeeping in step with the vectors, so memory can be synced repeatedly.
- **Managed memory no longer feeds back into itself.** Atomic extraction skips docmancer-managed blocks before indexing, so repeated sync and apply cycles cannot turn generated memory into progressively nested copies. CLI and desktop syncs now share an atomic schema stamp and process lock so either surface can safely rebuild the same local index.
- **`memory audit` precision and coverage.** The high-entropy heuristic no longer flags a long identifier just because a secret-sounding word (`apiKey`, `token`, and similar) appears anywhere in the preceding text; it now requires the keyword to sit immediately before the value, as in a real `key: value` assignment. Session ids (UUIDs) and filenames with a common extension (`.md`, `.py`, `.jsonl`, and similar) are no longer misreported as secrets. Added dedicated high-severity detectors for Anthropic, Stripe, Google, GitHub fine-grained, and npm tokens, JWTs, and database connection strings (skipping documented placeholder passwords like `user:password@localhost`). A single secret matched by more than one pattern is now reported once, at its most specific type and severity, instead of twice.
- **Branded `memory audit` output.** `docmancer memory audit` now prints the docmancer banner, a severity breakdown, and color-coded severity badges and dividers for each finding (plain text when colors are disabled or output is piped). The `docmancer/cli/ui.py` module gained shared `severity_style()` and `rule()` helpers for this and future commands.

## [0.6.12] - 2026-07-07
### Added

- **Memory audit.** `docmancer memory audit` scans harvested agent memory before redaction and reports likely secrets with severity, detector type, masked excerpt, short source label, line number, fingerprint-based dedupe, JSON output, include/exclude filters, agent filtering, and CI-friendly failure mode.
- **Reusable secret detector.** Secret detection now returns structured findings for audit while preserving redaction compatibility for sync, export, and provider flows. The first detector set covers existing token patterns, key-value secrets, private key blocks, and conservative high-entropy contextual tokens.

### Changed

- **Short human paths.** Human CLI output now prefers `~` or compact labels instead of full home-directory paths across memory status, sources, clear, apply, export, hook context, MCP install/doctor, OKF doctor, and advanced Qdrant messages. JSON keeps raw paths and adds display paths where useful.
- **Memory-first documentation.** README, wiki pages, and installed memory skill templates now lead with hook-first memory recall, audit, sources, and optional consolidation. Docs retrieval remains documented as a secondary workflow on the same local engine, and Qdrant is framed as advanced compatibility.
- **Release workflow cleanup.** The publish workflow now relies on the full test suite, wheel verification, and Twine checks without a separate smoke CLI step.

### Removed

- **`memory extract`.** The overlapping extraction command, MCP tool, schema, helper code, examples, templates, and docs references were removed. `memory consolidate` remains as the optional review-only maintenance path.
- **Legacy smoke script.** Removed `scripts/smoke_test.sh`; release validation now runs through pytest, wheel verification, and artifact checks.

## [0.6.11] - 2026-07-07
### Added

- **Hook-based memory recall.** `docmancer install claude-code --hooks` and `docmancer install codex --hooks` install local `SessionStart` and `UserPromptSubmit` hooks that inject bounded, source-attributed memory snippets only when relevant matches clear the threshold. `docmancer memory hook-context` is the read-only hook entrypoint, and `docmancer remove <agent> --hooks` removes the hook config.
- **Hook runtime hardening.** Hook recall now allows a 1,000 ms internal budget by default, installs command hooks with a 2 second outer timeout, and avoids letting broad `SessionStart` recall suppress later prompt-specific memories in the same session.
- **Codex hook contract coverage.** The Codex hook path is covered against the documented `hooks.json` config shape and `hookSpecificOutput.additionalContext` output envelope.

### Changed

- **Consolidation is now optional OpenRouter-backed maintenance.** `docmancer memory extract` and `docmancer memory consolidate` now expose only `--provider openrouter`; agent-CLI generation providers and automatic OpenRouter fallback from those providers were removed from the drafting path.

## [0.6.10] - 2026-07-06
### Changed

- **Branded, detailed `memory sync` output.** `docmancer memory sync` now prints the docmancer ASCII banner and a breakdown of what was indexed: entries by agent and by kind, total characters across sources and sections, and the local index path. The dry-run preview gains the same banner and a by-kind and by-scope breakdown. The brand header and status-line helpers moved into `docmancer/cli/ui.py` so the CLI shares one implementation.
- **Faster, bounded memory consolidation.** `docmancer memory consolidate` now compacts intermediate batch drafts before merge rounds, so verbose provider output does not recursively create huge second-stage prompts. The final markdown also summarizes source provenance instead of printing every source path as a long appendix.
- **Provider-aware consolidation concurrency.** OpenRouter consolidation now defaults to three parallel batch requests, Codex defaults to two, and `--concurrency` can override the provider-specific default. OpenRouter requests also prefer high-throughput structured-output routes.

## [0.6.9] - 2026-07-06
### Fixed

- **Headless Claude auth hint.** The agent CLI auth-failure hint now points at `claude setup-token` (the fix for the headless `claude -p` path docmancer runs) and notes that an interactive `claude` login alone does not authenticate headless use. The login-detection matcher was also tightened so unrelated errors containing substrings like "catalog" no longer get an authentication hint appended.
- **Provider-backed consolidation reliability.** OpenRouter consolidation now uses smaller default batches, a larger output cap, and one structured-output retry when a provider returns malformed JSON. Agent CLI providers now get a longer default timeout so large Codex consolidation batches do not fail at the generic 180 second provider timeout.

## [0.6.8] - 2026-07-06
### Fixed

- **OpenRouter preflight token floor.** The OpenRouter preflight no longer sends `max_tokens: 1`, which upstreams that map it to `max_output_tokens` (Azure/OpenAI) reject with an HTTP 400 below their minimum of 16. This restored the OpenRouter fallback for `docmancer memory consolidate` and related commands.
- **Actionable agent CLI auth errors.** When an agent CLI reports failure inside its JSON result envelope (for example Claude Code returning `is_error: true` with "Not logged in"), docmancer now surfaces the human-readable message plus a sign-in hint instead of the raw JSON blob, and treats an `is_error` envelope as a failure even when the CLI exits zero.

## [0.6.7] - 2026-07-06
### Changed

- **Memory-first product surface.** CLI help, README, wiki pages, and installed docs skill templates now describe docmancer as a local memory recall tool first, with docs retrieval running on the same engine.
- **Doctor memory visibility.** `docmancer doctor` now reports whether the local memory index exists and how many memory sources are indexed.
- **Agent provider isolation docs.** README and wiki guidance now spell out how agent-backed drafting runs in a temporary workspace, read-only or plan mode, without recursive `docmancer memory` calls.

### Fixed

- **Strict structured-output schemas.** Provider schemas now set `additionalProperties: false` recursively on nested objects and mark object properties as required, matching Codex/OpenAI strict structured-output validation.
- **Claude Code MCP preflight.** Agent-backed memory drafting now passes an explicit empty `mcpServers` record to Claude Code, avoiding invalid MCP configuration failures when strict MCP config validation is enabled.
- **Provider failure diagnostics.** Long agent CLI failures are truncated to the useful head and tail, and OpenRouter HTTP errors now include the provider response body instead of only a generic status code.

## [0.6.6] - 2026-07-06
### Added

- **Agent-first memory drafting.** `docmancer memory extract` and `docmancer memory consolidate` now default to `--provider agent`, which uses an installed coding-agent CLI when available. Explicit providers include `claude`, `codex`, `gemini`, `opencode`, `cline`, `github-copilot`, `cursor`, and `openrouter`.
- **Agent provider checks in doctor.** `docmancer doctor` now reports which headless coding-agent CLIs are available for memory drafting.
- **OpenRouter fallback from agent providers.** When `OPENROUTER_API_KEY` is set, agent-provider setup, preflight, and generation failures now retry through OpenRouter before failing the memory draft command.

### Changed

- **OpenRouter is now the direct cloud fallback.** Use `--provider openrouter --model <model-id>` for API-key-backed memory drafting when you want a direct cloud API path.
- **Memory apply targets expanded.** `docmancer memory apply --agent` now supports `gemini`, `opencode`, `github-copilot`, and `cline` in addition to `codex`, `claude-code`, and `cursor`.
- **Live CLI validation now exercises agent providers.** `scripts/live_cli_integration.sh` uses `DOCMANCER_LIVE_MEMORY_PROVIDER` and `DOCMANCER_LIVE_MEMORY_MODEL` for real-memory consolidation, with an optional OpenRouter fallback smoke when `OPENROUTER_API_KEY` is exported.
- **Provider failures are reported cleanly.** Agent-provider and OpenRouter fallback errors now surface as concise CLI messages without tracebacks.

### Removed

- **Standalone cloud SDK surfaces.** Removed the old standalone cloud SDK dependency, direct cloud-provider paths, cloud moderation, OCR, and non-agent embedding surfaces.

## [0.6.5] - 2026-06-21
### Added

- **OpenRouter fallback for memory consolidation.** `docmancer memory consolidate --provider openrouter --model <model-id>` can now use any OpenRouter chat model id for the review-only draft path, with `OPENROUTER_API_KEY` as the only required provider-specific setting. OpenRouter became available as an explicit fallback at that time.

### Fixed

- **Provider-backed memory consolidation no longer appears to hang.** `docmancer memory extract` and `docmancer memory consolidate` now stream each structured-output response instead of waiting for the whole buffered reply. A large consolidation can take minutes to generate, during which the old buffered call sent no bytes and tripped the per-request read timeout (surfacing as a silent hang or a "read operation timed out" failure). Streaming keeps the connection active so the finite timeout only fires on a genuinely stalled stream, and a live "receiving response" heartbeat reports incoming bytes and elapsed time per batch.

### Changed

- **Memory consolidation is more bounded by default.** `docmancer memory consolidate` now targets smaller request batches by default, adds `--max-output-tokens`, and adds `--draft-quality fast` for a more compressed draft with smaller batches and output caps.
- **Live release validation.** `scripts/live_cli_integration.sh` now runs real agent memory consolidation with `--limit 0`, so the release smoke test covers oversized real-memory batching instead of only tiny synthetic memory.

## [0.6.4] - 2026-06-19
### Fixed

- **Provider-backed memory preflight.** `docmancer memory extract` and `docmancer memory consolidate` now send a tiny provider request before any large memory payload, so API key, SDK, network, and account failures surface before batch consolidation begins.
- **Provider request visibility and bounds.** Hosted-provider-backed memory commands now log each API request before sending it, including the resolved model, timeout, and estimated input tokens. `--timeout` bounds each request with a finite 180 second default, while `0` leaves the provider default in charge.
- **Current SDK compatibility.** Hosted-provider-backed memory, moderation, OCR, and embedding paths now share one client loader that supports current generated SDK layouts and older top-level exports. Embedding providers also pass the same timeout through to provider API calls.

## [0.6.3] - 2026-06-19
### Fixed

- **Provider memory context limits.** `docmancer memory extract` and `docmancer memory consolidate` now split selected memory into budgeted provider requests and merge the results, preserving all selected text instead of trimming oversized prompts or failing after upload.

## [0.6.2] - 2026-06-19
### Added

- **Google Open Knowledge Format (OKF) support.** `docmancer memory export --format okf` writes the indexed cross-agent memory as a conformant OKF bundle (a directory of markdown files with YAML frontmatter, a root `index.md` carrying `okf_version`, per-directory listings, and a `log.md`). Local and keyless; secrets are redacted first. `docmancer okf doctor <bundle>` validates conformance (parseable frontmatter and a non-empty `type` on every concept file; broken cross-links reported as warnings).
- **OKF as an output and input format.** `docmancer fetch <url> --format okf` emits fetched docs as OKF concept files; `docmancer memory consolidate --format okf` writes a review-only OKF bundle draft. Ingesting an OKF bundle directory skips reserved `index.md` / `log.md` files and lifts `type` / `tags` / `timestamp` frontmatter into the index.
- **Hosted OCR ingest.** `docmancer ingest <pdf|image> --ocr cloud` extracts markdown from PDFs and images via an optional cloud OCR path before indexing. The default ingest path stays local and keyless.
- **Hosted moderation guard.** `--moderate` on `memory extract` / `memory consolidate` runs provider-backed moderation first and drops entries flagged as privacy-sensitive (pii, financial, health, law) before the main cloud call. Off by default.
- **Code embeddings provider.** An optional cloud code-embedding provider was added for code-heavy corpora. The default provider stays `model2vec` (local, offline). `docmancer doctor` flags a missing cloud API key when cloud embedding providers are configured.

### Fixed

- **SDK compatibility.** Hosted-provider-backed memory commands and cloud embedding providers now support current generated SDK layouts while preserving compatibility with older top-level exports.

## [0.6.1] - 2026-06-18
### Changed

- **`docmancer memory apply`:** defaults to `master-memory-draft.md` when `--from` is omitted, so the common `memory consolidate` then `memory apply --agent <agent>` flow works without repeating the draft path. If the default draft is missing, the CLI prompts for a reviewed draft path instead of failing immediately.
- **Privacy wording:** clarifies that sync and recall stay local, while optional hosted-provider-backed commands send selected privacy-redacted memory text after a cloud-use confirmation. README, command help, the installed memory skill, and command reference now describe the SQLite-backed memory index files accurately.

## [0.6.0] - 2026-06-18
### Added

- **Local memory harness.** `docmancer memory` discovers, indexes, and recalls the memory and instruction files your coding agents already wrote on this machine (Claude Code agent memory, Codex memory, Cursor and repo-level `CLAUDE.md` / `AGENTS.md`). Subcommands: `scan`, `sync` (`--recreate`, `--dry-run`, `--include`, `--exclude`), `query`, `status`, `clear`.
- **`setup` indexes memory by default.** `docmancer setup` warms the static embedding model once and indexes all local agent memory. Opt out with `--no-index-memory`; preview with `--dry-run`.
- **Privacy controls.** Secrets are redacted on index; `--dry-run` previews without writing; `--include` / `--exclude` scope the harvest on both file path and project scope. Nothing is uploaded; the index is a local SQLite file removable with `docmancer memory clear`.
- **`docmancer-memory` agent skill** installed alongside the docs skill for Claude Code and Codex.
- **Exhaustive memory discovery.** Discovery now spans 9 external agents (opencode, crush, goose, qwen, continue, cline, windsurf, gemini, github-copilot) plus Roo Code and Zed, alongside upgraded Claude Code (`~/.claude/CLAUDE.md`, `~/.claude/rules`, recursive project memory), Codex (recursive `~/.codex/memories`, `AGENTS.override.md`), Cursor (`~/.cursor/rules` and `skills`), and repo-instruction harnesses (9 instruction files, 7 rule dirs, project roots recovered from Claude, Cursor, Gemini, and Codex sessions). Covers global and project memory, instructions, and rules; config-extensible via `discovery.disabled` / `discovery.extra_sources` and privacy-filtered.
- **`docmancer memory sources`** lists every indexed source with provenance (agent, type, scope, title, path, char count), with `--agent` / `--scope` / `--type` / `--json` / `--preview` filters.
- **Built-in hosted-provider-backed memory** under `docmancer memory`: `extract` (structured facts) and `consolidate` (review-only master-memory draft). Both fail gracefully when no key is set or the API call fails (clear message, non-zero exit, no partial write), print a cloud-use notice, run privacy redaction first, and never change the local-only commands or write agent files.
- **`docmancer memory apply`** materializes a reviewed consolidated draft into an agent's native file (Codex, Claude Code, Cursor) inside a managed block, with a timestamped backup and confirmation. Local, keyless, and never automatic.
- **Bidirectional recall instruction injection.** `docmancer install codex` and `docmancer install claude-code` now also inject a docmancer recall instruction into the agent's always-loaded file (`~/.codex/AGENTS.md` and `CLAUDE.md`, managed block), mirroring the existing Cursor fallback, so the on-demand pull path fires in both directions.
- **Optional cloud embeddings provider** for users who want hosted embedding generation; default stays `model2vec`.
- **Packaged `docmancer-mcp` stdio MCP server** with local memory and docs search tools (`docmancer_memory_search`, `docmancer_docs_search`, `docmancer_memory_status`, `docmancer_sources_list`) plus optional cloud drafting tools when the relevant cloud key is set. `docmancer mcp serve` / `doctor` / `install {codex,claude-code,claude-desktop}`. Requires the `mcp` extra.

### Changed

- **Static embeddings by default.** The default embeddings provider is now `model2vec` (`potion-base-8M`, 256-dim), vendored in the package at build time, so there is no large model download and no network needed at runtime. The previous FastEmbed `bge-base-en-v1.5` (~500 MB) path and managed Qdrant move to the optional `embeddings-heavy` extra (`pipx install "docmancer[embeddings-heavy]"`).
- **`sqlite-vec` is the default vector store** and **hybrid is the default retrieval mode.** Hybrid runs lexical + dense on the default single-file engine (no daemon) and degrades to lexical when no vector store is available. Sparse (SPLADE) runs only on the optional Qdrant backend.

### Fixed

- **`QdrantStore`:** pass `check_compatibility=False` when constructing `QdrantClient` (HTTP and gRPC) so the pinned managed server (`v1.14.1`) does not trigger noisy client-or-server version warnings against newer `qdrant-client` installs. Replaces warning filters with the supported client flag.
- **Capability-aware hybrid:** vector stores advertise `supports_sparse`, and the dispatcher only schedules sparse search when the backend supports it, so hybrid no longer fails on dense-only `sqlite-vec`.
- **`sqlite-vec` threading:** connections open with `check_same_thread=False` so the hybrid dispatcher can run dense search in a worker thread without a cross-thread `ProgrammingError`.

## [0.5.2] - 2026-05-16
### Added

- **`docmancer clear`:** removes docmancer-owned state in one step: `~/.docmancer/` (config, SQLite FTS5 index, extracted docs, embeddings cache, managed Qdrant storage, MCP packs), `~/.cache/fastembed/`, and any `~/.cache/huggingface/hub/models--Qdrant--*` paths the qdrant_client embedding helper has pulled. Stops managed Qdrant first when it is running. Flags: `--yes`, `--dry-run`, `--keep-config` (keep `~/.docmancer/docmancer.yaml`), `--keep-models` (skip FastEmbed and Hugging Face caches). Other publishers' Hugging Face caches are not touched.
- **Embedder metadata for vector collections:** `index-meta.json` under the docmancer home directory plus embedder fields on the docmancer Qdrant ownership sentinel, so ingest and query can detect a collection built with a different provider, dense model, vector dimension, or sparse model than the current configuration (`IndexMismatchError` with rebuild guidance).
- **`docmancer query --allow-degraded`:** in dense, sparse, or hybrid modes, vector construction failures, empty collections, or Qdrant read errors raise `HybridRetrievalError` by default; the flag opts into lexical (or partial-signal) fallback and surfaces per-source failure messages.

### Changed

- **Config:** legacy singular `embedding:` YAML is dropped instead of renamed to `embeddings:`, so upgrades do not keep pinning the pre-0.5.0 default small dense model when the 0.5.x stack expects `BAAI/bge-base-en-v1.5`.
- **`ingest --recreate`:** best-effort deletes the configured Qdrant collection and clears persisted embedder metadata before re-ingest so model or dimension changes rebuild from a clean collection.
- **Vector sync:** Qdrant collection size uses the live FastEmbed-reported dense dimension (config is a hint only); after bulk upsert, point counts are verified so dimension mismatches against stale collections fail loudly instead of reporting success with an empty index; embedding batches log `embedding sections N/M` progress; `embed_with_cache` accepts an optional progress callback.
- **`DocmancerAgent` ingest:** vector indexing failure after a successful FTS5 ingest now raises `RuntimeError` instead of only logging a warning.
- **Hybrid retrieval CLI:** vector store or embeddings provider construction errors propagate in non-lexical modes unless `--allow-degraded` is set; `_run_dispatch_query` returns structured failure details for degraded paths.
- **Ingest logging:** `[embed]` styling for embedding-related lines; `httpx`, `httpcore`, and `qdrant_client` loggers default to WARNING during ingest to cut noise.
- **`doctor`:** reuses a single managed Qdrant status probe; reports collection point counts, embedder metadata from the sentinel or sidecar, an error when the collection has zero vectors while SQLite has sections, and whether `HF_TOKEN` is set for FastEmbed downloads.
- **`QdrantStore`:** suppresses qdrant-client library version mismatch warnings; ownership sentinel payload stores embedder metadata; `collection_metadata()` reads it for pipeline checks.

### Fixed

- **Hybrid query token metrics:** lexical hydration used by the hybrid dispatcher now fills the same pack-level token estimate metadata as the pure lexical path, so default CLI output no longer shows near-zero token totals for hybrid results.

## [0.5.1] - 2026-05-16
### Fixed

- **Config migration: forgive mixed legacy + new `vector_store` shapes.** Pre-0.5.0 installs left configs with both `local_path` / `db_path` (legacy) and `provider` / `url` / `collection` (new), so a fresh 0.5.0 setup against a leftover `~/.docmancer/docmancer.yaml` failed with `ValueError: vector_store config mixes legacy fields ... with new fields ...; pick one shape.` The mixed-shape case now warns and drops the legacy fields instead of raising; managed Qdrant ignores user-supplied `local_path` since the binary lives under `~/.docmancer/qdrant`.
- **Config migration: rename `vector_store.collection_name` to `collection`.** Pre-0.5.0 configs used `collection_name`; the new schema uses `collection`. Rename transparently so the user's Qdrant collection name is preserved across upgrades instead of silently dropped to the default.
- **Config migration: rename `embedding:` block to `embeddings:`.** Pre-0.5.0 configs used the singular `embedding:` block. The new schema uses `embeddings:`. Migrate transparently so the user's provider / model selection survives an upgrade.

### Changed

- **README:** refreshed the hero **`readme-assets/demo.gif`** demo recording.

## [0.5.0] - 2026-05-15
### Added

- **Local-first RAG pipeline:** `docmancer ingest` now indexes PDF, DOCX, RTF, and HTML in addition to Markdown and plain text via new loaders under `docmancer/connectors/parsers/`. Install with `pip install docmancer[local]` for the optional parser dependencies.
- **Vector store abstraction:** new `VectorStore` interface with `SqliteVecStore` (small-scale fallback) and `QdrantStore` (named dense vector, optional sparse, gRPC bulk upsert, ownership sentinel) under `docmancer[vector]`.
- **Managed Qdrant lifecycle:** `docmancer qdrant {up,down,status,upgrade,logs}` brings a docmancer-owned Qdrant up against the pinned `v1.14.1` release with platform-aware binary acquisition, PID/runtime files, port selection under `filelock`, telemetry disabled, and a clean `SqliteVecStore` fallback when the platform is unsupported.
- **Embeddings providers:** local FastEmbed (default `BAAI/bge-base-en-v1.5`) plus optional cloud stubs (`embeddings-voyage`, `embeddings-openai`, `embeddings-cohere`). Content-hash-keyed embeddings cache avoids re-embedding unchanged chunks.
- **Hybrid retrieval:** `docmancer query --mode {lexical,dense,sparse,hybrid} --explain` dispatches across FTS5, dense, and sparse signals and fuses with RRF (weighted or vanilla). Default mode auto-flips to `hybrid` when a Qdrant store is configured.
- **Hierarchical retrieval auto-enable:** `retrieval.hierarchical.auto` (default `true`) makes the dispatcher decide per-index. When the SQLite index contains at least `retrieval.hierarchical.auto_min_documents` (default `10`) distinct documents, the two-stage pass turns on without needing `enabled: true`. Explicit `enabled: true` still forces it on, and `auto: false` restores the legacy off-unless-enabled behaviour.
- **Router recipes doc page:** new `/docs/router-recipes` covers regex-driven `retrieval.routers` patterns (live-version pinning, Nice trademark classes, multi-product docset routing, SDK routing). `retrieval.routers` stays empty by default; recipes are opt-in per index.
- **Eval harness:** small story-corpus harness under `docmancer/eval/` for smoke-comparing retrieval modes; not the production TTAB harness.
- **`doctor`:** now reports loader availability, Qdrant status, embeddings provider, and vector/lexical drift.

### Changed

- **`ingest`:** new `--no-vectors` flag for FTS5-only runs. Default `ingest` auto-syncs vectors when an opt-in is present (`DOCMANCER_QDRANT_URL`, `DOCMANCER_AUTO_VECTORS=1`, or an installed managed binary); otherwise it is a silent no-op so first runs do not trigger background downloads or firewall prompts.
- **`inspect`:** groups section counts by format and warns on section/vector-store drift once vectors are indexed.
- **Safety: foreign Qdrant collections.** `QdrantStore.ensure_collection` now refuses to write the docmancer ownership sentinel into a pre-existing collection that does not already carry it. Users pointing `vector_store.collection` at a shared or pre-existing collection get a clear `PermissionError` instead of silently sharing it.
- **Safety: stale vector cleanup.** `sync_vector_store` now prunes vector-store points and `embedding_upserts` rows for chunk ids that have vanished from SQLite (e.g. after `ingest --recreate` or source removal), so dense/hybrid retrieval cannot resurrect points with no SQLite section to hydrate. Reported as `pruned=N` in the agent log.
- **Safety: bare YAML stays lexical.** `retrieval.default_mode` now only auto-flips to `hybrid` when the YAML explicitly opts in by including a non-empty `vector_store:` block. Configs that only set `index:` retain FTS5-only behaviour and never trigger managed-Qdrant lifecycle code.

### Removed

- **`docmancer bench`:** removed the benchmarking CLI group and the `docmancer.bench` package.
- **Bench-only optional extras:** removed `docmancer[bench]`, `docmancer[rlm]`, `docmancer[judge]`, `docmancer[llm]`, and `docmancer[ragas]`. (Note: `docmancer[vector]` is reintroduced here as the new vector/embeddings extra.)
- **Config:** removed supported `bench:` and legacy `eval:` config schema fields. YAML files that still contain those keys load with a deprecation warning and ignore them.
- **Legacy stubs:** removed the top-level `docmancer eval` and `docmancer dataset` bench-pointer commands.

## [0.4.9] - 2026-04-28

### Added

- **Open-Meteo built-in pack:** **`KnownOpenAPIRegistry`** can compile **`open-meteo@v1`** from the upstream OpenAPI **YAML** (override URL with **`DOCMANCER_OPEN_METEO_OPENAPI_URL`**). Injects **`servers`**, a stable **`operationId`** for **`/v1/forecast`**, and a no-auth contract so **`install-pack`** demos work without credentials.
- **Root `SKILL.md`:** MCP Tool Search workflow (search → validate safety → call → idempotency retry) aligned with installed packs.
- **`docmancer mcp remove`:** remove installed pack entries via **`docmancer mcp remove <package>[@<version>]`** (same uninstall plumbing as **`docmancer uninstall`**).
- **`docmancer install-pack --from-url`:** compile **`package@version`** from a public OpenAPI **3.x** or Swagger **2.0** spec URL into the local registry cache.
- **`compile_pack_from_url`** and **`UnsupportedSpecError`** (**`docmancer.mcp.registry`**): fetch a spec URL, validate shape, and emit pack artifacts.

### Changed

- **Known-source fallback:** replaces the Stripe-only compile path with a small **`_builders`** registry (**`open-meteo`** today); removes Stripe-specific **`operationId`** derivation from **`compile_openapi`**.
- **README:** hero uses **`readme-assets/api-mcp.gif`**; quickstart and API MCP walkthrough use **Open-Meteo**; **Commands** defers to **[wiki › Commands](./wiki/Commands.md)**; **What the agent sees** example slug and dispatcher wording updated.
- **Templates / wiki:** examples and copy use **`open-meteo@v1`** instead of Stripe where a keyless demo is intended.
- **`install-pack` usage errors:** examples cite **`open-meteo@v1`**.
- **`install-pack`:** on resolver miss, interactive TTY sessions prompt for an OpenAPI/Swagger URL, compile into **`~/.docmancer/registry/`**, then retry; non-TTY callers see the original error unless **`--from-url`** is passed.
- **`scripts/live_cli_integration.sh`** / **`scripts/mcp_stdio_smoke.py`:** integration and smoke paths follow Open-Meteo fixtures and neutral docs defaults (e.g. pytest docs / README).
- **Comments:** credential resolver docstring uses a neutral env example; idempotency TTL comment is vendor-agnostic.
- **Wiki:** **`Commands.md`** documents **`--from-url`**; **`Troubleshooting.md`** covers resolver-miss message, interactive prompt, and **`--from-url`** for CI.

### Tests

- MCP and agent tests updated for Open-Meteo slugs, contracts, and registry fallback behavior.
- **`scripts/live_cli_integration.sh`:** **`mcp remove`** help surface and post-reinstall removal flow.

## [0.4.8] - 2026-04-28

### Added

- **`docmancer.mcp.registry`:** **`default_registry()`** composes **`LocalRegistry`** (under **`~/.docmancer/registry/`** or **`DOCMANCER_REGISTRY_DIR`**), **`HostedRegistry`** (artifact API at **`DOCMANCER_REGISTRY_API_URL`** or **`https://docmancer.dev`** by default), and **`KnownOpenAPIRegistry`** (Stripe pack compiled from public OpenAPI when prebuilt artifacts are missing; override source with **`DOCMANCER_STRIPE_OPENAPI_URL`**).
- **OpenAPI pack builder:** **`build_openapi_pack`** and helpers emit **`contract.json`**, tool JSON, auth schema, provenance, and **`manifest.json`** with SHA-256 entries for install verification.

### Changed

- **`install-pack`:** **`install_package`** uses the composite resolver instead of filesystem-only **`LocalRegistry`**.
- **CLI:** **`install-pack`** prints **`Required credentials`** (was env vars) and propagates resolver **`FileNotFoundError`** text unchanged for clearer failures.
- **README:** documents resolver order (local cache → hosted API → Stripe OpenAPI fallback) and refreshes the example tool slug.
- **`scripts/live_cli_integration.sh`:** resolves temp **`HOME`** with **`pwd -P`**; network runs exercise the zero-config resolver (no **`DOCMANCER_REGISTRY_DIR`**); **`DOCMANCER_SKIP_NETWORK=1`** still seeds a local Stripe fixture; Stripe walkthrough search/assertions tolerate schema-driven path arg names.

### Tests

- **`test_mcp_registry_fallback`:** hosted vs local chain, Stripe **`build_openapi_pack`** smoke, and **`default_registry()`** integration.

## [0.4.7] - 2026-04-28

### Added

- **Default local pack registry:** **`~/.docmancer/registry/`** is created via **`ensure_dirs()`** and used when **`DOCMANCER_REGISTRY_DIR`** is unset. New **`paths.registry_dir()`** centralizes resolution (override still wins).

### Changed

- **`LocalRegistry`:** resolves packs from the default registry directory instead of requiring **`DOCMANCER_REGISTRY_DIR`** or an explicit client root; missing pack directories and missing artifacts raise clearer **`FileNotFoundError`** messages (expected **`{package}@{version}/`** layout and pointer to the pipeline repo).
- **README:** refreshed positioning for docs RAG vs API MCP packs, quickstart, and API MCP walkthrough aligned with the default registry path.
- **Wiki:** **`Configuration.md`** documents default **`~/.docmancer/registry/`** for **`install-pack`**; **`Troubleshooting.md`** removes the duplicated bench-specific FAQ (bench install paths remain in README, prior releases, and **`docmancer bench --help`**).

## [0.4.6] - 2026-04-27

### Added

- **RLM bench backend controls:** new flags on **`docmancer bench run`** to keep RLM runs bounded and debuggable. **`--rlm-max-iterations`** caps the root LM's iteration count per question (docmancer default **6**; upstream **`rlm.RLM`** default is **30**). **`--rlm-verbose`** enables the upstream rich trace. **`--rlm-log-dir PATH`** wires an **`RLMLogger`** so each completion writes a **`.jsonl`** trajectory that can be opened in the upstream visualizer. Matching fields added to **`BenchBackendConfig`** (**`rlm_max_iterations`**, **`rlm_verbose`**, **`rlm_log_dir`**).
- **`docmancer bench` elapsed timer:** every bench subcommand prints a final **`Elapsed: <seconds>s`** line via **`ctx.call_on_close`** on the group, so runs, datasets, reports, etc. show wall-clock time without extra flags.
- **`docmancer mcp`:** **`serve`** (stdio Model Context Protocol server with Tool Search meta-tools **`docmancer_search_tools`** and **`docmancer_call_tool`**), **`doctor`**, **`list`**, **`enable`**, and **`disable`** for packs under **`DOCMANCER_HOME`**.
- **`docmancer install-pack`** / **`docmancer uninstall`:** install or remove version-pinned API packs from a local registry (**`DOCMANCER_REGISTRY_DIR`**), with **`--expanded`**, **`--allow-destructive`**, and **`--allow-execute`**; **`http`**, **`noop_doc`**, and **`python_import`** executors; dispatcher applies credential resolution, wire-pinned headers, destructive-call gating, idempotency fingerprinting, SHA-256 artifact verification, and structured **`~/.docmancer/mcp/calls.jsonl`** logging (argument keys only, not values).
- **`docmancer install <agent>`:** registers the stdio MCP server in supported agent configs when installing skills, where applicable.
- **`scripts/mcp_stdio_smoke.py`:** executable smoke test that drives **`docmancer mcp serve`** via the official MCP client SDK (must run with the same Python environment as an editable **`pip install -e ".[dev]"`** install).

### Changed

- **Dependencies:** add **`mcp>=1.0.0`** so installs include the MCP SDK used by **`docmancer mcp serve`** and the packaged agent guidance.

### Fixed

- **RLM bench backend:** runs no longer default to **30 iterations** per question, which made long datasets appear to hang and get killed by outer harnesses before the per-question timeout fired. The new iteration cap plus exposed logger make slow questions diagnosable instead of silent.

### Tests

- **`test_rlm_backend`:** new asserts that **`--rlm-max-iterations`**, **`--rlm-verbose`**, and **`--rlm-log-dir`** flow from CLI into **`BackendConfig.extra`** and onto **`rlm.RLM(...)`**; CLI output contains **`Elapsed:`**.
- **MCP:** new **`tests/test_mcp_*.py`** modules covering CLI wiring, dispatcher, installers, executors, credentials, idempotency, doctor, paths, logging, slug parsing, SHA verification, and agent **`install`** MCP handshake behavior.

## [0.4.5] - 2026-04-21

### Added

- **`docmancer bench remove`:** delete local bench **datasets** and/or **run** directories under **`.docmancer/bench/`** (optional **`--dataset`** / **`--run`** to restrict which side is removed). Does not drop SQLite index rows or cached built-in corpora.
- **`docmancer bench report`:** markdown output now includes a **Per-question results** table (id, question, expected answer, actual answer) so you can see exactly how each backend answered each dataset question. JSON output gains a **`per_question`** array with the same data plus top-retrieved source / excerpt / status / latency. Answers for retrieval-only backends (fts, qdrant) fall back to the top retrieved chunk excerpt since those backends do not generate text.
- **`docmancer bench compare --csv PATH`:** writes a CSV with two sections (metrics and per-question answers) so all runs' metrics and generated/retrieved answers can be inspected side by side in a spreadsheet.
- **Run snapshot:** **`config.snapshot.yaml`** records **`dataset_path`**, so reports can resolve the original dataset and show each question's expected answer alongside the backend's actual answer. Legacy runs without this field still render per-question tables with an empty expected column.

### Changed

- **Bench CLI:** richer **`short_help`**, **`epilog`** examples, and docstrings across **`bench init`**, **`dataset`**, **`run`**, **`report`**, **`list`**, and **`remove`** so `docmancer bench --help` and subcommand help read clearly in the terminal.
- **`docmancer setup`:** help and examples mention **`github-copilot`**; root **`--help`** epilog includes **`install github-copilot --project`**.

### Fixed

- **RLM bench backend:** pass **`model_name`** (not **`model`**) in **`backend_kwargs`** when constructing **`rlm.RLM`**, matching the upstream client contract (**`BaseLM`** / **`OpenAIClient`** et al.). Previously every question failed with **`ValueError: Model name is required for OpenAI client.`** because the **`model=...`** kwarg silently fell through into **`**kwargs`** and **`model_name`** stayed **`None`**.

### Tests

- **`test_remove_command`:** **`bench remove`** deletes dataset and run trees; **`--dataset`** / **`--run`** flags.
- **`test_rlm_backend`:** asserts **`model_name`** is passed through to **`rlm.RLM`**.
- **`test_runner_and_report`:** per-question loader merges retrievals/answers with dataset expected answers; single-run markdown renders the **Per-question results** table; **`bench compare --csv`** emits metrics + per-question sections; legacy runs without **`dataset_path`** in the snapshot still load with empty expected answers.

## [0.4.4] - 2026-04-21

### Added

- **`docmancer[bench]`** optional extra: one install path for **vector + rlm + judge + llm** (full local bench stack). **`docmancer[vector]`** and **`docmancer[rlm]`** now include **`docmancer[llm]`** so Qdrant question generation and RLM answering have provider SDKs in the same venv.
- **Bench config (`bench.backends`):** **`rlm_provider`**, **`rlm_model`**, **`rlm_max_chars`** (env **`DOCMANCER_BENCH_*`**) for the RLM backend; **`bench run`** adds **`--rlm-provider`**, **`--rlm-model`**, **`--rlm-max-chars`**, and documents **`--sandbox`** for upstream RLM environments.

### Changed

- **RLM bench backend:** uses **`rlm.RLM`** with auto-detected Anthropic / OpenAI / Gemini (or explicit provider passthrough), corpus truncation (**`rlm_max_chars`**, default **120000**), capabilities **`answer`** only (no synthetic **`retrieved`** list; retrieval metrics for RLM stay zero by design). Chunk overlap for expected answers falls back to the generated answer when **`retrieved`** is empty.
- **`bench dataset create --provider auto`:** tries each env-detected provider until an LLM SDK loads (skips missing SDKs with a clear message).
- **Qdrant bench backend:** prefers **`query_points`** on newer **qdrant-client** with fallback to **`search`**; populates **`chunk_index`** on retrieved chunks.
- **Recall@k:** counts distinct matched ground-truth sources (fixes over-counting when one hit matched multiple labels).
- **README / wiki / agent templates:** recommend **`pipx install 'docmancer[bench]'`**, pipx **`inject`** line for **`[llm]`** deps, and refreshed bench troubleshooting.

### Tests

- **`test_qdrant_backend`**, **`test_rlm_backend`**, **`test_answer_overlap_fallback`**, **`test_cli_config_flag_surface`**, and extended provider / metrics tests.

## [0.4.3] - 2026-04-21

### Added

- **`bench dataset use`:** optional **`--no-ingest`** to skip indexing the corpus; by default the command ingests the resolved corpus into the SQLite index (with **skip when already fully indexed** detection for **`.md`** / **`.txt`** sources) so **`bench run`** can retrieve without a separate **`docmancer add`**.

### Fixed

- **Bench metrics:** **MRR**, **hit rate**, **recall@k**, **precision@k**, and **citation coverage** treat portable **`ground_truth_sources`** (for example `newsletters/foo.md`) as matching absolute retrieved paths (for example under **`~/.docmancer/bench/corpora/lenny/`**), so built-in datasets score correctly across machines.

### Tests

- **`test_dataset_use_index_detection`**, **`test_metrics_matching`:** corpus index detection and suffix-based source matching.

## [0.4.2] - 2026-04-21

Release highlights: built-in **`docmancer bench dataset use lenny`** for a zero-config first run, **LLM-powered question generation** for **`bench dataset create --from-corpus`**, optional **`docmancer[llm]`**, and a packaging fix so **`docmancer[rlm]`** pulls the **`rlms`** PyPI distribution (the import surface remains **`rlm`**).

### Added

- **`docmancer bench dataset use <name>`:** installs a packaged built-in dataset and ensures its corpus is available. **`lenny`** is the first: 30 hand-authored questions over Lenny Rachitsky's public newsletter and podcast starter pack; the corpus is fetched on first use from [LennysNewsletter/lennys-newsletterpodcastdata](https://github.com/LennysNewsletter/lennys-newsletterpodcastdata), cached under **`~/.docmancer/bench/corpora/lenny/`**, with interactive license acceptance (**`--yes`** / **`-y`** to accept non-interactively, **`--refresh`** to re-fetch).
- **`bench dataset create --from-corpus`:** **`--provider`** (`auto`, `anthropic`, `openai`, `gemini`, `ollama`, `heuristic`), **`--model`**, and **`--questions-per-file`** for LLM-generated grounded questions with difficulties and expected answers; **`auto`** picks the first configured provider (Anthropic, OpenAI, Gemini, Ollama); **`heuristic`** keeps the heading-based shallow scaffold.
- Optional extra **`docmancer[llm]`:** Anthropic, OpenAI, and Google GenAI clients for bench question generation.
- Packaged **`docmancer/bench/data`** (for example bundled **`lenny/dataset.yaml`** and the question-generation prompt) shipped in wheels via hatch **`force-include`**.

### Changed

- **`docmancer[rlm]`** optional dependency: depends on PyPI **`rlms`** (not **`rlm`**); README, wiki, and pipx **`inject`** examples updated accordingly.
- **README, wiki, and agent skill templates:** bench quick-start copy highlights the Lenny built-in path and clarifies **`rlms`** for RLM.

### Tests

- **`tests/bench/`:** corpora resolution, LLM provider wiring, question generation, and related CLI coverage.

## [0.4.1] - 2026-04-21

## [0.4.0] - 2026-04-20

Release highlights: local **`docmancer bench`** (FTS, optional Qdrant + RLM), removal of the hosted registry CLI and **`eval`**, and config deprecations for **`registry:`** / **`eval:`** with migration notes below.

### Breaking changes

- **Registry removed.** The hosted registry commands `pull`, `search`, `publish`, `packs`, `audit`, and the `auth` group (`login`, `logout`) are gone. Re-ingest previously pulled content from source URLs with `docmancer add <source-url>`.
- **`docmancer eval` and `docmancer dataset generate/eval` removed.** They now hard-fail with pointers to `docmancer bench run` and `docmancer bench dataset create`.
- **Config:** the `registry:` key is ignored with a one-time warning. The `eval:` key is translated to `bench:` with a deprecation warning and will be removed in the next minor.
- **`[ragas]` pip extra renamed to `[judge]`.** The old name still works for this release only, with a deprecation warning, and will be removed in the next minor.

### Added

- **`docmancer bench`:** local benchmarking harness comparing FTS (stable, core), Qdrant vector (experimental, `docmancer[vector]`), and RLM (experimental, `docmancer[rlm]`) backends on the same corpus and question set.
- Subcommands: `bench init`, `bench dataset create/validate` (YAML v1 + legacy JSON accepted read-only), `bench run`, `bench compare`, `bench report`, `bench list`.
- Canonical artifact layout per run: `config.snapshot.yaml`, `retrievals.jsonl`, `answers.jsonl`, `metrics.json`, `report.md`, and `traces/` for RLM.
- `bench compare` enforces matching `ingest_hash` across runs (override with `--allow-mixed-ingest`) so backends are compared against the same corpus snapshot.
- Migration helper: `docmancer bench dataset create --from-legacy <path.json>` converts old `.docmancer/eval_dataset.json` files to the new YAML format.

### Migration notes

- Registry users: re-ingest from the pack's source URL with `docmancer add`.
- Old eval users: `docmancer eval` and `docmancer dataset eval` now fail fast. Use `docmancer bench run`.
- Legacy `.docmancer/eval_dataset.json` files: accepted read-only. Convert with `docmancer bench dataset create --from-legacy <path.json> --name <name>`.
- Install extras: `docmancer[judge]` is the new name for `docmancer[ragas]`. The old name works for this release only.

## [0.3.4] - 2026-04-15

### Added

- **`docmancer add`:** after indexing, prints **SQLite** and **extracted** paths with **on-disk sizes** and a total storage line (in addition to the section count).

### Changed

- **Pipeline URL discovery** (**`docmancer/connectors/fetchers/pipeline/discovery.py`**): discovery strategies take **`max_pages`** consistently; **robots.txt** sitemap and default **`/sitemap.xml`** paths respect the cap instead of growing without bound.
- **Sitemap parsing** (**`sitemap.py`**): **`max_entries`** limits how many URLs are collected; optional **`scope_base_url`** restricts sitemap index child fetches so unrelated sitemap children are skipped (for example blog vs docs trees).

### Fixed

- **Sitemap:** skip XML responses larger than **10 MB**; cap sitemap index child expansion at **50** children to avoid excessive memory use on huge sites.

### Tests

- **`test_sitemap`:** max-entry stop and scoped index child selection.
- **`test_cli`:** ingest output includes storage summary paths and sizes.

## [0.3.3] - 2026-04-15

### Added

- **`docmancer install github-copilot`:** writes user **`~/.copilot/copilot-instructions.md`**, or with **`--project`** writes **`.github/copilot-instructions.md`**, merges the Cursor-style **`AGENTS.md`** block when needed, and sets **`github.copilot.chat.codeGeneration.useInstructionFiles`** in **`.vscode/settings.json`** so repository instructions load in VS Code.
- **`docmancer/templates/copilot_instructions.md`** template used for Copilot installs.
- **`setup`:** when VS Code or a **`github.copilot*`** extension directory is present under the user config path, invokes **`install github-copilot --project`** so new configs get per-repo Copilot instructions.

### Changed

- **README:** demo GIF is **`readme-assets/demo.gif`** (file added under **`readme-assets/`**).
- **`SKILL.md`:** registry-first workflow, **`auth`** commands, expanded supported agents (**`codex-app`**, **`codex-desktop`**, **`github-copilot`**), frontmatter **`version`** **0.3.2**.
- **Agent skill templates** (**`skill.md`**, **`claude_code_skill.md`**, **`claude_desktop_skill.md`**, **`cursor_agents_md.md`**): command examples use readable **`docmancer`** shorthand beside the resolved executable; registry examples favor **`pytest`**; **`publish`** and **`audit`** listed where relevant.
- **`doctor`:** includes **github-copilot** in the per-agent install path list.

### Tests

- **`test_install_cmd`:** **`test_install_github_copilot_project_creates_repo_instructions`** and **`test_setup_detects_vscode_and_installs_github_copilot_project_files`**.

## [0.3.2] - 2026-04-14

### Added

- **`pull` pack arguments:** HTTPS **registry pack page** URLs (for example `https://www.docmancer.dev/registry/<name>` with optional **`?version=`**) are normalized to **`name`** / **`name@version`** before download, so you can paste a link from the website.

### Changed

- **Default `registry.url`** is **`https://www.docmancer.dev`** (was **`https://registry.docmancer.dev`**). Override with **`registry.url`** in **`docmancer.yaml`** or **`DOCMANCER_REGISTRY_URL`** if you point at another deployment.
- **README** and **wiki** (**`Home`**, **`Architecture`**, **`Configuration`**) use the same default host in copy and examples.

### Tests

- **`test_registry_cli`:** **`test_registry_page_url_can_be_used_as_pack_ref`** covers **`_split_pack_ref`** for registry URLs with and without **`version`**.

## [0.3.1] - 2026-04-14

### Added

- **Registry CLI:** **`search`**, **`pull`**, **`packs`**, **`packs sync`**, **`publish`**, **`audit`**, and **`auth`** (**`login`**, **`logout`**, **`status`**, optional **`--token`**) backed by a registry HTTP client and local pack cache under **`registry.cache_dir`**.
- **`docmancer/connectors/fetchers/factory.py`** with **`build_fetcher`** (and related helpers) so **`DocmancerAgent`** and tooling share one code path for provider selection and **`WebFetcher`** construction.

### Changed

- **GitBook / Mintlify / web / GitHub fetch pipeline:** broader **`GitHubFetcher`** coverage, **`pipeline`** discovery and sitemap helpers aligned with the factory, and **`agent`** fetcher resolution simplified around **`build_fetcher`**.
- **README** and **wiki** (**`Home`**, **`Architecture`**, **`Commands`**, **`Configuration`**, **`Install-Targets`**, **`Supported-Sources`**): registry-first positioning, trust tier wording (**`maintainer_verified`**), hosted catalog vs local **`query`**, pipeline vs CLI scope, and **`registry.auto_update`** documented as reserved until wired.

### Tests

- **`test_fetcher_github`**, **`test_sitemap`**, **`test_web_fetcher`**, and related suites extended for the factory and GitHub fetch behavior.

## [0.3.0] - 2026-04-12

This release replaces the 0.2.x vector stack with a **SQLite FTS5** section index and reframes the CLI around **context packs** for agents. Treat it as a clean upgrade: re-index sources with **`docmancer add`** / **`docmancer update`** after installing.

### Breaking

- **Indexing and retrieval** use **SQLite FTS5** over heading-normalized sections instead of **Qdrant** and **FastEmbed** embeddings. Existing Qdrant data is not migrated; add or update each source again after upgrading.
- **`docmancer ingest`** is removed as a working command; the name is kept only to print an error that points to **`docmancer add`**.

### Added

- **`docmancer setup`** to create config, initialize the SQLite database, detect installed agents, and install skills (**`--all`** installs every supported integration non-interactively).
- **`docmancer add`** and **`docmancer update`** as the primary paths to fetch or read docs and refresh the SQLite index (GitBook, Mintlify, generic **web**, GitHub, local paths).
- **`docmancer query`** returns compact **context packs** with estimated docs-token savings; **`--format json`**, **`--expand`**, and **`--expand page`** tune how much surrounding content is included within the token **budget**.
- **`index`** settings (**`db_path`**, **`extracted_dir`**) and on-disk **extracted** markdown/JSON for inspection alongside the database.
- **Config compatibility:** if **`docmancer.yaml`** still has a legacy **`vector_store`** block but no **`index`** section, **`db_path`** / **`local_path`** is mapped to **`index.db_path`** so project configs keep a sensible database location. Paths that look like a SQLite file (**`.db`**, **`.sqlite`**, **`.sqlite3`**) map as-is; a **directory** path (typical old Qdrant **`local_path`**) maps to **`.docmancer/docmancer.db`** next to the config instead.

### Removed

- The **knowledge vault** surface area from 0.2.x (**`vault`** commands, **Obsidian**-specific flows, **cross-vault** **`query`**, **`init --template vault|obsidian`**, publish/install/registry features tied to vaults).
- **ArXiv** fetcher and the previous **Anthropic-first setup wizard** / **Langfuse** telemetry stack that shipped with the old agent implementation. **`docmancer eval`** remains for deterministic retrieval metrics; optional **`--judge`** uses **Ragas** and an API key when installed and configured.
- **`scripts/live_vault_integration.sh`** (vault end-to-end smoke script removed with the vault stack).

### Changed

- **`inspect`** and **`doctor`** report SQLite index stats, extract locations, and FTS5 availability instead of Qdrant chunk counts and locks.
- **`list`** and **`remove`** operate on SQLite-backed sources and docsets.
- **Dependencies:** core install no longer pulls **Qdrant** or **FastEmbed**; optional extras are trimmed to **`browser`** and **`ragas`** (see **`pyproject.toml`**).
- **README**, **wiki**, **packaged agent templates**, and **root `SKILL.md`** describe **`setup`**, **`add`**, **`update`**, and **`query`** for the new workflow (**`SKILL.md`** frontmatter **`version`** **0.3.0**).
- **`docmancer query`:** **`--expand page`** is accepted as a second token after **`--expand`** (Click **`allow_extra_args`** on the command).
- **Add/update logging:** progress prefixes use **`[index]`** and **`[store]`** instead of embedding and vector-store wording.
- **Root `docmancer.yaml` example:** **`index`**, **`query`**, and **`web_fetch`** keys match the SQLite workflow.
- **`scripts/live_cli_integration.sh`:** runs **`python -m docmancer`**, uses **`add`**-oriented env names, and list output expectations use “indexed” wording. By default it **`tee`**s stdout and stderr to a timestamped log under **`scripts/`** (override with **`DOCMANCER_LIVE_LOG_FILE`**, disable with **`DOCMANCER_LIVE_NO_LOG=1`**); the run banner prints the log path.

### Fixed

- **`remove --all`:** when there is nothing to remove, print a short message and exit successfully instead of treating it as an error.
- **`query --expand page` (SQLite):** expansion stays within the logical page bounded by level-1 headings instead of returning every section in the source (which was wrong for single-file **`llms-full.txt`**-style docsets). The matching section is ordered first so token-budget packing still prioritizes the hit.
- **Default query token budget** is **2400** (was **1200**); override via **`query.default_budget`** or **`DOCMANCER_QUERY_DEFAULT_BUDGET`**.
- **SQLite FTS retrieval:** re-ranks BM25 hits to downrank long and boilerplate/legal sections, boost title and early-body overlap with the query, and skip duplicate section bodies (common when the same block appears multiple times in aggregated sources). Stopwords are stripped from the FTS query to reduce noise.
- **Agent `query`:** when **`expand`** is not passed, uses **`query.default_expand`** from config instead of treating it as unset.
- **`doctor`:** when the resolved **`docmancer`** on **`PATH`** is not the same executable as the running interpreter, prints a line showing **`python -m docmancer`** style invocation.

### Tests

- Test suite refocused on the SQLite agent, CLI, fetchers, and eval paths; large vault- and Qdrant-oriented modules from 0.2.x are dropped with that code.
- **`test_cli`:** **`query --expand page`** passes **`expand="page"`** to the agent.
- **`test_config`:** legacy **`vector_store.local_path`** pointing at a **directory** resolves to **`.docmancer/docmancer.db`** under the config parent.

## [0.2.3] - 2026-04-10

### Added

- **`docmancer obsidian`:** **`discover`**, **`sync`** (including **`--all`** and **`--pick`**), **`status`**, and **`list`** for Obsidian vault discovery, incremental sync, and inventory.
- **`docmancer ingest`** with an **`obsidian://`** vault name: resolve the vault from Obsidian app config or the registry and run the same sync path as **`obsidian sync`**.
- **`docmancer query --cross-vault`:** freshness pass via **`_maybe_auto_scan`** over targeted vaults (all vaults or **`--tag`**); query output can show **`canonical_source`**, **`author`**, and **`published`** when chunk metadata includes them.

### Changed

- **`init_obsidian_vault`** for existing **`docmancer.yaml`:** per-vault Qdrant collection **`obsidian_<slug>`** when replacing empty or default **`knowledge_base`**; migrate **`vault.scan_dirs`** to **`"."`** where needed; ensure manifest and Obsidian ignore updates; register the vault when reusing an on-disk config.
- **Document metadata:** manifest **`extra`** (for example clipper fields) is forwarded into indexed document metadata.
- **README**, **wiki** (**`Commands`**, **`Home`**, **`Vaults`**), and **agent skill templates** updated for the Obsidian workflow and command tables.
- **`vault open`:** shorter help text only.

### Fixed

- **`list`** / **`inspect`:** embedded Qdrant lock contention is reported as a clear **`ClickException`** instead of a traceback.
- **`doctor`:** warn when chunk stats are unavailable because embedded Qdrant is locked by another process.

### Tests

- **`test_cli`:** cross-vault auto-scan, **`--no-scan`**, and registry patching for cross-vault warnings.
- **`test_obsidian_integration`:** Obsidian init config migration and registry registration.
- **`test_vault_open`:** aligned with refactors.

## [0.2.2] - 2026-04-08

### Added

- **`vault.license`** in **`docmancer.yaml`** (**`VaultConfig`**, **`VAULT_LICENSE`**): required before **`vault publish`**; written to the vault **card** and enforced with a clear CLI error when missing.
- **`docmancer vault publish`:** **`--include-raw`** to ship **`raw/`** in the tarball (with redistribution warning); **`--with-index`** to upload a separate **`*-index.tar.gz`** Qdrant asset when **`raw/`** is included; **500 MB** default package size cap (overridable with **`--force`**); packaged **manifest** filtered to match included roots; **`generate_attribution_md`** (**`ATTRIBUTION.md`**) from per-file **`source`** / **`sources`** frontmatter (grouped by domain).
- **`docmancer vault install`:** **`--with-index`** to download a pre-built index asset when the release provides one; otherwise falls back to local embedding (same as before).
- **`docmancer vault browse`:** **`--refresh`** bypasses the discovery cache.
- **Vault discovery cache:** **`~/.docmancer/discovery_cache.json`** with **1 hour** TTL for **`VaultDiscovery.search`**.
- **Web extraction:** **`extract_metadata`** reads **`author`** and **`published`** from common **`<meta>`** tags for richer **`vault add-url`** frontmatter (**`source`**, **`author`**, **`published`**, **`description`**, **`tags`:** **`raw`**).

### Changed

- **`vault add-url`:** Frontmatter for new **raw** pages uses structured YAML (**`_build_frontmatter`**) aligned with **Obsidian Web Clipper**-style provenance.
- **`vault lint`:** **raw** entries require frontmatter **`title`**, **`source`**, and **`created`**.
- **README:** Demo GIF switched to **`readme-assets/vault-demo.gif`**; command tables reformatted.

### Tests

- Extended **`test_vault_cli`**, **`test_vault_installer`**, **`test_vault_lint`**, **`test_vault_operations`**, and **`test_vault_packaging`** for publish/install/lint/packaging behavior.

## [0.2.1] - 2026-04-07

### Changed

- **README:** Vault-first quickstart, **Two Workflows** (research vaults vs quick docs **`ingest`**), Obsidian adoption (**`vault open`**), refreshed hero line and benefit bullets, wiki TOC link.
- **Root `SKILL.md`:** Broader description and body for vaults, **`setup`** / **`doctor`** / **`init`**, docs retrieval vs vault commands, and cross-vault usage.
- **CLI copy:** Root **`--help`** docstring and epilog examples; **`init`** and **`list`** **`short_help`** strings; banner **TAGLINE** in **`docmancer/cli/ui.py`**.
- **`scripts/live_cli_integration.sh`:** Default **`DOCMANCER_LIVE_DOCS_URL`** sample ingest target is **`http://docs.bonzo.finance/`** (still overridable via env).

### Tests

- **`test_cli`:** Main help assertion updated for the new root CLI description.

## [0.2.0] - 2026-04-07

This release adds an optional **knowledge vault** workflow on top of the existing ingest-and-query path, plus **eval**, **query tracing**, **ArXiv/GitHub fetchers**, and expanded wiki documentation. Vault mode is opt-in; classic **`docmancer ingest`** behavior remains unchanged if you do not use **`init --template vault`**.

### Added

#### Knowledge vaults

- **`docmancer init --template vault`** with **`--name`** / **`--dir`**: structured vault layout (**`raw/`**, **`wiki/`**, **`outputs/`**, **`.docmancer/`**), **registry**, **manifest** (provenance and index state), **scanner**, **lint**, and **vault intelligence** (backlog, suggestions).
- **Vault CLI:** **`vault scan`**, **`status`**, **`add-url`**, **`lint`**, **`backlog`**, **`suggest`**, **`context`**, **`related`**, **`create-reference`**, **`tag`** / **`untag`**, **`browse`**, **`info`**, **`publish`**, **`install`** / **`uninstall`**, **`deps`**, and related wiring.
- **`docmancer vault open <path>`:** adopt an existing folder (for example Obsidian) without moving files; scaffold + symlink supported files into **`raw/`**, initial scan and index sync, optional **`--name`**, idempotent re-runs for new files.
- **Composition, discovery, gates, packaging, GitHub helpers, and installer** modules for publishing vaults, resolving dependencies, and installing from GitHub releases.
- **Vault graph** and **index compiler** for structured wiki navigation and compiled indexes.
- **`docmancer list --vaults`** to show registered vault roots.
- **`docmancer init --template obsidian`:** index an existing **Obsidian** vault in place. Discovers registered vaults from the Obsidian desktop app config (macOS, Windows, Linux), or use **`--dir`**. Sets **`scan_dirs: ["."]`** so the whole tree is tracked; adds **`.docmancer`** to Obsidian **`userIgnoreFilters`** when **`app.json`** exists; registers the vault in the local registry.
- **Scan-on-query freshness:** **`docmancer.vault.freshness.auto_scan_if_needed`** runs before **`vault status`**, **`search`**, **`context`**, and **`related`** when the manifest is newer than disk (with a configurable cooldown). **`VaultConfig.scan_cooldown_seconds`** (default **30**, **`VAULT_SCAN_COOLDOWN_SECONDS`**) limits repeated walks in one CLI session.
- **`--no-scan`** on **`docmancer query`** and the vault read commands above skips the automatic freshness scan.
- **Whole-vault scanning:** when **`scan_dirs`** includes **`"."`**, the scanner skips **`.obsidian`**, **`.git`**, **`.trash`**, and **`.docmancer`**, and infers **`ContentKind`** from folder names (for example **Clippings** as raw, **Notes** as wiki), frontmatter **`kind`**, **`source`** URLs, or image extensions.

#### Query and observability

- **`docmancer query --trace`** and **`--save-trace`** using **`DocmancerAgent.query_with_trace`** and the **telemetry** tracer.
- **`docmancer query --cross-vault`** and **`--tag`**; retrieved chunks can include **vault** attribution. Results merge **per-vault ranking** (fair interleaving by rank) instead of a single global score sort; vaults that are missing config or fail to query are reported in a **warning** line after output.

#### Eval

- **`docmancer eval`** subcommands and pipeline: **datasets**, **metrics**, **runner**, and **reports**.
- Optional **Ragas**-backed **`eval judge`** (install **`pip install 'docmancer[ragas]'`** with LLM deps as needed) for LLM-as-judge style checks.
- **Training dataset** builder and CLI hooks for exporting eval-oriented training data.

#### Setup, LLM, and telemetry extras

- **`docmancer setup`:** interactive wizard for **LLM** provider settings (for example Anthropic) written to **`docmancer.yaml`**.
- **`docmancer.connectors.llm`:** provider abstraction and **Anthropic** adapter for judge and related flows.
- Optional **Langfuse** trace sink under **`docmancer/telemetry`** (enable via extras / config as documented in wiki).

#### Fetchers

- **ArXiv** fetcher (**`docmancer/connectors/fetchers/arxiv.py`**) for paper metadata and content.
- **GitHub** documentation fetcher (**`github.py`**) for repo docs.

#### Packaging and scripts

- **PyPI optional extras** for **browser** (Playwright), **`llm`** (Anthropic), **`langfuse`**, and **`ragas`** (see **`pyproject.toml`**).
- **`scripts/live_vault_integration.sh`** for end-to-end vault smoke checks (alongside **`live_cli_integration.sh`** updates).

#### Documentation and skills

- **Wiki:** **[Commands.md](wiki/Commands.md)** reference, **[Vaults.md](wiki/Vaults.md)**, **[Cross-Vault-Workflows.md](wiki/Cross-Vault-Workflows.md)**, **[Vault-Intelligence.md](wiki/Vault-Intelligence.md)**, **[Evals-and-Observability.md](wiki/Evals-and-Observability.md)**, plus updates to **Architecture**, **Configuration**, **Supported-Sources**, **Troubleshooting**, **Home**, and **Install-Targets**.
- **Root `SKILL.md`** and **agent templates** (**`skill.md`**, Claude/Cursor variants) updated for vault, eval, cross-vault, **Obsidian-native** workflows (**`init --template obsidian`**, auto-indexing, folder heuristics), and new commands.

### Changed

- **0.2.x** release line on PyPI; **`SKILL.md`** frontmatter **`version`** aligned with the package.
- **`DocmancerConfig`** and related models extended for vault, eval, LLM, and tracing.
- **`QdrantStore`** and **`DocmancerAgent`** adjustments for vault indexing, tracing, and integration tests.
- **`QdrantStore` payload indexes:** always attempt **`create_payload_index`** for keyword fields (not only when a server **`url`** is set); on **`UnexpectedResponse`** (common for some embedded/local modes), log a warning and continue instead of failing or skipping the path silently.
- **`docmancer query`** (non-cross-vault): auto-scan uses the **vault root implied by the resolved config path** when a manifest exists there (not only the current working directory).
- **Vault registry:** shared **`_update_registry_last_scan`** after auto-scan, **`vault open`**, **`vault scan`**, and **`vault create-reference`** so **`last_scan`** stays consistent.
- **`.gitignore`:** ignore **`scripts/*.log`**.

### Tests

- Large suite additions for vault (CLI, registry, manifest, scanner, operations, intelligence, lint, packaging, publish, install, graph, index compiler), eval (metrics, pipeline, judge, training), fetchers (ArXiv, GitHub), telemetry, Langfuse sink, LLM provider, and **setup**.
- **`tests/test_vault_open.py`** for **`vault open`**; **`cross_vault_query`** tests live with vault operations; **setup** coverage in **`test_cli.py`**.
- Removed redundant standalone modules (**`test_cross_vault`**, **`test_eval_vault_integration`**, **`test_langfuse_sink`**, **`test_models_provenance`**, **`test_setup`**) in favor of consolidated or slimmer coverage; ongoing refactors in **`test_eval_metrics`**, **`test_eval_pipeline`**, **`test_telemetry`**, and **`test_models`**.
- **`test_freshness.py`**, **`test_obsidian.py`**, **`test_obsidian_integration.py`**, **`test_scanner_obsidian.py`** for Obsidian init, discovery, and scan-on-query behavior; expanded **`test_cli`**, **`test_vault_cli`**, **`test_vault_operations`**, and **`test_qdrant_store`** for **`query`**, cross-vault warnings, registry updates, and payload index handling.

## [0.1.11] - 2026-04-03

### Added

- **`docmancer install cline`:** installs the shared **`skill.md`** template under **`~/.cline/skills/docmancer/SKILL.md`** for the Cline VS Code extension (Cline Skills); use **`--project`** for **`.cline/skills/docmancer/SKILL.md`** in the current directory.
- **`docmancer doctor`:** reports whether the Cline skill path is present.

### Changed

- **`install --project`:** help text documents **claude-code**, **gemini**, and **cline** (not claude-code only).
- **`scripts/live_cli_integration.sh`:** runs **`install cline`** (global and **`--project`**); default live ingest **`--max-pages`** is **2** unless **`DOCMANCER_LIVE_MAX_PAGES`** is set.
- **README** and **wiki/Install-Targets.md:** document **cline** and **`--project`** for cline.
- **Tests:** CLI version tests assert against **`docmancer._version.__version__`** instead of a hard-coded string.

## [0.1.10] - 2026-04-03

### Added

- **`ingestion` config:** **`workers`** (default between 1 and 4, capped by **`os.cpu_count()`**), **`embed_queue_size`** (default **`4`**), overridable via **`docmancer.yaml`** / **`INGESTION_*`** env vars.
- **`web_fetch` config:** **`workers`** (default **`8`**), overridable via **`docmancer.yaml`** / **`WEB_FETCH_*`** env vars.
- **`docmancer ingest` flags:** **`--workers`** and **`--fetch-workers`** override the corresponding config for that run.
- **`QdrantStore.prepare_ingest()`** and **`upsert(..., prepare=...)`** so the agent can create or recreate collections once, then upsert many prepared batches without repeating collection setup per batch.

### Changed

- **Ingest pipeline:** worker pool pipelines **chunk → embed → store** with a bounded queue; **`ingest(path)`** for a directory loads all supported files first, then runs a single **`ingest_documents`** pass.
- **`WebFetcher`:** concurrent page fetches using **`ThreadPoolExecutor`** and **`workers`**; shared **`httpx`** client options factored for reuse.
- **FastEmbed dense and sparse embedders:** **thread-local** model instances so parallel ingest threads do not share a single **`TextEmbedding`** / **`SparseTextEmbedding`**.
- **`RateLimiter`:** per-host timing and backoff updated under a **lock** so concurrent web workers stay coherent.
- **CLI:** **`--version`**, **`-v`**, and **`--v`** print **`docmancer <version>`** and exit (replacing **`click.version_option`**).
- **README, example `docmancer.yaml`, and skill templates:** note **`ingestion.workers`**, **`ingestion.embed_queue_size`**, **`web_fetch.workers`**, and related **`embedding.*`** knobs for large ingests.
- **`scripts/live_cli_integration.sh`:** extended coverage for the new ingest and fetch paths.

## [0.1.9] - 2026-04-01

### Added

- **`display_path()`** in **`docmancer/cli/ui.py`:** formats paths for CLI output using **`~/...`** under the user home directory, **`./...`** when under the current working directory, and sensible fallbacks for relative paths and URLs.

### Changed

- **`doctor`**, **`install`**, **`init`**, and **`fetch`** use **`display_path`** for config, Qdrant, skill, zip, and saved-file lines so long absolute paths are easier to read in the terminal.
- **Ingest logging** uses each document’s **`source`** (page or file path) for chunk/embed/store progress lines instead of preferring **`docset_root`**, so multi-page ingests show the concrete URL or path being processed.

## [0.1.8] - 2026-04-01

### Added

- **`embedding` config:** `batch_size` (default `256`), `parallel` (default `0` for all cores), and `lazy_load` (default `true`), overridable via `docmancer.yaml` / `EMBEDDING_*` env vars; passed through **FastEmbed** dense and sparse embedders.
- **`scripts/live_cli_integration.sh`:** optional repo smoke script using an isolated `HOME` and temp project (fetch/ingest/query/install paths); removes its temp dir on exit unless `DOCMANCER_KEEP_TMP=1`.

### Changed

- **Ingest:** Per-document **embedding and upsert** run in **batches** of `embedding.batch_size` with **one Qdrant file lock per document**, reducing contention and matching FastEmbed batching; `QdrantStore` exposes **`document_lock`** and **`upsert` / `upsert_document`** accept **`already_locked`** for nested calls.
- **Qdrant (new collections):** **On-disk** dense vectors and **HNSW**, **memmap** optimizer threshold, and **keyword payload indexes** on `source` and `docset_root` (indexes apply on server Qdrant; local embedded mode unchanged for index effect).
- **`docmancer doctor`:** When local embedded Qdrant data exists, reports **chunk count**; warns at **20000+** chunks that **`remove --all`** and **re-ingest** applies on-disk layout optimizations.
- **README:** Documents new embedding keys, example YAML, and brief guidance for large local ingests; hero/table polish.
- **Skills / templates:** Note **`embedding.batch_size` / `parallel` / `lazy_load`** for large ingests and expanded **`doctor`** behavior.

## [0.1.7] - 2026-04-01

### Documentation

- **README:** Refreshed hero (tighter value proposition, benefit checklist, table-of-contents link); expanded **The Problem** with contrast to cloud doc tools; new **Why Local** section with a table on local-first indexing versus common concerns; updated closing line.

## [0.1.6] - 2026-03-31

### Added

- **Docset grouping:** `docset_root` metadata on ingested URL documents (GitBook/Mintlify `llms.txt` paths, web fetcher) stored in Qdrant payloads; **`docmancer list`** defaults to **one row per doc site** (newest ingest time). Use **`docmancer list --all`** for every stored page/file source.
- **`docmancer remove --all`:** drops the entire knowledge base (both chunk and document collections).
- **Grouped remove:** `docmancer remove <docset-or-source>` deletes a full **docset** when the argument matches stored `docset_root`, otherwise removes a single **exact source**; legacy rows without `docset_root` use **`infer_docset_root()`** heuristics for grouping and deletion.
- **Root-level `--config`:** `docmancer --config path/to/docmancer.yaml <subcommand>` merges with per-command `--config` (hidden on the top-level group, passed through to subcommands).
- **Ingest progress UX:** styled, stage-prefixed logging (`[site]`, `[chunk]`, `[embed]`, `[store]`, etc.) via `_IngestLogFormatter`; **`DocmancerAgent.ingest_documents`** logs chunking, embedding, and per-document progress (including a warning for very large documents).

### Changed

- **Qdrant upserts:** large ingests persist in **batches** (256 points) with progress logs to reduce memory spikes and clarify long writes.
- **`DocmancerAgent.remove_source`:** now returns `(bool, kind)` internally; **`remove_all_sources`** added for full wipe.
- **`VectorStore` protocol:** extended with `list_grouped_sources_with_dates`, `delete_docset`, `delete_all`, and `docset_root` on `upsert_document`.
- **Skills / templates:** document **`list --all`**, **`remove --all`**, and grouped default **`list`** behavior.

### Fixed

- **Qdrant deletes:** use a **scroll probe** before `delete` so “no matches” no longer reports success when nothing was removed.

## [0.1.5] - 2026-03-30

### Added

- **`web` ingest provider** and **`WebFetcher`:** generic pipeline for public doc sites that are not GitBook/Mintlify: homepage platform detection, discovery (`llms-full.txt`, `llms.txt`, sitemap, nav strategies), URL normalization and doc filtering, **robots.txt** checks, rate limiting and redirect tracking, HTML extraction via **trafilatura** and **markdownify**, content deduplication, and rich metadata. Optional **Playwright** fallback for JS-heavy pages (`docmancer ingest --browser`); install with **`pip install docmancer[browser]`** (or equivalent extras).
- **`docmancer ingest` flags:** `--provider web` (and **`auto`** now probes the site and chooses **gitbook**, **mintlify**, or **web**), **`--max-pages`**, **`--strategy`**, **`--browser`**.
- **Web fetch helpers** for generic doc sites (detection, discovery, extraction, filtering, robots, sitemap, rate limit, redirect, browser helper).
- **Tests** covering auto-detection, browser integration, discovery, extraction, filtering, robots, sitemap, rate limit, redirects, and web fetcher behavior.

### Changed

- **Dependencies:** `trafilatura`, `markdownify`, `w3lib`, `ultimate-sitemap-parser`, `beautifulsoup4`; optional extra **`browser`** → `playwright`.
- **`DocmancerAgent`:** routes URL ingest through auto-detection and **`web`** when appropriate; integrates the new fetcher stack.
- **`llms_txt`:** aligned with shared HTML/text validation used by the broader fetch pipeline.
- **README:** Updated for **`auto` / `web`** ingest, new CLI options, optional browser extra, and dependency/stack notes (structure trimmed vs. earlier long-form hero).

## [0.1.4] - 2026-03-30

### Changed

- **README:** Wizard logo next to the project title (`readme-assets/wizard-logo.png`, synced from the website mascot); MIT license badge via GitHub, explicit Python 3.11 / 3.12 / 3.13 badge; centered title uses HTML `<h1>` with the icon; PyPI version and CI badges unchanged.
- **CLI / skills:** Replaced em dashes with colons, commas, or semicolons in `docmancer init` output, the `install` command docstring, and skill templates (`skill.md`, Claude Code/Desktop, Cursor `AGENTS.md` fragment) for clearer plain-text rendering.

## [0.1.3] - 2026-03-30

### Added

- Shared CLI branding module (`docmancer/cli/ui.py`): ASCII banner, tagline, and helpers for TTY-aware color.
- `looks_like_html()` and stricter HTML cleanup (strip `script` / `style` / `nav` / `footer` / `header` blocks before generic tag removal).
- Tests for HTML vs markdown in the GitBook / `llms.txt` pipeline and unit tests for `html_utils`.

### Changed

- **`docmancer` / `--help`:** Main help uses the same banner and styling as other branded output.
- **`docmancer doctor`:** Opens with the banner; status lines use consistent `[OK]` / `[--]` / `[!!]` styling and colors.
- **`docmancer install`:** Summaries for every install target use the banner, colored status lines, and a single “Next:” line (Claude Desktop zip steps, Cursor restart, etc.).

### Documentation

- **README:** Major refresh: founder-style **Why I Built This** / **Who This Is For**, ASCII **Docmancer flow** diagram, deeper **How It Works** and **Why It Works** (hybrid dense + BM25, skills vs MCP servers, one index for every agent, file lock on Qdrant); **What It Solves** and **What It Does** sections; updated hero and table of contents; **Upgrade** subsection for `pipx upgrade` / `pipx reinstall`; explicit local-first and cross-platform install note; existing install/troubleshooting guidance retained where relevant.

### Fixed

- **`llms-full.txt` / `llms.txt`:** Ignore responses that are HTML (e.g. error pages) via `Content-Type` and content heuristics instead of treating them as valid llms text.
- **Pages linked from `llms.txt`:** When a URL returns a full HTML document, extract main content and record `format` metadata appropriately; skip empty results after extraction.

## [0.1.2] - 2026-03-30

### Documentation

- README aligned with the current CLI: install targets (including Gemini and Codex aliases), `--project`, and ingest providers.
- PyPI-friendly badges; clarified defaults for `fetch` output directory, `query` preview limit, and `inspect` output.
- Replaced a broken project-overview link with `CONTRIBUTING.md`.

## [0.1.1] - 2026-03-29

### Added

- Initial release on the restarted version line: fetch GitBook/Mintlify docs, local FastEmbed + Qdrant ingest, `docmancer query` / `list` / `remove` / `inspect` / `doctor`, and agent skill install targets (Claude Code, Cursor, Codex, OpenCode, Claude Desktop, Gemini, etc.).

[0.4.6]: https://github.com/docmancer/docmancer/compare/v0.4.5...v0.4.6
[0.4.5]: https://github.com/docmancer/docmancer/compare/v0.4.4...v0.4.5
[0.4.4]: https://github.com/docmancer/docmancer/compare/v0.4.3...v0.4.4
[0.4.3]: https://github.com/docmancer/docmancer/compare/v0.4.2...v0.4.3
[0.4.2]: https://github.com/docmancer/docmancer/compare/v0.4.1...v0.4.2
[0.4.1]: https://github.com/docmancer/docmancer/compare/v0.4.0...v0.4.1
[0.4.0]: https://github.com/docmancer/docmancer/compare/v0.3.4...v0.4.0
[0.3.4]: https://github.com/docmancer/docmancer/compare/v0.3.3...v0.3.4
[0.3.0]: https://github.com/docmancer/docmancer/compare/v0.2.3...v0.3.0
[0.2.2]: https://github.com/docmancer/docmancer/compare/v0.2.1...v0.2.2
[0.2.1]: https://github.com/docmancer/docmancer/compare/v0.2.0...v0.2.1
[0.2.0]: https://github.com/docmancer/docmancer/compare/v0.1.11...v0.2.0
[0.1.11]: https://github.com/docmancer/docmancer/compare/v0.1.10...v0.1.11
[0.1.10]: https://github.com/docmancer/docmancer/compare/v0.1.9...v0.1.10
[0.1.9]: https://github.com/docmancer/docmancer/compare/v0.1.8...v0.1.9
[0.1.8]: https://github.com/docmancer/docmancer/compare/v0.1.7...v0.1.8
[0.1.7]: https://github.com/docmancer/docmancer/compare/v0.1.6...v0.1.7
[0.1.6]: https://github.com/docmancer/docmancer/compare/v0.1.5...v0.1.6
[0.1.5]: https://github.com/docmancer/docmancer/compare/v0.1.4...v0.1.5
[0.1.4]: https://github.com/docmancer/docmancer/compare/v0.1.3...v0.1.4
[0.1.3]: https://github.com/docmancer/docmancer/compare/v0.1.2...v0.1.3
[0.1.2]: https://github.com/docmancer/docmancer/compare/v0.1.1...v0.1.2
[0.1.1]: https://github.com/docmancer/docmancer/releases/tag/v0.1.1
