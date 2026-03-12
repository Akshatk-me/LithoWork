# 1. THE ENVIRONMENT IMPORT
# This single line imports OpticalModel, FieldSpec, PupilSpec, WvlSpec,
# and Matplotlib (as plt), so we don't have to hunt down internal modules.
from rayoptics.environment import *

# 2. INITIALIZE THE UNIVERSE
opm = OpticalModel()
sm = opm["seq_model"]  # The Geometry (Surfaces and Gaps)
osp = opm["optical_spec"]  # The Physics (Light, Angles, Beams)

# ray-optics defaults to Curvature (1/R).
# We set this to True so we can type normal Radius measurements in mm.
opm.radius_mode = True

# ==========================================
# 3. DEFINE THE PHYSICS (optical_spec)
# ==========================================

# A. Wavelength: Set to a single 405nm UV laser. The '1.0' is the weight/brightness.
osp["wvls"] = WvlSpec([(405.0, 1.0)])

# B. Pupil: How wide is the beam of light?
# 'epd' = Entrance Pupil Diameter. We set our beam to be 10mm wide.
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=10.0)

# C. Field of View (FOV): Where is the light coming from?
# We define three starting angles (0 degrees, 2 degrees, and 5 degrees off-axis)
# to see how the lens bends light that comes in at an angle.
osp["fov"] = FieldSpec(osp, key=["object", "angle"], flds=[0.0, 2.0, 5.0])

# ==========================================
# 4. BUILD THE GEOMETRY (The Doublet)
# ==========================================

# Space from Object to the Lens
sm.gaps[0].thi = 50.0

# Surface 1: Front of the Crown Glass (N-BK7)
# Bulges left (Convex, 25mm radius). It is 5mm thick.
sm.add_surface([25.0, 5.0, "N-BK7", "Schott"])
sm.set_stop()

# Surface 2: The Glued Boundary!
# Curves inward (-20mm radius). The N-BK7 glass ends, and the N-SF5 glass begins.
# The N-SF5 glass is 2mm thick.
sm.add_surface([-20.0, 2.0, "N-SF5", "Schott"])

# Surface 3: The Back of the Flint Glass
# Curves outward severely (-70mm radius). Light exits into the air.
# We set a placeholder distance of 50mm to the wafer (we will auto-focus it later).
sm.add_surface([-70.0, 50.0])

# ==========================================
# 5. CRUNCH THE MATH & VISUALIZE
# ==========================================

# Calculate all the ray paths and paraxial properties
# Also includes Auto-Focus now
opm.update_model()
# Grab the exact distance to the image focus
focal_distance = opm["analysis_results"]["parax_data"].fod.img_dist
# Overwrite the final air gap (Surface 3's thickness) with the perfect distance
sm.gaps[3].thi = focal_distance

# Run the update again so the Layout and Spot Diagram reflect the new perfect focus!
opm.update_model()


# ==========================================
# FIX: THE CORRECT WAY TO GET DATA
# ==========================================

# This prints the visual table to your terminal (returns None)
print("--- Paraxial Data Table ---")
opm["parax_model"].first_order_data()

# This is how you actually extract the variable as a float!
# We look inside the analysis_results dictionary, grab the paraxial data (parax_data),
# and look at the first order data (fod) properties.
efl = opm["analysis_results"]["parax_data"].fod.efl
print(f"\n---> Success! Extracted System Focal Length: {efl:.2f} mm <---")

# ==========================================
# VISUALIZATION (Layout + Spot Diagram)
# ==========================================

# 1. Draw the 2D Layout
layout_plt = plt.figure(
    FigureClass=InteractiveLayout, opt_model=opm, do_draw_rays=True
).plot()
layout_plt.suptitle("2D Lens Layout")

# 2. Draw the Spot Diagram
# This shows you the "footprint" of the rays hitting your wafer.
spot_plt = plt.figure(
    FigureClass=SpotDiagramFigure, opt_model=opm, scale_type=Fit.All_Same
).plot()

# Show the windows!
plt.show()
