This documentation outlines the plan for converting your **Leica DM LM** microscope and **NEC NP-V300WG** projector into a high-precision maskless microlithography system.

---

### **Part 1: Project Objective (The "Why")**

The goal is to build a **Digital Micromirror Device (DMD) Maskless Lithography** setup.

* **The Process:** A computer sends a circuit pattern (the mask) to the projector. Instead of projecting it onto a wall, we project it *backward* through the microscope.
* **The Result:** The microscope objective acts as a "shrink ray," reducing the DMD’s image by 5x, 10x, or 50x. This allows you to print features as small as **1–2 micrometers** onto a silicon wafer coated with light-sensitive photoresist.

---

### **Part 2: Hardware Analysis (What is already present)**

#### **1. The Microscope: Leica DM LM**

* **Optical System:** Uses the **HC Infinity-Corrected** system. This is ideal because the light between the objective and the tube lens is "parallel," making it very easy to insert a projector image without blurring.
* **Tube Lens:** Contains an internal lens with a focal length of **200 mm**.
* **Incident Light Path:** Designed for materials science, meaning it already has the "vertical illuminator" path needed to bounce light down through the objective onto a wafer.
* **Stage:** Features a **3-gear focus drive** for extreme precision when finding the focal plane of your wafer.
* **Objective Threads:** Uses specialized **M25** or **M32** threads (standard biological microscopes use smaller RMS threads).

#### **2. The Projector: NEC NP-V300WG**

* **DMD Chip:** Contains a **0.65" DLP chip**.
* **Resolution:** **1280 x 800 (WXGA)**. This provides 1,024,000 individual "pixels" (micromirrors) to act as your digital mask.
* **Light Engine:** Currently uses a high-pressure mercury lamp and a color wheel (both of which we will remove).

---

### **Part 3: Gap Analysis (What we lack and need)**

#### **1. The UV Light Conversion**

* **What we lack:** A light source that can trigger photoresist (standard bulbs don't emit enough of the right UV).
* **What to buy:** A **405nm UV LED** (minimum 10W–30W) and a dedicated **LED Constant Current Driver**.
* **Why 405nm?** The Leica HC optics are high-quality glass but will block deeper UV (365nm). 405nm is a "near-UV" violet that passes through glass but still hardens most common photoresists like Shipley S1813.

#### **2. Mechanical Coupling**

* **What we lack:** A way to physically and light-tightly attach the projector's DMD to the microscope's trinocular port.
* **What to 3D Print:** * A **DMD-to-Microscope Adapter** that fits the Leica dovetail mount on the trinocular head.
* A **UV LED Heat-Sink Mount** to replace the original projector lamp housing.
* An **Internal Filter Bypass** (if your microscope has a "BG38" filter inside, it will block UV and must be removed or moved).



#### **3. Optical Alignment**

* **What we lack:** A "Relay Lens."
* **The Requirement:** You cannot just remove the projector lens and hope for the best. To get a sharp image, you need a lens (often a 100mm–200mm achromatic doublet) to "collimate" the DMD light before it enters the microscope's infinity path.

---

### **Plan of Action (Proposed Steps)**

1. **Phase 1: Projector Teardown & LED Mod.** Strip the NEC projector down to the DMD chip, bypass the "lamp door" and "color wheel" sensors so the projector stays on without its original bulb, and mount the UV LED.
2. **Phase 2: Microscope Preparation.** Clean the internal incident light turret and ensure a **Brightfield (BF) reflector** is in the path to bounce the top-down light.
3. **Phase 3: Optical Coupling.** Measure the distance between the DMD and the microscope port to design the 3D-printed adapter and select the correct relay lens.
4. **Phase 4: Calibration & Focus.** Use a "dummy" wafer with a fluorescent dye to see the projected pattern and confirm it is sharp across the whole field.
5. **Phase 5: First Exposure.** Spin resist on a wafer and attempt a timed exposure.

**Which part of this documentation should we dive into first? The Projector Teardown (Phase 1) or the Microscope Internal Setup (Phase 2)?**
