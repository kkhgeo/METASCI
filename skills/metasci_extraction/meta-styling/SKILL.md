---
name: meta-styling
description: >-
  Match an English draft to an extracted style corpus (extraction-style output): compare
  structure, frames, lexical bundles and wording with the reference papers, apply what
  fits, keep every value, citation and technical term. Triggers: "문체 교정", "스타일
  맞춰줘", "톤 맞춰줘", "이 코퍼스로 고쳐줘", "이 카드로 고쳐줘", "style revision",
  "apply style corpus", "apply style card". Not for building a corpus (extraction-style),
  argument review against the same corpus's logic files ("리뷰", "점검", "논증" →
  meta-review), rewriting without a corpus (meta-rewriting), AI-trace removal
  (meta-rewriting-antiai), or Korean prose (meta-rewriting-korean).
allowed-tools: [Read, Write, Edit, Bash, Glob, Grep, AskUserQuestion, Agent]
metadata:
  version: "5.2.1"
---

# Meta-Styling

Revise an English academic draft so that its structure and wording follow a style corpus
that `extraction-style` has already built from reference papers. The corpus is the
evidence; the draft's meaning is fixed. A difference from a reference is an observation,
and it becomes an edit only when it fits the draft's function, its existing content, and
the user's rules.

The default output is one recommended revision with a short report. Alternatives are
offered when the user asks for a comparison or when two supported choices genuinely differ.

## What to read, and when

| File | Read it when |
|---|---|
| `references/revision_guide.md` | Before every run. It is the workflow (§1 input → §6 report). |
| `references/frame-codes.md` | Only while tagging sentence frames (guide §2) or matching a `Z` shape (guide §3). |
| `scripts/quant_check.py` | Execute for selective measurements (`count --items`, `profile`); the shared 1.2.0 helper, unchanged. Read only when debugging. |
| `scripts/preservation_inventory.py` | Execute for Gate 1 (guide §6), with `--glossary`/`--terms` when terms are available. Standalone, no dependencies. Read only when extending the extractor; add a case to `scripts/test_inventory.py` when you do. |

## Division of labor

| Job | Skill |
|---|---|
| Build a style corpus from reference papers | `extraction-style` |
| Count a corpus across its papers and write the section profiles | `extraction-style-synthesis` |
| **Match a draft to an existing corpus** | **meta-styling (this skill)** |
| Force a corpus onto a draft by brick assembly, without fit judgment (experimental, on request only) | `meta-styling-hardcore` |
| Rewrite a paragraph on academic judgment alone, no corpus | `meta-rewriting` |
| Review whether a draft's argument holds, with the same corpus's logic files as evidence; may propose changing a claim. Then check its sentences on principle, without a corpus | `meta-review` |
| Section order and outline | `meta-writing-mapping` |
| Remove AI-writing traces | `meta-rewriting-antiai` (never auto-chained) |
| Korean manuscript prose | `meta-rewriting-korean` |

This skill asks whether the draft's structure and wording match the selected references.
It does not judge whether the argument is good, and it never changes substance. meta-review
reads the same corpus's logic files but asks whether the argument holds, and may propose
changing a claim. meta-review also checks sentences on principle (an ambiguous pronoun, a
wrong connector, one thing under two names, a grammar error) without reading a corpus.
What the reference papers actually do with wording, rhythm, register and terminology is
this skill's alone since meta-review 3.0.0. Route by the user's verb: 문체·스타일·톤 → here; 리뷰·점검·논증·논리 → meta-review. When
both are wanted, run meta-review first and style the accepted text here.

## Inputs

1. **Draft and its section** (Introduction, Methods, Results, Discussion, Conclusions, or a
   report chapter). A working document with notes, ledgers, or a translation mirror is
   normal; only the manuscript prose is measured and revised (guide §1). If the draft
   carries its own style rules, they win over the corpus.
2. **Corpus root** — an `extraction-style` v3.x folder:

```text
<corpus-root>/
├── index.md                    optional
├── style_profile.md            optional; entry file of the synthesis layer when synthesis/ exists
├── synthesis/                  optional; written by extraction-style-synthesis
│   ├── synthesis.json          provenance; `synthesize.py --check` says fresh / stale
│   ├── phrases.tsv words.tsv function-words.tsv frames.tsv frame-summary.tsv
│   │   reporting-verbs.tsv measured.tsv papers.tsv notes.tsv
│   └── profile/<S>.md          one per section: I M R RD D C
└── papers/<slug>/
    ├── card.md                 selected findings and Red Flags
    ├── logic.md                paragraph functions, sentence roles, frames (§C–§F)
    ├── style-vocab.md          reporting verbs, hedges, connectives by section (§C–§D)
    ├── anchors.txt             one anchor phrase per line, for counting only
    ├── phrases.tsv             every 2–4-gram at Freq ≥ 2; bundle, topic, function (3.1)
    ├── wordlist.tsv            every content word × section; academic/other class (3.1)
    ├── glossary.md             technical terms (3.1, only when Lens T ran)
    ├── manifest.json           section scheme, measured rows, provenance
    └── sections/*.txt          counting basis (never body.txt)
```

   The three count layers come from extraction-style 3.1 (manifest schema 1.1.0). An
   older corpus without them still works; the observations that need them are marked
   unassessed.

   Resolve in this order: the path the user gave → a folder matching `*style*corpus*` or
   `Style_*` at or under the working directory → ask. If more than one corpus is found,
   list them and ask; corpora are not interchangeable. If none exists, say that
   `extraction-style` builds one; do not start extraction and do not substitute another
   collection.

Use cached measurements only when the selected papers, target section, counting basis,
and source versions match the current run. A recent modification date alone does not
establish validity. Missing or incompatible caches do not block use of the corpus.

3. **Optional**: a subset of paper slugs; the target venue; a request for alternative
   versions.

**Which papers are used.** Counts and close reading are separate. With a fresh synthesis
layer, wording evidence covers every paper of the corpus and is quoted as `k of n papers
that have this section`. Structure is read closely in two or three papers, chosen by a
stated rule: the user's choice, then the section profile's comparison papers for the
target venue, then venue and section scheme (guide §1). A corpus of up to three papers is
read whole. Without a synthesis layer the run uses the per-paper files of the papers it
reads, and for a larger corpus says that its counts cover only those. A stale synthesis is
not used and is never rebuilt here.

Check the language of the extracted prose, not the raw file. English prose with Korean
notes is in scope. Prose meant to stay Korean goes to `meta-rewriting-korean`.

## How a run works

Each run lives in `<draft-dir>/run/<draft-stem>/<run-id>/` and leaves
`0-draft.prose.txt` (the prose in scope), `review-notes.md` (scope, draft map, evidence,
decisions, gate results), `revision.txt` (manuscript prose only), and `inventory.tsv`
(Gate 1 output), plus `terms.txt` when the draft has technical terms. The guide has the
details; the sequence is:

1. Establish scope, corpus, target venue and the user's rules; check the synthesis layer;
   choose the papers for close reading; announce all of it (guide §1).
2. Tag the draft — paragraph functions, sentence roles, frame codes — and list its
   technical terms in `terms.txt`, **before** opening reference findings (§2).
3. With a fresh synthesis, read `style_profile.md` and the section's
   `synthesis/profile/<S>.md`, and query the corpus tables for counts. Then read the
   pointed sections of each chosen paper's `logic.md` and `style-vocab.md`, and query
   `phrases.tsv` / `wordlist.tsv` / `glossary.md` for bundles, counts and the domain-term
   boundary; record observations with addresses (§3).
4. Decide edit by edit: comparable function, applicable with existing content, within the
   user's rules (§4).
5. Write the revision (§5).
6. Run both preservation gates, then report (§6).

## Rules that do not bend

- **The user's instructions and the manuscript's explicit rules beat the corpus.** A
  conflicting corpus habit is recorded as an unapplied observation, never slipped into
  the revision.
- **Content is preserved, and two gates check it.** Gate 1 is mechanical: from the run
  folder, `python "<skill-dir>/scripts/preservation_inventory.py" --before
  0-draft.prose.txt --after revision.txt --citation-style <author-year|numeric|none>
  --output inventory.tsv [--terms terms.txt] [--glossary <paper>/glossary.md ...]` (exit 0
  PASS, 1 FAIL, 2 BLOCKED; details in guide §6). Gate 2
  is a sentence-by-sentence meaning check. Both must PASS before a revision is
  recommended. A FAIL row may stand only as a `PASS WITH USER-AUTHORIZED EXCEPTION`
  recorded in the notes: the user authorized that exact change before grading, and no
  BLOCKED issue remains. Never relabel the script's output. Consolidating repeated
  references needs that authorization. Why: a measured run satisfied "Figure 2 → Fig. 2"
  by deleting the figure reference, and the wording check read clean.
- **A wording edit has a kind, and each kind has its own test.** A *substitution*
  replaces the draft's wording with another that does the same job: both variants are
  looked up in the draft's section and compared with each other, not with the number of
  papers. An *insertion* adds a word the draft does not have: frequency in the corpus is
  never its reason, an inserted connective is proposed and not applied, an inserted hedge
  or booster is never made. A *consistency* edit matches one of the draft's own wordings
  to another: it is labelled as such and is not corpus evidence. Why: on the first real
  run a `however` was inserted on the strength of "8 of 9 papers use however", and a
  `compared with` was changed on a 2-of-5 venue count for the sake of matching another
  paragraph.
- **Venue-by-section counts come from the script.** `synthesize.py --lookup` prints the
  papers per venue per section. A hand count over `sections/*.txt` is not used.
- **Claim strength is substance.** Changing `proves` to `suggests`, or the reverse,
  changes the claim; it is not a style edit. The same holds for stance bundles: adding or
  removing `it is likely that` changes certainty.
- **Domain words never travel.** A reference's topic-bound words, topic phrases and
  glossary terms describe its subject, not its style. A high paper count does not change
  that: in a single-field corpus topic words occur in every paper. Never import them, and never swap
  the draft's own terms for near-synonyms.
- **Nothing is invented.** Do not add a condition, mechanism, limitation, or decision to
  complete a reference's sentence chain. If it is needed and missing, say so outside the
  manuscript text.
- **Tag first, then compare.** Tagging a draft against a known target manufactures
  matches. Record whether isolation was by a separate worker context or by reading order.
  A follow-up on an already-compared draft is the one exception, and it is disclosed.
- **Evidence has a scope.** Always report the papers read closely and the number of
  papers the counts cover. Each applied edit states its support as `k of n`. Two thirds of
  the section's papers or more is a habit of the corpus; between one third and two thirds
  is a split and is settled by the target venue or the user, not by the reviser; below
  that it is a choice of the papers that make it. With N≤2, applied structural habits are
  labelled as choices observed in those papers, not as a norm. A
  measured zero is strong evidence of absence in the passage counted; a missing file or a
  failed search is not evidence. No metric bands and no hedge quotas.
- **Frame codes are fixed; function labels are not.** One primary A–L code per sentence,
  `Z` with a named shape for the rest. Paragraph-function and sentence-role labels may be
  extended.

## Output

The report is written in the user's language and contains, in this order: the papers
read closely and how they were chosen, the papers the counts cover, target venue, section
mapping, and analysis method; the main edits with their kind and evidence; the complete
recommended revision (or the original, if nothing was warranted); proposed insertions,
which are not in the revision; unapplied choices and open questions; the two gate results and what was actually inspected. Preserved citations
are not thereby verified against their sources.

## Gotchas

- The language check on a raw working document can return `ko` when Korean notes surround an
  English manuscript. Check `0-draft.prose.txt`.
- `find*` does not match `found`. Inspect wildcard hits; a count does not tell a reporting
  verb from another use of the word.
- `body.txt` includes the abstract; counts use `sections/*.txt`.
- `anchors.txt` stores no Singleton/Recurrent status; `logic.md` §E.5 does. A
  `phrases.tsv` bundle is recurrent by construction (Freq ≥ 2, range ≥ 2).
- `wordlist.tsv` omits the frozen stop list — `however`, `thus`, `therefore`, `may` and
  other function words. Their absence there is not a zero; count them with
  `quant_check.py` on `sections/*.txt`. Likewise a phrase missing from `phrases.tsv` may
  still occur once.
- `style-vocab.md` §C subsections are organised differently between extractions; find
  them by name (*Reporting verbs*, *Hedges*, *Lexical bundles*), not by sub-number.
- `logic.md` can be large. Read the sections the guide's table points to. Its exhaustive
  frame catalog does not imply exhaustive sentence-role analysis; role chains may cover
  only representative paragraphs. Treat unrecorded roles as unassessed.
- A roadmap sentence ("this paper is organized as follows") and a local signpost are
  different features; one card flags the first and uses the second.
- Never run counts or the inventory on a file that carries a metadata header; the digits
  in `EDIT-3` would be counted.

## Error handling

| Situation | Response |
|---|---|
| No corpus found | Ask for the path; explain that `extraction-style` builds one; never start it |
| Several corpora found | List them and ask |
| No synthesis layer | Normal; work from the per-paper files of the papers read. For a corpus of more than four papers, say that counts cover only those and that `extraction-style-synthesis` builds the layer |
| Synthesis layer stale (`--check` exit 1) | Do not use its tables or profile; say so; work from the per-paper files. Never rebuild it here |
| `synthesize.py` not found for the check | Compare `synthesis.json` → `papers` with the folders under `papers/`; if they differ, treat as stale |
| Mixed-venue corpus, no target venue stated | Ask once; with "none", use corpus-wide counts and report venue splits as unapplied choices |
| Draft's section absent from the corpus scheme | Use an explicitly documented fusion (`manifest.prep.detection_notes` or a source heading) and disclose it; otherwise omit section-dependent judgments |
| `logic.md` missing for a paper | Use only lexical or absence observations actually supported by the remaining files; mark structural comparisons unassessed |
| Draft very short | Still do the qualitative comparison; skip only measurements that need length |
| Korean draft or corpus | Stop; point to `meta-rewriting-korean` |
| An edit would change a claim or its certainty | Not applied; explained in the report |
| Gate 1 FAIL | Restore unapproved changes and rerun; for previously authorized changes, retain raw FAIL and use the exact-row exception adjudication above |
| Gate 1 BLOCKED | Inspect the notation, extend the extractor with a regression example, and rerun; keep BLOCKED until resolved. Manual inspection does not replace the machine check |
| Isolated workers unavailable or not authorized | Run sequentially in the guide's order; record "isolation by ordering" |

## Usage examples

```
> "내 Methods 초고를 SCI_kkh 코퍼스로 문체 교정해줘"
> "kim-2015 카드 하나만 써서 Discussion 맞춰줘"
> "이 절을 코퍼스에 맞추되, 비교안도 하나 보여줘"
```

---

**Version**: 5.2.1 (2026-12-08) — from the first run on a real draft (SCI_high, a
Results section for Science Advances): substitution, insertion and consistency edits are
told apart and tested differently; venue-by-section counts come from `--lookup`; a
*Proposed insertions* block joins the report.
**5.2.0** (2026-12-08) — reads the corpus synthesis layer of
`extraction-style-synthesis` first when it is fresh, so wording evidence covers every
paper of a large corpus; close reading is limited to two or three papers chosen by a
stated rule; target venue is an input; each edit reports its support as k of n.
**Previous**: 5.1.0 (2026-11-25) — reads the extraction-style 3.1 count layers: lexical
bundles from `phrases.tsv` become a comparison dimension weighed by Hyland function,
`wordlist.tsv` supplies measured counts and the topic boundary, `glossary.md` and the
draft's `terms.txt` feed a new term inventory in Gate 1; the boundary with meta-review is
stated on both sides; dropped triggers restored.
**Earlier**: 5.0.0 (2026-09-14) — one diagnosis-led revision replaced the A/B/C
candidates; confidence tiers, metric bands, and the stage-file contract retired; two
preservation gates and evidence-scope reporting made mandatory.
**Companions**: `references/revision_guide.md` 5.2.1, `references/frame-codes.md` 5.0.0,
`scripts/preservation_inventory.py` 1.1.0, `scripts/quant_check.py` 1.2.0 (shared, unchanged).
**Consumes**: `extraction-style` v3.x corpus; the count layers need 3.1; optionally the
synthesis layer of `extraction-style-synthesis` 1.x.
**Status**: the synthesis path was run once end to end on a real draft under 5.2.0
(three Results paragraphs, both gates PASS, every reported count reproduced with
`--lookup`). The 5.2.1 rules that came out of that run have not themselves been run. The Gate 1 extractor was validated on
the SCI_kkh corpus (both papers, nine section files: identical texts pass; a deleted panel
range, citation, isotope identifier, and a changed value each fail); the 1.1.0 term
inventory is covered by regression tests only. Inspect its keys for notation it has not
seen; a PASS is mechanical, not semantic.
