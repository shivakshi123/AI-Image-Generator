import streamlit as st
from diffusers import StableDiffusionPipeline
import torch
from PIL import Image, ImageDraw, ImageFont
import os, json
from datetime import datetime
from utils.prompt_templates import apply_prompt_template
from utils.filters import is_prompt_allowed, add_watermark

st.set_page_config(page_title="AI Image Generator", layout="centered")

# device
device = "cuda" if torch.cuda.is_available() else "cpu"

@st.cache_resource
def load_pipeline(model_id="runwayml/stable-diffusion-v1-5", device=device):
    dtype = torch.float16 if device == "cuda" else torch.float32
    pipe = StableDiffusionPipeline.from_pretrained(model_id, torch_dtype=dtype)
    # enable attention slicing to reduce memory on lower GPUs
    try:
        pipe.enable_attention_slicing()
    except Exception:
        pass
    pipe = pipe.to(device)
    return pipe

pipe = load_pipeline()

# Ensure folders exist
os.makedirs("outputs", exist_ok=True)
os.makedirs("metadata", exist_ok=True)

st.title("AI-Powered Text-to-Image Generator")
st.write("Open-source | Stable Diffusion | Streamlit")

with st.sidebar:
    st.header("Generation Settings")
    style = st.selectbox("Style", ["Realistic", "Artistic", "Cartoon", "Anime"])
    num_images = st.slider("Number of images", 1, 4, 1)
    guidance = st.slider("Guidance scale", 3.0, 15.0, 7.5)
    height = st.selectbox("Height", [512, 640, 768])
    width = st.selectbox("Width", [512, 640, 768])
    output_format = st.selectbox("Output format", ["PNG", "JPEG"])

prompt = st.text_area("Enter prompt", height=120)
negative_prompt = st.text_input("Negative prompt (optional)", value="low quality, blurry, deformed")

if st.button("Generate"):
    if not prompt.strip():
        st.error("Please enter a prompt.")
    elif not is_prompt_allowed(prompt):
        st.error("Prompt blocked by content filters. Please use a safe prompt.")
    else:
        full_prompt = apply_prompt_template(prompt, style)
        progress = st.progress(0)
        images_paths = []
        for i in range(num_images):
            progress.progress(int((i / num_images) * 100))
            with st.spinner(f"Generating image {i+1} of {num_images}..."):
                result = pipe(
                    full_prompt,
                    negative_prompt=negative_prompt,
                    guidance_scale=guidance,
                    height=height,
                    width=width
                )
                img = result.images[0]
                img = add_watermark(img)
                fname = f"outputs/image_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{i}.{output_format.lower()}"
                img.save(fname, quality=95)
                images_paths.append(fname)

                # save metadata
                meta = {
                    "prompt": prompt,
                    "full_prompt": full_prompt,
                    "negative_prompt": negative_prompt,
                    "style": style,
                    "guidance_scale": guidance,
                    "width": width,
                    "height": height,
                    "format": output_format,
                    "timestamp": str(datetime.now())
                }
                with open(f"metadata/{os.path.basename(fname)}.json", "w") as mf:
                    json.dump(meta, mf, indent=2)

        progress.progress(100)
        st.success("Generation complete")
        for p in images_paths:
            st.image(p, caption=os.path.basename(p))
            with open(p, "rb") as f:
                st.download_button("Download", f, file_name=os.path.basename(p))
