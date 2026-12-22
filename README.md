# METASCI

A personal Claude Code skill collection in two domains: **academic research** (paper analysis and writing) and **dialogue personas** (guided explanation and creative direction). Formerly `Meta_researcher`.

## Structure

Skills in use are organized into five packs under `skills/`:

```
skills/                                                              34 skills
├── persona/             virgil · beatrice · socrates · picasso · feynman-digest
├── metasci_writing/     meta-writing · meta-writing-insight · meta-writing-mapping · meta-writing-blog ·
│                        meta-writing-korean · meta-rewriting-korean · meta-proofreading-korean ·
│                        meta-rewriting · meta-rewriting-antiai · meta-review ·
│                        meta-review-evidence · meta-figure-audit ·
│                        meta-grilling · meta-paragraph-evolution
├── metasci_extraction/  extraction-knowledge · extraction-logic ·
│                        extraction-style · extraction-style-synthesis · meta-styling ·
│                        meta-styling-hardcore · meta-styling-phrase
├── metasci_slide/       meta-slide-content · meta-slide-design
└── metasci_workspace/   init-research-principles · init-writing-workspace · init-communication-rules ·
                         init-figure-rules · init-review-lessons · meta-prompt

codex-skills/            generated Codex build of the five packs above
legacy-skills/           superseded — kept for reference, not loaded by the plugin
```

`skills/` is the only hand-written copy — the source Claude Code reads.
`codex-skills/` is the same skills rewritten for Codex, **generated, never
hand-edited**:

```
node tools/build-agent-skills.mjs           rebuild codex-skills/
node tools/build-agent-skills.mjs --check   fail if the build output is stale
```

Edit a skill in `skills/`, rebuild, commit both. Runtime differences the
build cannot express go in `agent-overrides/<profile>/`.

## Installing on a machine

```
git clone https://github.com/kkhgeo/METASCI ~/.metasci/METASCI
node ~/.metasci/METASCI/tools/install-skills.mjs --apply
```

Each runtime is pointed at its own build:

| runtime | gets | how |
|---|---|---|
| Claude Code | `skills/` | symlinks in `~/.claude/skills/` |
| Codex | `codex-skills/` | symlinks in `~/.codex/skills/` |

They are symlinks, so `git pull` is the whole update path. Add `--replace` if
real directories are shadowing the links (it backs them up first).

`legacy-skills/` holds the earlier `writing/` and `research/` packs and the retired Hermes build. Where a skill
was carried forward, the `metasci_*` version is the current one; see
`legacy-skills/README.md`.

The detailed sections below document the academic-research skills; the persona skills are summarized under "Persona skills".

## Overview

```
┌──────────────────────────────────────────────────────────────────────────┐
│                                                                          │
│  Research Paper (PDF)                                                    │
│       │                                                                  │
│       ├──→ extraction-knowledge → Knowledge_{topic}/                     │
│       │         (cited knowledge claims)                                 │
│       │                                                                  │
│       ├──→ extraction-logic → Logic_{topic}/                             │
│       │         (structure, argument flow, sentence frames)              │
│       │                                                                  │
│       ├──→ extraction-style → <corpus>/papers/<slug>/                    │
│       │         (every word + phrase, bundles, frames, style vocabulary, │
│       │          glossary, Style Card)                                   │
│       │                                                                  │
│       └──→ meta-writing                                                  │
│                 (academic section writing)                                │
│                    ↓                                                      │
│              meta-review                                                 │
│                 (argument review against reference papers)                │
│              meta-rewriting                                              │
│                 (one-shot style transfer)                                 │
│                                                                          │
│  Dataset + Literature                                                    │
│       └──→ agentic-research                                              │
│                 (autonomous data-driven scientific discovery)             │
│                                                                          │
│  Naming Convention:                                                      │
│    extraction-{target} → PDF에서 추출 (knowledge, logic, style)          │
│    meta-{action}       → 글쓰기/스타일 (writing, rewriting, styling,     │
│                          review)                                         │
│                                                                          │
│  Analysis Layer Separation:                                              │
│    extraction-style     → WHAT words and phrases are used (counted),     │
│                           HOW the writing is built                       │
│    extraction-logic     → HOW arguments are structured                   │
│    extraction-knowledge → WHAT knowledge is cited                        │
│                                                                          │
└──────────────────────────────────────────────────────────────────────────┘
```

## Installation

### As a plugin

This repository is a Claude Code plugin (`metasci`); skills load from the category folders under `skills/` (configured in `.claude-plugin/plugin.json`). Point Claude Code at a clone with `claude --plugin-dir /path/to/METASCI`.

### Manual copy

Or copy individual skill folders (e.g. `skills/persona/virgil/`) into `~/.claude/skills/` for global access, or a project's `.claude/skills/`. The trees below illustrate per-skill file layouts:

```
~/.claude/skills/                    # Global (available in all projects)
├── extraction-knowledge/
│   ├── SKILL.md
│   └── references/extraction_template.md
├── extraction-logic/
│   ├── SKILL.md
│   └── references/extraction_template.md
├── meta-writing/
│   ├── SKILL.md
│   └── references/{writing_template,citation-and-verification}.md, claude_writing_manual/{00_universal,01–06 per section}.md,
│                     section_guides/{common,figures_tables,web_search}.md
├── meta-rewriting/
│   ├── SKILL.md
│   └── references/{blueprint-template,journal-styles,output-formats}.md
├── extraction-style/
│   ├── SKILL.md
│   ├── references/{stage0-prep,lens-architecture,lens-vocabulary,lens-card,
│   │                manifest,aggregate,lens-korean}.md
│   └── scripts/{prep,wordlist,quant_check}.py
├── meta-styling/
│   ├── SKILL.md
│   ├── references/revision_guide.md
│   └── scripts/quant_check.py
├── meta-styling-hardcore/       # EXPERIMENTAL
│   ├── SKILL.md
│   ├── references/{plan-format,agents}.md
│   └── scripts/{brickyard,test_brickyard}.py
├── meta-review/
│   ├── SKILL.md
│   └── references/{review_template,argument_checks,sentence_checks}.md
└── agentic-research/
    ├── SKILL.md
    ├── README.md
    ├── references/{world_model_spec,report_template,domain_geoscience}.md
    ├── scripts/{orchestrator,profile_dataset,init_world_model,...}.py
    └── templates/world_model_template.json
```

## Skills

### Extraction — read papers, produce reusable material

| Skill | Description | Output |
|-------|-------------|--------|
| extraction-knowledge | Cited knowledge into 5 epistemological categories | `Knowledge_{topic}/` |
| extraction-logic | Structure, argument logic, sentence frames | `Logic_{topic}/` |
| extraction-style | Reference papers → style corpus: every word (`wordlist.tsv`) and recurrent 2–4-word phrase (`phrases.tsv`, lexical bundles) counted by script, sentence frames, measured style vocabulary, optional technical glossary, Style Card | `<corpus>/papers/<slug>/` |
| extraction-style-synthesis | Existing style corpus (3+ papers) → cross-paper tables counted by script + per-section profiles + comparison papers | `synthesis/`, `style_profile.md` |

### Writing — produce prose that does not exist yet

| Skill | Description | Output |
|-------|-------------|--------|
| meta-grilling | Interview the author about the logic of an idea, outline, paragraph, or manuscript; records decisions, never edits text. Optional local card UI (vendored grill-with-ui, MIT) | `Grilling_{topic}/decisions.md` + handoff doc |
| meta-writing-mapping | Settle section/paragraph composition before any prose | `outline.md` |
| meta-writing | Draft a section from own figures/tables/data + literature | English + Korean draft |
| meta-writing-insight | Interview the author, author picks the argument frame, then draft (or rebuild an existing draft) with meta-writing | English + Korean draft, `insight/` |
| meta-writing-blog | Paper or manuscript → KEI Korean HTML brief | portable folder |
| meta-slide-content | Source material → approved slide content specification | content spec |
| meta-slide-design | Approved spec → Korean HTML deck in the Onto house style | HTML + PDF |

### Revision — work on text that already exists

| Skill | Description | Needs |
|-------|-------------|-------|
| meta-rewriting | One paragraph: diagnose + 3 complete alternatives | nothing |
| meta-paragraph-evolution | Rebuild one paragraph with justified deletions, supported additions, and bounded revision; report material changes and verification limits. English and Korean | draft; supporting material for factual additions; no required corpus |
| meta-review | Two separate passes. Argument review: claims, support, strength and line of argument, judged against reference papers' logic files by per-paper reviewers and an outside reader. Sentence check: clarity, concision, grammar, connectors, term consistency and register, on principle and without a corpus | `logic.md` from a style corpus, or `_logic.md` (argument pass only) |
| meta-review-evidence | Are these phrases actually used in published papers? | nothing |
| meta-proofreading-korean | Korean academic/policy draft → rubric-tiered panel proofreading | Korean draft |
| meta-styling | Apply a style corpus to a draft, style only: blind draft map, comparison incl. lexical bundles, one revision behind two preservation gates | a style corpus (N≥1) |
| meta-styling-hardcore | EXPERIMENTAL — force the corpus onto a draft: isolated workers pick frame, bundle, word and draft-span bricks by ID; a script assembles and traces every word; terms protected, claim strength kept in class | a style corpus (N≥1) |
| meta-styling-phrase | Replace a draft's skeleton wording with phrases from the built-in academic phrase bank (151 functions, ~1,600 phrases), as many as fit: four workers sweep the whole bank, a script proves every replacement and reports the adoption rate | nothing |
| meta-rewriting-antiai | Strip AI writing tells across 4 layers | nothing |
| meta-mywriting-korean | Korean draft → the author's own style Blueprint | Blueprint |

### Workspace — set up a manuscript folder

| Skill | Installs | Read |
|-------|----------|------|
| init-research-principles | first block of `CLAUDE.md` + `AGENTS.md`: assumptions first, simplest sufficient approach, surgical changes, verifiable completion, author and file rules | always |
| init-writing-workspace | second block of `CLAUDE.md` + `AGENTS.md`: scholarly-reviewer identity, ledger-based completeness, `_review/` discipline (installs the principles block too) | always |
| init-communication-rules | `AGENT_communication.md`: chatbot-tell removal for replies to the author | session start |
| init-figure-rules | `AGENT_figures.md` + `figure_spec.yaml` + `figspec.py`: figures drawn from a pt/mm spec and audited against it | before figure work |
| init-review-lessons | `AGENT_review_lessons.md` + `review_lessons/`: one lesson line per outside-AI review finding, one file per section | when a review comes in |

Also in this pack: **meta-prompt**, a personal prompt vault. It stores a prompt verbatim as one file under `prompts/` with an `INDEX.md` line, lists and searches the stored prompts, and prints the chosen one in full without running it.

File naming inside a workspace: `CLAUDE.md` and `AGENTS.md` are the fixed
entry points the runtimes look for. Every other file the agent reads as
instructions carries the `AGENT_` prefix followed by lowercase words joined
with `_` (`AGENT_communication.md`, `AGENT_figures.md`,
`AGENT_review_lessons.md`). Data and code keep plain names
(`figure_spec.yaml`, `figspec.py`, `review_lessons/`).

`CLAUDE.md` is built from marker-delimited blocks (`<!-- metasci:<name> vN -->`
… `<!-- /metasci:<name> -->`), one per skill. Each skill touches only its own
block, so the order in which the skills are run does not matter.

Each skill's `description` names where to send work that belongs to a different
one, so routing between them is in the skills themselves, not only here.

The numbered sections below predate several of these and cover a subset — the
skill's own `SKILL.md` is authoritative where they disagree.

### Persona skills

| Skill | Description |
|-------|-------------|
| virgil | Adaptive incremental explanation — guides through a topic one segment at a time, pausing for confirmation |
| beatrice | One-shot complete explanation — the whole logical arc at once; sister skill to virgil |
| socrates | Socratic dialogue through maieutic questioning |
| picasso | Visual director — turns concepts into image-generation prompts |
| feynman-digest | Teach-Back digest — restates the prior explanation from the listener's perspective |

---

## 1. extraction-knowledge

Extract core knowledge claims from research paper PDFs, classified into 5 epistemological categories.

| Category | Description |
|----------|-------------|
| Theoretical Foundations | Core theories, conceptual frameworks, hypotheses, models |
| Empirical Precedents | Data, measurements, experimental results from prior studies |
| Methodological Heritage | Research methods, analytical techniques, measurement tools |
| Contextual Knowledge | Geographic, temporal, policy, social context |
| Critical Discourse | Academic debates, limitations, unresolved issues |

```
> "Read Chen2024.pdf and save to Knowledge_isotopes"
> "Process all PDFs in papers folder to Knowledge_environmental"
```

---

## 2. extraction-vocab (retired)

Moved to `legacy-skills/extraction-vocab/`. Its LLM-written list of every content word
duplicated `extraction-style`'s `wordlist.tsv`, and its counts ran against the raw PDF,
where words containing printer's ligatures (ﬁ ﬂ) count as zero. Word, phrase and term
extraction now live in `extraction-style`:

- **Every word**: `wordlist.tsv` — each content type × section, range, inflection family,
  POS (spaCy, when installed), academic/topic class
- **Every recurrent phrase**: `phrases.tsv` — 2–4-word n-grams at Freq ≥ 2; lexical
  bundles flagged by frequency and dispersion (Biber et al. 1999; Hyland 2008), topic-bound
  sequences flagged, bundle function (research / text / participant) classified
- **Technical glossary**: `glossary.md` (Lens T) — typed, defined from context, counted
  from the TSVs

```
> "이 논문 단어·구 최대한 추출해줘"
> "이 논문 전문용어 용어집 만들어줘"
```

---

## 3. extraction-logic

Extract three layers of analysis from academic papers:

- **Structure Mapping**: Sections → Subsections → Paragraphs hierarchy
- **Logic Extraction**: Inter-paragraph argument flow + Intra-paragraph sentence logic chains
- **Sentence Frame Extraction**: Exhaustive rhetorical templates (55+ reference frame types, open taxonomy)

```
> "Analyze logic structure of Weber2021.pdf"
> "Extract sentence frames from this paper"
```

Output: Structure tree, logic flow diagrams, sentence frame catalog with `[P#-S#]` traceability.

---

## 4. meta-writing (v0.2.0)

Multi-source academic section writing with clear separation between user's own data and prior research.

**Two-tier source model:**

| Tier | Type | Role in Paper | Citation |
|------|------|---------------|----------|
| My Data | Figures, Tables, CSV | Description & interpretation target | `(Figure 1)`, `(Table 2)` — no author citation |
| Knowledge Sources | Knowledge MD, PDF, Web | Comparison & evidence | `(Author, Year)` with source tags |

**Knowledge Sources priority:**

| Priority | Source | Tag |
|----------|--------|-----|
| 1st | Knowledge folder (markdown) | `(Author, Year)` |
| 2nd | PDF folder (direct reading) | `(Author, Year)*` |
| 3rd | Web search (gap filling) | `(Author, Year)†` |

**Process:** Section manual → Source scan → My Data ↔ Literature (My Data first for Results and Discussion) → Derived analysis → Gap check → Skeleton → English draft → Revision → Verification → Korean translation

**Starts from:** a structure map from `meta-writing-mapping` (in the conversation or `outline.md`) when there is one: it takes the current paragraphs, order, claims, and writing rules from the map, asks what only the author can answer, and writes one paragraph at a time.

**Project settings:** kept in the structure map (`outline.md`) under `집필 설정`. The skill asks once for what the map and the working folder do not say, and records the answers with the author's agreement.

```
> "Write Results section based on my figures and Knowledge folder"
> "이 그림 기반으로 Discussion 써줘"
> "outline.md 보고 서론 써줘"
> "Write Introduction from Knowledge_environmental"
```

Output: English + Korean dual output, APA 7 references (source-tagged), 4-step verification report.

---

## 5. meta-rewriting

One-shot style transfer pipeline: reverse-engineer writing style from a reference paper, generate a Style Blueprint, then apply it to the user's draft in a single session.

- **Style Blueprint**: 6-dimension analysis (Tone, Sentence Architecture, Logical Flow, Transitions, Vocabulary, Citation Style)
- **Gap Analysis**: Score each dimension 1-10, identify weaknesses
- **Two modes**: [A] Sentence-level feedback / [B] Full rewrite

```
> "이 논문처럼 써줘"
> "Nature Geoscience 스타일로 맞춰줘"
> "Rewrite my draft in the style of this paper"
```

Output: `Rewrite_{topic}/` folder with blueprint, gap analysis, and rewritten draft.

---

## 6. extraction-style + meta-styling

A producer and a consumer, not two modes of one skill. `extraction-style` builds
the corpus; `meta-styling` applies it. They were split so that the rule
*"numbers diagnose, they do not set targets"* holds on both sides.

- **`extraction-style`**: reference paper → one folder per paper holding normalized
  text, per-section splits, an exhaustive sentence-frame catalog, exhaustive word and
  phrase layers counted by script, a measured style vocabulary, an optional technical
  glossary, a lean Style Card, and a manifest.
- **`meta-styling`**: tags the draft's own structure *blind*, compares it with the
  selected papers' paragraph functions, sentence roles, frames, reporting verbs,
  hedges and lexical bundles (`phrases.tsv`), applies only what fits the draft's
  function and content, and returns one recommended revision. Two gates lock the
  content: a script compares references, citations, numbers, identifiers and
  technical terms (`glossary.md` + the draft's own list) before and after, then a
  sentence-by-sentence meaning check. Measured rates describe; they are never targets.

- **`extraction-style-synthesis`**: for a corpus of three or more papers. A script
  counts the corpus across its papers (`synthesis/*.tsv`: in how many papers each
  phrase, word, function word and frame type occurs, by section and venue; a fused
  Results-and-discussion is kept apart from a pure Results), then one profile per
  section is written from the tables and the papers' own analyses, with the papers to
  read closely. Nothing is averaged and nothing under `papers/` is changed.
  `meta-styling` reads this layer first when `synthesize.py --check` reports it fresh,
  so wording evidence covers every paper while close reading stays at two or three.

Every report states the papers read and the papers counted, and each edit its support
as k of n; with N≤2 an applied structural habit is
labelled a choice observed in those papers, not a norm. meta-review reads the same
corpus's logic files to judge the argument and may propose changing a claim;
meta-styling changes style only.

```
> "kkh_nitrate_iso.pdf 스타일 추출해줘"
> "이 Discussion 초고를 스타일 코퍼스에 맞춰줘"
```

**`meta-styling-hardcore`** (experimental) removes the judgment: every draft sentence
that a corpus frame can host is rebuilt on one, and every general word that a corpus
word of the same kind can replace is replaced. Workers write only brick IDs:
`F###` frames from `logic.md`, `B###` bundles from `phrases.tsv`, `W###` words from
`style-vocab.md`/`wordlist.tsv`, and `C#` verbatim spans of the draft. `brickyard.py`
assembles the text, refuses hand edits, and reports where every word came from. A blind
cutter, a frame mason, a word mason and an unanchored gate reader split the work.
Technical terms are protected; word swaps keep their claim-strength class. Frames are the default unit; whole corpus sentences
need `--own-corpus`. meta-styling's two gates are reused unchanged.

---

## 7. meta-review

Review of an English draft in two passes that stay apart: an argument review against
the logic files of reference papers (an `extraction-style` corpus, or `extraction-logic`
output), then a sentence check on principle, with no corpus. Matching wording to the
reference papers is left to meta-styling; the vocabulary files are not read.

- **Reference reviewers**: one subagent per reference paper, each mapping the draft before opening the paper's logic file
- **Outside reader**: one subagent with no reference files, reading as a scientist from an adjacent field
- **What is tested**: claim and support, claim strength and scope, line of argument, and correspondences between sections when the counterpart is provided
- **One action per finding**: Revise (the draft already holds what the fix needs), Supply (something is missing; it is named, never drafted), or Ask (the author's call)
- **Three severity levels**: Critical / Major / Minor, ranked before reviewer agreement
- **Sentence reviewer**: one subagent with no reference files, testing each sentence for clarity, concision, grammar, connectors, term consistency and register. An edit keeps every number, citation, term and hedge and adds no logical relation; sentences still under an argument question are marked pending
- **Passes on request**: "논증만" skips the sentence check; "문장만" skips the argument review and needs no logic files

```
> "이 Discussion 초고를 SCI_kkh 코퍼스로 논증 리뷰해줘"
> "Review this Results paragraph against the extractions folder; the Methods section is attached"
> "Introduction 점검해줘. 고친 글은 필요 없어"
> "이 Results 단락들, 문장만 점검해줘"
```

Output: `Review_{timestamp}/` folder with the reviewer reports, a ranked synthesis, and a revised draft in two layers (after the argument Revise actions, then after the sentence edits), each with its change log.

---

## 8. agentic-research

Kosmos-inspired autonomous research framework for iterative data-driven scientific discovery.

- **Multi-cycle analysis**: Hypothesis generation → code execution → literature grounding → refinement
- **World Model**: Maintains evolving JSON state of discoveries, hypotheses, and evidence
- **Literature integration**: Combines data analysis with web search for scientific context
- **Python scripts**: Dataset profiling, world model management, report generation

```
> "Analyze this dataset and find interesting patterns"
> "Run agentic research on my environmental data"
> "Iterative hypothesis testing on this CSV"
```

Output: `Research_{topic}/` folder with world model, analysis notebooks, and structured report.

---

## Typical Workflows

### Full paper analysis
```
1. extraction-knowledge  → extract cited knowledge
2. extraction-logic      → map argument structure + sentence frames
3. extraction-style      → build the style corpus: every word and phrase, bundles,
                           frames, style vocabulary, Style Card (+ Lens T glossary)
```

### Academic writing
```
1. meta-writing          → draft sections using My Data + Knowledge + PDF + Web
2. meta-review           → argument review against the reference papers' logic files, then a sentence check
3. meta-styling          → revise draft against the style corpus
4. meta-rewriting        → one-shot style transfer from reference paper
```

### Autonomous research
```
1. agentic-research      → iterative data analysis + literature grounding
2. meta-writing          → write up findings with proper citations
3. meta-review           → review the manuscript's argument, then its sentences
```

---

## Output Structure

```
Knowledge_{topic}/          # Cited knowledge claims
├── index.md
├── Chen2024.md
└── Kim2023.md

Logic_{topic}/              # Structure + logic + frames
├── index.md
└── Weber2021_logic.md

<corpus>/papers/<slug>/     # extraction-style: wordlist.tsv, phrases.tsv,
                            # style-vocab.md, glossary.md, logic.md, card.md, manifest.json

Style_{topic}/              # Style data banks
├── index.md
├── Weber2021_style.md
└── cross_section_matrix.md

Rewrite_{topic}/            # One-shot style transfer output
├── blueprint.md
├── gap_analysis.md
├── rewritten_draft.md
└── session_log.md

Review_{YYYYMMDD_HHMMSS}/  # Draft review reports
├── input.md
├── reviewer_1.md
├── reviewer_2.md
├── synthesis.md
└── improved_draft.md

Research_{topic}/           # Agentic research output
├── world_model.json
├── analysis/
└── report.md
```

---

## Version History

### Unreleased
- Added meta-prompt (2026-12-09) to `metasci_workspace`: prompt vault with five stored
  review prompts (slide copy, 8-gate check, Korean meta-narration, science-report
  precision review, English academic style)
- meta-review 3.0.0 (2026-12-06): split into an argument review and a separate sentence
  check. Argument: reference reviewers plus an outside reader; findings ranked by
  severity before agreement; one action per finding (Revise / Supply / Ask). Sentences:
  one reviewer, no corpus, meaning-preserving edits only (clarity, concision, grammar,
  connectors, term consistency, register). Matching wording to a corpus left to
  meta-styling
- Retired meta-proofreading to `legacy-skills/` (2026-12-06). Its outside-reader persona,
  its no-invention and severity-before-agreement rules, and the argument checks distilled
  from its writing manual moved into meta-review, with the sentence checks distilled
  from the manual's sentence-level chapters. Not carried over: sentence-level candidate
  generation with a judge, reference existence checking (Agent B), the knowledge bank
  with web search, and session save
- meta-styling-hardcore 0.6.0 (experimental): manuscript guards on by default — `stage1`
  FAILs a rewrite that changes the hedge or negation count, adds a booster, merges
  non-adjacent draft sentences or breaks the draft's order (`--impose` restores "impose
  first, report the damage"); frame words locked against swaps, fit re-measured after
  them; lost words by source sentence; Gate 1 on the cutter's `terms.txt` (`brickyard.py` 1.6.0)
- extraction-style-synthesis 1.0.0: corpus-level layer for large corpora — `synthesize.py` recounts every 2–4-gram across papers (k of N by section and venue), sums words, counts stop-list words, parses every frame catalog; section profiles and `style_profile.md` on top. meta-styling 5.2.0 reads it first, takes a target venue, and reports each edit as k of n.
- meta-styling-phrase 0.1.0: phrase-bank styling aimed at adoption — numbered bank rebuilt
  from `data/source/` (`build_bank.py`, substitution tables restored), four-group sweep of
  the whole bank in both directions, `verify.py` proves each borrowed chunk against the bank
  and the revised text, guards content and claim strength, and measures adoption
- Retired Meta_Introduction, meta-rewriting-loop, meta-review-council and
  meta-proofreading-phrasebank to `legacy-skills/` (2026-12-05): none had been used, and
  the writing pack had grown past what the skill listing can show; routes to
  meta-rewriting-loop removed from meta-review and meta-rewriting-antiai
- meta-styling-hardcore 0.2.0 (experimental): brick assembly — ID-only plan, script-built
  text (`brickyard.py` 1.1.0), word layer with claim-strength classes and term protection,
  four isolated workers, word-level trace, copy-run check, meta-styling gates reused
- extraction-style 3.1.0: exhaustive phrase layer (`phrases.py` → `phrases.tsv`, 2–4-word
  n-grams, lexical bundles after Biber et al. 1999 / Hyland 2008, topic flag, Hyland
  function classification); word layer v2 (`wordlist.py`: short words kept, range,
  inflection family, optional spaCy POS); Lens T technical glossary
- Retired extraction-vocab to `legacy-skills/`; meta-review and meta-proofreading read the
  style corpus instead, legacy `_vocab.md` still accepted
- meta-styling 5.1.0: reads the 3.1 count layers (lexical bundles as a comparison
  dimension, wordlist counts and topic boundary, glossary terms); Gate 1 gains a technical-term
  inventory (`preservation_inventory.py` 1.1.0); meta-review/meta-styling boundary stated on
  both sides; v4 leftovers (databank, Mode A/B, candidates, tiers) removed from sibling skills

### v1.0.0
- Renamed `Meta_researcher` → `METASCI`; plugin name `meta-researcher` → `metasci`
- Reorganized skills into four categories: persona, writing (incl. review/proofreading), extraction, research
- Documented persona skills (virgil, beatrice, socrates, picasso, feynman-digest)
- Slimmed feynman-digest; fixed `.claude-plugin/plugin.json` skill paths and removed the dead top-level `plugin.json`

### v0.7.0
- Added meta-rewriting skill (one-shot style transfer pipeline)
- Renamed skills for consistency: extraction-{target} + meta-{action} convention
- Updated all cross-references across skills, CLAUDE.md, and README

### v0.6.0
- Added agentic-research skill (autonomous data-driven scientific discovery)
- Upgraded meta-writing to v0.2.0: My Data/Knowledge separation, universal (non-domain-specific), writing.local.md config, citation-and-verification, Glob support

### v0.5.0
- Added meta-review skill (multi-reviewer draft improvement with four academic writing principles)

### v0.4.0
- Added extraction-logic skill (structure, argument logic, sentence frames)
- Added extraction-vocab skill (exhaustive POS extraction, technical glossary)
- Added CLAUDE.md project instructions

### v0.3.0
- Added meta-styling skill (Mode A extraction, Mode B revision)

### v0.2.1
- Added reference verification to meta-writing

### v0.2.0
- Added meta-writing skill

### v0.1.0
- Initial extraction-knowledge skill

---

## License

MIT

## Author

KKH
