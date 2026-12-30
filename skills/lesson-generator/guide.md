# Building the deck

The deck must cover every objective, fit its time exactly, be fun to sit through, and leave the instructor nothing to prepare.

## Length

| Class | Length |
|---|---|
| Instructor gave a time | That time |
| Belt | **100 minutes** |
| Camp | **6 hours**, breaks and lunch included |

Ignore the "1 hour" printed in a lesson plan; it isn't the class length.

Assume 4–10 students at the belt's age (STEM Jr 5–7, Foundation 6–8, White, Gray and Orange 8–11, Yellow 9–12, Green 10–13, Red and Blue 11–15, Black 13+) with mixed energy, unless told otherwise.

## Plan

Group the objectives into **2–5 learning goals** that each share one idea. Labs aren't goals; they go in the lab block.

**Belt, 100 minutes**

| Block | Minutes |
|---|---|
| Hook and warm-up | 5 |
| Learning goals, sharing the time equally | 60 |
| Lab | 30 |
| Showcase and exit ticket | 5 |

Each goal is teach, then try, then game. With 3 goals that is 20 minutes each (9 + 5 + 6); with 5 goals, 12 each (5 + 3 + 4). For another length, keep 5 minutes at each end and split the rest two-thirds goals, one-third lab.

**Camp, 6 hours**

| Elapsed | Block |
|---|---|
| 0:00–0:20 | Welcome, icebreaker, today's mission |
| 0:20–1:20 | Block 1: first goals and Lab 1 |
| 1:20–1:35 | Break |
| 1:35–2:45 | Block 2: next goals and Lab 2 |
| 2:45–3:30 | Lunch |
| 3:30–3:45 | Energizer away from the screens |
| 3:45–4:45 | Block 3: last goals and Lab 3 |
| 4:45–5:00 | Break |
| 5:00–5:40 | Block 4: make the project your own |
| 5:40–6:00 | Showcase and awards |

Let the labs build toward one project that students show at the end. If the plans are short for 6 hours, go deeper with challenges and project time instead of adding unrelated topics.

Write out the schedule first. The minutes must add up to the class length exactly.

## Content

The workbooks list what students must be able to do, not how to teach it, so write the explanations, examples and code yourself. With attached plans, use their definitions, examples and project requirements as written.

Write for a US school: dollars, US spelling and US units.

Use the instructor notes from the lookup. They flag mistakes in iCode's own material: teach the corrected version and mention it in the speaker notes. Never put those notes on a slide.

## Labs

**Programming lessons always get a lab**: one for a belt class, one per block for a camp. Use the workbook's lab if it has one; otherwise design one that uses the lesson's objectives together. "Programming" includes block coding, Arduino, game scripting and HTML/CSS.

Make each lab 4–6 steps, each a few lines and a visible result, so students can run the code after every step. Create the files, don't just describe them:

- **Starter**: runs as given, with the setup done and a numbered comment at each step that says what to do and gives a hint, but not the answer.
- **Solution**: the same file finished, with the same numbers.

```python
# TODO 2: Add up every number in scores and save it in total.
#         Hint: sum() does this in one call.
total = 0
```

```python
# SOLUTION 2: sum() adds every number in the list.
total = sum(scores)
```

Use the lesson's real language and file type (`.py`, `.html`, `.js`, `.cs`, `.lua`, `.ino`), and include any data files the lab needs. Keep code lines to 60 characters, comments included, so they fit on a slide.

**When the lesson calls for real data, use real data.** Download a public dataset with `git clone` from GitHub, since other sites are often blocked, and open the file before you build on it. For US births, use `https://github.com/jakevdp/data-CDCbirths` (`births.csv`, 1969 to 2008). If no real dataset can be reached, make a practice file, call it practice data on the slides as well as in the notes, and tell the instructor. Never name a dataset, link or repo you haven't opened. Copy sample rows and expected output from the actual file and an actual run.

For block or visual tools (Scratch, MakeCode, App Inventor, Blueprints), make the starter and solution step-by-step build sheets that name the exact blocks, with the same `TODO 1:` and `SOLUTION 1:` numbering.

Check every pair, then run the solution and confirm that its output is right. Say so in the hand-off if it can't run here because it needs a drone, a board or an engine.

```bash
python3 "$REPO/scripts/check_lab.py" starter.py solution.py
```

**Every step appears in the deck as two slides:**

1. **The step**: its number and task, where it goes in the file, and how to tackle it, as one or two guiding questions and a hint.
2. **The solution**: the finished code for that step with the new lines highlighted, why it works in one sentence, and what students should see when they run it.

Always include the solution slides. The code on them must match the solution file exactly.

Lessons with no programming (robot building, circuits, design, unplugged) get a hands-on build or challenge in the lab block, with the same step and solution slides.

## Slides

1. **Cover** with a fun title
2. **Mission map**: the schedule, with labs and games standing out
3. **Hook**: a puzzle, demo or "what do you think happens?" that takes under 3 minutes
4. **For each goal**: a big-idea slide, 1–3 teaching slides, a try-it, a quick check and a game slide
5. **Lab**: what we're building, how to open the starter file, the step and solution pairs, then a challenge for fast finishers
6. **Showcase and exit ticket**: one question per goal

Camp decks add break, lunch and energizer slides with the time to be back.

A belt deck runs about 35–50 slides and a camp deck about 55–75. Reuse a few layouts.

**Make it interactive.** Students should do something at least every 5 minutes: predict the output, spot the bug, vote with your feet, race a partner, act out the algorithm. Reveal answers on a click. Where the format allows live embeds, add 2–4 small ones that teach the idea, such as a slider that moves the mean or a sorting race. Keep one theme or story running through the deck, matched to the age group.

**Make it readable from the back row.** One idea per slide, at most 3 questions with reveals on a slide, big type, short sentences, at most 12 lines of code in a monospace font on a dark panel. Game slides and lab slides each get their own look.

**Nothing may be cut off or overlap**, including after every answer is revealed. Leave room for the answers when you lay out the slide, and keep page numbers and navigation buttons apart.

**Speaker notes on every slide**: the objective, what to say, the expected answers, common mistakes, and what to cut if time is short. Put the minute range in the footer.

**Format**: what the instructor asked for; otherwise a Slides artifact if available (follow that type's instructions); otherwise PowerPoint; otherwise one HTML file.

## Games

Each goal ends with a game that practices that skill. Pick free, no-login browser games, and use only the instructor's sites if they named any. Open every link to check that it loads, is free and fits, all in one step. If nothing fits or a link can't be checked, make the game yourself: a live embed, a team quiz or an unplugged challenge. Never list an unchecked link as working.

Starting points: Flexbox Froggy and Grid Garden (CSS layout), CSS Diner (selectors), CodeCombat (Python, JavaScript), Blockly Games and Code.org (blocks, logic), Lightbot (sequencing), SQL Island (SQL), Can't Unsee (design).

On the slide: the name, the link, which levels, the minutes, and a stretch goal.

## Before handing off

- Every objective is on a slide and named in its notes
- The minutes add up to exactly 100, or 6 hours, or the time given
- Lab pairs pass the check, solutions ran, and slide code matches the files
- Every step has its solution slide
- Every link was opened, including any named in the notes
- Nothing is cut off with every answer revealed. Render the slides and look if you can; otherwise count the lines on the fullest slides and tell the instructor you couldn't look
- Sample data and expected output match the files

Then give the instructor, in a few lines: the deck, the lab files (student starters separate from solutions, zipped if there are several), anything to set up before class, anything you couldn't check, and what to cut if class runs long. Mention that `report-generator` can write the report afterwards.
