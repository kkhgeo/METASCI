# Profile guide — Stage 2

Stage 1 left tables in `<corpus>/synthesis/`. Stage 2 turns them, together with the
papers' own analyses, into one profile file per section and one entry file. The reader of
these files is `meta-styling`, at the moment it has a draft section in front of it and
must decide which of the corpus's habits fit. Write for that reader: what the papers do in
this section, how many of them, where to look.

## 1. Sections to profile

Read `synthesis.json` → `sections.papers_with`. A section with three or more papers gets
`synthesis/profile/<S>.md`. `R` and `RD` are separate files. A section with fewer papers
gets one paragraph in `style_profile.md` that names the papers and says the count is too
small to describe a habit.

## 2. One worker per section

Launch all section workers in one response. Give each:

- the corpus root, its section ID, and the list of papers that have the section (from
  `papers.tsv`: the `<S>_tokens` column is non-empty);
- this guide's §3 to §5;
- nothing about what the other sections found.

A worker reads, in this order:

1. **Tables, filtered to its section.** Never load a table whole.

   | Table | Filter |
   |---|---|
   | `papers.tsv` | all rows (small) |
   | `frame-summary.tsv` | `section = S` |
   | `frames.tsv` | `section = S`; read by `family`, then by `code`; this is the bulk of the reading |
   | `phrases.tsv` | `topic = no`, `nested_in` empty, `<S>_papers ≥ 3` (≥ 2 when the section has fewer than six papers), sorted by `<S>_papers` |
   | `function-words.tsv` | all rows, the `<S>_papers` and `<S>_count` columns |
   | `words.tsv` | `general` not empty, `<S>_papers ≥ 3`; then scan the unclassified rows at high `<S>_papers` for stance, hedge and reporting words no list covers |
   | `reporting-verbs.tsv` | rows with a count in column `S` |
   | `measured.tsv` | `section = S` |
   | `notes.tsv` | all rows; keep those that concern this section |

2. **Each paper that has the section.** Headings differ between extractions; find them by
   name, not by number.

   | File | Part |
   |---|---|
   | `card.md` | *L. Frames & Structure* (the section architecture and the frames chosen for this section); *Red flags* |
   | `logic.md` | §B structure map (this section's paragraphs); §C inter-paragraph logic, this section's block; §D the representative paragraph of this section, if there is one; §F notable observations |
   | `style-vocab.md` | §C entries that give a count for this section; §D cross-section observations |

   Do not read `body.txt`, the whole `logic.md`, or §E (the frame catalog is already in
   `frames.tsv`).

A worker returns only the path of the file it wrote and a five-line summary.

## 3. Layout of `synthesis/profile/<S>.md`

Keep the headings and their order. Leave a heading in place with "not assessed" and the
reason when there is nothing to say.

```markdown
# <Section name> — <corpus> (k of N papers)

> Built <date> from synthesis <synthesize_version>. Papers: <short ids>.
> Counts are papers unless a line says otherwise. Evidence: table rows in
> `synthesis/` and `<paper> P#-S#` addresses in `papers/<slug>/logic.md`.

## 1. Scope
Papers that have this section, by venue. Total tokens and frames. What this section is in
these papers (for RD: fused; for M: printed last in which papers). Text-layer caveats that
affect counts here.

## 2. Architecture
How the section is built, paragraph by paragraph.
- **Opening**: what the first paragraph does, by type, with counts and papers.
- **Sequence**: the orders of paragraph functions that recur, each with its count and the
  papers that follow it.
- **Closing**: what the last paragraph does.
- **Length and subheadings**: paragraphs per section as a range with the papers at each
  end; whether subheadings are used and of what kind.

## 3. Sentence frames
From `frame-summary.tsv` and `frames.tsv`.
- The families present in two thirds of the papers or more, with `papers/of` and the
  share spread (min, median, max).
- For each such family, the codes that carry it and two or three templates from different
  papers, each with `<paper> P#-S#`.
- Named shapes (the `shape` column) that recur across papers under different names: group
  them, say what the shape does, list the papers.
- Families that are absent or rare here.

## 4. Wording
- **Bundles by function** (research / text / participant): phrase, `<S>_papers`, total
  papers. Only `topic = no`.
- **Reporting verbs**: which verbs appear in this section in how many papers, and what
  they are reserved for where the papers agree.
- **Modals and hedges**: from `function-words.tsv`, with papers and zeros.
- **Connectives**: the same.
- **Self-mention**: `we`, `our`, `this study`, with papers.
- **General words** that concentrate in this section: `general = academic` or
  `phrasal`. Unclassified words (empty `general`) only when they are subject-independent
  (*notably, robust, reveal*), each marked "unclassified by list".

## 5. Absences
What the papers do not do here, each with what was counted and in how many papers it is
zero. Red flags that several manifests share.

## 6. Splits
Where the papers divide: by venue, by fused or separate sections, by year, or with no
visible cause. Each split names its sides and the papers on each. A split is a choice for
the author of the draft, not a tie to break here.

## 7. Comparison papers
Two or three papers to read closely when styling this section, and why each: the venue it
stands for, the clarity of its architecture, the quality of its text layer. Where the
venues differ, one paper per major venue. Also name papers to avoid for this section and
why (heavy figure-text contamination, an untypical scheme).

## 8. Not assessed
What the tables or the papers could not answer.
```

## 4. Rules for every line

- **Denominator on every count.** `12 of 17`, or `5 of the 8 Science Advances papers`.
  The denominator is the number of papers that have this section, not N.
- **Thresholds for the word "habit".** Two thirds or more of the section's papers: a
  habit of the corpus. One third to two thirds: a split, and it goes in §6. Under one
  third: it belongs to the papers that do it. With fewer than six papers in the section,
  call nothing a habit; give the counts.
- **No mean.** A rate is given as its per-paper values or as min, median, max with the
  papers at the ends. Never write a figure a draft should reach.
- **A zero names its basis.** `nevertheless: 0 in 14 of 17, body sections`. If the
  corpus `index.md` records a text-layer defect that hides the word, say the zero is not
  established.
- **Templates are evidence of a type.** Quote the abstracted template from `frames.tsv`,
  never the original sentence, and never as wording to reuse.
- **No topic vocabulary** in §4, whatever its count. If a topic phrase shows how a slot
  is filled, describe the slot. A word with empty `general` is unclassified, not
  automatically topic: hedges and stance adverbs such as *likely* (phrasal) and *notably*
  (unclassified) belong in §4.
- **Name the papers with `--lookup`.** The tables give paper counts. For the papers on
  each side of a split, or the papers where a word is zero, run
  `synthesize.py <corpus> --lookup "<word or phrase>"` and do not recount by hand.
- **Check before writing.** Open the table row behind each number. A count remembered
  from a card is not a count.
- **Disagreement between a card and a table** is reported in §8 with both values; the
  table is used.
- English, plain sentences, no praise of the papers.

## 5. What the orchestrator checks

For each returned profile file:

1. Run `scripts/check_profile.py <corpus-root>`. It checks every quoted template and
   address against `frames.tsv`, every `CODE: k of n` and family count, and every
   `` `word` k of n `` it can match to a table. Read each `DIFF`: some are counts scoped
   to a venue, the rest are errors to correct.
2. The script does not see the architecture claims (§2), which come from `logic.md`.
   Open three of them per file in the papers.
3. Confirm no `topic = yes` phrase is listed in §4, and that each unclassified word there
   is marked as such.
4. Confirm §7 names papers that exist in the section and gives a reason for each.
5. Confirm no sentence states a target value.

`check_profile.py` writes `synthesis/profile/check.json`: the date, and for each section
file how many claims were checked and how many differed. Rerun it after every correction,
so that the recorded result is the one for the files as they stand.

## 6. `style_profile.md`, the entry file

Written by the orchestrator after the section files pass. Fixed layout:

```markdown
# Style Profile: <corpus>  (N papers)

> Synthesis built <date> · synthesize.py <version> · extraction-style <versions>.
> Freshness: run `synthesize.py <corpus> --check`. A stale profile is not used.
> Papers: <slugs>.

## How to use this layer
Four lines: tables for counts, section files for habits, comparison papers for close
reading, per-paper folders for evidence.

## Papers
The `papers.tsv` columns a reader needs: short id, venue, year, scheme, fused R.

## Corpus-wide habits
Things that hold in two thirds of the papers or more in every body section, with counts.

## Corpus-wide absences
Measured zeros that hold across the corpus, with counts.

## Venue splits
One line per dimension on which the venues differ, with each venue's count.

## Comparison papers by section
A table: section × venue → papers, copied from each section file's §7.

## Sections
Links to `synthesis/profile/<S>.md`; one paragraph for each section with fewer than
three papers.

## Limits
Text-layer defects, sections that are different objects in different papers, anything a
section file listed as not assessed that matters corpus-wide.
```

The entry file repeats no table and no section file. It points.
