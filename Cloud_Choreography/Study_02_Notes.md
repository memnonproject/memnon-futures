# Cloud Choreography — Study 02
**SOTA MEMNON PROJECT**

*A landscape instrument for expressing the movement of sunlight across the Earth.*

## Purpose
This design study explores collective movement emerging from many independent solar thermomechanical oscillators. A moving shadow changes the energy available to each unit. There is no central timing or mechanical coupling.

## Geometry
- 120 units in five concentric rings, nominal radii 7, 13, 19, 25 and 31 m.
- Approximate overall diameter: 64 m, including the outer reflectors.
- Each module uses a 1.92 m diameter parabolic reflector, focus at the rim plane, and a pivoting shade positioned 1.43 m beyond the focus along the solar axis. Circular, square and rounded petal-like shade outlines are preliminary variations.
- All reflector axes align with a representative fixed solar direction (53° altitude, 225° azimuth). This is an illustrative short observation, not a dated ephemeris simulation. The source concept is the Memnon project’s bimetal reciprocator and sketch IMG_2261.heic in memnon-archive/04_Prototypes/solar bimetallic reciprocating engine.
- Device supports, dimensions and the shade shapes are conceptual and not engineered for public access, concentrated solar radiation, wind or structural loads.

## Behavior model
The normalized absorber temperature T responds to incident direct light I and shade angle θ via a first-order thermal relaxation:
```
tau * dT/dt = (0.085 + 1.27 * I * (1 - cos(theta))) - T
```
The shade is defined as face-on at θ = 0 and edge-on at θ = π/2. At the upper temperature threshold (approximately 0.71), the shade closes; at the lower threshold (approximately 0.32), it reopens. The shade has a short modeled switching time. Thermal time constants vary from roughly 13 to 19 seconds across units. Parameters are illustrative and uncalibrated, not measured values or material properties. The projected opacity approximation neglects finite sun size, optical errors, edge leakage, changing convection, and other effects.

A broad, soft-edged modeled cloud shadow travels across the rings at 0.87 m/s. The ~179-second physical-time scenario is compressed into 32 seconds of screen time (5.6×). Shadow density and local absorber state drive the visible motions. Each unit has its own initial phase and thermal parameters, so the transient response is collective without exact synchronization.

Wind-induced forces, deflection and cooling changes are explicitly excluded. Wind may eventually become a compositional variable.

## Deliverables
The video is an original procedural 3D-projected concept animation (not photorealistic), with a fixed aerial shot, a hillside shot and a second aerial perspective. The Python source uses NumPy, SciPy and Pillow, renders frames into cc_frames/ and outputs three PNG stills. To encode the video:
```sh
OPENBLAS_NUM_THREADS=1 python cloud_choreography.py
ffmpeg -framerate 20 -i cc_frames/%04d.jpg -c:v libx264 -crf 20 -pix_fmt yuv420p -movflags +faststart Cloud_Choreography_Study_02.mp4
```

## Next refinement
Calibrate the absorber response and shade timing from a functioning improved prototype. Explore variations in ring geometry, color, shade silhouette and distributions of thermal inertia; add measured direct normal irradiance, geographically accurate solar positioning, realistic tracking, and a more polished landscape visualization. No acoustic accompaniment has been added to this visual study.
