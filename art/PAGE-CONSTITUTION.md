# Page constitution

DECIDED by the creator, 2026-12-27. This is how every Hiraya page is made. When the creator says "generate page N", follow all of it without being asked again. ART-STYLE.md still holds the art rules. This file holds the process, the added rules, and the check list.

## Part 1. The process, every time
1. Pull the repo. Read the page in story-bible/chapter-1/, ART-STYLE.md, this file, and the pages before and after it. Check which version is current. Never assume from memory.
2. Write the prompt as a new version in art/prompts/. Condensed, under 10000 characters, with every rule in Part 2. Never overwrite an old version.
3. Use ONE labeled reference image from art/references/combined/. Build it if it is missing.
4. Save the prompt as a TEXT FILE. Do not type a long prompt into Copilot.
5. On the creator's Mac, put the text file and the reference image in Downloads. Open the Copilot app, start a NEW chat, attach both files, and send a short message: the text file is the full prompt, follow it exactly, draw the page now, do not summarize.
6. Ask for full screen control only to attach, send and download. Give the screen back while Copilot draws.
7. Download the full size image and bring it back to the chat.
8. VERIFY with Part 3, zoomed in on every panel. Never judge from the small view.
9. If anything fails, write down each finding, fix the prompt so each finding is answered, save it as the next version, and generate again. Stop after 3 tries on one page, show the best one, and tell the creator what is still wrong.
   A very small mistake on a good page, such as one extra sound effect or two crowd people with the same hair, may be retouched directly on the image. Hands, faces, positions and bubbles are never patched, they are regenerated. Always tell the creator what was retouched.
10. Save the image in art/pages/ under a new version name, add a line to art/README.md with the status and any known issue, then commit and push.
11. UPLOAD EVERY NEW PAGE AT ONCE (creator, 2026-12-27). As soon as a page is downloaded, put it in art/pages/color/ and the reader with tools/publish.sh, then check it. If it fails the check, redo it and replace it. A page is approved only when the creator says so.
12. Prompts for a whole chapter are built with tools/ch1run.py from tools/ch1run_specs/. Several Copilot chats can draw at the same time. Copilot has a MONTHLY IMAGE LIMIT, so check the first chat of each batch for the limit message.
13. CANVA IS THE BACKUP (tested 2026-12-27). Import the reference sheet, generate at 2:3, place the picture in a 2:3 Canva design and export it as PNG 1024x1536, then save the real image file in the repo, never only a link. To fix a page, redraw it from a corrected prompt. Asking Canva to edit a finished page often breaks other panels.

## Part 2. Rules every page prompt must have
1. NO REPEATED CHARACTERS. State how many times each named character appears in each panel. Nobody in the crowd looks like a main character. No two background people share a back view, haircut, bag or stance.
2. HANDS. Say what each visible hand is doing. Four fingers and one thumb, wrists bend only in natural directions. Prefer simple hands: a closed fist on a strap, hands in pockets, or hands out of frame. Avoid open palms toward the viewer unless the story needs them.
3. POSITION. Every panel says who is on the left, who is on the right, which way each one faces, and how far apart they are.
4. BUBBLE ORDER. The person who speaks first stands on the left, or has the higher bubble. Reading left to right and top to bottom must give the lines in the right order. Every tail points at its own speaker.
5. SPACING. Clear room around each character. No head, hand or face cut off by accident, no merged bodies, no bubble or caption over a face, a hand or an important object. Even gutters and an even white margin around the page.
6. CONTINUITY. A character keeps the same facing, clothes, bag, bag size and light from panel to panel unless the story changes it.
7. PLACE LOGIC. State the direction of travel and what is behind the characters. Nobody walks away from the place they are going to.
8. UNIFORMS IN THE CROWD. Boys wear the same blue shirt and khaki pants, girls wear a white blouse and white skirt.
9. SMALL CROWDS. Give a number, about 4 to 8 people. Anyone further away is a plain shape.
10. PROPS. Say the material and shape of story objects, for example an opaque paper bag, not plastic.
11. SOUND EFFECT COUNT. Say exactly how many times each sound effect word is written, and that no extra copy is allowed.
12. Everything in ART-STYLE.md: character lock, no extra text, intro caption only once, varied poses, focus on the main character, expressions, one elbow per arm, Filipino sound effects, full color, and the final anatomy line at the very end.
13. ARMS IN SIDE VIEWS. When one arm is raised, say where the other arm is. Extra third arms appeared on pages 13 and 31.
14. THREE LINE EXCHANGES. When one character speaks first and last, put the last bubble low, next to that speaker. Pages 23 and 24 failed without this.

## Part 3. Check list, zoom in on every panel
- [ ] Number of panels, layout and reading order match the storyboard
- [ ] Each named character appears the right number of times, no clones, no look alikes in the crowd
- [ ] Every visible hand: five fingers, natural wrist, joined to the right arm
- [ ] Every arm has one elbow, every leg has one knee, no extra or missing limbs
- [ ] Positions, facing and height gaps match the script
- [ ] Bubbles read in the right order, tails point at the right speaker, nothing important is covered
- [ ] Every line, caption and sound effect is spelled exactly, with no extra text
- [ ] Hair, glasses, necklace, bags and uniforms match the character sheets in every panel
- [ ] Direction of travel and background make sense, and props are correct
- [ ] Faces show the right emotion
- [ ] Full color, no Japanese sound effects, no watermark
- [ ] Even margins and gutters, nothing cut off by accident

## Why these rules exist
Page 2 version 3 looked fine in the small view. Zoomed in, Hal's hands were malformed, the school was behind Jeff while he walked to it, some crowd figures repeated or wore the wrong shirt, Hal's backpack changed size, the answer was read before the line it answers, and the paper bag was plastic.
Version 4 fixed all of these. The check still found one extra TAP and two girls with the same long black hair, and both were retouched.
