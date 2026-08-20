
"""
Engineering Dimensional Analysis

Base dimensions:

    M = mass
    L = length
    T = time
    Θ = temperature
    I = electric current
    N = amount of substance

A dimension is represented internally as:

    (M, L, T, Θ, I, N)

Examples:

    Length:
        (0, 1, 0, 0, 0, 0)

    Velocity:
        (0, 1, -1, 0, 0, 0)

    Force:
        (1, 1, -2, 0, 0, 0)

    Pressure:
        (1, -1, -2, 0, 0, 0)
"""


from dataclasses import dataclass


@dataclass(frozen=True)
class Dimension:

    mass: int = 0

    length: int = 0

    time: int = 0

    temperature: int = 0

    current: int = 0

    amount: int = 0


    def __mul__(self, other):

        if not isinstance(
            other,
            Dimension,
        ):

            return NotImplemented


        return Dimension(

            mass=(
                self.mass
                + other.mass
            ),

            length=(
                self.length
                + other.length
            ),

            time=(
                self.time
                + other.time
            ),

            temperature=(
                self.temperature
                + other.temperature
            ),

            current=(
                self.current
                + other.current
            ),

            amount=(
                self.amount
                + other.amount
            ),

        )


    def __truediv__(self, other):

        if not isinstance(
            other,
            Dimension,
        ):

            return NotImplemented


        return Dimension(

            mass=(
                self.mass
                - other.mass
            ),

            length=(
                self.length
                - other.length
            ),

            time=(
                self.time
                - other.time
            ),

            temperature=(
                self.temperature
                - other.temperature
            ),

            current=(
                self.current
                - other.current
            ),

            amount=(
                self.amount
                - other.amount
            ),

        )


    def __pow__(self, exponent):

        if not isinstance(
            exponent,
            int,
        ):

            raise ValueError(
                "Dimension exponent must "
                "be an integer."
            )


        return Dimension(

            mass=self.mass * exponent,

            length=self.length * exponent,

            time=self.time * exponent,

            temperature=(
                self.temperature
                * exponent
            ),

            current=(
                self.current
                * exponent
            ),

            amount=(
                self.amount
                * exponent
            ),

        )


    def is_dimensionless(self):

        return self == DIMENSIONLESS


    def compatible_with(self, other):

        return self == other


    def __str__(self):

        symbols = []

        values = [

            ("M", self.mass),

            ("L", self.length),

            ("T", self.time),

            ("Θ", self.temperature),

            ("I", self.current),

            ("N", self.amount),

        ]


        for symbol, exponent in values:

            if exponent != 0:

                symbols.append(
                    f"{symbol}^{exponent}"
                )


        if not symbols:

            return "dimensionless"


        return " ".join(symbols)


# ============================================================
# BASE DIMENSIONS
# ============================================================

DIMENSIONLESS = Dimension()


MASS = Dimension(
    mass=1,
)

LENGTH = Dimension(
    length=1,
)

TIME = Dimension(
    time=1,
)

TEMPERATURE = Dimension(
    temperature=1,
)

CURRENT = Dimension(
    current=1,
)

AMOUNT = Dimension(
    amount=1,
)


# ============================================================
# DERIVED ENGINEERING DIMENSIONS
# ============================================================

AREA = (
    LENGTH ** 2
)

VOLUME = (
    LENGTH ** 3
)

VELOCITY = (
    LENGTH / TIME
)

ACCELERATION = (
    LENGTH / (TIME ** 2)
)

FORCE = (
    MASS
    * ACCELERATION
)

PRESSURE = (
    FORCE / AREA
)

ENERGY = (
    FORCE * LENGTH
)

POWER = (
    ENERGY / TIME
)

DENSITY = (
    MASS / VOLUME
)

DYNAMIC_VISCOSITY = (
    PRESSURE * TIME
)

KINEMATIC_VISCOSITY = (
    AREA / TIME
)

FLOW_RATE = (
    VOLUME / TIME
)

MOMENTUM = (
    MASS * VELOCITY
)

MASS_FLOW_RATE = (
    MASS / TIME
)

SPECIFIC_ENERGY = (
    ENERGY / MASS
)

THERMAL_CONDUCTIVITY = (
    POWER
    / (
        LENGTH
        * TEMPERATURE
    )
)

HEAT_TRANSFER_COEFFICIENT = (
    POWER
    / (
        AREA
        * TEMPERATURE
    )
)

THERMAL_RESISTANCE = (
    TEMPERATURE
    / POWER
)



# ============================================================
# THERMODYNAMIC DERIVED DIMENSIONS
# ============================================================

SPECIFIC_VOLUME = (
    VOLUME / MASS
)

SPECIFIC_GAS_CONSTANT = (
    ENERGY
    / (
        MASS
        * TEMPERATURE
    )
)

UNIVERSAL_GAS_CONSTANT = (
    ENERGY
    / (
        AMOUNT
        * TEMPERATURE
    )
)

ENTROPY = (
    ENERGY / TEMPERATURE
)

SPECIFIC_ENTROPY = (
    ENTROPY / MASS
)


# ============================================================
# NAMED DIMENSION TABLE
# ============================================================

DIMENSIONS = {

    "dimensionless":
        DIMENSIONLESS,

    "specific_volume":
        SPECIFIC_VOLUME,

    "specific_gas_constant":
        SPECIFIC_GAS_CONSTANT,

    "universal_gas_constant":
        UNIVERSAL_GAS_CONSTANT,

    "entropy":
        ENTROPY,

    "specific_entropy":
        SPECIFIC_ENTROPY,

    "mass":
        MASS,

    "length":
        LENGTH,

    "time":
        TIME,

    "temperature":
        TEMPERATURE,

    "current":
        CURRENT,

    "amount":
        AMOUNT,

    "area":
        AREA,

    "volume":
        VOLUME,

    "velocity":
        VELOCITY,

    "acceleration":
        ACCELERATION,

    "force":
        FORCE,

    "pressure":
        PRESSURE,

    "energy":
        ENERGY,

    "power":
        POWER,

    "density":
        DENSITY,

    "dynamic_viscosity":
        DYNAMIC_VISCOSITY,

    "kinematic_viscosity":
        KINEMATIC_VISCOSITY,

    "flow_rate":
        FLOW_RATE,

    "momentum":
        MOMENTUM,

    "mass_flow_rate":
        MASS_FLOW_RATE,

    "specific_energy":
        SPECIFIC_ENERGY,

    "thermal_conductivity":
        THERMAL_CONDUCTIVITY,

    "heat_transfer_coefficient":
        HEAT_TRANSFER_COEFFICIENT,

    "thermal_resistance":
        THERMAL_RESISTANCE,

}


def get_dimension(name):

    try:

        return DIMENSIONS[name]

    except KeyError:

        raise ValueError(
            f"Unknown dimension: {name}"
        )


def dimensions_match(
    first,
    second,
):

    return (
        first
        == second
    )


def validate_dimensions(
    actual,
    expected,
):

    if actual != expected:

        raise ValueError(

            "Dimensional mismatch: "
            f"expected {expected}, "
            f"got {actual}."

        )


    return True
