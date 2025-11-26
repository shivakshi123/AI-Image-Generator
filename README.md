# AI-Powered Text-to-Image Generator

**Author:** Shivakshi Chouhan  
**Created:** 2025-11-26

## Project Overview
This repository contains an open-source text-to-image generator built with **Stable Diffusion** (via Hugging Face Diffusers), **PyTorch**, and **Streamlit**.
The app accepts text prompts and produces images with adjustable parameters (style, guidance scale, resolution, number of images). It stores generated images and metadata and includes basic content filtering and watermarking.

## Features
- Text-to-image generation using Stable Diffusion
- Streamlit web UI with settings
- Prompt templates and basic prompt engineering
- Negative prompts support
- Image watermarking and metadata storage
- CPU and GPU instructions in this README

## Folder Structure
```
AI-Image-Generator/
├── app.py
├── requirements.txt
├── README.md
├── utils/
│   ├── prompt_templates.py
│   └── filters.py
├── outputs/
└── metadata/
```

## Setup & Installation

### 1) Create virtual environment (recommended)
```bash
python -m venv venv
source venv/bin/activate     # macOS / Linux
venv\Scripts\activate      # Windows
```

### 2) Install dependencies
```bash
pip install -r requirements.txt
```

### 3) Model download (recommended)
This project uses an open-source Stable Diffusion checkpoint. You can use the `runwayml/stable-diffusion-v1-5` model or another compatible model.
If using the Hugging Face Hub model that requires authentication, follow Hugging Face instructions to accept the model license and set `HF_HOME` or `huggingface-cli login`.

### 4) Run the app
```bash
streamlit run app.py
```

## Hardware Recommendations
- GPU: NVIDIA with CUDA support; 8GB+ VRAM recommended for 512x512
- CPU: Supported but considerably slower; enable `torch` CPU wheels if necessary

## Ethical Use & Limits
- Do not generate explicit, hateful, or violent content.
- The app contains basic blocklist filters and watermarking, but you should extend moderation for production.
- Limitations: may produce artifacts (extra fingers, distorted faces). Fine-tuning and upscaling are suggested improvements.

## Future Improvements
- Add Real-ESRGAN upscaling
- Add DreamBooth style fine-tuning
- Add user gallery and account system
- Add better moderation and safety
