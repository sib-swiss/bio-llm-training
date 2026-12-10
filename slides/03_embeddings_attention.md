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
<!-- _class: lead -->

# Part 2

# Embeddings and attention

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
*values*.

This yields a **learned**, weighted summary of whichever tokens matter. 

**multi-head** : different summaries in parallel.

> Attention is what lets these models "read context". Its O(n²) imposes a limit on context size.

---

# Attention - explained?

![h:250](../images/Liu2015_fig2d.png)

[LLM in 3D](https://bbycroft.net/llm)

[illustrated-transformer](https://jalammar.github.io/illustrated-transformer/)

[detailed-explanation-of-self-attention-in-simple-words](https://medium.com/@manindersingh120996/the-detailed-explanation-of-self-attention-in-simple-words-dec917f83ef3)

---

# [BERTology meets Biology](https://arxiv.org/abs/2006.15222)

<style scoped>p{font-size:20px;}</style>

<div class="columns">
<div>

![h:500](../images/Vig2021_fig4.png)

</div>
<div>

![h:350](../images/Vig2021_fig1.png)

Measured the "attention-to-property" alignment:

How often high attentions correspond to a physical property between 2 tokens, or to the property of 1 token.


</div>
</div>


---

# Attention - take-home

- key mechanism to let the model 
- interpretable, if you take the time

- creates a bottleneck for the model
  - self-attention = [token x token] matrix → memory + computation bottleneck (training)
  - cache for K,V vectors → saves compute, memory bottleneck (inference)
  - solutions: "smart" attention, mamba, hyena, ...

---

# Embeddings

A learned coordinate system for biology:

- every sequence (or token) becomes a vector of numbers such that **similar biology ⇒ similar coordinates**
- each layer produces 1 embedding = `hidden_state`

[LLM in 3D](https://bbycroft.net/llm)

---

# Token and sequence-level embedding

The model produces 1 embedding per-token (= per-residue / per-k-mer / ...)


| | Residue-level | Sequence-level |
|---|---|---|
| What | one vector per amino acid | one vector per protein |
| From | `last_hidden_state` directly | pooling over residues |
| Use for | variant/mutation effect, functional-site detection | classification, clustering, retrieval |



---

# Pooling: Token to sequence-level embedding

Aggregate token vectors over the attention-masked positions:

- **mean**: average all residues **default**
- **[CLS] token** — take the learned summary slot **BERT habit**
- **max**: keep strongest activation per dimension 

> [Feng et al. 2025](https://www.nature.com/articles/s41467-025-65823-8) finds **mean ≥ [CLS] / max** for genomic LMs across tasks.
> [Kumar & Jha 2025](https://arxiv.org/pdf/2512.00376) have similar findings for some protein embeddings.


---

# embedding visualized

![h:420](../images/Liu2026_fig2d.png)

[Fig 2 of "Pre-training genomic language model with variants for better modeling functional genomics" Liu et al. 2026](https://www.nature.com/articles/s44387-026-00103-4)


---

# embedding visualized

<div class="columns">
<div>

![h:500](../images/Vig2021_fig5.png)

</div>
<div>

[Fig 5 of "BERTOLOGY meets Biology" Vig et al. 2021](https://arxiv.org/pdf/2006.15222)

Different layers can carry different informations → pooling across layers is possible

</div>
</div>


---

# What people do with sequence embeddings

- **Classify**: train a logistic regression, random forest, or MLP on the embeddings
- **Cluster / deduplicate**: leverage self-supervision
- **Retrieve Nearest-Neighbour** to annotate uncharacterised sequences
- **Score mutations** per residue from mask logits (no labels at all)

---

# limits for genomic LLMs?

<style scoped>p{font-size:20px;}</style>
<style scoped>ul{font-size:20px;}</style>

[Zhang et al. 2024](https://academic.oup.com/bioinformatics/article/39/10/btad617/7303863)
 - k-mer embeddings pre-trained on random nucleotide sequences perform similarly on downstream sequence-prediction tasks to those pre-trained on real biological sequences.

[Tang et al. 2024](https://www.biorxiv.org/content/10.1101/2024.02.29.582810v2)
 - pre-trained genomic language models (gLMs) offer little to no advantage over conventional models trained on standard one-hot encoded DNA sequences for predicting cell-type-specific regulatory genomics tasks.


<div class="columns">
<div>

![h:250](../images/Tang2024_fig4.png)

</div>
<div>

NT,GPN,Hyena: "foundation" models
One-hot: "raw" data
SEI: deep-learning specialized model
RBP: custom small convolution model with feature engineering

</div>
</div>

---
<!-- _class: lead -->

# → nb02

