"""
Core electromagnetism calculations.

Phase 1:
- Coulomb's law
- Electric field from a point charge
- Electric potential from a point charge
- Electric force from electric field
- Electric potential energy
- Superposition of electric fields
- Superposition of electric potentials
- Electric dipole moment
- Dipole electric field approximation
- Dipole electric potential approximation

All mathematical primitives are obtained from the shared
engineering-calculator mathematics foundation where practical.
"""

from math import pi

from backend.math_engine import (
    vector_add,
    vector_magnitude,
    scalar_vector,
)


# Vacuum permittivity.
EPSILON_0 = 8.8541878128e-12

# Coulomb constant.
K_E = 1.0 / (4.0 * pi * EPSILON_0)


def coulomb_force(q1, q2, distance):
    """
    Magnitude of electrostatic force between two point charges.

        F = k |q1 q2| / r²

    Parameters
    ----------
    q1, q2 : float
        Charges in coulombs.
    distance : float
        Separation in metres.

    Returns
    -------
    float
        Force magnitude in newtons.
    """

    if distance <= 0:
        raise ValueError("distance must be greater than zero.")

    return K_E * abs(q1 * q2) / (distance ** 2)


def coulomb_force_signed(q1, q2, distance):
    """
    Signed electrostatic force factor.

    Positive indicates repulsion.
    Negative indicates attraction.
    """

    if distance <= 0:
        raise ValueError("distance must be greater than zero.")

    return K_E * q1 * q2 / (distance ** 2)


def electric_field_point_charge(charge, distance):
    """
    Electric-field magnitude produced by a point charge.

        E = k |q| / r²

    Returns V/m (equivalent to N/C).
    """

    if distance <= 0:
        raise ValueError("distance must be greater than zero.")

    return K_E * abs(charge) / (distance ** 2)


def electric_field_point_charge_signed(charge, distance):
    """
    Signed radial electric-field magnitude.

    Positive follows the outward radial direction.
    Negative follows the inward radial direction.
    """

    if distance <= 0:
        raise ValueError("distance must be greater than zero.")

    return K_E * charge / (distance ** 2)


def electric_potential_point_charge(charge, distance):
    """
    Electric potential produced by a point charge.

        V = k q / r
    """

    if distance <= 0:
        raise ValueError("distance must be greater than zero.")

    return K_E * charge / distance


def electric_force_from_field(charge, electric_field):
    """
    Force on a charge in an electric field.

        F = qE
    """

    return charge * electric_field


def electric_potential_energy(q1, q2, distance):
    """
    Electrostatic potential energy of two point charges.

        U = k q1 q2 / r
    """

    if distance <= 0:
        raise ValueError("distance must be greater than zero.")

    return K_E * q1 * q2 / distance


def electric_field_superposition(fields):
    """
    Algebraic superposition of collinear electric fields.

        E_total = Σ E_i

    Uses the shared mathematics arithmetic foundation through
    Python's scalar accumulation while vector operations are
    delegated to backend.math_engine where vectors are involved.
    """

    if not fields:
        raise ValueError("fields must contain at least one value.")

    total = 0.0

    for field in fields:
        total += field

    return total


def electric_potential_superposition(potentials):
    """
    Algebraic superposition of electric potentials.

        V_total = Σ V_i
    """

    if not potentials:
        raise ValueError("potentials must contain at least one value.")

    total = 0.0

    for potential in potentials:
        total += potential

    return total


def electric_field_vector_superposition(fields):
    """
    Vector superposition of electric fields.

    fields:
        [[Ex, Ey, Ez], ...]

    Uses the shared vector-addition mathematics foundation.
    """

    if not fields:
        raise ValueError("fields must contain at least one vector.")

    result = list(fields[0])

    for field in fields[1:]:
        result = vector_add(result, field)

    return result


def electric_field_magnitude(field_vector):
    """
    Magnitude of an electric-field vector.

    Uses the shared vector magnitude mathematics foundation.
    """

    return vector_magnitude(field_vector)


def electric_dipole_moment(charge, separation_vector):
    """
    Electric dipole moment.

        p = q d

    separation_vector is directed from negative to positive charge.
    """

    return scalar_vector(charge, separation_vector)


def dipole_electric_potential(moment, distance, theta):
    """
    Far-field electric potential of an electric dipole.

        V = k p cos(theta) / r²
    """

    if distance <= 0:
        raise ValueError("distance must be greater than zero.")

    from backend.math_engine import cosine

    return K_E * moment * cosine(theta) / (distance ** 2)


def dipole_electric_field_axial(moment, distance):
    """
    Far-field axial electric-field magnitude.

        E = 2kp / r³
    """

    if distance <= 0:
        raise ValueError("distance must be greater than zero.")

    return 2.0 * K_E * abs(moment) / (distance ** 3)


def dipole_electric_field_equatorial(moment, distance):
    """
    Far-field equatorial electric-field magnitude.

        E = kp / r³
    """

    if distance <= 0:
        raise ValueError("distance must be greater than zero.")

    return K_E * abs(moment) / (distance ** 3)


def electric_flux(electric_field, area, theta):
    """
    Electric flux through a planar surface.

        Φ_E = E A cos(theta)
    """

    if area < 0:
        raise ValueError("area must not be negative.")

    from backend.math_engine import cosine

    return electric_field * area * cosine(theta)


def gauss_enclosed_charge(electric_flux_value):
    """
    Enclosed charge inferred from Gauss's law.

        Φ_E = Q / ε₀

        Q = ε₀ Φ_E
    """

    return EPSILON_0 * electric_flux_value


def gauss_electric_field_point_charge(enclosed_charge, distance):
    """
    Electric field obtained from spherical Gauss-law symmetry.

        E = Q / (4π ε₀ r²)
    """

    if distance <= 0:
        raise ValueError("distance must be greater than zero.")

    return enclosed_charge / (
        4.0 * pi * EPSILON_0 * distance ** 2
    )
