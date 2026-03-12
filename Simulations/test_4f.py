from rayoptics.environment import *

opm = OpticalModel()
sm = opm["seq_model"]
osp = opm["optical_spec"]
opm.radius_mode = True

# ==========================================
# 1. PHYSICS (Back to full 10mm light!)
# ==========================================
osp["wvls"] = WvlSpec([(405.0, 1.0)])
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=3.0)

# We will just track the center and the extreme edge of the DMD
osp["fov"] = FieldSpec(osp, key=["object", "angle"], flds=[0.0, 5.0])

# ==========================================
# 2. LENS 1: THE TUBE LENS (f = 100mm)
# ==========================================
# Place the DMD exactly at the 100mm focal point!
sm.gaps[0].thi = 100.0

# A 100mm Achromatic Doublet
sm.add_surface([61.0, 4.0, "N-BK7", "Schott"])
sm.set_stop()  # The bottleneck is the front lens
sm.add_surface([-44.0, 1.5, "N-SF5", "Schott"])
sm.add_surface([-140.0, 50.0])  # Exiting glass. The 50mm is the "Infinity Space" gap.

# ==========================================
# 3. LENS 2: THE OBJECTIVE (f = 20mm)
# ==========================================
# A small, heavily curved 20mm Achromatic Doublet
sm.add_surface([12.0, 4.0, "N-BK7", "Schott"])
sm.add_surface([-10.0, 1.5, "N-SF5", "Schott"])

# Exiting glass. We put a temporary 20mm gap to the wafer.
sm.add_surface([-40.0, 20.0])

# ==========================================
# 4. AUTO-FOCUS & VISUALIZE
# ==========================================
opm.update_model()


# Grab the perfect focal distance and apply it to the final air gap (the wafer)
fod = opm["analysis_results"]["parax_data"].fod
focal_distance = fod.img_dist

opm.update_model()  # Update with perfect focus
print("\n---> 4f System Loaded! <---")

# print the table
opm["parax_model"].first_order_data()

# extract values properly
fod = opm["analysis_results"]["parax_data"].fod

print(f"Magnification: {fod.m:.2f}x")


layout_plt = plt.figure(
    FigureClass=InteractiveLayout, opt_model=opm, do_draw_rays=True
).plot()
spot_plt = plt.figure(
    FigureClass=SpotDiagramFigure, opt_model=opm, scale_type=Fit.All_Same
).plot()

# 2. Create the PSF Plot
# This will generate a 3D "mountain" plot for each field
psf_plt = plt.figure(FigureClass=WavefrontFigure, opt_model=opm).plot()
psf_plt.suptitle("Point Spread Function (The Optical Brush)")

plt.show()
