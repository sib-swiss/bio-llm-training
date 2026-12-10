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

# Part 3

# Fine Tuning


---

# Fine Tuning

![h:430](../images/dallatorre2023_fig1.png)

Fig 1 c. & d. from [Dalla-Torre et al. 2023](https://www.biorxiv.org/content/10.1101/2023.01.11.523679v2)

---

# Fine Tuning

| Level | What you train | Cost | Try it when |
|---|---|---|---|
| 0 · Embeddings only | a tiny head (logistic reg.) | minutes | always *first* (nb02) |
| 1 · Partial fine-tune | head + top layers | light | frozen plateau, small data |
| 2 · Full fine-tune | every weight | heavy | abundant labels, big shift |

---

# Fine Tuning

![h:450](../images/You2026_fig2c.png)
Fig 2 c. from [You et al. 2026](https://www.nature.com/articles/s41467-025-66899-y)

---

# Fine Tuning

![h:430](../images/You2026_fig2_de.png)
Fig 2 d. & e. from [You et al. 2026](https://www.nature.com/articles/s41467-025-66899-y)


---

# Classification head

```
[CLS] e1 e2 ... e50            DNABERT encoder (pre-trained)
  │
  └──► last state of [CLS] ──► dropout ──► linear(768→2) ──► logits
                                                     ▲
                            AutoModelForSequenceClassification
                            .from_pretrained(..., num_labels=2)
```

The head starts untrained; the trunk presumably contains knowledge.

Fine-tuning decides **how much of each may change**.

---

# GPU memory


| Component | What it holds | BERT full Fine-Tune |
|---|---|---|
| weights | the model | ~350M |
| gradients + Adam states | ~(1+2) × trainable weights | ~1G |
| activations | batch × #heads × size² | ~160M / sequence |


---

# saving GPU memory/time : freezing

Freezing some layers:
- holds (part-of) the trunk parameter frozen
- no need to store of compute gradient

- frozen weights receive no update — gradients stop early → less memory
- encoders are roughly "motifs at the bottom, task concepts at the top":
  unlock progressively until performance stops improving
- the continuum: freeze-all-but-head ≈ embeddings-only with gradient training


---

# saving GPU memory/time : **Lo**w **R**ank **A**dapters

<style scoped>p{font-size:20px;}</style>

<div class="columns">
<div>

**The idea** ([Hu et al., 2021](https://arxiv.org/abs/2106.09685)): for each selected pre-trained weight matrix `W`, keep `W` frozen and add a low-rank product of two small trainable matrices A and B, **adapters** which are added on top of the existing model.

Adapters are **low-rank** to gain memory and compute.

For example: a 768×768 attention projection has 590k parameters; its rank-16 adapter has 2 × 768 × 16 ≈ 25k : a 24x reduction *per targeted matrix*, while the trunk's ~90M parameters stay byte-identical to the checkpoint.


</div>
<div>

![h:450](https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/peft/lora_animated.gif)

</div>
</div>


---

# saving GPU memory/time : LoRA

<style scoped>p{font-size:20px;}</style>

low-rank factorization: a large matrix can be approximately represented by the multiplication of 2 smaller matrix (A and B)
![](https://upload.wikimedia.org/wikipedia/commons/0/0c/Low-rank_matrix_approximation_illustrating_LoRA.gif?utm_source=en.wikipedia.org&utm_campaign=index&utm_content=thumbnail_unscaled)


 


---

## Reinforcement Learning (no notebook)

<style scoped>p{font-size:25px;}</style>
<style scoped>ul{font-size:25px;}</style>

REINFORCE:
 - model generates 1 answers (e.g., sequence)
 - score the answer (e.g., %GC / absence of repeat / ... )
 - model is updated to favor good scores

[codonGPT](https://academic.oup.com/nar/article/53/22/gkaf1345/8384118) - [HF page](https://huggingface.co/naniltx/codonGPT)

Direct Preference Optimization (DPO):
  - model generates 2 answers (e.g., sequences)
  - flag the best of the 2 (e.g., highest thermal stability / short sequence )
  - model is updated to favour the best
  - several variants (weighted, GRPO)


[ProtRL](https://github.com/AI4PDLab/ProtRL) - [demo notebook](https://github.com/AI4PDLab/teaching/blob/main/notebooks/06_protrl.ipynb)


---

## Contrastive Learning (no notebook)

<style scoped>p{font-size:20px;}</style>
Optimize embedding to bring closer similar samples and farther dissimilar ones

![h:400](../images/contrastive_learning.svg)

[CLEAN](https://www.science.org/doi/10.1126/science.adf2465) - [github](https://github.com/tttianhao/CLEAN)


---
<!-- _class: lead -->

# → nb03, then nb03b

