# Benchmark case sources

Each `*.yaml` file defines one benchmark case: the content of the input requirements
document **and** its reference annotation. `scripts/build_benchmark.py` renders the
documents into `benchmarks/datasets/<case>/` (Markdown, plain text, DOCX or PDF, in
different structural styles) and the frozen reference annotations into
`benchmarks/references/<case>.json`, and writes `benchmarks/manifest.json`.

Fields: see `docs/benchmark.md`. Requirement `type` is `F` (functional) or `N`
(non-functional); `by` lists **all acceptable** satisfying components (any one is
a correct satisfaction link); `verifiable: false` marks requirements that cannot be
objectively verified as written (no observable or measurable acceptance criterion).
