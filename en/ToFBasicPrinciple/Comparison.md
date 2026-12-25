# 5. Characteristics of 3D Vision Technologies

The table summarizes the main characteristics of mainstream 3D vision routes. Values are typical industry ranges; actual figures vary with devices, baseline, product design and target scene, so selection should rely on measured data. Passive stereo range depends on baseline length; dToF error is fairly uniform over its range, with centimetre level as a typical value.

| | Passive stereo | Active stereo | Speckle structured light | Fringe structured light | iToF | dToF | LiDAR |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Class | Optical triangulation | Optical triangulation | Optical triangulation | Optical triangulation | Time of flight | Time of flight | Time of flight |
| Principle | Stereo disparity | Two cameras + texture projection | Speckle pattern | Phase-shifted fringes | Phase delay of modulated light | Pulse round-trip time | Pulse round-trip time + scanning/array |
| Range | 0.3–20 m | 0.2–5 m | 0.2–2 m | 0.2–2 m | 0.1–5 m | 0.1–10 m and beyond | 1–200 m |
| Accuracy | Medium, degrades as Z² | Medium, degrades as Z² | Millimetre level (near) | Sub-millimetre (near) | Millimetre to centimetre | Centimetre level | Centimetre to millimetre |
| Resolution | High (near RGB) | Medium-high | Medium (VGA class) | Medium-high | Medium (QVGA–1M) | Medium-low (VGA class) | Low (sparse) |
| Frame rate | 30–60 fps | 30–60 fps | Single frame | Multi-frame (2–10 fps) | 30–60 fps | Medium-high | 10–20 Hz |
| Textureless | Poor | Strong | Strong | Strong | Strong | Strong | Strong |
| Ambient light | Medium | Medium | Weak | Weak | Fairly strong | Strong | Strong |
| Cost | Low | Low to medium | Low to medium | Medium to high | Medium | Medium to high | High |
| Applications | Mobile photography, robotics, 3D reconstruction | Robot avoidance, 3D reconstruction | Face recognition, access control, near avoidance | Industrial inspection, medical scanning | Consumer electronics, robotics, face payment | Mobile AR, automotive, robotics | Autonomous driving, mapping |

**Selection by requirement**

| Requirement | Preferred route |
| --- | --- |
| Near range, high accuracy, textureless scene | Structured light (speckle / fringe) |
| Near-to-mid range, high frame rate, full-frame depth | iToF |
| Mid-to-long range, strong ambient light | dToF / LiDAR |
| Low cost, high resolution, rich texture | Stereo (passive / active) |

**Selection notes**

- **Range and accuracy**: optical triangulation routes (stereo, structured light) lose accuracy roughly as Z² and suit near-to-mid range; dToF error is fairly uniform over the range and suits mid-to-long range; iToF accuracy falls with distance and suits near-to-mid range.
- **Scene conditions**: choose an active method for textureless scenes; prefer dToF / LiDAR in strong sunlight or at long range; avoid multi-frame fringe structured light for fast-moving scenes.
- **System constraints**: passive stereo has the lowest cost but demands compute and calibration; iToF gives full-frame depth at high frame rate but is affected by multipath and reflectivity; LiDAR performs best at range but costs more and is larger.
- **Other routes**: monocular SfM, light-field, interferometry and polarimetry are mainly used for 3D reconstruction, precision shape measurement or research, and are not regular choices for general depth cameras.
