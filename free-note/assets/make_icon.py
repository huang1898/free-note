"""Render the free-note application icon with Python and Pillow."""
from math import cos, pi, sin
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageOps

HERE = Path(__file__).resolve().parent
SIZES = (16, 20, 24, 28, 32, 40, 48, 56, 64, 72, 80, 96, 128, 256)


def draw_icon(size):
    small = size <= 24
    scale = 4
    canvas = (256 * scale,) * 2
    image = Image.new("RGBA", canvas)
    gradient = Image.linear_gradient("L").resize(canvas)

    def coords(*values):
        return tuple(round(v * scale) for v in values)

    def fill(mask, top, bottom):
        layer = ImageOps.colorize(gradient, top, bottom)
        layer.putalpha(mask)
        image.alpha_composite(layer)

    def shadow(mask, dy, radius, opacity):
        layer = Image.new("RGBA", canvas, "#002943")
        layer.putalpha(mask.filter(ImageFilter.GaussianBlur(radius * scale))
                       .point(lambda a: a * opacity))
        image.alpha_composite(layer, coords(0, dy))

    def page(inset):
        mask = Image.new("L", canvas)
        drawing = ImageDraw.Draw(mask)
        drawing.rounded_rectangle(coords(16 + inset, 8 + inset, 199 - inset, 239 - inset),
                                   radius=(24 - inset) * scale, fill=255)
        cut = 133 - inset * 1.42
        drawing.polygon([coords(cut, 0), coords(256, 0), coords(256, 256 - cut)], 0)
        return mask

    paper = page(0)
    if not small:
        shadow(paper, 5, 4, .28)
    fill(paper, "#00b68a", "#007b79")
    fill(page(15 if small else 11), "#ffffff", "#e0f8f4")
    draw = ImageDraw.Draw(image)
    def fold(left, top, bottom, color):
        radius = 150 - left
        arc = [coords(150 - radius * cos(i * pi / 32), bottom - radius + radius * sin(i * pi / 32))
               for i in range(17)]
        draw.polygon([coords(left, top), *arc, coords(left + bottom - top, bottom)], color)

    fold(130, 10, 77, "#009a7a")
    fold(140, 28, 67, "#71e6c0")
    for x, y in ((102, 60), (156, 99), (129, 135), (92, 171)):
        if small and y == 171:
            continue
        h = 8 if small else 6
        draw.rounded_rectangle(coords(49, y-h, x, y+h), h * scale, "#058577")

    # Use local coordinates along the pencil axis, with the origin at its tip.
    def pencil(u, v):
        return coords(93 + (u + v) / 2**.5, 241 + (v - u) / 2**.5)

    def shape(*points):
        return [pencil(*point) for point in points]

    barrel = Image.new("L", canvas)
    width = 30 if small else 26
    outline = ImageDraw.Draw(barrel)
    outline.polygon(shape((0, 0), (48, -width), (176, -width),
                          (176, width), (48, width)), 255)
    outline.ellipse([pencil(176, -width*2**.5), pencil(176, width*2**.5)], 255)
    if not small:
        shadow(barrel, 5, 4, .35)
    fill(barrel, "#143374", "#082557")
    edge = width - 6
    draw.polygon(shape((14, 0), (48, -edge), (48, edge)), "#ffcf73")
    draw.polygon(shape((0, 0), (27, -15), (27, 15)), "#082557")
    draw.polygon(shape((48, -edge), (141, -edge), (141, edge), (48, edge)), "#2364d7")
    draw.polygon(shape((48, -edge), (141, -edge), (141, -6), (48, -6)), "#56baff")
    draw.polygon(shape((48, 10), (141, 10), (141, edge), (48, edge)), "#1647a9")
    draw.polygon(shape((148, -edge), (161, -edge), (161, edge), (148, edge)), "#bfeaff")
    cap = [(176 + edge * cos(i * pi / 32), edge * sin(i * pi / 32)) for i in range(-16, 17)]
    draw.polygon(shape((167, -edge), *cap, (167, edge)), "#2364d7")
    result = image.resize((size, size), Image.Resampling.LANCZOS)
    result.putalpha(result.getchannel("A").point(lambda a: 0 if a < 3 else a))
    return result


if __name__ == "__main__":
    icons = [draw_icon(n) for n in SIZES]
    icons[-1].save(HERE / "free-note.png")
    icons[-1].save(HERE / "free-note.ico", sizes=[img.size for img in icons],
                   append_images=icons[:-1])
