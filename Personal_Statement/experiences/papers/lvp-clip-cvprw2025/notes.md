# LVP-CLIP: Revisiting CLIP for Continual Learning with Label Vector Pool

**Authors:** Yue Ma, Huantao Ren, Boyu Wang, Jingang Jin, Senem Velipasalar, Qinru Qiu (Syracuse University)
**Venue:** 2025 IEEE/CVF CVPR Workshops (CVPRW), MULA 2025 workshop, pp. 231–240. Oral presentation (per resume).
**Funding:** AFRL FA8750-21-C-1511; NSF I/UCRC ASIC Center (CNS-1822165)

| | |
|---|---|
| Paper (in this folder) | `paper.pdf` (CVF open-access version) |
| Paper page | https://openaccess.thecvf.com/content/CVPR2025W/MULA2025/html/Ma_LVP-CLIP_Revisiting_CLIP_for_Continual_Learning_with_Label_Vector_Pool_CVPRW_2025_paper.html |
| Supplementary | https://openaccess.thecvf.com/content/CVPR2025W/MULA2025/supplemental/Ma_LVP-CLIP_Revisiting_CLIP_CVPRW_2025_supplemental.pdf (28 MB, not copied) |
| LaTeX source | `~/Desktop/Dissertation Proposal/LVP_CLIP_MULA2025_/` |

## One-line summary

Classify with CLIP by comparing a test image to stored **image** embeddings of each class (a "label vector pool") instead of text-label embeddings. This gives exemplar-free continual learning with almost no forgetting, no task-order dependence, and very low compute and memory.

## Problem

- CLIP's zero-shot classification depends on the quality of the class-name text ("a photo of a [cls]"). It fails for classes without meaningful names (e.g. CORe50's `o1 … o50`).
- Prompt-pool continual-learning methods (L2P, DualPrompt, S-Prompts, AttriCLIP) can select the wrong prompt at test time, keep updating shared prompts (so they forget), and cost extra compute.
- Most CIL/DIL methods need a fixed upper bound on the number of classes, because they use an MLP head.

## Key idea: the Label Vector Pool (LVP)

- A **label vector** is any vector in the embedding space with a known ID (class, domain or task). The LVP for class *k* is a set of label vectors.
- A test image is assigned the class whose label vector is most similar to it. Plain CLIP is the special case where the pool holds one text embedding per class.
- **Motivation:** embeddings from the same modality cluster more tightly than cross-modal ones. On CIFAR100, using training-image embeddings as references beats text labels once about 30% of the training set is used, and is +4.9 pts better with all of it (78.2% vs 73.3%).
- Each class's per-dimension features are roughly Gaussian, so the **class-mean embedding** is a good single representative.

## Variants

| Variant | Label vector | Trainable params | Similarity |
|---|---|---|---|
| LVP-CLIP-T | text embedding (= plain zero-shot CLIP) | none | cosine |
| **LVP-CLIP-I** | mean training-image embedding per class (per domain for DIL) | **none** | L1 |
| **LVP-CLIP-IT** | αᵏ·Tᵏ + βᵏ·Īᵏ (text + image mean, element-wise weights) | task-specific α, β ∈ ℝᴰ (α init 0.5, β init 1; SGD, lr 1e-4) | cosine |
| **LVP-CLIP-C** | linear classifier retrained on the stored label vectors after every task (like replay, but with vectors, not images) | shared linear head (Adam, lr 0.01) | — |

- Backbone: frozen CLIP **ViT-L/14** (D = 768). Learning is forward-pass only for -I; -IT and -C train only tiny parameter sets.
- No method needs the total number of classes in advance.

## Main results (average accuracy, %)

**Class-incremental: CIFAR100 and ImageNet100, 10 tasks × 10 classes**

| Method | Buffer | CIFAR100 | ImageNet100 |
|---|---|---|---|
| AttriCLIP (best prior CLIP-based) | 0 | 81.4 | 83.3 |
| ARI (rehearsal) | 20/class | 80.9 | 79.3 |
| LVP-CLIP-I | 0 | 80.2 | 91.8 |
| LVP-CLIP-IT | 0 | **82.0** | 92.5 |
| LVP-CLIP-C | 0 | 81.1 | **92.6** |
| Upper bound | — | 86.5 | 96.0 |

ImageNet100: **+9.3 pts** over AttriCLIP (C), +9.2 (IT).

**Domain-incremental: DomainNet (345 classes, 6 domains) and CORe50 (50 classes, 8 train / 3 unseen test domains)**

| Method | DomainNet | CORe50 |
|---|---|---|
| S-Prompts (best prior) | 69.7 | 85.2 |
| LVP-CLIP-I | 70.1 | 86.1 |
| LVP-CLIP-IT | **70.9** | n/a (no meaningful text labels) |
| LVP-CLIP-C | 68.6 | **89.6** |

**Cross-Task Incremental Learning (CTIL), introduced in this paper:** CIFAR100 + ImageNet100 + DomainNet + CORe50 = **595 classes, 34 training / 29 test tasks**, mixed CIL + DIL, random order.

| Method | Accuracy | "Ideal" (datasets learned separately) | Drop |
|---|---|---|---|
| L2P | 37.4 | 81.1 | −43.7 |
| DualPrompt | 40.3 | 82.9 | −42.6 |
| LVP-CLIP-I | 80.9 | 82.7 | **−1.8** |
| LVP-CLIP-IT | **81.0** | 83.7 | −2.7 |
| LVP-CLIP-C | 79.4 | 83.4 | −4.0 |

The headline **"+40.7%"** is this CTIL result: 81.0 vs DualPrompt 40.3, i.e. **40.7 percentage points**. Baselines lose about 42 pts to forgetting; LVP-CLIP-I loses only 1.8, and that comes from crowding in the feature space, not from forgetting.

## Efficiency and other properties

- **Memory:** P × K × 768 floats. The LVP for all 595 CTIL classes is 2.05 M floats ≈ **8.2 MB ≈ 13.6 images** (3×224×224). 100 classes = 0.3 MB ≈ 0.5 images.
- **Compute:** about **2× lower inference** cost than L2P/DualPrompt (no prompt-selection pass). Training is forward-only for LVP-CLIP-I, orders of magnitude cheaper than backprop-based baselines.
- **Task-order invariant:** each label vector is built independently, so results don't depend on class or task order.
- **Minimal forgetting:** new vectors never modify old ones, so incremental learning is equivalent to batch learning.
- **Parallel and mergeable:** different machines can build pools for different tasks or datasets and simply concatenate them (supplementary, Fig. 2).
- **Privacy:** it stores embeddings, not raw images, so it is not a rehearsal buffer.
- **Unbounded classes:** the pool grows linearly at a very low rate.

## Ablations (CIFAR100)

- **Text sensitivity:** plain CLIP goes from 65.9 to 73.3 when "[cls]" becomes "a photo of a [cls]". LVP-CLIP-IT barely changes (81.3 → 82.0).
- **Similarity function:** text-only CLIP collapses with L1 (0.1%). Image LVP is stable (L1 80.2 / L2 80.0 / cos 80.1), so L1 is used for image vectors (cheaper) and cosine whenever text is involved.
- **α init for -IT:** 0.5 is best (82.0). Lower it when text quality is poor.
- **Training-set size:** about 150 images per class (30%) already gives a good mean (LVP-I 80.0 vs 80.2 with all 500). With very few images (5 per class) -IT is far better (74.2 vs 66.2), thanks to the text.

## Limitations and future work (from the paper)

The quality of the LVP is bounded by the frozen pretrained encoder. Future work: adapt the pretrained model through the LVP without losing robustness. This was followed up by multi-vector LVP+ (ACML 2026, see `../lvp-plus-acml2026/`) and, later, the Toyota time-series transfer.

## Figures (in `figures/`)

- `fig1-lvp-vs-clip.png`: traditional CLIP (image vs text) vs LVP (image vs image, text auxiliary).
- `fig3-framework.png`: the LVP concept and the -T / -I / -IT / -C variants.
- `suppl-parallel-learning.png`: four machines build pools independently, then concatenate them.

## Ready-to-use phrasing (all numbers verified against the paper)

- Introduced the **Label Vector Pool**, which replaces CLIP's text-label matching with stored image-embedding prototypes, enabling **exemplar-free, task-order-invariant** continual learning with **no backbone updates**.
- Outperformed prompt-based SOTA (DualPrompt) by **40.7 percentage points** (81.0% vs 40.3%) on a new **595-class, 34-task** cross-dataset benchmark (CIFAR100 + ImageNet100 + DomainNet + CORe50).
- **+9.3 pts over AttriCLIP** on ImageNet100 class-incremental learning (92.6% vs 83.3%), with **zero replay buffer**.
- Stored knowledge for all 595 classes in **8.2 MB** (≈ 13.6 images), with **~2× cheaper inference** than prompt-pool methods and forward-pass-only learning.
- Website blurb: *LVP-CLIP rethinks how CLIP classifies. Instead of matching an image to text descriptions, it matches the image against a compact pool of class-mean image embeddings. Learning a new class just adds a vector, so the model never forgets, doesn't care about task order, can learn tasks in parallel, and keeps 595 classes in about 8 MB.*

## BibTeX

```bibtex
@inproceedings{ma2025lvpclip,
  title     = {{LVP-CLIP}: Revisiting {CLIP} for Continual Learning with Label Vector Pool},
  author    = {Ma, Yue and Ren, Huantao and Wang, Boyu and Jin, Jingang and Velipasalar, Senem and Qiu, Qinru},
  booktitle = {Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops (CVPRW)},
  pages     = {231--240},
  year      = {2025}
}
```
