
"""
Metadata for the Engineering Calculator SaaS frontend.

The metadata layer describes calculator inputs and outputs
without changing the underlying engineering calculators.
"""


# ============================================================
# COMMON UNIT GROUPS
# ============================================================

UNITS = {

    "length": [
        "m",
        "mm",
        "cm",
        "km",
        "in",
        "ft",
    ],

    "mass": [
        "kg",
        "g",
        "lb",
    ],

    "time": [
        "s",
        "min",
        "h",
    ],

    "temperature": [
        "K",
        "C",
        "F",
    ],

    "pressure": [
        "Pa",
        "kPa",
        "MPa",
        "bar",
        "atm",
        "psi",
    ],

    "velocity": [
        "m/s",
        "km/h",
        "ft/s",
        "mph",
    ],

    "density": [
        "kg/m^3",
        "g/cm^3",
        "kg/L",
    ],

    "dynamic_viscosity": [
        "Pa*s",
        "mPa*s",
        "cP",
    ],

    "flow_rate": [
        "m^3/s",
        "L/s",
        "L/min",
        "m^3/h",
        "ft^3/s",
    ],

    "area": [
        "m^2",
        "cm^2",
        "mm^2",
        "ft^2",
    ],

    "volume": [
        "m^3",
        "L",
        "mL",
        "cm^3",
    ],

    "energy": [
        "J",
        "kJ",
        "MJ",
        "Wh",
        "kWh",
    ],

    "power": [
        "W",
        "kW",
        "MW",
        "hp",
    ],

    "specific_energy": [
        "J/kg",
        "kJ/kg",
        "MJ/kg",
    ],

    "thermal_conductivity": [
        "W/(m*K)",
    ],

    "heat_transfer_coefficient": [
        "W/(m^2*K)",
    ],

    "thermal_resistance": [
        "K/W",
    ],

    "specific_volume": [
        "m^3/kg",
        "L/kg",
    ],

    "entropy": [
        "J/(kg*K)",
        "kJ/(kg*K)",
    ],

}


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def number(
    label,
    description="",
    default=None,
    minimum=None,
    maximum=None,
):

    return {

        "type":
            "number",

        "label":
            label,

        "description":
            description,

        "default":
            default,

        "required":
            True,

        "minimum":
            minimum,

        "maximum":
            maximum,

    }


def unit_number(
    label,
    dimension,
    default_unit,
    description="",
    default=None,
    minimum=None,
    maximum=None,
):

    return {

        "type":
            "number",

        "label":
            label,

        "description":
            description,

        "default":
            default,

        "required":
            True,

        "minimum":
            minimum,

        "maximum":
            maximum,

        "dimension":
            dimension,

        "unit_parameter":
            dimension + "_unit",

        "default_unit":
            default_unit,

        "units":
            UNITS.get(
                dimension,
                [],
            ),

    }


def choice(
    label,
    choices,
    default=None,
    description="",
):

    return {

        "type":
            "select",

        "label":
            label,

        "description":
            description,

        "choices":
            choices,

        "default":
            default,

        "required":
            True,

    }


# ============================================================
# CALCULATOR METADATA
# ============================================================

CALCULATOR_METADATA = {

    "reynolds-number": {

        "inputs": {

            "density":
                unit_number(
                    "Density",
                    "density",
                    "kg/m^3",
                    default=1000,
                    minimum=0,
                ),

            "velocity":
                unit_number(
                    "Velocity",
                    "velocity",
                    "m/s",
                    default=2,
                    minimum=0,
                ),

            "diameter":
                unit_number(
                    "Pipe Diameter",
                    "diameter",
                    "m",
                    default=0.1,
                    minimum=0,
                ),

            "dynamic_viscosity":
                unit_number(
                    "Dynamic Viscosity",
                    "dynamic_viscosity",
                    "Pa*s",
                    default=0.001,
                    minimum=0,
                ),

        },

        "outputs": {

            "reynolds_number": {

                "label":
                    "Reynolds Number",

                "unit":
                    "",

            },

        },

    },


    "continuity-equation": {

        "inputs": {

            "flow_rate":
                unit_number(
                    "Volumetric Flow Rate",
                    "flow_rate",
                    "m^3/s",
                    default=0.01,
                    minimum=0,
                ),

            "area":
                unit_number(
                    "Cross-sectional Area",
                    "area",
                    "m^2",
                    default=0.01,
                    minimum=0,
                ),

        },

        "outputs": {

            "velocity": {

                "label":
                    "Velocity",

                "unit":
                    "m/s",

            },

        },

    },


    "darcy-weisbach": {

        "inputs": {

            "friction_factor":
                number(
                    "Friction Factor",
                    "Darcy friction factor",
                    default=0.02,
                    minimum=0,
                ),

            "pipe_length":
                unit_number(
                    "Pipe Length",
                    "length",
                    "m",
                    default=100,
                    minimum=0,
                ),

            "diameter":
                unit_number(
                    "Pipe Diameter",
                    "diameter",
                    "m",
                    default=0.1,
                    minimum=0,
                ),

            "density":
                unit_number(
                    "Density",
                    "density",
                    "kg/m^3",
                    default=1000,
                    minimum=0,
                ),

            "velocity":
                unit_number(
                    "Velocity",
                    "velocity",
                    "m/s",
                    default=2,
                    minimum=0,
                ),

            "dynamic_viscosity":
                unit_number(
                    "Dynamic Viscosity",
                    "dynamic_viscosity",
                    "Pa*s",
                    default=0.001,
                    minimum=0,
                ),

        },

        "outputs": {

            "pressure_drop": {

                "label":
                    "Pressure Drop",

                "unit":
                    "Pa",

            },

        },

    },


    "ideal-gas-law": {

        "inputs": {

            "pressure":
                unit_number(
                    "Pressure",
                    "pressure",
                    "Pa",
                    default=101325,
                    minimum=0,
                ),

            "volume":
                unit_number(
                    "Volume",
                    "volume",
                    "m^3",
                    default=0.024465,
                    minimum=0,
                ),

            "amount":
                number(
                    "Amount of Substance",
                    "Amount of gas in moles",
                    default=1,
                    minimum=0,
                ),

            "temperature":
                unit_number(
                    "Temperature",
                    "temperature",
                    "K",
                    default=300,
                    minimum=0,
                ),

        },

        "outputs": {

            "gas_constant":
                {
                    "label":
                        "Gas Constant",

                    "unit":
                        "J/(mol*K)",
                },

        },

    },


    "otto-cycle": {

        "inputs": {

            "compression_ratio":
                number(
                    "Compression Ratio",
                    default=8,
                    minimum=1,
                ),

            "gamma":
                number(
                    "Specific Heat Ratio",
                    default=1.4,
                    minimum=1,
                ),

            "temperature_initial":
                unit_number(
                    "Initial Temperature",
                    "temperature",
                    "K",
                    default=300,
                    minimum=0,
                ),

            "pressure_initial":
                unit_number(
                    "Initial Pressure",
                    "pressure",
                    "Pa",
                    default=100000,
                    minimum=0,
                ),

        },

        "outputs": {

            "thermal_efficiency": {

                "label":
                    "Thermal Efficiency",

                "unit":
                    "",

            },

            "net_work": {

                "label":
                    "Net Work",

                "unit":
                    "J/kg",

            },

        },

    },


    "diesel-cycle": {

        "inputs": {

            "compression_ratio":
                number(
                    "Compression Ratio",
                    default=18,
                    minimum=1,
                ),

            "cutoff_ratio":
                number(
                    "Cutoff Ratio",
                    default=2,
                    minimum=1,
                ),

            "gamma":
                number(
                    "Specific Heat Ratio",
                    default=1.4,
                    minimum=1,
                ),

            "temperature_initial":
                unit_number(
                    "Initial Temperature",
                    "temperature",
                    "K",
                    default=300,
                    minimum=0,
                ),

            "pressure_initial":
                unit_number(
                    "Initial Pressure",
                    "pressure",
                    "Pa",
                    default=100000,
                    minimum=0,
                ),

        },

        "outputs": {

            "thermal_efficiency": {

                "label":
                    "Thermal Efficiency",

                "unit":
                    "",

            },

            "net_work": {

                "label":
                    "Net Work",

                "unit":
                    "J/kg",

            },

        },

    },


    "brayton-cycle": {

        "inputs": {

            "pressure_ratio":
                number(
                    "Pressure Ratio",
                    default=10,
                    minimum=1,
                ),

            "gamma":
                number(
                    "Specific Heat Ratio",
                    default=1.4,
                    minimum=1,
                ),

            "temperature_initial":
                unit_number(
                    "Initial Temperature",
                    "temperature",
                    "K",
                    default=300,
                    minimum=0,
                ),

            "pressure_initial":
                unit_number(
                    "Initial Pressure",
                    "pressure",
                    "Pa",
                    default=100000,
                    minimum=0,
                ),

            "temperature_max":
                unit_number(
                    "Maximum Temperature",
                    "temperature",
                    "K",
                    default=1400,
                    minimum=0,
                ),

        },

        "outputs": {

            "thermal_efficiency": {

                "label":
                    "Thermal Efficiency",

                "unit":
                    "",

            },

            "net_work": {

                "label":
                    "Net Work",

                "unit":
                    "J/kg",

            },

        },

    },

}


# ============================================================
# PUBLIC API
# ============================================================

def get_calculator_metadata(
    calculator_id,
):

    return CALCULATOR_METADATA.get(
        calculator_id
    )


def has_calculator_metadata(
    calculator_id,
):

    return (
        calculator_id
        in
        CALCULATOR_METADATA
    )


# ============================================================
# CLASSICAL MECHANICS VARIADIC METADATA
# ============================================================

CALCULATOR_METADATA.update({

    "newtonian-mechanics-net-force-collinear": {

        "inputs": {

            "forces": {

                "type":
                    "number_list",

                "label":
                    "Forces",

                "description":
                    "Enter one or more signed collinear forces.",

                "default":
                    [10, -5, 20],

                "required":
                    True,

                "minimum":
                    None,

                "maximum":
                    None,

                "units":
                    [],

            },

        },

        "outputs": {

            "result": {

                "label":
                    "Net Force",

                "unit":
                    "",

            },

        },

    },


    "momentum-impulse-conserved-total-momentum": {

        "inputs": {

            "momenta": {

                "type":
                    "number_list",

                "label":
                    "Momenta",

                "description":
                    "Enter one or more momentum values.",

                "default":
                    [10, 20, 30],

                "required":
                    True,

                "minimum":
                    None,

                "maximum":
                    None,

                "units":
                    [],

            },

        },

        "outputs": {

            "result": {

                "label":
                    "Total Momentum",

                "unit":
                    "",

            },

        },

    },


    "statics-equilibrium-equilibrium-force-2d": {

        "inputs": {

            "forces": {

                "type":
                    "vector2_list",

                "label":
                    "2D Forces",

                "description":
                    "Enter one or more forces as [Fx, Fy].",

                "default":
                    [[10, 20], [-5, 3]],

                "required":
                    True,

                "minimum":
                    None,

                "maximum":
                    None,

                "units":
                    [],

            },

        },

        "outputs": {

            "result": {

                "label":
                    "Equilibrium Force",

                "unit":
                    "",

            },

        },

    },


    "statics-equilibrium-equilibrium-moment": {

        "inputs": {

            "moments": {

                "type":
                    "number_list",

                "label":
                    "Moments",

                "description":
                    "Enter one or more signed moments.",

                "default":
                    [20, -10, 5],

                "required":
                    True,

                "minimum":
                    None,

                "maximum":
                    None,

                "units":
                    [],

            },

        },

        "outputs": {

            "result": {

                "label":
                    "Equilibrium Moment",

                "unit":
                    "",

            },

        },

    },


    "statics-equilibrium-net-force-2d": {

        "inputs": {

            "forces": {

                "type":
                    "vector2_list",

                "label":
                    "2D Forces",

                "description":
                    "Enter one or more forces as [Fx, Fy].",

                "default":
                    [[10, 20], [-5, 3]],

                "required":
                    True,

                "minimum":
                    None,

                "maximum":
                    None,

                "units":
                    [],

            },

        },

        "outputs": {

            "result": {

                "label":
                    "Net Force",

                "unit":
                    "",

            },

        },

    },


    "statics-equilibrium-net-moment": {

        "inputs": {

            "moments": {

                "type":
                    "number_list",

                "label":
                    "Moments",

                "description":
                    "Enter one or more signed moments.",

                "default":
                    [20, -10, 5],

                "required":
                    True,

                "minimum":
                    None,

                "maximum":
                    None,

                "units":
                    [],

            },

        },

        "outputs": {

            "result": {

                "label":
                    "Net Moment",

                "unit":
                    "",

            },

        },

    },

})


# ============================================================
# GENERIC METADATA GENERATION
# ============================================================

import inspect


def generate_generic_metadata(
    calculator,
):

    """
    Generate frontend metadata from the actual
    calculator function signature.

    Function-backed calculators may expose a generic
    calculate(**inputs) wrapper. In that case, inspect
    the original function stored on the calculator.
    """

    function = getattr(
        calculator,
        "function",
        None,
    )

    if not callable(function):

        function = getattr(
            calculator,
            "calculate",
            None,
        )

    if not callable(function):

        return {
            "inputs": {},
            "outputs": {},
            "metadata_source": "generic",
        }

    signature = inspect.signature(
        function
    )

    inputs = {}

    for name, parameter in signature.parameters.items():

        # Skip variadic parameters such as *args
        # and **kwargs. They are implementation details,
        # not frontend input fields.
        if parameter.kind in (
            inspect.Parameter.VAR_POSITIONAL,
            inspect.Parameter.VAR_KEYWORD,
        ):
            continue

        annotation = parameter.annotation

        default = (
            None
            if parameter.default
            is inspect.Parameter.empty
            else parameter.default
        )

        required = (
            parameter.default
            is inspect.Parameter.empty
        )

        # Resolve common annotations.
        if annotation in (
            int,
            float,
        ):
            field_type = "number"

        elif annotation is bool:
            field_type = "checkbox"

        elif annotation is str:
            field_type = "text"

        else:
            # Handle postponed/string annotations.
            annotation_text = str(
                annotation
            ).lower()

            if (
                "float" in annotation_text
                or "int" in annotation_text
            ):
                field_type = "number"

            elif "bool" in annotation_text:
                field_type = "checkbox"

            else:
                field_type = "text"

        inputs[name] = {

            "type":
                field_type,

            "label":
                name.replace(
                    "_",
                    " ",
                ).title(),

            "description":
                "",

            "default":
                default,

            "required":
                required,

            "minimum":
                None,

            "maximum":
                None,

            "units":
                [],
        }

    return {

        "inputs":
            inputs,

        "outputs":
            {},

        "metadata_source":
            "generic",
    }


def get_or_generate_metadata(
    calculator_id,
    calculator,
):

    metadata = (
        get_calculator_metadata(
            calculator_id
        )
    )


    if metadata is not None:

        result = dict(
            metadata
        )

        result[
            "metadata_source"
        ] = "explicit"

        return result


    return generate_generic_metadata(
        calculator
    )


