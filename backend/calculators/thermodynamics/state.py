
"""
Thermodynamic state utilities.

A thermodynamic state is represented by:

    pressure
    volume
    temperature

All values are converted to SI before calculations.
"""


class ThermodynamicState:

    def __init__(
        self,
        pressure,
        volume,
        temperature,
    ):

        if pressure <= 0:

            raise ValueError(
                "pressure must be greater than zero."
            )


        if volume <= 0:

            raise ValueError(
                "volume must be greater than zero."
            )


        if temperature <= 0:

            raise ValueError(
                "temperature must be greater than zero Kelvin."
            )


        self.pressure = pressure
        self.volume = volume
        self.temperature = temperature


    def as_dict(self):

        return {

            "pressure":
                self.pressure,

            "volume":
                self.volume,

            "temperature":
                self.temperature,

        }
