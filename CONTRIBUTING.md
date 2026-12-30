# Contribute a proof or a check

You can write in Chinese or English. A proof of one lemma, a first calculation, a source correction or a small counterexample is a useful contribution. [中文入口](README.zh-CN.md)

## Write a new argument

1. Choose a [writing task](writing/README.md), or [propose one](https://github.com/Kyf-eng/gln-informalization/issues/new?template=writing.md) by linking the definition, target statement and first place the result is used. For a longer project, start with one lemma that someone else could use.
2. Search the task ID in Issues, including closed threads. Reply there or use the link on the task page. Say which part you are taking. Anyone can continue a partial draft. If two people are interested, one can try an independent proof or check the passage to the source's setting.
3. Post your proof in a comment or open a pull request with a short Markdown or LaTeX note under `writing/`. State the assumptions and conclusion. Separate the source argument from any new simplification. Name the first unresolved step and what someone else could do next. Include source links, credit and any substantive AI assistance.
4. If you are the next reader, check the mathematics and compare the hypotheses with the pinned statement. Record the scope of each check in the thread. A finite-dimensional example, a general proof and a verified application may be three different contributions.

Maintainers can link the discussion and draft in the task list, record what is still open, and integrate a checked argument with its source reference and credit. A submitted draft may still depend on other lemmas. Please only submit material that can be shared under the [project license](LICENSE).

## Review without Git or Lean

1. Pick a question from the [review list](review/README.md). Click **Find the thread** and include closed discussions in your search.
2. If there is a thread, reply there. Otherwise use **Start a review**. You can simply say which step you plan to check. No assignment or permission is required.
3. Give the release, label and first step you checked. State the assumptions you used, your calculation, and anything you did not check. Identify the short note or the book, since their numbering differs. Add a short formula to locate the step.

**Example of a useful report**

> v0.1, R04, printed p. 15. When a weight is zero its multiplicity is one, so the summand is zero before taking the limit. I checked this boundary case only. I did not check that the geometric construction permits the larger family.

For anything else, [open an issue](https://github.com/Kyf-eng/gln-informalization/issues/new/choose). Please use one mathematical point per issue. An uncertainty is worth posting even if you do not have a fix.

## With a source or a patch

- Link a Lean file at the pinned commit in the [source map](index/README.md). Identify the quantifier, normalization or inference being compared. If a proof takes a different route, explain why its hypotheses suffice.
- Fork the project and edit the relevant file under `paper/` or `index/`. A small change through GitHub's file editor is fine. Preserve existing LaTeX labels when possible. Put a new argument in a separate paragraph or lemma and name its source.
- To build locally, run `tectonic four-steps.tex` for the review note or `tectonic GLn-v0.2.tex` for the book from `paper/`. For scalar checks run `python checks/check.py` from the repository root. Mention any build warnings or say that you did not compile. Maintainers assemble release PDFs. You can leave the PDF untouched in a pull request.
- Reference the review thread. State any use of AI in substantive mathematical work and which steps you personally checked. Please submit only material you can share under the [project license](LICENSE).

## Review and credit

A proposed fix should name a reader other than its author when one has checked it. A merged correction records a particular change. It confers no blanket verification on the chapter. Use the issue history to distinguish an attempted review, a confirmed discrepancy and a resolved point.

We credit contributions in the public issue or pull request history. If you would like an acknowledgment in a later release, give your preferred name or handle in the thread. Preserve the credit to the anonymous source authors throughout.
