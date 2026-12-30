# iCode Claude Skills

Two Claude skills for iCode instructors. Name a belt, sprint and lesson, and Claude looks it up in the belt workbooks stored in this repo.

| Skill | Say this | Get this |
|---|---|---|
| [`lesson-generator`](skills/lesson-generator) | "Green belt sprint 4 lessons 3 and 4" | A 100-minute interactive slide deck, lab starter files, and solutions |
| [`report-generator`](skills/report-generator) | "Report for green belt sprint 4 lesson 3 and lesson 4" | Tick the objectives you covered, add names if you like, and get a 150–200 word report for management |

You can also attach lesson plans. The lesson generator then asks if they're for a belt (100 minutes) or a camp (6 hours).

## Belts available

STEM Jr, Foundation, White, Gray, Orange, Yellow v1 (Sprints 1–9), Yellow v2 (Sprints 1–4), Green and Red. For Blue, Black and camps, attach the lesson plans.

Some lessons are combined in the workbooks, such as Orange Sprint 4 Lessons 7–8. Asking for either one gives you both, and Claude says so.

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

## How updates reach people

Each `SKILL.md` is a short starter. Every time it runs, it downloads this repo and follows the current `guide.md` and workbooks, so a change merged to `main` applies the next time someone uses the skill.

Reinstall only when a `SKILL.md` itself changes, for example its description. Versions installed before this setup don't check the repo, so everyone has to replace those once. If the repo is private, the download fails and Claude uses the installed copy; in that case use the Team or Enterprise option.

Because instructors' Claude follows what is on `main`, only give write access to people you trust, and review changes through pull requests.

## Update a workbook

Save the workbook's HTML in `workbooks/` as `<belt>.html`, such as `blue.html`, or `<belt>-v2.html` for a second version. Use the same page layout as the existing ones. Then check it:

```bash
python3 scripts/lookup.py --list "blue belt"
python3 -m unittest discover scripts
```

If the number of skills in a workbook changes, update its total in `scripts/test_lookup.py`.

The Green and Red files leave out the images and PDF embedded in the published pages, which keeps downloads quick.

## What's here

```
skills/<name>/SKILL.md   starter: gets the repo, finds the lesson
skills/<name>/guide.md   the full instructions; edit this one
workbooks/               one HTML workbook per belt
scripts/lookup.py        finds a lesson from a plain-English request
scripts/check_lab.py     checks that a lab's starter and solution match
.claude-plugin/          lets Claude install the repo as a plugin
```

## Privacy

This repo is public. Don't commit student names, reports or internal lesson plans.
