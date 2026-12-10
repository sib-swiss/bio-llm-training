# Presenter notes — Deck 03: Embeddings & Attention

**Slot**: ~11:30–12:00 (30 min, then nb02 until lunch). 15 slides → ~2 min/slide.
**Goal**: LO 2 + LO 3 — the single most immediately-transferable skill of the day
(embeddings as features). Guard 25 min for the hands-on; skip slides if needed.

---

## Slide 1 — Part divider (lead)

## Slide 2-3

basic slide from the first presentation, just intended as a refresher

+ use the visualization to help them understand the math behind it and convey the intuition.

## Slide 4

BERTology meets Biology.

The meaning behind attention is constructed / deducted from analysis.

left: fig4: att to prop averaged for each head per layer
right fig1: attention in head 12-4 abd 7-1

## Slide 5 attention take-home

mention the bottleneck

- Must mention `attn_implementation="eager"` — the default flash/sdpa implementations do NOT return attention weights (a silent failure nb02 already guards; the error otherwise is confusing).



## Slide 6 — What is an embedding?
- "You cannot name the axes" is freeing for this audience — no interpretability burden, just distances.
- Analogy that lands: "Google Maps for protein space: the numbers mean nothing, the distances mean everything."
- Anticipated: "how many dimensions?" → today 320 (small ESM); 1 280 (650M), 2 560 (15B) — more is not better per se (deck 06).


## Slide 7 — Two resolutions table
- Residue-level via MASK logits = "what would the model put here?" → mutation effects without training. Connects to slide 7 of deck 06 (zero-shot variant effects).
- Sequence-level = what the classification in nb02/nb03 consumes.

## Slide 8 — Pooling
- Say the mean-pooling-evidence finding once, with the Nat Commun link (deck 06 lists it) as "not gospel, one benchmark, but the default is mean for good reason".
- Why [CLS] may underperform in biology: encoders only *optionally* give [CLS] a summarising role during pre-training — BERT trained a next-sentence task to make it matter; ESM/DNABERT did not.

## Slide 9-10 — viz

## Slide 11 application

## Slide 12 limits of gLM embeddings?


## Slide 15 — Transition → nb02 (lead)
- The numbered three map 1:1 to notebook sections; tell them exercises 1–3 (classification & attention) are core, annex (human-language attention) is dessert.
- Heads-up pitfall: in exercise 3, layer/head/query sliders — the *interesting* heads are rarely layer 0 head 0; encourage browsing 20–30 before concluding.
