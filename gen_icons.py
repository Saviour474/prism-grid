#!/usr/bin/env python3
"""Generate anti-aliased Prism Grid Android launcher icons (legacy + round + adaptive foreground)."""
import os
from PIL import Image, ImageDraw, ImageFilter

ROOT = "/home/antigravity/prism-grid-android/res"
BG = (6, 9, 17, 255)  # #060911

TILES = [
    (0, 0, (0, 229, 255, 255), (138, 247, 255, 255), (0, 130, 158, 255)),   # cyan
    (1, 0, (0, 230, 153, 255), (148, 255, 217, 255), (0, 143, 93, 255)),    # mint
    (0, 1, (255, 183, 3, 255), (255, 227, 138, 255), (181, 116, 0, 255)),   # amber
    (1, 1, (255, 61, 110, 255), (255, 156, 181, 255), (166, 23, 60, 255)),  # coral
]

def draw_tiles(canvas_size, grid_fraction=0.62, rounded_bg=False, circle_bg=False):
    # Supersample 4x for crisp smooth edges
    S = canvas_size * 4
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    if circle_bg:
        draw.ellipse((0, 0, S - 1, S - 1), fill=BG)
    elif rounded_bg:
        rad = int(S * 0.22)
        draw.rounded_rectangle((0, 0, S - 1, S - 1), radius=rad, fill=BG)

    # Subtle outer ambient glow layer
    glow_layer = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    gdraw = ImageDraw.Draw(glow_layer)

    grid_w = int(S * grid_fraction)
    gap = max(4, int(grid_w * 0.14))
    tile_w = (grid_w - gap) // 2
    ox = (S - (tile_w * 2 + gap)) // 2
    oy = ox
    t_rad = max(4, int(tile_w * 0.24))

    for col, row, base, hi, lo in TILES:
        x0 = ox + col * (tile_w + gap)
        y0 = oy + row * (tile_w + gap)
        x1 = x0 + tile_w
        y1 = y0 + tile_w
        g_col = (base[0], base[1], base[2], 145)
        gdraw.rounded_rectangle((x0, y0, x1, y1), radius=t_rad, fill=g_col)

    glow_layer = glow_layer.filter(ImageFilter.GaussianBlur(radius=max(2, int(S * 0.045))))
    img = Image.alpha_composite(img, glow_layer)
    draw = ImageDraw.Draw(img)

    # Crisp beveled crystal tiles
    tile_layer = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    tdraw = ImageDraw.Draw(tile_layer)
    hl_layer = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    hdraw = ImageDraw.Draw(hl_layer)
    for col, row, base, hi, lo in TILES:
        x0 = ox + col * (tile_w + gap)
        y0 = oy + row * (tile_w + gap)
        x1 = x0 + tile_w
        y1 = y0 + tile_w

        # Base dark lower rim
        tdraw.rounded_rectangle((x0, y0, x1, y1), radius=t_rad, fill=lo)
        # Main luminous body shifted slightly up
        inset = max(1, int(tile_w * 0.04))
        tdraw.rounded_rectangle((x0, y0, x1 - inset, y1 - int(tile_w * 0.07)), radius=t_rad, fill=base)
        # Top glossy specular pill (alpha-composited on dedicated layer)
        px0 = x0 + int(tile_w * 0.14)
        px1 = x1 - int(tile_w * 0.14)
        py0 = y0 + int(tile_w * 0.10)
        py1 = y0 + int(tile_w * 0.29)
        hdraw.rounded_rectangle((px0, py0, px1, py1), radius=max(2, (py1 - py0) // 2), fill=(255, 255, 255, 108))
        # Subtle crisp bright outline
        hdraw.rounded_rectangle((x0, y0, x1, y1), radius=t_rad, outline=(hi[0], hi[1], hi[2], 145), width=max(1, int(tile_w * 0.03)))

    img = Image.alpha_composite(img, tile_layer)
    img = Image.alpha_composite(img, hl_layer)

    return img.resize((canvas_size, canvas_size), Image.Resampling.LANCZOS)

# Legacy + round icons
LEGACY_SIZES = {
    "mipmap-mdpi": 48,
    "mipmap-hdpi": 72,
    "mipmap-xhdpi": 96,
    "mipmap-xxhdpi": 144,
    "mipmap-xxxhdpi": 192,
}
# Adaptive foreground icons (108dp canvas; inner 66dp safe zone -> ~0.48 tile grid fraction)
FG_SIZES = {
    "mipmap-mdpi": 108,
    "mipmap-hdpi": 162,
    "mipmap-xhdpi": 216,
    "mipmap-xxhdpi": 324,
    "mipmap-xxxhdpi": 432,
}

for folder, sz in LEGACY_SIZES.items():
    out = os.path.join(ROOT, folder)
    os.makedirs(out, exist_ok=True)
    draw_tiles(sz, grid_fraction=0.62, rounded_bg=True).save(os.path.join(out, "ic_launcher.png"))
    draw_tiles(sz, grid_fraction=0.58, circle_bg=True).save(os.path.join(out, "ic_launcher_round.png"))

for folder, sz in FG_SIZES.items():
    out = os.path.join(ROOT, folder)
    os.makedirs(out, exist_ok=True)
    draw_tiles(sz, grid_fraction=0.45, rounded_bg=False, circle_bg=False).save(os.path.join(out, "ic_launcher_foreground.png"))

print("Generated all launcher icons cleanly.")
