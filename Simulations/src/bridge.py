# src/bridge.py
from rayoptics.optical.opticalmodel import OpticalModel


def export_to_rayoptics(rail):
    opm = OpticalModel()
    sm = opm.seq_model
    osp = opm.optical_spec

    # ==========================================
    # 1. THE PHYSICS CONSTRAINTS
    # ==========================================
    osp.spectral_region.central_wvl = 405.0

    # Pupil: Tell the software how wide the incoming light beam is (e.g., 10mm diameter)
    osp.pupil.key = ["object", "pupil"]
    osp.pupil.value = 10.0

    # Field of View: Tell the software how big the DMD is.
    # (The NEC DMD is ~13.8mm wide, so the half-height from center is 6.9mm)
    osp.field_of_view.key = ["object", "height"]
    osp.field_of_view.flds = [0.0, 6.9]

    # ==========================================
    # 2. BUILD THE SURFACES
    # ==========================================
    for i, seg in enumerate(rail.segments):
        sm.add_surface([seg.curvature, seg.thickness, seg.material])
        sm.ifcs[i].max_aperture = seg.aperture / 2.0

    # Add the "Wafer" (Image Plane)
    # The last thickness in your setup gets us TO the wafer,
    # but we need a final 0-thickness boundary to represent the wafer itself.
    sm.add_surface([0.0, 0.0, "air"])

    # ==========================================
    # 3. DEFINE THE APERTURE STOP
    # ==========================================
    # We tell the software that Surface 1 (the first lens) is the bottleneck.
    # This prevents the ZeroDivisionError because Surface 1 is 100mm away from the Object!
    sm.stop_surface = 1

    opm.update_model()
    return opm
