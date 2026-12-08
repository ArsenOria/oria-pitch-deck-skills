"""Render a local Claude Skills and illustrative Oria slide workflow with Pillow."""

import argparse
import json
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


SIZE = (1280, 640)
PAPER = '#f6f8fc'
WHITE = '#ffffff'
INK = '#111f38'
MUTED = '#455771'
LINE = '#dce4f1'
BLUE = '#2356d6'
NAVY = '#1e40af'
SOFT = '#eaf1ff'
DOT = '#dce5f4'
GOOD = '#175b47'
FRAME_COUNT = 38
FONT_DIRS = (Path.home() / 'Library/Fonts', Path('/Library/Fonts'))


@lru_cache(maxsize=32)
def font(size, bold=False):
    face = 'Bold' if bold else 'Regular'
    for folder in FONT_DIRS:
        path = folder / f'Inter-{face}.otf'
        if path.is_file():
            return ImageFont.truetype(str(path), size)
    fallback = 'DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf'
    try:
        return ImageFont.truetype(fallback, size)
    except OSError:
        return ImageFont.load_default(size=size)


def text(draw, position, value, size, color=INK, bold=False, anchor='lt'):
    draw.text(position, value, font=font(size, bold), fill=color, anchor=anchor)


def wrapped(draw, value, size, width, bold=False):
    lines = []
    line = ''
    for word in value.split():
        proposed = f'{line} {word}'.strip()
        if line and draw.textlength(proposed, font=font(size, bold)) > width:
            lines.append(line)
            line = word
        else:
            line = proposed
    if line:
        lines.append(line)
    return lines


def fitted(draw, position, value, width, size, color=INK, bold=False, max_lines=1):
    for current in range(size, max(9, size - 5), -1):
        lines = wrapped(draw, value, current, width, bold)
        if len(lines) <= max_lines and all(draw.textlength(line, font=font(current, bold)) <= width for line in lines):
            for index, line in enumerate(lines):
                text(draw, (position[0], position[1] + index * (current + 5)), line, current, color, bold)
            return
    raise ValueError(f'Text does not fit the preview: {value!r}')


def card(draw, box, fill=WHITE, stroke=LINE, radius=18):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=stroke)


def tag(draw, x, y, value, size=13, fill=SOFT, color=NAVY):
    width = int(draw.textlength(value, font=font(size, True))) + 24
    card(draw, (x, y, x + width, y + 28), fill, None, 14)
    text(draw, (x + 12, y + 14), value, size, color, True, 'lm')
    return width


def canvas():
    image = Image.new('RGB', SIZE, PAPER)
    draw = ImageDraw.Draw(image)
    for y in range(10, SIZE[1], 16):
        for x in range(10, SIZE[0], 16):
            draw.ellipse((x, y, x + 1, y + 1), fill=DOT)
    return image


def mark(image, x, y, size):
    path = Path(__file__).with_name('assets') / 'mark.png'
    with Image.open(path) as source:
        brand = source.convert('RGBA').resize((size, size), Image.Resampling.LANCZOS)
    image.paste(brand, (x, y), brand)


def appear(image, frame, start, paint):
    opacity = min(1.0, max(0.0, (frame - start + 1) / 5))
    if opacity == 1:
        paint(ImageDraw.Draw(image))
    elif opacity > 0:
        overlay = image.copy()
        paint(ImageDraw.Draw(overlay))
        image.paste(Image.blend(image, overlay, opacity))


def draw_local_block(draw, x, y, block):
    kind = block['type']
    if kind == 'skill':
        if len(block['name']) > 50:
            raise ValueError('Skill labels in previews must be 50 characters or fewer')
        tag(draw, x, y, block['name'], 13)
        return 36
    if kind == 'code':
        card(draw, (x, y, x + 528, y + 36), '#f3f6fb', None, 7)
        fitted(draw, (x + 11, y + 10), block['text'], 505, 14, INK)
        return 45
    if kind == 'rows':
        for index, row in enumerate(block['items']):
            top = y + index * 36
            draw.line((x, top + 32, x + 528, top + 32), fill=LINE)
            fitted(draw, (x + 2, top + 8), row['text'], 285, 15, INK, True)
            fitted(draw, (x + 305, top + 9), row.get('right', ''), 221, 14, MUTED)
        return 36 * len(block['items']) + 4
    if kind == 'chips':
        x_pos = x
        for word in block['items']:
            x_pos += tag(draw, x_pos, y, word) + 8
        if x_pos > x + 536:
            raise ValueError('Local preview chips exceed the panel width')
        return 36
    if kind == 'note':
        fitted(draw, (x + 2, y + 4), block['text'], 526, 14, MUTED, max_lines=2)
        return 39
    raise ValueError(f'Unsupported local preview block: {kind}')


def draw_slide(draw, slide):
    card(draw, (691, 298, 1218, 519), WHITE, '#becbef', 12)
    draw.rounded_rectangle((709, 315, 1200, 321), 3, fill=BLUE)
    text(draw, (710, 337), slide['kicker'], 12, NAVY, True)
    fitted(draw, (710, 357), slide['title'], 488, 22, INK, True, max_lines=2)
    rows = slide['rows']
    if not 2 <= len(rows) <= 3:
        raise ValueError('The slide needs two or three evidence rows')
    for index, row in enumerate(rows):
        y = 411 + 23 * index
        draw.line((710, y - 4, 1198, y - 4), fill=LINE)
        fitted(draw, (710, y), row['label'], 210, 14, INK, True)
        fitted(draw, (930, y), row['value'], 265, 14, MUTED)
    if slide.get('takeaway'):
        fitted(draw, (710, 491), slide['takeaway'], 488, 13, NAVY, True)


def draw_output(draw, scene):
    tag(draw, 691, 536, scene['right_output'], 14, '#e5f5ee', GOOD)
    if scene.get('right_footer'):
        fitted(draw, (692, 578), scene['right_footer'], 525, 13, MUTED)


def comparison(scene, frame):
    image = canvas()
    draw = ImageDraw.Draw(image)
    mark(image, 38, 29, 49)
    badge = scene.get('badge', 'Illustrative Oria workflow')
    badge_width = int(draw.textlength(badge, font=font(13, True))) + 24
    fitted(draw, (101, 34), scene['title'], 1115 - badge_width, 38, INK, True)
    tag(draw, 1240 - badge_width, 44, badge, fill='#e8eefb', color=NAVY)
    card(draw, (38, 108, 638, 606))
    card(draw, (656, 108, 1242, 606), '#f7faff', '#cbd8f1')
    fitted(draw, (69, 135), scene['left_title'], 535, 22, INK, True)
    fitted(draw, (685, 135), scene['right_title'], 529, 22, INK, True)
    text(draw, (69, 166), scene.get('left_tag', 'Local files'), 13, MUTED)
    card(draw, (69, 193, 605, 248), '#f4f7fc', None, 10)
    fitted(draw, (82, 205), scene['prompt'], 505, 15, INK, max_lines=2)
    text(draw, (685, 166), 'Presentation design', 13, MUTED)
    tag(draw, 685, 193, scene['right_source'], 14)
    steps = scene['right_steps']
    if not 2 <= len(steps) <= 3:
        raise ValueError('The Oria side needs two or three workflow steps')
    for index, step in enumerate(steps):
        position = (685 + index * (180 if len(steps) == 3 else 263), 249)
        appear(image, frame, 5 + 6 * index,
               lambda surface, point=position, label=step: fitted(surface, point, label, 166 if len(steps) == 3 else 247, 14, NAVY, True, max_lines=2))

    y = 266
    for index, block in enumerate(scene['left_blocks']):
        if y >= 555:
            raise ValueError('Local preview blocks exceed the panel height')
        # Layout measurements stay fixed during each reveal.
        height = draw_local_block(ImageDraw.Draw(Image.new('RGB', (1, 1))), 74, y, block)
        appear(image, frame, 2 + index * 4,
               lambda surface, top=y, item=block: draw_local_block(surface, 74, top, item))
        y += height
    if y > 577:
        raise ValueError('Local preview blocks exceed the panel height')
    if scene.get('left_footer'):
        fitted(draw, (69, 578), scene['left_footer'], 533, 13, MUTED)
    appear(image, frame, 16, lambda surface: draw_slide(surface, scene['right_slide']))
    appear(image, frame, 27, lambda surface: draw_output(surface, scene))
    return image


def social(scene, output):
    image = canvas()
    draw = ImageDraw.Draw(image)
    data = scene['social']
    card(draw, (40, 43, 1240, 595), WHITE, LINE, 28)
    mark(image, 86, 89, 58)
    text(draw, (159, 104), 'Oria', 34, INK, True)
    fitted(draw, (84, 212), data['headline'], 1098, 49, INK, True, max_lines=2)
    fitted(draw, (86, 345), data['sub'], 1095, 23, MUTED, max_lines=2)
    x = 86
    for chip in data['chips']:
        x += tag(draw, x, 445, chip, 14) + 12
    if x > 1193:
        raise ValueError('Social preview chips exceed the card width')
    if data.get('foot'):
        fitted(draw, (86, 533), data['foot'], 1092, 17, MUTED)
    output.parent.mkdir(parents=True, exist_ok=True)
    image.save(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--scenes', type=Path, required=True)
    parser.add_argument('--id', default='skill-comparison', choices=['skill-comparison'])
    parser.add_argument('--out', type=Path)
    parser.add_argument('--social', type=Path)
    parser.add_argument('--jobs', type=int, default=1, help=argparse.SUPPRESS)
    args = parser.parse_args()
    scene = json.loads((args.scenes / f'{args.id}.json').read_text(encoding='utf-8-sig'))
    if args.social:
        social(scene, args.social)
    elif args.out:
        args.out.mkdir(parents=True, exist_ok=True)
        frames = [comparison(scene, index) for index in range(FRAME_COUNT)]
        frames[0].save(args.out / f'{args.id}.gif', save_all=True, append_images=frames[1:],
                       duration=[135] * (len(frames) - 1) + [1700], loop=0, disposal=2)
    else:
        parser.error('Choose --social or --out')


if __name__ == '__main__':
    main()
