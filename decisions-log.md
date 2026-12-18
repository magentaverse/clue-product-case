
# Product Decision Log

This document captures key product decisions made during the development and iteration of Clue., reflecting user needs, product strategy, technical considerations, and responsible AI principles.

## 01 | Replace the credibility score with descriptive Source Signals

**Context.** A numerical score simplifies a complex information landscape but provides limited insight into the characteristics of an article and its underlying sources.

**Options.** Retain the numerical score with additional explanations or replace it with descriptive Source Signals.

**Decision.** Replace the user-facing score with contextual explanations.

**Rationale.** Descriptive signals provide greater transparency, highlight relevant characteristics, and support independent interpretation without reducing information to a single judgment.

**Follow-up.** Evaluate whether users understand the signals, their limitations, and their relevance to individual information needs.

## 02 | Simplify the sidebar by removing the Concept Map

**Context.** The sidebar needed to support information understanding, contextual awareness, and content relevance without introducing unnecessary cognitive load.

**Options.** Retain the Concept Map within the sidebar or simplify the interface around the primary browsing experience.

**Decision.** Remove the Concept Map from the sidebar redesign.

**Rationale.** Prioritise accessibility, clarity, and the discoverability of core functionalities. This is a scope and UX decision, not a conclusion that the Concept Map has no value.

**Follow-up.** Evaluate feature discoverability and navigation efficiency within the redesigned sidebar.

## 03 | Introduce a user feedback mechanism for AI-generated analyses

**Context.** Users need a straightforward way to communicate when an analysis appears inaccurate, incomplete, or inconsistent with the original content.

**Options.** Collect feedback through external channels or integrate reporting directly into the analysis workflow.

**Decision.** Prioritise an integrated reporting mechanism.

**Rationale.** Reduce feedback friction, support continuous improvement, and provide actionable insights for AI output evaluation.

**Follow-up.** Evaluate the reporting flow and define a structured process for reviewing and categorising submitted feedback.

## 04 | Keep mobile sharing in product discovery

**Context.** Mobile browsing represents an additional opportunity to support information discovery beyond the desktop browser environment.

**Options.** Develop a dedicated mobile experience or explore a lightweight article-sharing workflow.

**Decision.** Keep mobile sharing within product discovery rather than the immediate redesign scope.

**Rationale.** Validate the underlying user need before committing additional development resources.

**Follow-up.** Explore mobile browsing scenarios, sharing behaviour, and potential integration workflows.

## 05 | Introduce a visual indicator for previously analysed content

**Context.** Users navigating between browser tabs or revisiting articles need to recognise whether content has already been analysed.

**Options.** Display analysis status only after opening the sidebar or introduce a persistent visual indicator.

**Decision.** Introduce a secondary illuminated dot indicating that an article has already been analysed.

**Rationale.** Improve contextual awareness, reduce unnecessary repeated interactions, and maintain continuity within the original browsing environment.

**Follow-up.** Evaluate whether users understand the indicator intuitively and whether it reduces redundant analysis requests.

## 06 | Introduce question-based content relevance assessment

**Context.** A summary provides an overview of an article but does not necessarily establish whether it addresses a user's specific question or research objective.

**Options.** Rely on general summaries or introduce a question-based interaction.

**Decision.** Enable users to submit a specific question and check whether the article addresses it.

**Rationale.** Support intentional information discovery by connecting content analysis with individual research needs rather than relying solely on generic summaries.

**Follow-up.** Evaluate relevance assessment across different questions, article types, and levels of available information.

## 07 | Define boundaries for content analysis

**Context.** Different types of content require different analytical frameworks. Political content and poetry introduce contextual, interpretative, and methodological challenges.

**Options.** Apply a universal analytical framework or establish explicit boundaries for supported content.

**Decision.** Exclude political content and poetry from the current analysis scope.

**Rationale.** Avoid applying an analytical framework beyond its intended capabilities. Prioritise methodological consistency, responsible AI, and transparency about product limitations.

**Follow-up.** Evaluate content detection mechanisms and communicate unsupported content categories clearly to users.

## 08 | Expand the FAQ with practical use cases

**Context.** Understanding individual functionalities does not necessarily help users understand how to incorporate Clue. into their everyday browsing habits.

**Options.** Maintain a feature-oriented FAQ or complement it with practical usage scenarios.

**Decision.** Introduce scenario-based guidance within the FAQ.

**Rationale.** Help users discover relevant workflows, understand the product's capabilities, and develop realistic expectations of AI-assisted information analysis.

**Follow-up.** Evaluate whether scenario-based guidance improves onboarding, feature adoption, and user understanding.

---

## Decision-making principles

- User needs over feature accumulation.
- Context over classification.
- Clarity over unnecessary complexity.
- Validation before scaling.
- Transparency over artificial certainty.
- Human agency over automated judgment.
- Responsible AI throughout the product lifecycle.
