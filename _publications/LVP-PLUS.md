---
title: "Robust and Efficient Exemplar-Free Class-Incremental Learning via Multi-Vector Class Representations"
collection: publications
category: conferences
permalink: /publication/LVP-PLUS
excerpt: 'LVP+ represents every class with several well-separated label vectors on a frozen ViT, built by a new clustering pipeline (center-based initialization, iterative K-means, pull &amp; push optimization). Accuracy stays the same whether there are 10 tasks or 500, and is 15.04 points above SOTA on out-of-distribution ImageNet-Sketch.'
date: 2026-12-01
venue: 'The 18th Asian Conference on Machine Learning (ACML), Proceedings of Machine Learning Research, vol. 353'
paperurl: '/files/publications/lvp-plus-acml2026/paper.pdf'
slidesurl: '/files/publications/lvp-plus-acml2026/slides.pdf'
bibtexurl: '/files/publications/lvp-plus-acml2026/bibtex.bib'
citation: 'Ma, Yue, Boyu Wang, and Qinru Qiu. &quot;Robust and Efficient Exemplar-Free Class-Incremental Learning via Multi-Vector Class Representations.&quot; In <i>The 18th Asian Conference on Machine Learning (ACML)</i>, PMLR 353, 2026.'
---

[Paper](/files/publications/lvp-plus-acml2026/paper.pdf) ·
[Code](https://github.com/mayueanyou/LVP-PLUS/) ·
[Poster](/files/publications/lvp-plus-acml2026/poster.pdf) ·
[Slides](/files/publications/lvp-plus-acml2026/slides.pdf) ·
[BibTeX](/files/publications/lvp-plus-acml2026/bibtex.bib)

![One label vector cannot cover a class whose images vary in pose, style or viewpoint; LVP+ uses several.](/images/publications/lvp-plus-acml2026/fig1-lvp-vs-lvp-plus.png)

## Idea

Prototype classifiers such as [LVP-CLIP](/publication/LVP-CLIP) keep the backbone frozen and store one label vector (the class mean) per class. A single vector cannot describe a class whose features form several sub-clusters. Plain K-means sub-centroids don't help either: they ignore the other classes, which an exemplar-free learner can never see, so they drift toward neighbouring classes.

LVP+ builds several label vectors per class with three complementary techniques:

1. **Center-Based Initialization (CBI):** seed the centroids near the class mean, so they stay inside their own class.
2. **Iterative K-Means (ITKM):** cluster at many resolutions, then cluster those centroids again (a "summary of summaries"), to capture the class's multimodal structure.
3. **Pull & Push Optimization (PPO):** pull the centroids toward the class mean (separability) while pushing each toward its own data (diversity).

![Iterative K-means: repeated multi-resolution clustering distills the class distribution into K label vectors.](/images/publications/lvp-plus-acml2026/fig2-iterative-kmeans.png)

![Pull & Push Optimization balances inter-class separability and intra-class diversity.](/images/publications/lvp-plus-acml2026/fig3-pull-push.png)

## Highlights

- **78.87% on ImageNet-Sketch100 with 100 tasks: +15.04 points** over the best baseline (EASE) and +15.83 over single-vector LVP-CLIP.
- **Best in every setting** of a combined CIFAR100 + CUB200 + ImageNet-R benchmark with up to **500 tasks**, where prompt-based methods drop below 1%.
- Accuracy is **identical for any number of tasks and any class order**, with **constant memory**.
- Beats nine standard clustering and mixture algorithms by **1.97 points** on average.
- **Single-pass inference** (the label-vector lookup adds 0.0044% of the backbone's FLOPs) and **0.19 h training** on CIFAR100, about 14× faster than the fastest baseline.
