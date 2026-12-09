import trimesh

from biomesh.mesh_inspector import inspect_mesh


def test_inspect_watertight_box():
    box = trimesh.creation.box(extents=[10, 20, 30])
    data = inspect_mesh(box.export(file_type="stl"), "box.stl")
    assert data["vertices"] > 0
    assert data["faces"] == 12
    assert data["watertight"] is True
    assert data["winding_consistent"] is True
    assert data["volume"] == 6000
    assert data["bounding_box_x"] == 10
    assert data["bounding_box_y"] == 20
    assert data["bounding_box_z"] == 30


def test_reject_unsupported_extension():
    try:
        inspect_mesh(b"not a mesh", "scan.ply")
    except ValueError as exc:
        assert "Unsupported file type" in str(exc)
    else:
        raise AssertionError("Expected unsupported file type to fail")
