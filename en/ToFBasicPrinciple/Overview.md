# 1. Overview of 3D Vision

Humans perceive the 3D world with two eyes: besides color and brightness, we judge distance, shape and spatial position. A conventional 2D image is a planar projection that loses scale and depth; 3D vision adds distance information to each pixel so that machines can measure, locate and reconstruct the real world.

**From 2D to 3D**

3D vision output commonly takes three forms:

- **Depth map**: each pixel records the distance to the camera Z(u, v), usually in mm or m, often mapped to false color;
- **Point cloud**: 3D coordinates (X, Y, Z) obtained by back-projecting the depth map with camera intrinsics, used for dimensional measurement, pose estimation and surface reconstruction;
- **RGB-D**: a depth map combined with a registered color image.

![2D image (left) and its depth map in false color (right)](../../zh-cn/ToFBasicPrinciple/Overview-asserts/01.png)

**Where depth comes from**

Physically, optical depth acquisition reduces to two basic routes:

- **Optical triangulation**: observe the same scene point from two known positions (two cameras, or a projector and a camera) and solve depth from the angle between the two lines of sight (or their image-plane displacement, the disparity). Passive stereo relies on ambient light, while structured light, active stereo and laser triangulation project patterns or beams of their own; all four follow the optical triangulation principle.
- **Time of flight**: measure the round-trip time of a light signal (dToF) or the phase delay of modulated light (iToF). A single camera measures distance without baseline or surface texture. LiDAR is, in principle, a scanning or area-array form of ToF.

Structure from motion (SfM), visual SLAM, shape from defocus, photometric stereo, light-field cameras and interferometry neither project known patterns nor measure time of flight; they infer depth and shape from multi-view geometry, imaging models or cues such as shading, defocus and phase. They are mainly used for 3D reconstruction and precision shape measurement and are grouped under [other methods](en/ToFBasicPrinciple/Taxonomy.md?id=_23-other-methods).

**Typical applications**

Consumer electronics (face recognition and payment, AR/VR, phone autofocus), robotics (obstacle avoidance, navigation, grasping), industry (dimensional measurement, defect inspection, guidance), automotive (in-cabin monitoring, autonomous driving), medical and security.
