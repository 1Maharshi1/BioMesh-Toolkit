"""Porosity calculations with explicit volume assumptions."""

from dataclasses import dataclass
import math


@dataclass(frozen=True)
class PorosityResult:
    solid_volume: float
    envelope_volume: float
    void_volume: float
    porosity_percent: float


def calculate_porosity(solid_volume: float, envelope_volume: float) -> PorosityResult:
    """Calculate apparent porosity from solid and envelope volumes.

    Both values must be positive and expressed in the same cubic unit.
    The calculation assumes the solid volume does not exceed the envelope.
    """
    try:
        solid = float(solid_volume)
        envelope = float(envelope_volume)
    except (TypeError, ValueError) as exc:
        raise ValueError("Volumes must be numeric.") from exc

    if not math.isfinite(solid) or not math.isfinite(envelope):
        raise ValueError("Volumes must be finite numbers.")
    if solid <= 0 or envelope <= 0:
        raise ValueError("Both volumes must be greater than zero.")
    tolerance = max(envelope, 1.0) * 1e-9
    if solid - envelope > tolerance:
        raise ValueError("Solid volume cannot exceed envelope volume.")

    solid = min(solid, envelope)
    void = max(0.0, envelope - solid)
    porosity = (void / envelope) * 100.0
    return PorosityResult(
        solid_volume=solid,
        envelope_volume=envelope,
        void_volume=void,
        porosity_percent=porosity,
    )
