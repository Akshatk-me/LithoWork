Based on the technical specifications of your **Leica DM LM**  and the requirements for a DMD lithography system, here is the detailed breakdown of your optical path and its UV compatibility.

### 1. The Full Optical Path (Downward Exposure)

Because your Leica uses **HC Infinity Optics**, the setup is actually quite elegant. You are essentially using the microscope as a telescope in reverse.

* **DMD (Digital Micromirror Device):** Your circuit mask. It must be placed at the **Intermediate Image Plane**. This is exactly where a camera sensor would sit if you were taking a photo.


* **Tube Lens (Internal):** **YES, this is already present.** In your Leica DM LM, the tube lens system (focal length **f = 200 mm**) is located inside the binocular/trinocular head.


* *Role:* It takes the image from your DMD and "collimates" it, turning the light into parallel rays that travel down into the microscope stand.




* **Beamsplitter (Head):** This is a prism inside the trinocular head. You can usually toggle it with a rod to send light to the eyepieces, the top port, or both.


* *Lithography Tip:* Set this to a **50/50 split** if possible. This allows you to project the pattern through the top port while simultaneously seeing it through the eyepieces for alignment.


* **Reflector Cube (Turret):** This is located in the turret just above your objectives.


* *Critical Note:* Since your light is coming from the **top**, it will pass **straight through** the reflector cube. You must ensure you have a **Brightfield (BF)** reflector or a semi-transparent mirror in the path. If there is a solid mirror (for the back-lamp), it will block your projector.




* **Objective Lens:** Takes the parallel light from the stand and focuses the DMD pattern onto your wafer.


* **Wafer:** Placed on the stage.



### 2. The Full Optical Path (Upward Observation)

* **Wafer -> Objective -> Reflector Cube -> Beamsplitter -> Eyepiece -> Camera.**
* Since your camera is on the eyepiece, it uses the existing eyepieces' magnification. You do not need additional lenses for the camera if it is already looking through a standard eyepiece.

### 3. UV Compatibility Check (405nm Focus)

The Leica DM LM is a "Materials" microscope, which is generally better for UV than biological scopes, but there are two things to check:

* **The "HC" Optics:** Leica's "High Contrast" (HC) glass is high-quality and typically transmits **405nm (Violet/Near-UV)** light very well. Standard glass starts blocking light significantly only below 350nm.


* **The BG 38 Filter:** **WARNING.** The manual mentions a **BG 38 filter** is often built into the incident light path. This is a "Daylight" filter designed to block Infrared, but it also **blocks a significant amount of UV light.**


* *Action:* Check your internal turret or the light path modules. If you find a blue-tinted glass filter labeled "BG 38," you should remove it for lithography.




* **Reflector Cubes:** If you have a **Fluorescence Filter Cube** (often used for DAPI/UV excitation), it is perfectly optimized to reflect UV and transmit visible light—this would be the ideal "mirror" for your system.



### 4. Summary: Do you need to buy new lenses?

**No, you likely do not need new lenses inside the microscope.**

* The **Tube Lens** (f=200mm) is already in the head.


* The **Objective** handles the final reduction.


* **One "Maybe":** If your DMD chip is very small (like the 0.65" chip in your NEC projector), the 200mm tube lens might make the image too small or too large on the wafer. You might eventually want a "Relay Lens" between the DMD and the Port to "pre-size" the image, but for your first operational test, you can go without it.

**Your Next Step:** Verify that when you look into the top trinocular port (with the head removed), you can see straight through to the objective hole. If you can see through it, your "Downward" path is clear!
