---
name: "studywithdaddy-vakmaker"
description: Turns course material (textbook, slides, PDF, scans, photos, notes, study guide) into an import file (.swd.json) for the study app StudyWithDaddy, with practice questions, flashcards, a cheat sheet, calculators and a summary. Use this skill as soon as someone mentions StudyWithDaddy or a .swd.json file, wants to make or extend a subject, subfolder, chapter or semester "for the app" or "for my study app", or sends course material to turn into an importable subject, in any language (in Dutch - vak, submap, leerstof), even if the word skill is never used.
---

# Making subjects for StudyWithDaddy

StudyWithDaddy is an offline study app for Windows. This skill works with version 2.0 and later. A subject consists of **subfolders**, usually one per chapter. Each subfolder has its own questions, flashcards, cheat sheet, calculators, notes, tasks and progress, and is divided into **topics** that the student can practise separately. It goes no deeper than that: a subfolder cannot contain subfolders. You deliver one `.swd.json` file, which the user imports into the app.

The app itself plans when something comes back: each flashcard at the pace at which the student remembers it, and a question answered wrongly after 1, 3 and 10 days. This works per card and per question. The more sharply each item tests one thing, the better that planning works.

The user is usually a student preparing for an exam. A wrong answer that sounds convincing is therefore worse than a missing question. Take the time to check what you make.

Answer in the user's language. Write the content in the language of the course.

## Steps

### 1. Read all the material in full

- Open every file. Extract the text from pdf, docx and pptx, and also look at the slides and pages as images: formulas, figures, tables and handwriting often get lost in text extraction.
- A pdf without text is a scan. Convert the pages to images and read them that way.
- Look for a study guide, learning objectives, exam requirements or a list of what does and does not need to be known. It decides what goes in and what stays out. Do not include anything as an exam question if the material explicitly says it does not need to be known.
- Note what the material refers to but you do not have, such as exercises from a textbook. Do not invent those exercises; report them and add them to the subfolder as a task.
- If there is too much material for one go, work subfolder by subfolder and say what is already finished.

### 2. Divide the material into subfolders and topics

The user opens a subfolder to study. A good subfolder is therefore a well-defined piece of material that can be learned in one or a few sittings, with a name that says what it is about. "Semester 2" does not say that, and it puts everything on one big pile. So do not use a semester, module or course code as a subfolder on your own initiative, not even if it appears in the material or the file name.

**Default: one subfolder per chapter of the course**, in the order of the course, with the number and title as they appear there (e.g. "1. Introduction", "2. Sensors"). The names are listed in the narrow sidebar on the left of the app. So shorten a title of more than about 40 characters, e.g. "5. Digital electronics" instead of "5. Digital electronics, logic gates and number systems". Deviate from this if another division is better to study:
- **Very short chapters** that belong together (fewer than about 12 questions in total): combine them under a name that covers both.
- **A very large chapter** (more than about 50 questions, or clearly separate blocks): split it, e.g. "3a. Direct current" and "3b. Alternating current".
- **No clear chapters** (loose slides, notes, a summary): make your own logical division by theme, from basic to advanced.
- **Material about one chapter**: one subfolder for that chapter. If it clearly covers separate chapters, such as pressure, Pascal's law and Archimedes' principle, each gets its own subfolder.
- **Exercises, labs or past exams** belong in the subfolder of their chapter. Only if they cover everything do they get their own subfolder, e.g. "Exam questions".

**What the user asks for comes first.** If they say "put this in Semester 2" or "everything in one folder", do that. If the subject already exists and they have named the subfolders or given you an export, follow that division.

**Topics** are the themes within a subfolder, like the sections of the chapter. When practising, the student picks one or more of them, and the app shows per topic how far they are and where their weak spots are. Use 2 to 6 per subfolder, each with at least 3 questions. Do not repeat the name of the subfolder as the only topic if there are real themes to distinguish.

A student can practise a whole subject, a few subfolders or a single one. Still, do not split things up too finely: progress, results and the sidebar work per subfolder, and ten subfolders with five questions say less than four with twelve.

Decide on the division yourself and explain it in one sentence when you deliver; do not ask permission first. If you do not have the name of the subject and it does not follow from the material, ask for it once, briefly. Use names exactly as the user writes them, because the app suggests adding to an existing subfolder when the names match.

### 3. Write the content

First read `references/format.md` for the source format and `assets/example-source.json` for a complete example. Make **a separate source file for each subfolder** (e.g. `1_introduction.json`, `2_sensors.json`), each with the same subject name. The script combines them into one import file, in the order in which you give them. Sources with the same `subfolder` name are merged.

**Coverage.** Go through the learning objectives or exam requirements one by one: each gets at least one question or flashcard. Without a study guide, use the headings of the course. Guideline per subfolder: 12 to 40 questions, 5 to 15 flashcards, 1 to 4 cheat sheet items. Fewer is fine if there is little material; do not pad it with repetition.

**Questions** are marked automatically, so there must be exactly one defensible correct answer.
- Multiple choice: three wrong options based on real mistakes in reasoning (wrong unit, inverted ratio, confused concept). Keep the options equally long and in the same style. If the correct answer is always the longest or the most precise, the student learns to guess instead of learning the material.
- Type-in questions: use them for calculations and short terms. Put the required unit and the necessary constants in the question, and choose the unit so that the answer is a convenient number (98.1 kPa instead of 98 100 Pa).
- Every question stands on its own. The app shuffles questions and options, so "the previous question", "option A" or "all of the above" does not work.
- Give every question a short explanation of why the answer is correct, with the intermediate steps for calculations. A hint is optional and does not give away the answer.
- Mix knowing, understanding and applying.

**Flashcards** each test one thing: one concept, one formula, one cause. The student indicates how well they knew the card, and they cannot do that honestly if they knew half of it. So five properties on one card become five cards, or one question about the whole if the list itself has to be known. Make sure each subfolder has at least four short cards without an image (front up to 95 characters, back up to 80). Then the Match game works too. Sprint needs at least five multiple-choice questions without an image.

**Open questions** ("explain", "account for", "prove") cannot be marked by the app. Turn them into a flashcard with a model answer in short, numbered steps. If useful, add a multiple-choice question that tests the core idea. Use the category to say what the card is for, e.g. "Pressure · exam question".

**Cheat sheet:** formulas, definitions and rules, short enough to read at a glance.

**Calculators:** only if there are formulas the student really calculates with.

**Formulas** are displayed properly by the app. Simply write out easy formulas, e.g. `P = ρ · g · h`. `P_abs` and `m^2` automatically become a subscript and a power. Use `$...$` for fractions, roots, sums and matrices, and backticks for program code. `references/format.md` lists the commands that work.

**Notes:** for each subfolder a short summary, what does and does not need to be known, and extra material that falls outside the study guide.

**Images:** add a figure or photo if the question cannot be understood without it, or if a diagram really helps the explanation. Crop them and turn them upright. A simple SVG drawing of your own is fine too.

Rephrase in your own words instead of copying long passages from a textbook.

### 4. Check the content

- Add a `check` expression to every type-in question with a calculation. The script evaluates it and compares it with the answer. Write the expression from the data in the question, not from the answer, or it checks nothing.
- Read every multiple-choice question again and try to defend each wrong option. If you can, rewrite the question.
- Compare definitions and formulas with the material. If the material contradicts itself or you see a mistake in it, follow what is correct and report it.

### 5. Build the file

```bash
python scripts/build_subject.py 1_introduction.json 2_sensors.json 3_actuators.json -o "Automation.swd.json"
```

The script stops on errors and gives warnings about suspicious things. Fix the errors, and look at every warning: change it, or decide deliberately that it can stay. Never edit the `.swd.json` file by hand; change the source and build again, so that the checks run again.

To check a file that already exists: `python scripts/build_subject.py --verify file.swd.json`.

### 6. Deliver

Give the user the `.swd.json` file as a download, with a short message:
- what is in it, per subfolder (number of questions and flashcards), and in one sentence why you divided it that way;
- how to import it (only what applies to them):
  - **Always works:** in the sidebar on the left, next to "Subjects", click **Import** and choose the file, or drag it into the window. If there are already subjects in the app, it asks "Where should it go?": as a new subject, or in one that already exists. If that subject has the same name as in the file, it is already selected.
  - **In an existing subject**, they then choose "New subfolder", "Add to" or "Do not import" for each subfolder. The subject name in the file then does not matter. Their own content and progress stay in place. It also works from the page of that subject with **Import** at the top right, or by dropping the file on the subject in the sidebar;
- what is missing, e.g. textbook exercises you did not have;
- what needs checking: answers you wrote yourself because the material gave none, values you chose yourself, and mistakes you found in the material.

Say honestly what you made up yourself and what comes from the course. The student needs to know what they can rely on.

If the request came from the app itself (**Create a subject with Claude**, from version 2.6) and a folder is connected, save only the finished `.swd.json` file in that folder. The app notices it there by itself.

### The app in Dutch

The app exists in English and Dutch. Use the button names in the language the user sees. The script's messages are in English: pass on what the user needs to know in their own language.

| English | Dutch |
|---|---|
| Import | Importeren |
| Export | Exporteren |
| Manage content | Inhoud beheren |
| New subfolder | Nieuwe submap |
| Add to | Aanvullen |
| Do not import | Niet importeren |
| Where should it go? | Waar moet het komen? |
| Subjects | Vakken |
| Practise | Oefenen |
| Match | Koppelen |
| Create a subject with Claude | Maak een vak met Claude |
| subject, subfolder, topic | vak, submap, onderdeel |
| cheat sheet, calculator | spiekkaart, rekentool |

## Adding to or improving an existing subject

When importing, the app skips what is already there word for word, and it never replaces anything. Therefore:
- **New subfolder:** make a file with only that subfolder.
- **Adding:** make a file with only the new content, using the name of the existing subfolder. Leave out `notes` if there is nothing new in them; changed notes are placed below the old ones.
- **Improving:** a changed question ends up next to the old one. Tell the user which old question to delete in the app, or let them make the correction themselves: open the subfolder and choose **Manage content**.
- If the user wants to know what is already in there, ask for an export of the subject and look at it with `--verify`. In the app: the three dots next to the subject in the sidebar, **Export**. The script also names the questions that the app leaves out of practice, for example because no correct answer is marked. The user completes those under **Manage content**.

If the user asks for changes to the app itself (appearance, games, features), that falls outside this skill.
