from dataclasses import dataclass
from typing import Tuple, Union

# ==========================================
# 1. THE BUILDING BLOCKS
# ==========================================


@dataclass
class LightSource:
    """Base class for all light sources"""

    wavelength_nm: float
    description: str


@dataclass
class FiberLaser(LightSource):
    """Specific parameters for fiber-coupled lasers"""

    core_diameter_um: float
    na: float
    power_mw: float


@dataclass
class ProjectorEngine(LightSource):
    """Specific parameters for commercial projector teardowns"""

    projector_model: str
    lamp_type: str
    native_f_number: float  # Commercial projectors usually have a fixed f-number


@dataclass
class DMDConfig:
    """Parameters for the DMD chip"""

    resolution: Tuple[int, int]
    pitch_um: float
    tilt_deg: float


@dataclass
class TargetConfig:
    """What you are trying to print on the wafer"""

    target_resolution_um: float
    field_of_view_mm: float


# ==========================================
# 2. THE MAIN SYSTEM CLASS
# ==========================================


@dataclass
class LithoSystem:
    """The master configuration combining Source, DMD, and Target"""

    name: str
    source: LightSource
    dmd: DMDConfig
    target: TargetConfig

    @property
    def required_demagnification(self) -> float:
        """Calculates required lens shrinkage based on DMD and Target."""
        return self.dmd.pitch_um / self.target.target_resolution_um

    @property
    def illumination_angle_deg(self) -> float:
        """The blaze angle for the DMD."""
        return self.dmd.tilt_deg * 2


# ==========================================
# 3. DEFINING YOUR SPECIFIC SYSTEMS
# ==========================================

# System 1: Your Precision Setup (Fiber + TI DLP)
sys_1_dmd = DMDConfig(resolution=(1920, 1080), pitch_um=5.4, tilt_deg=17.0)
sys_1_source = FiberLaser(
    wavelength_nm=405.0,
    description="Edmund 405nm",
    core_diameter_um=200.0,
    na=0.22,
    power_mw=200,
)
sys_1_target = TargetConfig(target_resolution_um=1.0, field_of_view_mm=1.5)

FIBER_LITHO_SYSTEM = LithoSystem(
    name="TI_DLP4710_Fiber_Rig", source=sys_1_source, dmd=sys_1_dmd, target=sys_1_target
)

# System 2: Your DIY NEC Projector Setup
# Note: NEC V300W uses a 1280x800 DMD (usually 0.65" WXGA, 10.8um pitch, 12 deg tilt)
sys_2_dmd = DMDConfig(resolution=(1280, 800), pitch_um=10.8, tilt_deg=12.0)
sys_2_source = ProjectorEngine(
    wavelength_nm=400.0,
    description="NEC V300W UHP Lamp",
    projector_model="NEC V300W",
    lamp_type="225W AC",
    native_f_number=2.4,
)
sys_2_target = TargetConfig(
    target_resolution_um=10.0, field_of_view_mm=10.0
)  # Larger features for DIY

DIY_PROJECTOR_SYSTEM = LithoSystem(
    name="NEC_V300W_DIY_Rig", source=sys_2_source, dmd=sys_2_dmd, target=sys_2_target
)

# ==========================================
# 4. EXPORT REGISTRY
# ==========================================

SYSTEMS = {"fiber_rig": FIBER_LITHO_SYSTEM, "diy_nec": DIY_PROJECTOR_SYSTEM}


@dataclass
class LensConfig:
    name: str
    tube_lens_f_mm: float
    objective_f_mm: float
    objective_na: float


# Preset 1: Nikon Ti-U 5x
NIKON_5X = LensConfig(
    name="Nikon_CFI_5x", tube_lens_f_mm=200.0, objective_f_mm=40.0, objective_na=0.15
)

# Preset 2: Custom 4f Hacker Setup
CUSTOM_4F = LensConfig(
    name="Custom_Thorlabs_4f",
    tube_lens_f_mm=100.0,
    objective_f_mm=20.0,
    objective_na=0.25,
)

# You can now add these to your LithoSystem class
