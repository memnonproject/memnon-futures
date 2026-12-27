# SOTA Memnon: Prototype video evidence and design implications

**Revision 1.1 — 2026-12-27**  
Michael R. Duffey's original prototypes; engineering synthesis for Memnon Futures. This expands and supersedes the preliminary review while preserving the archive inventory. It is a research/design checkpoint, not a validated design or safety assessment.

## 1. Primary source inventory — verified

The default branch of [memnon-archive/04_Prototypes](https://github.com/memnonproject/memnon-archive/tree/main/04_Prototypes) contains all three recordings below. The complete, non-truncated repository tree checked on December 27 was `0f367f3766f5ff10e3b058a521bd3cfa3c5aa0bf`.

| Archive file (exact name) | Bytes | Git blob SHA | Content review |
|---|---:|---|---|
| [Solar_Thermal_Organ_Field_Test_1.MP4](https://github.com/memnonproject/memnon-archive/blob/main/04_Prototypes/Solar_Thermal_Organ_Field_Test_1.MP4) | 11,031,541 | `0ca230db657571a0751e6dcacd056baeff41910b` | Fresh direct inspection of user's closely related 78 s recovered Library screen recording; not byte-identical to archive |
| [indoor rig thermoacoustic video.mov](https://github.com/memnonproject/memnon-archive/blob/main/04_Prototypes/indoor%20rig%20thermoacoustic%20video.mov) | 31,038,059 | `7a6120c4ebcbea980a879584ae318d25b9619488` | Previous motion/spectral study of 83.39 s recording, sampled frames and spectrogram independently re-examined in this review |
| [memnon indoor bluemoon prototype1.mp4](https://github.com/memnonproject/memnon-archive/blob/main/04_Prototypes/memnon%20indoor%20bluemoon%20prototype1.mp4) | 52,574,651 | `a41997763e72d71ee95b928a09ad7d900bc90b72` | Previous motion/spectral study of 42.75 s recording, embedded close-up and seven-frame linkage sequence re-examined here |

The field-test recovery from Michael's older YouTube account (original reference https://www.youtube.com/watch?v=Vv0ulNLRkWM) is an important milestone: the historical field test is now present together with the indoor tests in the project's own archive. The Library copy, `Solar_Thermal_Organ_Field_Test_1_trimmed.mp4` (11,077,139 bytes, 704 × 512, 30 fps, 78.0 s, audio present), is the timestamp basis of the solar observations below. The 63.4 s label in the previous study is not the full duration of this copy. Do not assume the archive and Library copies share an identical time origin or ending.

**Evidence classification.** (V) Fresh direct observation in sampled field-test frames; (P) previous saved audiovisual study, including its actual embedded frame strips and spectrograms; (D) archived engineering calculations/data fetched this pass and verified against Git blob hashes; (I) inventor's account from project discussions; (H) new engineering inference, design option or hypothesis. Raw indoor binaries could not be retrieved anew by the GitHub connector this pass. The earlier saved study, `Memnon_Prototype_Study.html` (Library, 27 December 2026), reports direct inspection of both indoor recordings and their blob identities; its visual and numerical evidence is preserved here in summarized form. This review is not a claim of new full-length playback of the two indoor files. Numerical acoustic estimates are from that study, not a second independent audio measurement.

## 2. Solar field test: optical and acoustic architecture

**V:** Frames at 6.67, 20, 26.67, 66.67 and 73.33 s show separately mounted, concave reflective dishes, long resonator-like members projecting outward approximately along their dish axes, and small darker receiver/end assemblies separated from the bowl centers. Several dishes are directed similarly; the camera's oblique views cause substantial foreshortening. Supports and receiver locations matter as much as the dish surfaces in a realistic CAD rendering. The recorded camera clips reflections and bright focal regions. Neither focal spot diameter nor flux, surface temperature, dish depth, or tube length can be measured from the brightness or uncalibrated perspective.

**V:** At 13.33 s there is a clear dark open tube mouth in the foreground; at 33–47 s a hand operates a projecting tube/member. At 50–62 s the camera provides a close-up of hand manipulation near the tube end; several dark apertures or features appear along its exterior, and finger position relative to these changes. The image alone cannot resolve the internal acoustic boundary or prove telescopic motion at this particular station. A boundary-impedance or aperture change, and/or variation of effective length, is plausible. Do **not** infer a measured axial sleeve stroke or assume that every variable-pitch mechanism in this footage is identical.

**P:** The archived study's solar spectrogram (mono 8 kHz, 300 ms Hann window, hop 30 ms) reports simultaneous narrowband components, changing independently across the following intervals. The estimates below are approximate and use the prior study's timebase.

| Interval (Library recording) | Reported frequency change | Model implication under constant sound speed and unchanged mode |
|---|---|---|
| 14–20 s | One band ~308 to ~296 Hz, near another ~296 Hz | Effective acoustic length ratio 308/296 = 1.041; initial separation ~12 Hz falls toward zero, potentially producing slowing beats |
| 34–37 s | One band ~218 to ~204 Hz while ~297 Hz remains approximately fixed | Effective length ratio 1.069; model independent resonator/voice states |
| 50–62 s | Prominent band ~141 to ~176 Hz during visible manual adjustment | Effective length ratio 0.801, ~20% reduction; ~384 cent rise. This is NOT a measured mechanical stroke or proof of an unchanged acoustic boundary. |
| ~13.5, 49, 63 s | Abrupt changes/cuts in recording | Do not estimate thermal onset/decay or response time across cuts |

A peak is not necessarily a separately identified resonator; harmonics, acoustic coupling and recording artifacts have not been ruled out. Simultaneous close components are a useful target for future sound simulations; if independent coherent oscillators are appropriate, their phase evolution naturally produces beats without a prescribed rhythmic envelope. No absolute SPL, acoustic efficiency, or irradiance should be extracted from uncalibrated screen-recording amplitude.

**H:** Maintain a fixed optical receiver near the intended focus and make the pitch-changing member separate from that receiver where appropriate. Render actual supports, visible clearances, independently oriented dishes and receivers, rather than a generic moving pipe passing through a mirror. Avoid depicting light rays as visible beams in clear air; show irradiated/highlighted surfaces and use separate ray-tracing overlays for explanatory diagrams. Use the legacy field arrangement to inform both the five-tube focal cluster and trough-collector alternatives, but do not transfer the actual alignment efficiency without optical calculations.

## 3. Electrically heated indoor rig: repeatability and drift

**P, I:** The saved montage shows four vertical stations in a fixed perforated-metal frame; individually mounted crank arms swing wire links, with moving metallic sleeves approximately along the resonator axes. The frame and mounts stay fixed. Michael describes wire-filament heating, porous ceramic stacks, individual servos and a common Arduino controller. These electrical details are supported by prior discussions and historical companion materials; exact internal geometry, heater powers and which trace belongs to a particular tube cannot be established from the montage.

The spectral plot shows strongly repeated ~20 s motion sequences and approximately 5 s high-pitch plateaus near 10–15, 31–36, 51–56 and 71–76 s. Three apparently similar crank configurations at ~32, 52 and 72 s offer a direct hypothesis test for position-independent drift.

| Approximate sample start | Upper tracked peak | Lower tracked peak |
|---:|---:|---:|
| 32 s | 589.25 Hz | 377.75 Hz |
| 52 s | 594.00 Hz | 382.50 Hz |
| 72 s | 598.25 Hz | 386.00 Hz |
| Change over 40 s | +1.53%, +26.2 cents | +2.18%, +37.4 cents |

Prior study used one-second peak-estimation windows on a 0.25 Hz grid; grid spacing is not measurement accuracy. Apparent poses are not position measurements. Unequal drift suggests independent residual states instead of a global tuning shift. In a deliberately simplified constant-geometry, ideal-gas model starting at 293 K, these frequency changes would correspond to uniform effective-temperature rises of ~9 and ~13 K respectively. That is a sensitivity illustration only: temperature was not measured and gradients, linkage repeatability, leakage, and boundary conditions may all contribute.

**H:** Preserve the indoor rig as a valuable controlled calibration system even though digital control is not the intended architecture for installations in nature. Its electrically commanded pitch transitions and repeated poses let us isolate linkage hysteresis and warm-up. A physical solar actuator is not expected to reproduce its electronic timing. Give each station separate position, temperature/offset, and acoustic amplitude states.

## 4. Blue Moon indoor prototype: a different linkage

**P:** The saved overall view shows four servo housings on the upper rail and three conspicuous linked stations; the far-left position appears unused from that angle. The right station includes a light-colored moving member entering a metal cylinder. At ~9.25 s the prior study sampled seven frames approximately 0.1 s apart. The joint moves on a circular arc and the light-colored member visibly tilts, then straightens. Its internal seal and exact acoustic boundary are not visible.

The prior spectral analysis found a strong band falling by about 8% during the same maneuver, with most of the change within about 0.2 s and smaller changes following. Simultaneous motion prevents uniquely assigning the band to that particular station. This fast motion is a useful reference for visual dynamics of the historical servo rig only, not a measured thermal-actuator speed.

**H:** Model the rigid protruding member with a pivot/clearance constraint, not as a pure axial slider. Off-axis motion may introduce side loads and friction at the mouth; a longer link or a freer pivot may help if the mechanism binds, but first measure existing side motion and pulling force with the rig cold. The wire-linked and tilting-rod designs should be separate animation/mechanism types. Rod articulation may be an intended feature rather than a defect; confirm before making modifications.

## 5. Cross-check against Michael's archived calculations

The following archived workbooks were retrieved and their Git blob hashes verified. The source files were not changed.

### 5.1 Crank geometry

[D: Crank_Position.xlsx](https://github.com/memnonproject/memnon-archive/blob/main/03_Engineering_methods_and_data/indoor%20rigs%20with%20servo%20crank%20and%20pistons/Crank_Position.xlsx), Sheet1, E5 = 3, E6 = 9; formula B6 and its repeated rows:

```text
y(theta) = r*cos(theta) + sqrt(l^2 - r^2*sin(theta)^2)
```

This historical workbook explicitly converts servo angle to piston position and notes that linear velocity still needs to be related to the Sweep routine. The input lengths have no documented units in the inspected cells; do not treat them as measured dimensions. The ratio l/r = 3 is an excellent starting dimensionless reconstruction. Over a full ideal half-turn, position changes from 12 to 6 in the same unspecified units, so stroke = 2r = 6. Velocity is nonlinear even at uniform angular speed, going to zero at dead centers. Derive linear velocity from dy/dtheta × angular velocity rather than applying an arbitrary constant-speed sleeve animation.

The generalized offset version for a pivot at the origin, downward-positive vertical slider at x=e, and angle measured from the horizontal is:
```text
y(theta) = r*sin(theta) + sqrt(l^2 - (e - r*cos(theta))^2)
```
The two angular conventions are equivalent after the appropriate angle shift when e=0. Enforce valid radical, travel limits, and link tension for a wire that can slack. This is a modeling relation, not proof that the filmed assemblies have those dimensions.

### 5.2 Historical acoustic data and pitch target

[D: SOTA experimental data.xls](https://github.com/memnonproject/memnon-archive/blob/main/03_Engineering_methods_and_data/sota%20tube%20design%20misc/SOTA%20experimental%20data.xls), `tube data`, rows 18–24. The author explicitly flags data errors/outliers, and the same workbook uses a nominal correction factor of 0.94 (row 33). Compare measured/tuner-estimated frequency with nominal quarter-wave prediction (343.56 m/s at recorded 70°F), not with a fitted result:

| Chen + copper extension, physical length (cm) | Nominal Hz | Estimated measured Hz | Observed/nominal difference | Inferred effective/physical length |
|---:|---:|---:|---:|---:|
| 18.3 | 469.34 | 468.86 | −0.10% | 1.001 |
| 20.5 | 418.98 | 436.96 | +4.29% | 0.959 |
| 27.5 | 312.33 | 342.24 | +9.58% | 0.913 |
| 29.1 | 295.15 | 323.41 | +9.57% | 0.913 |
| 30.8 | 278.86 | 307.02 | +10.10% | 0.908 |
| 31.5 | 272.67 | 297.42 | +9.08% | 0.917 |

Excluded 24.5 cm row because the source itself questions whether length should be 21.5 cm. Note the nominal diameter column includes 19.25 under cm for several Chen entries; verify its units before using it. The quoted inferred ratios assume the spreadsheet's sound speed and mode. They are not measured physical end corrections. The 27.5–31.5 cm group clusters around 0.91–0.92, while the 18.3 cm specimen tracks the ideal result. A universal 0.94 correction is suitable only as a rough provisional estimate, not precision tuning. A local, configuration-specific calibration curve and uncertainty bands are preferable. Data may share systematic errors and are not tied to specific filmed stations.

[D: IR frequency design1.xlsx](https://github.com/memnonproject/memnon-archive/blob/main/03_Engineering_methods_and_data/indoor%20rigs%20with%20servo%20crank%20and%20pistons/IR%20frequency%20design1.xlsx) and [IR design worksheets.xls](https://github.com/memnonproject/memnon-archive/blob/main/03_Engineering_methods_and_data/indoor%20rigs%20with%20servo%20crank%20and%20pistons/IR%20design%20worksheets.xls) use equal-tempered frequency and nominal quarter-wave lengths for system-level voice selection. The historical tuning workflow is therefore already explicit. Preserve acoustic targets but replace nominal formula with measured position-frequency maps before claiming accurate intervals. As an *illustrative proposed* precision target, for a 200 mm acoustic length ±10 cents corresponds to roughly ±1.16 mm in effective length; ±5 cents is about ±0.58 mm, with everything else fixed. The measured temporal drift above exceeds both. Environmental/stochastic music may welcome that variation; precise deliberate pitch control would not.

### 5.3 Optical power bookkeeping

[D: SOTA parabolic dish design.xls](https://github.com/memnonproject/memnon-archive/blob/main/03_Engineering_methods_and_data/solar%20collectors%20and%20parabolic%20dishes/SOTA%20parabolic%20dish%20design.xls), insolation sheet: historical input diameter 24 in, depth 5.75 in, calculated focal length 6.261 in, beam radiation 812 W/m², incident aperture power ~236.9 W, factors 0.90 reflectivity × 0.90 glass transmission × 0.60 alignment, reported ~115.1 W on stack. This is a workbook scenario, not a measurement of the field-test dishes. It provides a bridge to improved ray-tracing and thermal modeling.

For comparison using circular aperture area A=pi*D²/4, normal incidence, no obscuration, and the old scenario's 812 W/m²:

| Diameter | Aperture area m² | Incident W | Old factor product 0.486 applied, W |
|---:|---:|---:|---:|
| 11.5 in (current bimetal dish's reported useful diameter) | 0.0670 | 54.4 | 26.4 |
| 18 in (available alternative) | 0.1642 | 133.3 | 64.8 |
| 24 in (old spreadsheet scenario) | 0.2919 | 237.0 | 115.2 |

The 18 in aperture has 2.45 times the area of the 11.5 in aperture. In actual hardware the focal intercept, reflectivity, receiver absorptivity, glass transmission if present, obstruction and convective/radiative losses differ. The optical energy estimates here neither confirm nor contradict the earlier 40–50 W good-sun optical estimate for the bare bimetal receiver: the glass-stack attenuation assumption is not applicable unchanged. For design bookkeeping, separate incident, reflected, intercepted, absorbed, stored thermal and useful mechanical/acoustic power. Use the archive's eye-safety documentation and appropriate independent engineering review before any concentrated-solar field or public-facing design tests; recorded glare is not a safety measurement.

### 5.4 Swift thermoacoustic model — important audit leads

[D: SOTA engine design spreadsheet revised.xls](https://github.com/memnonproject/memnon-archive/blob/main/03_Engineering_methods_and_data/Greg%20Swift%20thermoacoustic%20engine%20design%20method/SOTA%20engine%20design%20spreadsheet%20revised.xls), cached values in design parameters and swift model tabs. Preserve this workbook as historical source; it is not a validated quantitative power predictor in its present form. Examples for a future units audit:

- Specific heat is listed as 1.003 kJ/(kg·K), thermal conductivity in W/(m·K), thermal diffusivity 0.02005, and thermal penetration depth 0.003833 m at roughly 434 Hz. Using consistent SI heat capacity (~1003 J/(kg·K)) with the listed conductivity/density gives diffusivity ~2.005e-5 m²/s and thermal penetration depth ~0.000121 m; the factor ~sqrt(1000) in depth suggests a kJ/J mismatch to investigate. The reported Prandtl number 0.000714 similarly suggests a factor-1000 unit error.
- Reported hydraulic radius 8.15e-7 m is not consistent with the simple geometric radius A/perimeter ≈0.0004 m for a square 1.6 mm aperture. The intended stack pore geometry and formula must be checked rather than substituting this number blindly. The stack diameter/radius label also needs clarification.
- Mean pressure appears as 101.325 labeled Pa (likely a kPa/Pa convention needing correction), and stack lengths differ between tabs (1.5 cm vs 0.025 m). Check flow-rate units, sign conventions, acoustic boundary conditions, and all energy balance terms before using the displayed acoustic and total powers (−165 W, 403 W).

These are flagged inconsistencies derived from cached cell values and dimensional reasoning, not a completed audit of all original formulas or an assertion that all Swift theory is incorrect. Correct them in a **new** Futures model, with references and tests, never by silently editing the historical workbook.

## 6. Implications for the current solar bimetal reciprocator

[I]: The present prototype is a separate thermokinetic system: aluminum dish, focal bimetal cantilever, wire pulling on a wooden pivot with Teflon bearings, return spring and rotating shade disc. Michael reported notebook p. 107 free movement of 5/8 in (~15.875 mm), a 7/16 in pivot dowel, useful reflector diameter ~11.5 in, and a larger 18 in dish available. Actual strip thickness (0.045 vs 0.050 in), effective cantilever length, force versus displacement, and temperature remain to be measured. [bimetal calculations.xls](https://github.com/memnonproject/memnon-archive/blob/main/03_Engineering_methods_and_data/solar%20bimetallic%20engines/bimetal%20calculations.xls) is a useful parameter template (flexivity, elastic modulus, temperature range, strip width, thickness, length); the value cells were empty in the retrieved workbook.

**H:** If the wire acts tangentially at the 7/16 in dowel surface without slipping, an ideal quarter-turn needs about 8.73 mm wire travel (radius 5.56 mm times pi/2). The documented 15.875 mm free deflection exceeds that geometric requirement, but it is not loaded wire travel and does not establish sufficient torque, work, or cyclic displacement. Real attachment geometry, spring preload and free-to-loaded deflection matter. Increasing drum radius increases torque at a given pull and reduces angular displacement for a given stroke. Choose preload only after cold balance, friction and force measurements. The prior historical servos achieved rapid changes but their electrical torque cannot simply be replaced by a bimetal strip. A small mechanical shade may have a much more achievable force/stroke requirement than a variable-length resonator.

Preserve the agreed COTS test sequence: check balance and existing Teflon bearings with linkage/spring disconnected; eliminate wire slack, use adjustable minimal reliable return-spring preload, verify cold shade edge-on to the sun (perpendicular to the dish aperture), measure strip thickness and effective cantilever length, and document actual cycle behavior under changing illumination. First establish autonomous repetitive shade motion; if it stalls at an intermediate equilibrium, then test a two-state/snap-action linkage. Measure the full loaded force/displacement curve before considering coupling to an acoustic sleeve. The existing prototype and measurements are not evidence that a passive mechanism can deliver every legacy servo pitch trajectory.

## 7. Simulation development — proposed architecture and acceptance tests

Build a common physics layer with individual modules, and two distinct visual/mechanical paths for the legacy servo rigs and new thermokinetic sculptures. The following are model structures or hypotheses, not fitted parameters.

1. **Optical:** time-dependent direct irradiance times projected aperture and optical efficiencies; explicit ray receiver intercept and shade fraction; receiver absorption separate. Geometry, orientation, seasonal position,/cloud shadows; ray-tracing for the five-tube focus and trough collector.
2. **Thermal:** at minimum C_th*dT/dt = P_abs − P_loss(T,T_amb). The thermoacoustic resonator requires hot and cold/ambient temperatures or a calibrated gradient proxy; the bimetal actuator requires its own thermal state and displacement/force relation. Do not reuse servo cycle frequency as a thermal time constant.
3. **Mechanical:** explicit crank/piston and tilt joints for historical rigs; bimetal shade kinematics for new systems. Separate geometric travel constraints from friction, backlash, slack and spring preload. A two-state mechanism can have distinct heating and cooling switch thresholds; first test that thresholds are reachable at open- and shaded-state equilibria. Natural variation in each module's thermal lag and threshold should emerge from physics/parameter distributions, not imposed waves.
4. **Acoustic:** use f_i(t)=f_ref_i × L_ref_i/L_eff_i(x_i) × 2^(d_i(t)/1200), with d_i a residual tuning offset when thermal sound-speed effects are not otherwise modeled. Or explicitly model effective sound speed and make d_i only the residual; never double-count the temperature effect. L_eff may incorporate a measured boundary/aperture function instead of assuming a sleeve. Model amplitude/onset/extinction separately from pitch. Independent phase-continuous oscillators can represent beats, but frequency bands should be assigned to individual tubes only after single-tube calibration.
5. **Landscape:** Cloud Choreography modules share a moving spatial irradiance field (clouds, local shading, sun angle) while having differing initial conditions and thermal/mechanical parameters. At first ignore wind as agreed; later introduce it as a thermal-loss perturbation. Plot individual state and wave pattern side by side; don't hard-wire a stadium wave or exact phase synchrony. Separate measured prototype behavior from conceptual animation.

**Proposed validation progression (targets, not verified performance):**
- Reproduce the old workbook's ideal centered crank curve exactly; check endpoints and zero endpoint slope. Show offset and tilting alternatives with visual motion constraints.
- Fit one cold station's physical position vs command/angle in both directions at five or more positions, including endpoints (no extrapolation into binding). Log any slack, lost motion or repeatability errors.
- At fixed geometry, record pitch and temperature versus warm-up time. At stabilized heat, repeat the same five positions in both directions. Track pitch, position, temperature, time and dropouts. A ruler or calibrated side-on video with pivot and moving point marked will permit mechanical measurement; isolate each resonator before multi-tube recordings.
- Use the spectral drift of ~26–37 cents over 40 s, ~20 s servo repetition, Blue Moon's ~0.2 s prominent transition, and solar's independent changing bands as **qualitative/quantitative regression references for the recorded situations**, not rigid specifications for new passive units.
- At fixed resonator geometry measure a controlled shade/restore cycle, onset/extinction, temperature and delay; optical interruption tests must be engineered and conducted safely. Separately measure mechanical actuator heating/cooling times and angular excursion under load. Reconcile with note-book and archive data.
- Only then use the fitted model to estimate motion of the COTS shade prototype, passive variable-pitch alternatives, Throathole, Floral Memnonia, Washington Monumemnonium and larger landscape arrays. The first objective is repeatability and physical credibility, not full musical pitch precision in every outdoor module.

## 8. Project-level conclusion and open work

The recovered videos are not merely illustrations. Together with the historical spreadsheets they form a design-validation reference set. The electrical rigs demonstrate mechanically altered resonator/voice behavior; the solar footage documents the optical-to-acoustic configuration and interactive pitch variation; the new bimetal work addresses a different problem: autonomous thermal-to-mechanical actuation. Preserve that distinction. Our design priority remains a buildable, measured COTS reciprocator plus a credible sun–earth landscape/Cloud Choreography study. Potential coupling of that mechanism to variable-pitch tubes is a subsequent research question.

Open questions: (1) confirm exactly what mechanism the hand operates near the solar tube end at 50–62 s; (2) identify actual tube lengths, axial boundary conditions, and stack/heater configuration per recording and station; (3) establish whether Blue Moon's tilting rod is a piston, linkage element or intentionally variable aperture; (4) identify direct field-test dates and any surviving originals/unedited recordings; (5) retrieve raw indoor files for a fresh full pass to confirm prior sampling, timing and frequency estimates; (6) cross-reference `solar music prototyping notes.docx`, `Electric Power SOTA 3.0.doc`, original notebooks and actual Arduino code if available; (7) perform the Swift model SI-unit and energy-balance audit. Keep future evidence updates in Memnon Futures and the source archive intact.
