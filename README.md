# Hiraya

Hiraya is a manga, a Filipino historical adventure story. This repository is the home for everything about it.

## How this repository is organized
All story documents live in the `story-bible/` folder:

- `story-bible/01-premise.md`: the core idea, themes, tone, audience
- `story-bible/02-characters.md`: main cast, supporting cast, relationships
- `story-bible/03-world-and-history.md`: setting, era, places, culture, rules of the world
- `story-bible/04-plot-outline.md`: arcs, chapters, key scenes
- `story-bible/05-research-notes.md`: historical sources, references, facts to verify
- `story-bible/06-ideas-inbox.md`: loose ideas, to sort later
- `story-bible/chapter-1/`: the 50 page draft storyboard for chapter 1, start with 00-overview.md
- `art/`: images, art style, and image prompts

## Reader
Open `index.html` through GitHub Pages to read the cover and the chapter 1 pages. To add a new page image, edit the `PAGES` list near the bottom of `index.html`.

## Working rules
- Add to the inbox first, then move ideas into the right doc once decided.
- Mark anything undecided as OPEN so we know what still needs a choice.
- Mark historical facts as VERIFIED or TO CHECK.

## Status
- Stage: early concept
- Last updated: 2026-11-04

## Storyboard and summary pages
- storyboard.html: the full 50 page storyboard with a box layout for every page. It reads from storyboard-data.js, which is built from the storyboard files. After you change the storyboard or a layout, run `python3 tools/build-storyboard-data.py` from the repo root. Layouts are listed in that script.
- summary.html: a short summary of Chapter 1.
- wiki.html: the story wiki. Entry 1 is the full Mythos writeup and entry 2 is a searchable glossary of every god, name, demigod, creature and monster. The glossary reads from wiki-data.js, which is built from story-bible/mythology/08 and 09. After you change those files, run `python3 tools/build-wiki-data.py` from the repo root.
- Both are linked from the header of index.html.

## Making a page
Read `art/PAGE-CONSTITUTION.md` first. It has the full process, the rules every page prompt must have, and the check list for the result.

## Prompt bundles
When a prompt is requested, it is sent as a zip: prompt.txt plus the character sheets needed. Make one with `python3 tools/make-prompt-bundle.py --page 2 --out <folder>` (or `--cover`, or `--name X --prompt-file F --chars jeff,hal`). The script lists which sheet is current for each character. When a new sheet replaces an old one, update SHEETS in that script.

Page range bundles: `python3 tools/make-pages-bundle.py 1 10 --out DIR` makes one zip with a prompt file per page and a shared references folder (character sheets, school image). Each prompt lists the images to attach, uses sheets for the look only, adds scene expressions and the joints rule.

Story status (2026-11-12): pages 1 to 10 are approved, pages 11 to 28 are a new draft arc, pages 29 to 50 are placeholders. The old Butuan draft is in story-bible/chapter-1/archive-butuan-draft/. The todo list is story-bible/07-todo.md.
