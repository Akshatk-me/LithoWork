# main_setup.py
from src.bridge import export_to_rayoptics
from src.models import OpticalRail

# 1. Build your custom 3D-printed setup conceptually
my_setup = OpticalRail("My_3D_Printed_Rig")

# We string together our elements left-to-right:
(
    my_setup
    # Start at the DMD, travel through your 3D printed tube
    .add_space(dist_mm=100.0, name="3D Printed Tube Air Gap")
    # Hit the first lens (Tube Lens)
    .add_lens(focal_length=200.0, thickness=5.0, dia=25.0, name="Tube Lens")
    # Travel through the empty space inside the microscope
    .add_space(dist_mm=150.0, name="Microscope Body Space")
    # Hit the Objective Lens
    .add_lens(focal_length=40.0, thickness=10.0, dia=15.0, name="5x Objective")
    # Travel from the tip of the objective to the silicon wafer
    .add_space(dist_mm=40.0, name="Working Distance to Wafer")
)

# 2. Hand it to the translator
opm = export_to_rayoptics(my_setup)

# 3. Save the actual file to your hard drive
filename = "my_first_design.roa"
opm.save_model(filename)

print(f"Success! I have translated your logic and saved '{filename}'.")
print(
    "Now, open your terminal, type 'rayoptics' to launch the app, and open this file!"
)
