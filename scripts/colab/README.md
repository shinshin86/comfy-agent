# Colab × comfy-agent

This directory is also distributed in the `comfy-agent` npm package.

Run ComfyUI on Google Colab and drive it from local `comfy-agent` over a
cloudflared tunnel. Automatable via the `colab-mcp` MCP server declared
in `.mcp.json` at the repo root.

## Per-model starter kits

The machine-readable catalog currently contains **52 kits**: 36 verified,
8 partial, and 8 starter kits. The per-workflow notes below preserve more
specific verification details where a kit contains multiple variants.

| Kit | Status | GPU | Notes |
|---|---|---|---|
| [`./z_image/`](./z_image/) | Verified E2E | T4+ | Z-Image turbo, fastest |
| [`./boogu/`](./boogu/) | Verified E2E | L4+ | Boogu-Image Turbo fp8, native ComfyUI text-to-image |
| [`./sd35/`](./sd35/) | Verified E2E | L4+ / A100 | Stable Diffusion 3.5 Large fp8 scaled (Comfy-Org repack, no HF token; Stability Community License) |
| [`./sdxl/`](./sdxl/) | Verified E2E | T4+ | Stable Diffusion XL base 1.0, OpenRAIL++ |
| [`./sdxl_turbo/`](./sdxl_turbo/) | Verified E2E | T4+ | SDXL Turbo, 1-step distilled (non-commercial) |
| [`./anima/`](./anima/) | Verified E2E | T4+ | Anima Base v1.0, anime-style Qwen-Image finetune |
| [`./ooo_anima/`](./ooo_anima/) | Verified E2E | T4+ | OOO_Anima v10, Anima Base finetune (non-commercial) |
| [`./anima_pencil/`](./anima_pencil/) | Verified E2E | T4+ | anima_pencil v2.0.0, Anima-based anime merge (non-commercial; HF mirror, no CivitAI token) |
| [`./anima_light_lavender/`](./anima_light_lavender/) | Verified E2E (T4) | T4+ | Anima-Light-Lavender, Anima Base post-train for long natural-language captions (structured JSON caption, core nodes only; a black output means NaN — see the kit README; non-commercial: CircleStone Labs + NVIDIA Open Model License) |
| [`./animegen_t2v/`](./animegen_t2v/) | Lightning verified E2E; plain starter | A100 | AnimeGen-T2V anime text-to-video, Wan 2.2 T2V A14B fine-tune (Apache-2.0; + optional 8-step Lightning LoRA) |
| [`./z_anime/`](./z_anime/) | base verified E2E; distill-8step starter | T4+ | Z-Anime, anime-style Z-Image finetune (base + distill-8step, fp8) |
| [`./p_h3_image/`](./p_h3_image/) | Verified E2E (A100) | A100 | P-H3-Image INT8, 8 MP text-to-image in 8 steps + image editing with a prompt upsampler (48.79 GB; ComfyUI v0.44.0; territory-restricted upstream license—review runtime region before use) |
| [`./minimax_h3_image/`](./minimax_h3_image/) | Starter | A100 | MiniMax-H3-Image INT8, 6-step text-to-image + editing with up to three references (49.29 GB; ComfyUI v0.45.0; territory-restricted upstream license—review runtime region before use) |
| [`./qwen_image/`](./qwen_image/) | Starter | L4+ | Qwen-Image 2512, text-to-image |
| [`./ming_image/`](./ming_image/) | Partial | A100 40GB, high RAM | Ming-Image-0.1-Design INT8, opaque 1024/2048 Colab E2E passed; 2048 cutout passed, 1024 alpha checks failed; Japanese text errors (25.94 GB; ComfyUI v0.38.0 pinned; MIT) |
| [`./qwen_image_edit/`](./qwen_image_edit/) | Starter | A100 (L4 for fp8) | Qwen-Image-Edit 2511, image editing |
| [`./qwen_image_2_1/`](./qwen_image_2_1/) | Verified E2E (L4) | L4+ / A100 | Qwen-Image 2.1 unified text-to-image + instruction editing, native 2K and RGBA (int8 convrot default, ~17.3 GB; **ComfyUI master/nightly only**; Qwen Research License — research/evaluation use only) |
| [`./qwen_image_2_1_gguf_uc/`](./qwen_image_2_1_gguf_uc/) | Verified E2E (L4) | L4+ | Qwen-Image 2.1 UC-Q4_K_M GGUF (~14.6 GB including encoder and VAE; ComfyUI nightly + leejet/ComfyUI-GGUF; UC weight differences unverified; Qwen Research License) |
| [`./qwen_image_2_1_gguf_base/`](./qwen_image_2_1_gguf_base/) | T2I Verified E2E (L4); edit variants starter | L4+ | Qwen-Image 2.1 base Q4_K_M GGUF (~14.6 GB including encoder and VAE; same publisher's `base` branch; select separately from UC; Qwen Research License) |
| [`./flux1/`](./flux1/) | Verified E2E | L4+ / A100 | Flux 1 dev fp8 (Comfy-Org repack, no HF token); + character LoRA slot |
| [`./flux2/`](./flux2/) | Verified E2E | A100 | Flux 2 dev, fp8mixed repack |
| [`./hidream_i1/`](./hidream_i1/) | Verified E2E (Fast/Dev/Full fp8) | L4+ (Fast/Dev) / A100 (Full) | HiDream-I1 17B (Fast/Dev/Full fp8, MIT, no HF token) |
| [`./hidream_o1/`](./hidream_o1/) | Verified E2E | A100 | HiDream-O1 Dev fp8, reasoning-oriented native 2K text-to-image |
| [`./ideogram4/`](./ideogram4/) | Verified E2E (A100, fp8) | A100 (L4+ w/ offload) | Ideogram 4.0 fp8 day-0 (asymmetric CFG, dual diffusion models, non-commercial) |
| [`./krea2/`](./krea2/) | Verified E2E | L4+ | Krea 2 Turbo fp8 (8-step distilled, native ComfyUI 0.25.0+, Qwen-Image stack; community license) |
| [`./birefnet/`](./birefnet/) | Verified E2E | T4+ | BiRefNet foreground extraction and transparent PNG output |
| [`./ben3/`](./ben3/) | Verified E2E (T4) | T4+ | BEN3 foreground extraction and transparent PNG output (third-party node, FP16 weights 0.23 GB; MIT + DINOv3 License) |
| [`./seedvr2/`](./seedvr2/) | Verified E2E | L4+ | SeedVR2 3B Int8 one-step image upscaling and restoration |
| [`./wan21/`](./wan21/) | 1.3B verified E2E; 14B starter | T4 (1.3B) / L4+ (14B) | Wan 2.1 T2V (1.3B fp16, 14B fp8_scaled) |
| [`./wan22/`](./wan22/) | TI2V 5B verified E2E; T2V 14B starter | A100 | Wan 2.2 video |
| [`./wan22_s2v/`](./wan22_s2v/) | Verified E2E | A100 | Wan 2.2 S2V reference-image and audio-driven video generation |
| [`./hunyuan_video/`](./hunyuan_video/) | Verified E2E (A100) | L4 24GB / A100 | Tencent Hunyuan Video T2V 720p (bf16 → fp8 at load) |
| [`./ltx23/`](./ltx23/) | Starter | A100 | LTX-2.3 22B i2v video |
| [`./ltx23_t2v/`](./ltx23_t2v/) | Verified E2E | A100 | LTX-2.3 text-to-video with synchronized generated audio |
| [`./ltx25/`](./ltx25/) | Verified E2E | A100 | LTX-2.5 native T2V/I2V/FLF2V with synchronized audio (49.99 GB; gated HF access; LTX-2.x Community License) |
| [`./minimax_h3/`](./minimax_h3/) | Verified E2E (T2V/I2V/R2V) | A100 | MiniMax H3 T2V/I2V plus reference image+audio R2V (42.47 GB one-family default; 65.40 GB full optional asset set; territory-restricted upstream license—review runtime region before use) |
| [`./minimax_h3_character_swap/`](./minimax_h3_character_swap/) | Verified E2E (A100) | A100 | MiniMax H3 Ref2VA Character Swap LoRA, source video + replacement image (42.63 GB; 24 fps, one short shot; static and walking clips tested; exact motion fidelity and LoRA benefit unverified; audio listening unverified; territory-restricted upstream license) |
| [`./lynnreal_omni/`](./lynnreal_omni/) | Verified E2E (T2V/I2V video) | A100 40GB | Standard INT8, 640×384 / 56 frames; audio metadata checked, listening unverified; 69.30 GB, dedicated launcher |
| [`./minimax_h3_turbo/`](./minimax_h3_turbo/) | Starter | A100 measured; G4 untested | 768p FL2VA Turbo LoRA, 4-step T2V/I2V + audio, SageAttention; dedicated launcher |
| [`./minimax_h3_fast/`](./minimax_h3_fast/) | Verified E2E | A100 | FastH3 Preview v1 four-forward T2VA with mandatory 90%-sparse VSA (44.40 GB; Draft ComfyUI pin + source-built CUDA kernel; no FL2VA/Ref2VA) |
| [`./10eros_max/`](./10eros_max/) | Starter | A100 | 10Eros-Max H3 T2V/I2V with native stereo audio (41.70 GB download; territory-restricted and multi-source upstream licenses—review runtime region and terms) |
| [`./minimax_music3/`](./minimax_music3/) | Verified E2E (A100) | L4+ (A100 verified) | MiniMax Music 3 complete songs with lyrics and vocals (11.9 GB INT8 stack; Community License) |
| [`./ace_step_1_5/`](./ace_step_1_5/) | A100 E2E verified; T4/L4 unverified | T4+ (L4 recommended) | ACE-Step 1.5 Turbo AIO, full songs with lyrics and vocals |
| [`./stable_audio3_small_music/`](./stable_audio3_small_music/) | A100 E2E verified; T4 unverified | T4+ | Stable Audio 3 Small Music, lightweight instrumental music / BGM |
| [`./stable_audio3/`](./stable_audio3/) | Verified E2E | L4+ | Stable Audio 3 Medium, music and sound effects |
| [`./moss_soundeffect_v2/`](./moss_soundeffect_v2/) | Verified E2E | A100 | MOSS-SoundEffect v2.0, 48 kHz text-to-sound effects |
| [`./music_video/`](./music_video/) | Verified E2E | A100 | Combo kit: ACE-Step 1.5 songs + Z-Image keyframes + Wan 2.2 TI2V 5B clips on one runtime (see `recipes/music-video/`) |
| [`./krea2_h3/`](./krea2_h3/) | Verified E2E | A100 | Combo kit: Krea 2 Turbo 864x480 keyframes + MiniMax H3 I2V/R2V with native stereo audio (82.08 GB; H3 territory-restricted upstream license—review runtime region; see `recipes/krea2-h3/`) |
| [`./sulphur2/`](./sulphur2/) | Verified E2E (i2v + t2v, A100) | A100 | Sulphur-2, uncensored LTX-2.3 fine-tune (fp8mixed) — review Colab AUP |
| [`./10eros/`](./10eros/) | i2v Verified E2E; t2v starter | A100 | 10Eros, uncensored LTX-2.3 fine-tune on Sulphur-2-base (fp8mixed_learned; own abliterated Gemma encoder) — review Colab AUP |

Each subdir has its own `01_setup.py` + workflow JSON(s) + README. The
launcher `02_start_comfyui.py` at this level is **shared by all kits**.

Statuses are evidence levels: **Starter** means the files are statically
validated but still need a recorded Colab E2E; **Partial** means only some
documented variants have passed; **Verified E2E** means setup, ComfyUI API,
local `comfy-agent import`/`run`, and output inspection have passed on the GPU
named in the kit's verification record.

## Common flow

1. Open a Colab notebook with the GPU runtime recommended by the kit.
2. Paste the kit's `01_setup.py` into a cell and run (installs ComfyUI +
   deps, downloads model weights + cloudflared).
3. Paste `./02_start_comfyui.py` into the next cell and run. Returns
   immediately; ComfyUI and cloudflared run in background.
4. Poll `/content/comfy_url.txt` for the tunnel URL:

   ```python
   !cat /content/comfy_url.txt
   ```

5. Locally, import the kit's bundled workflow and run:

   ```bash
   comfy-agent import ./scripts/colab/<kit>/<workflow>.json --name <preset>
   export COMFY_AGENT_BASE_URL=https://<id>.trycloudflare.com
   comfy-agent run <preset> --prompt "value" --seed 42 ...
   ```

   `import` generates common parameter flags such as `--prompt`, `--negative`,
   `--steps`, `--cfg`, `--width`, and `--height`; video/audio presets may also
   expose `--length`, `--fps`, `--seconds`, and `--lyrics`. `--seed` updates
   every generated `role: seed` target. Use `comfy-agent preset <name>` to see
   the actual aliases and fall back to `--<node_id>_<input>` for detailed or
   additional linked inputs.

## Catalog metadata for agents

`catalog.yaml` records, per kit, machine-readable setup-cost metadata that
`comfy-agent colab catalog --json` / `colab suggest --json` expose:

- `assets`: model files the kit's setup installs on the ComfyUI host
  (`file`, `dir` under the ComfyUI workspace, approximate `size_gb`).
  Agents use this to map a `MISSING_MODEL_ON_SERVER` error value back to
  the kit that provides that file, and to estimate download volume.
- `setup_minutes`: rough full-setup time on the recommended GPU
  (downloads dominate; assumes a fast Colab↔HF connection). Advisory.
- `composable`: whether the kit's setup can run **additively** on a runtime
  another kit already set up (weights/custom nodes are additive, no pinned
  ComfyUI revision, no replacement python env). Kits with `composable: false`
  (e.g. `ace_step_1_5`, `stable_audio3_small_music` pin the ComfyUI revision;
  `moss_soundeffect_v2` uses its own venv) should get a fresh runtime.

Sizes were measured from the upstream download URLs; multi-variant kits list
all variants, so the sum is the worst case, not always the default path.

## MCP automation

`.mcp.json` registers `colab-mcp`. An MCP-aware client can:

- Create a Colab notebook, add the two cells, execute them.
- Read `/content/comfy_url.txt` to get the public URL.
- Export `COMFY_AGENT_BASE_URL` and invoke `comfy-agent` locally.

## Notes

- trycloudflare URLs change every session — re-export
  `COMFY_AGENT_BASE_URL` each time.
- `--source remote` requires saving workflows via the ComfyUI browser UI
  first. On Colab, prefer `comfy-agent import` + `--source local`.
- Colab disconnects idle sessions; long jobs may be cut.
- To persist model weights across sessions, set `USE_GOOGLE_DRIVE = True`
  in the kit's `01_setup.py` (where supported).
- Logs: ComfyUI `/content/comfy.log`, cloudflared `/content/cloudflared.log`.

## Credits

- The Colab setup pattern in each kit's `01_setup.py` was inspired by the
  Colab notebooks shipped with [ComfyUI](https://github.com/comfyanonymous/ComfyUI)
  and [ComfyUI-Manager](https://github.com/ltdrdata/ComfyUI-Manager).
  The scripts here are independently rewritten for this project (MIT)
  around the publicly documented install procedure; thanks to the
  upstream maintainers for establishing the workflow.
- Workflow JSONs in each kit are derived from the official ComfyUI
  examples (https://comfyanonymous.github.io/ComfyUI_examples/) or from
  the corresponding model repository's reference workflow (Anima's kit
  mirrors the example embedded in `example.png` on circlestone-labs/Anima).
- Model weights are downloaded from their respective upstream
  repositories at runtime and are **not** redistributed by this project.
  Check each model and text encoder license before use. In particular,
  **Flux 2 [dev] is released under a non-commercial license**; Stable Audio 3
  uses the Stability AI Community License and its T5Gemma encoder uses the
  Gemma Terms of Use. ACE-Step's original and Comfy-Org repack metadata declare
  different permissive licenses, so review both before redistribution.

## Optional H3 starters

- [H3 extensions](./minimax_h3_extensions/): opt-in SNS LoRA, Guide and persistent motion/audio continuation.
- [VDN H3](./minimax_h3_vdn/): explicit-only standalone 8-step T2V experiment.

Both are Starter (Colab E2E unverified), require a fresh A100 runtime, and leave
the existing normal H3 and FastH3 kits unchanged. See
[selection and verification policy](../../docs/h3-environment-selection.md).
