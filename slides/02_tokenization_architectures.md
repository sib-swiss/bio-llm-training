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

# Part 1

# From sequences to tokens (prelude to nb01)

---

# What is a tokenizer?

The machine only sees **integers**. A tokenizer maps

```
raw text/sequence  →  chunks ("tokens")  →  integer IDs
```

- A **vocabulary** lists the chunks the model knows
- **Special tokens** add meaning: `[CLS]` (sequence summary slot),
  `[PAD]` (filler), `[MASK]` (fill-in-the-blank), `[EOS]` (end)

Everything that follows operates on this set of IDs.

---

# Proteins: the "easy" case

- Alphabet of **20 amino acids**: one token per residue
- for example ESM-2's vocabulary: standard AA + non-standard and ambiguous AA + special tokens (33 entries)
- Context length = protein length (median < 500 aa) → no special tricks needed

```
MVSCKAITLS...   →   [CLS] M V S C K A I T L S ... [EOS]
```


---

# DNA: small alphabet, big problem

- Only **4 letters** (A/C/G/T). One token per base would work
- **but** a promoter is ~1 000 bases, a gene ~100 000, a genome ~3 billion :
  **one token per base explodes the context length**

| Sequence length | 1 char/token | 6-mer tokens (non-overlapping) |
|---|---|---|
| 300 bp | 300 | ~50 |
| 100 kb | 100 000 | ~16 700 |

> Trade-off: bigger chunks per token = shorter context, but coarser "words".

---

# k-mer tokenization (DNABERT, Nucleotide Transformer)

Fix k, cut the sequence into chunks of exactly k letters:

```
k = 6:  ATGCGTACGTAA  →  ATGCGT  ACGTAA        (stride 6, non-overlap)
```

<div class="columns">
<div>

- Vocabulary = all k-mers: 4⁶ = **4 096** "words" (k = 6 is common)
- Each k-mer is an entry the model learns independently

</div>
<div>

![h:200](../images/kmer_split.png)

</div>
</div>

---
# k-mer tokenization (DNABERT, Nucleotide Transformer)

<style scoped>p{font-size:18px;}</style>
<style scoped>ul{font-size:18px;}</style>
<style scoped>ol{font-size:18px;}</style>


- **Non-overlapping k-mers** (used by Nucleotide Transformer, k=6):
  - Pros:
    - Reduce sequence length
    - Simpler computational processing
  - Cons:
    - May miss motifs spanning token boundaries
    - Less robust to sequence variations (indels create dramatic changes)
- **Overlapping k-mers** (used by DNABERT-1, k = 3 to 6):
  - Pros:
    - Captures local motifs effectively
    - Provides richer context via overlap
  - Cons:
    - Introduce redundancy and longer sequences
    - Higher computational and memory load


---

# BPE: learned chunks (DNABERT-2)

Genomes are not random strings: there are many common and repeated patterns.

With k-mer: token frequencies become very heterogeneous

**Byte-Pair Encoding**: 
- frequently occurring substrings are meaningful
- start from single letters, iteratively merge the most frequent pairs
- **the data decides its own vocabulary.**
- No arbitrary frame choice; variable token length


---

# BPE: learned chunks (DNABERT-2)

<style scoped>table{font-size:20px;}</style>

**Let's encode `AAAGTAAAGACAA` using BPE:**

| Step | Sequence | Vocabulary |
|---|---|---|
| start | `AAAGTAAAGACAA` | {A, G, T, C} |
| merge AA | ` X AGT X AGAC X` | {A, G, T, C, X}, where X = AA |
| merge AG | ` X Y T X Y AC X` | {A, G, T, C, X, Y}, where Y = AG & X = AA |
| merge AAAG | ` Z T Z AC X` | {A, G, T, C, X, Y, Z}, where Z = XY, Y = AG and X = AA |

i.e., `[AAAG][T][AAAG][A][C][AA]`


---

# Tokenizers in Hugging Face practice

 → nb01

