---
layout: archive
title: "Projects"
permalink: /projects/
author_profile: true
---
{% include base_path %}

Industry research and hardware acceleration work, from time-series foundation models to FPGA accelerators.

## Proactive Anomaly Prediction: Toyota InfoTech Labs
*Research Scientist Intern · Mountain View, CA · Summer 2026*

- Built a **proactive anomaly prediction** pipeline that embeds sliding windows of multichannel time-series data with a pretrained **Time Series Foundation Model (TSFM)** and outputs a fault-probability vector for each future time step in the prediction horizon.
- Adapted my published [Label Vector Pool](/continual_learning/) method from vision to multichannel time series, as a **non-parametric memory bank**. Query embeddings retrieve the top-k historical patterns, whose label vectors are fused by inverse-distance weighting into a calibrated fault-probability trajectory, with no learned retrieval weights.
- Improved detection accuracy from **71.6% to 82.3%** in a continual-learning study by streaming new experience into the memory bank. A k-means-compressed pool matched that accuracy with **37% of the storage**, enabling retraining-free deployment on fixed edge hardware.

## DNN Inference Accelerator on FPGA
*2024 – present*

- Designed a custom **hardware accelerator for DNN inference** on a **Xilinx FPGA**, using **High-Level Synthesis (HLS)** to translate C++ descriptions into optimized RTL.
- Optimized the data path for parallelism and data reuse, and integrated the core into an **FPGA SoC** with **AXI-Lite/AXI-Stream** interfaces to an Arm host, delivering higher inference throughput per watt than the CPU/GPU baseline.

## Security Switch
*2022 – 2024*

- Architected a high-throughput **packet inspection IP core** in HLS that matches payloads against a hardware rule table, implemented on the **Xilinx ZCU102** with Vivado.
- Validated it through hardware/software co-design: bare-metal C test applications in **Vitis**, plus a full **embedded Linux** image built with **PetaLinux** and deployed via SD card.
- Built a PetaLinux meta-layer that lets **containerized (Docker) applications** run directly on the ZCU102.
