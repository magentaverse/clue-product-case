# Clue. | MVP | [Discovery brief](www.getyourclue.com)
Product case study by Joanna Szaban · Founder & AI Product Lead

Clue. is a browser extension that summarises public articles and helps readers decide what to verify. I defined the MVP, wrote requirements and acceptance criteria, coordinated external developers and led a two-week beta.

## The problem
When I’m researching a topic across several tabs, a summary tells me whether an article is worth reading. It doesn’t tell me whether the evidence is worth relying on. I wanted Clue. to help with both steps without asking the reader to treat an AI output as a verdict.

## Who it was for
The beta was for people who read public material for work or study. For this case study, I focus on one task: a researcher opens an article, gets oriented and chooses one thing to verify before using it.

## What we built
The first release combined a browser extension and web dashboard with article summaries and source assessment. I managed the scope with the development team and used feature reviews and beta feedback to prioritise changes. This document focuses on the article workflow, not every feature in the build.

## What changed after the pilot
The clearest decision was to replace the user-facing credibility score with descriptive Source Signals. A number is fast to read, but it doesn’t tell someone what to check next. A short explanation gives the reader a next step without implying that one score settles the question. I also prioritised a way to flag an analysis that looks wrong and removed the concept map from the sidebar redesign. Mobile sharing went into discovery rather than becoming part of the immediate redesign.

## Requirements for the next iteration
As a reader, I want to understand why a source signal matters, so that I can decide what to check before using an article.

| Requirement | Acceptance check |
| --- | --- |
| Explain what to verify | The reader sees what needs checking and why. No overall credibility score is shown in this view. |
| Be clear about missing evidence | If an author or supporting source can’t be identified, say what couldn’t be found. Don’t imply the claim has been disproved. |
| Let readers flag an analysis | From the result, the reader can find a reporting action, describe the issue and see confirmation after submitting it. |
| Keep private pages outside the flow | The extension doesn’t offer article analysis on private surfaces such as email, banking or chats. |

## How I’d test the change
Give readers comparable public articles and ask each person to name a specific next verification step. Compare the time to a justified choice and check whether readers mistake a signal for a verdict. Time includes reviewing and correcting the AI output. These are proposed measures, not beta results.

## Repository guide
- [Discovery brief](discovery/brief.md): the reader’s task and what still needs testing.
- [MVP scope](mvp-scope.md): what shipped, what changed and what stayed open.
- [Beta notes](pilot-results.md): what the pilot informed and what it did not measure.
- [Decision log](decisions-log.md): the choices and what I’d verify next.
- [AI workflow](ai-workflow.md): how I work with AI tools and a reproducible example.

*Portfolio reconstruction based on my product work. It isn’t a copy of the development repository or a record of every requirement in the live product.*
