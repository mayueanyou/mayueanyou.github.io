---
layout: archive
title: "Continual Learning"
permalink: /continual_learning/
author_profile: true
redirect_from:
  - /continual_learning
---
{% include base_path %}

My research asks how a model can keep learning new classes without forgetting old ones, and without storing old training data. My approach is the **Label Vector Pool (LVP)**: keep a strong pretrained encoder frozen, and store each learned class as a few compact vectors in its embedding space. Learning a class only adds vectors, so earlier knowledge is never overwritten. The results don't depend on task order, and both training and inference stay cheap.

## LVP-CLIP: replacing text labels with image prototypes

*CVPR 2025 Workshops (oral)* · [Details](/publication/LVP-CLIP) · [Paper](https://openaccess.thecvf.com/content/CVPR2025W/MULA2025/papers/Ma_LVP-CLIP_Revisiting_CLIP_for_Continual_Learning_with_Label_Vector_Pool_CVPRW_2025_paper.pdf)

![LVP-CLIP compares image embeddings with image embeddings instead of text.](/images/publications/lvp-clip-cvprw2025/fig1-lvp-vs-clip.png){: width="420"}

CLIP normally classifies an image by matching it to text labels. LVP-CLIP matches it to the mean image embedding of each class instead, so it no longer depends on well-written class names. On a 595-class, 34-task benchmark spanning four datasets, it reaches 81.0% accuracy, **40.7 points above DualPrompt**, while storing everything it has learned in 8.2 MB.

## LVP+: several label vectors per class

*ACML 2026, PMLR 353* · [Details](/publication/LVP-PLUS) · [Paper](/files/publications/lvp-plus-acml2026/paper.pdf) · [Code](https://github.com/mayueanyou/LVP-PLUS/)

![LVP+ represents a class with several label vectors.](/images/publications/lvp-plus-acml2026/fig1-lvp-vs-lvp-plus.png)

One vector can't describe a class that looks different from image to image. LVP+ gives each class several label vectors, built by a clustering pipeline designed for exemplar-free learning (center-based initialization, iterative K-means, pull & push optimization). Its accuracy is the same for 10 tasks or 500, and it scores **15.04 points above the state of the art** on out-of-distribution ImageNet-Sketch.
