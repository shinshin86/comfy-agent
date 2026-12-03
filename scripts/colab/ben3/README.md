# BEN3 background removal on Colab

**Status: Verified E2E (T4)** — see the [verification record](#verification-record).

This kit removes an image background with the third-party ComfyUI-BEN3 custom
node and saves a transparent PNG. For a verified alternative that uses only
native ComfyUI nodes, see [`../birefnet/`](../birefnet/).

Upstream references:

- https://github.com/PramaLLC/BEN3 and https://huggingface.co/PramaLLC/BEN3 (original model)
- https://github.com/yebisu0529-ship-it/ComfyUI-BEN3 (custom node, pinned commit)
- https://huggingface.co/StudioYebisu-ship-it/BEN3-safetensors-ComfyUI (converted weights, pinned revision)

## Flow

1. Run `01_setup.py` in a Colab code cell.
2. Run `../02_start_comfyui.py` in another cell. If ComfyUI was already running
   for another kit, restart it so that it loads the custom node.
3. Read the generated trycloudflare URL from `/content/comfy_url.txt`.
4. On the local machine:

   ```bash
   export COMFY_AGENT_BASE_URL=https://<id>.trycloudflare.com
   comfy-agent doctor
   comfy-agent import ./scripts/colab/ben3/ben3_remove_background.json --name ben3_remove_background
   comfy-agent run ben3_remove_background --image ./input.png
   ```

`comfy-agent import` detects the `LoadImage` node and creates the required
`--image` upload automatically. Output is written below
`.comfy-agent/outputs/ben3_remove_background/`.

Useful options:

- `--3_background white` (`transparent`, `black`, `white`, `green`, `custom`)
  returns an RGB image on a solid color; `custom` uses `--3_custom_color_hex`.
- `--2_image_size 1536` changes the inference resolution (256 to 2048, multiples
  of 16; default 1024).

## Notes

- The setup downloads the FP16 weights (0.23 GB) and checks their SHA-256.
- `models/background_removal/` is shared with ComfyUI's native BiRefNet loader.
  Select BEN3 weights only in `BEN3ModelLoader`.
- The published weights are the open generator only. The MHFNet fusion network
  of the commercial BEN3 service is not included.
- Any alpha channel in the input is ignored.

## Verification record

2026-12-03, Colab `Tesla T4` (15 GB), ComfyUI `82994d9c` (default branch),
torch 2.14.1+cu130, transformers 5.23.0, node commit `cfce04a1`, weights
revision `daa33231`. All runs used the local `comfy-agent` over the cloudflared
tunnel, and images were saved under the local `.comfy-agent/outputs/`.

| Leg                   | Result                                                                                                                        |
| --------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| `01_setup.py`         | Completed on a fresh T4 runtime; the node checked out at the pinned commit and the weights passed the SHA-256 check.          |
| `02_start_comfyui.py` | ComfyUI loaded the custom node without import errors and wrote a working `trycloudflare.com` URL to `/content/comfy_url.txt`. |
| `comfy-agent doctor`  | `connection: OK` from the local Mac.                                                                                          |
| `comfy-agent import`  | Generated the preset with the `--image` upload and the node inputs as `--<node_id>_<input>` flags.                            |
| `comfy-agent run`     | Two images with default settings, each saved as an RGBA PNG at the input size (see below).                                    |

| Input                                                  | Output         | ComfyUI execution  | Observed result                                                             |
| ------------------------------------------------------ | -------------- | ------------------ | --------------------------------------------------------------------------- |
| Anime character on a plain cream background, 1024×1024 | RGBA 1024×1024 | 6.3 s (cold start) | Hair strands, hands, and the held flower kept; background fully transparent |
| Anime character in a rainy street scene, 1280×704      | RGBA 1280×704  | 0.7 s              | Busy background removed; hair outline and hair clip kept                    |

- On the light-background input, semi-transparent hair edges keep the original
  cream color, so a thin light fringe shows when the cutout is placed on a dark
  background. The output is straight (not premultiplied) RGBA.
- `comfy-agent run` took 16 s and 11 s end to end, including upload and download.

## License

The node code and the BEN3 generator are published under the MIT license. The
weights include parameters derived from Meta's DINOv3 and are also subject to
the [DINOv3 License](https://huggingface.co/StudioYebisu-ship-it/BEN3-safetensors-ComfyUI/blob/main/DINOV3_LICENSE.md).
Its terms include providing a copy of the license on redistribution and
prohibiting military and trade-control-restricted uses. Review them before use.
