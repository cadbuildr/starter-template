# %%
import math
from pathlib import Path
from cadbuildr.foundation import (
    AndFinderRule,
    Circle,
    EdgeFinder,
    Extrusion,
    InPlaneFinderRule,
    Part,
    Point,
    RadiusRangeRule,
    SVGShape,
    Sketch,
    make_anchor,
    show,
)


THICKNESS = 2.0
# The front rim is the edge people see and touch: break it with a small chamfer.
# The back rim sits against the wall and stays sharp.
FRONT_EDGE_CHAMFER = 0.6
MOUNT_ANGLES_DEG = (0, 120, 240)


class CadbuildrPlate(Part):
    """A round sign plate with the CADbuildr logo and name cut through it.

    It has three mounting holes on a bolt circle, and an anchor under each
    one (``mount_0``, ``mount_1``, ``mount_2``, Z pointing down, out of the
    back face) for a spacer to attach to.
    """

    def __init__(self, plate_radius=150, hole_radius=130, spacer_hole_radius=3):
        """
        Args:
            plate_radius (float): Radius of the plate.
            hole_radius (float): Radius of the bolt circle the mounting holes sit on.
            spacer_hole_radius (float): Radius of the mounting holes.
        """
        super().__init__()
        self.plate_radius = plate_radius
        self.hole_radius = hole_radius
        self.spacer_hole_radius = spacer_hole_radius

        # Load SVG files
        with open(Path(__file__).parent / "cadbuildr_logo.svg", "r") as file:
            self.logo_svg = file.read()

        self.text_svg = """
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 50">
          <text x="0" y="40" font-family="poppins" font-size="40">CADbuildr</text>
        </svg>
        """

        self._create_plate()

    def _create_plate(self):
        """Create the plate with all its features."""
        self._create_base_plate()
        self._create_logo_cutout()
        self._create_text_cutout()
        self._create_mounting_holes()
        self._chamfer_front_rim()
        self._add_mount_anchors()

    def _create_base_plate(self):
        """Create the main circular plate."""
        s = Sketch(self.xy())
        center_point = Point(s, 0, 0)
        circle = Circle(center_point, self.plate_radius)
        extrusion = Extrusion(circle, THICKNESS)
        self.add_operation(extrusion)

    def _create_logo_cutout(self):
        """Create the logo cutout in the plate."""
        s = Sketch(self.xy())
        logo_shape = SVGShape(
            s, self.logo_svg, xshift=0, yshift=-27, angle=0, scale=0.5
        )
        logo_extrusion = Extrusion(logo_shape, THICKNESS, cut=True)
        self.add_operation(logo_extrusion)

    def _create_text_cutout(self):
        """Create the text cutout in the plate."""
        s = Sketch(self.xy())
        text_shape = SVGShape(s, self.text_svg, xshift=0, yshift=80, angle=0, scale=1.0)
        text_extrusion = Extrusion(text_shape, THICKNESS, cut=True)
        self.add_operation(text_extrusion)

    def _create_mounting_holes(self):
        """Create the mounting holes in the plate."""
        s = Sketch(self.xy())
        for x, y in self.mount_points():
            hole_circle = Circle(Point(s, x, y), self.spacer_hole_radius)
            self.add_operation(Extrusion(hole_circle, THICKNESS, cut=True))

    def _chamfer_front_rim(self):
        """Chamfer the outer circle of the front face, and no other edge."""
        r = self.plate_radius
        front_rim = EdgeFinder(
            rule=AndFinderRule(
                rules=[
                    RadiusRangeRule(min=r - 0.01, max=r + 0.01),
                    InPlaneFinderRule(plane=self.xy().get_parallel_plane(THICKNESS)),
                ]
            )
        )
        self.chamfer_edges(FRONT_EDGE_CHAMFER, edges=front_rim)

    def mount_points(self):
        """(x, y) of each mounting hole, in the order of the ``mount_<i>`` anchors."""
        return [
            (self.hole_radius * math.cos(math.radians(a)), self.hole_radius * math.sin(math.radians(a)))
            for a in MOUNT_ANGLES_DEG
        ]

    def _add_mount_anchors(self):
        """One anchor under each hole, on the back face, Z out of the plate."""
        for i, (x, y) in enumerate(self.mount_points()):
            self.add_anchor(make_anchor(f"mount_{i}", (x, y, 0), z_down=True))


if __name__ == "__main__":
    show(CadbuildrPlate())

# %%
