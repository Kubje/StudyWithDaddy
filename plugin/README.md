# StudyWithDaddy subject maker

Give Claude your textbook, slides, scans or notes, and get back a subject for [StudyWithDaddy](https://kubje.github.io/StudyWithDaddy/), a free study app for Windows. The subject contains practice questions with explanations, flashcards, a cheat sheet, calculators and notes, divided into chapters and topics.

You need the StudyWithDaddy app to use the result. The app is free and has no account.

## Adding it to Claude

1. In the Claude app or on claude.ai, open **Plugins** in the sidebar. If you don't see it, open **Customize** first.
2. Click **Add**, choose **Add marketplace** and fill in `Kubje/StudyWithDaddy`.
3. Click **StudyWithDaddy subject maker** in the list and add it.

In Claude Code:

```
/plugin install studywithdaddy --marketplace Kubje/StudyWithDaddy
```

The skill needs **Code execution and file creation**, which is normally on. You can check it in the Claude settings, under **Capabilities**.

## How to use it

In StudyWithDaddy, click **Import** and choose **Create a subject with Claude**. Claude opens with the instructions filled in. You can also start in Claude yourself: add your files, type `/` to choose the plugin, or just ask:

- "Make a StudyWithDaddy subject from this PDF. My exam is mostly calculations."
- "Turn these slides into a StudyWithDaddy subject, with one subfolder per chapter."
- "Add chapter 4 to my StudyWithDaddy subject Physics."

Claude gives you a file that ends in `.swd.json`. Click **Import** in the app and choose that file. If you already have subjects, the app asks where the new one should go.

Claude can make mistakes, so check the questions against your course.

## What it does on your computer

The plugin contains one skill, with instructions, an example and a Python script, `build_subject.py`. Claude runs the script to check the questions, recalculate the answers and write the import file. The script only reads the files Claude gives it and writes that one file. It does not use the internet and installs nothing. Rotating or cropping a picture only works if the Python package Pillow is already there.

The plugin has no connectors and collects no data. Your course material goes to Claude, because you add it to the conversation yourself.

## Good to know

*Vakmaker*, in the name of the skill, is Dutch for "subject maker". The skill writes in the language of your course.

StudyWithDaddy is not made by or affiliated with Anthropic.

Questions or a problem? Open an [issue](https://github.com/Kubje/StudyWithDaddy/issues). Issues are public, so leave out personal details. The terms of use are in [LICENSE](LICENSE).
