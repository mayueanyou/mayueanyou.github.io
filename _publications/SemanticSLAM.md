---
title: "SemanticSLAM: Learning based Semantic Map Construction and Robust Camera Localization"
collection: publications
category: conferences
permalink: /publication/SemanticSLAM
excerpt: 'An end-to-end visual-inertial odometry system that uses semantic features from an RGB-D sensor to build a semantic map and localize the camera robustly, improving pose estimation by 17% over existing VSLAM algorithms.'
date: 2023-12-05
venue: '2023 IEEE Symposium Series on Computational Intelligence (SSCI)'
paperurl: 'https://arxiv.org/abs/2401.13076'
bibtexurl: '/files/publications/semanticslam-ssci2023/bibtex.bib'
citation: 'Li, Mingyang, Yue Ma, and Qinru Qiu. &quot;SemanticSLAM: Learning based semantic map construction and robust camera localization.&quot; In <i>2023 IEEE Symposium Series on Computational Intelligence (SSCI)</i>, pp. 312-317. IEEE, 2023.'
---

[Paper (arXiv)](https://arxiv.org/abs/2401.13076) · [Code](https://github.com/Leomingyangli/SemanticSLAM) · [BibTeX](/files/publications/semanticslam-ssci2023/bibtex.bib) · [Project page](/robotics/#semantic-slam)

## Idea

SemanticSLAM builds a semantic map of an indoor environment from an RGB-D camera, and uses that map for camera localization. A convolutional LSTM corrects errors during map construction. The system is scene-agnostic (no retraining for new environments), works even with infrequent camera input, and improves pose estimation by 17% over existing visual SLAM algorithms. The resulting map is interpretable and can be used directly for path planning, obstacle avoidance and robot navigation.

## Results

Evaluated on a Gazebo indoor dataset recorded with a simulated TurtleBot3 (30 scenes, camera frames slower than 1 Hz). On scenes it never saw during training, SemanticSLAM reaches an average position error of **2.39** grid cells versus 3.90 for MapNet and 3.97 for DeepVO, and a direction error of **57°** versus 92° for MapNet. ORB-SLAM2 couldn't track at all at this frame rate.

## Videos

<iframe width="560" height="315" src="https://www.youtube-nocookie.com/embed/PwJyZiqeDXI" title="Gazebo SLAM Demo" frameborder="0" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

<iframe width="560" height="315" src="https://www.youtube-nocookie.com/embed/Z1JcQ1mO-Qo" title="Gazebo SLAM data collection" frameborder="0" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## My contribution

- Built an RGB-D object dataset and trained a YOLO detector from scratch (over 97% accuracy).
- Built an office simulation environment in Gazebo to evaluate the robot's SLAM and image-processing performance.
- Designed the ROS-based autonomous navigation system that ran exploration and data collection at the same time.
