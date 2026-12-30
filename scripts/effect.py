"""Midnight countdown. Layout is indexed in original, zero-based frames."""
import json
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont

DEFAULT_WORDS = ("As (2026) draws to its close", "How should I learn to say goodbye?",
                 "Reflecting on 2026", "I can let you go without much reluctance.",
                 "2027 is the new blank page.")


@lru_cache(maxsize=2)
def _layout(assets):
    return json.loads((assets/'layout.json').read_text(encoding='utf8'))


@lru_cache(maxsize=5)
def _ink(assets, plate):
    with Image.open(assets / f'a{plate}.png') as src:
        return src.convert('RGBA')


@lru_cache(maxsize=16)
def _label(assets, s, size, limit):
    face = ImageFont.truetype(str(assets/'font.ttf'), size*2)
    s = str(s).replace('\n', ' ')[:200] or ' '
    x, y, u, v = face.getbbox(s)
    mask = Image.new('L', (max(u-x, 1), max(v-y, 1)))
    ImageDraw.Draw(mask).text((-x,-y), s, font=face, fill=255)
    return mask.resize((max(1, min(limit, round(mask.width/2))), max(1, round(mask.height/2))), Image.Resampling.LANCZOS)


def _clock(out, f, words, assets):
    if f >= 721:
        label = _label(assets, words[4], 29, 347)
        out.paste('white', (640-label.width//2, 360-label.height//2, 640-label.width//2+label.width, 360-label.height//2+label.height), label)
        return
    opening = f <= 58
    axis = 645 if opening else 640
    if opening:
        angle = -40 if f <= 8 else -25 if f <= 25 else -15 if f <= 42 else 0
    else:
        angle = float(np.interp(f, [590,600,615,630,646,650,662,675,690,699], [39,30,23,18,16,16,10,5,2,0]))
    a, b = words[:2] if opening else words[2:4]
    left = _label(assets, a, 32 if opening else 30, 370 if opening else 255)
    right = _label(assets, b, 28, 454 if opening else 520)
    layer = Image.new('L', out.size)
    layer.paste(right, (axis+(40 if opening else 36),360-right.height//2))
    if angle:
        layer = layer.rotate(-angle, Image.Resampling.BICUBIC, center=(axis,360))
    layer.paste(left, ((612 if opening else 605)-left.width,360-left.height//2))
    r = 16 if opening else 12
    ImageDraw.Draw(layer).ellipse((axis-r,360-r,axis+r,360+r), fill=255)
    out.paste('white', (0,0,1280,720), layer)


def render(f, images, cfg, assets):
    plate, layers = _layout(assets)[f]
    out = Image.new('RGB', (1280,720), '#f7f7f7' if f < 2 else 'black')
    if f == 58:
        out.paste('#8ed7d5', (0,0,640,720))
    for idx,x,y,w,h,cx,cy,z,alpha in layers:
        if x+w <= 0 or y+h <= 0 or x >= 1280 or y >= 720 or not alpha:
            continue
        im = images[idx]
        iw, ih = im.size
        scale = max(w/iw,h/ih)*z
        sw, sh = min(iw,w/scale), min(ih,h/scale)
        sx = max(0,min(iw-sw,cx*iw-sw*.5))
        sy = max(0,min(ih-sh,cy*ih-sh*.5))
        crop = im.resize((w,h), Image.Resampling.BILINEAR, box=(sx,sy,min(iw,sx+sw),min(ih,sy+sh)))
        if alpha < 255 and f >= 2:
            crop = Image.blend(out.crop((x,y,x+w,y+h)),crop,alpha/255)
        out.paste(crop,(x,y))
    if 2 <= f <= 58 or 516 <= f <= 790:
        words = list(DEFAULT_WORDS)
        for j, word in enumerate((cfg.get('words') or [])[:5]):
            if word is not None:
                words[j] = str(word)
        _clock(out,f,words,assets)
    elif plate in (0,6,8,9,10,11,12,13,14,25):
        ink = _ink(assets,plate)
        out.paste(ink,(0,0),ink)
    return out
