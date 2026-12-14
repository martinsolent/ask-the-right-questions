# Plan a UX survey

![Sticky Notes showing the survey planning board, with the guide panel open on the right](assets/interface.jpg)

A group activity for UX students. In threes or fours, students plan a survey about an app that people use, or have used. They write the introduction and consent question, fix some poor example questions, draft scaled and open questions, put them in order, check another group's work, and then build the survey in JISC Online Surveys.

The whole plan sits on one [Sticky Notes](https://github.com/martinsolent/sticky-notes) board. A guide panel on the right lists the eight stages in order, with ideas to try if a group gets stuck. The rules the students work to come from the handout *Best practices for creating survey questions*.

- [Open the task](https://martinsolent.github.io/survey-planning/)
- [About page and video walkthrough](https://martinsolent.github.io/survey-planning/about.html)
- [Sticky Notes](https://github.com/martinsolent/sticky-notes), the board the task is built on

## The stages

It takes about 90 minutes. The times are on the board and in the guide.

| Stage | Time | What the group produces |
| --- | --- | --- |
| 1. Aim and audience | 10 min | The app, what they want to find out, and who they will ask |
| 2. Consent and introduction | 10 min | A short introduction and one consent question |
| 3. Fix the questions | 15 min | Better versions of five poor questions |
| 4. Main questions | 20 min | Three or four closed questions each, on labelled scales |
| 5. Open questions | 10 min | Two or three open questions |
| 6. Order the survey | 10 min | Notes arranged page by page, with a screening question if needed |
| 7. Peer review and pilot | 15 min | Feedback on another group's survey, a revised survey, one pilot test |
| 8. Build it in JISC | After the session | The survey itself, plus a link to hand in |

## The six rules

The board shows these in a box at the top. They are the standard students check their questions against.

1. Write questions, not statements. Ask "How happy are you?" rather than "I am happy".
2. Label every answer option in words. Not numbers on their own, and not just the two ends of a scale.
3. One idea per question.
4. Keep the language positive and simple. No negative or reverse-worded questions.
5. Give at least five options on a scale.
6. Space the options evenly, and keep "Not applicable" apart from the main scale.

The board also lists some guidelines from the same handout: ask the important questions first, make sure each question applies to everyone, use several related questions as a scale, keep the layout the same throughout, and put sensitive questions last.

## What you need

- About 90 minutes, then some time after the session for building the survey
- Groups of three or four, with a laptop or computer each, or one between the group
- A JISC Online Surveys account for each group
- An app the students have used. You can let each group choose, or pick one for the whole class.

## Running the session

**Before**

1. Decide whether groups choose their own app or share one. A shared app makes peer review easier, because the other group already knows what the questions are about.
2. Put the link on your VLE, or download `index.html` from this repository and upload it as a file. Students open it in a browser.
3. Watch the [walkthrough video](https://martinsolent.github.io/survey-planning/about.html) yourself, and play it to the class if you like. It runs for just over three minutes.
4. Tell students to ask you to look at their survey before they send the link to anyone.

**During**

1. Start the groups on stage 1 and keep to the times on the board. Stages 3 and 4 are where most groups need help.
2. Walk round and ask groups to read you a question aloud. Most problems show up when it's said out loud.
3. If a group is stuck, point them to the Stuck box under their stage in the guide before you step in.
4. At stage 7, tell groups to swap boards. They use the teal notes to check the other group's survey against the six rules.

**After**

1. Each group builds its survey in JISC Online Surveys, one question per note.
2. They press Save my work and hand in the `my-work.html` file with the link to their survey.

## Answers for stage 3

Each of the five orange notes breaks at least one rule.

| Orange note | Rule it breaks | A better version |
| --- | --- | --- |
| The app is easy to use. Agree / Disagree | 1. A statement, not a question | How easy was the app to use? |
| How easy and fast was it to find your account settings? | 3. Two ideas in one question | Ask about ease and speed separately |
| Was the menu not hard to find? Yes / No | 4. Negative wording | How easy was the menu to find? |
| How easy was the app to use? 1 2 3 4 5, with only the two ends explained | 2. Not every option has a word | Put a word on all five options, from Very hard to Very easy |
| How was the app? Bad / Ok / Good | 5. Only three options, and a vague question | Ask about one thing, with at least five labelled options |

Students may find other problems too. The first note, for example, also has only two answer options.

## When students get stuck

The guide has a Stuck box under each stage, and a general list at the bottom. The ideas that come up most:

- **The aim is too big.** One app and one question about it is enough.
- **The consent text is too long or too thin.** It should cover who they are, how long it takes, that taking part is voluntary, what happens to the answers, and who to contact.
- **A question has "and" in it.** It is probably two questions.
- **The scale has numbers but no words.** Every option needs a label.
- **An open question isn't a question.** "Any comments?" doesn't count. Start with What, Which or How.
- **A personal question is near the start.** Age and gender go last, and only if the survey needs them.

## Saving and handing in

The board saves in the browser as students work. Clearing the browsing data removes it, and each browser keeps its own copy, so a board started on one computer won't appear on another. Save my work downloads the board as `my-work.html`, which opens in any browser and is the file to hand in. Start again puts the board back to how you set it up.

## Putting it online

To get the link above working, turn on GitHub Pages for this repository: Settings, then Pages, then choose the `main` branch and the root folder. The task opens from `index.html` and the about page from `about.html`.

## Changing the activity

The guide wording lives in `tools/guide.json`. The notes, boxes and sections are stored in `tools/starter-board.json`.

To change the guide wording only, edit `tools/guide.json`, then update `index.html` with Python 3:

```
python3 tools/add_guide.py index.html index.html
```

To change the board:

1. Open [Sticky Notes](https://martinsolent.github.io/sticky-notes/) and choose Import, then pick `tools/starter-board.json`.
2. Change the notes, text boxes and sections.
3. Press Save activity. This downloads `activity.html` without the guide panel.
4. Add the guide back, using Python 3:

   ```
   python3 tools/add_guide.py activity.html index.html
   ```

Replace `index.html` in the repository with the new file.

## What's in this repository

| File | What it is |
| --- | --- |
| `index.html` | The task, as students see it, with the guide panel |
| `about.html` | The about page, with the video and a stage by stage list of ideas for when students get stuck |
| `walkthrough.mp4`, `walkthrough.vtt` | The narrated video and its captions |
| `assets/` | Screenshots used on this page and the about page |
| `tools/` | The starter board, the guide wording and the script that adds the guide |

## Credits

The six rules and the extra guidelines come from the handout *Best practices for creating survey questions*, which cites Imperial College London (2018), [Best practice in questionnaire design](https://www.imperial.ac.uk/education-research/evaluation/tools-and-resources-for-evaluation/questionnaires/best-practice-in-questionnaire-design/).
