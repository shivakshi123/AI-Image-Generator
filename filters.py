from PIL import Image, ImageDraw, ImageFont

# Very simple blocklist-based filter (for demo purposes).
BLOCKLIST = [
    "nude", "porn", "kill", "terror", "explosive", "suicide", "rape"
]

def is_prompt_allowed(prompt: str) -> bool:
    lp = prompt.lower()
    for bad in BLOCKLIST:
        if bad in lp:
            return False
    return True

def add_watermark(img: Image.Image, text: str = "AI Generated") -> Image.Image:
    try:
        draw = ImageDraw.Draw(img)
        w, h = img.size
        margin = 10
        fontsize = max(12, w // 50)
        try:
            font = ImageFont.truetype("arial.ttf", fontsize)
        except Exception:
            font = ImageFont.load_default()
        text_w, text_h = draw.textsize(text, font=font)
        x = margin
        y = h - text_h - margin
        # semi-transparent rectangle
        rect_h = text_h + 8
        draw.rectangle([x-4, y-4, x + text_w + 4, y + rect_h], fill=(0,0,0,123))
        draw.text((x, y), text, fill=(255,255,255), font=font)
        return img
    except Exception:
        return img
