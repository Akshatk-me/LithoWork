from dataclasses import dataclass, field
from typing import List

import numpy as np


@dataclass
class OpticSegment:
    name: str
    thickness: float  # Distance to the next surface (mm)
    curvature: float = 0.0  # 1/Radius (0 for flat/air)
    aperture: float = 25.4  # Diameter (mm)
    material: str = "air"  # 'air' or glass name like 'BK7', 'FusedSilica'


class OpticalRail:
    def __init__(self, name: str):
        self.name = name
        self.segments: List[OpticSegment] = []

    def add_space(self, dist_mm: float, name="Air Gap"):
        self.segments.append(OpticSegment(name, thickness=dist_mm))
        return self

    def add_lens(self, focal_length: float, thickness: float, dia: float, name: str):
        """Simplified Thin Lens for initial layout"""
        # In Ray-Optics, we define two surfaces for a lens,
        # but for 'tinkering', we start with a paraxial lens.
        self.segments.append(
            OpticSegment(f"{name}_Front", thickness=thickness, aperture=dia)
        )
        return self

    def add_dmd(self, pitch: float, res: tuple, tilt: float):
        self.dmd_params = {"pitch": pitch, "res": res, "tilt": tilt}
        return self
