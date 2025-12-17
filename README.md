# EN→ZH Translation (Eole/OpenNMT) — Reproducible Docker Inference

## Results snapshot (FLORES-101 en→zh)

**Student model (final)**  
- Params: **91,684,864 (~91.7M)**; INT8 size: **~90MB** (tokenizer ~2.5MB)  (see thesis)
- Quality: **BLEU 22.6**, **COMET 0.814–0.815** (INT8)  
- Speed:
  - **~370 tokens/s** on AMD Ryzen R7 7800X3D (CPU, INT8)
  - **~296 tokens/s (estimated)** on Snapdragon 8 Gen 3 (CPU, INT8)

**Distillation efficiency (teacher data generation, 1M sentences)**  
- Traditional KD: **313,820s → BLEU 19.6**
- Sequence-level KD: **60,066s → BLEU 19.4**
- **81% time saving** with only **0.2 BLEU** drop

A reproducible English→Chinese translation pipeline built with Eole (OpenNMT family).  
Includes a Dockerized inference entrypoint and model artifacts (released separately).

## What’s inside
- Docker image for deterministic inference
- Model artifacts:
  - `model.00.safetensors`
  - `48k.model`
  - `vocab.json`
  - `config.json`

## Requirements
- Windows + Docker Desktop (or any OS with Docker)
- (Optional) NVIDIA GPU for faster inference

## 1) Download model artifacts

Download the 4 files from GitHub Releases* and put them into a local folder, e.g.:

  ```text
  artifacts/
    model.00.safetensors
    48k.model
    vocab.json
    config.json
  ```


## 2) Prepare input text
Create a local folder `data/` and put your input into `data/src.txt`  
(one sentence per line).
> Note: This repo does **not** ship sample data. Please create `data/src.txt` yourself.

Example:

"We now have 4-month-old mice that are non-diabetic that used to be diabetic," he added.
Dr. Ehud Ur, professor of medicine at Dalhousie University in Halifax, Nova Scotia and chair of the clinical and scientific division of the Canadian Diabetes Association cautioned that the research is still in its early days.

## 3) Run inference with Docker

### Option A: Run with a local image (if you built it yourself)
From the repo root:

**Windows PowerShell**

```powershell
docker run --rm -it -v "${PWD}\artifacts:/artifacts" -v "${PWD}\data:/data" en2zh:eole020
```

### Option B: Run with a published image (recommended)
```powershell
docker run --rm -it -v "${PWD}\artifacts:/artifacts" -v "${PWD}\data:/data" ghcr.io/lexhmy/en2zh-eole:eole020
```
Output will be written to:

data/pred.txt

### Citation / Contact

If you use this repo for research or collaboration, feel free to reach out via GitHub or LinkedIn.

