# LithoWork: DMD maskless photolithography from a used projector

B.Tech Project I, Department of Physics, IIT Bombay.
Akshat Birla Kushwah, supervised by Prof. Pradeep Sarin.

I turned an NEC NP-V300WG DLP projector into a benchtop maskless lithography tool for patterning microfluidic channels in dry film photoresist (DFR) on glass slides, without a cleanroom. The projector's DMD acts as a reprogrammable photomask: I draw the pattern in Python, send it to the projector at 1:1 pixel mapping, and the projector's own UHP lamp exposes the resist.

**Result so far:** parallel lines and trenches resolved down to roughly **80 µm** in 38–50 µm thick DFR, using a 30 s exposure. This is a preliminary figure from microscope field-of-view estimates. Calibrated reticle measurements are still in progress.

![Fabricated DFR features under the microscope](docs/readme/results_micrographs.jpg)

---

## Optical layout

![Optical layout](docs/readme/optical_layout.svg)

The light path is the projector's own, with two parts taken out:

- **Colour wheel.** It filters the lamp sequentially and blocks about two-thirds of the UV. I unmounted it and moved it out of the path. It stays plugged into the board, because the projector shuts the lamp off if the wheel's sensor goes quiet.
- **Diverging variator.** I split the zoom group into its converging and diverging halves and removed the diverging negative meniscus. Without it, the image comes to focus over a field of about 2.2 cm × 1.6 cm.

A simple slit aperture in front of the lens cuts down stray, wide-angle light, which noticeably sharpened feature edges. The substrate sits on the X-Y-Z stage taken from a Leica DM-LM microscope, which gives fine focus and alignment.

![Projector teardown](docs/readme/teardown.jpg)

![Optical path and exposure setup](docs/readme/setup.jpg)

## Why not a microscope-objective setup?

My first plan was to demagnify the DMD through proper relay optics. I simulated three architectures with [ray-optics](https://github.com/mjhoptics/ray-optics) at 405 nm, with 0° and 5° fields:

| Setup | Description | Result |
|---|---|---|
| 1 | Single 20 mm achromatic doublet, finite conjugate | Off-axis coma and astigmatism; spots > 60 µm, Rayleigh limit ≈ 54.9 µm |
| 2 | Ideal paraxial 4f relay (f = 100 / 20 mm) | Baseline: −0.20×, NA ≈ 0.075, Rayleigh limit ≈ 3.3 µm |
| 3 | Same 4f relay built from COTS achromatic doublets | Strong spherical aberration: ≈ 250 µm on-axis spot, up to 35λ wavefront error, Rayleigh limit ≈ 72.7 µm |

![Ray-trace results](docs/readme/simulations.jpg)

The resist set a tighter limit than the optics did. At 38–50 µm film thickness, benchtop DFR only holds about a 1:1 to 1:2 aspect ratio, so free-standing walls narrower than about 80 µm delaminate during development. A high-magnification optical train wouldn't have bought much, so I went with the modified stock optics. They already match the DMD and give more UV throughput and a larger printable field.

## Pixel mapping and calibration

Any scaling between the image and the DMD smears edges, so OS scaling, GPU interpolation and the projector's keystone correction are all turned off. A small script talks to the Hyprland compositor socket to give the projector a dedicated, unscaled, frameless fullscreen workspace. Checkerboard tests confirm 1 image pixel maps to 1 mirror.

![Pixel mapping tests](docs/readme/pixel_mapping.jpg)

With the stock optics (before modification), a 10-pixel line measured 3.0 mm, which works out to about 300 µm per pixel.

![Baseline line measurements](docs/readme/baseline_lines.jpg)

## Software

The software is plain Python: PIL to generate the masks and PyQt6 for the exposure controller.

- **Exposure matrix.** The field is split into a grid, and each cell gets its own exposure time (for example 10/20/30/40 s). A timer blacks out each cell when its time is up, so a single run sweeps the dose without a mechanical shutter.
- **Global negative bias.** Light spreads sideways in the thick resist, so features are drawn thinner than the target. For example, a 24 px channel is drawn at 18 px.
- **Rule-based OPC.** I add hammerheads and serifs on line ends and outer corners, plus anti-scumming notches on inner corners.
- **Grayscale edges.** Edge pixels on diagonals and curves get an intermediate PWM dose, which reduces staircase aliasing.

![Exposure controller](docs/readme/software.jpg)

![T-junction droplet generator and serpentine mixer: raw design (left), corrected (right)](docs/readme/opc_chip.png)

## Process

1. **Clean.** Wipe the glass slide with IPA, then dry it on a household iron to drive off moisture.
2. **Laminate.** Peel the bottom Mylar off the DFR, lay it on the slide, and iron it on at low heat through butter paper. Too much heat cross-links the film.
3. **Mount.** Peel the top Mylar off, which gives a sharper focus. Mount the slide on the stage, then focus using a wedge test.
4. **Align.** Project a crosshair from the app and line the slide up to it.
5. **Expose.** About 30 s. Under 20 s, the features wash off in development. Over 40 s, light bleeds between neighbouring lines and fuses them.
6. **Rest.** Leave the slide for 5–10 min so the polymerisation finishes.
7. **Develop.** Use about 1–1.2 wt% sodium carbonate (washing soda) with gentle agitation, then rinse with DI water.
8. **Inspect.** Image the slide under the Leica DM-LM.

## Results

![Resolution test mask](docs/readme/resolution_test.png)

- **Resolution.** Parallel hills and valleys resolve down to about 80 µm (preliminary).
- **Line ends.** Trench ends clear cleanly but show light pooling at the end, which is what the anti-scumming notches are meant to fix.
- **Measured text.** An ImageJ measurement on a printed text pattern gives strokes of about 130 µm.

![ImageJ measurement](docs/readme/imagej.jpg)

**Known artifacts**

- **Wavy lines.** Hills delaminate more easily than valleys during development, which makes some lines wavy. Valleys hold up better.
- **Rough edges.** UV reflecting off the back of the glass scatters back into the resist.
- **"Orange peel" texture.** The top surface of the DFR gets a dimpled finish, either from lamination or from swelling in the developer.
- **Leaky OFF state.** Light bouncing around inside the projector body leaves a faint residue on areas that should stay unexposed.

## Repository layout

| Path | Contents |
|---|---|
| `code/` | Pattern and mask generators (test patterns, OPC demo, chip layouts) |
| `Simulations/` | ray-optics models for the setups above, plus the Thorlabs AC254-050-A Zemax file |
| `interimReport/` | LaTeX source and PDFs for the interim and end-term reports |
| `Docs/` | Projector and microscope manuals/datasheets |
| `images/` | Raw photos from the bench |
| `docs/readme/` | Images used in this README |

The full write-up, including the literature review and references, is in [`interimReport/EndReport.pdf`](interimReport/EndReport.pdf).
