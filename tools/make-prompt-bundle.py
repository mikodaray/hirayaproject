#!/usr/bin/env python3
"""Makes a prompt bundle: a zip with prompt.txt plus the character reference images that the prompt needs.
Run from the repo root:
  python3 tools/make-prompt-bundle.py --page 2 --out /path/to/out
  python3 tools/make-prompt-bundle.py --cover --out /path/to/out   (adds the logo automatically)
  add --extra file1,file2 to attach any other reference images
  python3 tools/make-prompt-bundle.py --name X --prompt-md art/prompts/FILE.md --chars jeff,hal --out /path/to/out   (takes the block under ## Prompt)
  python3 tools/make-prompt-bundle.py --name my-image --prompt-file prompt.txt --chars jeff,hal --out /path/to/out
Characters: jeff, hal, mel, nikki, archie, totet, procopio. The current sheet for each is listed in SHEETS.
"""
import argparse, re, zipfile, os

SHEETS = {
 'jeff':  ('Jeff',       'art/characters/01-jeff-sheet-v1.png'),
 'hal':   ('Hal',        'art/characters/02-hal-sheet-v3.png'),
 'mel':   ('Mel',        'art/characters/03-mel-sheet-v1.png'),
 'nikki': ('Nikki',      'art/characters/04-nikki-sheet-v1.png'),
 'archie':('Sir Archie', 'art/characters/05-sir-archie-sheet-v1.png'),
 'totet': ('Totet',      'art/characters/06-totet-sheet-v1.png'),
 'procopio': ('Tandang Procopio', 'art/characters/07-tandang-procopio-sheet-v1.png'),
}
NAMES = {'jeff':r'\bJeff\b','hal':r'\bHal\b','mel':r'\bMel\b','nikki':r'\bNikki\b','archie':r'\b(Sir Archie|Archie)\b','totet':r'\bTotet\b','procopio':r'\b(Tandang Procopio|Procopio)\b'}
ORDER = ['jeff','hal','mel','nikki','archie','totet','procopio']

def page_prompt(n):
    t = open('art/prompts/ch1-pages-all-with-dialogue.md').read()
    if n == 1:
        v = open('art/prompts/ch1-page-01.md').read()
        m = re.search(r'## Version 4.*?```\n(.*?)\n```', v, re.S)
        return m.group(1).strip(), ['jeff']
    pre = re.search(r'## COMMON PREFIX\n(.*?)\n\n## COMMON ENDING\n(.*?)\n\n## Page', t, re.S)
    m = re.search(r'## Page %d .*?(?=\n## Page %d |\Z)' % (n, n + 1), t, re.S)
    block = m.group(0).strip()
    chars = [c for c in ORDER if re.search(NAMES[c], block) or (c in ('jeff', 'hal', 'mel') and re.search(r'\bthe trio\b', block, re.I))]  # 'the trio' means Jeff, Hal and Mel
    return pre.group(1).strip() + '\n\n' + block + '\n\n' + pre.group(2).strip(), chars

def cover_prompt():
    t = open('art/prompts/03-chapter-1-cover-warriors.md').read()
    return re.search(r'## Prompt\n```\n(.*?)\n```', t, re.S).group(1).strip(), ['jeff','hal','mel','nikki']

JOINTS = (" Joints must be correct: every arm has exactly two segments, an upper arm and a forearm, joined at exactly ONE elbow, from a shoulder that sits right next to the neck and torso to the wrist, "
          "with no extra bend, no second elbow, no third segment, and every leg has exactly one knee. Check every arm of every person, including folded arms, arms resting on desks and hands held to the face. "
          "Avoid arms with three segments, two elbows, extra joints, extra bends, rubbery or too long arms, and arms attached in the wrong place.")

# Added 2026-11-08 after page 4 showed cloned crowds and a stray caption.
CROWD_RULE = ("CROWD STAGING. Every visible background person must have a unique silhouette. No two people may share the same stride, arm position, head angle, shoulder angle, walking pose or stance. "
              "No clone crowds, no mirrored poses, no copy-paste walking cycles, no repeated body language. Give each figure a different leg position, torso twist and head direction. "
              "Do not line groups up in a straight row. Stagger them in depth, some slightly ahead, some behind, some partly hidden, with overlapping figures and varied spacing, so the group feels natural and not posed for a photo. ")
NO_EXTRA_TEXT = ("NO EXTRA TEXT. Only the lettering listed in the panel descriptions may appear. A panel with no Lettering line has NO text of any kind. "
                 "Do not add name captions, introductions, labels, signs with new words, or any caption for a character who is not listed in the CAPTIONS MUST READ EXACTLY block. "
                 "Do not carry text over from the reference images. If a character has no caption on this page, draw no caption for them. ")
VARIED_POSES = ("VARIED POSES AND ANGLES. When the same character appears in more than one panel, draw them with a different pose, a different body position and a different camera angle in each panel "
                "(front, three quarter, side, from behind, high angle, low angle, close up, wide). Do not repeat the same stance, the same gesture or the same head angle twice, and do not reuse the same drawing of a character in two panels. "
                "Vary the distance too, so the page feels dynamic and not like copy pasted figures. ")
FOCUS_RULE = ("FOCUS ON THE MAIN CHARACTER. In a panel that shows a group or crowd where one character is meant to be the focus, make the main character stand out by darkening everyone else and the surroundings: "
              "heavier gray screentone, deeper hatching and shadow on the background and on the other people, while the main character stays lighter, cleaner and sharper. "
              "If a panel has no single main character, such as a group shot where everyone matters equally, do NOT darken anyone, keep the tones even. ")
CROWD_WORDS = re.compile(r'crowd|students|group of|classmates|flanking|friends|entourage|wave', re.I)
def crowd_block(prompt):
    return CROWD_RULE if CROWD_WORDS.search(prompt) else ''

# Added 2026-11-08 at the creator's request: goes at the very end of EVERY image generation prompt.
FINAL_PASS = "Final anatomy pass before rendering: inspect every visible character and remove any extra limbs, extra fingers, duplicate hands, merged hands, phantom hands, or malformed joints."

# Added 2026-12-27, from art/PAGE-CONSTITUTION.md Part 2. Goes into every page prompt.
PAGE_RULES = ("NO REPEATED CHARACTERS. Each named character appears only once inside a panel. Nobody in the background looks like a main character, and no two background people share a back view, haircut, bag or stance. Keep crowds small, about 4 to 8 people, anyone further away is a plain shape. "
              "HANDS. Every visible hand has four fingers and one thumb, count them, and wrists bend only in natural directions. Use simple hands, such as a closed fist on a strap or hands in pockets, or keep hands out of frame, unless the panel needs an open hand. "
              "POSITION AND BUBBLE ORDER. Whoever speaks first in a panel stands on the left or has the higher bubble, so reading left to right, top to bottom gives the lines in the order they are written. Every tail points at its own speaker. "
              "SPACING. Give each character clear room. No head, hand or face is cut off by accident, no bodies merge, and no bubble or caption covers a face, a hand or an important object. Even gutters and an even white margin around the page. "
              "CONTINUITY. Each character keeps the same facing direction, clothes, bag, bag size and light from panel to panel. People walk toward the place they are going to, and that place is never behind them. "
              "UNIFORMS IN THE CROWD. Every boy wears the same gray toned short sleeved shirt and khaki pants, never a white shirt. Every girl wears a white blouse and white skirt. "
              "SOUND EFFECT COUNT. Write each sound effect word exactly as many times as the panel description lists it, with no extra copies. ")

# ---- Character lock and exact caption copy (added 2026-11-08 after the page 2 generation problems) ----
# Goes at the very START of every prompt, before the page description. Only decided facts from story-bible/characters/.
# No numeric heights here on purpose, so the generator never letters them on the page.
LOCKS = {
 'jeff':  ('JEFF', 'male', 'messy ube purple hair falling over one eye, narrow calm eyes, relaxed expression, small pendant necklace, tall and lean, calm demeanor. NEVER wears glasses.', 'boys'),
 'hal':   ('HAL BAUTISTA', 'male', 'neat combed chestnut brown hair, big round thin black framed glasses, loud and expressive, very short but with an 18 year old body, not childlike. ALWAYS wears round glasses.', 'boys'),
 'mel':   ('MEL', 'male', 'long wavy golden blonde hair, big, tall and gentle looking, carries a brown wooden violin. Never wears glasses.', 'boys'),
 'nikki': ('NIKKI', 'female', 'long wavy chestnut brown hair with a side part and a white hair clip, curvy fuller figure drawn naturally and modestly, playful smirk. Never wears glasses.', 'girls'),
 'archie':('SIR ARCHIE', 'male', 'messy short pure white hair, thin dark rectangle glasses, tall, muscular and athletic, cream fitted buttoned shirt with a long brown cardigan, ID lanyard, black coffee thermos. ALWAYS wears rectangle glasses.', None),
 'totet': ('TOTET', 'female', 'glossy black bob cut with straight bangs, freckles on both cheeks and nose, short and petite. Never wears glasses.', 'girls'),
 'procopio': ('TANDANG PROCOPIO', 'male', 'very old, short silver white hair, short white goatee and mustache, scar across the left eye, dense tattoos on the whole right arm, beige cloth vest or robe over a dark wrap skirt, barefoot, layered beaded necklaces. Never wears glasses.', None),
}
GLASSES = ('hal', 'archie')

def _join(names):
    return names[0] if len(names) == 1 else ', '.join(names[:-1]) + ' and ' + names[-1]

def lock_block(chars):
    cs = [c for c in ORDER if c in chars and c in LOCKS]
    if not cs: return ''
    out = ['CHARACTER LOCK. CHARACTER CONSISTENCY IS MORE IMPORTANT THAN STYLE.',
           'These are recurring characters. Draw each one identically in every panel, exactly as on their attached character sheet. '
           'Do not redesign faces, hair, clothing, proportions, or accessories between panels, including in close ups and when characters overlap or stand close together.']
    for c in cs:
        n, g, d, _ = LOCKS[c]; out.append('%s: %s. %s' % (n, g, d))
    gl = [SHEETS[c][0] for c in cs if c in GLASSES]
    if gl:
        out.append('ACCESSORY RULES: Only %s %s glasses on this page. Everyone else never wears glasses.' % (_join(gl), 'wears' if len(gl) == 1 else 'wear'))
    else:
        out.append('ACCESSORY RULES: No named character wears glasses on this page.')
    out.append('Do not transfer accessories, hair, or clothing from one character to another.')
    boys = [SHEETS[c][0] for c in cs if LOCKS[c][3] == 'boys']
    girls = [SHEETS[c][0] for c in cs if LOCKS[c][3] == 'girls']
    u = []
    if boys: u.append('%s %s male and %s the boys school uniform (blue short sleeved buttoned shirt, khaki pants, black shoes) in every panel. Never draw %s in a skirt, blouse, dress, or any female uniform.' % (_join(boys), 'is' if len(boys) == 1 else 'are', 'wears' if len(boys) == 1 else 'wear', _join(boys)))
    if girls: u.append('%s %s female and %s the girls school uniform (white short sleeved blouse and white skirt) in every panel.' % (_join(girls), 'is' if len(girls) == 1 else 'are', 'wears' if len(girls) == 1 else 'wear'))
    if u: out.append('UNIFORM RULES: ' + ' '.join(u))
    return '\n'.join(out)

def caption_block(prompt):
    caps = re.findall(r'caption box reads "([^"]+)"', prompt)
    if not caps: return ''
    return ('CAPTIONS MUST READ EXACTLY as written here, nothing added and nothing removed. No extra lines, no extra facts, no ages, no heights, no relationships, and no leftover wording from earlier versions:\n'
            + '\n'.join('- "%s"' % c for c in caps))

# ---- One combined, labeled reference image per prompt (added 2026-11-08) ----
# The creator wants ONE image to attach instead of many. Each character sheet (and the location, and the logo for covers)
# is placed side by side, with the character or location name written on a label bar above it.
LABELS = {'jeff': 'JEFF', 'hal': 'HAL BAUTISTA', 'mel': 'MEL', 'nikki': 'NIKKI', 'archie': 'SIR ARCHIE', 'totet': 'TOTET', 'procopio': 'TANDANG PROCOPIO'}
PLACE_LABELS = {'durian-city-high-school-v1.png': 'DURIAN CITY HIGH SCHOOL', 'jeff-family-home-color-v1.png': "JEFF'S FAMILY HOME", 'hiraya-logo.png': 'HIRAYA LOGO'}

def ref_items(chars, extra=()):
    """List of (label, kind, path): extras first (location or logo), then the characters in cast order."""
    items = []
    for f in extra:
        base = os.path.basename(f)
        kind = 'LOGO' if 'logo' in base else 'LOCATION'
        items.append((PLACE_LABELS.get(base, os.path.splitext(base)[0].upper()), kind, f))
    for c in ORDER:
        if c in chars: items.append((LABELS[c], 'CHARACTER', SHEETS[c][1]))
    return items

def compose_refs(items, out_path):
    """Splice the images into one JPEG with a name label above each one. Returns out_path."""
    from PIL import Image, ImageDraw, ImageFont
    n = len(items); cols = n if n <= 5 else (n + 1) // 2; rows = (n + cols - 1) // cols
    W = min(1024, 4096 // cols); BAR = int(W * 0.13); GAP = max(6, W // 100)
    font_path = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
    if not os.path.exists(font_path): font_path = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
    cells = []
    for label, kind, path in items:
        im = Image.open(path).convert('RGB'); h = round(im.height * W / im.width)
        cells.append((label, kind, im.resize((W, h), Image.LANCZOS)))
    rowh = [max(c[2].height for c in cells[r * cols:(r + 1) * cols]) + BAR for r in range(rows)]
    canvas = Image.new('RGB', (cols * W + (cols + 1) * GAP, sum(rowh) + (rows + 1) * GAP), (255, 255, 255))
    d = ImageDraw.Draw(canvas)
    small = ImageFont.truetype(font_path, max(14, int(W * 0.03)))
    y = GAP
    for r in range(rows):
        for k, (label, kind, im) in enumerate(cells[r * cols:(r + 1) * cols]):
            x = GAP + k * (W + GAP)
            d.rectangle([x, y, x + W - 1, y + BAR - 1], fill=(20, 20, 20))
            size = int(W * 0.075)
            while size > 12:
                big = ImageFont.truetype(font_path, size)
                if d.textlength(label, font=big) <= W - 2 * GAP: break
                size -= 2
            d.text((x + W // 2, y + int(BAR * 0.40)), label, font=big, fill=(255, 255, 255), anchor='mm')
            d.text((x + W // 2, y + int(BAR * 0.82)), kind, font=small, fill=(190, 190, 190), anchor='mm')
            canvas.paste(im, (x, y + BAR))
        y += rowh[r] + GAP
    canvas.save(out_path, 'JPEG', quality=92)
    return out_path

COMBINED_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'art', 'references', 'combined')
def save_combined(items, filename):
    # Combined labeled reference images are saved in the repo so they never need to be rebuilt by hand.
    os.makedirs(COMBINED_DIR, exist_ok=True)
    path = os.path.join(COMBINED_DIR, filename); compose_refs(items, path); return path
def ref_note(items):
    labels = ', '.join('%s (%s)' % (l, k.lower()) for l, k, _ in items)
    return ('REFERENCE IMAGE: the ONE attached image combines labeled reference panels: ' + labels + '. '
            'Match each character or place to the panel with that name above it. Use the labels only to identify who is who. '
            'Do NOT draw the label bars, the label text, the panel borders, or the sheet layout anywhere in the page. '
            'Ignore any words or sound effect lettering that appear inside the reference panels, and do not copy them onto the page.')

def build(name, prompt, chars, out, extra=()):
    os.makedirs(out, exist_ok=True)
    zpath = os.path.join(out, name + '.zip')
    items = ref_items(chars, extra)
    if 'CHARACTER LOCK' not in prompt and lock_block(chars): prompt = lock_block(chars) + '\n\n' + prompt
    if 'REFERENCE IMAGE:' not in prompt and items: prompt = ref_note(items) + '\n\n' + prompt
    if 'CAPTIONS MUST READ EXACTLY' not in prompt and caption_block(prompt): prompt = prompt.rstrip() + '\n\n' + caption_block(prompt)
    if 'page-' in name and 'NO REPEAT' not in prompt: prompt = prompt.rstrip() + '\n\n' + PAGE_RULES.strip()
    if 'ONE elbow' not in prompt: prompt = prompt.rstrip() + JOINTS
    if FINAL_PASS not in prompt: prompt = prompt.rstrip() + '\n\n' + FINAL_PASS
    lines = ['HIRAYA PROMPT BUNDLE: ' + name, '', 'HOW TO USE', '1. Attach the ONE image in this bundle (references.jpg) to your image generator. It combines these labeled panels: ' + ', '.join('%s (%s)' % (l, k.lower()) for l, k, _ in items) + '.']
    lines += ['2. Paste everything under the line PROMPT below.', '3. CHECK THE RESULT: every person must have exactly 2 arms, each arm with exactly ONE elbow (two segments, never three), 2 hands, and 5 fingers on each hand. If not, regenerate, or attach the result and ask: Keep everything the same, only fix the anatomy so every person has exactly two arms and two hands with five fingers each.', '4. If a face drifts, attach that character sheet again with the result and ask for a fix on that character only.', '5. Faces must match the scene: animated, clear emotion, not the same resting face as the character sheet. If a face looks flat or copied, ask: Keep everything the same, only redraw the face of NAME with an expression that fits the scene (describe the emotion), animated and clearly showing emotion.', '', '=== PROMPT ===', '', prompt, '']
    with zipfile.ZipFile(zpath, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr(name + '/prompt.txt', '\n'.join(lines))
        if items:
            saved = save_combined(items, name + '-references.jpg'); z.write(saved, name + '/references.jpg')
    return zpath, chars

if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('--page', type=int); a.add_argument('--cover', action='store_true')
    a.add_argument('--name'); a.add_argument('--prompt-file'); a.add_argument('--prompt-md'); a.add_argument('--chars')
    a.add_argument('--out', default='.'); a.add_argument('--extra', default='')
    x = a.parse_args()
    if x.page: p, ch = page_prompt(x.page); name = 'hiraya-ch1-page-%02d' % x.page
    elif x.cover: p, ch = cover_prompt(); name = 'hiraya-ch1-cover-1-v3'
    elif x.prompt_md:
        p = re.search(r'## Prompt\n```\n(.*?)\n```', open(x.prompt_md).read(), re.S).group(1).strip(); ch = [c.strip() for c in x.chars.split(',')]; name = x.name
    else: p = open(x.prompt_file).read().strip(); ch = [c.strip() for c in x.chars.split(',')]; name = x.name
    ex = [e for e in x.extra.split(',') if e]
    if x.cover and not ex: ex = ['art/logo/hiraya-logo.png']
    print(build(name, p, ch, x.out, ex))
