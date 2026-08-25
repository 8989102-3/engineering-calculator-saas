"""
Phase 4 Geometry and Trigonometry calculator adapters.
"""

from backend.calculators.classical_mechanics.registry_adapter import (
    FunctionCalculator,
)

from backend.calculators.mathematics.geometry import (
    sine,
    cosine,
    tangent,
    arcsine,
    arccosine,
    arctangent,
    degrees_to_radians,
    radians_to_degrees,
    hypotenuse,
    pythagorean_missing_side,
    triangle_area_base_height,
    triangle_area_heron,
    triangle_perimeter,
    law_of_cosines_side,
    law_of_cosines_angle,
    law_of_sines_side,
    law_of_sines_angle,
    circle_area,
    circle_circumference,
    circle_diameter,
    circular_sector_area,
    circular_arc_length,
    rectangle_area,
    rectangle_perimeter,
    square_area,
    square_perimeter,
    cube_volume,
    cube_surface_area,
    rectangular_prism_volume,
    rectangular_prism_surface_area,
    sphere_volume,
    sphere_surface_area,
    cylinder_volume,
    cylinder_surface_area,
    cone_volume,
    polar_to_cartesian,
    cartesian_to_polar,
    distance_2d,
    distance_3d,
    angle_between_vectors_2d,
)


CALCULATORS = [

    (
        "mathematics-sine",
        "Sine",
        sine,
    ),

    (
        "mathematics-cosine",
        "Cosine",
        cosine,
    ),

    (
        "mathematics-tangent",
        "Tangent",
        tangent,
    ),

    (
        "mathematics-arcsine",
        "Arcsine",
        arcsine,
    ),

    (
        "mathematics-arccosine",
        "Arccosine",
        arccosine,
    ),

    (
        "mathematics-arctangent",
        "Arctangent",
        arctangent,
    ),

    (
        "mathematics-degrees-to-radians",
        "Degrees To Radians",
        degrees_to_radians,
    ),

    (
        "mathematics-radians-to-degrees",
        "Radians To Degrees",
        radians_to_degrees,
    ),

    (
        "mathematics-hypotenuse",
        "Hypotenuse",
        hypotenuse,
    ),

    (
        "mathematics-pythagorean-missing-side",
        "Pythagorean Missing Side",
        pythagorean_missing_side,
    ),

    (
        "mathematics-triangle-area",
        "Triangle Area",
        triangle_area_base_height,
    ),

    (
        "mathematics-triangle-area-heron",
        "Triangle Area Heron",
        triangle_area_heron,
    ),

    (
        "mathematics-triangle-perimeter",
        "Triangle Perimeter",
        triangle_perimeter,
    ),

    (
        "mathematics-law-of-cosines-side",
        "Law Of Cosines Side",
        law_of_cosines_side,
    ),

    (
        "mathematics-law-of-cosines-angle",
        "Law Of Cosines Angle",
        law_of_cosines_angle,
    ),

    (
        "mathematics-law-of-sines-side",
        "Law Of Sines Side",
        law_of_sines_side,
    ),

    (
        "mathematics-law-of-sines-angle",
        "Law Of Sines Angle",
        law_of_sines_angle,
    ),

    (
        "mathematics-circle-area",
        "Circle Area",
        circle_area,
    ),

    (
        "mathematics-circle-circumference",
        "Circle Circumference",
        circle_circumference,
    ),

    (
        "mathematics-circle-diameter",
        "Circle Diameter",
        circle_diameter,
    ),

    (
        "mathematics-sector-area",
        "Circular Sector Area",
        circular_sector_area,
    ),

    (
        "mathematics-arc-length",
        "Circular Arc Length",
        circular_arc_length,
    ),

    (
        "mathematics-rectangle-area",
        "Rectangle Area",
        rectangle_area,
    ),

    (
        "mathematics-rectangle-perimeter",
        "Rectangle Perimeter",
        rectangle_perimeter,
    ),

    (
        "mathematics-square-area",
        "Square Area",
        square_area,
    ),

    (
        "mathematics-square-perimeter",
        "Square Perimeter",
        square_perimeter,
    ),

    (
        "mathematics-cube-volume",
        "Cube Volume",
        cube_volume,
    ),

    (
        "mathematics-cube-surface-area",
        "Cube Surface Area",
        cube_surface_area,
    ),

    (
        "mathematics-rectangular-prism-volume",
        "Rectangular Prism Volume",
        rectangular_prism_volume,
    ),

    (
        "mathematics-rectangular-prism-surface-area",
        "Rectangular Prism Surface Area",
        rectangular_prism_surface_area,
    ),

    (
        "mathematics-sphere-volume",
        "Sphere Volume",
        sphere_volume,
    ),

    (
        "mathematics-sphere-surface-area",
        "Sphere Surface Area",
        sphere_surface_area,
    ),

    (
        "mathematics-cylinder-volume",
        "Cylinder Volume",
        cylinder_volume,
    ),

    (
        "mathematics-cylinder-surface-area",
        "Cylinder Surface Area",
        cylinder_surface_area,
    ),

    (
        "mathematics-cone-volume",
        "Cone Volume",
        cone_volume,
    ),

    (
        "mathematics-polar-to-cartesian",
        "Polar To Cartesian",
        polar_to_cartesian,
    ),

    (
        "mathematics-cartesian-to-polar",
        "Cartesian To Polar",
        cartesian_to_polar,
    ),

    (
        "mathematics-distance-2d",
        "2D Distance",
        distance_2d,
    ),

    (
        "mathematics-distance-3d",
        "3D Distance",
        distance_3d,
    ),

    (
        "mathematics-angle-between-vectors-2d",
        "Angle Between 2D Vectors",
        angle_between_vectors_2d,
    ),
]


def register_geometry_calculators(
    registry,
):

    registered = []

    for (
        calculator_id,
        name,
        function,
    ) in CALCULATORS:

        calculator = FunctionCalculator(
            calculator_id,
            name,
            "Mathematics",
            (
                "Mathematics — Geometry & "
                "Trigonometry: "
                + name
                + "."
            ),
            function,
        )

        if calculator_id in registry._calculators:

            registry._calculators[
                calculator_id
            ] = calculator

        else:

            registry.register(
                calculator
            )

        registered.append(
            calculator_id
        )

    return registered
