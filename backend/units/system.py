
"""
Engineering Unit System

All engineering calculations use SI units internally.

The UnitSystem class provides:

    to_si()
    from_si()
    convert()
    register_unit()

Quantity categories are explicitly registered so that
calculators cannot silently mix incompatible units.
"""


class UnitConversionError(ValueError):
    """Raised when a unit conversion cannot be performed."""


class UnitSystem:

    def __init__(self):

        self._units = {}

        self._register_all_units()


    # ========================================================
    # UNIT REGISTRATION
    # ========================================================

    def register_unit(
        self,
        quantity,
        unit,
        to_si,
        from_si,
    ):

        if quantity not in self._units:

            self._units[quantity] = {}


        self._units[quantity][unit] = {

            "to_si": to_si,

            "from_si": from_si,

        }


    # ========================================================
    # REGISTER ALL UNITS
    # ========================================================

    def _register_all_units(self):

        # ----------------------------------------------------
        # LENGTH
        # ----------------------------------------------------

        self.register_unit(
            "length",
            "m",
            lambda x: x,
            lambda x: x,
        )

        self.register_unit(
            "length",
            "mm",
            lambda x: x * 1e-3,
            lambda x: x * 1e3,
        )

        self.register_unit(
            "length",
            "cm",
            lambda x: x * 1e-2,
            lambda x: x * 1e2,
        )

        self.register_unit(
            "length",
            "km",
            lambda x: x * 1e3,
            lambda x: x * 1e-3,
        )

        self.register_unit(
            "length",
            "in",
            lambda x: x * 0.0254,
            lambda x: x / 0.0254,
        )

        self.register_unit(
            "length",
            "ft",
            lambda x: x * 0.3048,
            lambda x: x / 0.3048,
        )


        # ----------------------------------------------------
        # MASS
        # ----------------------------------------------------

        self.register_unit(
            "mass",
            "kg",
            lambda x: x,
            lambda x: x,
        )

        self.register_unit(
            "mass",
            "g",
            lambda x: x * 1e-3,
            lambda x: x * 1e3,
        )

        self.register_unit(
            "mass",
            "mg",
            lambda x: x * 1e-6,
            lambda x: x * 1e6,
        )

        self.register_unit(
            "mass",
            "lb",
            lambda x: x * 0.45359237,
            lambda x: x / 0.45359237,
        )


        # ----------------------------------------------------
        # TIME
        # ----------------------------------------------------

        self.register_unit(
            "time",
            "s",
            lambda x: x,
            lambda x: x,
        )

        self.register_unit(
            "time",
            "min",
            lambda x: x * 60,
            lambda x: x / 60,
        )

        self.register_unit(
            "time",
            "h",
            lambda x: x * 3600,
            lambda x: x / 3600,
        )


        # ----------------------------------------------------
        # TEMPERATURE
        # ----------------------------------------------------

        self.register_unit(
            "temperature",
            "K",
            lambda x: x,
            lambda x: x,
        )

        self.register_unit(
            "temperature",
            "C",
            lambda x: x + 273.15,
            lambda x: x - 273.15,
        )

        self.register_unit(
            "temperature",
            "F",
            lambda x: (x - 32) * 5 / 9 + 273.15,
            lambda x: (x - 273.15) * 9 / 5 + 32,
        )


        # ----------------------------------------------------
        # AREA
        # ----------------------------------------------------

        self.register_unit(
            "area",
            "m^2",
            lambda x: x,
            lambda x: x,
        )

        self.register_unit(
            "area",
            "cm^2",
            lambda x: x * 1e-4,
            lambda x: x * 1e4,
        )

        self.register_unit(
            "area",
            "mm^2",
            lambda x: x * 1e-6,
            lambda x: x * 1e6,
        )

        self.register_unit(
            "area",
            "ft^2",
            lambda x: x * 0.09290304,
            lambda x: x / 0.09290304,
        )


        # ----------------------------------------------------
        # VOLUME
        # ----------------------------------------------------

        self.register_unit(
            "volume",
            "m^3",
            lambda x: x,
            lambda x: x,
        )

        self.register_unit(
            "volume",
            "L",
            lambda x: x * 1e-3,
            lambda x: x * 1e3,
        )

        self.register_unit(
            "volume",
            "mL",
            lambda x: x * 1e-6,
            lambda x: x * 1e6,
        )

        self.register_unit(
            "volume",
            "cm^3",
            lambda x: x * 1e-6,
            lambda x: x * 1e6,
        )


        # ----------------------------------------------------
        # PRESSURE
        # ----------------------------------------------------

        self.register_unit(
            "pressure",
            "Pa",
            lambda x: x,
            lambda x: x,
        )

        self.register_unit(
            "pressure",
            "kPa",
            lambda x: x * 1e3,
            lambda x: x / 1e3,
        )

        self.register_unit(
            "pressure",
            "MPa",
            lambda x: x * 1e6,
            lambda x: x / 1e6,
        )

        self.register_unit(
            "pressure",
            "bar",
            lambda x: x * 1e5,
            lambda x: x / 1e5,
        )

        self.register_unit(
            "pressure",
            "psi",
            lambda x: x * 6894.757293168,
            lambda x: x / 6894.757293168,
        )


        # ----------------------------------------------------
        # VELOCITY
        # ----------------------------------------------------

        self.register_unit(
            "velocity",
            "m/s",
            lambda x: x,
            lambda x: x,
        )

        self.register_unit(
            "velocity",
            "km/h",
            lambda x: x / 3.6,
            lambda x: x * 3.6,
        )

        self.register_unit(
            "velocity",
            "ft/s",
            lambda x: x * 0.3048,
            lambda x: x / 0.3048,
        )


        # ----------------------------------------------------
        # DENSITY
        # ----------------------------------------------------

        self.register_unit(
            "density",
            "kg/m^3",
            lambda x: x,
            lambda x: x,
        )

        self.register_unit(
            "density",
            "g/cm^3",
            lambda x: x * 1000,
            lambda x: x / 1000,
        )

        self.register_unit(
            "density",
            "g/L",
            lambda x: x,
            lambda x: x,
        )


        # ----------------------------------------------------
        # DYNAMIC VISCOSITY
        # ----------------------------------------------------

        self.register_unit(
            "dynamic_viscosity",
            "Pa*s",
            lambda x: x,
            lambda x: x,
        )

        self.register_unit(
            "dynamic_viscosity",
            "mPa*s",
            lambda x: x * 1e-3,
            lambda x: x * 1e3,
        )

        self.register_unit(
            "dynamic_viscosity",
            "cP",
            lambda x: x * 1e-3,
            lambda x: x * 1e3,
        )


        # ----------------------------------------------------
        # FORCE
        # ----------------------------------------------------

        self.register_unit(
            "force",
            "N",
            lambda x: x,
            lambda x: x,
        )

        self.register_unit(
            "force",
            "kN",
            lambda x: x * 1e3,
            lambda x: x / 1e3,
        )

        self.register_unit(
            "force",
            "lbf",
            lambda x: x * 4.4482216152605,
            lambda x: x / 4.4482216152605,
        )


        # ----------------------------------------------------
        # ENERGY
        # ----------------------------------------------------

        self.register_unit(
            "energy",
            "J",
            lambda x: x,
            lambda x: x,
        )

        self.register_unit(
            "energy",
            "kJ",
            lambda x: x * 1e3,
            lambda x: x / 1e3,
        )

        self.register_unit(
            "energy",
            "MJ",
            lambda x: x * 1e6,
            lambda x: x / 1e6,
        )

        self.register_unit(
            "energy",
            "cal",
            lambda x: x * 4.184,
            lambda x: x / 4.184,
        )

        self.register_unit(
            "energy",
            "kcal",
            lambda x: x * 4184,
            lambda x: x / 4184,
        )



        self.register_unit(
            "energy",
            "kWh",
            lambda x: x * 3.6e6,
            lambda x: x / 3.6e6,
        )

        # ----------------------------------------------------
        # POWER
        # ----------------------------------------------------

        self.register_unit(
            "power",
            "W",
            lambda x: x,
            lambda x: x,
        )

        self.register_unit(
            "power",
            "kW",
            lambda x: x * 1e3,
            lambda x: x / 1e3,
        )

        self.register_unit(
            "power",
            "MW",
            lambda x: x * 1e6,
            lambda x: x / 1e6,
        )

        self.register_unit(
            "power",
            "hp",
            lambda x: x * 745.6998715822702,
            lambda x: x / 745.6998715822702,
        )


        # ----------------------------------------------------
        # FLOW RATE
        # ----------------------------------------------------

        self.register_unit(
            "flow_rate",
            "m^3/s",
            lambda x: x,
            lambda x: x,
        )

        self.register_unit(
            "flow_rate",
            "L/s",
            lambda x: x * 1e-3,
            lambda x: x * 1e3,
        )

        self.register_unit(
            "flow_rate",
            "L/min",
            lambda x: x * 1e-3 / 60,
            lambda x: x * 60 * 1e3,
        )

        self.register_unit(
            "flow_rate",
            "m^3/h",
            lambda x: x / 3600,
            lambda x: x * 3600,
        )


    # ========================================================
    # CONVERSION API
    # ========================================================


        # ----------------------------------------------------
        # SPECIFIC ENTROPY
        # ----------------------------------------------------

        self.register_unit(
            "specific_entropy",
            "J/(kg*K)",
            lambda x: x,
            lambda x: x,
        )

        self.register_unit(
            "specific_entropy",
            "kJ/(kg*K)",
            lambda x: x * 1000.0,
            lambda x: x / 1000.0,
        )

        # ----------------------------------------------------
        # TOTAL ENTROPY
        # ----------------------------------------------------

        self.register_unit(
            "entropy",
            "J/K",
            lambda x: x,
            lambda x: x,
        )

        self.register_unit(
            "entropy",
            "kJ/K",
            lambda x: x * 1000.0,
            lambda x: x / 1000.0,
        )

        # ----------------------------------------------------
        # SPECIFIC VOLUME
        # ----------------------------------------------------

        self.register_unit(
            "specific_volume",
            "m^3/kg",
            lambda x: x,
            lambda x: x,
        )

        self.register_unit(
            "specific_volume",
            "L/kg",
            lambda x: x * 1e-3,
            lambda x: x * 1e3,
        )


    def to_si(
        self,
        value: float,
        quantity: str,
        unit: str,
    ) -> float:

        try:

            converter = (
                self._units
                [quantity]
                [unit]
                ["to_si"]
            )

        except KeyError:

            raise UnitConversionError(

                f"Unknown unit '{unit}' "
                f"for quantity '{quantity}'."

            )


        return converter(value)


    def from_si(
        self,
        value_si: float,
        quantity: str,
        unit: str,
    ) -> float:

        try:

            converter = (
                self._units
                [quantity]
                [unit]
                ["from_si"]
            )

        except KeyError:

            raise UnitConversionError(

                f"Unknown unit '{unit}' "
                f"for quantity '{quantity}'."

            )


        return converter(value_si)


    def convert(
        self,
        value: float,
        quantity: str,
        from_unit: str,
        to_unit: str,
    ) -> float:

        value_si = self.to_si(
            value,
            quantity,
            from_unit,
        )


        return self.from_si(
            value_si,
            quantity,
            to_unit,
        )


    def available_units(
        self,
        quantity: str,
    ):

        if quantity not in self._units:

            raise UnitConversionError(

                f"Unknown quantity '{quantity}'."

            )


        return list(
            self._units[quantity].keys()
        )


# ============================================================
# GLOBAL UNIT SYSTEM
# ============================================================

unit_system = UnitSystem()
