def apply_prompt_template(prompt: str, style: str) -> str:
    """
    Apply a simple template to enhance prompts based on chosen style.
    """
    base = prompt.strip()
    style_map = {
        "Realistic": "photorealistic, ultra-detailed, 4k, cinematic lighting",
        "Artistic": "oil painting, highly detailed, canvas texture, dramatic lighting",
        "Cartoon": "cartoon, colorful, cel-shaded, character design",
        "Anime": "anime style, vibrant colors, sharp linework, studio quality"
    }
    suffix = style_map.get(style, "")
    full = f"{base}, {suffix}, highly detailed"
    return full
