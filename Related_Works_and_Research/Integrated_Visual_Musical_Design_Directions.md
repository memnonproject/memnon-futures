# Integrated visual-musical design directions — 2026-12-28

A working design synthesis following Michael R. Duffey's December 2026 discussion and the first Washington Monumemnonium simulation. This note proposes future studies, not completed designs or validated physical mechanisms. The [Related Works and Research Registry](README.md) provides comparison material.

## Design objective

Treat sculptural geometry, solar exposure, energy transduction, thermal memory, acoustic resonance, musical relationships and listening position as parts of one system. Design a **landscape instrument**, not a sculpture with accompanying music. Continue physical prototype development concurrently: the existing solar thermoacoustic collector/tube systems are proof-of-concept evidence; passive thermokinetic actuation and its integration with resonator control remain active research problems. Preserve existing work in the Archive; new hypotheses, source code, plots, audiovisual studies and validation records belong in Futures.

The Washington Monumemnonium Study 01 demonstrated an artistically promising digitally simulated composition based on Duffey's archived recorded tones, shadow geometry, thermal delay and moving pitch. Its optical capture curve and thermal/actuator constants were illustrative, not calibrated; validate focal-area interception and time-to-sound rather than treating the first audio render as experimental confirmation.

## Musical design vocabulary

Separate these physically related but independently designable variables:
1. **Excitation:** direct solar heat drives an acoustic oscillation; optical interception, heat flux, temperature gradients, onset/extinction, hysteresis and thermal memory determine whether it sounds.
2. **Fundamental frequency:** resonator geometry and effective acoustic length, gas state and boundary conditions. A trombone-like sleeve can change pitch continuously or move between discrete calibrated targets.
3. **Spectral envelope / formants:** a coupled cavity can emphasize, suppress or shift frequency bands. Cavity geometry, apertures, wall compliance, coupling and acoustics determine resonant modes, directivity and decay. Formant motion may create vowel-like spectral transformations without changing the source's fundamental. Strong coupling can also change, destabilize or extinguish the source oscillation; the source/filter separation is a starting approximation, not a guarantee.
4. **Voice relationships:** tuned fundamentals, common tones, intervals, beating/roughness, non-equal temperament, chord changes, independent versus coordinated pitch movement, pitch drift, silence and dissonance. Explore modal harmony, spectral harmony, just intervals, drones, counterpoint and independent thermal rhythms.
5. **Space:** listener position, source directivity, reflection, reverberation, the moving sunlit aperture, and the topography/architecture. A listener may hear a different composition from another location.
6. **Mechanical control:** use thermal devices to modulate generation on/off and tune resonators, ideally without digital intervention in the physical realization. Digital simulation and instrumentation remain valuable tools.

## Proposed Study A — Throathole: the landscape as a variable vocal tract

Use the original Throathole CAD animation when recovered; the historical paper's Fig. 6 is an interim reference, not a substitute for the complete original. New design explorations can be developed as explicitly labeled alternatives. In contrast to Washington Monumemnonium, where a moving shadow interrupts normally available illumination, the throat begins largely dark; moving sunlight excites selected sources.

- Establish fixed optical receiver geometry, actual ray-traced sunlight through the aperture, and time-dependent focus/intercept. Keep the source's energy budget separate from its acoustic response.
- Use a simple 3D cavity and a small number of resonators initially, then investigate neck length, aperture shape/area, cavity volume, and changing boundary position. Compare an immutable cavity, one changing wall or aperture, and coordinated multi-surface deformation.
- Derive cavity modes and/or frequency response using progressively more realistic models (lumped acoustic estimates for simple configurations, then wave/impedance models; use numerical modeling where needed). Compute and visualize transfer function, sound direction and source coupling. A musical formant sweep is a hypothesis to test, not an assumed consequence of changing shape.
- Produce a cinematic visual sequence: underground close-up of the source and resonant geometry, cross-section revealing moving illumination and possible cavity motion, then a landscape aerial view. Render sound from the same simulated state and use Duffey's authorized thermoacoustic recordings for timbre. For the first iteration, distinguish data-derived acoustics from stylized musical interpretations.
- A subsequent variant should study a natural canyon or urban street canyon as a site/solar mask and potential acoustic environment. Do not assume a canyon inherently acts as a vocal tract; estimate acoustics for its actual geometry.

Musical experiment: retain a sustained tone or small drone/chord while shape changes alter the spectral envelope. Compare (i) fundamental held fixed and formants moving, (ii) cavity held fixed and pitch moving, (iii) both interacting. Test perceptual audibility and intelligibility of the transformation without suggesting literal speech synthesis is demonstrated.

## Proposed Study B — Solar copedent: harmonic transformation as mechanical architecture

In pedal steel guitar, a copedent specifies open tuning and which strings each pedal/lever raises or lowers, sometimes with combined actions. Duffey's pedal-steel experience suggests a fertile model for a multi-tube array. Translate the *idea* of a copedent, not the guitar's exact mechanism.

Initial analysis: 4–6 thermoacoustic voices, individually controllable thermal actuator states, and an explicitly designed mapping from actuators to effective-length changes. Let each actuator affect one or several voices; different actuators may share voices. Define travel limits, mechanical conflicts, bias/rest positions, return, hysteresis, load/friction and feasible combinations. Do not assume independent ideal motion in mechanically coupled designs.

Illustrative musical states (not a final specification, tuned frequencies, or predetermined performance):
- Start C–E–G–B (C major seventh).
- Solar actuator A moves E up to F and B down to A, retaining C and G: C–F–G–A (Fadd9/C).
- Solar actuator B moves C to D and G to A while maintaining other voices. Explore the combinations, including conflicts, and choose voice-leading that sounds compelling.
- A continuous transition may pass through microtonal intervals or produce intentional beating. Mechanical stops can stabilize a few discrete states while thermal lag makes the transition expressive. No need to reproduce guitar voicings exactly.

A first design model should map pitch change in cents to effective acoustic length (under an assumed fixed acoustic mode and sound speed, L_new/L_ref = 2^(-cents/1200)), then derive candidate travel and linkage requirements. Include acoustic end corrections and temperature/state effects when data permit. Test measured length and pitch curves before assuming this relationship is accurate for a physical tube. Use archived crank-and-sleeve observations as a reference, not as validation of a passive drive.

Present animation of linkages, aperture/solar actuation, simultaneous pitch movement, and a synchronized chord/voice plot. Write an original harmonic study whose timing comes from simulated sun, heat and shadow rather than prescribed notes. Compare independent versus mechanically ganged control. Explore a tunable mechanical array capable of many harmonies rather than one fixed chord.

## Proposed Study C — Distributed solar score

Revisit Washington Monumemnonium and Cloud Choreography using single-unit optical/thermal calibration and Studies A/B's musical vocabulary. Sunlight and moving shadows generate illumination and changes in actuator states; pitch groups and geometry are selected together. Compare alternative layouts (linear arrangements, radial clusters, curved site-aligned paths), fixed orientation and season, optical availability and thermal memory. Consider sparse intervals, dissonance, moments of consonance and silence as expressive, not errors. The artistic design should make musical dependencies intelligible visually.

## Shared computational architecture and deliverables

Each study should have a small reproducible model, with explicit parameter provenance:
- Solar ephemeris, orientation, occlusion and collector ray intercept.
- Energy transfer, thermal state and threshold.
- Thermokinetic motion with measured or assumed force, stroke and lag.
- Acoustic resonator source, coupled cavity response and spatial propagation.
- An original compositional design specifying desired tuning relationships, transformations, tone color, transitions, and listener experience.
- Audiovisual render driven by common model state, engineering plots, a parameter table and short design commentary. Clearly label what is observed, assumed, computed, artistic, and still unvalidated.

Validate at unit scale before relying on population behavior: use measured dish/receiver dimensions, focal distribution, heating and cooling response, pitch versus displacement, loads and on/off timing; investigate passive actuators in parallel. Incorporate archive references rather than repeatedly reinventing them. Engineering safety and site feasibility are separate workstreams.

## Public presentation roadmap — not a publication or site launch

Prefer a coherent public identity with three linked sections rather than three unrelated designs. The current GitHub repositories stay authoritative:
- **Memnon Challenge**: introduction and invitation; a compelling short audiovisual opening; definition and history, evidence of proof of concept, design challenge, ways to contribute, and paths to Archive and Futures. Curate a few representative media and papers rather than presenting a raw file dump. The primary audience is artists, engineers, musicians, researchers and prospective supporters.
- **Memnon Archive**: historical chronology, searchable index of papers, notebooks, designs, experiments and prototype footage, with attribution, dates, evidence labels and original/derived distinctions. Preserve source files and avoid retrospective edits of historical evidence.
- **Memnon Futures**: new conceptual designs, research registry, simulation releases, engineering questions, open collaborations and project roadmap. Individual study pages can combine an animation, actual data, design notes and reproducible code.

Begin with an information architecture and media curation pass, then a lightweight linked website prototype. Consider a single branded site with three sections/domains of responsibility, or GitHub Pages sites for each repository with common navigation. Choose publication/hosting only after reviewing content availability, permissions and maintenance needs. No confidential funding discussions or private source materials belong on a public site. Public presentation should distinguish physical demonstrations from simulation and proposed future installations. The historical project should remain independently intelligible.

## Near-term priority

1. Recover/inspect original Throathole animation.
2. Build and compare a single-dish optical intercept model against prototype observations; begin passive actuation tests in parallel.
3. Produce small original visual-musical studies for dynamic cavity/formant behavior and pitch mapping, then integrate with a landscape-scale Throathole concept.
4. Revisit the Washington Monumemnonium with more credible optical and musical models.
5. Curate a short, compelling, accurate introduction for the Challenge; develop the public web presentation after a few strong studies exist.

Creative latitude: propose original geometries, timbres, tunings and compositions that do not require preapproved artistic choices at every step; document departures from original designs and engineering assumptions. Keep the next iterations small enough to review and discuss, rather than prematurely committing to a monumental final design.
