---
marp: true
theme: default
paginate: true
footer: "SIB · Biological LLMs for Bioinformatics · 11 Dec 2026"
style: |
  .columns {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 1.5rem;
    align-items: start;
  }
  .columns img {
    width: 100%;
    height: auto;
    object-fit: contain;
  }
---
<!-- class: lead -->
<!-- _class: lead -->

# Biological Large Language Models for Bioinformatics

**From reading sequences to writing them**

Wandrille Duchemin · Swiss Institute of Bioinformatics
11 December 2026

---

# Logistic

- **[ELIXIR Code of Conduct](https://elixir-europe.org/events/code-of-conduct)**
- **Questions**: type in the chat at any time or raise hand
- **Breaks**: coffee ~10:30 & ~15:15, lunch 12:00-13:00
- **Materials**: all slides + notebooks in the [GitHub repo](https://github.com/sib-swiss/bio-llm-training)


---

# Schedule

| Time | What | Hands-on |
|------|------|----------|
| 09:00 | Intro & landscape  | *you are here* |
| 10:15 | Tokenization & architectures |  nb01 |
| 11:30 | Embeddings & attention | nb02 |
| 13:45 | Fine-tuning (full + LoRA *if we have the time* ) | nb03 / nb03b |
| 15:45 | Generative protein LLMs | nb04 |
| 16:50 | wrap-up |  |


---

# A quick LLM timeline

![w:1100](../images/llm_timeline.svg)


---

# A quick LLM timeline - with biological sequences

![w:1100](../images/llm_timeline_with_bio.svg)

> Biological models follow the advances in LLMs

---

# Applications of bioLLMs 

![h:450](../images/Liu2025_fig1.png)

Figure 1 from [Liu *et al.* 2025 arXiv](https://arxiv.org/pdf/2401.04155)

---

# Transformer

![bg right:50% h:500](../images/transformer_architecture.png)

Encoder + Decoder
<br>
Tokens → 
embeddings (+ position) → 
**N identical blocks** (self-attention +
feed-forward, with residual connections) 


https://bbycroft.net/llm

---

# BERT (encoder) vs GPT (decoder)

<style scoped>table{font-size:15px;}</style>

<div class="columns">
<div>

![h:150](../images/encoder_decoder_variants.png)

![h:250](../images/MLM_vs_next_token.svg)

</div>
<div>

| | **Encoder** (BERT-way) | **Decoder** (GPT-way) |
|---|---|---|
|  | both sides — bidirectional | only the past (causal) |
| task | mask & fill the blanks | predict the next token |
| Use it for | embeddings, classification, per-position scores | **generation** |
| In biology | ESM-2, Nucleotide Transformer | ProtGPT2, Evo |

</div>
</div>


---

# Tokens 

The model only ever handles **integers**; a tokenizer slices the sequence into chunks first.

<div class="columns">
<div>

- **Proteins** → one token per amino acid (a 20-letter alphabet)
- **DNA / RNA** → per base, *k*-mers, overlapping or not
- **Small molecules** → SMILES characters
- **single cells** → a vocabulary of gene expressions

</div>
<div>

![h:200](../images/kmer_split.png)

</div>
</div>

---

# Tokens 

The model only ever handles **integers**; a tokenizer slices the sequence into chunks first.

<div class="columns">
<div>

- **Proteins** → one token per amino acid (a 20-letter alphabet)
- **DNA / RNA** → per base, *k*-mers, overlapping or not
- **Small molecules** → SMILES characters
- **single cells** → a vocabulary of gene expressions

</div>
<div>

![h:400](https://upload.wikimedia.org/wikipedia/commons/0/00/SMILES.png?utm_source=en.wikipedia.org&utm_campaign=imageinfo&utm_content=original)

</div>
</div>



---

# Attention


<div class="columns">
<div>

![w:350](../images/attention_01.png)


</div>
<div>

![w:400](../images/attention_02.png)

![h:50](../images/attention_dna.png)

</div>
</div>


Each token sends a *query*, matches it against every *key*, and blends the matching
*values* — a learned, weighted summary of whichever tokens matter. 

**multi-head** : different summaries in parallel.

> Attention is what lets these models "read context". Its O(n²) imposes a limit on context size.

---

# Pre-training, then fine-tuning

![h:450](../images/Liu2015_fig3_fragment.png)

extract from Figure 3 from [Liu *et al.* 2025 arXiv](https://arxiv.org/pdf/2401.04155)


---
<!-- fit -->

# Beyond the transformer


<style scoped>table{font-size:20px;}</style>

| Model | Reference |  |
|---|---|---|
| **HyenaDNA** '23 | [Poli et al.](https://arxiv.org/abs/2306.15794) | Hyena (long-convolution) operator, single-nucleotide tokens, ~1M-base context |
| **Caduceus** '24 | [Schiff et al.](https://arxiv.org/abs/2403.03234) | bidirectional **Mamba** state-space model for DNA |
| **Evo** '24 | [Nguyen et al.](https://www.science.org/doi/10.1126/science.adk6187) | StripedHyena + nucleotide BPE, genome-scale modelling & design, 7B |
| **Enformer** '21 | [Avsec et al.](https://www.nature.com/articles/s41592-021-01252-x) | dilated-CNN + attention hybrid: long DNA → gene expression |
| **AlphaGenome** '25 | [Avsec et al.](https://www.nature.com/articles/s41586-025-09012-9) | U-Net CNN + transformer: 1 Mb DNA → thousands of functional signals |


---
<!-- fit -->

# Beyond the transformer - Hyena / Mamba

Repeatedly apply fast linear operations to the input (instead of the quadratic attention).

Use concepts from convolution and signal processing.

[mamba visual guide](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-mamba-and-state)

![h:150](https://hazyresearch.stanford.edu/static/posts/2023-06-07-hyena-safari/hyena_op.png)
from the [hazy research blog](https://hazyresearch.stanford.edu/blog/2023-06-08-hyena-safari)

[another Hyena operator explaination](https://huggingface.co/learn/computer-vision-course/en/unit13/hyena)

---
<!-- fit -->

# Beyond the transformer - hybrid CNN + transformer

![](https://stanford.edu/~shervine/teaching/cs-230/illustrations/architecture-cnn-en.jpeg)

Use convolutional layers to capture dependencies while reducing dimensionality

Then use attention mechanisms and transformers blocks on the compressed/richer representation produced by the CNN.

---
<!-- fit -->

# Model list - proteins

<style scoped>table{font-size:20px;}</style>

| Model | year | nature |  |
|---|---|---|---|
| [**ESM-2/ESMFold**](https://www.science.org/doi/10.1126/science.ade2574) (Meta) | 2023 | encoder | masked LM, 8M–15B params; protein embedder / sequencer folder |
| [**ProtBERT / ProtT5**](https://arxiv.org/abs/2007.06225) (ProtTrans) | 2021 | encoder / transformer | trained on UniRef; text-style pipeline, strong embeddings |
| [**ProtGPT2**](https://www.nature.com/articles/s41467-022-32007-7) | 2022 | decoder | generates plausible new protein sequences |
| [**ESM3**](https://www.science.org/doi/10.1126/science.ads0018) (Meta) | 2025 | multimodal | reasons over sequence ↔ structure ↔ function |


---
<!-- fit -->

# Model list - DNA / genome

<style scoped>table{font-size:20px;}</style>

| Model | year | nature |  |
|---|---|---|---|
| [**DNABERT-2**](https://arxiv.org/abs/2306.15006) | 2023 | encoder | BPE tokeniser, multi-species genomes, small & fast |
| [**Nucleotide Transformer**](https://www.nature.com/articles/s41592-024-02523-z) | 2025 | encoder | 6-mer tokens, trained on 1000 Genomes across 850+ species (InstaDeep) |
| [**HyenaDNA**](https://arxiv.org/abs/2306.15794) | 2023 | hyena, no attention | single-nucleotide, million-base contexts |
| [**Evo2**](https://www.nature.com/articles/s41586-026-10176-5) | 2026 | stripped hyena, decoder | genome-scale sequence modelling and design |
| [**Caduceus**](https://arxiv.org/abs/2403.03234) | 2024 | bidirectional mamba encoder | long-range DNA regression & embedding |


---
<!-- fit -->

# Model list - RNA / single-cell / small molecules

<style scoped>table{font-size:20px;}</style>

| Domain | Models |
|---|---|
| **RNA** | [RNA-FM](https://github.com/ml4bio/RNA-FM) : foundation models (encoders) trained on many coding/non-coding RNA sequences  <br> [RNABERT](https://academic.oup.com/nargab/article/4/1/lqac012/6534363) : encoder for ncRNA structure/function |
| **Single-cell** | [scBERT](https://www.nature.com/articles/s42256-022-00534-z), [scGPT](https://www.nature.com/articles/s41592-024-02201-0), [Geneformer](https://pmc.ncbi.nlm.nih.gov/articles/PMC10949956/) : gene/cell embedding and annotation |
| **Small molecules** | [ChemBERTa](https://github.com/miservilla/ChemBERTa) : encoder fo SMILES, for property prediction in drug discovery |

---
<!-- fit -->

# more models - interesting lists and reviews

<style scoped>p{font-size:20px;}</style>
<style scoped>ul{font-size:20px;}</style>
<style scoped>ol{font-size:20px;}</style>

[Advancing bioinformatics with large language models: components, applications and perspectives. Liu et al. 2025](https://europepmc.org/article/med/38259343) the whole article is excellent


[Large Language Models in Genomics — A Perspective on Personalized Medicine. Shahid et al 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12108693/) see their table 2 (model list)


[Large language models and their applications in bioinformatics. Sarumi & Heider 2024.](https://spj.science.org/doi/10.1016/j.csbj.2024.09.031) see table 1 (model list), fig 1 (model list)

[A comprehensive survey of genome language models in bioinformatics. Shu et al. 2026](https://europepmc.org/article/MED/41537311) focused on genome LLM, more in depth on tech details 
 * see table 2 for benchmark and associated top model
 * see table 3 representatvie gLM (with tech details, number of params, ...)


[Protein-LLM-Survey](https://github.com/Yijia-Xiao/Protein-LLM-Survey) last updated 2025
