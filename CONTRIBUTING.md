# Contributing to `neurosymbolic-ai/symbolizers`

Pull Requests adding open-source **Symbolizers** (entity/relation encoders, ontology linkers, document/table AST parsers, NL-to-logic semantic parsers, or FSM/CFG grammar decoders) are welcome!

1. Add or update a technical dossier in `span-and-relation-models/`, `document-and-tabular/`, or `semantic-parsers-and-grammars/` documenting exact output symbols, Big-$O$ pass scaling, CPU/GPU footprint, and primary paper/repo URLs.
2. Add the corresponding row to [`data/symbolizers-comparison.csv`](data/symbolizers-comparison.csv) and link your dossier in [`README.md`](README.md).
