# Deconstructing logic: what each paragraph is responsible for and how it moves the argument forward

This layer traces how the paragraphs move the full text forward, and how the sentences within a paragraph complete one writing task together. After the structure statistics in [structure.md](structure.md) are complete, read paragraph by paragraph in the order of the original. Cover every paragraph within the scope of this analysis.

## 1. Build a function record paragraph by paragraph

After reading each paragraph, record the following before you read the next one:

| Item | What to write down clearly |
|---|---|
| Location | Original section, paragraph id, PDF page index and the printed page number if available |
| Main function | The most important contribution of this paragraph to the argument |
| Supporting functions | Other tasks that the same paragraph really carries out; leave empty if there are none |
| Omission loss | The specific information, connection or evidence that is missing when the paragraph is removed |
| Relation between paragraphs | The relation to the previous paragraph, the next paragraph or a paragraph further away, with the reason |
| Evidence | The data, figures, tables, formulas, literature or reasoning the author uses to support this paragraph |
| Observation and explanation | What the original states explicitly, and the explanation the analyst bases on it |
| Reusable | The paragraph task and the way of linking that the user can learn from, and the conditions of use |

Write the main function as an action, such as "narrow the debate to one testable question", "explain how the variable is measured" or "rule out one explanation with a controlled experiment". "Introduces the method", "is important" and "links what comes before and after" give only a category and do not state the specific task of the paragraph. Refine them further.

One paragraph can both review earlier work and point out a gap, or both report results and explain them. Allow a main function plus supporting functions, and do not redraw the paragraphs of the original to make the labels tidy. When a single original paragraph really contains several argumentative actions, explain their order within the paragraph and keep the same paragraph id.

## 2. Write the observation first, then judge function and loss

First summarize what the paragraph explicitly says, and what it cites or shows. Then judge its function in the full text. Distinguish three kinds of statements:

- "The author explicitly states/reports": supported directly by the original.
- "In the argument, this paragraph serves to …": an explanation of the function, derived from the context.
- "This arrangement can be reused for …": a suggestion for applying it in the user's writing.

Refer to evidence with paragraph ids, figure and table numbers, locations in the original and short fragments where needed. Do not retell the whole paragraph as if that were a function analysis. When a relation is ambiguous, write down what is uncertain. Do not make up the author's intention, the reason for an experiment or missing results.

The omission loss must be specific. Ask: "Is what goes missing background, a research gap, operational information, evidence, or the connection that leads from the previous conclusion to the next one?" If the content already appears in full elsewhere, state that the paragraph "mainly adds emphasis or examples, and the core argument is still present in paragraph …". If there really is repetition, record it as it is. This question serves to understand the division of work. It must not automatically become a revision comment that asks for the original text to be deleted.

## 3. Mark the relations between paragraphs

Follow the chain of paragraphs to find the actual relations, and connect across sections when needed:

| Common relation | What to explain |
|---|---|
| Progression / narrowing | The earlier paragraph raises a large question; how the later paragraph reduces the scope or adds a constraint |
| Argument / evidence | Which evidence in the later paragraph supports which claim in the earlier paragraph |
| Answer | Which result or explanation answers which earlier question |
| Comparison | On which point the paragraph makes a comparison with the previous paragraph, another method or existing research |
| Contrast / concession | What is conceded, and which judgment is then adjusted |
| Condition / dependency | Which condition this paragraph must establish first for the next claim |
| Emphasis / addition | Which information is added, and whether a new step in the argument is introduced |
| Closing / linking | How earlier judgments are brought together, or how the task of the next section is introduced |

The labels are a supporting vocabulary. You can add names of relations to fit the original. Let `relations` point to specific paragraph ids and add an explanation. Do not assume that every pair of adjacent paragraphs must be a progression. Paragraphs that are not adjacent may answer one question together, and there may be jumps. State the specific location.

Keep evidence and claims apart. For a results paragraph, record "what was reported" and "which test, figure or table it was reported with". For a discussion paragraph, record "how it is explained" and "which evidence supports the explanation". A mechanism that the author proposes as a hypothesis does not automatically become a verified mechanism. A correlation does not automatically become a causal conclusion.

## 4. Trace how sentences are linked

For the sections the user cares about, or the paragraphs that best explain the way of writing, number the sentences as they appear in the original, such as `sec-1-p03` sentences 2–4. When the user asks for a sentence-by-sentence analysis, cover the scope they specify. Note what information each sentence gives the reader, which sentence's concept, claim or open question it takes up, and what the next sentence moves forward. Relations can cross sentences and paragraphs. Distinguish explicit transitions from links that depend on meaning, and point out which term, reference, piece of evidence or comparison maintains the connection. When PDF line breaks, abbreviations or sentence boundaries are unclear, locate the passage with a short phrase that can be checked and mark what is uncertain.

Rewrite sentence chains worth reusing as steps of expression. For example: "state what is currently possible → point out under which condition it is not possible → explain why that condition matters for the task of this paper". This teaching example requires the user to verify the capabilities of earlier work and the conditions of the task. It cannot be used directly as a recognized gap in the field. Keep the original paragraph id and sentence number. When it needs to be searchable, save it under the existing `kind: logic` and record the sentence number in `source.location`. The index format does not need to change.

## 5. Bring it together in a logic line and a function tree

First keep the complete paragraph-by-paragraph table, then compress it into a logic line that readers can easily follow. Give at least the division of work between paragraphs within each section, and the relation "question → method → evidence → answer" for the full text. For papers without this form, rewrite it to fit how the paper is really organized.

The following is a **template to fill in, not the conclusion of an analysis of a real paper**:

```text
<original section heading>
├─ <paragraph id> [<main function>] <the specific information it provides>
│  Omission loss: <what goes missing>
├─ <paragraph id> [<main function; supporting functions if any>] <specific task>
│  Relation to the previous paragraph: <relation>, because <connection or dependency on content in the original>
└─ <paragraph id> [<main function>] <specific task>
   Relation to other paragraphs: answers <question> in <paragraph id>

Logic line within the section: <function A> → <reason for the connection> → <function B> → <function C>
Argument line of the full text: <research question and paragraph id> → <design response and paragraph id>
           → <key evidence and figure/table/paragraph id> → <conclusion and paragraph id>
```

In the explanation, describe "how each paragraph takes up the previous one, and what the reader already knows at this point". Do not just read out the labels. When you add function notes to the skeleton map, keep the original headings, the number of original paragraphs and the statistics.

## 6. Save to the library and check

Follow [library.md](library.md) to write the `main_function`, `supporting_functions`, `omission_loss`, `relations`, `evidence`, `interpretation`, `reuse` and `conditions` of each paragraph. Save paragraph tasks or logic chains with writing value separately as assets and link them to the original paragraph ids, so that you do not end up with abstract labels that have lost their source.

The observation of the structure is the `observed` of the asset. The paragraph arrangement passed on to the user is the `reusable`. The scope of use includes the article type, the research design, the corresponding section and the material needed to support the argument. Record in particular "which results must already exist for this paragraph task", so that it can be matched to the user's evidence during writing.

Check that: every main-text paragraph in this scope has a record; paragraphs with several functions keep all their actions; relations can be traced to specific paragraphs; the author's claims, the author's evidence and the analyst's explanation are kept apart; the specific experiments, data or conclusions of the exemplar are not treated as material the user already has.
