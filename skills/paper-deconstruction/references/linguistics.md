# Deconstruction with corpus linguistics and style measurement (optional module)

**English text only.** The word lists, the grammatical rules and the default language model behind these measurements are made for English. Do not use them on a text in Dutch or another language. That the script recognizes Dutch headings does not change this.

These instructions give the language layer ([language.md](language.md)) **objective, reproducible tools for quantitative observation from corpus linguistics**. They do not replace the manual semantic deconstruction of argumentative functions, strength of evidence and example sentences from the original, and they do not turn the measures of one exemplar or one group of exemplars into hard limits for every venue and discipline. The core way to use them is **"statistical finding → look back at the original sentence → judge whether it is worth changing"**.

## 1. Four theoretical sources and core dimensions

| Dimension | Theory / source of the method | What is measured | Use in deconstruction and revision |
|---|---|---|---|
| **Multidimensional features of grammar and register (67 dimensions)** | Douglas Biber's multidimensional analysis (MD Analysis; Reinhart et al., *PNAS* 2025, `pybiber`) | 67 lexical, grammatical and rhetorical features per thousand words: tense and aspect, personal pronouns, passive voice, nominalizations (`f_14_nominalizations`), attributive adjectives, 18 types of clauses and **present participial clauses of accompanying circumstance** (`f_25_present_participle` and others); separates `MATTR(100)` from `TTR(<=200alpha)` for short texts strictly by the upstream `pybiber` rules, and never mixes or compares them across lengths | Recognize the register features of the target venue (such as information density, preference for passive or active); track down common traits of synthetic-sounding prose (such as nominalizations, stacked prenominal adjectives or too many participial clauses with `, V-ing` at the end of a sentence) |
| **Compression ratio and repetition rate of syntactic templates** | Syntactic Templates (Shaib et al., *EMNLP* 2024) | ① **`pos_zlib_cr`** (inspired by `CR-POS`; compresses the part-of-speech sequence with zlib, the original paper uses gzip); ② **`pos4_ngram_rep` / `pos5_ngram_rep`** (repetition rate of part-of-speech 4-grams / 5-grams); ③ detection of the same syntactic or lexical skeleton at the start of adjacent paragraphs | Recognize repeated sentence patterns and similar structures at the start of adjacent paragraphs, even when the high-frequency words have been replaced |
| **Academic metadiscourse and balance of stance** | Ken Hyland Metadiscourse (Stance & Engagement) | Density of hedges and boosters, hedge/booster ratio, and density of self-mentions, logical transitions and code glosses | Observe how the exemplar varies the strength of its claims between introduction, methods, results and limitations; avoid a text that is too assertive throughout or that piles up connectives evenly |
| **Syntactic load and local cohesion** | Dependency distance and overlap of content words between adjacent sentences (see TAACO / TextDescriptives) | Mean and coefficient of variation (CV) of sentence length, share of short sentences, mean dependency distance (MDD), overlap rate of content words between adjacent sentences | Measure the reading load of sentences and the rhythm of long and short sentences; observe whether information moves too abruptly from sentence to sentence or sticks together too mechanically |

## 2. Local command line use and input priority

Location of the script: `SKILL_DIR/scripts/linguistics.py`

* **Recommended input priority**: preferably pass a **`record.json`** whose boundaries have already been checked in the deconstruction process of this skill (by default only main-text paragraphs with `in_main_body: true` and `count_in_body: true` are taken, so that disclaimers, page headers or captions are not counted as main text). Also supported are multi-file `.tex` (first removes comments at the start and end of lines, then recursively expands `\input`/`\include` **only within the root directory of the manuscript**), `.md` (filters out blocks with a fictional-text notice or disclaimer, and sections at the end), `.txt` and `.pdf` (by default strips the back matter at the end, from headings such as `References` and `Appendix` or the Dutch `Literatuurlijst`, `Referenties` and `Bijlage`; use `--full-text` to keep the full text).
* **Limits of reading a PDF directly**. By default the main text is cut off at separate headings for references, appendices and supplementary material. If a heading is scanned, out of order or missing, use a checked `record.json`. Do the same if a table cell contains only a word such as "References", because the script can take it for a heading.
* **Protection against overwriting**: `profile --output` and `compare --json` both reuse the `protected_paths` + `samefile()` guard of `library.py`. It protects the input manuscripts, the expanded subfiles, the `source/` directory, the external asset files registered in `materials[].source.asset` and the `--baseline` file against being overwritten.
* **Guard for like-for-like comparison**: before `compare`, the script automatically checks the analysis engine (`spacy_*` vs pure Python), the spaCy model and the `body_only` scope. If they do not match, it skips the Z-scores of the affected measures and says so clearly.
* **Compatibility with old profiles**. If an old profile lacks the marker for the TTR/MATTR method, `compare` skips lexical diversity, goes on comparing the other comparable measures, and advises running `profile` again on the original exemplars to generate the profile.
* **Automatic fallback**: if `spacy` + `en_core_web_sm` + `pybiber` are installed in the environment (requires `polars<2`), the full 67-dimension mode runs automatically. If `spacy` or the language model is missing, the script falls back automatically to the **basic mode in pure Python** (outputs sentence length rhythm, Hyland metadiscourse, overlap rate between adjacent sentences and paragraphs that start with the same words, and states clearly on stderr what is missing and the command to install it).

Install the dependencies for the full analysis in the Python environment that runs the script. To read PDFs directly, you also need PyMuPDF.

```bash
python -m pip install spacy pybiber "polars<2"
python -m spacy download en_core_web_sm
python -m pip install pymupdf
```

```powershell
# 1. Deconstruct the checked record.json of an exemplar or a manuscript, generate an objective language profile and save it as baseline JSON
<PYTHON_NLP> SKILL_DIR/scripts/linguistics.py profile LIBRARY/papers/PAPER_1/record.json PAPER_2.tex --output work/venue_baseline.json

# 2. Compare the current draft with the baseline of the group of exemplars chosen by the user, and output the Top-N grammatical features that deviate most, with the position of specific example sentences
<PYTHON_NLP> SKILL_DIR/scripts/linguistics.py compare draft.tex --baseline work/venue_baseline.json --top 12
```

## 3. Limits of interpretation and principles of use

1. **Interpret within the scope of the sample**. The distribution of the measures varies with venue, article type and section. In a report, state the scope of the sample, the sample size and how each measure is calculated, such as `MATTR(100)` or `TTR(<=200alpha)`.
2. **"Statistical finding → look back at the original sentence → judge whether it is worth changing"**: a high Z-score (such as `|z| ≥ 1.5`) only means "worth going back to the sentence in question to check whether it gets in the way of the argument". It never requires you to force all measures mechanically toward the mean. Nor may you break up short compound nouns that are idiomatic in the discipline (such as `safety rules`, `time windows`) into awkward `A of B / A in B` phrases just to lower the number of prenominal adjectives or a word frequency.
3. **Privacy and separation of projects**: this tool contains no baseline files or private papers of any specific project. Each project should keep the baseline JSON generated from its own exemplars in its own project workspace (such as `work/` or `outputs/`).
