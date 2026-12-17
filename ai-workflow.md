# How I work with AI

I use tools such as Claude Code and Codex to get a first pass I can react to. I define the question and decide what changes. My engineering and QA background helps me check the output against requirements and test what the product actually does.

The examples below use made-up inputs to show how I'd split the work. They are not pilot transcripts or claims that a particular agent ran the beta.

| Task | What I ask AI to do | What I check myself |
| --- | --- | --- |
| Draft a requirement | Turn a short problem statement into a user story and acceptance criteria. | Does each criterion describe something observable? Did it add scope I didn't ask for? |
| Organise feedback | Group anonymised or synthetic notes and keep each suggestion tied to a source note. | Do the groups reflect the notes? Did the draft mistake a request for a common pattern or a confirmed decision? |
| Review edge cases | Suggest checks for a missing author, missing evidence or a private page. | What should the product actually do? Which cases can I reproduce? What should not be analysed at all? |

## Example: turn a concern into a testable requirement

**Input:** “The author isn't listed. I don’t want the extension to tell me the article is false.”

**Prompt:** “Write one user story and three observable acceptance checks. Distinguish missing information from contrary evidence. Don’t add a score, assume misconduct or invent a source.”

**What I'd review:** I'd reject wording such as “mark the source unreliable.” I’d accept a check that says “if the article has no visible author, state that the author couldn't be identified and suggest checking the publisher's page.” The user gets a next step without a verdict.
