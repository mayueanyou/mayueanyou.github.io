---
title: "Neural Network Pruning and Fast Training for DRL-based UAV Trajectory Planning"
collection: publications
category: conferences
permalink: /publication/UAV-DRL-Pruning
excerpt: 'An integrated training-and-pruning framework for deep-reinforcement-learning UAV trajectory planning: it removes 67% of the weights and cuts inference FLOPs by 4.43×, while raising the trajectory success rate.'
date: 2022-01-17
venue: '2022 27th Asia and South Pacific Design Automation Conference (ASP-DAC)'
paperurl: 'https://doi.org/10.1109/ASP-DAC52403.2022.9712561'
bibtexurl: '/files/publications/uav-drl-pruning-aspdac2022/bibtex.bib'
citation: 'Li, Yilan, Haowen Fang, Mingyang Li, Yue Ma, and Qinru Qiu. &quot;Neural network pruning and fast training for DRL-based UAV trajectory planning.&quot; In <i>2022 27th Asia and South Pacific Design Automation Conference (ASP-DAC)</i>, pp. 574-579. IEEE, 2022.'
---

[Paper (DOI)](https://doi.org/10.1109/ASP-DAC52403.2022.9712561) · [BibTeX](/files/publications/uav-drl-pruning-aspdac2022/bibtex.bib)

## Idea

Small UAVs have little energy and payload capacity for onboard computing, which limits the size of the neural network that plans their trajectory. Pruning a deep-reinforcement-learning policy is hard because training converges slowly both before and after pruning. This work speeds up both steps:

- A new reward function and action-exploration strategy make DRL training converge **34.14% faster**.
- An integrated training-and-pruning framework removes **67.16% of the weights**, improves the trajectory success rate by 1.7%, and reduces inference FLOPs by **4.43×** (41.85% less run time).
