# Writing the report

## Question 1: what did you cover?

Show the lesson's objectives, labs included, as checkboxes the instructor can tick.

- Use the tool that shows clickable multiple-choice questions, with multi-select on. These tools usually take up to 4 options per question and 4 questions at once, so give each lesson its own question and split a lesson with more than 4 objectives into parts ("Hour 3, part 1"). Send them all in one go. Don't leave an objective out to make it fit.
- With no such tool, print a numbered list and ask for the numbers, or "all".

Keep each label short and recognizable: "Calculate mean, median and mode in Python".

Skip this question if the instructor already said what they covered, for example "we did everything except the lab".

If nothing is ticked, ask what the class did instead. Don't write a report about nothing.

## Question 2: who was there?

Then ask for the students' names, separated by commas. Say that it's optional. With a clickable tool, offer "Skip names" and let them type the names. Skip this question if they already gave names.

Never guess names or reuse them from another class.

## The report

```
<MM/DD/YYYY>
<Belt> Sprint <#> Lesson(s) <#s>
<names, separated by commas>

<150–200 words>
```

- **Date**: today, unless they say otherwise.
- **Line 2**: "Green Belt Sprint 4 Lessons 3 & 4". Always write "Lesson", even where the workbook says "Hour". For a camp, use the camp name and day.
- **Names**: as typed. If they skipped it, leave the line out.
- Plain text, ready to paste. One or two paragraphs, with no headings or bullets.

**Who reads it:** management. They want to know what students learned today. It isn't a message to parents.

**What goes in:** only what was ticked, plus anything the instructor told you. Explain what each topic is and what students did with it, so that someone who doesn't code can follow. Combine related objectives instead of listing them one by one.

**What stays out:**

- Anything not ticked. Don't mention that it was skipped.
- What's coming next class
- Suggestions for parents, such as "ask your child to show you..."
- Claims you can't know: how well it went, who did best, how excited everyone was
- Student names in the paragraph, the points system, or behavior

**How it should sound:** like an instructor writing a quick, clear note to their manager.

- Start plainly: "Today, our students worked on..." Not "Today, our Green Belt coders..."
- Use everyday words and ordinary sentences of different lengths.
- Say what happened: "They wrote a program that finds the average of a list." Not "They were empowered to unlock the power of data."
- No hype ("dove into", "embarked on", "mastered", "exciting journey"), no exclamation marks, and no summing-up sentence at the end.

Example, with everything ticked:

```
12/30/2026
Green Belt Sprint 4 Lessons 3 & 4
Aisha, Ben, Carlos

Today, our students worked on basic statistics and how to calculate them in Python. We started with the three common ways to describe a typical value: the mean, the median and the mode. They compared what each one tells you and talked about when the average can be misleading, like when one very high income pulls up the average for a whole street. They then wrote their own code to work out all three from a list of numbers, and ran it on real US birth records from 1969 to 2012.

In the second half, we looked at how spread out a set of numbers is. Students learned about range, variance and standard deviation, which show whether values sit close together or far apart. We also covered correlation, which is a way to check if two things tend to change together. To finish, they wrote each of these calculations from scratch instead of using a ready-made library, so they could see what the math does at every step.
```

## Length

**150 to 200 words, counting only the report text.** Aim for about 175. Count with a tool every time, then edit and count again until it fits:

```bash
wc -w < report.txt
```

If only one or two objectives were ticked, reach 150 by explaining them more fully, not by adding things that weren't ticked.

Reply with just the report, so that it's easy to copy. Fix anything they want changed, and count again.
