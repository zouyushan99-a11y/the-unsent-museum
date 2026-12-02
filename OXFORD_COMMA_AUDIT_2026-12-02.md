# The Unsent Museum — Full-site Oxford comma audit

Audit date: 2 December 2026

## Editorial convention

The English museum uses the Oxford comma in true three-or-more-item coordinations: *thoughts, feelings, and stories*; *wrote, composed, or prepared to speak*; *law, work, and social hierarchies*. The same approach applies to lists ending in **or**. These edits do not change the meaning of the sentence.

## Scope of the site-wide audit

This review inspected the actual JavaScript resources used by the live museum, rather than only the professor's examples. These include:
- The entrance, the four interactive galleries, the visitor choices and explanations, consent and publication interfaces, story archive/reader, and curator-facing feedback notices.
- The trilingual interface dictionary and translation patch bundle, whose keys must continue to match the English phrases.
- The personal Historical Wing: the 69 records, editorial notes and source-derived index, from six history reading bundles and the curator module.
- The collective Historical Wing: 20 dossiers and four collective resource bundles.
- The research library: 36 bilingual dossiers in six files, the research atlas, and eight comparative essays.
- The about/music and other startup scripts to identify missed list punctuation.

## How corrections were made

A broad pattern search produced possible three-item coordinations; these were reviewed by context. Only genuine lists were edited. False matches—two-item lists, subordinate clauses, author names joined with “and colleagues,” established publication titles, and historical source quotations—were intentionally left unchanged. No visitor-authored submission was altered.

The displayed English text and the corresponding trilingual lookup keys were revised together. The same edits were mirrored to original source scripts rather than remaining solely in compiled historical bundles.

## Checks

- All 10 deployed historical archive bundles were checked against their 67 individual source files: **67 of 67 exact matches**.
- The data scripts were executed in their expected order and still initialized **69 personal records**, **69 Chinese personal records**, **20 collective records**, and **36 distinct research dossiers**.
- The key English examples from the professor remain correctly punctuated, and the translated homepage introduction retains a Chinese lookup entry.
- The JavaScript syntax of updated modules was checked. The dedicated test `npm run test:oxford` adds the same checks to GitHub Actions.
- All 11 CSS stylesheet links, original artwork files, fonts, visitor data and audio assets were left unchanged.

## Important limits

This is a targeted editorial consistency review for Oxford commas and related serial punctuation, **not** a blanket rewrite of the Museum's literary prose or a claim that every line has undergone independent copyediting. External historical quotations and official source titles remain as originally written. Browser-level cross-device and user-authenticated regression testing is separate from this text audit.
