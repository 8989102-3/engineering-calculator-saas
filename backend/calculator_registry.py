from backend.calculators.classical_mechanics.registry_adapter import CLASSICAL_MECHANICS_CALCULATORS


from backend.core.registry import CalculatorRegistry

from backend.calculators.fluid.reynolds import (
    ReynoldsNumberCalculator,
)

from backend.calculators.fluid.continuity import (
    ContinuityCalculator,
)

from backend.calculators.fluid.bernoulli import (
    BernoulliCalculator,
)

from backend.calculators.fluid.darcy_weisbach import (
    DarcyWeisbachCalculator,
)

from backend.calculators.fluid.pipe_velocity import (
    PipeVelocityCalculator,
)

from backend.calculators.fluid.pipe_diameter import (
    PipeDiameterCalculator,
)

from backend.calculators.fluid.pressure_head import (
    HydraulicHeadCalculator,
    PressureFromHeadCalculator,
)

from backend.calculators.fluid.pump_power import (
    PumpPowerCalculator,
)

from backend.calculators.fluid.pipe_system_head_loss import (
    PipeSystemHeadLossCalculator,
)

from backend.calculators.heat_transfer.plane_wall_conduction import (
    PlaneWallConductionCalculator,
)

from backend.calculators.heat_transfer.plane_wall_resistance import (
    PlaneWallResistanceCalculator,
)

from backend.calculators.heat_transfer.newton_cooling import (
    NewtonCoolingCalculator,
)

from backend.calculators.heat_transfer.composite_wall import (
    CompositeWallCalculator,
)

from backend.calculators.heat_transfer.convection_conduction_network import (
    ConvectionConductionNetworkCalculator,
)

from backend.calculators.heat_transfer.cylindrical_wall import (
    CylindricalWallConductionCalculator,
)

from backend.calculators.heat_transfer.spherical_wall import (
    SphericalWallConductionCalculator,
)





from backend.calculators.thermodynamics.cycles import (
    OttoCycleCalculator,
    DieselCycleCalculator,
    BraytonCycleCalculator,
)

from backend.calculators.thermodynamics.entropy import (
    SpecificEntropyChangeCalculator,
    IsentropicPressureTemperatureCalculator,
    IsentropicPressureVolumeCalculator,
    IsentropicTemperatureVolumeCalculator,
)

from backend.calculators.thermodynamics.properties import (
    EnthalpyChangeCalculator,
    SpecificEnthalpyChangeCalculator,
    SpecificHeatRelationCalculator,
    GammaCalculator,
)

from backend.calculators.thermodynamics.work import (
    BoundaryWorkCalculator,
    IsothermalWorkCalculator,
    IsobaricWorkCalculator,
    IsochoricWorkCalculator,
    PolytropicWorkCalculator,
)

from backend.calculators.thermodynamics.first_law import (
    FirstLawCalculator,
    InternalEnergyChangeCalculator,
)

from backend.calculators.thermodynamics.ideal_gas import (
    IdealGasCalculator,
)

from backend.calculators.thermodynamics.specific_ideal_gas import (
    SpecificIdealGasCalculator,
)


from backend.calculators.thermodynamics.isothermal import (
    IsothermalProcessCalculator,
)

from backend.calculators.thermodynamics.isobaric import (
    IsobaricProcessCalculator,
)

from backend.calculators.thermodynamics.isochoric import (
    IsochoricProcessCalculator,
)

from backend.calculators.thermodynamics.polytropic import (
    PolytropicProcessCalculator,
)

from backend.calculators.thermodynamics.ideal_gas_density import (
    IdealGasDensityCalculator,
)


registry = CalculatorRegistry()


# ------------------------------------------------------------
# FLUID MECHANICS
# ------------------------------------------------------------

registry.register(
    ReynoldsNumberCalculator()
)

registry.register(
    ContinuityCalculator()
)

registry.register(
    BernoulliCalculator()
)

registry.register(
    DarcyWeisbachCalculator()
)

registry.register(
    PipeVelocityCalculator()
)

registry.register(
    PipeDiameterCalculator()
)

registry.register(
    HydraulicHeadCalculator()
)

registry.register(
    PressureFromHeadCalculator()
)

registry.register(
    PumpPowerCalculator()
)

registry.register(
    PipeSystemHeadLossCalculator()
)


# ------------------------------------------------------------
# HEAT TRANSFER
# ------------------------------------------------------------

registry.register(
    PlaneWallConductionCalculator()
)

registry.register(
    PlaneWallResistanceCalculator()
)

registry.register(
    NewtonCoolingCalculator()
)

registry.register(
    CompositeWallCalculator()
)

registry.register(
    ConvectionConductionNetworkCalculator()
)

registry.register(
    CylindricalWallConductionCalculator()
)

registry.register(
    SphericalWallConductionCalculator()
)


# ------------------------------------------------------------
# THERMODYNAMICS
# ------------------------------------------------------------

registry.register(
    IdealGasCalculator()
)

registry.register(
    SpecificIdealGasCalculator()
)

registry.register(
    IdealGasDensityCalculator()
)


registry.register(
    IsothermalProcessCalculator()
)

registry.register(
    IsobaricProcessCalculator()
)

registry.register(
    IsochoricProcessCalculator()
)

registry.register(
    PolytropicProcessCalculator()
)



registry.register(
    BoundaryWorkCalculator()
)

registry.register(
    IsothermalWorkCalculator()
)

registry.register(
    IsobaricWorkCalculator()
)

registry.register(
    IsochoricWorkCalculator()
)

registry.register(
    PolytropicWorkCalculator()
)

registry.register(
    FirstLawCalculator()
)

registry.register(
    InternalEnergyChangeCalculator()
)

registry.register(
    EnthalpyChangeCalculator()
)

registry.register(
    SpecificEnthalpyChangeCalculator()
)

registry.register(
    SpecificHeatRelationCalculator()
)

registry.register(
    GammaCalculator()
)

registry.register(
    SpecificEntropyChangeCalculator()
)

registry.register(
    IsentropicPressureTemperatureCalculator()
)

registry.register(
    IsentropicPressureVolumeCalculator()
)

registry.register(
    IsentropicTemperatureVolumeCalculator()
)

registry.register(
    OttoCycleCalculator()
)

registry.register(
    DieselCycleCalculator()
)

registry.register(
    BraytonCycleCalculator()
)

# ------------------------------------------------------------
# CLASSICAL MECHANICS REGISTRATION
# ------------------------------------------------------------

for _classical_mechanics_calculator in (
    CLASSICAL_MECHANICS_CALCULATORS
):
    registry.register(
        _classical_mechanics_calculator
    )



# ============================================================
# MATHEMATICS CALCULATORS
# ============================================================

from backend.calculators.mathematics.register import (
    register_mathematics_calculators,
)

register_mathematics_calculators(
    registry
)
