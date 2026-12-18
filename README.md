# [Clue.](www.getyourclue.com) | MVP 
Product case study by Joanna Szaban · Founder & AI Product Lead

Clue. is an extension for Chromium-based browsers that summarises articles and helps readers decide what to verify. I defined the MVP, wrote requirements and acceptance criteria, coordinated external developers and led a pilot.

## The problem

When I’m researching a topic across multiple browser tabs, a summary helps me decide what is worth reading. But it doesn’t tell me whether the information is reliable, how it is framed, or whether its tone and perspective align with what I’m looking for.

I built Clue. to bridge that gap - combining information synthesis, source evaluation, and tone analysis within the browsing experience.

The goal is not to tell people what to believe, but to help them navigate information intentionally, make informed decisions, and remain in control of their digital experiences.

## Who it was for
he pilot involved people who regularly engage with online information for professional, academic, or personal purposes. It was designed to evaluate the full range of Clue.’s functionalities, including multi-level summaries, source credibility signals, tone classification, content discovery, and knowledge organization. The goal was to understand how these features support users in navigating, evaluating, and engaging with information more intentionally within their everyday browsing experience.

## What we built
The first release combined a browser extension and web dashboard with article summaries and source assessment. I managed the scope with the development team and used feature reviews and pilot feedback to prioritise changes. This document focuses on the article workflow, not every feature in the build.

## What changed after the pilot
The clearest product decision was to replace the user-facing credibility score with descriptive Source Signals. A numerical score is quick to read, but it does not explain what deserves further verification. Descriptive insights provide actionable context without presenting AI-generated assessments as definitive judgments.

I also introduced a secondary, illuminated dot that indicates when an article has already been analysed, making previous analyses immediately recognisable while browsing the original source.

Another improvement allows users to ask a specific question and check whether the article addresses it, helping them assess its relevance to their individual research needs.

We deliberately excluded political content and poetry from the analysis scope, recognising the limitations of applying a standard analytical framework to highly contextual, subjective, or interpretative content.

I also expanded the FAQ with practical use cases to help users understand how and when to use Clue. effectively in their everyday browsing experience.

I prioritised a feedback mechanism that allows users to report inaccurate analyses and removed the Concept Map from the sidebar redesign to simplify the user experience. Mobile sharing was moved into product discovery rather than included in the immediate redesign.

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
