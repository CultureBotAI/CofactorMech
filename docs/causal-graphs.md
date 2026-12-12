# Cofactor causal graphs

`causal_graphs` stores directed microbial mechanisms inside the maintained
cofactor record. The native `just new-history` transaction validates and saves
graphs together with the append-only curation event. The field is optional for
legacy records; its presence is not a certification of scientific completeness.

Each graph declares an organism, experimental context and limitations. Exactly
one `COFACTOR` node anchors it to the record's ChEBI identifier. Use
`chemical_id` for the participant in the stated experiment or author model.
When the owning record denotes a different form or a broader class, put its
identifier in `reference_chemical_id`. Include a distinct participant
`chemical_id` only when supported. Describe the relationship and any limits
in the graph. Other nodes represent chemicals, proteins or processes. Local IDs identify nodes and
edges within that graph; they are not cross-corpus identifiers. Protein labels
are restricted to the graph's organism and experimental preparation.

An edge runs from `subject` to `object`. `BINDS` connects a chemical to a protein;
`CATALYZES` connects a protein to a process; `PRODUCES` connects a process to a
chemical; `CONVERTED_TO` connects chemical forms. `ENABLES` and `INHIBITS` target
processes. Enabling is conditional contribution, not sufficient causation.
Binding does not by itself prove activity. Cofactor redox states, protonation
states, covalent conjugates and vitamin precursors must be distinguished in the
labels, chemical identifiers when established, and edge statements. Do not
attach the record's exact chemical identifier to a different active form.

Every edge carries its own bounded statement, primary-source evidence with a
precise locator, and an evidence type. `DIRECT_EXPERIMENT` means the cited
experiment tested that relation in the stated context. `AUTHOR_INTERPRETATION`
means the mechanistic step remains an interpretation of results; the statement
must say so. An abstract can support only what it actually reports. Search
snippets, chemical roles and cross-corpus membership do not establish a causal
mechanism. Record full-text access limits explicitly in the curation record or
review when they constrain the assessment.

The validator rejects unknown fields, empty evidence, duplicate IDs or edges,
missing endpoints, self edges, incompatible relation/node kinds, mismatched
cofactor anchors, and nodes unreachable from the anchor. Biochemical feedback
cycles are allowed. These checks establish structural integrity only; curators
must inspect every source. Mechanism edges do not promote provisional MIM links
or assert organism-level growth requirements.

The catalogue renders graph nodes, directed edges, supporting evidence and scope
limits without requiring JavaScript. Use `just check`, `just check-vendored`,
and, after committing scientific inputs, `just build-site` and `just check-site`.
Scientific review follows `docs/record-reviews.md` and is separate from these
structural gates.
