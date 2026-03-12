Before you tear the projector apart, running tests on the stock unit is a crucial step. It helps you establish baselines, verify that the electronics work, and figure out your software workflow before hardware modifications introduce new variables.

Here is a breakdown of what you can do with your unmodified NEC V-Series projector, categorized by essential checks, "coolness factor" tests, and system milestones.

### I. Essential Verification Tests (The "Must-Dos")

These tests verify the optical and digital limits of your stock projector.

* **Pixel-Perfect 1:1 Mapping:** The most critical requirement for photolithography is ensuring your computer is outputting the *exact* native resolution of the projector (for the NEC V300X/V260X, this is XGA 1024x768; for the V260/V230, it is SVGA 800x600). **The Test:** Create a 1-pixel alternating black-and-white checkerboard pattern. If your PC or the projector is scaling the image, the checkerboard will look like a blurry, moiré-patterned mess. You must adjust your display settings until every single micromirror maps perfectly to one digital pixel.
* **Zeroing Keystone & Optical Distortion:** The manual notes that you can use buttons to correct keystone distortion, which electronically adjusts the image. However, electronic keystone correction causes the image to be slightly blurred because it interpolates the pixels. **The Test:** You must set keystone to exactly 0 in the projector menu. Project a perfect square grid and measure it with a physical ruler to ensure the horizontal and vertical sides are perfectly parallel. This forces you to learn how to perfectly physically align the projector perpendicular to the substrate.
* **Minimum Focus Distance Limit:** The projector manual states the minimum throw distance is roughly 49 inches (1.3 meters), which creates a 30-inch image. **The Test:** Push the projector as close to the wall as physically possible while still being able to turn the manual focus ring to get a sharp image. Measure this distance and the resulting pixel size. This establishes your baseline before you swap to a microscope or macro lens.
* **Settings Optimization:** Dig into the menus to set up the projector for maximum light output.
* Turn off Eco Mode and set the fan to HIGH.
* Ensure the 3D viewing mode (which pulses light to sync with LCD shutter glasses) is strictly turned OFF, as this temporal pulsing will ruin exposure times and uniformity.



### II. The "Coolness" Factor Tests (Fun & Instructive)

These tests give you a tangible, visible result that proves your concept is going to work.

* **The Dry-Film "Mini Ruler" Test:** Using the cheap negative dry-film photoresist we discussed earlier, create a test pattern of a tiny ruler or a thick circuit board trace. Expose it under the stock projector's visible/blue light for 30–60 minutes and develop it. It is incredibly satisfying to wash away the unexposed resist and see a physical, hardened plastic pattern that you just "printed" with light.

* **Shadow Masking / Spatial Calibration:** Tape a piece of highly accurate millimeter graph paper to the wall. Project a digital grid onto the graph paper. **The Test:** By adjusting the projector's distance and focus, try to get your projected digital grid to perfectly overlap the printed lines on the graph paper. This teaches you how to calculate your "microns-per-pixel" ratio, which is math you will rely on heavily once you start doing microscopic lithography.

### III. Other "Checkmark" Milestones (Workflow & System Checks)

These are system-level things you should figure out while the projector is fully functional.

* **Establish the Software Pipeline:** How are you going to send images to the projector during the final project? You don't want to use a setup where your mouse cursor accidentally drags across the lithography mask and ruins an exposure. **The Checkmark:** Set up the projector as a "Secondary Display." Write a simple Python script (using libraries like OpenCV or Pygame) that automatically loads a black-and-white mask image and forces it to display full-screen on the secondary monitor for a specific amount of time (the exposure time) before turning the screen completely black again.
* **Understand the Color Wheel (RGB Sequential Test):** Your single-chip DLP projector uses a spinning color wheel to sequentially flash Red, Green, and Blue light so fast that your eyes see full color. **The Test:** Create pure, 100% Red, Green, and Blue test images. Wave your hand or a white stick rapidly in front of the lens while projecting these. You will see the "rainbow effect" breaking apart in the air. This verifies the color wheel is working, but more importantly, it helps you understand *why* you will eventually have to rip that wheel out—because it blocks the light path for 2/3rds of every frame!
* **Safety Interlock Check:** The manual mentions that the projector has safety features, such as shutting down if the lamp cover is not installed correctly or if it overheats due to poor ventilation. Knowing how the stock unit behaves when an interlock is tripped will help you diagnose problems later when you are trying to trick the motherboard into running without a lamp.



# Test 1: What “1:1 Pixel Mapping” Really Means

Your NEC projector has a **fixed DMD chip resolution**:

For example:

* **1024 × 768** micromirrors (V300X/V260X class)
* Each micromirror = one physical pixel of light.

Each micromirror is either ON or OFF (tilted to reflect light into the lens or not).

For lithography, **each mirror becomes one exposure element**.

So ideally:

```
1 computer pixel  →  1 DMD micromirror
```

No scaling.
No interpolation.
No smoothing.
No filtering.

---

# What Happens If You Don’t Match Resolution

Suppose:

* Projector native resolution = 1024 × 768
* Your computer outputs 1280 × 800

Now the projector must **rescale** the image.

Rescaling means:

* Combining pixels
* Interpolating brightness
* Anti-aliasing edges
* Blurring sharp transitions

Instead of:

```
mirror: ON  OFF  ON  OFF
```

You get something like:

```
mirror: ON  half  half  OFF
```

That destroys sharp edges.

For photolithography, that means:

* Partial exposure
* Blurry features
* Unpredictable polymerization

---

# Why the Checkerboard Test Works

They tell you to create:

A **1-pixel alternating checkerboard pattern**:

```
B W B W B W
W B W B W B
B W B W B W
```

Each square is exactly **1 pixel**.

If everything is perfect (1:1 mapping):

* You should see a *crisp high-frequency pattern*.
* No blur.
* No moiré.
* No gray.

If scaling is happening:

* It looks smeared.
* You see weird waves or moiré patterns.
* It looks grayish instead of sharp black/white.

Why?

Because interpolation blends adjacent pixels.

This test forces the system to reveal whether:

* Pixels are being resized
* Gamma correction is altering contrast
* Smoothing is enabled
* The GPU is scaling

---

# What “Moiré Mess” Means

Moiré appears when:

Two grids overlap slightly out of alignment:

* Your digital pixel grid
* The DMD micromirror grid

If they’re not exactly matched in frequency,
you see beat patterns.

That means:
Your projector is not receiving native resolution.

---

# Why This Is Critical for Lithography

In lithography:

Each micromirror = exposure site.

If mapping is exact:

* You know feature size = projected pixel size.
* You can calculate dimensions precisely.

If scaling occurs:

* Feature size becomes unpredictable.
* Edges get softened.
* Resolution drops dramatically.
* Minimum feature size increases.

---

# Practical Example

Suppose:

Native resolution: 1024 pixels wide
Projected width: 50 mm

Pixel size:

50 mm / 1024 ≈ 49 µm per pixel

So smallest feature ≈ 50 µm.

But if scaling is active:

* That 1-pixel feature may spread across 2–3 mirrors.
* Effective feature size becomes 100–150 µm.

Huge difference.

---

# How To Achieve True 1:1 Mapping

On Linux (since you use Arch):

1. Set display resolution exactly to projector native resolution.
2. Disable scaling in:

   * Desktop environment
   * GPU driver
   * Wayland compositor (important with Hyprland)
3. Ensure:

   * No fractional scaling
   * No DPI scaling
   * No image enhancement modes on projector

Projector settings often have:

* “Auto scaling”
* “Keystone correction”
* “Image enhancement”
* “Overscan”

Disable all of those.

Especially keystone correction — that introduces resampling.

---

# One More Important Thing

Even if digital mapping is 1:1,
optics still introduce blur.

The DMD micromirrors are perfect squares,
but the lens will:

* Slightly defocus
* Add diffraction
* Add spherical aberration

So focus carefully at the exact working distance.

---

# What This Test Is Really Checking

It checks three things:

1. Digital resolution matching
2. Absence of interpolation
3. Sharpness limit of the optical system

It’s not just a display test.
It’s a lithography calibration step.

---

If you want, I can now explain:

* How to calculate your **theoretical minimum feature size**
* Or how to test actual optical resolution using a line-pair test pattern
* Or how to shrink the projected image using reduction optics for higher resolution

Tell me what scale you’re targeting.


# Test 2: Throw Distance stuff 

At 1.3m distance it can make 61.0 cm (W) x 45.7 cm (H)
