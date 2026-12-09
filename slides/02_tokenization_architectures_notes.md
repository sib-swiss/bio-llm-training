# Presenter notes — Deck 02: Tokenization & Architectures

**Slot**: ~10:15–10:50 (35 min, then straight into nb01). 18 content slides → ~2 min/slide.
**Goal**: LO 1 groundwork — the architecture/objective vocabulary the rest of the day reuses.
**Tone**: this audience knows transformers exist; we refresh, we do not teach backprop.

---

## Slide 1 — title

## Slide 2 — What is a tokenizer?
- Ground the abstraction with one concrete before/after line.
- Special tokens: mention `[CLS]` will pay off in deck 03 (pooling) and nb03 (classification head reads it) — plant it.
- Anticipated: "where do special tokens come from?" → in the vocab file/`special_tokens_map` of the checkpoint — never invent your own.

## Slide 3 — Proteins: the easy case
- Punchline: "protein tokenization is a solved, boring problem" — it's boring precisely because the alphabet is 20.
- The `s`/`c`/`X` aside: esm tokenizer lower-cases unknown chars; decoding shows the loss. If someone asks: `unk_token` behavior.

## Slide 4 — DNA: small alphabet, big problem
- Counter-intuitive hook: "paradox — a *smaller* alphabet is the harder input."
- The 300 bp / 100 kb table is the whole motivation for every DNA trick in this course; do not rush it.

## Slide 5-6 — k-mer tokenization
- Run the worked example on the board/typing with the room: cut `ATGCGTACGTAA` into two 6-mers together.
- 4⁶ = 4096 — ask rhetorically: "why not k = 10?" → 1M-entry vocab, mostly never seen → the answer is in the room ("too sparse").
- The frame question: real limitation (a motif split across the frame offset is invisible); DNABERT papers accept it, stride variants exist.

## Slide 7-8 — BPE
- Emphasise: in BPE *the corpus chooses* the vocabulary; in k-mers *we* choose (fixed-size chunks).
- Comparison table = exam question. If pressed on which is better: no universal answer; BPE adapts, k-mers are simple/fast and are what nb03 fine-tunes.
- Footnote only if asked: byte-fallback for unseen chars, why "byte-pair" (originally bytes).
