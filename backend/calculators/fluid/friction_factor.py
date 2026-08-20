
"""
Pipe Friction Factor Calculations

Supports:

1. Laminar flow:
       f = 64 / Re

2. Turbulent flow:
       Colebrook-White equation

       1/sqrt(f) =
           -2 log10(
               epsilon/(3.7D)
               + 2.51/(Re*sqrt(f))
           )

The friction factor returned is the
Darcy friction factor.
"""


import math


class FrictionFactorCalculator:

    def calculate(
        self,
        reynolds_number: float,
        roughness: float = 0.0,
        diameter: float = 1.0,
        max_iterations: int = 100,
        tolerance: float = 1e-10,
    ) -> dict:

        # ----------------------------------------------------
        # VALIDATION
        # ----------------------------------------------------

        if reynolds_number <= 0:

            raise ValueError(
                "reynolds_number must be greater than zero."
            )


        if roughness < 0:

            raise ValueError(
                "roughness cannot be negative."
            )


        if diameter <= 0:

            raise ValueError(
                "diameter must be greater than zero."
            )


        if max_iterations <= 0:

            raise ValueError(
                "max_iterations must be greater than zero."
            )


        if tolerance <= 0:

            raise ValueError(
                "tolerance must be greater than zero."
            )


        # ----------------------------------------------------
        # LAMINAR FLOW
        # ----------------------------------------------------

        if reynolds_number < 2300:

            friction_factor = (
                64.0 / reynolds_number
            )

            return {

                "friction_factor":
                    friction_factor,

                "flow_regime":
                    "Laminar",

                "method":
                    "f = 64 / Re",

                "iterations":
                    0,

                "relative_roughness":
                    roughness / diameter,

            }


        # ----------------------------------------------------
        # TRANSITIONAL FLOW
        # ----------------------------------------------------

        if reynolds_number <= 4000:

            raise ValueError(
                "Friction factor is not uniquely "
                "defined in the transitional regime."
            )


        # ----------------------------------------------------
        # TURBULENT FLOW
        # ----------------------------------------------------

        relative_roughness = (
            roughness / diameter
        )


        # ----------------------------------------------------
        # INITIAL GUESS
        #
        # Swamee-Jain approximation
        # ----------------------------------------------------

        friction_factor = 0.25 / (
            math.log10(
                relative_roughness / 3.7
                + 5.74
                / reynolds_number ** 0.9
            )
            ** 2
        )


        # ----------------------------------------------------
        # COLEBROOK ITERATION
        # ----------------------------------------------------

        iterations = 0


        for iteration in range(
            1,
            max_iterations + 1
        ):

            old_friction_factor = (
                friction_factor
            )


            denominator = (
                relative_roughness / 3.7
                +
                2.51
                /
                (
                    reynolds_number
                    * math.sqrt(
                        old_friction_factor
                    )
                )
            )


            friction_factor = 1.0 / (
                -2.0
                * math.log10(
                    denominator
                )
            ) ** 2


            iterations = iteration


            if abs(
                friction_factor
                - old_friction_factor
            ) < tolerance:

                break


        else:

            raise RuntimeError(
                "Colebrook equation failed "
                "to converge."
            )


        # ----------------------------------------------------
        # RESULT
        # ----------------------------------------------------

        return {

            "friction_factor":
                friction_factor,

            "flow_regime":
                "Turbulent",

            "method":
                "Colebrook-White",

            "iterations":
                iterations,

            "relative_roughness":
                relative_roughness,

        }


def calculate_friction_factor(
    reynolds_number,
    roughness=0.0,
    diameter=1.0,
):

    calculator = FrictionFactorCalculator()

    return calculator.calculate(
        reynolds_number=reynolds_number,
        roughness=roughness,
        diameter=diameter,
    )
