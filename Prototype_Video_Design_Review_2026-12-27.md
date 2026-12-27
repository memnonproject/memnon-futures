# Prototype video inventory and preliminary design review

2026-12-27 — SOTA Memnon Project

## Verified archive inventory

The main branch of [memnon-archive/04_Prototypes](https://github.com/memnonproject/memnon-archive/tree/main/04_Prototypes) contains three video files, verified against repository tree 0f367f3766f5ff10e3b058a521bd3cfa3c5aa0bf:

- [Solar_Thermal_Organ_Field_Test_1.MP4](https://github.com/memnonproject/memnon-archive/blob/main/04_Prototypes/Solar_Thermal_Organ_Field_Test_1.MP4) — 11,031,541 bytes; recovered screen recording of legacy field test, according to Michael Duffey. Original YouTube reference: https://www.youtube.com/watch?v=Vv0ulNLRkWM.
- [indoor rig thermoacoustic video.mov](https://github.com/memnonproject/memnon-archive/blob/main/04_Prototypes/indoor%20rig%20thermoacoustic%20video.mov) — 31,038,059 bytes.
- [memnon indoor bluemoon prototype1.mp4](https://github.com/memnonproject/memnon-archive/blob/main/04_Prototypes/memnon%20indoor%20bluemoon%20prototype1.mp4) — 52,574,651 bytes.

File presence is verified; full audiovisual inspection, playback integrity, dimensions and timing are not verified in this review. The following design observations derive from prior discussions with the inventor, not a fresh frame-by-frame analysis.

## Preliminary engineering observations

- Indoor electrically heated resonators provide a useful controlled test platform for separating acoustic onset and pitch behavior from solar variability. The inventor describes wire heating, porous stacks, sliding trombone-like sleeves, individual servo/crank mechanisms and a shared Arduino controller. Exact configuration of each recording remains to be established.
- The outdoor solar organ demonstrates the intended integration of concentrated sunlight and variable-length resonators according to the inventor's account. Reported limitations include jerky pitch actuation, ceramic stack degradation and lengthy field setup. Quantitative performance is not established.
- Separate the thermal-to-acoustic energy pathway from the actuation pathway in future models. Use effective acoustic length and measured boundary conditions rather than assuming an ideal open or closed pipe. Include thermal lag, onset/extinction thresholds and sleeve friction. Crank geometry introduces nonlinear displacement and potentially uneven pitch change; characterize backlash and binding before redesign.
- For solar models, represent dish aperture, focal spot, receiver interception, optical losses, absorbed power and heat losses separately. Do not equate incident solar power with acoustic output. Model tracking or intentional off-axis illumination and safe defocus.
- A passive bimetal actuator could drive a sleeve or a shade, but available force, stroke and work must be measured under load before coupling to a resonator. First demonstrate reliable autonomous shade reciprocation with adjustable spring preload and low friction. Avoid assuming the current reciprocator can directly replace a servo.
- For Cloud Choreography, use independently varying thermal time constants, thresholds and phases across units; do not prescribe synchronized motion unless justified by shared illumination. The legacy organ can inform visible mechanism geometry and motion realism without implying that its electronic control is the desired final architecture.

## Follow-up review protocol

Inspect each recording with timestamps; identify components and motion paths; estimate dimensions only with a known scale; extract cycle periods and sleeve travel where observable; analyze audio pitch trajectories where recording quality permits. Cross-check against the archive's 03_Engineering_methods_and_data/indoor rigs with servo crank and pistons (including Crank_Position.xlsx and IR frequency design1.xlsx), solar collector design files, SOTA experimental data.xls and solar bimetallic engines documentation. These supporting filenames are present in the archive but their contents have not been independently analyzed for this note. Record uncertainties and distinguish measured values, inventor recollections and proposed designs. Preserve the archive unchanged; update this review in Futures as evidence becomes available.
