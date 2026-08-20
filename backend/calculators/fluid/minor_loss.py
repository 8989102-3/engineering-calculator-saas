
"""
Minor Loss Calculator

For fittings and components:

    h_m = K v^2 / (2g)

where:

    K = dimensionless loss coefficient
    v = mean fluid velocity [m/s]
    g = gravitational acceleration [m/s²]
"""


class MinorLossCalculator:

    GRAVITY = 9.80665


    @classmethod
    def calculate(
        cls,
        loss_coefficient,
        velocity,
    ):

        if loss_coefficient < 0:

            raise ValueError(
                "loss_coefficient cannot be negative."
            )


        if velocity < 0:

            raise ValueError(
                "velocity cannot be negative."
            )


        head_loss = (

            loss_coefficient
            * velocity ** 2
            / (
                2
                * cls.GRAVITY
            )

        )


        return {

            "head_loss":
                head_loss,

            "loss_coefficient":
                loss_coefficient,

            "velocity":
                velocity,

            "formula":
                "h_m = K v²/(2g)",

        }


def calculate_minor_loss(
    loss_coefficient,
    velocity,
):

    return MinorLossCalculator.calculate(
        loss_coefficient,
        velocity,
    )
