Converting a commercial projector like the NEC V300W into a DIY maskless photolithography system is a classic "hacker" project. It allows you to project circuit patterns or micro-structures directly onto a photosensitive surface (photoresist) without needing a physical mask.

Because you want to do this **cheaply**, we will focus on **Maskless Projection Lithography**. This uses the projector's original optics (mostly) to shrink the image down, rather than needing expensive contact aligners.

### **1. The Core Concept**

You are replacing the projector's "white" light source with a UV light source (usually a UV LED). The projector's DLP chip (the Digital Micromirror Device) acts as a programmable mask, reflecting UV light only where you want your pattern to be.

**Why the NEC V300W?**

* **DLP Technology:** It uses a DLP chip (not LCD), which is crucial. DLP chips reflect UV light much better than LCD panels (which block UV).
* **Resolution:** 1280x800 is decent. With 10x optical reduction, you can theoretically hit feature sizes around 10–20 microns (good for PCBs and basic microfluidics).

---

### **2. Bill of Materials (The "Cheap" Route)**

| Component | Why you need it | "Cheap" Solution |
| --- | --- | --- |
| **UV Light Source** | The photoresist reacts to UV, not white light. | **High Power UV LED (10W-30W)**. Wavelength depends on your resist (see below). |
| **LED Driver** | To power the LED. | A generic constant current LED driver or even a bench power supply. |
| **Heatsink + Fan** | UV LEDs get very hot and will burn out without cooling. | Repurpose an old **CPU cooler** from a PC. |
| **Optics** | To focus the image down to a small size. | Use the **stock projector lens** + a cheap "diopter" or magnifying glass (macro lens) from a camera store. |
| **Z-Axis Stage** | To focus the image precisely on your wafer/PCB. | A manual **microscope stand** (find a broken microscope on eBay) or a 3D printed screw stage. |
| **Substrate** | The material you are printing on. | Copper clad board (for PCBs) or silicon wafers/glass slides. |

**Important Note on Wavelength:**

* **365nm (UV-A):** Required for standard industrial photoresists (like SU-8 or AZ series).
* **405nm (Violet):** Works for "Dry Film" photoresist (cheap blue PCB film) and UV curing resins. **This is cheaper and easier to find.**

---

### **3. The Conversion Process**

#### **Step 1: The Teardown**

Open the NEC V300W. You need to strip it down to the "optical engine" and the main motherboard.

* **Goal:** Remove the main high-pressure mercury lamp. It is bulky, hot, and dangerous.
* **Save:** The fans. You might need to keep them plugged in so the projector thinks it's cooling properly.

#### **Step 2: The "Lamp Ballast Bypass" (The Hardest Part)**

Projectors have a safety feature: if the lamp doesn't ignite, the projector shuts down. Since you removed the lamp, you must "trick" the motherboard.

* **How to do it:** Locate the **lamp ballast** (the high-voltage board powering the lamp). Look for a connector going from the ballast to the main motherboard (usually 3-5 wires).
* **The Hack:** usually involves an **optocoupler**. The motherboard expects a specific signal (often "Low" or "High") on one of these wires to confirm "Lamp is On." You will likely need to bridge two pins or ground a specific wire to simulate this signal.
* *Search online for "NEC projector lamp ballast bypass" for specific pinouts, as getting this wrong can fry the board.*



#### **Step 3: Modifying the Optical Path**

* **Remove the Color Wheel:** The V300W has a spinning color wheel to make color images. You don't want this; it blocks light and makes noise.
* *Hack:* If you unplug the color wheel, the projector might throw an error. You may need to leave the motor plugged in and spinning somewhere out of the way, or build a small circuit (using a 555 timer) to simulate the RPM signal pulse.


* **Remove UV Filters:** Check the lens assembly for any glass that looks slightly yellow or greenish (IR/UV cut filters). Remove them. You want *maximum* UV throughput.

#### **Step 4: Installing the UV LED**

* Mount your **UV LED** onto your **CPU heatsink**.
* Place this assembly exactly where the old lamp bulb was.
* **Alignment:** This is critical. You must position the LED so its light enters the "light tunnel" (a small rectangular mirror tunnel) perfectly. If it's off-center, your illumination will be uneven.

#### **Step 5: Focusing (The "Reduction" Setup)**

The stock lens is designed to project a 100-inch image at 3 meters. You want a 1-inch image at 10 centimeters.

* **Option A (Cheapest):** Add a spacer behind the projection lens to move it further away from the DLP chip. This turns it into a "macro" lens.
* **Option B (Better):** Place a secondary convex lens (like a generic magnifying glass or a cheap telescope eyepiece) in front of the projector lens to shorten the focal length.

---

### **4. Software & Workflow**

You don't need expensive lithography software.

1. **Design:** Draw your circuit/pattern in Inkscape or CAD. Make it **Black and White** (monochrome).
2. **Invert:** Remember, DLP mirrors reflect light for "White" pixels.
* If using **Positive Resist**: Light dissolves the resist. Draw your traces in **Black** (no light) and background in **White** (light).
* If using **Negative Resist** (Dry Film): Light hardens the resist. Draw traces in **White** (light) and background in **Black**.


3. **Project:** Connect the projector to your PC as a second monitor. Display the image full screen.

### **5. Summary of Costs (Estimated)**

* **NEC V300W:** (Assuming you already have it).
* **10W-20W UV LED (405nm or 365nm):** $20 - $40 (AliExpress/Amazon).
* **Heatsink:** $0 (Scavenged).
* **Power Supply:** $15 (or use an old laptop brick).
* **Dry Film Photoresist:** $15 for a large roll.
* **Developer Chemicals:** $10 (Soda Ash / Sodium Carbonate).
* **Total "New" Spend:** **~$60 - $80 USD.**

### **Crucial Safety Warnings**

1. **UV Light is Invisible and Dangerous:** A 10W UV LED can permanently damage your retina in seconds. **You MUST wear UV-blocking safety glasses** (orange/yellow tinted) whenever the LED is on.
2. **High Voltage:** The original lamp ballast produces thousands of volts. **Do not plug the projector in while the ballast is exposed.** Ideally, completely remove the ballast board once you figure out the bypass signal.

### **Next Step**

Would you like me to help you identify the specific **pinout for the lamp ballast bypass** on NEC projectors, or would you like a guide on how to **calculate the exposure time** for your specific photoresist?
