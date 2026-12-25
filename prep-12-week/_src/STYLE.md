# Authoring guide for the interview-prep volumes

Read this whole file before you write. The tooling enforces most of it: run the checks at the end.

## 1. Who this is for

The reader is a senior backend engineer (17+ years, Java and Spring) preparing for senior and staff backend interviews in the
Netherlands. English is a second language, so write plain, short sentences. The documents must be **self-sufficient**: every
question has a complete short answer and a complete detailed answer inside the document, plus external links for going deeper.
The reader will say the short answers aloud, so they must be natural to say.

Today is 23 December 2026. Baselines the reader works with: Java 25 LTS (JDK 27 is out, not LTS), Spring Boot 4.x on Spring
Framework 7, PostgreSQL, Kubernetes. Verify any version-specific claim against an official source before you write it, and say
"since Java 21" and so on when behaviour changed. Never invent a JEP number, API name or version. If you cannot verify a detail,
leave it out or write "(verify)".

British spelling (optimise, behaviour, initialisation). Keep API names and code as they are.
No emoji. No images. No HTML. No tabs. Do not mention the reader, their employers or their projects in technical volumes.

## 2. The rating system (every topic and every question has one)

| Stars | Label | Meaning for the reader |
|---|---|---|
| ★★★ | Must have | Asked in most senior interviews or foundational. Prepare in depth: understand it, code or draw it, say it without notes. |
| ★★ | Should have | Asked often or a likely follow-up. Know the short answer cold and the trade-offs. |
| ★ | Good to have | Differentiator or occasional deep dive. Read once, remember the short answer. |

Rate each question honestly by how likely a senior interviewer is to ask it. In a ★★★ topic about 40% of the questions should be
★★★, 40% ★★ and 20% ★. Do not rate everything ★★★: the rating exists to decide how deep to prepare.
The topic rating is fixed by the catalogue; copy it into `RATING:`.

## 3. File format (one file per topic)

File name = topic ID, for example `JV3.md`, in the folder you are given. Structure, in this order:

```text
# JV3 · Concurrency
RATING: 3
DEPTH: One or two sentences: how likely this is asked, and how deep to go (at least 8 words).

## Notes
(400 to 800 words of study notes, not counting the cheat list: the mental model, key facts, comparison tables,
traps. Use `### Sub-heading` lines to structure it. Paragraphs, bullet lists, tables, code, and callouts.)

EXAMPLE: A short worked example in prose (put code in a fenced block after it).
WATCH: A common mistake or trap.

CHEAT:
- One-line fact the reader should be able to recall (5 to 15 items).
- Another one-line fact.

## Questions
### 1. ★★★ The question, worded the way an interviewer would ask it?
KEYWORDS: volatile, happens-before, jmm, visibility
> **Lead with the answer in bold.** Then one or two plain sentences with the key reason.
> A second short line if needed. Short answer: at most 8 lines, at most 90 words, sayable in 30 seconds.

Detailed answer: explain the reasoning, the trade-offs and how it works. Paragraphs, bullet lists, tables, code.

**A bold-only line is a sub-label inside the answer**
- list items

EXAMPLE: Worked example or what happens in practice.
WATCH: The mistake candidates make, or what to check before saying it in an interview.
SAY: A sentence the reader could say aloud (use sparingly in technical volumes).
SEE: JV3.2, JV3.5
READ: [Official page title](https://docs.oracle.com/...) · [Another source](https://openjdk.org/...)

### 2. ★★ Next question?
...

## Practice
(2 to 4 hands-on exercises with a time box, steps, and a "Done when:" line. A short list is fine.)

## Further reading
- [Title of page](https://example.org/page) - what you will find there, in a few words
- [Another page](https://example.org/other) - description
```

Rules the checker enforces (errors fail the build):
- The heading is `# ID · Title` with a middle dot. `RATING:` is 1, 2 or 3 and equals the catalogue rating. `DEPTH:` has at least 8 words.
- Notes: at least 60 words of prose and a `CHEAT:` list of at least 5 items.
- Questions are numbered 1, 2, 3 without gaps. Each heading has stars (★★★, ★★ or ★).
- Every question has `KEYWORDS:` with at least 3 comma-separated terms (they build the A-Z index; include synonyms and acronyms).
- Every question has a **short answer** (lines starting with `> `) and a **detailed answer** (at least 50 words of prose).
- Further reading: at least 2 links; aim for 4 to 8 authoritative ones. The `READ:` line on a question is optional.
- No headings (`#`) inside an answer. No `TODO`, `TBD`, `FIXME`, `XXX`. Code fences must name a language.
- Meta lines (`KEYWORDS:`, `SEE:`, `READ:`, `PROBLEM:`) are only recognised at the start of a line outside code fences.
- `SEE:` takes IDs of other questions in the same volume, for example `JV3.2`. Use it for cross-references; the answer itself must still stand alone.

Warnings you should also fix: short answer over 90 words, detailed answer over 700 words, duplicate links, code lines over 110
characters, "see above/below" phrases, all questions with the same rating.

## 4. Writing the answers

**Short answer** (the `>` lines). It must stand alone and be correct if the reader memorises only this. Start with the verdict in
bold, then the one or two reasons that matter. No hedging like "it depends" unless you name what it depends on. Do not put code
blocks in it (inline `code` is fine).

**Detailed answer.** Explain how and why, give the trade-offs, show a concrete example, and finish with the trap. For ★★★ questions
add a bold label line **Follow-ups to expect** with 2 or 3 likely follow-up questions and one line each on how to answer.
Typical length 150 to 450 words; code and tables come on top. Do not pad. Every sentence should teach something.

**Callouts.** `EXAMPLE:` for a worked example, `WATCH:` for a trap or common mistake, `SAY:` for words to say aloud. A callout is one
paragraph (it can wrap onto continuation lines). Put code in a fenced block after it, not inside it.

**Tables** are good for comparisons: at most 5 columns, short cells, header row, separator row of dashes.

**Notes** are not a second copy of the Q&A. They give the mental model and the facts a Q&A would assume: definitions, how pieces
fit, a comparison table, the three or four traps. Think "the page you re-read the night before".

**Practice** gives hands-on tasks that could be done in 20 to 60 minutes with only a JDK, Python or bash, each with what to build,
how to check it, and one thing to be able to say afterwards.

**Further reading** links must be real and stable: official documentation, specifications and JEPs, vendor guides, well-known
long-lived engineering articles. Do not link to paywalled pages, forums, AI-generated sites, or URLs you did not open. Use https. No
tracking parameters. No parentheses in URLs.

## 5. Code rules

- Every fenced block names a language: `java`, `python`, `bash`, `sql`, `json`, `yaml`, `xml`, `text`, `console`, `properties`.
- A block that is a **complete runnable program** gets the flag `run`: ```` ```java run ````. The tool compiles and runs it, so it
  must work as written on JDK 25 (Python 3.15, bash 3.2 on macOS). Make it self-checking with `assert` (Java runs with `-ea`),
  Python `assert`, or `[ "$x" = "..." ] || exit 1` in bash. A runnable Java block has exactly one public top-level class, or a
  class named `Main`, with a `main` method, and is free of external dependencies. Snippets that are fragments (no `main`) must not
  carry the `run` flag.
- Use ```` ```java ```` (no flag) for fragments, and ```` ```text ```` for output or pseudo-code.
- `bash linux` means "needs bash 4+ or GNU tools": it is only syntax-checked here (macOS has bash 3.2 and BSD tools). Say in the
  text when a command differs between GNU and BSD.
- Add `slow` after `run` if a block needs up to 120 seconds.
- Keep lines under 100 characters. 4-space indentation. No tabs. Keep each program under about 60 lines.
- Scripts and programs must only touch files they create inside a temporary directory. Never delete, kill or change anything outside it.
- Do not use preview features or external libraries in runnable blocks.

## 6. Problem questions (kind "problems": algorithm problems, katas)

The heading is the problem name plus a one-sentence statement. Add a `PROBLEM:` line right after `KEYWORDS:`:

```text
### 3. ★★★ Longest substring without repeating characters: find the length of the longest substring of a string with no repeated character
KEYWORDS: sliding window, hash map, substring, two pointers
PROBLEM: pattern=sliding window; level=medium; target=25 min; practice=LeetCode 3; 4w=D3
> **Slide a window and remember the last index of each character.** Move the left edge past the previous occurrence when you meet a repeat.
> O(n) time, O(k) space for k distinct characters.

**Problem** ... in your own words, with constraints.
**Examples** ... input and output.
**Approach** ... brute force first, then the improvement and why it works.
**Complexity** ... time and space.
**Java solution**
(a ```java run block: complete program with a main that asserts the examples and two edge cases)
**Python solution**
(a ```python run block with asserts; required for ★★★ problems)
**Edge cases** ... empty input, one element, duplicates, negatives, overflow, and so on.
**Follow-ups to expect** ...
```

`PROBLEM:` keys: `pattern` (required), `level` easy|medium|hard (required), `target` minutes (required), `practice` (optional: where to
practise this problem online, for example `LeetCode 49`), `4w` (optional: the day in the 4-week plan that already scheduled it,
for example `D3`). Write problem statements in your own words; never copy text from a problem site.

## 7. Links, facts and checks before you return

1. Run the structure check and fix every error (and the warnings you agree with):
   `python3 /Users/pk015704/resume-versions/prep-12-week/_src/build/check.py <your files>`
2. Run every `run` block: `python3 /Users/pk015704/resume-versions/prep-12-week/_src/tools/run_code.py <your files>`
3. Check links: `python3 /Users/pk015704/resume-versions/prep-12-week/_src/tools/check_links.py <your files>`
   (a BLOCKED site is fine if you opened the page earlier; remove BAD links or replace them).
4. Re-read your answers as a hostile interviewer would: is each claim true for Java 25, would a senior engineer nod?
5. Report: files written, question counts by rating, any claim you could not verify, any link you removed.

Write only the files you were assigned. Do not edit the tooling or the catalogue. Do not install anything. Use only public web
pages when you look things up, and never put personal information in a request.
