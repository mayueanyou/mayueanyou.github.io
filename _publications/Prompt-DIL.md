---
title: "Prompt-based Domain Incremental Learning with Modular Classification Layer"
collection: publications
category: conferences
permalink: /publication/Prompt-DIL
excerpt: 'A domain prompt pool preserves domain-specific knowledge, and a dynamic pool of independently trained classifier heads adapts to each domain. It combines prompt-based and architecture-based continual learning with much lower memory and compute.'
date: 2024-10-19
venue: 'ECAI 2024: 27th European Conference on Artificial Intelligence'
paperurl: 'https://doi.org/10.3233/FAIA240547'
bibtexurl: '/files/publications/prompt-dil-ecai2024/bibtex.bib'
citation: 'Wang, Boyu, Yue Ma, and Qinru Qiu. &quot;Prompt-based domain incremental learning with modular classification layer.&quot; In <i>ECAI 2024: 27th European Conference on Artificial Intelligence</i>, pp. 666-672. IOS Press, 2024.'
---

[Paper (DOI)](https://doi.org/10.3233/FAIA240547) · [BibTeX](/files/publications/prompt-dil-ecai2024/bibtex.bib)

## Idea

In domain-incremental learning the classes stay the same but the input distribution changes from task to task (for example photos, then sketches, then paintings). This work adds two modules on top of a pretrained transformer:

- **Domain prompt pool:** learned prompts that keep domain-specific knowledge from each task.
- **Dynamic classifier pool:** an independently trained classification head per domain, enabling scalable multi-domain adaptation.

Together they combine the strengths of prompt-based and architecture-based continual learning, while significantly reducing memory use and computational overhead.
