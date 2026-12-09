"""STL/OBJ mesh inspection helpers."""

from __future__ import annotations

from collections import Counter
from io import BytesIO
from pathlib import Path
from typing import Any

import numpy as np
import trimesh


def _edge_diagnostics(mesh: trimesh.Trimesh) -> tuple[int, int]:
    """Return (boundary edge count, non-manifold edge count)."""
    if len(mesh.faces) == 0:
        return 0, 0
    edges = np.sort(mesh.edges, axis=1)
    _, counts = np.unique(edges, axis=0, return_counts=True)
    return int(np.count_nonzero(counts == 1)), int(np.count_nonzero(counts > 2))


def inspect_mesh(file_bytes: bytes, filename: str) -> dict[str, Any]:
    """Load and inspect an STL or OBJ mesh from bytes.

    Measurements retain the source model's coordinate units. STL/OBJ do not
    provide a dependable, universal physical-unit declaration.
    """
    extension = Path(filename).suffix.lower().lstrip(".")
    if extension not in {"stl", "obj"}:
        raise ValueError("Unsupported file type. Please upload an STL or OBJ file.")
    if not file_bytes:
        raise ValueError("The uploaded mesh file is empty.")

    try:
        loaded = trimesh.load(
            file_obj=BytesIO(file_bytes),
            file_type=extension,
            force="mesh",
            process=False,
        )
    except Exception as exc:
        raise ValueError(f"Could not read mesh: {exc}") from exc

    if not isinstance(loaded, trimesh.Trimesh):
        raise ValueError("The file did not contain a readable triangular mesh.")
    mesh = loaded
    if len(mesh.vertices) == 0 or len(mesh.faces) == 0:
        raise ValueError("The mesh contains no vertices or faces.")

    bounds = np.asarray(mesh.bounds, dtype=float)
    dimensions = bounds[1] - bounds[0]
    boundary_edges, non_manifold_edges = _edge_diagnostics(mesh)

    # Duplicate faces are counted independent of vertex winding.
    canonical_faces = np.sort(np.asarray(mesh.faces), axis=1)
    unique_faces = np.unique(canonical_faces, axis=0)
    duplicate_faces = int(len(mesh.faces) - len(unique_faces))

    face_areas = np.asarray(mesh.area_faces, dtype=float)
    degenerate_faces = int(np.count_nonzero(face_areas <= 1e-12))
    try:
        components = len(mesh.split(only_watertight=False))
    except Exception:
        components = None

    watertight = bool(mesh.is_watertight)
    winding_consistent = bool(mesh.is_winding_consistent)
    volume = float(mesh.volume) if watertight and winding_consistent else None

    return {
        "filename": Path(filename).name,
        "vertices": int(len(mesh.vertices)),
        "faces": int(len(mesh.faces)),
        "surface_area": float(mesh.area),
        "bounding_box_x": float(dimensions[0]),
        "bounding_box_y": float(dimensions[1]),
        "bounding_box_z": float(dimensions[2]),
        "watertight": watertight,
        "winding_consistent": winding_consistent,
        "volume": volume,
        "connected_components": components,
        "boundary_edges": boundary_edges,
        "non_manifold_edges": non_manifold_edges,
        "degenerate_faces": degenerate_faces,
        "duplicate_faces": duplicate_faces,
        "units_note": "Measurements use source model coordinate units; STL/OBJ units are not reliably inferable.",
    }
