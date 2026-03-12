Based on the technical specifications of our **Leica DM LM**  and the requirements for a DMD lithography system, here is the detailed breakdown of our optical path and its UV compatibility.

### 1. The Full Optical Path (Downward Exposure)

Because our Leica uses **HC Infinity Optics**, the setup is actually quite elegant. We are essentially using the microscope as a telescope in reverse.

* **DMD (Digital Micromirror Device):** Wer circuit mask. It must be placed at the **Intermediate Image Plane**. This is exactly where a camera sensor would sit if we were taking a photo.


* **Tube Lens (Internal):** **YES, this is already present.** In our Leica DM LM, the tube lens system (focal length **f = 200 mm**) is located inside the binocular/trinocular head.


* *Role:* It takes the image from our DMD and "collimates" it, turning the light into parallel rays that travel down into the microscope stand.




* **Beamsplitter (Head):** This is a prism inside the trinocular head. We can usually toggle it with a rod to send light to the eyepieces, the top port, or both.


* *Lithography Tip:* Set this to a **50/50 split** if possible. This allows we to project the pattern through the top port while simultaneously seeing it through the eyepieces for alignment.


* **Reflector Cube (Turret):** This is located in the turret just above our objectives.


* *Critical Note:* Since our light is coming from the **top**, it will pass **straight through** the reflector cube. We must ensure we have a **Brightfield (BF)** reflector or a semi-transparent mirror in the path. If there is a solid mirror (for the back-lamp), it will block our projector.




* **Objective Lens:** Takes the parallel light from the stand and focuses the DMD pattern onto our wafer.


* **Wafer:** Placed on the stage.



### 2. The Full Optical Path (Upward Observation)

* **Wafer -> Objective -> Reflector Cube -> Beamsplitter -> Eyepiece -> Camera.**
* Since our camera is on the eyepiece, it uses the existing eyepieces' magnification. We do not need additional lenses for the camera if it is already looking through a standard eyepiece.

### 3. UV Compatibility Check (405nm Focus)

The Leica DM LM is a "Materials" microscope, which is generally better for UV than biological scopes, but there are two things to check:

* **The "HC" Optics:** Leica's "High Contrast" (HC) glass is high-quality and typically transmits **405nm (Violet/Near-UV)** light very well. Standard glass starts blocking light significantly only below 350nm.


* **The BG 38 Filter:** **WARNING.** The manual mentions a **BG 38 filter** is often built into the incident light path. This is a "Daylight" filter designed to block Infrared, but it also **blocks a significant amount of UV light.**


* *Action:* Check our internal turret or the light path modules. If we find a blue-tinted glass filter labeled "BG 38," we should remove it for lithography.




* **Reflector Cubes:** If we have a **Fluorescence Filter Cube** (often used for DAPI/UV excitation), it is perfectly optimized to reflect UV and transmit visible light—this would be the ideal "mirror" for our system.



### 4. Summary: Do we need to buy new lenses?

**No, we likely do not need new lenses inside the microscope.**

* The **Tube Lens** (f=200mm) is already in the head.


* The **Objective** handles the final reduction.


* **One "Maybe":** If our DMD chip is very small (like the 0.65" chip in our NEC projector), the 200mm tube lens might make the image too small or too large on the wafer. We might eventually want a "Relay Lens" between the DMD and the Port to "pre-size" the image, but for our first operational test, we can go without it.

**Our Next Step:** Verify that when we look into the top trinocular port (with the head removed), we can see straight through to the objective hole. If we can see through it, our "Downward" path is clear!
