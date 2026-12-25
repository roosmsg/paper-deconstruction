# Explanation, saving assets to the library and reuse in writing

## Directory and location

Keep using the library the user specified. If no location was given for a new library, you can use `outputs/paper-materials/` in the current project; tell the user so. The instructions and scripts of the skill stay in the skill directory and the paper material stays in the asset library; keep the two apart. Put intermediate processing and trials in `work/`. Do not treat test data as an exemplar the user has chosen.

```text
paper-materials/
  index.json
  selection.md
  papers/
    PAPER_ID/
      record.json
      analysis.md
      measurements.json
      source/
        paper.pdf
        body.md
        publication-page.html
        assets/
          table-1.png
          figure-1.png
```

Create only files that are really needed and have content. Do not create an empty PDF when there is no PDF. When there is only a PDF, do not claim to have obtained the official HTML. Keep the link to the source between the PDF, the main text, the original figures and tables and the analysis records. A crop should contain the complete content and the caption or table notes. For a table with continuation pages, you can save several images and link them to the same table number.

Preferably use the DOI or the official proceedings number as the identity of a paper, and use a readable, safe file name form of it as the directory name. If there is no identifier, use author, year and short title. When there is an existing record, first compare the natural identifier and the version, to avoid building the same entry twice. For different versions, explain how they relate to each other; do not silently overwrite the user's originals. Use readable local ids for sections, paragraphs and assets, such as `sec-1`, `sec-1-p01`, `lang-01`. Do not add a content hash.

`page` is always the physical page number in the source PDF, starting at 1. Record the printed page number of the paper separately in `printed_page` (number or string). If there is no reliable physical page number, use `null` and save the section, paragraph id or short text as the position. Do not use the sequence number of an HTML block as a PDF page number.

## Record format

One UTF-8 `record.json` per paper. The common fields are defined below. For unknown content, use `null`, an empty array or an explicit statement that it is missing; do not make anything up. String fields give actual content, and the `text` of a paragraph comes from the original that has been checked. `source.coverage` says how much of the full text was obtained; it does not say that the four-layer analysis has been completed.

| Object | Fields and meaning |
|---|---|
| `paper` | `id`, `title`, `authors` array, `year` integer, `venue`, `venue_type` (`journal`/`conference`/`preprint`/`thesis`; for a thesis, `venue` is the university or program), `article_type`, `directions` array, `doi`, `url`, `version`, `selection_reason` |
| `source` | `text_path` and `pdf_path` are paths relative to the directory of the record; `coverage` is `complete` or `partial`; the `notes` array explains how much was obtained, how the paragraphs were checked, what is excluded from the count, and anomalies |
| `sections` | Flat array of sections, with `id`, `title`, `parent_id` (`null` at the top level), the boolean `in_main_body` and the `paragraphs` array. Each paragraph is placed only in the section it directly belongs to and may not be repeated in the parent section |
| `paragraphs` | `id`, `text`, `page`, `printed_page`, `location`, `count_in_body`, `main_function`, `supporting_functions` array, `omission_loss`, `relations` array, `evidence`, `interpretation`, `reuse`, `conditions` array |
| `relations` | Each item contains `to` (id of the related paragraph), `type` (progression/comparison/answer/argument/contrast/emphasis/closing and so on) and `explanation`, which explains how exactly the paragraphs connect |
| `materials` | Array of assets that can each be searched independently; for the fields, see the next table |
| `venue_requirements` | `checked_on`, the official `url`, `notes` array. If this has not been checked, keep empty values and say so; do not pass off the published style as the current rules |

Set `count_in_body: true` for paragraphs within the scope of the logic analysis. Save captions, table notes, references, the abstract and the like as separate sections outside the main text, or do not mix them into the paragraphs of the main text. State in `source.notes` whether certain equations, lists and algorithms in the main text are counted, and treat them consistently. `in_main_body` controls whether the direct paragraphs of a section enter the main-text denominator. Excluding a parent section does not automatically change its subsections, so set this for every section. Count the abstract, appendices and other sections outside the main text separately when needed.

Structure of each asset:

| Field | Explanation |
|---|---|
| `id` | Readable id that is unique within the current paper |
| `kind` | `structure`, `logic`, `language`, `figure`, `table`, `citation`, `layout` |
| `function` | Label for the writing function, such as "introducing/identifying a gap", "results/comparing with a baseline", "table/main result" |
| `section_id`, `paragraph_ids` | The related section and list of paragraphs in the original; `section_id` can be empty if there is no related section |
| `observed` | The arrangement or expression actually observed in the exemplar |
| `reusable` | The reusable structure, task, abstract sentence pattern or way of presenting; not content copied from the original |
| `conditions` | The study type, evidence, data, article type or other conditions needed for use |
| `basis` | `observed` or `inferred`. Keep what was observed in the original apart from what the analysis infers; advice for reuse goes in `reusable` |
| `source` | `page`, `location`, `asset`, `url`, `excerpt`; you can add `figure_number`, `printed_page` or a reliable bbox. `asset` is the path of the original figure or table relative to the directory of the record; `excerpt` keeps only the short fragment needed to locate or explain |

The following only illustrates the shape of the fields of a logic asset and is not the deconstruction of a real paper. When you write to the library, replace it with the specific record checked this time:

```json
{
  "id": "logic-03",
  "kind": "logic",
  "function": "introduction/identifying a gap",
  "section_id": "sec-1",
  "paragraph_ids": ["sec-1-p03"],
  "observed": "This paragraph follows on from the preceding comparison, points out the question that earlier methods have not yet answered, and then presents the task of this paper.",
  "reusable": "First pin down the specific problem that earlier work left unsolved, then explain how this paper responds to it; do not rely on a general remark that research is lacking.",
  "conditions": ["The user's material can support the judgment that this problem has not yet been solved"],
  "basis": "inferred",
  "source": {"page": null, "location": "Introduction, paragraph 3", "asset": null, "url": null, "excerpt": null}
}
```

After writing the record, check whether the paragraphs, relations and figure and table numbers lead back to the source text, and state the scope of anything missing or uncertain. Statistics cannot replace a visual check of figures and tables or of citation positions. Use ordinary checks on primary keys, types and references. Do not add a frozen contract or an extra approval process.

## Script for measuring length

`scripts/library.py` uses the Python standard library and needs no extra packages. It reads logical paragraphs that have already been checked. It does not parse PDFs automatically and does not infer the function of a paragraph.

```text
python SKILL_DIR/scripts/library.py measure LIBRARY/papers/PAPER_ID/record.json --output LIBRARY/papers/PAPER_ID/measurements.json
```

By default it writes no file and sends the JSON to stdout. `--output` specifies the result file; the original record is not changed. The statistics contain the direct paragraphs and the totals of the subtree. Do not add parent and child together, because that counts twice: the main-text denominator takes only paragraphs with `count_in_body: true` in sections with `in_main_body: true`, each paragraph once.

The unit of measurement is a mix of words in Latin script, single Chinese characters and number tokens. For an article in English or Dutch it approximates the number of words; for Chinese it is mainly the number of characters. The script states how it counts. Do not claim that this is the official word count method of a venue. Mathematical symbols, headings and the visual area of figures and tables are not part of this measure. Observe the area on the original layout separately. An empty main text does not produce false proportions.

The output reports the measurement of the main text, the number of paragraphs/units/proportion of each section (direct and subtree), the excluded items, the paragraphs without a function or omission loss, and errors and warnings. `source.coverage: partial` must stay visible as a limitation. Do not claim that the full text was read because proportions can be calculated. Where necessary, also note uncertain boundaries across pages and why the proportions may change.

## Build the index and search

```text
python SKILL_DIR/scripts/library.py index LIBRARY --output LIBRARY/index.json
python SKILL_DIR/scripts/library.py search LIBRARY/index.json --query "research gap" --kind logic
python SKILL_DIR/scripts/library.py search LIBRARY/index.json --function "reporting findings" --venue-type journal --year-from 2024
python SKILL_DIR/scripts/library.py search LIBRARY/index.json --kind table --direction "NLP" --venue "ACL"
```

The year in the example is only a command argument, not a default time window. Resolve paths from the actual directory and quote them correctly. The script scans only `papers/*/record.json`. The index is divided into `papers` and `materials`; it keeps the bibliographic information, function, conditions, source and record path, and does not copy the whole main text into the index. Rebuild the index after adding or changing a record.

Broken records, duplicate identities or missing asset files must be made visible to the user and the agent through `errors`/`warnings` in the output, not silently hidden. An index that can be read may still be a partial result. First look at the status and the limitations, then interpret the hits.

`search` does a case-insensitive keyword search in the assets and the information of the related papers. Several conditions are combined as an intersection. It supports `--query`, `--function`, `--section`, `--venue-type`, `--venue`, `--year-from`, `--year-to`, `--direction`, `--kind` and `--limit`. It returns the assets and a summary of the related papers; follow the record path to see the original. If there are no hits, say that there is no match. You can suggest loosening the conditions or adding exemplars, but do not invent assets in the library. Keyword search is not semantic vector search.

## Explanation aimed at writing

Explain in the order structure → logic → language → details, around what is reusable:

1. First show the skeleton map and the way of counting. Explain where the authors spend most of the length and how figures and tables work together with the text.
2. Follow the line of paragraph functions and explain "what this paragraph is responsible for, what is missing if it is deleted, how it connects to the paragraphs before and after it". Then show the argument line of the whole text: problem → method → evidence → interpretation.
3. Show the four types of sentence patterns, and explain for each the expressive task, the abstract structure and the conditions of use. When the original is needed, give a short fragment and its position. Do not present the findings of an exemplar as the user's findings.
4. Use the original tables and figures to explain precision, notes, captions and the link with the main text. For citations and layout, state the basis of the observation and the current official requirements.
5. Point out to the user which arrangements are most useful for this study, and which parts need adjusting because the research design, data or type of submission differs. With several papers, first deconstruct each one clearly on its own, then compare the common practices and the differences.

In the explanation, refer to asset ids and positions in the original, so that the reader can read the original next to the explanation. The full report keeps the paragraph-by-paragraph detail. In the conversation you can show the main points first, but do not claim that a summary of the main points means that all paragraphs have been analyzed.

## Later support in writing

First determine from the user's material the research question, the results and the task of the current paragraph. Then search for assets by submission target, direction, section and function. Choose elements whose conditions match, rearrange the argument and write new text. The object of study, method, values and citations in a sentence pattern must come from the user's evidence or from verified sources. Causal wording, prediction, significance and explanations of mechanisms must fit the research design.

Record which assets were used and how they were adjusted, so that the user can check them. Explain what was borrowed in structure and expression separately from the sources of factual evidence. If one search is not enough, you can add exemplars, but do not let old assets override more accurate new results of the user or new submission requirements.

Optionally, you can connect Zotero to save papers, notes and annotations, or add semantic search; the first version of the file library works without this. When connecting to an external service, follow the actual authorization and tool behavior of that service. Do not synchronize, make public or publish local assets by default.
