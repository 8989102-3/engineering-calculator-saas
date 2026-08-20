
"""
Pipe System Total Head Loss

Major loss:

    h_f = f (L/D) v²/(2g)

Minor losses:

    h_m = ΣK v²/(2g)

Total:

    h_L =
        [f(L/D) + ΣK] v²/(2g)

Pressure loss:

    ΔP = rho g h_L
"""


from backend.core.calculator import Calculator
from backend.units import unit_system


class PipeSystemHeadLossCalculator(Calculator):

    id = "pipe-system-head-loss"

    name = "Pipe System Head Loss"

    category = "Fluid Mechanics"

    description = (
        "Calculate total major and minor head loss "
        "through a pipe system."
    )


    GRAVITY = 9.80665


    def calculate(
        self,
        friction_factor,
        pipe_length,
        diameter,
        velocity,
        density,
        minor_loss_coefficients=None,
        pipe_length_unit="m",
        diameter_unit="m",
        velocity_unit="m/s",
        density_unit="kg/m^3",
        head_output_unit="m",
        pressure_output_unit="Pa",
    ):

        # ----------------------------------------------------
        # VALIDATION
        # ----------------------------------------------------

        if friction_factor < 0:

            raise ValueError(
                "friction_factor cannot be negative."
            )


        if pipe_length <= 0:

            raise ValueError(
                "pipe_length must be greater than zero."
            )


        if diameter <= 0:

            raise ValueError(
                "diameter must be greater than zero."
            )


        if velocity < 0:

            raise ValueError(
                "velocity cannot be negative."
            )


        if density <= 0:

            raise ValueError(
                "density must be greater than zero."
            )


        # ----------------------------------------------------
        # DEFAULT MINOR LOSSES
        # ----------------------------------------------------

        if minor_loss_coefficients is None:

            minor_loss_coefficients = []


        # ----------------------------------------------------
        # SI CONVERSION
        # ----------------------------------------------------

        pipe_length_si = unit_system.convert(
            pipe_length,
            "length",
            pipe_length_unit,
            "m",
        )


        diameter_si = unit_system.convert(
            diameter,
            "length",
            diameter_unit,
            "m",
        )


        velocity_si = unit_system.convert(
            velocity,
            "velocity",
            velocity_unit,
            "m/s",
        )


        density_si = unit_system.convert(
            density,
            "density",
            density_unit,
            "kg/m^3",
        )


        # ----------------------------------------------------
        # VELOCITY HEAD
        # ----------------------------------------------------

        velocity_head = (

            velocity_si ** 2
            /
            (
                2
                * self.GRAVITY
            )

        )


        # ----------------------------------------------------
        # MAJOR LOSS
        # ----------------------------------------------------

        major_head_loss = (

            friction_factor
            * (
                pipe_length_si
                / diameter_si
            )
            * velocity_head

        )


        # ----------------------------------------------------
        # MINOR LOSSES
        # ----------------------------------------------------

        minor_results = []

        total_minor_coefficient = 0.0


        for index, coefficient in enumerate(
            minor_loss_coefficients
        ):

            if coefficient < 0:

                raise ValueError(
                    f"Minor loss coefficient "
                    f"{index + 1} cannot be negative."
                )


            head_loss = (
                coefficient
                * velocity_head
            )


            total_minor_coefficient += (
                coefficient
            )


            minor_results.append({

                "component":
                    index + 1,

                "loss_coefficient":
                    coefficient,

                "head_loss":
                    head_loss,

            })


        minor_head_loss = (
            total_minor_coefficient
            * velocity_head
        )


        # ----------------------------------------------------
        # TOTAL HEAD LOSS
        # ----------------------------------------------------

        total_head_loss_si = (

            major_head_loss
            + minor_head_loss

        )


        total_head_loss = unit_system.convert(
            total_head_loss_si,
            "length",
            "m",
            head_output_unit,
        )


        # ----------------------------------------------------
        # PRESSURE LOSS
        # ----------------------------------------------------

        pressure_loss_si = (

            density_si
            * self.GRAVITY
            * total_head_loss_si

        )


        pressure_loss = unit_system.convert(
            pressure_loss_si,
            "pressure",
            "Pa",
            pressure_output_unit,
        )


        # ----------------------------------------------------
        # TOTAL LOSS COEFFICIENT
        # ----------------------------------------------------

        equivalent_loss_coefficient = (

            friction_factor
            * (
                pipe_length_si
                / diameter_si
            )

            +

            total_minor_coefficient

        )


        # ----------------------------------------------------
        # RESULT
        # ----------------------------------------------------

        return {

            "major_head_loss":
                major_head_loss,

            "minor_head_loss":
                minor_head_loss,

            "total_head_loss":
                total_head_loss,

            "total_head_loss_si":
                total_head_loss_si,

            "head_loss_unit":
                head_output_unit,

            "pressure_loss":
                pressure_loss,

            "pressure_loss_si":
                pressure_loss_si,

            "pressure_unit":
                pressure_output_unit,

            "velocity_head":
                velocity_head,

            "total_minor_coefficient":
                total_minor_coefficient,

            "equivalent_loss_coefficient":
                equivalent_loss_coefficient,

            "minor_losses":
                minor_results,

            "formula":
                "h_L = [f(L/D) + ΣK]v²/(2g)",

        }


def calculate_pipe_system_head_loss(
    **kwargs
):

    return (
        PipeSystemHeadLossCalculator()
        .calculate(**kwargs)
    )
