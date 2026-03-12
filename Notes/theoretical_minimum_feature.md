Good — now we do real lithography physics.

We’ll compute:

1. Pixel-limited resolution (digital limit)
2. Optical diffraction limit (lens limit)
3. What happens if you add reduction optics

Since this is a **stock NEC V300X/V300W class projector**, I’ll assume:

* Native resolution: **1024 × 768 (XGA)**
* Standard projection lens
* No reduction optics
* You project directly onto substrate

---

# 1️⃣ Pixel-Limited Minimum Feature Size (Stock Setup)

This is the most important constraint right now.

Each DMD micromirror = one projected pixel.

So:

$$\text{Feature size} = \frac{\text{Projected image width}}{\text{Horizontal pixels}}$$

Let’s compute realistic cases.

---

## At bare minimum throw: 

At 1.3m distance it can make 61.0 cm (W) x 45.7 cm (H)

So pixel size $\approx 6100/1024mm$ which is about $5.95 mm$


## Case A — 100 mm wide projection


$$100 \text{ mm} / 1024$$


Pixel size ≈ **97.7 µm**

Minimum line feature ≈ 1 pixel ≈ **100 µm**

Realistically:

* You need at least 2 pixels per line
* So practical minimum ≈ **200 µm**

---

## Case B — 50 mm wide projection

[
50 / 1024
]

Pixel size ≈ **48.8 µm**

Practical minimum ≈ **100 µm**

---

## Case C — 25 mm wide projection

[
25 / 1024
]

Pixel size ≈ **24.4 µm**

Practical minimum ≈ **50 µm**

---

### ⚠ Important:

You cannot shrink infinitely.

Projectors have a minimum focus distance.

Stock projector optics are designed to project large images (0.7–3 meters wide). When you move very close:

* Focus degrades
* Field curvature increases
* Distortion increases
* Keystone correction (if used) destroys pixel mapping

So realistically with stock optics:

**Best-case practical minimum ≈ 80–150 µm**

---

# 2️⃣ Optical Diffraction Limit

Now let’s check if optics could limit you before pixels do.

Diffraction limit:

[
\text{Resolution} \approx 1.22 \frac{\lambda}{\text{NA}}
]

For visible blue:
[
\lambda \approx 450 \text{ nm}
]

Projector lenses typically:

* f-number ~ 2–2.5
* NA ≈ 1/(2 f#)

If f/2:

[
NA \approx 1/(2×2) = 0.25
]

Resolution:

[
1.22 × 450nm / 0.25
]

≈ **2.2 µm**

That is MUCH smaller than your pixel size.

So:

👉 **Your system is pixel-limited, not diffraction-limited.**

Optics are not the bottleneck.
DMD resolution is.

---

# 3️⃣ What If You Add Reduction Optics?

This is where things get interesting.

Instead of projecting 50 mm wide,
you re-image the DMD with a microscope objective.

Suppose:

* 10× reduction lens
* You shrink image 10× smaller

If pixel size was 50 µm → becomes:

[
50 µm / 10 = 5 µm
]

Now we’re in real microfabrication territory.

With:

* 20× objective → ~2–3 µm features
* 40× objective → ~1–2 µm (now diffraction matters)

At that point:

* Diffraction limit (~2 µm for blue light) becomes relevant
* DMD mirror size on chip (~10–13 µm typical) also becomes important

But stock projector lens cannot do this.
You must remove projector optics and directly re-image the DMD.

That becomes a serious optical setup.

---

# 4️⃣ Reality Check for Stock NEC Projector

Without modifying optics:

| Projected Width | Pixel Size | Practical Minimum |
| --------------- | ---------- | ----------------- |
| 100 mm          | ~100 µm    | ~200 µm           |
| 50 mm           | ~50 µm     | ~100 µm           |
| 25 mm           | ~25 µm     | ~50 µm            |

But remember:

* Focus limitations may prevent 25 mm projection
* Illumination uniformity decreases at short distances
* Heat may affect substrate

So I would estimate:

**Safe working lithography limit with stock optics: ~100 µm**

That’s good enough for:

* Microfluidic channels
* PCB traces
* MEMS proof-of-concept
* Photoresist testing

Not good enough for:

* CMOS-scale features
* Sub-10 µm structures

---

# 5️⃣ The True Hard Limit (Physics of DMD)

The DMD mirror pitch is typically ~10–13 µm on chip.

Even if you perfectly reimage it:

You cannot get features smaller than mirror pitch × optical reduction.

So:

If mirror pitch = 13 µm
With 10× reduction → 1.3 µm theoretical pixel

That’s your ultimate lower bound.

---

# Summary

With stock NEC projector:

👉 You are pixel-limited
👉 Practical minimum ≈ 80–150 µm
👉 Diffraction is irrelevant at this scale

With optical reduction:

👉 You can push into 5–10 µm range
👉 Below ~2 µm diffraction becomes dominant

---

If you want, next we can:

* Compute actual feature size for YOUR specific projection distance
* Design a 5–10 µm reduction system
* Or analyze whether removing projector optics is feasible for your model

What scale are you targeting?

