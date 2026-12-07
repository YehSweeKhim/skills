---
name: write-readme
description: Write, revise, or review a README. Use when the user asks to create, edit, tighten, or review one.
---

# Write a README

A reader decides from the first screen whether to read on, then trusts every line enough to try it. The pointers in [`references/rules.md`](references/rules.md) cover both.

## Steps

1. **Gather facts.** Read what the README describes: commands, config, manifests, and platform-specific code. List each claim the README will make with the file or run that proves it, marking any nobody has run. **Done when** each claim has a source or an `untested` mark.
2. **Plan.** Lay out the sections per *Sections*. When revising, name the reader question each current section answers. **Done when** every section has its question, and sections without one are cut or merged.
3. **Write.** Draft or revise per *First screen*, *Accuracy*, and *Wording*. For taste calls, such as the headline, offer 2–4 options with `AskUserQuestion`, recommended first. **Done when** every section is written.
4. **Check.** Test the whole file against every pointer, fix what fails, and test again. **Done when** every pointer holds; then tell the user which claims stay unverified.

**Review only** (the user asks for a review, not edits): run steps 1 and 4, and report each failing pointer with its line and a suggested rewrite.
