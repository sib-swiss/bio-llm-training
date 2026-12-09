# Presenter notes — Deck 01: Intro & Landscape

**Slot**: 09:00–10:00
**Goal**: put everyone at ease, frame the day, give the "big map" before any code.

---

## Slide 1 — Title (lead)

- welcome


## Slide 2 — logistics

- also set up communication channels
  - chat
  - zoom reactions
  - shared doc

## Slide 3 — Schedule

- Emphasise the rhythm: lecture, then apply the same concept in a notebook.
- Mention nb03b (LoRA) is "bonus but recommended" / nb04 can be done partially — sets expectations.
- Time-box honestly: if a practical runs over, we cut the annexes, not the break.

## Slide 4 — A quick LLM timeline

- This is the "generic LLM" grounding slide 
- 2013 word2vec: prehistory of LLMs. Embedding of words through shallow neural network
- 2014 [attention mechanism](https://arxiv.org/abs/1409.0473)
- 2017 [attention is all you need](https://arxiv.org/abs/1706.03762): transformer
- 2018 
  - Bidirectional encoder representations from transformers (BERT): 110M and 340M params
  - Generative Pre-trained Transformer (GPT1): 110M params
- 2020 GPT-3 : 175B params
- 2022 chatGPT: Reinforcement Learning from Human Feedback

## Slide 5 — Biology & LLM timeline

- adding biological models to the previous slide
- 2015 [bioVec](https://pmc.ncbi.nlm.nih.gov/articles/PMC4640716/)
- 2019 [ESM1](https://www.biorxiv.org/content/10.1101/622803v4)
- 2020 [Bertology meets biology](https://arxiv.org/pdf/2006.15222)
- 2021 [DNABERT](https://academic.oup.com/bioinformatics/article/37/15/2112/6128680)
- 2023 [ESM2](https://www.science.org/doi/10.1126/science.adf2310)

## Slide 6 - Applications of bioLLMs 

Quick showcase of possibilities. Recommend that paper which is excellent
(Liu et al., *Advancing bioinformatics with LLMs…* — Brief. Bioinform. 2026, arXiv 2401.04155; Figure 1).


## Slide 7 — The transformer, in one diagram
- 1-minute slide. Plant ONE mental model: *one block (attention + feed-forward + residuals), stacked deeper* — every layer re-weights each token by what it found relevant.
- Point at the diagram but do NOT open the QKV black box — that's deck 02. Say "refresh the shapes, not the math."
- Bridge forward: "this is the part the next session pulls apart."
- If running late: one sentence on the blocks and move on; it has a deep twin in deck 02.
- https://bbycroft.net/llm

## Slide 8 — BERT (encoder) vs GPT (decoder)
- **The most useful slide of the day** — LO 1 hinges on it. Do not rush.
- Body language that lands: reader = both eyes open (sees the whole sequence); writer = hand over the future (only the past). "Reader vs writer."
- Anchor to the models the course actually uses: readers = ESM-2 / Nucleotide Transformer (nb01/02), writers = ProtGPT2 / Evo (generation, nb04).
- The single takeaway sentence: **encoder → embeddings/classification, decoder → generation.** Enc–dec (T5) deliberately deferred to deck 02 so we don't split attention now.
- Anticipated: "so ChatGPT is a decoder?" → yes, that's the writer side — connects back to the timeline.

## Slide 9 — Tokens - kmers

- Frame: the model is a number-cruncher — no letters, only integers. The tokenizer is the (human) decision of how to chop.

- New idea to plant: **alphabet size forces the chunking choice.** 20 amino acids → trivial one-per-residue; 4 bases → sequences get huge → need k-mers/BPE. Tease "why is a 4-letter alphabet *harder* than a 20-letter one?" and let it sit (answer = length, nb01).
- Keep it a teaser: full tokenizer treatment is deck 02 / nb01 (NT 6-mer vs DNABERT-2 BPE on the same data).
- This slide is intentionally shallow — resist going deep.

## Slide 9 — Tokens - SMILES



## Slide 10 — Attention
- One-liner: *every token looks at every token and learns who matters*. Don't open the QKV box here.
- Use it to set up the constraint that the next-but-one slide resolves: attention is **O(n²)** → "you cannot ask standard attention to read a chromosome."
- Anticipated: "do those attention weights map to biology?" → sometimes (contacts, binding sites), but with real caveats — interpretability is deck 03; here just a careful yes-but.
- If running late: the O(n²) point is the only must-keep; the rest has a deep twin in deck 03.
 
## Slide 11 — Pre-training, then fine-tuning
- This slide **replaces** the old "core trick" + "why does it work" slides: the pretext is free (hide tokens, the rest is the label), pre-training buys knowledge the user pays $0 for.
- The two-stage table is the map of the whole day: morning = use a stage-1 model (embeddings, nb01/02); afternoon = stage-2 fine-tuning (nb03).
- Foreshadow: that's why embeddings transfer (deck 03) and why fine-tuning is cheap (nb03).
- Anticipated: "do I pre-train my own?" → almost never; the table's "days on a GPU cluster" is the deterrent — pre-training from scratch is a research project.

## Slide 12-15 — Beyond the transformer
- Why-first: O(n²) attention hits a wall at chromosome length → these backbones scale near-linearly instead.
- Don't read all five lines. Give the two families: **SSM / Hyena / Mamba** (linear state, HyenaDNA/Caduceus/Evo) and **CNN hybrids** (Enformer → AlphaGenome).
- Hook for people on modest hardware: a long-context model isn't a *bigger* model, it's a *cheaper* one.
- AlphaGenome is the "beyond a pure LM" teaser — sequence + function + signal; it reappears in deck 06's frontier discussion.
- Anticipated: "AlphaFold?" → structure prediction, related but not a sequence language model; one sentence, defer.

## Slide 16 — Model zoo — proteins
- Don't memorise the table; the *families* matter: encoder for embeddings (ESM-2, ProtBERT), decoder for generation (ProtGPT2), multimodal frontier (ESM3), + structure (ESMFold).
- "ESM-2 is the model you run at 11:30 (nb01/02)"; ProtGPT2 is the nb04 preview.
- These link+one-liner rows are exactly the "which model for my problem" cheat-sheet — tell them it's worth screenshotting. (The decision *framework* itself comes back at 16:50, deck 06.)
- Numbers if asked: ESM-2 8M–15B params; ProtTrans trained on UniRef.

## Slide 17 — Model zoo — DNA / genome
- Tie straight back to slide 9: 4-letter alphabet + huge lengths = DNA is the stress test; tokenisation and context length are *the* two decisions.
- HyenaDNA / Evo / Caduceus here are the payoff of slide 12 (beyond-attention architectures meet the length problem).
- Contrast if useful: NT ~50M–2.5B, 6-mer, 1000 Genomes (~850 species).
- Anticipated: "k-mers vs BPE again?" → nb01 runs both on the same sequences; one-line pointer, no live detour.

## Slide 18 — Model zoo — RNA · single-cell · small molecules
- Purpose = show the paradigm is **data-agnostic**: anything you can turn into a token sequence gets a language model.
- single-cell line: "words = genes, the sentence = one cell."
- ChemBERTa/SMILES = the drug-discovery corner; flag it as adjacent to today's protein/DNA focus (nb04 touches SMILES only as prompts).
- Close the zoo on "mixed / multimodal = the current frontier" as the honest state of the field.

## Slide 19 - more models - interesting lists and reviews

