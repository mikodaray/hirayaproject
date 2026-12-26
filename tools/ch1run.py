#!/usr/bin/env python3
"""Chapter 1 constitution run (2026-12-27). Builds one condensed prompt per page from tools/ch1run_specs/*.py.
Every prompt gets the rules of art/PAGE-CONSTITUTION.md. Usage: python3 tools/ch1run.py 1 3 4 --out DIR"""
import argparse, glob, importlib.util, os, sys
sys.path.insert(0, 'tools')
_s = importlib.util.spec_from_file_location('mpb', 'tools/make-prompt-bundle.py'); mpb = importlib.util.module_from_spec(_s); _s.loader.exec_module(mpb)
SHEET = {k: v[1] for k, v in mpb.SHEETS.items()}; LABEL = dict(mpb.LABELS); PAGES = {}
SCHOOL = 'art/places/durian-city-high-school-v1.png'; HOME = 'art/places/jeff-family-home-v1.png'
LOCK = {
 'jeff': "JEFF: 18 year old male student. Messy ube purple hair falling over one eye, narrow calm eyes, tall and lean, a small stone pendant on a cord around his neck, one shoulder bag strap. He NEVER wears glasses.",
 'hal': "HAL BAUTISTA: 18 year old male student. Neat combed chestnut brown hair, big round thin black framed glasses, big expressive eyes, freckles. The SHORTEST, his head reaches Jeff's chest, but with a normal 18 year old body, never a child or chibi. His backpack is huge, bigger than his torso, always the same size.",
 'mel': "MEL: 18 year old male student. Long wavy golden blonde hair, very big, tall and heavy, gentle face, the TALLEST of the four. Carries a wooden violin and bow. Never wears glasses.",
 'nikki': "NIKKI: 18 year old female student. Long wavy chestnut brown hair with a side part and a white hair clip, a fuller figure drawn naturally and modestly, white blouse and white skirt. Never wears glasses.",
 'archie': "SIR ARCHIE: young male teacher. Messy short pure white hair, thin dark rectangle glasses, tall, muscular, cream buttoned shirt under a long cardigan, ID lanyard. ALWAYS wears his rectangle glasses.",
}
STYLE = ("A single vertical Japanese shonen manga page in FULL COLOR, aspect ratio 2:3, like the digitally colored edition of a printed manga. Hand drawn black ink linework with bold varied line weight and hatching, colored with rich flat cel colors and simple shadows. "
         "A normal printed manga page with separate bordered panels, NOT a scrolling webtoon. Clearly a drawing, not realistic, not 3D, not photographic. Bold shonen manga style with expressive faces and dynamic perspective. Panels read LEFT TO RIGHT, top to bottom, with even clean white gutters and an even white margin on ALL four sides of the page, also below the last panel.")
def ref_note(keys, place):
    names = ([place[0]] if place else []) + [LABEL[k] for k in keys]
    if not names: return 'There is no reference image for this page. Draw everything from the text.'
    s = 'REFERENCE IMAGE: the attached image has labeled panels: ' + ', '.join(names) + '. Match each name to its panel. Use the panels for the look only, never for pose or expression, and match their colors. Never draw the labels, the panel borders or the sheet layout, and copy no text from the reference image onto this page.'
    return s
def prompt(n):
    p = PAGES[n]; keys = [k for k in p['chars'] if k in SHEET]
    out = [ref_note(keys, p.get('place')), STYLE, 'PAGE LAYOUT: ' + p['layout']]
    if p['chars']:
        lock = 'CHARACTER LOCK. Only these named characters appear: ' + ', '.join(LABEL.get(k, k.upper()) for k in p['chars']) + '.\n' + '\n'.join(LOCK[k] for k in p['chars'])
        if any(k in ('jeff', 'hal', 'mel', 'jestoni', 'dan') for k in p['chars']) and not p.get('nouniform'): lock += '\nMale students wear the boys uniform, a blue short sleeved buttoned shirt, khaki pants and black shoes.'
        out.append(lock + '\nSame face, hair, build and clothes in every panel.')
    out.append('SETTING: ' + p['setting'])
    out += ['PANEL %d, %s' % (i + 1, t) for i, t in enumerate(p['panels'])]
    if p.get('notes'): out.append('PAGE NOTES: ' + p['notes'])
    out.append('FACES, animated and clear: ' + p['faces'])
    out.append("POSITION AND SPACING: follow the left and right positions exactly. Each named character appears at most ONCE inside a panel. Whoever speaks first is on the left or has the higher bubble, so the lines read in the order written. Every tail points at its own speaker. Clear room around each character, no merged bodies, no head, hand or face cut off by accident, and no bubble or caption over a face, a hand or an important object. A character keeps the same clothes, colors, bag and light on the whole page, but a different pose and camera angle in each panel.")
    if p.get('crowd'): out.append('BACKGROUND PEOPLE: ' + p['crowd'] + ' Every one is a different person with a different height, build, haircut, bag and pose. No clones, no look alikes, nobody resembles a named character. Boys wear the blue shirt and khaki pants, never a white shirt. Girls wear a white blouse and white skirt.')
    out.append('LETTERING: draw every speech bubble, caption box and sound effect exactly as written, spelled correctly, hand lettered, each one exactly once and as many words as written. Bubbles are plain rounded shapes, caption boxes are plain rectangles. Add NO other text, no name labels, no page number, no signage unless listed, no watermark, no Japanese sound effects.')
    out.append('ANATOMY: every person has exactly two arms, two hands and two legs. Every arm has two segments and exactly ONE elbow. Every visible hand has four fingers and one thumb, count them, and wrists bend only in natural directions. Keep hands simple. Avoid black and white panels, extra or missing limbs or fingers, second copies of a character, swapped glasses, realistic or 3D rendering, and copies of any existing characters.')
    out.append(mpb.FINAL_PASS)
    return '\n\n'.join(out)
def load():
    for f in sorted(glob.glob('tools/ch1run_specs/*.py')):
        g = {'PAGES': PAGES, 'LOCK': LOCK, 'SHEET': SHEET, 'LABEL': LABEL, 'SCHOOL': ('DURIAN CITY HIGH SCHOOL', SCHOOL), 'HOME': ("JEFF'S FAMILY HOME", HOME)}
        exec(open(f, encoding='utf-8').read(), g)
if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('pages', type=int, nargs='+'); a.add_argument('--out', default='.'); x = a.parse_args(); load()
    os.makedirs(x.out, exist_ok=True); os.makedirs('art/prompts/ch1-run', exist_ok=True)
    for n in x.pages:
        t = prompt(n); open('art/prompts/ch1-run/page-%02d.txt' % n, 'w', encoding='utf-8').write(t + '\n'); open(os.path.join(x.out, 'hiraya-p%02d-prompt.txt' % n), 'w', encoding='utf-8').write(t + '\n')
        items = ([(PAGES[n]['place'][0], 'LOCATION', PAGES[n]['place'][1])] if PAGES[n].get('place') else []) + [(LABEL[k], 'CHARACTER', SHEET[k]) for k in PAGES[n]['chars'] if k in SHEET]
        if items: mpb.compose_refs(items, os.path.join(x.out, 'hiraya-p%02d-ref.jpg' % n))
        print(n, len(t), len(items))
