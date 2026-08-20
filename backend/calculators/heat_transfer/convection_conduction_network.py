
"""
Convection-Conduction Thermal Resistance Network

Physical system:

    Fluid 1
       |
       | convection
       ↓
    Surface 1
       |
       | conduction
       ↓
    Surface 2
       |
       | convection
       ↓
    Fluid 2


Total resistance:

    R_total =
        1/(h1 A)
        + Σ[L_i/(k_i A)]
        + 1/(h2 A)


Heat-transfer rate:

    Q_dot = (T_inf1 - T_inf2) / R_total
"""


from backend.core.calculator import Calculator
from backend.units import unit_system

from backend.calculators.heat_transfer.convection_resistance import (
    calculate_convection_resistance,
)


class ConvectionConductionNetworkCalculator(Calculator):

    id = "convection-conduction-network"

    name = "Convection-Conduction Network"

    category = "Heat Transfer"

    description = (
        "Calculate heat transfer through a system "
        "containing convection on both sides and "
        "multiple conduction layers."
    )


    def calculate(
        self,
        h_hot,
        h_cold,
        area,
        temperature_hot_fluid,
        temperature_cold_fluid,
        layers,
        area_unit="m^2",
        thickness_unit="m",
        heat_rate_output_unit="W",
    ):

        # ----------------------------------------------------
        # VALIDATION
        # ----------------------------------------------------

        if h_hot <= 0:

            raise ValueError(
                "h_hot must be greater than zero."
            )


        if h_cold <= 0:

            raise ValueError(
                "h_cold must be greater than zero."
            )


        if area <= 0:

            raise ValueError(
                "area must be greater than zero."
            )


        if temperature_hot_fluid <= temperature_cold_fluid:

            raise ValueError(
                "temperature_hot_fluid must be greater "
                "than temperature_cold_fluid."
            )


        if not layers:

            raise ValueError(
                "At least one conduction layer is required."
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
        # CONVECTION RESISTANCES
        # ----------------------------------------------------

        hot_convection_resistance = (
            calculate_convection_resistance(
                h_hot,
                area_si,
            )
        )


        cold_convection_resistance = (
            calculate_convection_resistance(
                h_cold,
                area_si,
            )
        )


        # ----------------------------------------------------
        # CONDUCTION RESISTANCES
        # ----------------------------------------------------

        conduction_layers = []

        total_conduction_resistance = 0.0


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


            thickness = layer[
                "thickness"
            ]


            conductivity = layer[
                "thermal_conductivity"
            ]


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


            total_conduction_resistance += (
                resistance
            )


            conduction_layers.append({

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
        # TOTAL RESISTANCE
        # ----------------------------------------------------

        total_resistance = (

            hot_convection_resistance

            + total_conduction_resistance

            + cold_convection_resistance

        )


        # ----------------------------------------------------
        # TEMPERATURE DIFFERENCE
        # ----------------------------------------------------

        delta_temperature = (
            temperature_hot_fluid
            - temperature_cold_fluid
        )


        # ----------------------------------------------------
        # HEAT TRANSFER RATE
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
        # SURFACE / INTERFACE TEMPERATURES
        # ----------------------------------------------------

        # Temperature immediately after
        # hot-side convection.

        hot_surface_temperature = (
            temperature_hot_fluid
            - heat_rate_si
            * hot_convection_resistance
        )


        interface_temperatures = []

        current_temperature = (
            hot_surface_temperature
        )


        for layer in conduction_layers:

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


        # Temperature after the final wall layer
        # should be the cold-side surface.

        cold_surface_temperature = (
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

            "hot_convection_resistance":
                hot_convection_resistance,

            "conduction_resistance":
                total_conduction_resistance,

            "cold_convection_resistance":
                cold_convection_resistance,

            "total_resistance":
                total_resistance,

            "resistance_unit":
                "K/W",

            "temperature_difference":
                delta_temperature,

            "hot_surface_temperature":
                hot_surface_temperature,

            "interface_temperatures":
                interface_temperatures,

            "cold_surface_temperature":
                cold_surface_temperature,

            "layers":
                conduction_layers,

            "formula":
                "Q̇ = ΔT/R_total",

        }


def calculate_convection_conduction_network(
    **kwargs
):

    return (
        ConvectionConductionNetworkCalculator()
        .calculate(**kwargs)
    )
