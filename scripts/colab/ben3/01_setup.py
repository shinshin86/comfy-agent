# Colab cell: set up ComfyUI and BEN3 background removal.
# Paste this file into one Colab cell and run once per session.
# The weights include DINOv3-derived parameters: review the DINOv3 License
# (see README) before use.

USE_GOOGLE_DRIVE = False
UPDATE_COMFYUI = True

import hashlib
import os
import subprocess

# Third-party node code and weights are pinned to the revisions this kit was written against.
NODE_REPO = "https://github.com/yebisu0529-ship-it/ComfyUI-BEN3.git"
NODE_COMMIT = "cfce04a13e61694af02745df5314a39ccf09498f"
MODEL_REPO = "StudioYebisu-ship-it/BEN3-safetensors-ComfyUI"
MODEL_REVISION = "daa332318560b94800483f8670cbaf0c5dd1c4e9"
MODEL_NAME = "ben3_fp16.safetensors"
MODEL_SHA256 = "0779bb349b951906bdf301314982e2b08ff9015e55dac2978cdf176ec90b7939"

if USE_GOOGLE_DRIVE:
    from google.colab import drive

    drive.mount("/content/drive")
    WORKSPACE = "/content/drive/MyDrive/ComfyUI"
    os.chdir("/content/drive/MyDrive")
else:
    # Composable-safe: if the kernel cwd is already a ComfyUI checkout
    # (another kit's setup ended with `%cd`), reuse it instead of nesting
    # a second ComfyUI/ComfyUI clone the running server can't see.
    current_dir = os.getcwd()
    WORKSPACE = current_dir if os.path.isfile(os.path.join(current_dir, "main.py")) else f"{current_dir}/ComfyUI"

if not os.path.isdir(WORKSPACE):
    !git clone --depth 1 https://github.com/Comfy-Org/ComfyUI.git {WORKSPACE}
%cd {WORKSPACE}
if UPDATE_COMFYUI:
    !git pull --ff-only

!pip3 install -q -r {WORKSPACE}/requirements.txt

node_dir = f"{WORKSPACE}/custom_nodes/ComfyUI-BEN3"
if not os.path.isdir(node_dir):
    subprocess.run(["git", "clone", NODE_REPO, node_dir], check=True)
else:
    subprocess.run(["git", "-C", node_dir, "fetch", "origin"], check=True)
subprocess.run(["git", "-C", node_dir, "checkout", "--detach", NODE_COMMIT], check=True)
subprocess.run(["pip3", "install", "-q", "-r", f"{node_dir}/requirements.txt"], check=True)

model_dir = f"{WORKSPACE}/models/background_removal"
os.makedirs(model_dir, exist_ok=True)
model_path = f"{model_dir}/{MODEL_NAME}"
if not os.path.isfile(model_path):
    partial_path = f"{model_path}.part"
    subprocess.run(
        ["wget", "-q", "-c", "-O", partial_path,
         f"https://huggingface.co/{MODEL_REPO}/resolve/{MODEL_REVISION}/{MODEL_NAME}"],
        check=True,
    )
    os.replace(partial_path, model_path)
with open(model_path, "rb") as model_file:
    model_digest = hashlib.sha256(model_file.read()).hexdigest()
if model_digest != MODEL_SHA256:
    raise SystemExit(f"Checksum mismatch for {model_path}. Delete it and rerun this cell.")

!wget -nc -P /root https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64.deb
!dpkg -i /root/cloudflared-linux-amd64.deb || true

print(f"Setup complete. WORKSPACE = {WORKSPACE}")
