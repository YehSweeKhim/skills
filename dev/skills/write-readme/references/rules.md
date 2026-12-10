# README pointers

Each pointer is also a check: the README is done when every one holds.

## First screen

- The headline names the reader's outcome in about 10 words.
- One line says what goes in and what comes out.
- Badges state facts only, such as platform and licence.
- When the result is visual, show it near the top: a screenshot, GIF, or sample output.

## Sections

- Use the usual order, keeping only the sections that apply: intro, requirements, quick start, updating, how it works, features, FAQ, feedback, licence.
- Each section answers a question the reader has. Material for the author, such as a roadmap, becomes one line in Feedback.
- Requirements come before installing. List only what readers set up themselves, each as "name, for purpose"; tools installed later for them go in one sentence after the list.
- Quick start steps are actions the reader takes, with commands in code blocks, and they stop once it works the first time. Fuller usage goes in separate docs, linked with a line on what each holds.
- FAQ answers sit in `<details>` folds, with a blank line after `</summary>` so Markdown renders inside.
- Feedback says where to get help and how to contribute, linking a CONTRIBUTING file if one exists.
- The licence section names the licence and says in a sentence what readers may do with the project.
- Past three or four screens, add section links under the intro. Past about ten, move detail into separate files.
- In a repo of several packages, each package README stands alone, including how to install and update it, and the root lists the packages with the same.

## Accuracy

- Every claim traces to code, config, or a run. Platform support follows the code.
- Untested features are left out or stated as new. Defaults you can't confirm are phrased conditionally.
- Every command was run or confirmed in the tool's own help.
- Examples contain no personal data.

## Wording

- Each point appears once. The install commands and the licence badge are the only expected repeats.
- One register throughout: clear, friendly documentation in the second person and active voice, without slang asides or stiff phrasing. Spell out acronyms on first use.
- Specific and human: concrete nouns and numbers. Rewrite machine tells: "X, not Y" contrasts, rhetorical questions, reflexive groups of three, and puffery.
- Clear before short: cut empty words, and keep the words that say who, what, and when.
- Text flows: a list opens with a lead-in sentence, each paragraph holds one idea, and related one-liners join into one paragraph.
- Each list and table follows one pattern, and headings are literal.
- Layout and wording follow the conventions readers know from other READMEs.
