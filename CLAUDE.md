# METASCI — Claude Code Project Instructions

## Project Overview

A personal Claude Code skill collection in two domains:
- **Academic research** — extracting knowledge, analyzing structure/logic/vocabulary/style from research papers (PDF), academic writing, and multi-reviewer proofreading.
- **Dialogue personas** — guided explanation (Virgil, Beatrice, Socrates), creative visual direction (Picasso), and teach-back comprehension (Feynman digest).

Distributed as a Claude Code plugin named `metasci` (see `.claude-plugin/plugin.json`).

## Skill Architecture

Skills live under `skills/` in four packs. Each skill is a directory with `SKILL.md` plus optional `references/`, `scripts/`, `templates/`.

```
skills/
├── persona/             # dialogue / explanation personas
│   ├── virgil/              # adaptive incremental explanation (segment-by-segment)
│   ├── beatrice/            # one-shot complete explanation (sister to virgil)
│   ├── socrates/            # Socratic maieutic dialogue
│   ├── picasso/             # visual director → image-generation prompts
│   └── feynman-digest/      # Teach-Back comprehension digest
├── metasci_writing/     # academic writing, rewriting, multi-reviewer proofreading
│   ├── meta-writing/
│   ├── meta-writing-insight/
│   ├── meta-writing-mapping/
│   ├── meta-writing-blog/
│   ├── meta-writing-korean/
│   ├── meta-rewriting/
│   ├── meta-rewriting-korean/
│   ├── meta-rewriting-antiai/
│   ├── meta-review/
│   ├── meta-paragraph-evolution/ # substantive paragraph reconstruction with justified cuts and supported additions
│   ├── meta-review-evidence/
│   ├── meta-proofreading-korean/
│   ├── meta-figure-audit/
│   └── meta-grilling/           # interview on research/writing logic → decision record + handoff; ui/ is vendored grill-with-ui (MIT)
├── metasci_extraction/  # PDF → structured analysis layers, style transfer
│   ├── extraction-knowledge/
│   ├── extraction-logic/
│   ├── extraction-style/
│   ├── extraction-style-synthesis/  # corpus of 3+ papers → counted cross-paper tables + section profiles (synthesis/, style_profile.md)
│   ├── meta-styling/
│   ├── meta-styling-hardcore/   # EXPERIMENTAL brick assembly: IDs in, script builds the text
│   └── meta-styling-phrase/     # phrase-bank styling: sweep the built-in bank, script proves each replacement
└── metasci_slide/       # talk narrative → house-style deck
    ├── meta-slide-content/
    └── meta-slide-design/

codex-skills/            # GENERATED Codex build — do not hand-edit
agent-overrides/         # the few places a build must differ beyond vocabulary
legacy-skills/           # superseded, including extraction-vocab and the retired Hermes build; NOT in the manifest, never loaded
```

The plugin manifest registers the four `skills/` packs in its `skills` array, so each skill loads as `skills/<pack>/<name>/SKILL.md`. `legacy-skills/` and the generated builds are deliberately outside that array.

## Per-runtime builds

`skills/` is the only hand-written copy. `codex-skills/` is produced from it:

```
node tools/build-agent-skills.mjs           rebuild codex-skills/
node tools/build-agent-skills.mjs --check   exit 1 if a committed build is stale
```

Each profile translates the runtime's tool vocabulary, drops the Claude-only `allowed-tools` frontmatter key, and adds a short "runtime notes" block to any SKILL.md that needs one. The tool names were read off the installed runtimes, not assumed:

| in `skills/` | codex |
|---|---|
| `Agent tool` / `Task tool` | `spawn_agent` |
| `WebSearch` / `WebFetch` | web search / HTTP fetch |
| `AskUserQuestion` | no equivalent — numbered list in the message |
| `Claude Code` | Codex CLI |
| `agents/openai.yaml` | generated if absent |

`AskUserQuestion` is never substituted inline. It reads as a proper noun, so a noun phrase in its place breaks the surrounding sentences ("offered as a numbered decision prompt options"). The runtime-notes block carries it instead.

This replaced a hand-maintained `meta-proofreading-codex`. Comparing that fork against its source found 18 differing files of which only 2 differed for runtime reasons — the rest had simply gone stale, and the fork was missing `agents/agent_j.md` (the judge) and a whole writing-manual chapter. Generation is what keeps that from recurring.

Anything the vocabulary table cannot express belongs in `agent-overrides/<profile>/<skill>/<file>.replace.json` as `[{from, to}]`. Each `from` must match exactly once or the build fails, so an override cannot rot silently when the source moves on.

## Installing on a machine

`tools/install-skills.mjs --apply` points each runtime at its own build: symlinks into `~/.claude/skills` and `~/.codex/skills`. Links mean `git pull` is the whole update path. `--replace` additionally converts shadowing real directories into links, backing them up under `~/.metasci/replaced-skills/` first.

## Key Conventions

- **Manifest**: the only manifest Claude Code reads is `.claude-plugin/plugin.json`. There is no top-level `plugin.json`. When adding a new skill under a new category folder, add that folder to the manifest `skills` array.
- **References**: research skills carry a `references/` folder with detailed templates — MUST be read before execution.
- **Output folders** (research skills): `{SkillType}_{topic}/` (e.g. `Knowledge_isotopes/`, `Style_geochemistry/`, `Logic_ecology/`).
- **Source tracing**: extracted items carry `[P#-S#]` source tags (paragraph, sentence). `meta-styling` cites the same address as evidence for each edit.
- **PDF reading**: the LLM reads PDFs directly — no preprocessing pipelines.
- **Language**: skill instructions are in English for LLM accuracy; user-facing triggers and output include Korean.
- **Parallel processing**: multiple papers can be processed concurrently via Task (Subagent).

## Analysis Layer Separation (extraction skills)

```
extraction-style      → WHAT words and phrases are used (wordlist.tsv, phrases.tsv, glossary.md)
                        + HOW the writing is built      (frames, style lexicon, Style Card)
extraction-logic      → HOW arguments are structured (rhetorical flow)
extraction-knowledge  → WHAT knowledge is cited      (epistemic content)
```

## Typical Workflows

### Full paper analysis
1. `extraction-knowledge` → extract cited knowledge
2. `extraction-logic` → map argument structure + sentence frames
3. `extraction-style` → build the style corpus (every word and phrase counted, lexical bundles, frames, style lexicon, Style Card; Lens T glossary on request)
4. `extraction-style-synthesis` → once the corpus holds three or more papers: count it across papers by script and write one profile per section; `meta-styling` reads this layer first

### Academic writing
1. `meta-writing` → draft sections using Knowledge + PDF + Web
2. `meta-review` → argument review against reference papers (claims, support, strength, line of argument), then a corpus-free sentence check (clarity, concision, grammar, connectors, terms, register)
3. `meta-styling` → style-only revision against the style corpus (one recommended revision, two preservation gates)
   (`meta-styling-hardcore` is the experimental forced variant: brick IDs in, script-assembled text out)
4. `meta-rewriting` → one-shot style transfer from reference paper

### Data-driven discovery
1. `agentic-research` → iterative cycles of data analysis + literature search
2. World model tracks hypotheses, findings, and evidence across cycles
3. Final traceable report with code/literature citations

### Explanation & comprehension (persona)
- `virgil` for step-by-step guidance, `beatrice` for a complete one-shot answer, `socrates` for question-driven inquiry, `feynman-digest` to verify understanding via teach-back, `picasso` for visual/image-prompt direction.
