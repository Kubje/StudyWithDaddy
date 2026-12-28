# StudyWithDaddy

A study app for Windows. You put your study material in it, and the app remembers what you know, what went wrong and when something should come back. Everything works offline and stays on your own computer.

<a href="https://kubje.github.io/StudyWithDaddy/"><img src="images/download.png" alt="Download for Windows" width="300"></a>

Free, for Windows 10 and 11 (64-bit), in English and Dutch

![The Today screen](images/today.jpg)

## Contents

- [Installing](#installing)
- [Getting started](#getting-started)
- [What can you do with it?](#what-can-you-do-with-it)
- [Adding your own questions and cards](#adding-your-own-questions-and-cards)
- [Sharing and importing subjects](#sharing-and-importing-subjects)
- [Creating a subject with Claude](#creating-a-subject-with-claude)
- [Shortcuts](#shortcuts)
- [Your data](#your-data)
- [Frequently asked questions](#frequently-asked-questions)
- [Reporting something](#reporting-something)
- [Licence](#licence)

## Installing

1. Go to the [download page](https://kubje.github.io/StudyWithDaddy/) and click **Download for Windows**. Or [download the file directly](https://github.com/Kubje/StudyWithDaddy/releases/download/v2.6.2/StudyWithDaddy-Setup-2.6.2.exe).
2. Open it. Does Windows say it doesn't recognise the app? Choose **More info** and then **Run anyway**. You get that message because the app has no paid certificate.
3. Follow the steps. The app is then in your Start menu, and on your desktop too if you like.

You don't have to update the app yourself. It looks for new versions and downloads them in the background. You choose when it restarts.

## Getting started

The app starts out empty. The first time you open it, you get a short tour.

1. Create a **subject** with the plus on the left, or import a subject that someone gave you. Want to look around first? Open the example subject.
2. Divide the subject into **subfolders**, for example one per chapter.
3. Fill a subfolder with questions, flashcards, a cheat sheet, calculators and notes.
4. Enter the **date of your exam**. The app then spreads new questions over the days you have left.
5. Open **Today** every day and click **Start**.

## What can you do with it?

### Today

Every day the app sets out what you should review: cards you are about to forget, questions you got wrong and a portion of new material. Below that you see your tasks, your exams and the topics where you make the most mistakes.

### Practising

![A question with an explanation](images/question.jpg)

| Type | How it works |
|---|---|
| **Practise** | You see the explanation right after each answer. What you got wrong comes back later in the set. |
| **Exam** | Timed, with a score out of 20 and no explanations until the end. Negative marking or a higher pass mark is possible too. |
| **Flashcards** | You turn the card over and say how well you knew it. |
| **Match** | Find the pairs that belong together as fast as you can. |
| **Sprint** | As many true or false statements as possible in 90 seconds. |

Stopping halfway through a practice set or flashcards? Your set is saved and you can continue later.

### Flashcards at the right moment

![A flashcard](images/flashcard.jpg)

For each card, the app works out the best moment to see it again, using the FSRS review schedule. What you know well comes back less often. What you find difficult comes back sooner. In the settings you choose a relaxed, normal or thorough pace.

### Cheat sheet, calculators and notes

- **Cheat sheet:** all your formulas, rules and definitions on one page. You can print it, or test yourself with **Quiz me**.
- **Calculators:** make a small calculator with your own formula, for example U = R · I.
- **Notes:** write your summary with headings, lists and formulas.

### Study timer

Study in blocks, for example 50 minutes followed by a 10-minute break. The time counts towards your statistics, even if you stop early. The timer can stay on top of your other programs as a small window, which is handy when you are working in a PDF.

### Statistics

![Statistics](images/statistics.jpg)

See how much you studied, how far along you are in each subject, how your results are developing and which reviews are coming up.

### Games for your break

Blocks, Snake, Flappy, Pong, Blast, Barricade and Walls, with sound you can turn off and a list of high scores.

### Your own style

![The app in the light theme](images/appearance.jpg)

Choose light or dark, a set of colours, lines in the background, a moving background or your own photo. You also choose the accent colour, the glass effect, the text size and the shortcuts. A moving background asks more of your computer. That is why it stands still during a practice set or a game, and when you use another program.

## Adding your own questions and cards

Open a subfolder and click **Manage content**. You can enter everything one by one, with images if you like. Already have a list? Paste it all at once.

**Questions**, with an empty line between questions and a `*` after the correct answer:

```
Topic: Diodes
In which direction does a diode conduct current?
A) From anode to cathode *
B) From cathode to anode
C) In both directions
Explanation: A diode only lets current through in one direction.

What is 12 V divided by 4 Ω? => 3 A | 3A
```

**Flashcards**, one per line, with a semicolon between front and back. Copying and pasting from Excel or Quizlet works too.

```
aujourd'hui; today
la semaine; the week
```

You write formulas between dollar signs, such as `$x^2$` or `$\frac{a}{b}$`.

## Sharing and importing subjects

- **Sharing:** click the three dots next to a subject or subfolder and choose **Export**. You get a file ending in `.swd.json`. Your progress is not in it, your notes and tasks are.
- **Importing:** click **Import** on the left, or drag the file into the window. You can turn it into a new subject or add it to an existing one. Your own content and progress stay as they are.

Only share study material that you made yourself or are allowed to share.

## Creating a subject with Claude

Claude, the AI assistant by Anthropic, can turn your course material into a subject with questions, flashcards, a cheat sheet and calculators. StudyWithDaddy is not made by or affiliated with Anthropic.

**You need** version 2.6 or later of StudyWithDaddy, your own Claude account and, preferably, the Claude app for Windows. It counts towards your usage limit in Claude.

**Add the skill once.** A skill is a set of instructions that teaches Claude how to make a good subject for this app.

1. Download [studywithdaddy-vakmaker.zip](https://github.com/Kubje/StudyWithDaddy/raw/main/skill/studywithdaddy-vakmaker.zip). Don't unzip it.
2. In Claude, open **Settings**, **Capabilities** and turn on **Code execution and file creation**.
3. Click **Plugins** in the sidebar, then **Add** and **Upload plugin**, and choose the ZIP file. Do you see **Customize** instead of Plugins? Open it, go to **Skills**, click **+** and choose **Create skill**, **Upload a skill**.

*Vakmaker* is Dutch for "subject maker"; the skill itself is in English. Claude answers in your language and writes the questions in the language of your course. The ZIP file contains only instructions, an example and a script that builds and checks the subject. You can look inside the ZIP file before you add it. You may use it and pass it on for free, under the same terms as the app.

**Then, for every subject:**

1. In StudyWithDaddy, click **Import** and **Create a subject with Claude**, or drag a PDF into the window.
2. Choose where it should go and click **Open Claude**. Claude opens with your files and the instructions filled in. You send them yourself.
3. When the subject is ready, StudyWithDaddy notices the file and asks whether you want to review it.

Large courses work best one chapter at a time. Claude can make mistakes, so check the questions against your course material.

## Shortcuts

| Key | What it does |
|---|---|
| `Ctrl + K` | Search the whole app |
| `A` to `F` or `1` to `6` | Choose an answer |
| `Enter` | Check, or go to the next one |
| `Space` | Turn over a flashcard |
| `1` to `4` | Rate a flashcard |
| `T` | Set the timer |
| `P` | Start or pause the timer |
| `F11` | Full screen |

You find the full list in Settings, Shortcuts. You can change most of them there too.

## Your data

- Your subjects and progress are only on your own computer, in `%APPDATA%\StudyWithDaddy 2`. You don't need an account.
- The app only uses the internet to look for updates, or when you open a link or send a report yourself.
- If you create a subject with Claude, your files go to Claude under your own account. The app then checks your Downloads folder for the finished file, for a day at most. It never looks there otherwise.
- Every day you open the app, it saves a backup. The last fourteen are kept.
- Want to take your subjects to another computer? Make a backup in Settings, Data and restore it there.

## Frequently asked questions

**Which languages does the app come in?**
English and Dutch. You choose the language in Settings, Appearance. What you wrote yourself is not translated.

**Is the app free?**
Yes. You may also pass it on, as long as you don't change anything in it.

**Does it work on Mac, iPhone or Android?**
No, only on Windows for now.

**Do I lose anything when the app updates?**
No, your subjects and progress stay as they are.

**The app feels slow. What can I do?**
In Settings, Appearance, set the **Glass refraction** slider to 0 and turn on **Calm mode**.

**How do I remove the app?**
In Settings, App and updates. You choose whether your subjects and progress are removed too.

## Reporting something

Is something not working, or do you have an idea? In the app, click Settings, Help, **Report a problem**, or create a [new issue](https://github.com/Kubje/StudyWithDaddy/issues/new) here. Issues are public, so don't put any personal details in them.

## Licence

StudyWithDaddy is free to use, and you may pass on the installer unchanged. Selling it, distributing modified versions or releasing the app as your own work is not allowed. You find the full text in [LICENSE.md](LICENSE.md).

## Thanks to

Lucide (icons), Inter and Gabarito (fonts), FSRS (review schedule) and electron-updater (updates).
