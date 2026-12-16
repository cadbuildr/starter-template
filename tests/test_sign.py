"""The sign builds, and each spacer is joined to a mounting hole by an anchor."""
from starter.cadbuildr_plate_part import CadbuildrPlate
from starter.office_sign_assy import CadbuildrSign


def test_plate_has_an_anchor_per_hole():
    plate = CadbuildrPlate()
    names = {a.name.value for a in plate.anchors}
    assert names == {f"mount_{i}" for i in range(len(plate.mount_points()))}


def test_sign_joins_one_spacer_per_hole():
    sign = CadbuildrSign()
    assert len(sign.joints) == 3
    assert len(sign.components) == 4  # plate + 3 spacers
