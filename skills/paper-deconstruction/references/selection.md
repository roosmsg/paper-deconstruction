# Selecting exemplars by submission target

## Establish the selection conditions

Take from the current request, the available research material and the existing library: the research question and subfield, the venue and track, the year or period of formal publication, the article type, the method and form of evidence, the writing language, and the sections the user wants to learn from. Describe the scope of this selection in one or two sentences, and separate the conditions that must be met from the preferences used for ranking. Do not ask again for information you already have.

When the user has specified a paper, do not insist on finding more. First check the publication channel, date, version and direction, and explain which parts are suitable to learn from. When the user has no clear target yet, you can list candidates and the basis for selection, but do not decide for the user where to submit. When missing information would materially change the choice of exemplars, ask a short question and keep checking the available material.

## Order of selection

1. **Match the publication type.** For a planned journal submission, look for journal articles. For a planned conference submission, look for formal conference papers. For a thesis, look for completed theses from the same program or degree level. Then match the article type, the conference track, long or short paper, and the type of research, such as empirical, theoretical, methodological or review. Preprints and author manuscripts can be used to support understanding, but state their formal publication information. Do not treat a preprint that has not been formally published as a layout exemplar for the target venue.
2. **Give priority to the year or period the user specified.** When none is specified, look back three years from the date of the task, and extend to five years when there are too few. Use dates in the same sense as the conference edition or publication year the user specified. When only the year is known, state the precision of the date, and do not present a borderline paper as if its date had been verified to the day. Record the difference between the formal publication date and the online-first date. If an older paper is worth learning from, list the reason separately.
3. **Match the research direction and the form of evidence.** Do not search only for the same term. Compare the research question, object, method, design of the experiment or survey, form of the data and presentation of the results. A paper on a similar topic but with a different type of research can still serve as a partial reference. State the scope.
4. **Prefer clear and well-formed exemplars at the target level.** Judge "above average" by the full text: a clear structure, a clear division of work between paragraphs, a coherent argument, and figures and tables that are easy to read. Do not let impact factor, reputation, citation counts or downloads alone replace these judgments, and do not automatically steer every task toward top venues.
5. **Confirm that the full text is available.** Metadata and abstracts are suitable for discovering candidates. For the final selection, check the quality of the full text and how much can be learned from it. A candidate whose full text cannot be obtained can stay in the candidate table, but do not claim that its four-layer deconstruction is complete.

When the website of the target journal has a Most Read/Most Cited section, discover candidates there and then filter by the last three to five years, article type and direction. When there is no such section, look at recent volumes and issues, special issues or the search function of the website. Find formal conference papers through the official proceedings, the list of accepted papers and the corresponding track. Do not automatically treat workshop or Findings papers as main conference papers.

## Search and verification

- When the user specifies Zotero as the source of the exemplars, follow [Local PDFs in Zotero](zotero.md) to select the specified paper or collection. When the user asks to deconstruct Zotero without limiting the scope, the whole library remains the scope. First check the main-text file and its version, then judge which parts are suitable to learn from.
- First check the official website of the target venue and the formal proceedings. Existing literature search tools can be used to discover more papers and to check the DOI and metadata. For internet work, use the routing Skill that is currently installed. Do not assume that a particular API, account or downloader is available.
- Combine in the queries: the research topic and its synonyms, the method or form of data, the name of the venue, the year and the article type. Start with a small search, check how well the results match, then adjust. There is no need to download many unrelated papers at once.
- Open the formal record itself and check the title, authors, year, venue, article type, DOI or proceedings number, version and full-text link. For citation counts, record the source of the metric and the date. Do not mix different databases.
- Save the URL and the date checked of the official submission requirements separately. The number of pages, the number of columns and the position of captions in a published paper may come from the publisher's production and are not automatically the requirements for the first submission.
- Use public or institutional access that is authorized. When a source cannot be obtained, try the author's public manuscript or a file the user already has, and state the version. When the full text is still missing, save the candidate and what is missing, and continue with the papers that are available.

Usually start with a small number of exemplars that complement each other, for example one for structure and logic, one for the presentation of methods and data, and one for figures and tables. The number depends on what the user needs. When there are not enough full texts that meet the hard conditions, first deliver the part that has been verified, then list separately the conditions that could be relaxed and the neighboring exemplars, and explain the differences. Include papers outside the scope in the guide as formal samples only when the user has authorized relaxing the conditions.

## Output and saving

The candidate table contains:

| Paper and formal link | Venue / article type | Date and version | Match in direction and method | Full-text status | Parts suitable to learn from | Reason to select / keep / exclude |
|---|---|---|---|---|---|---|
| Entry that was actually verified | Actual publication channel | State the precision of the date | Specific similarities and differences | Complete / partial / not obtained | Structure, logic, language or details | Based on the original |

For the selected papers, keep the original PDF or the official structured full text, the readable main text and the source of the publication page. Check whether the end of the main text, the references or the appendices were cut off by the download or by tool output. For the save paths and record fields, see [library.md](library.md).

Write the reason for selection to `paper.selection_reason`, the formal publication information to `paper`, the version to `paper.version`, and the scope that was obtained to `source.coverage` and `source.notes`. Write the formal submission requirements to `venue_requirements`. When the official requirements cannot be accessed, mark them as not checked. Do not put observations from exemplars in their place.

Before you move on to the structure layer, state the scope of the main text and the version for this deconstruction. Keep the observations of several exemplars traceable to each paper, and compare shared practices and differences afterwards.
