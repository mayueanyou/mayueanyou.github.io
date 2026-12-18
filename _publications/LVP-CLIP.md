---
title: "LVP-CLIP: Revisiting CLIP for Continual Learning with Label Vector Pool"
collection: publications
category: conferences
permalink: /publication/LVP-CLIP
excerpt: 'Introduced the Label Vector Pool (LVP): CLIP classifies by matching images against a compact pool of class-mean image embeddings instead of text labels, giving exemplar-free, task-order-invariant continual learning that beats prompt-based SOTA by 40.7 points on a 595-class benchmark. <b>Oral presentation.</b>'
date: 2025-06-11
venue: 'IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops (CVPRW)'
paperurl: 'https://openaccess.thecvf.com/content/CVPR2025W/MULA2025/papers/Ma_LVP-CLIP_Revisiting_CLIP_for_Continual_Learning_with_Label_Vector_Pool_CVPRW_2025_paper.pdf'
bibtexurl: '/files/publications/lvp-clip-cvprw2025/bibtex.bib'
citation: 'Ma, Yue, Huantao Ren, Boyu Wang, Jingang Jin, Senem Velipasalar, and Qinru Qiu. &quot;LVP-CLIP: Revisiting CLIP for continual learning with label vector pool.&quot; In <i>2025 IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops (CVPRW)</i>, pp. 231-240. IEEE, 2025.'
---

**Oral presentation**, MULA 2025 workshop at CVPR 2025.
[Paper page](https://openaccess.thecvf.com/content/CVPR2025W/MULA2025/html/Ma_LVP-CLIP_Revisiting_CLIP_for_Continual_Learning_with_Label_Vector_Pool_CVPRW_2025_paper.html) ·
[PDF](https://openaccess.thecvf.com/content/CVPR2025W/MULA2025/papers/Ma_LVP-CLIP_Revisiting_CLIP_for_Continual_Learning_with_Label_Vector_Pool_CVPRW_2025_paper.pdf) ·
[Supplementary](https://openaccess.thecvf.com/content/CVPR2025W/MULA2025/supplemental/Ma_LVP-CLIP_Revisiting_CLIP_CVPRW_2025_supplemental.pdf) ·
[BibTeX](/files/publications/lvp-clip-cvprw2025/bibtex.bib)

![Traditional CLIP compares a test image with text embeddings; LVP-CLIP compares it with image embeddings, using text only as an auxiliary signal.](/images/publications/lvp-clip-cvprw2025/fig1-lvp-vs-clip.png)

## Idea

CLIP classifies an image by finding the most similar text label, so its accuracy depends on how well each class name is worded. It also struggles when class names carry no meaning (e.g. "o1 … o50"). LVP-CLIP keeps a **Label Vector Pool**: one or a few stored vectors per class, built from the mean embedding of that class's training images (optionally mixed with its text embedding). A test image is assigned to the most similar label vector.

![LVP-CLIP framework and its variants: LVP-T (zero-shot CLIP), LVP-I (image means), LVP-IT (image + text) and LVP-C (classifier on the pool).](/images/publications/lvp-clip-cvprw2025/fig3-framework.png)

## Highlights

- **+40.7 points over DualPrompt** (81.0% vs 40.3%) on a new cross-task benchmark of **595 classes in 34 tasks** (CIFAR100 + ImageNet100 + DomainNet + CORe50). Prompt-based baselines lose about 42 points to forgetting; LVP-CLIP loses less than 2.
- **+9.3 points over AttriCLIP** on ImageNet100 class-incremental learning (92.6% vs 83.3%), with **no replay buffer**. Best results on DomainNet and CORe50 domain-incremental learning.
- **Learning a class only adds a vector.** No backbone updates, minimal forgetting, results independent of task order, and tasks can be learned **in parallel** on different machines and merged.
- **Tiny footprint:** all 595 classes fit in **8.2 MB** (about 13.6 images), with about **2× cheaper inference** than prompt-pool methods.

![Pools learned independently on four machines are concatenated to learn all four datasets.](/images/publications/lvp-clip-cvprw2025/suppl-parallel-learning.png)
