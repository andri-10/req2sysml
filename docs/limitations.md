# Limitations

A short, honest list of what Req2SysML does not do, or does only partly.

## Validation

* **"Valid" means "accepted by the OMG SysML v2 Pilot Implementation 0.64.0".** The
  pilot checks syntax, name resolution and the language's semantic constraints
  against the standard library. It does not judge whether the architecture is
  sensible, complete or safe. A valid model can still be a poor design.
* The pilot is the *reference* implementation, not a certified tool. Commercial
  tools may accept or reject slightly different models.
* Validation needs a Java runtime (Java 21 is what CI and the Docker image use) and a
  download of about 126 MB (`req2sysml setup-parser`).
  Without the parser, `validate` fails explicitly. There is no fallback.
* Some standard-library units are not defined in 0.64.0, for example `ms`, `degC`,
  `percent` and `MB`. The prompts tell the model to avoid them (`prompts/sysml_guide.md`).
  Models that use them anyway are reported as invalid (`unresolved_reference`), which
  is correct behaviour but can surprise users.

## Generation and repair

* The output is LLM-generated. Requirement text is copied into `doc` comments, but
  names, structure, attribute values and allocations are model proposals, recorded
  as such in `architecture.json → assumptions`. **Every model needs review by a
  systems engineer.**
* Constraints are mostly captured as attributes with values and units, plus `doc`
  text. Formal `require constraint { … }` expressions are generated only when they
  are simple. The validator does not check that a constraint expression matches the
  natural-language requirement.
* The repair loop fixes what the parser reports. It cannot fix a model that is
  valid but wrong. Repairs can also remove content to make errors disappear. The loop
  records requirement IDs lost by a repair (`lost_requirement_ids`) and keeps the best
  model, but it does not undo such a loss.
* Single-pass extraction: very long documents are cut to `pipeline.max_document_chars`
  (the prompt then ends with a `[... document truncated ...]` marker). There is no chunking or retrieval for 100+ page specifications.
* Extraction checks each requirement against its source block (`verified_in_source`),
  but a paraphrased requirement can still pass. Non-verified requirements are flagged,
  not dropped.

## Ingestion

* PDF: only the text layer is read (pypdf). Scanned PDFs need OCR first. Tables in PDFs
  become flattened text.
* DOCX: paragraphs and tables are read. Headers, footers, comments, tracked changes and
  embedded objects are not.
* Segmentation is heuristic (headings, list items, tables, ID prefixes). Unusual
  layouts may produce coarse blocks. The LLM still sees the full numbered text.

## Evaluation

* The reference annotations are **provisional**. They were written with AI assistance,
  were not validated by independent experts, and contain one reasonable allocation per
  requirement (with alternatives), not the only correct one.
* 22 of 24 documents are synthetic, short and clean compared with industrial
  specifications.
* One run per configuration, two LLMs from one vendor. Variance between runs is not
  quantified.
* Component matching relies on aliases and token similarity. Unusual but correct
  names can be scored as wrong, and generic names can occasionally be scored as right.
* The cost of the experiments is the cost reported by the Claude Code CLI. Costs for
  other providers depend on prices you configure.

## Engineering

* Diagrams: `scripts/java/RenderSysMLDiagram.java` renders tree views with the pilot's
  visualizer and PlantUML's Smetana layout. Interconnection views need Graphviz for a
  readable layout. There is no `req2sysml render` command yet.
* The MCP server exposes stateless tools. Long pipeline runs block the call. There is
  no progress streaming.
* No GUI and no round-trip with SysML v2 API servers or modelling tools: the output is
  textual notation files.
