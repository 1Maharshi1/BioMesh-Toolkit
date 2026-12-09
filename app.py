"""Streamlit front end for BioMesh Toolkit."""

import csv
from io import StringIO

import streamlit as st

from biomesh.mesh_inspector import inspect_mesh
from biomesh.porosity import calculate_porosity

st.set_page_config(page_title="BioMesh Toolkit", page_icon="🧬", layout="wide")
st.title("🧬 BioMesh Toolkit")
st.caption("Open-source mesh inspection and porosity utilities for biomedical 3D engineering.")
st.warning(
    "Engineering/research utility only — not a medical device and not intended "
    "for diagnosis, treatment planning, or clinical decision-making."
)

mesh_tab, porosity_tab = st.tabs(["Mesh Inspector", "Porosity Calculator"])

with mesh_tab:
    st.subheader("Inspect an STL or OBJ mesh")
    uploaded = st.file_uploader("Upload mesh", type=["stl", "obj"])
    if uploaded is not None:
        try:
            result = inspect_mesh(uploaded.getvalue(), uploaded.name)
            st.success(f"Successfully inspected {result['filename']}")
            c1, c2, c3, c4 = st.columns(4)
            c1.metric("Vertices", f"{result['vertices']:,}")
            c2.metric("Faces", f"{result['faces']:,}")
            c3.metric("Surface area", f"{result['surface_area']:.4g}")
            c4.metric("Volume", "Unavailable" if result["volume"] is None else f"{result['volume']:.4g}")

            st.markdown("#### Geometry")
            st.write({
                "Bounding box X": result["bounding_box_x"],
                "Bounding box Y": result["bounding_box_y"],
                "Bounding box Z": result["bounding_box_z"],
                "Connected components": result["connected_components"],
                "Watertight": result["watertight"],
                "Winding consistent": result["winding_consistent"],
            })
            st.markdown("#### Mesh quality diagnostics")
            st.write({
                "Boundary edges": result["boundary_edges"],
                "Non-manifold edges": result["non_manifold_edges"],
                "Degenerate faces": result["degenerate_faces"],
                "Duplicate faces": result["duplicate_faces"],
            })
            st.caption(result["units_note"])

            output = StringIO()
            writer = csv.DictWriter(output, fieldnames=list(result.keys()))
            writer.writeheader()
            writer.writerow(result)
            st.download_button(
                "Download inspection report (CSV)",
                data=output.getvalue(),
                file_name="biomesh_mesh_report.csv",
                mime="text/csv",
            )
        except ValueError as exc:
            st.error(str(exc))
        except Exception as exc:  # Keep unexpected parser errors visible but contained.
            st.error(f"Inspection failed: {exc}")

with porosity_tab:
    st.subheader("Calculate apparent porosity")
    st.write("Enter volumes in the same cubic unit (for example, both in mm³ or both in cm³).")
    left, right = st.columns(2)
    with left:
        solid = st.number_input("Solid-material volume", min_value=0.0, value=0.0, format="%.6f")
    with right:
        envelope = st.number_input("Specimen envelope volume", min_value=0.0, value=0.0, format="%.6f")

    if st.button("Calculate porosity", type="primary"):
        try:
            result = calculate_porosity(solid, envelope)
            a, b, c = st.columns(3)
            a.metric("Porosity", f"{result.porosity_percent:.3f}%")
            b.metric("Void volume", f"{result.void_volume:.6g}")
            c.metric("Solid fraction", f"{100-result.porosity_percent:.3f}%")
            st.caption("This is an apparent porosity estimate based on the supplied envelope and solid volumes.")
        except ValueError as exc:
            st.error(str(exc))
