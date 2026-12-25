# Deconstructing language: build a library of reusable sentence patterns by function

This layer breaks expression down into writing functions and abstract sentence patterns. What can be reused is the way the expression is organized. The research facts, data, specific phrasing and distinctive wording in the paper still belong to the original; do not copy them with only the variables or nouns replaced.

## 1. Find expressions by four types of function

| Main category | Tasks it can be divided into | Common positions |
|---|---|---|
| Introducing | Give background, define a concept, present a research trend, summarize existing work, identify a gap, lead into the aim, move from one paragraph to the next | Introduction, the opening of each section and turning points |
| Reporting findings | Report a result, report an effect or coefficient, compare conditions, describe a trend, compare with existing research, propose an explanation of the mechanism | Results, discussion |
| Contrast and concession | State the scope, admit uncertainty, explain the conditions under which something holds, discuss limitations, deal with contrary evidence | Discussion, limitations, boundaries of the interpretation |
| Closing | Bring the findings together, answer the research question, state the contribution, propose implications within their scope, lead into future research | End of a section, conclusion |

Use the user's four categories as the main classification; the subdivision comes from what the paper really uses the expression for. If there is no suitable sentence pattern for a category, say that none was found. Do not fill up a category with "excerpts" that do not come from the original. For an expression with several functions, note the main function and the supporting functions.

## 2. Keep evidence from the original apart from the reusable template

Each record contains:

1. **Function and context**: which expressive task this sentence solves in which section, and what content is needed before and after it.
2. **Evidence in the original**: paragraph id, source page or position, and if necessary a short fragment that supports the judgment. Respect the quotation limits of the source and avoid long excerpts in bulk. A short fragment is evidence for the analysis, not a template to paste into the user's paper.
3. **Expressive moves**: write the order in plain language, such as "first give the conditions of the analysis, then report the effect, finally point to the evidence".
4. **Abstract template**: reorganize the expression and use replaceable placeholders. You may explain the function in the user's language and give the template in the language of the text being written, but never present your own translation as an excerpt from the original.
5. **Content to replace and conditions of use**: which content must be filled in from the user's own data, methods or literature, and which wording may only be used when specific conditions of evidence are met.

Keep the functional structure of the original sentence. Its word order, connectives or rhythm do not have to be kept. If the expression is highly distinctive, abstract it further into a "writing move" and do not give a complete sentence that is close to the original. "Replace only the object of study, the variables and the values" is not an acceptable way to transfer a sentence.

## 3. Bind conditions of evidence to the template

Sentence patterns that relate to statistics and research design need conditions most of all:

- "Significant" needs a corresponding test, a decision criterion and a real result. A template may not have significance, a coefficient or a direction filled in beforehand.
- "After controlling for" may only be used when the actual model or design dealt with the factors listed. The explanation must list the items actually adjusted for.
- "Predict" depends on the statistical meaning in the original study and in the user's study. It does not automatically refer to a prediction about the future.
- "Cause / improve / mechanism" needs evidence from the user that supports this strength. Correlational research can use wording for associations. An explanation of the mechanism may be only a hypothesis put forward by the authors.
- "Consistent with / different from previous work" requires a check of the conclusions and the conditions of comparison of that previous work. Inserting a related reference is not enough.
- "No difference / equivalent" cannot be derived from a non-significant result alone. Choose the expression according to the actual research design and test results.

Do not make a p value, a standard deviation, a number of decimals or a fixed reporting style mandatory in a general template. Observe how the exemplar really expresses it, then match that with the user's statistical output and the requirements of the target venue.

## 4. Sketch of the output

The following is a **demonstration with original templates, not a sentence from a paper and not a real result**:

```text
Asset: <asset id>
Main category: reporting findings
Specific function: report an estimate after stating the conditions of the model
Evidence in the original: <paper; paragraph id; page/position; short fragment if necessary>
Observation: <what the original sentence states first, what it reports next, how it connects to the figure or table>
Expressive moves: conditions of the analysis → estimate → position of the evidence
Rewritten template: Under <actual model/conditions of the analysis>, the estimate of
          <relation or effect> is <user's result> (see <user's figure/table>).
Material to fill in: the real conditions of the analysis, the estimate with the necessary information on uncertainty, the figure or table number.
Conditions of use: the user really carried out this analysis; the strength of the result and the terms fit the user's research design.
```

```text
Main category: contrast and concession
Specific function: limit the conclusion to the scope actually observed
Expressive moves: state the evidence obtained → explain the scope not yet answered → propose the verification needed
Rewritten template: Within <scope observed>, this study supports <user's own conclusion>.
          For <situations not yet covered>, <specific evidence or design> is still needed as a test.
Evidence in the original: <actual position in the source; if there is no source, note that this is an original writing template>
Conditions of use: the conclusion and the scope observed are real; the follow-up work corresponds to a question that is really unsolved.
```

On delivery, put the "short fragment from the original" and the "rewritten template" in separate columns or mark them clearly, so that the reader does not think that the template was copied from the original sentence.

## 5. Save to the library and support the writing

Save language assets to `materials` according to [library.md](library.md): `function` is the use, `observed` is the analysis of the expression in the original, `reusable` is the rewritten template or the expressive moves, `conditions` holds the conditions of use, and `source` holds the position in the original and the short fragment that may be kept. For an original template, note that it is based on a rewrite by the analyst. Do not invent a paper as its source.

When searching, find templates by section, function, research design and type of evidence, not by replacing the topic words in the original sentence. Before using a template for the user's paper, first match the user's material, then choose the template, rewrite the sentence, and check the facts and the strength of the conclusion. If the user has no results yet, keep the placeholders or ask for the real material. Do not generate "plausible" coefficients and findings.

Check for each template whether it still depends on distinctive wording from the original; whether it is clear which content can be replaced; whether it has a source; whether statistical and causal wording comes with conditions of use; and whether the archive mixes up excerpts from the original, translations, abstract moves and original rewrites.

## 6. Summarize the language style

Compare real samples by target language and section. Observe how the authors place claims and topic sentences, arrange known and new information, choose person and voice, control terms and sentence density, connect sentences, express how strong a conclusion is, and where they put citations and numbers. Choose positions in the original that show the differences, describe what they do for understanding, and then turn that into advice that can be carried out. For example: "In a paragraph that compares results, first name what is compared and the scope observed, then give the numbers that support the judgment", with a note on which actual data are needed. If the user has writing preferences of their own, record separately that these come from the user as author and not from an exemplar.

Label each of these separately: the habits of one author, the conventions of an article type or section, and the formal rules of the venue. Dutch and English texts can share argumentative moves; rewrite the exact wording in the target language. Where measuring is useful, state the scope observed and the way of counting, and do not turn the sentence length, paragraph length or frequency of connectives of an exemplar into hard targets for every manuscript. When you need objective figures on the grammatical features of an English exemplar, the repetition of its syntactic templates, its mix of academic metadiscourse, or the deviations of a draft, you can call `scripts/linguistics.py` according to [linguistics.md](linguistics.md) to help locate them. Then return to the example sentences in the original to judge.
