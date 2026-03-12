* **One "Maybe":** If our DMD chip is very small (like the 0.65" chip in our NEC projector), the 200mm tube lens might make the image too small or too large on the wafer. You might eventually want a "Relay Lens" between the DMD and the Port to "pre-size" the image, but for our first operational test, you can go without it.
To achieve **microfluidics** (channels around 20–50 microns wide) with your NEC V300W projector, the stock lens is not enough. We need to shrink the image by a factor of ~50x to 100x.

Here is the optical assembly we need, followed by a breakdown of every major lens type in existence.

---

### **Part 1: The Specific Optical Assembly for Microfluidics**

We need an optical setup that turns your projector into a **reverse microscope**. Instead of taking a tiny object and making it huge for your eye, you are taking a "huge" image (the DLP chip) and making it tiny for the wafer.

#### **Option A: The "Reversed Eyepiece" (Best Value Hack)**

This is the standard DIY method. It uses a cheap telescope eyepiece mounted backwards.

* **The Component:** A **25mm Plössl Telescope Eyepiece**.
* **Cost:** ~$15–$20 on Amazon/eBay.
* **Why:** These eyepieces are designed to take parallel light and focus it into your eye. If you reverse it, it takes the projection light and focuses it down to a tiny, sharp square.


* **The Setup:**
1. Remove the projector's stock main lens.
2. 3D print (or PVC pipe) a mount to hold the eyepiece **backwards** (eye-side facing the DLP chip).
3. **Distance:** We will need to experiment with the distance from the DLP chip to the eyepiece (usually 30–50mm).


* **Result:** This will give you a projection area of roughly **10mm x 6mm**.
* **Resolution:** We can achieve ~10–15 micron features.

#### **Option B: The "Microscope Objective" (High Precision)**

If you need features smaller than 10 microns, you need professional glass.

* **The Components:**
1. **Tube Lens:** A standard achromatic lens (f=150mm or 200mm).
2. **Microscope Objective:** A 4x or 10x Plan Achromat objective (eBay, ~$20).


* **The Setup:**
* **DLP Chip** -> **Tube Lens** (collimates the light) -> **Objective Lens** -> **Wafer**.


* **Why:** This is an "Infinity Corrected" system. It allows you to put filters or mirrors in the middle without messing up the focus.

#### **Crucial Concept: Telecentricity**

For microfluidics, you want the walls of your channels to be straight up and down (90°).

* **Problem:** Normal lenses project light at an angle (like a pyramid). This makes your channel walls slanted (trapezoidal).
* **Solution:** A **Telecentric Lens**. These ensure all light rays hit the wafer straight down (parallel).
* **DIY Version:** Place a large Fresnel lens or a simple convex lens *right before* the projection lens to straighten the light beam before it enters your reduction optics.

---

### **Part 2: What are all the lenses in the world?**

Optical lenses are categorized by **Shape** (geometry) and **Function** (application). Here is the "Field Guide to Lenses."

#### **1. Categorized by Shape (The Geometry)**

These are the fundamental building blocks.

| Lens Type | Shape | What it does | Diagram (Mental) |
| --- | --- | --- | --- |
| **Convex (Converging)** | Thicker in the middle. | Focuses light to a single point. Used in magnifying glasses and projectors. | `()` |
| **Concave (Diverging)** | Thinner in the middle. | Spreads light out. Used in peepholes and glasses for nearsightedness. | `)(` |
| **Plano-Convex** | Flat on one side, curved out on the other. | The "standard" focusing lens. Best for focusing parallel light (like lasers). | ` |
| **Meniscus** | Curved on *both* sides (like a crescent moon). | Used in combination with other lenses to correct distortion. | `((` |
| **Aspheric** | The curve is not a perfect sphere; it changes shape. | **High-End.** Reduces "spherical aberration" (blurriness at the edges). Essential for crisp microfluidic corners. | Complex curve |

#### **2. Categorized by Correction (The Quality)**

Glass bends different colors of light at different angles (like a prism). This is bad for lithography because your UV light might not be perfectly single-wavelength.

* **Singlet:** A single piece of glass. Cheap, but suffers from "Chromatic Aberration" (purple fringing).
* **Achromat (Doublet):** Two lenses glued together (Crown glass + Flint glass). They cancel out the color separation. **Highly recommended for your project.**
* **Apochromat (Triplet):** Three lenses glued together. Perfect color correction. Very expensive (used in high-end microscopes).

#### **3. Categorized by Application (The Special Forces)**

These are complex assemblies of many glass elements.

* **Macro Lens:** Designed to focus very close to an object.
* **Telephoto:** Designed to magnify distant objects.
* **Wide Angle / Fisheye:** Captures a massive field of view (useless for lithography, distorts edges).
* **:**
* **Telecentric Lens:** The "Holy Grail" for metrology and lithography. It only accepts or projects light rays that are parallel to the optical axis.
* *Result:* Objects don't change size if they are slightly out of focus. This ensures your microfluidic walls are perfectly vertical.


* **F-Theta (Scanning) Lens:** Used in laser cutters. It ensures the laser spot stays the same size even at the corners of the work area.
* **GRIN (Gradient Index) Lens:** A flat rod of glass where the *material itself* changes density internally to bend light. Used in fiber optics and endoscopes.

### **The "Cheap" Shopping List for We**

Don't buy professional optical lab gear (Thorlabs/Edmund Optics) yet; it's too expensive. Go to **AliExpress** or **eBay** and search for:

1. **"25mm Plossl Eyepiece"** (The projection lens).
2. **"50mm Double Convex Lens Glass"** (To act as a condenser for your LED).
3. **"UV Fused Silica Plano-Convex"** (Only if you are rich—standard glass blocks some UV, but for 405nm/365nm, standard glass is usually "okay enough" for hobby use).

