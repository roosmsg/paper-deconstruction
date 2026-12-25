---
name: paper-deconstruction
description: 'Deconstruct the main text of papers from the local Zotero library, by paper title, by collection or for the whole library, or find exemplars by venue, field, year and article type. Analyzes structure, logic between sentences and between paragraphs, language style and layout details. Supports explanation, saving assets to a library, comparing several papers and generating a standalone writing Skill. Use for requests such as "ontleed dit artikel", "ontleed de artikelen in deze Zotero-collectie", "zoek voorbeeldteksten voor dit tijdschrift", "maak een schrijfgids van deze voorbeelden", "deconstruct this paper", "find exemplars for this venue" or "turn these papers into a writing Skill". An ordinary content summary, a full-text translation or a manuscript review does not trigger this Skill on its own.'
---

# Paper deconstruction and writing asset library

Work from the user's research material and submission target to learn how exemplars organize and express research. The main workflow is: **select exemplars → obtain the full text and original layout → structure → logic → language → details → explain and save assets to the library → retrieve by writing need**.

## Entry points

- The user gives a topic, direction or submission target: select exemplars first, then deconstruct. The user gives a specific paper: confirm how well it matches the target and check the original directly.
- When the user asks you to read Zotero and deconstruct, follow [zotero.md](references/zotero.md) to process the specified paper, or the collection and its subcollections. When no scope is given, process the whole library. For each paper, first confirm the PDF of the main text and exclude separate supplementary material, then start the four-layer deconstruction.
- By default, do the complete four-layer deconstruction, explain it and save the assets to the local library. Explain in the language the user writes in, quote the exemplar in its own language. When the user specifies the scope of analysis, the language or the form of delivery, or wants an explanation without saving to the library, follow that choice.
- Take from the current request and the available material which venue and track, field and subfield, years, article type, main-text language and target sections matter to the user. Separate the filter conditions the user specified from preferences that can be adjusted. Ask about missing information only when it would change the selection or the guide, and keep checking the available material in the meantime.
- When an asset library already exists, search it for related records first, to avoid parsing the same paper again. Distinguish the preprint, the accepted manuscript and the formally published version of the same paper, and state which version you use.
- When the user wants to form their own writing method, wants guidance on drafting for a target venue, or wants to compare how a set of exemplars is written, follow [writing-guide.md](references/writing-guide.md) and bring the findings together in a guide that can be used directly for the current writing. After delivering the guide, you may ask once whether to create a standalone writing Skill. If the user has already chosen, follow that choice.
- When the user asks only for sentence patterns, table examples, a section plan or a search in the library, read only the relevant reference file, keep the sources, and do not add unrelated analysis.

## Reading by stage

| Stage | References needed | Actual output |
|---|---|---|
| Select and obtain exemplars | [selection.md](references/selection.md) | Candidate table, reasons for selection, full text and publication information |
| Deconstruct structure | [structure.md](references/structure.md) | Heading tree, paragraph counts, length ratios, distribution of figures and tables |
| Deconstruct logic | [logic.md](references/logic.md) | Function of each paragraph, omission loss, relations between paragraphs, links between key sentences and the argument line of the full text |
| Deconstruct language | [language.md](references/language.md), [linguistics.md](references/linguistics.md) (optional quantification) | Sentence patterns in four functional categories, language style, quantitative corpus-linguistic profile, evidence from the original and conditions of use |
| Deconstruct details | [details.md](references/details.md) | Original tables and figures, arrangement of figures and tables, citation embedding, layout observations |
| Explain, save to the library and support drafting | [library.md](references/library.md) | Explanation that can be read next to the original, record.json, searchable assets and notes on reuse |
| Custom writing guide and optional Skill | [writing-guide.md](references/writing-guide.md) | Scope of application, how to write each section, sources and conditions, and a standalone writing Skill if the user chooses to create one |

Carry out a complete deconstruction in the order above. In the first pass of the structure analysis, identify only headings, paragraph boundaries and layout blocks. Do not present the meaning of the main text or the function of paragraphs as structural findings at that point. Function labels can be added to the skeleton map once the logic layer is complete.

## Tools and handling of the original

1. For searching and downloading, prefer the literature tools currently available and official venue sources. When internet access is needed, follow the routing of the installed internet access Skill. Suitable existing capabilities include literature search, lawful full-text download, arXiv, MinerU and PDF tools. Judge them by the content they actually return. Do not assume that a tool is installed or that it can obtain every full text.
2. Official publisher HTML or structured XML can be used to obtain paragraphs and citations. For PDFs, prefer to reuse a parser that returns the complete main text, page numbers, structure and images. When the existing parsing result is sufficient, do not install several parsers side by side. Docling can add structure and the export of figures and tables. GROBID can add citation and paragraph structure when that is really needed.
3. Save both the readable main text and the original layout. Use Markdown/HTML for reading, and the original PDF, original pages and complete crops of figures and tables for layout observations. When only plain text is available, do not guess fonts, number of columns, decimal places or the position of figures and tables.
4. Read all main text within the scope of the task. Check page breaks, truncation notices, the end of the text and the position of the references, and go back for anything that was left out. Abstracts, search snippets and evidence blocks from question answering do not stand in for the full text. Read and count appendices and supplementary material separately, according to their purpose.
5. Check the extracted lines and blocks and turn them into logical paragraphs. Check in particular the reading order of two-column text, paragraphs that continue on the next page, lists, formulas and captions. Assign readable local ids to sections, paragraphs and assets, and save their location in the original. When there is no reliable page number or coordinate, leave it empty and use the section and a text location. Do not invent page numbers.
6. Save figures and tables directly from the original document as complete originals, with captions and table notes. Do not present a table redrawn with a generated image as the original, and do not replace the visual example of the original table with a CSV or a model description.

When something is missing, deliver the part that is complete and state what is missing. You can still save a partial record. Do not fill in original text, paragraph counts, statistics, figures or tables from model memory. Do not call a partial record a complete deconstruction.

## Rules for analysis and reuse

- Select papers by the conditions the user specifies. When no period is specified, prefer the last three years, and extend to five years when there are too few. Most Read/Most Cited is only a way to discover papers. Candidates must still be checked against the full text.
- For length ratios, state the main-text denominator, the exclusions and the counting unit (characters or words). Record observations from the original and the requirements for the target submission separately. Example ratios, paragraph counts, statistical symbols and sentences supplied by the user are not general requirements.
- Every main-text paragraph within the scope of analysis should have a main function and an omission loss. Supporting functions are allowed. A relation between paragraphs must explain how it moves the argument forward. Do not list labels only.
- Divide language assets into four categories: introducing, reporting findings, contrast and concession, and closing. You can subdivide them by use. Use short original passages with their source for explanation. For writing templates, abstract the functional structure anew. Do not copy distinctive wording from the original by changing only variables, coefficients or object names.
- Record the conditions of use for reusable elements. Wording about significance, prediction, causality, mechanisms and limitations can be used only where the user's evidence supports it.
- Distinguish observations from the original, inferences from the analysis and suggestions for reuse. Summarize the shared practices and the differences of several exemplars separately. Do not declare what one paper does to be a rule of the venue.
- When supporting drafting, first establish the user's own research question, results and claims, then search for structures, paragraph tasks, sentence patterns or examples of figures and tables. Deliver newly organized text and state which assets were used. Take facts and the basis for citations from the corresponding research material.

## Running locally

For the asset library directories, record fields and output, see [library.md](references/library.md). For the dependencies, input and indicators of the language profile for English texts, see [linguistics.md](references/linguistics.md). In the commands below, replace `SKILL_DIR` with the directory of this Skill, and `LIBRARY` with the asset library that the user specified for this task or that is in the project.

```text
python SKILL_DIR/scripts/library.py measure LIBRARY/papers/PAPER_ID/record.json --output LIBRARY/papers/PAPER_ID/measurements.json
python SKILL_DIR/scripts/library.py index LIBRARY --output LIBRARY/index.json
python SKILL_DIR/scripts/library.py search LIBRARY/index.json --query "research gap" --kind logic --venue-type conference
python SKILL_DIR/scripts/linguistics.py profile PAPER_1.pdf PAPER_2.tex --output work/corpus_profile.json
python SKILL_DIR/scripts/linguistics.py compare DRAFT.tex --baseline work/corpus_profile.json --top 12
```

The asset library script calculates its statistics from the paragraph records that have been checked. The index is an ordinary file and is searched by keyword and metadata. The language profile provides quantitative observations. Go back to the original to check them when you interpret the results.

## Delivery

A complete task delivers: the candidates and the reasons for selection, the four-layer deconstruction with the skeleton map and logic map, the key original figures and tables, an explanation aimed at writing, the location of the asset library and search examples. The user can compare the original with the explanation, and can trace the source and the conditions of use of every asset saved to the library.

Put intermediate files in work/ in the task workspace. Put results for the user in the directory they specified or in the project's outputs/. A long-term library stays in the location the user specified. When no location is specified for a new library, you can create it in outputs/paper-materials/ in the current project and state the location. Do not write to the user's home directory unless the user specified it. By default, save locally only and do not add any public sharing or publishing step.

## Role of the reference projects

The method of this Skill is based mainly on the user's four-layer workflow. [Docling](https://github.com/docling-project/docling) and [MinerU](https://github.com/opendatalab/MinerU) serve as ideas for parsing, [GROBID](https://github.com/grobidOrg/grobid) for citation structure, [PaperQA2](https://github.com/Future-House/paper-qa) for linking to sources, [venue-templates](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/venue-templates) for adapting to the submission target, and [PaperForge](https://github.com/FeijiangHan/PaperForge) for explaining arguments. They are not dependencies that must be installed. This Skill does not copy their complete workflows, and does not automatically introduce hashes, frozen contracts, baselines, gates or item-by-item manual approval.
