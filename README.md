# BioMesh Toolkit

An open-source Python toolkit for biomedical 3D engineering workflows. The first release focuses on inspecting STL/OBJ meshes, checking common mesh-quality issues, and calculating porosity from measured volumes.

> **Scope:** Engineering and research utility only. This software is not a medical device and is not intended for diagnosis, treatment planning, or clinical decision-making.

## Features

- **Mesh inspection:** vertex/face counts, surface area, bounding-box dimensions, watertightness, winding consistency, volume when the mesh supports a valid volume calculation.
- **Mesh quality checks:** connected components, boundary edges, non-manifold edges, degenerate faces, and duplicate faces.
- **Porosity calculator:** calculates apparent porosity from solid volume and envelope volume, with input validation.
- **Streamlit interface:** upload STL/OBJ files, inspect results, and export a CSV summary.

## Quick start

Python 3.10 or newer is recommended.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

## Porosity definition

For a specimen whose envelope volume and solid-material volume are known:

`Porosity (%) = (1 - solid_volume / envelope_volume) × 100`

Both inputs must use the same volume units. The calculator does not infer the envelope volume from a mesh: users must provide a defensible envelope volume for the specimen and method being used. This distinction matters for open-cell lattices, irregular boundaries, and partially enclosed structures.

## Mesh measurement notes

- STL files do not reliably store physical units. Measurements are reported in the model's coordinate units; surface area and volume are therefore in the corresponding squared/cubed units.
- OBJ files also depend on the source application's unit convention.
- Volume is reported only when the mesh is watertight and has consistent winding. A mathematically returned volume is not automatically proof that a mesh is physically meaningful.
- Mesh repair and automatic hole filling are intentionally not performed in this initial release.

## Project layout

```text
BioMesh-Toolkit/
├── app.py
├── biomesh/
│   ├── __init__.py
│   ├── mesh_inspector.py
│   └── porosity.py
├── tests/
│   ├── test_mesh_inspector.py
│   └── test_porosity.py
├── requirements.txt
└── pyproject.toml
```

## Run tests

```bash
pip install -e ".[dev]"
pytest
```

## Roadmap

- [ ] Add unit-aware measurement settings and explicit scale conversion.
- [ ] Add more detailed self-intersection and topology diagnostics.
- [ ] Add lattice-specific analysis workflows (including gyroid and Voronoi structures).
- [ ] Add reproducible HTML/PDF engineering reports.
- [ ] Expand the test corpus with representative biomedical meshes.

## Contributing

Issues and pull requests are welcome. Please include a small reproducible mesh or a generated test case when reporting geometry-related bugs. Do not upload patient-identifiable data or clinical imaging to public issues.

## License

MIT. See [LICENSE](LICENSE).
