# Generate a writing Skill from the custom guide

Use these instructions after the user has chosen to create a Skill. Generate a writing method that suits the user, based on the guide already delivered. Fill the instructions with the current goal, the evidence from the exemplars and the author's preferences. The generated Skill should be able to guide drafting and revision on its own, and an existing writing workflow should also be able to call it.

## How to organize the generated Skill

| File | What to write in it |
|---|---|
| `SKILL.md` | State the field, article type, target language and the sections covered. Describe when it is triggered, which materials to read, in what order to write and check, and how to deliver. Link only the reference files that the target task needs. |
| `references/writing-guide.md` | State the sample, the scope and the author's choices. Write section-by-section rules, and keep traceable evidence from the exemplars and the conditions of use. Split the guide into files per section only if it is long. |

Private manuscripts, data and exemplar PDFs keep their location in the original project. The generated Skill stores only abstract ways of writing, necessary source locations and the preferences that the author agreed to keep. Use locations that can be traced across projects, such as bibliography numbers, DOIs, official links, sections, paragraph ids and page numbers. Do not add a runtime, record sheets or validation scripts unless the actual work needs them.

## Turn observations from exemplars into section-by-section instructions

For each main way of writing, make at least the following clear. Related information can go in one sentence or one paragraph. There is no need to create a file or table for each field.

| Question | What to write in the generated guide |
|---|---|
| Which question of the reader must this section solve? | Specify the understanding that this section must establish and how it connects to the sections before and after it. |
| In what order does it unfold? | State the function of each paragraph and give a way to connect the most important sentences. For example, the first sentence establishes what is compared, and the next gives evidence and a judgment under the same conditions. Explain the relation, so that the model can adjust the sentence order to the content. |
| When should it be used? | State the article types, research designs and available materials it suits, and the alternative ways to unfold the section. Treat something as the way this type of exemplar is written only if the relevant function was observed. Mark the scope of an observation from a single paper. |
| What evidence is used when writing? | List the results, methods, figures and tables that come from the author, or the literature still to be verified, and state which level of conclusion this evidence can support. Mark the parts that can still be completed when evidence is insufficient. |
| What language should be used? | Describe style as behavior that can be checked. For example, at the first comparison state what is compared, the matched conditions, the measure and the unit, and then use the numbers that support the judgment. Keep necessary terms and the scope of the conclusions. Use sentence length, number of paragraphs, word frequency and fixed lists of banned words as a reference only if there are clear conditions of use. |
| What is it based on? | Record the version of the exemplar and the relevant paragraph, sentence, figure or table. Distinguish observations from exemplars, author preferences and verified submission requirements. Support the user's research facts separately, with the research material of the paper at hand or with verified literature. |

The guide may provide short original examples. Mark them as example material and state the conditions of use. Change "more professional" or "more like venue X" into instructions that point out what changes in the reader's understanding. If different exemplars use different paragraph orders, state the options and the reasons for choosing between them. If the existing manuscript already explains its reasons, evidence and transitions clearly, keep the clear arrangement.

## Make the generated Skill write in this way

1. **Determine the task and scope.** Identify whether the current task is to plan, draft, rewrite or check, and which sections, language and manuscript type it concerns. Read only the guide for the current task and the materials the author specified. When the goal changes, keep using the parts that have a basis and state which rules need to be checked again. For current submission rules, verified official requirements are decisive. The user decides on writing preferences. Scientific claims follow the actual evidence.
2. **First determine what this text is going to say.** From the methods, results and verified sources, select the question this section must answer, the core claim and the material that supports it. If the scope is large, list the paragraph tasks and the evidence they need as working notes before drafting. For a task of one sentence or one paragraph, use material of a matching scope. When you reach a missing item, continue drafting the content that has a basis. Mark the items to be filled in or list them separately for the author, and leave a place in the main text that can be located.
3. **Choose and apply the matching way of writing.** Arrange paragraphs by the function of the section, and connect sentences through clear concepts, questions or evidence. If a different order is needed, adjust it to the type of research, the author's purpose and the prior information the reader needs. Before writing down a claim, check values, comparison conditions and the scope of inference. Decide the wording for comparison, significance, causality, mechanism and generalizability separately, each according to the actual material. If an exemplar also serves as a research citation, verify it separately against the claim in the main text.
4. **Read the finished text back and deliver it.** Derive the function of each paragraph from the text as written. Check whether successive paragraphs and key sentences connect. Check important claims one by one against evidence, terminology, citations, figures and tables. Repair problems that have a real effect, and keep the true limits of the evidence. Deliver an outline, main text or a revised manuscript, as the user asked. Put real gaps that the author must follow up and useful notes on what was borrowed from exemplars outside the main text.

If the user has already asked for drafting or rewriting, complete the work that the existing materials support right away. Ask questions, all at once, only if missing information would materially change the claims, the scope of the task or the suitability for submission. When the Skill is called through a writing workflow, the custom guide is responsible for the section structure, the links between sentences and paragraphs and the choices of expression in the current task. General drafting prompts supplement the parts it does not cover. Call specialized citation and LaTeX tools as the user asks.

## Check the generated result

Use the validator of `skill-creator` to check the skill's entry point and files. Then test the rules for the matching section with a short task. Choose a scenario that tests the actual way of writing, for example a results table that contains both advantages and costs, or an introduction with only preliminary material. Check whether the model chooses the right rules, states comparisons and the scope of observations clearly, keeps results that would change the judgment, and can leave to the author what it cannot judge. Teaching data must be marked as an example. The entry point check only proves that the file format is valid. Check the writing effect in the trial text.

## Research basis

This generation process uses original instructions. The projects below each provided design ideas for reference. The guide generated for an individual is still derived from the exemplars of this round and the user's material.

- Compare the function of text parts, their order of appearance and exceptions per target venue, and record the sources that support the generalization. [Yila Target-Journal Model Builder](https://github.com/Yila-AI/awesome-research-skills/blob/main/skills/science-research-writing/references/reverse-engineering-protocol.md)
- Section guides explain the task each step must complete, common gaps and the evidence to look for. Choose steps according to the research question. [SNL-UCSB Evaluation guide](https://github.com/SNL-UCSB/paper-writing-skill/blob/main/section_rhetorical_moves/evaluation.md)
- Match the wording to the strength of the empirical evidence, and keep comparisons and scope. [Best-Paper-Writing-Skill guide on claim strength](https://github.com/gulucaptain/Best-Paper-Writing-Skill/blob/main/skills/bestpaper-writing/references/claim-calibration.md)
- Assign each exemplar a suitable reference task, and keep the source of a way of writing apart from the material that supports the conclusions of the text at hand. [PaperSpine Followwriting](https://github.com/WUBING2023/PaperSpine/blob/main/paperspine5/core/01_PaperSpine4/src/skill-editions/paper-spine-followwriting/SKILL.md)
- Organize paragraphs around the question the reader wants solved and the context, and check the links between sentences and between paragraphs within the requested scope. [WenyuChiou paper writing Skill](https://github.com/WenyuChiou/academic-writing-skills/blob/main/skills/academic-writing-skills/SKILL.md)
