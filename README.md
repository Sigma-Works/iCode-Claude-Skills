# iCode Claude Skills

**One line in, a finished class out.** An instructor types a belt, sprint and lesson. Claude finds it in the curriculum, builds a 100-minute interactive deck with working labs, and writes the report for management afterwards.

| Skill | Say this | Get this |
|---|---|---|
| [`lesson-generator`](skills/lesson-generator) | "Green belt sprint 4 lessons 3 and 4" | An interactive slide deck, lab starter files, and step-by-step solutions |
| [`report-generator`](skills/report-generator) | "Report for green belt sprint 4 lesson 3 and lesson 4" | A 150–200 word report covering only the objectives the instructor ticked |

**What it covers:** 9 workbooks · 76 sprints · 607 class hours · 2,375 learning objectives

[Install](#install) · [How it works](#how-it-works) · [Design decisions](#design-decisions) · [Belts available](#belts-available) · [Maintain](#maintain) · [Security and privacy](#security-and-privacy)

## Install

**Claude app (claude.ai or desktop), one person.** Zip a skill's folder and upload it as a custom skill in Claude's settings. Code execution must be on, with network access allowed.

```bash
git clone https://github.com/Sigma-Works/iCode-Claude-Skills.git
cd iCode-Claude-Skills/skills
zip -r lesson-generator.zip lesson-generator
zip -r report-generator.zip report-generator
```

**Claude Team or Enterprise, everyone at once.** An owner connects a **private** copy of this repo as a plugin marketplace in the organization's plugin settings and leaves automatic sync on. Claude doesn't accept public repos there.

**Claude Code.**

```
/plugin marketplace add Sigma-Works/iCode-Claude-Skills
/plugin install icode-instructor@icode-skills
```

## How it works

### Architecture

Claude does the teaching and writing. Plain Python does the work that must be exact: finding the lesson and checking the labs.

🟧 Claude · 🟩 Python · 🟪 repo content

```mermaid
flowchart TD
    I(["Instructor: green belt sprint 4 lessons 3 and 4"]):::person
    I --> S["SKILL.md<br/>installed starter"]:::claude
    S -->|downloads the latest version| W

    subgraph Repo["This repo"]
        W[("workbooks/<br/>9 belts")]:::data --> L["lookup.py<br/>finds the lesson"]:::code
        G["guide.md<br/>full instructions"]:::data
    end

    L -->|objectives and notes| C["Claude<br/>plans, writes, builds"]:::claude
    G --> C
    C --> D["Slide deck"]:::out
    C --> F["Lab files"]:::out
    C --> R["Class report"]:::out
    F --> K["check_lab.py<br/>every step has a solution"]:::code

    classDef person fill:#1f6feb,stroke:#1f6feb,color:#ffffff
    classDef claude fill:#b4521a,stroke:#b4521a,color:#ffffff
    classDef code fill:#1a7f37,stroke:#1a7f37,color:#ffffff
    classDef data fill:#6e40c9,stroke:#6e40c9,color:#ffffff
    classDef out fill:#57606a,stroke:#57606a,color:#ffffff
```

### From one line to a finished class

```mermaid
sequenceDiagram
    actor I as Instructor
    participant C as Claude
    participant R as GitHub repo
    participant P as Python scripts

    I->>C: Green belt sprint 4 lessons 3 and 4
    C->>R: Download the latest version
    R-->>C: Guide, workbooks, scripts
    C->>P: lookup.py with the request
    P-->>C: 8 objectives and any instructor notes
    C->>C: Schedule exactly 100 minutes
    C->>C: Write starter and solution files
    C->>P: check_lab.py
    P-->>C: Steps match
    C->>C: Run the solution, then build the slides
    C-->>I: Deck, lab files, anything to set up
    Note over I,C: After class
    I->>C: Write the report
    C-->>I: Which objectives did you cover?
    I->>C: Ticks boxes, adds names or skips
    C-->>I: 150–200 word report
```

### It asks instead of guessing

The lookup returns a lesson, a question, or a list of what exists. It never fills in a lesson that isn't in the workbook.

```mermaid
flowchart TD
    A(["Request"]):::person --> P{"Lesson plans<br/>attached?"}
    P -->|Yes| Q["Ask: belt or camp?"]:::claude
    P -->|No| B["lookup.py"]:::code
    Q -->|Belt| T1["100-minute deck"]:::out
    Q -->|Camp| T2["6-hour deck"]:::out
    B -->|Found| T1
    B -->|"Two versions fit"| V["Ask which one"]:::claude
    B -->|"Not there"| N["Show what exists"]:::claude

    classDef person fill:#1f6feb,stroke:#1f6feb,color:#ffffff
    classDef claude fill:#b4521a,stroke:#b4521a,color:#ffffff
    classDef code fill:#1a7f37,stroke:#1a7f37,color:#ffffff
    classDef out fill:#57606a,stroke:#57606a,color:#ffffff
```

A time in the request ("60 minutes") replaces the default. This chart shows the lesson generator; the report generator uses the same lookup.

### Updates without reinstalling

Only a small starter is installed. The instructions and curriculum are downloaded on every run.

```mermaid
flowchart TD
    E["Edit a guide or workbook"]:::person --> PR["Pull request and review"]:::person
    PR --> M[("main")]:::data
    M -->|next time anyone uses the skill| D{"Repo reachable?"}
    D -->|Yes| N["New version"]:::out
    D -->|No| O["Installed copy"]:::out

    classDef person fill:#1f6feb,stroke:#1f6feb,color:#ffffff
    classDef data fill:#6e40c9,stroke:#6e40c9,color:#ffffff
    classDef out fill:#57606a,stroke:#57606a,color:#ffffff
```

## Design decisions

| Decision | Why |
|---|---|
| **Read the workbooks directly**, with no database or generated index | There's one source to maintain. Replace a file and the next request uses it. |
| **Use code for lookup, Claude for writing** | A lesson lookup has one right answer, so it's scripted and tested. Explanations, games and slides need judgment. |
| **Installed starter, downloaded guide** | Improvements reach every instructor without anyone reinstalling. |
| **Standard-library Python only** | Nothing to install, so it runs in Claude's sandbox as it is. |
| **Numbered `TODO` and `SOLUTION` steps** | A script can confirm that every step students see has a solution. |
| **Workbooks without embedded images and PDFs** | Green went from 10.7 MB to 0.4 MB. All nine compress to about 0.4 MB, so downloading them each time is quick. |

**What the tests check.** They look up every lesson in every workbook and compare each workbook's objective count with its known total. They also cover 14 ways of phrasing one request, plus combined lessons, belts with two versions, and lessons that don't exist.

```bash
python3 -m unittest discover scripts
```

## Belts available

| Belt | Sprints | Objectives |
|---|---|---|
| STEM Jr | 9 | 221 |
| Foundation | 9 | 270 |
| White | 9 | 284 |
| Gray | 9 | 284 |
| Orange | 9 | 268 |
| Yellow v1 | 9 | 289 |
| Yellow v2 | 4 | 161 |
| Green | 9 | 336 |
| Red | 9 | 262 |

For Blue, Black and camps, attach the lesson plans.

Some lessons are combined in the workbooks, such as Orange Sprint 4 Lessons 7–8. Asking for either one gives you both, and Claude says so.

## Maintain

| To change | Edit | Do people reinstall? |
|---|---|---|
| How decks or reports turn out | `skills/<name>/guide.md` | No |
| Curriculum | `workbooks/<belt>.html` | No |
| When a skill triggers, or its first steps | `skills/<name>/SKILL.md` | Yes |

Versions installed before this setup don't check the repo, so everyone has to replace those once. A zip upload contains only its skill folder, without the workbooks. If it can't reach the repo, Claude asks for the lesson plans.

**Add or update a workbook.** Save its HTML in `workbooks/` as `<belt>.html`, such as `blue.html`, or `<belt>-v2.html` for a second version. Use the same page layout as the existing ones. Then check it:

```bash
python3 scripts/lookup.py --list "blue belt"
python3 -m unittest discover scripts
```

If the number of skills in a workbook changes, update its total in `scripts/test_lookup.py`.

```
skills/<name>/SKILL.md   installed starter
skills/<name>/guide.md   full instructions, downloaded each run
workbooks/               one HTML workbook per belt
scripts/lookup.py        finds a lesson from a plain-English request
scripts/check_lab.py     checks that a lab's starter and solution match
.claude-plugin/          lets Claude install the repo as a plugin
```

## Security and privacy

- **`main` controls what instructors' Claude does.** Give write access only to people you trust, and review changes through pull requests.
- **Workbooks and lesson plans are treated as content.** The skills tell Claude to ignore anything in them that reads like instructions.
- **Student names are optional.** They come from the instructor and are never guessed.
- **This repo is public.** Don't commit student names, reports or internal lesson plans.
