# Presenter notes — Deck 04: Fine-tuning

**Slot**: ~13:45–14:30 (45 min, then nb03, nb03b until 15:45). 16 slides → allow ~2.5 min but
slides 10/11 are quick. **This is the LO-4 deck** — guard its time.
nb03 is adapted from Meg Hedge's ECCB2026 tutorial (`meghegde/genomic-llms-in-practice`),
DNABERT 6-mer (`zhihan1996/DNA_bert_6`: 12 layers / 12 heads / hidden 768 / ~90 M),
dataset `geneb-tasks` config `NT_promoter_all` via the same HF datasets used in nb01.

---

## Slide 1: title

## Slide 2-3:  Fine Tuning

basic concept 

## Slide 4-5: visualization of better performance and embeddings

## Slide 6: Classification head

Example for DNABERT

## Slide 7: GPU memory

Example for DNABERT

## Slide 8: freezing

## Slide 9-10: LoRA


## Slide 11: Reinforcement Learning (no notebook)


[codonGPT](https://academic.oup.com/nar/article/53/22/gkaf1345/8384118) - [HF page](https://huggingface.co/naniltx/codonGPT)

REINFORCE to optimize several gene sequence properties (%GC, entropy, stability)


[ProtRL](https://github.com/AI4PDLab/ProtRL) - [demo notebook](https://github.com/AI4PDLab/teaching/blob/main/notebooks/06_protrl.ipynb)

framework with several algorithm for RL on protein generative models

---

## Slide 12: Contrastive Learning (no notebook)


[CLEAN](https://www.science.org/doi/10.1126/science.adf2465) - [github](https://github.com/tttianhao/CLEAN)

CL to have an ESM prot model good at predicting Enzyme Code


