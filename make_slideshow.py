"""Build assets/dashboard-slideshow.gif from every Project_*/images/Screenshot.png.

Run by .github/workflows/slideshow.yml whenever a screenshot is pushed, or by hand:

    pip install pillow
    python make_slideshow.py

Works with any number of projects, including just one. With one screenshot the
GIF is a single still frame; with several it crossfades between them.
The caption under each slide is "Project N  |  <title>", where the title is
the first heading of that project's Readme.md (emoji removed).
"""

import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "assets" / "dashboard-slideshow.gif"

WIDTH, HEIGHT = 1000, 600
BAR_H = 44                    # caption bar at the bottom
IMG_H = HEIGHT - BAR_H
BG = (22, 27, 34)             # matches GitHub dark theme
FG = (240, 246, 252)
HOLD_MS = 2600                # how long each slide stays on screen
FADE_FRAMES = 6               # crossfade steps between slides
FADE_MS = 70

FONT_CANDIDATES = [
    "DejaVuSans.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    "Arial.ttf",
]


def load_font(size):
    for name in FONT_CANDIDATES:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    try:
        return ImageFont.load_default(size)  # Pillow >= 10.1
    except TypeError:
        return ImageFont.load_default()


def project_number(folder):
    match = re.search(r"(\d+)$", folder.name)
    return int(match.group(1)) if match else 0


def project_title(folder):
    """First markdown heading of the project's README, ASCII only."""
    for name in ("Readme.md", "README.md", "readme.md"):
        readme = folder / name
        if readme.exists():
            for line in readme.read_text(encoding="utf-8").splitlines():
                if line.startswith("#"):
                    text = line.lstrip("#").strip()
                    text = text.encode("ascii", "ignore").decode().strip()
                    return re.sub(r"\s+", " ", text)
    return folder.name.replace("_", " ")


def caption_frame(base, text):
    frame = Image.new("RGB", (WIDTH, HEIGHT), BG)
    shot = base.convert("RGB")
    shot.thumbnail((WIDTH, IMG_H), Image.LANCZOS)  # keep aspect ratio
    frame.paste(shot, ((WIDTH - shot.width) // 2, (IMG_H - shot.height) // 2))
    draw = ImageDraw.Draw(frame)
    font = load_font(22)
    box = draw.textbbox((0, 0), text, font=font)
    x = (WIDTH - (box[2] - box[0])) // 2 - box[0]
    y = IMG_H + (BAR_H - (box[3] - box[1])) // 2 - box[1]
    draw.text((x, y), text, font=font, fill=FG)
    return frame


def placeholder():
    canvas = Image.new("RGB", (WIDTH, IMG_H), BG)
    draw = ImageDraw.Draw(canvas)
    font = load_font(26)
    line = "Add Project_1/images/Screenshot.png"
    box = draw.textbbox((0, 0), line, font=font)
    draw.text(
        ((WIDTH - (box[2] - box[0])) // 2 - box[0],
         (IMG_H - (box[3] - box[1])) // 2 - box[1]),
        line, font=font, fill=FG,
    )
    return caption_frame(canvas, "Dashboard slideshow builds after the first screenshot is pushed")


def main():
    shots = sorted(
        (p for p in ROOT.glob("Project_*/images/Screenshot.png")),
        key=lambda p: project_number(p.parent.parent),
    )

    slides = []
    for shot in shots:
        folder = shot.parent.parent
        label = f"Project {project_number(folder)}  |  {project_title(folder)}"
        with Image.open(shot) as img:
            slides.append(caption_frame(img, label))

    if not slides:
        slides = [placeholder()]
        print("No screenshots found; wrote a placeholder slide.")

    frames, durations = [], []
    for i, slide in enumerate(slides):
        frames.append(slide)
        durations.append(HOLD_MS)
        if len(slides) > 1:  # crossfade into the next slide (wraps around)
            nxt = slides[(i + 1) % len(slides)]
            for step in range(1, FADE_FRAMES + 1):
                frames.append(Image.blend(slide, nxt, step / (FADE_FRAMES + 1)))
                durations.append(FADE_MS)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    frames[0].save(
        OUT,
        save_all=True,
        append_images=frames[1:],
        duration=durations,
        loop=0,
        optimize=False,
    )
    print(f"Wrote {OUT.relative_to(ROOT)} from {len(shots)} screenshot(s), {len(frames)} frame(s).")


if __name__ == "__main__":
    main()
