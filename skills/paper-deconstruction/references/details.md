# Deconstructing details: tables, figures, citations and fine layout choices

This layer observes the real presentation in the original PDF or the published web page, and uses examples that can be traced back to the original to explain how details help the reader. Use the parsed text to find things and the original layout to check them. Markdown alone cannot tell you whether decimals are aligned, how a two-column layout works or whether a table across pages is complete.

## 1. How tables are laid out

Record for each table: original number and title, levels of the header, variable names and units, grouping of rows and columns, how the data are shown, number of decimals, alignment, how missing values and zeros are shown, significance marks, statistical abbreviations, table notes, and the paragraph that first mentions it.

In the analysis, explain what each choice does. For example: does the header remove ambiguity about units, does the grouping make it easy to compare across conditions, do the table notes explain the scope of the model or sample. Observe how many decimals the exemplar really keeps, but do not automatically extend this to a rule for statistical reporting.

**Always keep the complete original table with its notes as the example**:

- Preferably keep the original page, a clear crop or the original table file offered by the source, together with its position in the source.
- The crop includes the table number, title, all headers and data, and the complete table notes, explanation of significance, explanation of abbreviations and source line.
- For a table across pages, keep all continuation pages, repeated headers and continuation marks, and combine them or show them side by side in the original order. Do not keep only the first page.
- When a table has been parsed into Markdown/HTML, keep the parsed table for searching and the original table as the basis for checking. Neither replaces the other.
- If pages are missing, the resolution is low or access is restricted, state what is missing and keep the position of the original that can be reached. Do not redraw a guessed "original table".

The tables are kept as private examples for the user's analysis, with their source and any license information available. For external reuse of original figures and tables, act according to the actual license of the source and the situation in which they are used.

## 2. How figures are used

Record for all figures and subfigures: original number, type, order of the subfigures, encoding (color, line type, symbols), axes and units, title and caption, position on the page, the paragraph in the main text that first mentions it, and the paragraph that mainly explains it. Record "where it is placed in the PDF" and "in which step of the argument it is first used" separately.

Look at this division of work: which claim the main text makes, which evidence the figure provides, which method and labels the caption explains; which information appears in the caption and not in the main text; whether a composite figure links different steps of the analysis. When an example is needed, save the complete figure with its caption. Put an enlarged subfigure after the complete figure; never replace the whole figure with a part of it.

For figure titles, observe the way of naming, such as by topic, by method or by conclusion. Whether this suits the user's paper depends on the target venue, the evidence in the figure and the task the user wants to express. Do not copy a research conclusion from the original as a new figure title.

## 3. How citations are embedded

For representative citations, record the position in the original and the short fragment needed, and observe:

- Whether the author or study is a grammatical part of the sentence, or whether the citation comes at the end of the sentence or clause.
- Numeric or author-year style, a single citation or a combined one, and the position of punctuation and citation.
- What the citation does: background evidence, credit to earlier work, source of a method, comparison of conclusions, presentation of a debate, or support for a specific claim.
- Which references support each of several claims in one sentence. A citation at the end of a sentence does not mean that the whole paragraph is covered.

When the content of a citation needs a deeper check, go back to that reference, and distinguish "the author of the exemplar cites it this way" from "the source really supports this claim". This layer records the strategy for embedding citations. Do not move the references of the exemplar into the user's paper as unverified evidence.

## 4. Fine choices in paragraphs and length

Keep observations of the original: whether headings are numbered, heading levels and naming, one or two columns, the approximate paragraph density per page or column, paragraph length, how equations connect to the main text, figures and tables that span columns, the number of characters or words and the structure of the abstract, and the length of figure captions and table notes. If page density can only be estimated by eye, mark it "approximately" and give the range of pages observed.

List the length of the abstract separately and state the counting rule, so that it is not mixed into the proportions of the main text. Observe the first page, the last page, pages filled with figures or tables and ordinary pages of main text separately. One page does not tell you the typical density of the whole paper.

Every recommendation must distinguish three kinds of basis:

| Basis | How to phrase it | How to use it |
|---|---|---|
| What the exemplar really shows | "This published version uses…" | Learn from how this paper organizes reading and presents things visually |
| Current official submission requirements | "On <date checked>, the target venue requires…" with the official source | Adapt to article type, submission stage, year/track |
| Advice of the analyst | "For the user's material, … could be considered" | Offer options based on the writing task |

The layout of the published version may be the work of the publisher. A published version in two columns does not mean that the submission must have two columns. Conference requirements can change with the year, track and submission stage, so check them against the official requirements of the target before using a recommendation. If they have not been checked, mark them as not checked and do not fill in rules from an exemplar.

## 5. Sketch of the output

The following is a **template to fill in, not an example taken from a paper**:

| Object | Position in the original / asset file | Arrangement observed | What it does | Reusable practice and conditions |
|---|---|---|---|---|
| Table <original number> | <page number; file with the complete table and its notes> | <header, precision, marks and notes> | <why it helps understanding> | <which data it suits; what must be checked> |
| Figure <original number> | <source page; complete figure and caption> | <figure type, subfigures, position on the page> | <how evidence is divided between it and the main text> | <which analysis of the user can borrow from it> |
| Citation sample | <section; paragraph id; short fragment needed> | <within or at the end of the sentence, and how citations are combined> | <the function of this citation> | <references the user must provide and verify> |
| Abstract/heading/columns | <position and way of measuring> | <value actually observed> | <what it does for the reader> | <observation of the published version / official requirement / advice> |

Embed previews of the original figures and tables that can be obtained in the report, with a link to the source or the position of the original. File paths and citation positions must lead back to an actual file or web page. If there is no asset file, say so explicitly.

## 6. Save to the library and check

Save these as detail assets according to [library.md](library.md). `observed` records actual features such as headers, the relation between figure and text or the embedding of citations, `reusable` records the presentation practice that can be learned, `conditions` records the data type, statistical requirements, article type and requirements of the target, `source.asset` points to the complete example, and `paragraph_ids` links to the paragraph of first mention or main explanation.

When the same figure or table is also a structure asset, both share the original asset file. Do not create versions with the same name and different content. The original table file, the parsed table and the explanation of the analysis each have a clear identity, so that a reconstruction is not mistaken for the original.

Before delivery, really open the original figures and tables and check that they are complete and readable. Confirm that no continuation of a table across pages is missing; that every relation between figure and text has a paragraph position; that the citation strategy has not replaced the verification of citations; that observations of the layout are not passed off as official rules; and that details that could not be obtained are named, together with what their absence affects.
