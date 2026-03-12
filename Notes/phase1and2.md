## Phase 1: The Projector "Brain Surgery" (NEC NP-V300WG)

The goal here is to strip your projector down until it is just a **DMD chip controller**. We need to convince the projector it is "on" and "happy" even though its original lamp is gone and we've replaced it with a UV LED.

### 1. Opening the Patient

* **Remove the Lamp Housing:** Unscrew the lamp door and pull out the bulb module. You won't need this again (sell it on eBay if it's still good!).
* **Remove the Outer Shell:** Locate all screws on the bottom. Be careful—projector plastic becomes brittle over time.
* **The Projection Lens:** Unscrew or unclip the large lens assembly. Keep it; you might use one of its internal lenses later as your **Relay Lens**.

### 2. Bypassing the "Lamp Error" (The Optocoupler Hack)

Projectors have a safety system: if the lamp doesn't ignite, the projector shuts down. To bypass this on the NEC V300 series:

* **The Ballast:** This is the large circuit board that powers the lamp. It is connected to the Mainboard by a small **3-pin or 4-pin cable**.
* **The Signal:** This cable carries a "Lamp Lit" signal. Usually, inside the ballast, there are 2 or 3 **Optocouplers** (small 4-pin rectangular chips).
* **The Hack:** You typically need to **bridge (short) the output pins** of the "Lamp OK" optocoupler. This tells the CPU "The lamp is bright and healthy!"
> **Note:** Since I'm an AI, I can't physically probe your board, but search for *"NEC V300 lamp bypass optocoupler"* on electronics forums. Usually, you'll see three optocouplers; you want to short the one that sends a signal *to* the mainboard.



### 3. The Color Wheel "Side-Quest"

DLP projectors use a spinning rainbow wheel. If it stops, the DMD stops.

* **Don't Unplug It:** If you unplug it, the projector will throw a "Fan/Wheel Error."
* **Move It:** Physically unscrew the color wheel assembly from the light path but **keep it plugged into the motherboard**. Tape it securely to the side of the chassis where it can spin freely without blocking your UV light.
* **The Result:** The projector "thinks" it's making colors, but the DMD is now seeing pure light from your UV LED.

---

## Phase 1.5: Adding the "Ink" (405nm UV LED)

Now you need to put the UV light where the old bulb used to be.

### 1. Sourcing the LED

* **What to buy:** A **10W to 30W 405nm COB LED**.
* **Cooling:** This LED will get **hot**. You must mount it to a large aluminum heatsink with a dedicated fan. You can often reuse one of the projector's internal fans for this.
* **Driver:** You need a **Constant Current LED Driver** (e.g., a Mean Well or a generic buck converter set to the correct Amps).

### 2. Alignment

The LED must point exactly into the small rectangular opening where the light enters the "Integrator Rod" (a glass tunnel inside the projector).

* **3D Print Needed:** You’ll eventually need a bracket to hold your LED+Heatsink perfectly centered on that tunnel entrance.

---

## Phase 2: Microscope Filter Purge (Leica DM LM)

Before we mount the projector, we must ensure the microscope isn't "eating" your UV light.

* **Find the BG 38 Filter:** Look at your **Incident Light Turret** (the wheel above the objectives). Many Leica DM LM units have a "Daylight Filter" (BG 38) built-in. This glass is slightly blue.
* **Why it's bad:** It's designed to make yellow light look white, but it **strongly absorbs 405nm UV**.
* **Action:** Rotate your turret. If you see a blue-tinted filter slide or a position labeled "BG 38," move it to an empty slot or remove the glass.

---

### **Our Progress Check**

* [x] Defined the Optical Path.
* [ ] **In Progress:** Projector Teardown (NEC NP-V300WG).
* [ ] **In Progress:** UV LED Mounting.
* [ ] Microscope Filter Check.

**Would you like me to find a specific diagram of where that BG 38 filter is usually hidden in the Leica stand, or should we talk about how to drive the UV LED safely?**
