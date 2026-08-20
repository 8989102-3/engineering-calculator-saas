
"""
Composite Wall Heat Transfer

For multiple plane-wall layers in series:

    R_total = sum(L_i / (k_i A))

and:

    Q_dot = (T_hot - T_cold) / R_total

All layers use the same heat-transfer area.
"""


from backend.core.calculator import Calculator
from backend.units import unit_system


class CompositeWallCalculator(Calculator):

    id = "composite-wall"

    name = "Composite Wall"

    category = "Heat Transfer"

    description = (
        "Calculate heat transfer through multiple "
        "plane-wall layers in series."
    )


    def calculate(
        self,
        layers,
        area,
        temperature_hot,
        temperature_cold,
        area_unit="m^2",
        temperature_unit="C",
        thickness_unit="m",
        heat_rate_output_unit="W",
    ):

        # ----------------------------------------------------
        # VALIDATION
        # ----------------------------------------------------

        if not layers:

            raise ValueError(
                "At least one wall layer is required."
            )


        if area <= 0:

            raise ValueError(
                "area must be greater than zero."
            )


        if temperature_hot <= temperature_cold:

            raise ValueError(
                "temperature_hot must be greater "
                "than temperature_cold."
            )


        # ----------------------------------------------------
        # AREA
        # ----------------------------------------------------

        area_si = unit_system.convert(
            area,
            "area",
            area_unit,
            "m^2",
        )


        # ----------------------------------------------------
        # THERMAL RESISTANCES
        # ----------------------------------------------------

        layer_results = []

        total_resistance = 0.0


        for index, layer in enumerate(layers):

            if "thickness" not in layer:

                raise ValueError(
                    f"Layer {index + 1} is missing "
                    "'thickness'."
                )


            if "thermal_conductivity" not in layer:

                raise ValueError(
                    f"Layer {index + 1} is missing "
                    "'thermal_conductivity'."
                )


            thickness = (
                layer["thickness"]
            )


            conductivity = (
                layer["thermal_conductivity"]
            )


            if thickness <= 0:

                raise ValueError(
                    f"Layer {index + 1} thickness "
                    "must be greater than zero."
                )


            if conductivity <= 0:

                raise ValueError(
                    f"Layer {index + 1} thermal "
                    "conductivity must be greater "
                    "than zero."
                )


            thickness_si = unit_system.convert(
                thickness,
                "length",
                thickness_unit,
                "m",
            )


            resistance = (
                thickness_si
                / (
                    conductivity
                    * area_si
                )
            )


            total_resistance += resistance


            layer_results.append({

                "layer":
                    index + 1,

                "thickness":
                    thickness,

                "thickness_si":
                    thickness_si,

                "thermal_conductivity":
                    conductivity,

                "thermal_resistance":
                    resistance,

            })


        # ----------------------------------------------------
        # TEMPERATURE DIFFERENCE
        # ----------------------------------------------------

        delta_temperature = (
            temperature_hot
            - temperature_cold
        )


        # ----------------------------------------------------
        # HEAT TRANSFER
        # ----------------------------------------------------

        heat_rate_si = (
            delta_temperature
            / total_resistance
        )


        heat_rate = unit_system.convert(
            heat_rate_si,
            "power",
            "W",
            heat_rate_output_unit,
        )


        # ----------------------------------------------------
        # INTERFACE TEMPERATURES
        #
        # Heat flows from hot to cold.
        #
        # Temperature drop across each layer:
        #
        # ΔT_i = Q * R_i
        # ----------------------------------------------------

        interface_temperatures = []

        current_temperature = (
            temperature_hot
        )


        for layer in layer_results:

            temperature_drop = (
                heat_rate_si
                * layer["thermal_resistance"]
            )


            current_temperature -= (
                temperature_drop
            )


            interface_temperatures.append(
                current_temperature
            )


        # ----------------------------------------------------
        # RESULT
        # ----------------------------------------------------

        return {

            "heat_rate":
                heat_rate,

            "heat_rate_unit":
                heat_rate_output_unit,

            "heat_rate_si":
                heat_rate_si,

            "total_resistance":
                total_resistance,

            "resistance_unit":
                "K/W",

            "temperature_difference":
                delta_temperature,

            "layers":
                layer_results,

            "interface_temperatures":
                interface_temperatures,

            "formula":
                "R_total = Σ(L_i/(k_i A)); "
                "Q̇ = ΔT/R_total",

        }


def calculate_composite_wall(**kwargs):

    return CompositeWallCalculator().calculate(
        **kwargs
    )
