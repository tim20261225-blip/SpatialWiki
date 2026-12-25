# 2. Taxonomy of 3D Vision Technologies

3D vision technologies are usually described along two dimensions:

- **Ranging principle**: optical triangulation, time of flight, and other methods based on imaging models or priors;
- **Light source**: passive (ambient light only) or active (built-in light source).

The two dimensions are not fully independent: time of flight always carries its own light source and is therefore active; the other two groups can be passive or active depending on implementation.

![Taxonomy of 3D vision technologies by ranging principle; blue = passive, green = active](Taxonomy-asserts/01.png)

## 2.1 Optical Triangulation

Depth is solved geometrically by imaging the same scene point, or projecting a known beam onto it, from both ends of a baseline. It can be **passive** — stereo vision uses two cameras under ambient light — or **active** — active stereo projects texture, structured light projects a known pattern (speckle, fringes, etc.) and laser triangulation projects point or line beams, creating matchable features or rays with known direction. In practice a structured light system is often regarded as a stereo system with one camera replaced by a projector; the projector acts as an inverse camera.

## 2.2 Time of Flight (ToF)

ToF does not rely on baseline or surface texture; depth is solved from the round-trip time or phase delay of the reflected light. By timing principle it splits into **indirect ToF (iToF)** — the phase delay of modulated light over the round trip, implemented as continuous wave (CW) or pulsed (Pulse) — and **direct ToF (dToF)** — the round-trip time of a pulse measured directly by a timer, including area-array dToF and scanning LiDAR.

## 2.3 Other Methods

Structure from motion (SfM) and pure visual SLAM, learned monocular depth, photometric stereo, shape from defocus, light-field cameras, interferometry and polarimetry. They recover depth or surface shape from multi-view geometry, learned priors, shading or defocus cues, light-field angular information, interference fringes or polarization; they mostly yield sparse point clouds, relative depth or relative shape — absolute scale and density vary by method — and are used mainly for 3D reconstruction, shape inspection and research.

## 2.4 The Two Principles Compared

| | Optical triangulation | Time of flight |
| --- | --- | --- |
| Ranging basis | Baseline, focal length and correspondences (disparity; phase or codes in structured light) | Round-trip time or phase delay of light |
| Baseline | Required (camera–camera, camera–projector or camera–laser) | Not required |
| Surface texture | Passive relies on texture; active projects texture, patterns or beams | Not required |
| Accuracy vs distance | Degrades roughly as Z² | dToF fairly uniform over range; iToF degrades with distance |
| Occlusion and shadow | Baseline angle causes occlusion | Near-coaxial, little occlusion |
| Ambient light | Active methods affected by strong light; passive methods limited by lighting and texture | Affected by strong sunlight, needs suppression |
