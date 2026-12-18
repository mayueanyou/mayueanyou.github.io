# Robust and Efficient Exemplar-Free Class-Incremental Learning via Multi-Vector Class Representations (LVP+)

**Authors:** Yue Ma, Boyu Wang, Qinru Qiu (Dept. of EECS, Syracuse University)
**Venue:** 18th Asian Conference on Machine Learning (ACML 2026), Conference Track. Proceedings of Machine Learning Research (PMLR) vol. 353. Paper ID 212.
**Status note:** an older resume listed it as an oral presentation; resume.2026.9.12.pdf drops that. A 20-slide talk deck exists (`slides.pdf`).

| | |
|---|---|
| Paper PDF | `paper.pdf` (camera-ready, PMLR 353, 16 pages) |
| Code | https://github.com/mayueanyou/LVP-PLUS/ |
| Poster | `poster.pdf` (A0, final) |
| Talk slides | `slides.pdf` |
| LaTeX source | `~/Desktop/Dissertation Proposal/LVP__ACML2026_/` (Sept. submission version; every number used here was checked against the camera-ready `paper.pdf`) |

## One-line summary

Represent each class with **several well-separated label vectors** instead of one mean vector, built by a new clustering pipeline (CBI → ITKM → PPO) on a frozen ViT. Accuracy stays flat as the number of tasks grows, and it beats SOTA by +15.04 pts on out-of-distribution ImageNet-Sketch with 100 tasks.

## Problem

- Single-vector prototypes (LVP-CLIP) can't capture **multimodal classes** (pose, style, viewpoint sub-clusters).
- Plain multi-centroid clustering (K-means and similar) maximizes separation **within** a class but ignores other classes. In exemplar-free CIL the model can't see old or future classes, so sub-centroids drift toward neighbouring classes and hurt accuracy.
- Prompt- and adapter-based CIL reshape the pretrained feature space, forget as tasks accumulate, and cost more memory and compute per task.
- Prototype classifiers also serve as coarse **routers/gates for mixture-of-experts** CL models, so better prototypes help there too.

## Method: LVP+ (three complementary techniques)

1. **Center-Based Initialization (CBI):** seed every K-means centroid near the class mean, cₖ⁰ ~ N(class mean, STD = 0.2), so label vectors stay inside their own class and away from others. This helps **inter-class separability**.
2. **Iterative K-Means (ITKM):** model each class as a mixture of local Gaussian modes. Each stage runs K-means at every resolution k = 2 … KR on the previous stage's points and pools all the centroids ("summary of summaries"). After M−1 stages, a final K-means with the target K gives the label vectors. It is a greedy, hierarchical, multi-resolution distillation that captures **intra-class diversity**.
3. **Pull & Push Optimization (PPO):** refine the centroids with L = λ_pull·Σ‖cₖ − class mean‖ + λ_push·Σ‖dᵢ − cₖ‖ (pull toward the class mean = separability; push toward the assigned points = diversity). Best at λ_pull = 0.4, λ_push = 0.6. λ_pull = 1 collapses to LVP-CLIP.

**Inference:** a single pass through the frozen backbone, then the nearest label vector (L1 distance). Learning a class only **appends** vectors. No exemplars, and no backbone, prompt or adapter updates.

**Setup:** frozen **ViT-B/16** (D = 768). K = 10 vectors per class (5 for the combined set). ITKM M = 3 or 2. Adam, lr 1e-3, 1000 epochs per class for PPO. 3 class orders (results are identical, since the method is order-invariant).

## Main results (average accuracy on all seen classes after the last task, %)

Tasks go from 10 up to 1 class per task. LVP+ is **identical across every task count and class order**.

| Dataset (tasks range) | LVP+ | LVP-CLIP | Best baseline at max tasks | Notes |
|---|---|---|---|---|
| CIFAR100 (10–100 tasks) | **85.35** | 82.50 | ACMap 76.55 / EASE 80.17 at 100 tasks | APT best at 10 tasks (89.09) but collapses to 1.43 at 100 tasks |
| CUB200 (10–200 tasks) | **84.93** | 82.62 | ACMap 84.25 at 200 tasks | ACMap best at 10–20 tasks (86.74) |
| **ImageNet-Sketch100** (OOD, 10–100 tasks) | **78.87** | 63.04 | EASE 63.83 at 100 tasks | **+15.04 pts over EASE, +15.83 over LVP-CLIP**; best in every setting |
| CIFAR100 + CUB200 + ImageNet-R (25–500 tasks) | **78.81** | 76.59 | ACMap 74.33 at 500 tasks | best in every setting; prompt methods fall below 1% at 500 tasks |

Baselines: CODA-Prompt (CVPR'23), EvoPrompt (AAAI'24), EASE (CVPR'24), APT (ICCV'25), SEMA (CVPR'25), ACMap (CVPR'25), LVP-CLIP (CVPRW'25).

**Storage (unit = one 768-d vector):** LVP+ = 10 × #classes, constant in the number of tasks (e.g. 1000 for CIFAR100). ACMap = 1500·T, EASE = 80·T + 1649, SEMA = 200·T + 1854, all growing with tasks.

**vs. traditional multi-centroid clustering** (scikit-learn, all with 10 centroids per class, 3 trials): LVP+ is best on all four datasets. Average **78.80 vs 76.83** for the best baseline (Agglomerative), i.e. **+1.97 pts**. Others tested: Affinity Propagation, Birch, Bisecting K-Means, HDBSCAN, OPTICS, Mean Shift, Gaussian Mixture, Bayesian GMM.

## Ablations

- **Component gains over plain K-means** (all three together): CIFAR100 +1.50, ImageNet-R +3.41, CUB200 +2.31, ImageNet-Sketch100 **+4.95**. ITKM gives larger gains than CBI, and PPO larger than ITKM.
- **Number of centroids K:** accuracy rises with K (CIFAR100 83.52 at K=2 → 85.90 at K=30) with diminishing returns. ITKM and PPO use extra centroids much better than K-means or CBI alone.
- **STD of CBI:** best around 0.2. Too large makes classes overlap. PPO is robust to it.
- **λ balance:** pull-only 82.50, push-only 84.07, best 85.35 at 0.4 / 0.6.

## Efficiency

- **Inference:** one backbone pass. The extra similarity cost is **0.000044×** backbone FLOPs for CIFAR100 (768 K vs 17.6 G FLOPs) and 0.000109× for the 500-class combined set. Prompt methods need 2 passes; adapter methods need several.
- **Training time on CIFAR100** (one Quadro RTX 6000): **0.19 h** regardless of task count, vs 2.65–8.97 h for most baselines, and EASE 46.97 h at 100 tasks. That is **~14× faster than the fastest baseline** (ACMap, 2.65–3.42 h) and ~250× faster than EASE at 100 tasks.

## Figures (in `figures/`)

- `fig1-lvp-vs-lvp-plus.png`: one label vector vs several for a multimodal class (hamster example).
- `fig2-iterative-kmeans.png`: the ITKM multi-stage, multi-resolution clustering pipeline.
- `fig3-pull-push.png`: PPO pulling centroids to the class mean while pushing them toward their assigned data.

## Ready-to-use phrasing (all numbers verified against the camera-ready paper)

- Developed **LVP+**, a multi-vector prototype framework for **exemplar-free class-incremental learning** on a frozen ViT, with three new clustering techniques (center-based init, iterative K-means, pull-&-push optimization) that balance intra-class diversity and inter-class separability.
- **+15.04 pts over SOTA** (78.87% vs 63.83%, EASE) on out-of-distribution ImageNet-Sketch with 100 tasks; best accuracy on every task setting of a 500-class, up-to-500-task combined benchmark.
- Accuracy **independent of task count and class order**, with **constant memory**, **single-pass inference** (+0.0044% FLOPs) and **~14× faster training** than the fastest baseline.
- Beat 9 standard clustering and mixture algorithms by **1.97 pts** on average.
- Website blurb: *LVP+ gives every class a handful of label vectors instead of one, so a frozen ViT can represent classes that look very different from instance to instance. A new clustering pipeline keeps those vectors spread across the class but away from other classes. The result is exemplar-free continual learning whose accuracy doesn't move whether you learn 10 tasks or 500, and is 15 points above the state of the art on sketch images.*

## BibTeX (add pages once the PMLR volume page lists them)

```bibtex
@inproceedings{ma2026lvpplus,
  title     = {Robust and Efficient Exemplar-Free Class-Incremental Learning via Multi-Vector Class Representations},
  author    = {Ma, Yue and Wang, Boyu and Qiu, Qinru},
  booktitle = {Proceedings of the 18th Asian Conference on Machine Learning (ACML)},
  series    = {Proceedings of Machine Learning Research},
  volume    = {353},
  year      = {2026}
}
```
