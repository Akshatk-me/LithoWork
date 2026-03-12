For photolithography, we do not want the image to look "good" (balanced colors, smooth skin tones). We want it to be **intense, raw, and mathematically accurate.**
* **One "Maybe":** If our DMD chip is very small (like the 0.65" chip in our NEC projector), the 200mm tube lens might make the image too small or too large on the wafer. We might eventually want a "Relay Lens" between the DMD and the Port to "pre-size" the image, but for our first operational test, you can go without it.

Here is the exact configuration profile for the NEC V300WG. For now using the projector in sRGB mode as it's easier on eyes. For exposure full-bright preset mode will be preferred.

### 1. The "Preset" (Picture Mode)

* **Setting:** Select **"High-Bright"** (or just "Bright").
* **Why:**
* Movie/sRGB modes use filters to make colors look accurate. This *blocks* light.
* "High-Bright" removes most internal color correction and pumps raw light through the lens. This maximizes the UV/Blue spectrum we need to cure the resin.



### 2. The Critical Image Sliders

Go into the Image/Picture menu and adjust these manually:

* **Sharpness:** **Set to 0 (Lowest Possible).**
* *Critical:* "Sharpness" is a lie. It adds digital halos (white outlines) around black text to make it "pop" for reading. In lithography, this will cure resin where we don't want it (at the edges of traces). We want the *optics* to be sharp, but the *software* to be soft.


* **Contrast:** **Crank it up (Start at 80–90%).**
* This controls the intensity of the "White" (ON) pixels. Higher contrast = faster curing time.


* **Brightness:** **Keep at Default (usually 50%).**
* This controls the darkness of the "Black" (OFF) pixels.
* *The Trap:* If we turn brightness up too high, wer "black" background will turn gray and emit weak UV light, slowly curing the parts of the board we wanted to keep empty.


* **Color / Tint:** **Ignore.**
* These are usually for analog video. In "High-Bright" mode, these might even be disabled.



### 3. The "Setup" Menu (Hardware Control)

* **ECO Mode:** **OFF.**
* We need the lamp running at full 100% power to get the shortest exposure times.


* **Fan Mode:** **High / High Altitude.**
* Since we are running the lamp at 100% power stationary for 30+ minutes, the unit will get hot. Forcing the fan to "High" keeps the bulb cool and extends its life.


* **3D Mode:** **OFF.**
* *Critical:* As wer text file warned, 3D mode strobes the light invisibly. This will mess up wer exposure timing. Ensure this is explicitly disabled.


* **Wall Color:** **OFF.**
* Do not let the projector try to color-correct for a beige wall.



### 4. Why are options "Blurred Out" (Grayed Out)?

This is actually **good news**.

* **Overscan / Aspect Ratio:** Often grayed out because we are sending a digital HDMI signal at the native resolution (1280x800). The projector detects this is a computer signal and locks pixel-to-pixel mapping automatically.
* *Check:* If "Overscan" is available, ensure it is set to **0%** or **OFF**. Overscan zooms the image in slightly, which cuts off edges and destroys resolution.


* **Tint / Color:** These are for Analog (VGA/RCA) signals. HDMI sends exact digital color values, so the projector disables these sliders to prevent we from ruining the digital signal.

Projector Settings: Hue & Brightness

- Hue: Ignore it. Hue changes the color balance (e.g., making red look purple). Since wer lithography mask is purely Black and White, Hue does nothing. Leave it at default.

- High-Bright Intensity: Yes, turn it OFF for now.

- Safety: Do not stare at the projected light in High-Bright mode. It is intense enough to leave afterimages.

- Workflow: Use a dimmer mode (like "Movie" or "sRGB") while we are focusing and setting up wer Linux display. Only switch to "High-Bright" + "High Fan" for the actual 30-minute exposure.




### Summary Checklist

1. **Mode:** High-Bright
2. **Contrast:** High (85%)
3. **Sharpness:** 0 (Minimum)
4. **Eco Mode:** Off
5. **Fan:** High

