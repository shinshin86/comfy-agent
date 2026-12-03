# Changelog

## Unreleased

### Added

- Added `scene init`, `validate`, `plan`, `run`, and `pick` for declarative shot
  lists, incremental regeneration, keyframe candidates, and local video/BGM edits.
  Plans report changed inputs and next actions; dry runs show generation arguments
  without contacting ComfyUI.
- Added `scene report` with local HTML/JSON review artifacts, speech-like intervals,
  cut suggestions, optional transcription comparison, and final video/audio checks.
  Reports summarize warnings by scope and accept shot-level `dialogue` for expected
  speech, including file-based clips, without invalidating generated outputs.
- Added a Colab kit for P-H3-Image INT8 with text-to-image, single-image edit,
  and two-image edit workflows, verified end to end on A100.
- Added a Colab kit for MiniMax-H3-Image INT8 with text-to-image and one-, two-,
  and three-reference edit workflows.
- Added a Colab kit for BEN3 background removal with transparent PNG output,
  verified end to end on T4.

### Fixed

- `comfy-agent run` now accepts an empty value for a string parameter, such as
  `--2_lyrics ""` for an ACE-Step instrumental. Empty values for numeric inputs
  and file uploads now fail with a validation error.

## 0.0.6 - 2026-10-26

### Added

- Added Comfy Agent Studio (`comfy-agent studio`, alias `ui`), a local web
  page served on 127.0.0.1 that lists only what the connected ComfyUI can
  run, accepts dropped or pasted inputs, generates directly, re-runs
  recorded jobs, and shows image and video results. An agent session can
  follow requests from the page (`studio inbox --follow`), answer with
  plans (`studio plan`) and prompt suggestions (`studio suggest`, with
  per-model guides from `studio prompt-guide`), and read the reasons given
  when outputs are deleted (`studio feedback`). See `docs/studio.md`.
- Added Colab kits for MiniMax H3 (base, FastH3, 768p Turbo, optional
  profiles, VDN 8-step, and character swap), 10Eros-Max H3, LynnReal-Omni,
  Qwen-Image 2.1 (including GGUF base and UC variants),
  Anima-Light-Lavender, and Ming-Image-0.1-Design.
- Added a `krea2_h3` Colab combo kit that generates 864x480 Krea 2 Turbo
  keyframes and chains them into MiniMax H3 FL2VA or Ref2VA video with
  native stereo audio, pinned assets, recipe guidance, and import tests.
  Verified end to end on a Colab A100 over a cloudflared tunnel: setup,
  keyframe generation, the I2V chain, and reference-audio lip-sync R2V all
  completed from a local machine in one run-through.
- Added a MiniMax H3 Ref2VA workflow for reference-image and
  reference-audio-driven video, including automatic `--image` / `--audio`
  uploads, pinned Ref2VA and optional Turbo assets, setup toggles, prompting
  guidance, catalog metadata, and structural/alias tests.

### Changed

- Updated the MiniMax H3 ComfyUI pin to the first revision containing both
  `MiniMaxH3ReferenceToVideo` and `MiniMaxH3AddGuide`; T2V, I2V, and R2V all
  completed the canonical Colab A100 E2E flow at the new revision.

## 0.0.5 - 2026-08-20

### Added

- Added `PROMPT_REJECTED` (exit 3): a `/prompt` HTTP 400 carrying ComfyUI validation details now reports the failing nodes and messages in `details.error` / `details.node_errors` instead of a generic `API_ERROR`.
- Verified the Flux 1 character-LoRA workflow end to end on a Colab L4 over a cloudflared tunnel; the catalog records the verified GPU and the kit README documents the flow and timings.

### Changed

- `run` and `preset` no longer probe remote userdata endpoints when the source is unset and a local preset exists, removing needless requests and `REMOTE_USERDATA_FETCH_FAILED` noise; explicit `--source remote` is unchanged.
- Workflow normalization drops muted/bypassed UI nodes (`mode` 2/4) whose outputs feed no active consumer instead of rejecting the workflow, and names the consumer when a disabled node is still referenced. Native UI exports such as the LTX-2.3 ia2v workflow now import.
- The repository MCP configuration uses colab-mcp-go with a stable port and persistent token file so Colab browser sessions survive bridge restarts.

### Fixed

- Fixed the `CHARACTER_LORA_BASE_MISMATCH` warning firing for every imported preset (imported presets declare no tags).

## 0.0.4 - 2026-08-16

### Added

- Added a queryable creative history backed by job record v2, including captured input/final prompts, full-text search and filters, notes, tags, rejection reasons, favorites, related manifests and artifacts, and compact `verify` summaries written back to matching records.
- Added reusable character resources with canonical appearance, forms, per-kit triggers, reference images, LoRA attachments, content ratings, kit notes, privacy-safe defaults, a pending-to-human-approved gallery, and metadata-first export/import with opt-in reference and gallery files.
- Added `run --character` with form selection, prompt-template expansion, transparent `prompt_input` / `prompt_final` reporting, reference-image injection, guarded LoRA injection, and tag-based NSFW gating.
- Added `brief` as the single character-memory lookup before generation, returning preset applicability, prompt preview, kit notes, preferred and rejected history, approved gallery items, and recent notes.
- Added `character sheet` to build an identity board from human-approved gallery images and extracted video frames.
- Added `lora` and `lora_strength` preset roles and import inference for `LoraLoader` and `LoraLoaderModelOnly` inputs.
- Added `ALIAS_SHADOWED` preset warnings when a handwritten alias collides with a reserved `run` flag.
- Added a Flux 1 dev workflow with an empty character-LoRA slot and catalog capability metadata; this workflow is a statically validated Starter pending Colab E2E verification.
- Added the creative-memory workflow to the agent playbook so agents brief before generation, record failures, and retain only human-approved identity references.

### Changed

- `run --dry-run --json` keeps the legacy raw-workflow response without character options, but returns an envelope containing `workflow` and character injection metadata when `--character` is present.
- Character injection now occurs before required-input checks, seed resolution, dry-run output, and server preflight so every downstream stage sees the final workflow.

### Fixed

- Fixed required reference-image uploads being rejected before character data had a chance to satisfy them.

### Compatibility

- Job records are now written as version 2. Version 1 records remain readable, and `updateJob` promotes them when a patch adds version 2 fields.
- `run.json` headers may now include additive `character` metadata; consumers should continue ignoring unknown fields.
- `character`, `form`, `character-ref`, `character-prompt`, and `lora` are reserved `run` flags. Existing handwritten aliases with those names remain in preset files, but `preset` reports `ALIAS_SHADOWED` because the aliases are unreachable.
- Character commands write a new `.comfy-agent/characters/` tree containing metadata, notes, references, and gallery files.
- The content gate depends on preset tags such as `nsfw`, `adult`, or `explicit`. It is a guardrail, not a complete content classifier.

## 0.0.3 - 2026-08-16

### Added

- Added `comfy-agent connect <url>` to verify and persist a ComfyUI base URL, with scope-aware precedence: `--base-url` > `COMFY_AGENT_BASE_URL` > config > default.
- Added automatic server preflight to `run`, with machine-actionable `SERVER_UNREACHABLE`, `MISSING_NODE_ON_SERVER`, and `MISSING_MODEL_ON_SERVER` errors; `doctor --preset <name>` runs the same checks and `--no-preflight` skips them for debugging.
- Added ComfyUI subgraph expansion during `import`, `run`, and `doctor`, using live `/object_info` schemas for workflows such as LTX-2.5 and MiniMax H3.
- Added import-time upload inference for `LoadImage`, `LoadAudio`, and `LoadVideo`, including image/audio/video flags, roles, `audio` and `file` upload kinds, and `MISSING_REQUIRED_UPLOAD`.
- Added `--json` to `init` and `import`, plus `INVALID_USAGE` JSON envelopes for missing options, unknown commands, and extra positional arguments, so every command has a machine-readable mode.
- Added `--seed` resolution through parameter name, handwritten alias, or every `role: seed` target; `run --json` now reports the resolved `seed_targets`.
- Added stable import-generated aliases such as `--prompt`, `--negative`, `--steps`, `--cfg`, dimensions, duration, and audio/video controls while retaining canonical `--<node_id>_<input>` flags.
- Added immediate `EXECUTION_FAILED` and `NO_OUTPUTS` verdicts from ComfyUI history, including normalized node, exception, category, partial-output, and output-directory details.
- Added durable job records under `.comfy-agent/jobs/` and portable `<output-dir>/run.json` manifests for synchronous and asynchronous runs.
- Added `run --async` and `jobs list|show|wait|prune`; submitted work can be resumed after a local terminal interruption, with `JOB_LOST` reported when a restarted server no longer has the prompt.
- Added `comfy-agent verify` for offline image/video/audio metadata probes, animated WEBP inspection, ffmpeg-assisted frames, contact sheets, waveforms, hashes, and machine-checkable artifact expectations.
- Added an agent playbook, installable skills for Claude Code, Codex, Cursor, Gemini CLI, and OpenClaw, MiniMax H3 prompting guidance, and the music-video production recipe.
- Added `playbook`, `skill list|install`, and `colab kit` commands, and bundled the documentation, recipes, Colab catalog/kits, and agent skills in the npm package.
- Added concise English and Japanese READMEs, complete bilingual CLI references, a public roadmap, and relative-link validation for published documentation.
- Added a mock ComfyUI smoke suite and CI/package gates for Node.js 22/24, built-CLI smoke tests, required package contents, installed-tarball behavior, skill synchronization, and documentation links.
- Added 19 Colab kits: 10Eros, ACE-Step 1.5, anima_pencil, AnimeGen-T2V, BiRefNet, Boogu, HiDream-O1, Krea 2, LTX-2.3 T2V, LTX-2.5, MiniMax H3, MiniMax Music 3, MOSS SoundEffect v2, music_video, SD3.5 Large, SeedVR2, Stable Audio 3, Stable Audio 3 Small Music, and Wan 2.2 S2V (36 kits total); LTX-2.3 also gained an image-and-audio-to-video workflow.
- Added Colab catalog assets, setup-time/download estimates, composability, audio tasks/outputs, verified GPU metadata, stricter GPU validation, and richer `colab suggest --json` results.

### Changed

- `--version` is read from `package.json`; the package and CLI version are now `0.0.3`.
- Node.js 22 or newer is required. The CLI fails with `UNSUPPORTED_RUNTIME` when required runtime globals are missing and CI also tests Node.js 24.
- `run` parses passthrough flags independently of repeated argument values and rejects stray positional arguments before resolving the workdir, preset, or server.
- `import --force` preserves handwritten aliases when their targets are unchanged, while `list`, `preset`, and import JSON output expose generated metadata and alias assignments.
- Output records now carry provider kinds and use output-directory-relative `saved_to` values in persistent records, while CLI results expose absolute saved paths.
- `colab suggest` validates GPU filters and down-ranks multi-modality combo kits for single-modality goals.
- Colab setup and workflow definitions were refreshed for verified model sources and runtimes, including the official Krea 2 repack and pinned LTX-2.5 installation.
- The built CLI entry point is made executable during `npm run build`.
- A successful `connect` initializes the complete work directory, so the three-line QuickStart no longer needs a separate `init` command.

### Fixed

- Fixed `run --global` loading its workflow from the current directory instead of the global preset scope; missing workflow files now return `FILE_NOT_FOUND`.
- Fixed ComfyUI execution errors waiting until `TIMEOUT`, and fixed partial outputs from failed executions being reported as success.
- Fixed HTTP 200 responses with non-JSON proxy/login bodies being classified as network errors, and improved dead Cloudflare tunnel classification as `SERVER_UNREACHABLE`.
- Fixed missing import source files surfacing as unexpected errors instead of `FILE_NOT_FOUND` with workflow-source details.
- Fixed `connect` creating only `config.yaml`'s parent, which left a fresh workdir unable to import a workflow.
- Fixed `run` argument extraction when a value matched the preset name, and fixed extra positionals being silently ignored.
- Fixed and verified Colab workflows and setup paths for AnimeGen-T2V, LTX-2.5, and the composable music-video runtime.

### Compatibility

- Existing presets remain valid. Generated aliases are additive, and canonical `--<node_id>_<input>` flags remain supported.
- Re-importing a workflow can change a negative text input's role from `prompt` to `negative_prompt`; agents filtering `list --json` or `preset --json` by role must handle the new value.
- Runs now write `<output-dir>/run.json` and `.comfy-agent/jobs/<job_id>.json`. Both files are additive and may be deleted when their resume/provenance data is not needed.
- Commander usage failures now exit with code 2 instead of 1. The supported exit codes are `0`, `2` (invocation, input, or local environment), and `3` (inspected/executed target state).
- Failures that previously surfaced as `TIMEOUT` may now return `EXECUTION_FAILED`; completed workflows without saved files return `NO_OUTPUTS`.
- `run --json` adds `seed_targets`, and output records may include a provider `kind`; consumers should ignore unknown additive fields.
- The npm package now includes documentation, recipes, Colab files, and agent skills, increasing package contents while making these resources available without a repository checkout.
- Node.js 22 or newer is required.

## 0.0.2 - 2026-06-08

### Added

- Added optional preset metadata for human- and agent-readable workflows, including `description`, `task`, `tags`, parameter/upload `role`, `aliases`, numeric hints, `choices`, and `recommended`.
- Added alias support for `comfy-agent run` parameters and uploads.
- Added richer metadata output to `list --json` and `preset --json`.
- Added import-time parameter descriptions, role inference, and numeric hints where workflow inputs can be inferred.
- Added `comfy-agent colab catalog` and `comfy-agent colab suggest` helpers for repository checkout users.
- Added an agent-readable `scripts/colab/catalog.yaml` covering the repository Colab starter kits.

### Changed

- `colab suggest` ranks reliability first (`verified` > `partial` > `starter`) and uses goal/task/output/GPU signals to refine results.
- Colab catalog payloads use portable relative paths and avoid local filesystem or environment details.

### Fixed

- Added a clear `COLAB_CATALOG_UNAVAILABLE` error when Colab catalog helpers are run without `scripts/colab/catalog.yaml`, such as from the npm package where Colab starter kit scripts are intentionally not bundled.

### Compatibility

- Existing preset files remain compatible because all new preset metadata fields are optional.
- The npm package still excludes `scripts/colab/`; Colab kit helpers are intended for repository checkout usage.

## 0.0.1 - Initial release

### Added

- Added the core `comfy-agent` CLI for driving ComfyUI over its HTTP API.
- Added local and global work directories with `init`, `import`, `list`, `run`, `doctor`, `status`, and `preset` commands.
- Added support for local presets, ComfyUI userdata workflows, and ComfyUI remote template catalog discovery.
- Added workflow import from ComfyUI API JSON with `/object_info`-assisted type inference and local caching.
- Added workflow execution with dynamic parameters, uploads, dry-run output, JSON output, multi-run support, seed control, progress polling, and output download.
- Added image analysis support through `comfy-agent analyze`.
- Added Google Colab starter kit scripts and workflows for running ComfyUI remotely through a cloudflared tunnel.
