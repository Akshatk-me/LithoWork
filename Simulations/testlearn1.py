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
# 4. BUILD THE GEOMETRY (seq_model)
# ==========================================
# Remember the golden rule: Light travels Left to Right.
# Syntax: sm.add_surface([Radius, Thickness_to_next_surface, Material, Catalog])

# Surface 0 is always the Object. We just set the distance to the first lens (50mm).
sm.gaps[0].thi = 50.0

# Surface 1: The Front of the Lens
# 40mm Convex Radius, 10mm thick glass, N-BK7 glass from the Schott catalog.
sm.add_surface([40.0, 10.0, "N-BK7", "Schott"])

# SET THE STOP: Tell the software this front surface is the limiting bottleneck.
sm.set_stop()

# Surface 2: The Back of the Lens
# -40mm Convex Radius (Negative means it bulges to the right).
# After the glass, light travels 147.2mm through air to hit the detector.
sm.add_surface([-40.0, 147.2])

# ==========================================
# 5. CRUNCH THE MATH & VISUALIZE
# ==========================================

# Calculate all the ray paths and paraxial properties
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
