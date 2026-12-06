# legacy-skills

Retired skills. Kept for reference, **not loaded by anything** — this folder is
deliberately absent from `.claude-plugin/plugin.json`, so Claude Code ignores it.

These were the `skills/writing/` and `skills/research/` packs.

From `writing/` — the `metasci_*` packs replaced it:

| skill | status |
|---|---|
| `meta-writing` | superseded by `skills/metasci_writing/meta-writing` |
| `meta-rewriting` | superseded by `skills/metasci_writing/meta-rewriting` |
| `paper-proofreader` | superseded by `skills/metasci_writing/meta-proofreading` |
| `paper-proofreader_evidence` | superseded by `skills/metasci_writing/meta-review-evidence` |

**Un-retired 2026-08-10** — `meta-review`, `meta-rewriting-antiai`, and
`meta-rewriting-loop` moved back into `skills/metasci_writing/`. The shipped
skills route to them by name (`meta-rewriting` sends multi-reference work to
`meta-review`, AI-trace removal to `meta-rewriting-antiai`, Monte Carlo
optimisation to `meta-rewriting-loop`), so leaving them here made those routes
dead on any machine that installed from this repo.

From `metasci_extraction/` (retired 2026-11-21):

| skill | status |
|---|---|
| `extraction-vocab` | superseded by `skills/metasci_extraction/extraction-style` |

Its LLM-written inventory of every content word duplicated `extraction-style`'s
`wordlist.tsv`, and its counts ran against the raw PDF, where words with printer's
ligatures (ﬁ ﬂ) count as zero. The word layer is now `wordlist.py` (v2: short words,
range, inflection family, optional POS), the phrase layer `phrases.py` (2–4-word n-grams,
lexical bundles), and its one unique function, the technical-term glossary, is Lens T
(`extraction-style/references/lens-terminology.md`). `meta-review` and `meta-proofreading`
still read old `_vocab.md` files.

From `metasci_writing/` (retired 2026-12-05):

| skill | status |
|---|---|
| `Meta_Introduction` | superseded by `meta-writing-mapping` (structure), `meta-writing` and `meta-writing-insight` (drafting) |
| `meta-rewriting-loop` | superseded by `meta-rewriting`, `meta-review` and `meta-styling` |
| `meta-review-council` | retired — three-model council (Claude, Codex, Gemini CLIs) |
| `meta-proofreading-phrasebank` | retired — wording checks stay with `meta-review-evidence` and `meta-styling` |

The writing pack had grown to 17 skills. These four had no recorded use on the author's
machine (Claude Code and Codex sessions, 2026-08-21 to 2026-12-05), and apart from
`meta-rewriting-loop` no shipped skill routed to them. `meta-rewriting-loop` generates and
ranks competing candidates, the approach `meta-rewriting` 3.0 and `meta-styling` 5.0 left
for a single recommended revision; the two routes to it (in `meta-review` and
`meta-rewriting-antiai`) were removed. The Codex overrides of `meta-review-council` and
`meta-proofreading-phrasebank` moved with them to `legacy-skills/agent-overrides/codex/`;
bringing either skill back means moving its override back to `agent-overrides/codex/` too.

From `research/`:

| skill | status |
|---|---|
| `agentic-research` | retired — autonomous data-driven research loop |

`agentic-research` also has unresolved internal references
(`references/domain_materials.md`, `references/domain_omics.md`,
`scripts/validate_claims.py`), so it would not have run end to end as shipped.

The first two share a name with their successors. Anything that flattens packs
into one directory must prefer the `skills/` copy — that is why this folder sits
outside `skills/` rather than inside it as another pack.

To bring one back, `git mv` it into a pack under `skills/` and add that pack to
the manifest if it is not already listed.

**Retired Hermes build** — `hermes-skills/` was the generated Hermes runtime set.
Hermes is no longer used, so the build profile and installer step were removed.
This copy is frozen and no longer tracks `skills/`.

**Renamed 2026-12-06** — `meta-proofreading-evidence` is now
`skills/metasci_writing/meta-review-evidence`. Only the name changed. The frozen
Hermes copy keeps the old name, and so do the routes inside the other Hermes skills.
