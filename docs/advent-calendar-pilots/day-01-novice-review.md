# Day 01 — novice-reader review protocol

**Purpose:** determine whether the Zipf story is independently understandable, scientifically careful and useful to a reader who has not studied the topic. This is a pedagogical acceptance test, not a proofreading exercise.

**Target reader:** someone comfortable reading a short popular-science article but not already familiar with Zipf's law, rank-frequency plots or language-model training. Do not choose a specialist in statistical linguistics or NLP as the only test reader.

**Language coverage:** run at least one independent novice read-through in French and one in English before accepting both versions. The readers may be different people. A single-language test cannot establish that the other version is equally understandable. Optional Heaps and lexical-richness deep dives are separate destinations: opening them is not required to complete the core story.

**Time budget:** the revised story targets approximately 20 minutes of reading, based on a heuristic prose count; validate this estimate with independent timed novice reads. Measure reading time separately from the post-reading interview: questions and discussion are not part of the advertised reading duration. Record both durations rather than combining them.

## 1. Set up the test

- Ask the reader to open either the French or English page, whichever they naturally prefer.
- Do not explain Zipf's law, the graph, the formula, or the LLM connection beforehand.
- Ask them to read the story once, without coaching. They may use the page normally, including opening the solution disclosure.
- Record the language, reading start/end time, whether they opened the solution, and any points where they paused, reread, or expressed uncertainty.
- Stop the reading timer before asking questions; then record the interview duration separately.
- Do not correct misunderstandings during the read.

Use a simple observation log:

| Field | Observation |
|---|---|
| Reader profile (non-identifying) | |
| Language | |
| Start / end time | |
| Time spent reading (excluding questions) | |
| Time spent on post-reading questions | |
| Opened worked solution? | |
| Pauses or rereads | |
| Unfamiliar terms | |
| Confusing passages | |

## 2. Ask these questions after reading

Ask openly first. Do not show the expected answer until the reader has responded.

1. **Main idea:** In your own words, what does the story say about how often words occur?
2. **Building the ranking:** In the small count table in the story, why is “je” / “I” at rank 1, and what would make its rank change?
3. **Graphs:** What do the horizontal and vertical axes represent? What does a roughly straight line on log-log axes suggest, and what does it not prove? In the five-language comparison, are the curves raw observed frequencies or reconstructed model curves? What can that comparison show, and what can it not establish?
4. **Transfer calculation:** With \(C=12,000\) and \(\alpha=1\), what frequency does the model predict at rank 6? Can you explain the calculation? This rank is deliberately different from the article's challenge so the question still tests transfer if the reader opened the solution.
5. **Limits and sample size:** Name one reason not to treat the formula as an exact law for every word or every corpus. What does the 100,000-occurrence reference represent, and why is it not a universal minimum?
6. **LLM connection:** What is one cautious implication of unequal lexical frequencies for language-model training data? What cannot be concluded from the Zipf curve alone?
7. **Counting units:** Explain the difference between a lexical type, a lexical occurrence, a tokenizer token type and a tokenizer token occurrence. Give one case where the counts can coincide and one where they diverge. In the type-token ratio (TTR), what does *token* mean?
8. **Marginal vs conditional:** The story counts 13 occurrences of « je » in 217 lexical occurrences (French) or 13 occurrences of “I” in 196 lexical occurrences (English). What does this marginal frequency tell us? Why does it not tell us the probability of the form after a particular prefix?
9. **Corpus growth:** If we keep adding text, must the estimated Zipf exponent converge to 1? Explain the role of the corpus source, rank range and fitting method.
10. **Zipf vs Heaps:** What question does Zipf's law answer, and what different question does Heaps' law answer? Under which assumptions can their exponents be related, and why is that relation not universal?



Questions 8–10 are additional diagnostic prompts introduced with the 2026-11-30 revision. Record the reader's reasoning and misconceptions separately; do not silently add them to the original 12-point score until the scoring rubric is revised and piloted.

## 3. Score comprehension

Score each item from 0 to 2. Record the reader's own words and do not infer understanding from a yes/no response.

| Dimension | 0 — not understood | 1 — partial | 2 — clear |
|---|---|---|---|
| Main idea | Cannot describe the imbalance | Recognizes frequent vs rare words, but not the rank-frequency idea | Explains the unequal distribution and rank-frequency relation |
| Formula | Cannot interpret (r), (C), or (f(r)) | Understands some symbols but cannot use the relation | Correctly explains and applies the toy formula |
| Log-log plot | Misreads axes, treats the line as proof, or mistakes fitted curves for raw data | Understands axes or the approximate trend but not the provenance of the multilingual curves | Explains axes, identifies reconstructed model curves and states what they can and cannot show |
| Empirical limits | Treats Zipf as exact/universal or treats 100,000 as a guaranteed threshold | Mentions variation or sample size without explaining the limitation | Gives a relevant estimation caveat and explains why 100,000 is a study-specific reference, not a universal cutoff |
| LLM implication | Makes an unsupported performance claim | Recognizes rare forms are less represented | Gives a cautious training-data implication and states a limit |
| Counting units | Conflates forms, positions and token IDs | Distinguishes some levels but cannot explain the mapping | Distinguishes lexical/token types and occurrences, including coincidence and divergence |

Maximum: 12 points. Treat this as diagnostic evidence, not a statistically meaningful score. With one reader, do not generalize to the whole audience.

## 4. Acceptance criteria

The two language versions can be accepted after revision when each has been tested by at least one non-specialist reader. The evidence from one reader is a usability signal, not a population-level estimate.

- The reader can state the central idea without repeating the title or a sentence verbatim.
- The reader can interpret rank and frequency and solve a transfer calculation at a new rank, with at most a small clarification.
- The reader understands that a log-log straight line is evidence for an approximate relation over a range, not proof of a universal exact law.
- The reader distinguishes observed corpus frequencies from the reconstructed Zipf–Mandelbrot model curves and does not interpret 100,000 occurrences as a universal threshold.
- The reader can state one qualified implication for training data without claiming that lexical frequency alone determines model performance.
- The distinction between lexical occurrence and tokenizer token is not a source of persistent confusion.
- The observed reading time (excluding the interview) is reasonably close to the advertised duration, or the duration estimate is corrected.
- No critical ambiguity, mathematical error, inaccessible interaction or broken navigation remains.

A low score is not a reason to coach the reader until they pass. It is evidence to revise the explanation, figure, example or vocabulary and then test again.

## 5. Turn feedback into changes

For every issue, record:

| Observation (quote or behavior) | Likely cause | Proposed change | Location | Re-test needed? |
|---|---|---|---|---|
| | | | | |

Prioritize in this order:

1. Misunderstandings of the central concept or formula.
2. Incorrect interpretation of the figure or empirical caveats.
3. Unsupported inference about LLM training.
4. Terminology and sentence-level clarity.
5. Cosmetic preferences that do not affect comprehension.

After changing article content, rerun the FR/EN Quarto preview, link checks and relevant browser/accessibility checks. The FR/EN reading pages are already publicly available; publication is not editorial acceptance. Keep their status explicitly in-progress until the novice review and decision record are complete.

## 6. Decision record

Complete after the test:

- **Date:**
- **Language tested:**
- **Observed reading time (excluding interview):**
- **Interview duration:**
- **Comprehension summary:**
- **Critical misunderstandings:**
- **Changes required:**
- **Re-test result:**
- **Decision:** accepted / revise and retest
- **Approval:**

**Do not draft Day 02 until Day 01 has an explicit acceptance decision.**
