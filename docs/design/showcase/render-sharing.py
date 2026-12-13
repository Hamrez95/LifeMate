"""Rebuild the one-shot documentation diagram with Pillow. No external files or data."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path(__file__).with_name("sharing-flow.gif")
def font(size, bold=False):
    return ImageFont.load_default(size=size) if not bold else ImageFont.truetype("DejaVuSans-Bold.ttf", size)
frames = []
colors = [("#a1f4d0", "#153a3d"), ("#c1d9ff", "#223756"), ("#ffd4c7", "#493447")]
states = [("01", "Invite", "Choose who can help"), ("02", "Set access", "Share only what they need"), ("03", "Revoke", "Take access back")]
for active in range(3):
    i = Image.new("RGB", (880, 230), "#112333")
    d = ImageDraw.Draw(i)
    for x in range(16, 880, 20):
        for y in range(12, 230, 20):
            d.point((x, y), fill="#48616b")
    d.text((25, 16), "Sharing stays with the person", font=font(25, True), fill="#f3fbff")
    for idx, (num, title, caption) in enumerate(states):
        x = 25 + idx * 282
        accent, bg = colors[idx]
        highlight = idx == active
        d.rounded_rectangle((x, 65, x + 263, 178), radius=16, fill=bg if highlight else "#1b2c3a",
                            outline=accent if highlight else "#67828c", width=3 if highlight else 1)
        d.text((x+15, 77), num, font=font(15, True), fill=accent)
        d.text((x+15, 101), title, font=font(24, True), fill="#f3fbff")
        d.text((x+15, 138), caption, font=font(17), fill="#d9e7ec")
    d.text((25, 194), "Consent model overview  /  LifeMate documentation", font=font(16), fill="#c5dae0")
    frames.append(i)
frames[0].save(out, save_all=True, append_images=frames[1:], duration=[1650, 1650, 2200], optimize=True)
