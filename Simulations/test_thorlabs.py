from rayoptics.environment import *

# ==========================================
# 1. LOAD THE REAL THORLABS LENS
# ==========================================
# open_model builds the full seq_model from the Zemax file
opm = open_model("AC254-050-A-ML-Zemax-ZMX.zmx")
sm = opm["seq_model"]
osp = opm["optical_spec"]

opm.radius_mode = True

# ==========================================
# 2. APPLY OUR LITHOGRAPHY SETTINGS
# ==========================================
# Thorlabs defaults to red/green light. We must force it to 405nm UV.
osp["wvls"] = WvlSpec([(405.0, 1.0)])

# Set our 10 mm beam width and our 3 angles
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=3.0)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], flds=[0.0, 2.0, 5.0])

# ==========================================
# 3. SET THE DISTANCES & AUTO-FOCUS
# ==========================================
# Push the DMD far away (300 mm) so the lens SHRINKS the image instead of projecting it.
sm.gaps[0].thi = 300.0

opm.update_model()  # Run the math

# Grab the perfect focal distance and apply it to the final air gap (the wafer)
fod = opm["analysis_results"]["parax_data"].fod
focal_distance = fod.img_dist

opm.update_model()  # Update with perfect focus

# ==========================================
# 4. VISUALIZE
# ==========================================
print("\n---> Thorlabs Lens Loaded! <---")

# print the table
opm["parax_model"].first_order_data()

# extract values properly
fod = opm["analysis_results"]["parax_data"].fod

print(f"Magnification: {fod.m:.2f}x")

prinlayout_plt = plt.figure(
    FigureClass=InteractiveLayout, opt_model=opm, do_draw_rays=True
).plot()
spot_plt = plt.figure(
    FigureClass=SpotDiagramFigure, opt_model=opm, scale_type=Fit.All_Same
).plot()

plt.show()
