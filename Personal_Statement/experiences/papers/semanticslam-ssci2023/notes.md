# SemanticSLAM: Learning based Semantic Map Construction and Robust Camera Localization

**Authors:** Mingyang Li, Yue Ma, Qinru Qiu (Syracuse University)
**Venue:** 2023 IEEE Symposium Series on Computational Intelligence (SSCI), pp. 312–317. arXiv:2401.13076 (cs.RO).
**Funding:** NSF IUCRC ASIC center (CNS-1822165), NSF CNS-2148253

| | |
|---|---|
| Paper (in this folder) | `paper.pdf` (arXiv v1) |
| arXiv | https://arxiv.org/abs/2401.13076 |
| Code | https://github.com/Leomingyangli/SemanticSLAM |
| Demo videos | https://youtu.be/PwJyZiqeDXI (Gazebo SLAM Demo), https://youtu.be/Z1JcQ1mO-Qo (Gazebo SLAM data collection) |

## One-line summary

A visual-inertial SLAM system that localizes by matching **semantic** observations (object classes projected to a top-down grid) against a learned semantic map. A ConvLSTM corrects map errors over time, and IMU cross-checking bootstraps the start of a mission. It works with infrequent camera frames (< 1 Hz), where keypoint SLAM fails.

## Problem

- Keypoint VSLAM (ORB-SLAM) needs frequent, continuous frames to match features, which means high compute and storage of keyframes.
- Relative pose regression accumulates drift at low frame rates. Absolute pose regression is scene-specific and needs retraining.
- MapNet (the closest prior work) stores image features, which change with viewpoint and can't be used directly for planning.

## Method

1. **Semantic feature extraction and projection:** detect foreground objects with a pretrained YOLO, segment them with SAM, and project their class labels onto an egocentric h×h top-down observation map using depth.
2. **Visual pose estimation:** rotate the observation to R orientations (spatial transformer) and correlate it with the global map via 2D convolution, which gives a pose probability field over R × H × W.
3. **Inertial cross-check:** compute an IMU-based pose estimate. If the visual estimate disagrees by more than the maximum IMU noise, use the IMU estimate. This bounds the error early in a mission and speeds up training.
4. **Map update:** project the observation into world coordinates (transposed convolution over the pose distribution). Update only a region of interest around the estimated pose with a **ConvLSTM** that learns what to remember or forget. Trained with KL divergence against the ground-truth map.

## Experiments

- **Dataset ("IndoorScenes"):** generated in **Gazebo** with a simulated **TurtleBot3**. RGB-D at 640×480 with a 90° field of view, images sampled at **under 1 Hz**, IMU with Gaussian and bias noise. 30 scenes × 3 trajectories. Map 33×33 (300 mm cells), 360 orientation levels.
- **Results** (average position error in grid cells, direction error in degrees; lower is better):

| Method | Intra-scene | Cross-scene (unseen scenes) |
|---|---|---|
| DeepVO | 2.29, 87.31 | 3.97, 103.7 |
| MapNet | 2.40, 106.1 | 3.90, 92.42 |
| ORB-SLAM2 | fails (too few matched keypoints) | fails |
| SemanticSLAM (visual) | 2.14, 49.37 | 3.24, 67.73 |
| **SemanticSLAM (visual + inertial)** | **1.61, 34.64** | **2.39, 57.11** |

- **Ablation (cross-scene, from MapNet):** semantic features: APE −2%, DE −14%. Adding the ConvLSTM: a further −17% APE, −19% DE. Adding the inertial cross-check: a further −35% APE, −18% DE.
- **Map construction:** the ConvLSTM map has lower error than heuristic leaky-integration updates under real-camera, obstructed and ideal inputs, and its error keeps falling over time.
- **Headline "17%"** (abstract): improvement in pose estimation over existing VSLAM algorithms.

## My role (from the resume)

Built the RGB-D object dataset and trained the YOLO detector (over 97% accuracy); built the Gazebo office simulation environment; designed the ROS navigation system that ran exploration and data collection simultaneously; integrated projected semantic features into localization and mapping.

## Ready-to-use phrasing

- Co-developed **SemanticSLAM**, a learning-based visual-inertial SLAM system that localizes from semantic object maps and works with **sub-1 Hz camera input**, where ORB-SLAM2 fails.
- **Cut position error by 39%** on unseen scenes versus MapNet (2.39 vs 3.90 grid cells), and reduced direction error by 38% (57.11° vs 92.42°).
- Built the **Gazebo** office simulation environment and a **ROS** navigation system that runs exploration and data collection at the same time.

## BibTeX

```bibtex
@inproceedings{li2023semanticslam,
  title     = {{SemanticSLAM}: Learning Based Semantic Map Construction and Robust Camera Localization},
  author    = {Li, Mingyang and Ma, Yue and Qiu, Qinru},
  booktitle = {2023 IEEE Symposium Series on Computational Intelligence (SSCI)},
  pages     = {312--317},
  publisher = {IEEE},
  year      = {2023}
}
```
