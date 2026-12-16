# %%
from cadbuildr.foundation import (
    Circle,
    EdgeFinder,
    Extrusion,
    Part,
    Point,
    RadiusRangeRule,
    Sketch,
    make_anchor,
    show,
)

# A 0.5 mm lead-in at both ends of the screw hole, so the screw finds it.
BORE_LEAD_IN = 0.5


class Spacer(Part):
    """A cylindrical spacer with a centre hole.

    Anchor ``top`` sits on the top face, on the axis: the face that meets the
    plate.
    """

    def __init__(self, radius=5, height=20, hole_radius=3):
        """
        Args:
            radius (float): Outer radius of the spacer.
            height (float): Height of the spacer.
            hole_radius (float): Radius of the center hole.
        """
        super().__init__()
        self.radius = radius
        self.height = height
        self.hole_radius = hole_radius
        self._create_spacer()
        self.add_anchor(make_anchor("top", (0, 0, height)))
        self.paint("grey")

    def _create_spacer(self):
        """Create the spacer with its center hole."""
        self._create_outer_cylinder()
        self._create_center_hole()
        self._chamfer_bore()

    def _create_outer_cylinder(self):
        """Create the main cylinder of the spacer."""
        s = Sketch(self.xy())
        center_point = Point(s, 0, 0)
        circle = Circle(center_point, self.radius)
        extrusion = Extrusion(circle, self.height)
        self.add_operation(extrusion)

    def _create_center_hole(self):
        """Create the center hole in the spacer."""
        s = Sketch(self.xy())
        center_point = Point(s, 0, 0)
        circle = Circle(center_point, self.hole_radius)
        extrusion = Extrusion(circle, self.height, cut=True)
        self.add_operation(extrusion)

    def _chamfer_bore(self):
        """Lead-in chamfers on the two circular edges of the screw hole only."""
        r = self.hole_radius
        bore_edges = EdgeFinder(rule=RadiusRangeRule(min=r - 0.01, max=r + 0.01))
        self.chamfer_edges(BORE_LEAD_IN, edges=bore_edges)


if __name__ == "__main__":
    spacer = Spacer()
    show(spacer)

# %%
