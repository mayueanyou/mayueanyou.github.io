---
layout: archive
title: "CV"
permalink: /cv/
author_profile: true
redirect_from:
  - /resume
---

{% include base_path %}

Education
======
* **Ph.D. in Electrical and Computer Engineering**, Syracuse University, Syracuse, NY, 2021 – 2027 (expected)
* **M.S. in Computer Engineering**, Syracuse University, Syracuse, NY, 2019 – 2021
* **B.S. in Automation Engineering**, Beijing University of Chemical Technology, Beijing, China, 2015 – 2019

Work experience
======
* **Research Scientist Intern**, Toyota InfoTech Labs, Mountain View, CA, Summer 2026
  * Proactive anomaly prediction on multichannel time series with a time-series foundation model, plus a Label Vector Pool memory bank for retraining-free continual learning ([details](/projects/#proactive-anomaly-prediction-toyota-infotech-labs)).
* **Teaching Assistant, Autonomous RACECAR**, MIT Beaver Works Summer Institute, Summer 2023 and Summer 2024
  * Mentored high-school teams building ROS2 autonomous racing stacks; my teams placed 1st (2023) and 2nd (2024) at the final competition ([details](/robotics/#autonomous-racecar-mit-beaver-works-summer-institute)).

Research
======
* **Continual learning on foundation models**, 2025 – present: the Label Vector Pool, LVP-CLIP (CVPRW 2025, oral) and LVP+ (ACML 2026) ([details](/continual_learning/))
* **Prompt-based domain-incremental learning**, 2024 (ECAI 2024)
* **Hardware acceleration and embedded systems**, 2022 – present: FPGA DNN accelerator, packet-inspection security switch ([details](/projects/))
* **Semantic SLAM**, 2022 – 2023 (SSCI 2023), plus earlier robotics projects ([details](/robotics/))

Publications
======
  <ul>{% for post in site.publications reversed %}
    {% include archive-single-cv.html %}
  {% endfor %}</ul>

Peer review
======
* Conferences: AAAI, ICCV, ICLR
* Journals: IEEE Transactions on Multimedia, IEEE Transactions on Computers, IEEE Transactions on Neural Networks and Learning Systems, Pattern Recognition

Skills
======
* **Programming:** Python (PyTorch), C/C++, Verilog
* **Machine learning:** LLMs, VLMs, deep learning, reinforcement learning, prompt engineering, Transformers
* **Robotics:** ROS/ROS2, simulation environments, embedded systems, sensor fusion
* **FPGA:** Vivado, HLS, Vitis, ANN accelerators, AXI-Lite/AXI-Stream
