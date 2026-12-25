# Deconstructing structure: sections, paragraphs, length, and figures and tables

This layer produces the skeleton of the paper. It answers the question "which blocks make up the paper, how much space does each take, and how are the paragraphs, figures and tables distributed". First observe the structure, then move on to the analysis of the main text in [logic.md](logic.md). Record the structure that the original uses, whatever it is. Reviews, methods papers and short conference papers do not have to be forced into introduction, methods, results, discussion.

## 1. In the first pass, identify only headings and layout blocks

1. Read the heading levels of the full text, the table of contents and the page thumbnails. Identify only the headings, the subheadings and their scope. Ignore what the main text says about the research.
2. For each section, keep the original title, level, order and position. Opening text without a heading can be named "untitled opening part". State that the analyst added this name to mark the location.
3. Identify the blocks: main text, headings, figures, tables, captions, footnotes, references, headers and footers, and so on. Confirm the reading order. To count paragraph boundaries you can look at first and last lines and indentation. Do not explain paragraph functions in this pass.
4. Mark the separate abstract, main text, references, appendices and supplementary material. Record acknowledgments, contributions, statements and the like after the main text as separate parts. By default, do not include them in the main-text ratios.

Do not treat every line, every text box or every page of a PDF as a paragraph. Process two-column text in the actual reading order. Count a paragraph that continues across pages or columns only once. When the boundary at a list, before or after a formula, or at a nested heading cannot be determined, record the page and the reason for the uncertainty, then go back to the original page to check. Use "to be checked" for anything that cannot be confirmed. Do not enter an estimated number as an exact statistic.

## 2. Build a paragraph location table, then count

Assign ids within the paper to the original paragraphs of the main text, such as `s-intro-p01`, for locating them and linking assets. Save the main text and the locations that can be obtained: PDF page index, printed page number, section, paragraph number and, when needed, the column or the position of the layout block. Record the PDF page index and the printed page number separately, and leave them empty when they are missing.

The statistics table gives at least:

| Section | Subsection | Main-text paragraphs | Main-text characters/words | Share of the main text | Figures/tables and their position | Notes on boundaries |
|---|---|---:|---:|---:|---|---|
| Original title | Original subheading or none | Number after checking | Same counting rule | Calculated value or clearly marked estimate | Number, page index, adjacent paragraph | Checked / to be checked, with reason |

Report the two measures of length separately:

- **Content measure**: the number of characters/words in the main text of a part ÷ the total number of characters/words of the main text within the selected scope. State whether the abstract, headings, captions, data in tables, footnotes, reference list, appendices and supplementary material are counted. By default, the primary main-text ratio does not include these separate items. List their number or length separately.
- **Layout measure**: number of pages, columns, space taken by figures and tables, space taken by captions, and text density. When two sections share a page, do not assign the whole page to one of them. When it cannot be measured precisely, mark it as a visual estimate.

Report English and Dutch texts in words, and Chinese texts in characters with an explicit counting rule. For main text in mixed languages, use one stated method of counting and do not mix denominators. Add the rule used by the counting tool to the report. When the main analysis covers only some of the sections, call the denominator of the ratios "scope of this analysis". Do not write "full text".

When a parent section contains subsections, its total includes the main text directly under it and the main text of its subsections. In the summary table, avoid adding parent sections and subsections together again. Do not work back from the proportions in a diagram to paragraph, character or word counts. Keep ratios at a precision that suits the quality of the material, and add "approx." to manual estimates. Do not use the proportions in an example figure from the user as target values.

## 3. Map figures and tables to paragraphs

Record each figure, table, box and important diagram: original number, type, caption, source page, position in the layout, position of the first mention in the main text, main paragraphs that explain it, and related subfigures. Record the "position in the original PDF" and the "position of first use in the argument" separately. The two can be apart because of how the journal lays out its pages.

Draw three kinds of learnable content from the mapping:

- **Knowledge about ratios**: how much each part of this paper actually gets, and which content takes up most of the length.
- **Knowledge about paragraphs**: how each section is divided into subsections, the length and distribution of paragraphs, and whether there are long uninterrupted paragraphs or brief transition paragraphs.
- **Knowledge about figures and tables**: which text needs the support of a figure or table, whether the figure is cited first or the text comes first, how many explanatory paragraphs go with one figure or table, and how captions and main text divide the work.

In the first pass, report only the distribution you observe. Add explanations of "why it is arranged this way" after the logic analysis, and mark them as the analyst's explanation. Do not conclude directly from the distribution in one paper that "this journal requires it to be written this way".

## 4. Output the skeleton map

Use a text tree so that it can be copied. The section ratios and paragraph counts come from this count. The following is a **template to fill in, not the result of a real paper**:

```text
Paper: <title>; ratio denominator: <scope and counting rule>
├─ <original section heading> (<share of the main text>, <number> paragraphs)
│  ├─ <original subheading> (<number> paragraphs; <figure/table number or none>)
│  └─ <original subheading> (<number> paragraphs; <figure/table number or none>)
├─ <original section heading> (<share of the main text>, <number> paragraphs)
│  └─ <location range>; figures and text: <how they correspond>
└─ <original section heading> (<share of the main text>, <number> paragraphs)

Listed separately: abstract <length>; references <range>; supplementary material <analyzed or not>
To be checked: <specific page/paragraph and reason, or none>
```

After moving on to the logic layer, you can add "which paragraph carries which function" in a second version of the tree. The heading levels of the original and the counting rules in the first version and the statistics table do not change because of later explanations. When the user needs a visualization, you can add Mermaid. Keep the text tree as well.

## 5. Save to the library and check

Save sections and paragraphs in the unified record described in [library.md](library.md). Save structure examples as structure assets in `materials`: in `observed`, write the actual arrangement in this paper; in `reusable`, write which writing decisions it can be used for; in `conditions`, write the limits set by article type, form of research and submission target; and let `source` point to the location in the original or to the skeleton report.

Before delivery, check that: no heading levels were invented; paragraphs that continue across pages were not counted twice; the main-text denominator is clear; parent sections and subsections were not summed twice; every figure and table can be traced to its original page; estimates and items to be checked are not presented as exact values. Compare the shared patterns of several exemplars separately. Keep the actual record and the differences of each paper, and do not let a simple average replace a judgment about the article type.
