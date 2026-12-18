---
layout: archive
title: "Robotics"
permalink: /robotics/
author_profile: true
redirect_from:
  - /robotics
---
{% include base_path %}

Perception, mapping and learning-based control for mobile robots and manipulators, built with ROS/ROS2, Gazebo simulation and real hardware.

## Semantic SLAM
*2022 – 2023 · [SSCI 2023 paper](/publication/SemanticSLAM)*

A ground robot builds a semantic map of an indoor environment from RGB-D input and uses it for robust camera localization. It still works when camera frames arrive less than once per second, where keypoint-based SLAM fails. On unseen scenes it cuts position error by 39% compared with MapNet. ([Code](https://github.com/Leomingyangli/SemanticSLAM))

- Built an RGB-D object dataset and trained a **YOLO** detector from scratch, reaching over **97%** accuracy.
- Built an office **simulation environment** in Gazebo to evaluate the robot's SLAM and image-processing performance.
- Designed a **ROS** autonomous navigation system that runs exploration and data collection at the same time.
- Integrated projected semantic features to make localization and mapping more robust and to construct the semantic map.

**Videos:** simulated runs and data collection in Gazebo.

<iframe width="560" height="315" src="https://www.youtube-nocookie.com/embed/PwJyZiqeDXI" title="Gazebo SLAM Demo" frameborder="0" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

<iframe width="560" height="315" src="https://www.youtube-nocookie.com/embed/Z1JcQ1mO-Qo" title="Gazebo SLAM data collection" frameborder="0" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## Autonomous RACECAR: MIT Beaver Works Summer Institute
*Teaching Assistant · Summer 2023 and Summer 2024*

- Taught and mentored a team of high-school students in **ROS2**, building an autonomous racing stack that fuses **LiDAR and RGB-D** data for wall, line and lane following, cone slalom and precision parking.
- The teams I mentored took **1st place (2023)** and **2nd place (2024)** in the final competition at MIT.

## DRL-based UAV Trajectory Planning
*[ASP-DAC 2022 paper](/publication/UAV-DRL-Pruning)*

Co-authored an integrated training-and-pruning framework for deep-reinforcement-learning UAV trajectory planning. It removes 67% of the network's weights and cuts inference FLOPs by 4.43×, so the policy fits small onboard computers.

## Turtlebot3 Autonomous Driving in a Racetrack
*2020*

Engineered a **Deep Q-Network (DQN)** that maps depth-image observations to discrete driving actions, using **experience replay** for stable training convergence.

## Intelligent Math Question Solving Manipulator
*2019*

A robot arm that reads simple math equations, solves them, and writes the answer, with an adaptive method for writing digits at different angles and scales.

## More videos

<iframe width="560" height="315" src="https://www.youtube-nocookie.com/embed/VxoOjULe-Us" title="Gazebo Maze" frameborder="0" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
