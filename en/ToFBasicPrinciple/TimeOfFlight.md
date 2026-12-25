# 4. Time of Flight (ToF)

Time of Flight (ToF) directly measures the time a light signal takes to travel to the object and back, or the phase delay accumulated on the round trip:

- **dToF (direct ToF)**: a timing circuit measures the pulse round-trip time Δt directly;
- **iToF (indirect ToF)**: measures the phase delay Δφ of modulated light and converts it to distance; subdivided into continuous-wave (CW) and pulsed (Pulse) modulation.

ToF needs neither baseline nor surface texture; a single image sensor outputs a full-frame depth map.

## 4.1 dToF: Direct Time Measurement

dToF records the time difference Δt from pulse emission (t_start) to the reflected return (t_stop):

$$
d = \frac{c\,\Delta t}{2}
$$

where c is the speed of light. The principle is simple, but the devices are demanding: the emitter must produce narrow pulses (VCSEL or EEL), the receiver needs single-photon avalanche diodes (SPAD) and picosecond time-to-digital converters (TDC), and pile-up as well as ambient light must be suppressed. The dToF ranging error is roughly constant over the range instead of growing with distance, which suits mid-to-long range measurement.

![dToF ranging principle](../../zh-cn/ToFBasicPrinciple/TimeOfFlight-asserts/02.gif)

A single-point dToF sensor scans the scene point by point — the basic form of scanning LiDAR — while an area-array SPAD sensor images without scanning:

![Single-point ToF scanning the scene](../../zh-cn/ToFBasicPrinciple/TimeOfFlight-asserts/05.gif)

## 4.2 iToF: Indirect Phase Measurement

### CW iToF (continuous wave)

CW iToF modulates the light source into a sine wave of frequency f_mod. The sensor samples the returned light in several phase windows (usually four, i.e. 4-tap) to obtain the phase delay Δφ relative to the emitted signal:

$$
d = \frac{c\,\Delta\varphi}{4\pi f_{\mathrm{mod}}}
$$

The maximum unambiguous distance for single-frequency modulation is:

$$
d_{\max} = \frac{c}{2 f_{\mathrm{mod}}}
$$

Beyond it the phase wraps (range aliasing). Real systems use multi-frequency modulation to resolve ambiguity, which also helps identify and suppress multipath interference (MPI).

![CW iToF principle](../../zh-cn/ToFBasicPrinciple/TimeOfFlight-asserts/03.gif)

CW iToF builds on standard CMOS processes (e.g. back-illuminated), with fast readout, high frame rate and full-frame output. The downside is that each frequency requires multiple samples and multi-frame processing, so the signal processing is complex; long-range or bright-ambient scenes need higher emission power, bringing heat and stability issues.

### Pulse iToF (pulsed)

Pulse iToF modulates the light source into a square wave of frequency f_mod. Each pixel has two complementary electronic shutters S1 and S2 synchronized with the emitted pulse, accumulating charges Q1 and Q2. With 50% duty cycle and opposite shutter phases:

$$
\begin{aligned}
\Delta\varphi &= \pi\,\frac{Q_2}{Q_1 + Q_2} \\
d &= \frac{c\,\Delta\varphi}{4\pi f_{\mathrm{mod}}}
\end{aligned}
$$

Pulse iToF computes distance from two integrations, requiring little computation and modest backend platforms; short, high-energy pulses also improve ambient-light robustness and motion-blur tolerance. Like CW iToF, it is still bounded by the maximum unambiguous distance, and bright ambient light calls for multi-frequency operation or higher power.

![Pulse iToF principle](../../zh-cn/ToFBasicPrinciple/TimeOfFlight-asserts/04.gif)

## 4.3 Components of a ToF Camera

A ToF camera acquires full-frame depth in an area-array manner without scanning parts. It generally consists of emission, reception, timing and computation units:

![Components of a ToF camera](../../zh-cn/ToFBasicPrinciple/TimeOfFlight-asserts/01.gif)

**Emitter**: a light source (LED or VCSEL / laser diode) with driver circuitry emitting infrared light according to the modulation signal, typically at 850 nm or 940 nm. iToF emits continuous sine or square modulated light at tens of MHz up to 100 MHz; dToF emits nanosecond to picosecond pulses.

**Receiving optics**: a lens focuses the returned light onto the sensor; a narrowband filter in front of the lens passes only the source wavelength, suppressing ambient noise and overexposure.

**Sensor**: iToF uses demodulation pixels (2-tap or 4-tap charge modulation) that integrate photocharge in different phase windows; dToF uses a SPAD array with TDC to record photon arrival times. Because the pixel structure is complex, ToF pixels are noticeably larger than those of ordinary image sensors.

**Timing and control**: generates the emitter drive signal and keeps it strictly synchronized with sensor exposure and demodulation. Timing precision directly sets ranging precision: in dToF, 1 ns of timing error corresponds to about 15 cm of distance error (c × 1 ns / 2 ≈ 15 cm).

**Computation**: solves phase/time, performs temperature and nonlinearity calibration, multipath suppression, filtering and point-cloud generation, and outputs depth data over USB, Ethernet, MIPI or other interfaces.

Hardware differences between iToF and dToF:

| | iToF | dToF |
| --- | --- | --- |
| Light source | CW or pulse-modulated LED / VCSEL | Narrow-pulse VCSEL / EEL laser |
| Sensor | Demodulation pixels (charge integration) | SPAD array + TDC |
| Ranging basis | Phase delay Δφ | Time of flight Δt |
| Typical range | 0.1–5 m | 0.1–10 m and beyond |

## 4.4 Errors and Limits

ToF accuracy is limited by signal-to-noise ratio, modulation frequency and device timing, typically at millimetre-to-centimetre level. Main error sources:

- **Multipath interference (MPI)**: a pixel also receives light reflected from other paths (wall corners, glass, floor), biasing the phase/time estimate; it is the dominant error of iToF in complex scenes;
- **Reflectivity and material**: highly reflective or specular surfaces cause overexposure and crosstalk; dark or absorbing surfaces return weak echoes; different materials also introduce phase offsets (iToF needs reflectivity/distortion calibration);
- **Ambient light**: strong sunlight background can drown the echo, requiring narrowband filtering, higher emission power or multi-sampling/multi-frequency suppression;
- **Temperature and device nonlinearity**: continuous operation causes thermal drift, and non-ideal sine/square source waveforms create systematic deviations;
- **Range ambiguity**: iToF is bounded by the maximum unambiguous distance and needs multi-frequency unwrapping; dToF is constrained by timer range and pulse repetition rate.
