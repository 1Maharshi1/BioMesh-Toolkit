"""BioMesh Toolkit: engineering utilities for 3D mesh analysis."""

from .mesh_inspector import inspect_mesh
from .porosity import calculate_porosity

__all__ = ["inspect_mesh", "calculate_porosity"]
__version__ = "0.1.0"
