### 1. Directory Structure

Since we'll be stringing different Python libraries together, keep your raw data, scripts, and "scratchpad" notebooks separated.

```text
dmd_litho_system/
├── notebooks/              # Jupyter notebooks (Best place for your lens "tinkering")
│   ├── 01_illumination_test.ipynb
│   ├── 02_dmd_diffraction.ipynb
│   └── 03_lens_optimization.ipynb
├── src/                    # The actual Python modules you write
│   ├── config.py           # Store all your constants (wavelength, DMD pitch, etc.)
│   ├── illumination.py     # Light source to DMD scripts
│   ├── dmd_model.py        # Generates the complex amplitude masks
│   └── projection.py       # Ray-tracing and PSF generation
├── inputs/                 
│   ├── datasheets/         # PDFs from Texas Instruments, Thorlabs, etc.
│   └── patterns/           # The black-and-white images you want to print on the wafer
└── outputs/                
    ├── psf_data/           # Exported Zernike/PSF data from RayOpt
    └── aerial_images/      # Final simulated resist patterns

```

---

### 2. The "Must-Have" Parameters Checklist

Before you write any code, you need to open your component datasheets and define these constants in your `config.py` file.

**A. The Light Source (Fiber-Coupled Laser)**

* **Wavelength ($\lambda$):** Crucial for all wave optics. (Usually 365nm, 385nm, or 405nm for lithography).
* **Fiber Core Diameter & NA:** Numerical Aperture tells you how fast the light spreads out of the fiber.
* **Power Output:** Helps calculate exposure times later.

**B. The DMD (Texas Instruments DLP Chip)**

* **Array Size:** e.g., 1920 $\times$ 1080 (1080p) or 3840 $\times$ 2160 (4K).
* **Pixel Pitch:** The physical size of one square mirror (usually 5.4 $\mu m$, 7.6 $\mu m$, or 10.8 $\mu m$).
* **Tilt Angle:** Usually $\pm 12^\circ$ or $\pm 17^\circ$. *This dictates your illumination angle!*
* **Window Transmission:** The glass on top of the DMD absorbs some UV light. Check the TI datasheet to ensure it passes your specific wavelength.

**C. The Target Constraints (The Wafer)**

* **Target Resolution:** What is the smallest feature size you want to print? (e.g., 1 $\mu m$ lines).
* **Field of View (FoV):** How big of an area do you want one "flash" of the DMD to cover on the wafer?

---

### 3. The Development Roadmap

**Phase 1: "Tinkering" with the First-Order Optics (Pen & Paper / Excel)**
Before touching `RayOpt`, use basic math to find your required lens **Magnification (M)** and **Numerical Aperture (NA)**.

* *Example:* If your DMD pitch is 10.8 $\mu m$ and you want a 1 $\mu m$ pixel on the wafer, your projection lens needs a demagnification of ~10.8x ($M = 0.092$).
* *Rule of Thumb:* The resolution is dictated by the Rayleigh criterion ($Resolution = 0.61 \times \lambda / NA$). This tells you the minimum NA your projection lens *must* have.

**Phase 2: Source to DMD (Illumination Simulation)**

* **Goal:** Expand the light from the fiber so it covers the *entire* active area of the DMD evenly.
* **Action:** Use `LightPipes` to model the beam expansion and calculate the intensity distribution hitting the DMD plane.

**Phase 3: DMD to Projection Lens Pupil (Diffraction Simulation)**

* **Goal:** See where the light actually bounces.
* **Action:** Use `Diffractio` to create a grating that mimics the tilted mirrors. Set your illumination angle (e.g., 24$^\circ$ for a 12$^\circ$ mirror). Verify that the "ON" light goes straight into your simulated lens pupil, and the "OFF" light is rejected.

**Phase 4: Lens Design in RayOpt**

* **Goal:** Design the multi-element projection lens based on the $M$ and $NA$ from Phase 1.
* **Action:** Setup the lens surfaces, materials, and spacings. Optimize to minimize spherical aberration and distortion. Export the resulting Point Spread Function (PSF).

**Phase 5: The End-to-End Lithography Run**

* **Goal:** Simulate a real exposure.
* **Action:** Feed an input pattern (a PNG image) into your `dmd_model.py`. Send that through your `Diffractio` wave model, apply the `RayOpt` PSF, and push the final optical field into `LithographySimulator` to view the 3D resist profile.

