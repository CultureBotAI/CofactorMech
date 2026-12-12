# Find records by the metadata they contain

Open **Filter by record content** on the complete cofactor catalogue. The signed strip below each record name uses the same order as the controls; expand **Record content legend** to read its abbreviations. Text search, category and content selections work together. You can bookmark a combination or reset it.

| Feature | Detail-page source | Recorded | Not recorded |
| --- | --- | ---: | ---: |
| Linked records | An entry in Scoped relationships, including explicitly provisional links | 102 | 20 |
| Identity evidence with publication links | A DOI, PMID or PMCID resource link in Chemical identity evidence | 19 | 103 |
| Documented research gaps | An entry under Research gaps | 116 | 6 |

Counts cover all 122 source records at `7c3699e1`. Each feature checks a section in a full validated record. A negative says the published section has no qualifying item. No published rows in this release are unassessed or inapplicable for these three fields. All 122 have identity evidence and a named evidence source licence, so those fields were omitted.

The Mech owns the ordered profile in `src/cofactormech/content_facets.py`. Its pinned CLAW component and hashes are in `src/cofactormech/claw_facets`. Run the CLAW `facets.py refresh --claw CHECKOUT --revision FULL_SHA --dest src/cofactormech/claw_facets` command to update it. The normal site build verifies the installed files.

Recount the source with `uv run python scripts/adhoc/profile_record_content.py data/cofactors`. In a Playwright and Chrome environment, add `--site build/site` to compare every rendered row and exercise filters, URLs, keyboard navigation and both sides of the record-link facet.
