# Working in this repository

Research notes towards Zilber's quasiminimality conjecture for ℂ_exp. The conjecture is open;
nothing here proves or refutes it. The notes are long (about 20 000 lines), so do not read them
whole.

## How to start a session

1. Read `MISSING.md`: what is still missing for a proof. Pick work from it.
2. Read the relevant part of `ROADMAP.md`: the strategy and the status of each class.
3. To find a statement, look it up in `INDEX.md` (name, label, file, line), then read only that
   part of the note, for instance with `sed -n 'START,ENDp' FILE` or a ranged Read.
4. To find where something is used, grep: statements are blockquotes that start with
   `> **Lemma NAME`, `> **Theorem NAME`, and so on (`grep -n "^> \*\*Lemma TC" combined/*.md`).
   A name is unique; check `INDEX.md` before choosing a new one.

`README.md` has a one-line description of every note.

## Rules for keeping the repository usable

**MISSING.md is the single list of gaps.**
* In the same commit as any result that proves, refutes, narrows or opens a gap, update
  `MISSING.md`. Delete what is closed. Say what is left, in plain terms, with a pointer to the
  precise statement.
* If the gap is also an item of a precise residue list (`combined/ASSEMBLY_E1.md` §3,
  `combined/ASSEMBLY_E2.md` §§3, 3a, 4.2), update that item too.
* If a class of varieties changes status, update the table in `ROADMAP.md` §7.0.
* Do not start new gap lists in other files; point to `MISSING.md` instead.

**Write the current state, not the history.**
* When a statement is superseded, rewrite or delete the old text. Do not strike it through, and
  do not add "*Since then:*", "*Correction:*", "first version" or "Superseded" notes. Git keeps the
  history; put the reason in the commit message.
* When a statement turns out to be wrong, fix it in place, lower its label if needed, and say
  so in the commit message and, if the error matters to a reader, in one sentence of the note.
* Keep each note a mathematical document: statements, proofs, remarks, numerics.

**After adding, renaming or moving statements**, run `python3 tools/index_results.py` and commit
the new `INDEX.md`.

## Mathematical conventions

* Labels: [lit] published; [L] checked in Lean (no `sorry`, standard axioms only); [P] a
  written-out proof here, not checked by an outside expert; [P, Gal] [P] using Gallinaro's
  Theorem 8.8; [C] open or conjectural; [N] numerical evidence only.
* Never upgrade a label without a complete proof. Never claim a proof or refutation of the
  conjecture, or a counterexample to EAC, without rigorous verification. Report negative
  findings honestly.
* A new statement is a blockquote: `> **Lemma NAME (short title) [P].** ...`, followed by
  `*Proof.*` and the proof, ending with ∎.
* Numerical checks go in `combined/num/NAME_check.py`, with the output `NAME_check.out` produced
  by running the script. Each supports a stated finding and is described in §5 of the note it
  checks (or in a remark). Throwaway experiments go in the session's scratchpad, not here.

## Style and git

* Markdown lines at most 100 characters, except table rows. Escape `|` inside table cells.
* Commit straight to `main`, one commit per topic, then pull with rebase and push. Do not open
  pull requests unless the user asks.
* Use Python 3 with numpy and mpmath for numerics. The Lean project builds with
  `cd lean && lake exe cache get && lake build`; it is not needed for the notes.
