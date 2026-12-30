# StudyWithDaddy

A study app for Windows that you fill with your own questions and flashcards. Every day it puts together what you should go over: the cards you are about to forget, the questions you got wrong, and new ones if you have an exam coming up.

<a href="https://kubje.github.io/StudyWithDaddy/"><img src="images/download.png" alt="Download for Windows" width="300"></a>

Free, for Windows 10 and 11, in English and Dutch.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/question-dark.jpg">
  <img src="images/question.jpg" alt="A maths question in the app. The wrong answer is red, the right one is green, and the explanation is below.">
</picture>

## What happens to your mistakes

A question you get wrong comes back after 1, 3 and 10 days. If you got it right by guessing, you can say so, and it comes back too. With flashcards you say how well you knew the card, and the app works out when you are likely to forget it.

Give a subject an exam date and its new questions are spread over the days you have left. You can also sit a mock exam: timed, marked out of 20, with no explanations until the end.

There is no account. Your subjects are on your own computer, and studying works without internet. The app only goes online to look for updates, or when you open a link yourself.

The [manual](https://kubje.github.io/StudyWithDaddy/manual.html) explains the rest, such as pasting a whole list of questions at once, cheat sheets, the study timer and sharing a subject with someone else.

## Installing

Go to the [download page](https://kubje.github.io/StudyWithDaddy/), or [download the file directly](https://github.com/Kubje/StudyWithDaddy/releases/download/v2.7.4/StudyWithDaddy-Setup-2.7.4.exe).

Windows may show a blue window saying it doesn't recognise the app. Choose **More info**, then **Run anyway**. You see that window because the app has no paid certificate.

From then on the app updates itself. You choose when it restarts.

## Creating a subject with Claude

Claude, the AI assistant by Anthropic, can turn your course material into a subject. You need your own Claude account and preferably the Claude app for Windows. It counts towards your usage limit there. StudyWithDaddy is not made by or affiliated with Anthropic.

Claude needs a plugin for this, which you add once:

1. In Claude, open **Plugins** in the sidebar.
2. Click **Add**, choose **Add marketplace** and fill in `Kubje/StudyWithDaddy`.
3. Click **StudyWithDaddy subject maker** in the list and add it.

If you don't see **Plugins**, open **Customize** first. If creating a subject doesn't work, check under **Settings**, **Capabilities** that **Code execution and file creation** is on. As a last resort, download [the ZIP file](https://github.com/Kubje/StudyWithDaddy/raw/main/skill/studywithdaddy-vakmaker.zip), don't unzip it, and choose **Upload plugin** in step 2.

Then click **Import** in StudyWithDaddy and choose **Create a subject with Claude**. Claude opens with your files and the instructions filled in, and you send them yourself. Once the subject is ready, StudyWithDaddy finds the file in your Downloads folder and asks whether you want to review it. You can also start in Claude yourself: type `/` in a chat and choose the plugin.

Claude can make mistakes, so check the questions against your course.

## Problems and ideas

In the app, go to Settings, Help, **Report a problem**, or open an [issue](https://github.com/Kubje/StudyWithDaddy/issues/new) here. Issues are public, so leave out personal details.

## Licence

You may use the app for free and pass on the installer unchanged. Selling it, distributing modified versions or releasing the app as your own work is not allowed. The full text is in [LICENSE.md](LICENSE.md).

The icons are from Lucide, the fonts are Atkinson Hyperlegible Next, Inter and Gabarito, the review schedule is FSRS, and updates run through electron-updater.
