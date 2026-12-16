# %%
from cadbuildr.foundation import Assembly, RigidJoint, show

from starter.cadbuildr_plate_part import CadbuildrPlate
from starter.spacer_part import Spacer


class CadbuildrSign(Assembly):
    """An office sign: the CADbuildr plate on three wall spacers.

    Each spacer's ``top`` anchor is joined to one of the plate's ``mount_<i>``
    anchors, so moving a hole on the plate moves its spacer with it.
    """

    def __init__(self, spacer_radius=5, spacer_height=20, spacer_hole_radius=3):
        """
        Args:
            spacer_radius (float): Outer radius of each spacer.
            spacer_height (float): Height of each spacer (the gap to the wall).
            spacer_hole_radius (float): Radius of the screw hole through plate and spacers.
        """
        super().__init__()
        self.plate = CadbuildrPlate(spacer_hole_radius=spacer_hole_radius)
        self.add_component(self.plate)

        for i in range(len(self.plate.mount_points())):
            spacer = Spacer(radius=spacer_radius, height=spacer_height, hole_radius=spacer_hole_radius)
            self.add_joint(
                RigidJoint(
                    parent_anchor=self.plate.anchor(f"mount_{i}"),
                    child_anchor=spacer.anchor("top"),
                    flip=True,
                )
            )


if __name__ == "__main__":
    show(CadbuildrSign())

# %%
