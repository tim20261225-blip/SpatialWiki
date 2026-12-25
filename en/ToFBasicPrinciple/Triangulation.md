# 3. Optical Triangulation

A point in the camera image defines only one line of sight; depth needs a second constraint: the line of sight of another camera, a projector coordinate decoded from a pattern, or a laser beam of known direction. Optical triangulation takes the intersection of the two lines as the scene point; the baseline length B and the angle between them set the distance — a larger angle (or larger image displacement, the disparity) gives finer depth resolution.

The four common routes are geometrically the same thing; they differ only in **who sits at each end of the baseline** and **where the second constraint comes from**:

| Route | Baseline | Source of correspondence | Acquisition | Characteristics |
| --- | --- | --- | --- | --- |
| <span class="nw">Passive stereo</span> | <span class="nw">camera–camera</span> | two-image matching (needs texture) | single frame, full-field | no light source of its own; fails on textureless surfaces |
| <span class="nw">Active stereo</span> | <span class="nw">camera–camera</span> | two-image matching (projected texture helps) | single frame, full-field | projector only adds texture, not part of the solution |
| <span class="nw">Structured light</span> | <span class="nw">camera–projector</span> | pattern decoded to projector coordinates | single- or multi-frame, full-field | high accuracy; sensitive to ambient light and motion |
| <span class="nw">Laser triangulation</span> | <span class="nw">camera–laser</span> | calibrated laser plane / ray | point or line scanning | high accuracy, ambient-light robust; needs scanning |

## 3.1 Passive Stereo

With no light source of its own, two cameras separated by baseline B capture the same scene synchronously. The horizontal shift of the same scene point between the two images is the disparity d; by similar triangles:

![Stereo vision geometry](Triangulation-asserts/01.png)

$$
Z = \frac{f \cdot B}{d}
$$

where f is the focal length in pixels, B the baseline and d the disparity in pixels. The pipeline is: **camera calibration** (intrinsics, extrinsics and distortion, commonly Zhang's checkerboard method) → **rectification** (row alignment so disparity is searched horizontally) → **stereo matching** (per-pixel correspondence, commonly semi-global matching SGM or learned matchers) → **triangulation**, yielding a disparity map, depth map and point cloud.

**Error and limits**: differentiating the equation gives

$$
\Delta Z \approx \frac{Z^{2}\,\Delta d}{f \cdot B}
$$

With fixed disparity quantization, depth error grows with the square of distance. A larger baseline B or focal length f improves accuracy but shrinks the overlap field of view and enlarges the near blind zone and occlusion, so range and accuracy must be traded off. Stereo relies entirely on ambient light and scene texture: blank walls, uniform objects, repeated patterns, low light or glare cause matching failures and holes; it also demands matching compute and stable calibration.

**Typical uses**: mobile computational photography, robot obstacle avoidance, drones and 3D reconstruction.

## 3.2 Active Stereo

An infrared texture projector is added beside the stereo pair to cast random texture onto the scene, enabling reliable matching on textureless, uniform surfaces. The baseline is still camera–camera: the projector only supplies texture and takes no part in depth computation — which is the dividing line from structured light: **active stereo matches two camera images, whereas structured light establishes correspondence between the projector pattern and the camera image**.

Active stereo works from a single frame, typically over a few metres, and accuracy again degrades as Z²; projected texture contrast falls with distance and ambient light, so it suits indoor and short-to-medium range scenes — the Intel RealSense D400 series being a typical example.

## 3.3 Structured Light

Structured light replaces one camera of the stereo pair with a projector: the projector casts a known coded pattern, the camera captures the pattern deformed by surface height, and the pattern displacement (phase, code or speckle correlation peak) fixes the correspondence between camera pixels and projector coordinates; depth then follows from projector–camera triangulation over the baseline. A projector is an inverse camera, so structured light is geometrically equivalent to stereo.

![Structured light triangulation](Triangulation-asserts/02.png)

By pattern and acquisition, two common types:

- **Speckle structured light**: projects pseudo-random speckles and matches them by local correlation in a single frame; high frame rate, low cost, accuracy typically at millimetre level, suitable for face recognition, access control and near-range obstacle avoidance at 0.2–2 m.
- **Fringe structured light**: projects sinusoidal fringes, using phase shifting (PSP) with Gray code or multi-frequency heterodyne unwrapping; accuracy reaches sub-millimetre level, but multiple frames are required, so it is sensitive to motion blur and projector nonlinearity. Used in industrial inspection and medical scanning.

## 3.4 Laser Triangulation

A laser casts a point or a line onto the measured surface, and a camera images the spot or stripe from the other end of the baseline. The direction of the beam — a ray for a point laser, a plane for a line laser — is calibrated at assembly and acts as the known geometric constraint; the position of the spot or stripe in the image gives the camera line of sight, and the intersection of the two yields the scene point:

![Laser triangulation](Triangulation-asserts/03.png)

$$
Z = \frac{B}{\cot\alpha + \cot\beta}
$$

where α is the angle between the camera line of sight and the baseline, fixed by the stripe position in the image, and β is the angle between the laser beam and the baseline, fixed by the mounting angle.

Its relation to the other three routes needs stating plainly: geometrically a line laser is structured light projecting a single stripe and a point laser is structured light projecting a single dot, so laser triangulation is the one-dimensional special case of active triangulation, not a fourth independent principle; if it has to be merged, it belongs with structured light, not with active stereo (whose projector takes no part in the computation). It is listed separately in engineering because correspondence is not decoded from a pattern but given directly by the calibrated laser plane: no coding or phase unwrapping, and the stripe centre comes from a single frame; energy concentrated in a thin beam plus a narrowband filter makes it robust to ambient light. The price is one line or one point per frame, so a surface requires stage translation, robot motion or a scanning mirror.

**Typical uses**: line-laser profile sensors for weld seam tracking and industrial profile or surface-defect inspection; point-laser displacement sensors for distance and thickness measurement.

## 3.5 Common Constraints

All four routes share the same geometry and the same set of limits: triangulation needs a baseline angle (typically greater than 15°) to keep sensitivity, at the cost of shadows and unmeasurable regions on steep surfaces and steps; depth error grows with the square of distance, so range and accuracy must be balanced; active methods rely on pattern or beam contrast and need narrowband filters and higher projection power under strong ambient light; passive methods depend entirely on ambient light and scene texture.
