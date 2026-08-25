"""
REGALIA Mathematics Foundation
Phase 5 — Statistics and Probability.

Reusable statistical and probability primitives for
mathematics, physics, engineering, experiments, and
data-analysis calculators.
"""

import math


# ============================================================
# BASIC DESCRIPTIVE STATISTICS
# ============================================================

def arithmetic_mean(
    values,
) -> float:

    if not values:
        raise ValueError(
            "At least one value is required."
        )

    return sum(values) / len(values)


def weighted_mean(
    values,
    weights,
) -> float:

    if not values:
        raise ValueError(
            "At least one value is required."
        )

    if len(values) != len(weights):
        raise ValueError(
            "Values and weights must have equal length."
        )

    total_weight = sum(weights)

    if total_weight == 0:
        raise ValueError(
            "Total weight cannot be zero."
        )

    return sum(
        value * weight
        for value, weight
        in zip(values, weights)
    ) / total_weight


def median(
    values,
) -> float:

    if not values:
        raise ValueError(
            "At least one value is required."
        )

    ordered = sorted(values)
    n = len(ordered)

    middle = n // 2

    if n % 2 == 0:
        return (
            ordered[middle - 1]
            + ordered[middle]
        ) / 2

    return ordered[middle]


def mode(
    values,
):

    if not values:
        raise ValueError(
            "At least one value is required."
        )

    frequencies = {}

    for value in values:
        frequencies[value] = (
            frequencies.get(value, 0)
            + 1
        )

    maximum_frequency = max(
        frequencies.values()
    )

    return [
        value
        for value, frequency
        in frequencies.items()
        if frequency == maximum_frequency
    ]


# ============================================================
# RANGE / VARIANCE / STANDARD DEVIATION
# ============================================================

def data_range(
    values,
) -> float:

    if not values:
        raise ValueError(
            "At least one value is required."
        )

    return (
        max(values)
        - min(values)
    )


def population_variance(
    values,
) -> float:

    if not values:
        raise ValueError(
            "At least one value is required."
        )

    mean = arithmetic_mean(values)

    return (
        sum(
            (value - mean) ** 2
            for value in values
        )
        / len(values)
    )


def sample_variance(
    values,
) -> float:

    if len(values) < 2:
        raise ValueError(
            "At least two values are required."
        )

    mean = arithmetic_mean(values)

    return (
        sum(
            (value - mean) ** 2
            for value in values
        )
        / (len(values) - 1)
    )


def population_standard_deviation(
    values,
) -> float:

    return math.sqrt(
        population_variance(values)
    )


def sample_standard_deviation(
    values,
) -> float:

    return math.sqrt(
        sample_variance(values)
    )


# ============================================================
# COVARIANCE / CORRELATION
# ============================================================

def covariance(
    x_values,
    y_values,
) -> float:

    if len(x_values) != len(y_values):
        raise ValueError(
            "Data sets must have equal length."
        )

    if len(x_values) < 2:
        raise ValueError(
            "At least two observations are required."
        )

    x_mean = arithmetic_mean(x_values)
    y_mean = arithmetic_mean(y_values)

    return sum(
        (x - x_mean) * (y - y_mean)
        for x, y
        in zip(x_values, y_values)
    ) / (len(x_values) - 1)


def population_covariance(
    x_values,
    y_values,
) -> float:

    if len(x_values) != len(y_values):
        raise ValueError(
            "Data sets must have equal length."
        )

    if not x_values:
        raise ValueError(
            "At least one observation is required."
        )

    x_mean = arithmetic_mean(x_values)
    y_mean = arithmetic_mean(y_values)

    return sum(
        (x - x_mean) * (y - y_mean)
        for x, y
        in zip(x_values, y_values)
    ) / len(x_values)


def correlation_coefficient(
    x_values,
    y_values,
) -> float:

    if len(x_values) != len(y_values):
        raise ValueError(
            "Data sets must have equal length."
        )

    if len(x_values) < 2:
        raise ValueError(
            "At least two observations are required."
        )

    x_mean = arithmetic_mean(x_values)
    y_mean = arithmetic_mean(y_values)

    numerator = sum(
        (x - x_mean) * (y - y_mean)
        for x, y
        in zip(x_values, y_values)
    )

    x_sum = sum(
        (x - x_mean) ** 2
        for x in x_values
    )

    y_sum = sum(
        (y - y_mean) ** 2
        for y in y_values
    )

    denominator = math.sqrt(
        x_sum * y_sum
    )

    if denominator == 0:
        raise ValueError(
            "Correlation is undefined for zero variance."
        )

    return numerator / denominator


# ============================================================
# PERCENTILES / QUARTILES
# ============================================================

def percentile(
    values,
    percent: float,
) -> float:

    if not values:
        raise ValueError(
            "At least one value is required."
        )

    if percent < 0 or percent > 100:
        raise ValueError(
            "Percentile must be between 0 and 100."
        )

    ordered = sorted(values)

    if len(ordered) == 1:
        return ordered[0]

    position = (
        percent / 100
        * (len(ordered) - 1)
    )

    lower = math.floor(position)
    upper = math.ceil(position)

    if lower == upper:
        return ordered[lower]

    fraction = position - lower

    return (
        ordered[lower]
        + fraction
        * (
            ordered[upper]
            - ordered[lower]
        )
    )


def first_quartile(
    values,
) -> float:

    return percentile(
        values,
        25,
    )


def third_quartile(
    values,
) -> float:

    return percentile(
        values,
        75,
    )


def interquartile_range(
    values,
) -> float:

    return (
        third_quartile(values)
        - first_quartile(values)
    )


# ============================================================
# Z-SCORE
# ============================================================

def z_score(
    value: float,
    mean: float,
    standard_deviation: float,
) -> float:

    if standard_deviation <= 0:
        raise ValueError(
            "Standard deviation must be positive."
        )

    return (
        value - mean
    ) / standard_deviation


# ============================================================
# FACTORIAL / COMBINATORICS
# ============================================================

def factorial(
    n: int,
) -> int:

    if n < 0:
        raise ValueError(
            "Factorial requires n >= 0."
        )

    if int(n) != n:
        raise ValueError(
            "Factorial requires an integer."
        )

    result = 1

    for value in range(
        2,
        int(n) + 1,
    ):
        result *= value

    return result


def permutations(
    n: int,
    r: int,
) -> int:

    if n < 0 or r < 0:
        raise ValueError(
            "n and r must be non-negative."
        )

    if r > n:
        raise ValueError(
            "r cannot exceed n."
        )

    return (
        factorial(n)
        // factorial(n - r)
    )


def combinations(
    n: int,
    r: int,
) -> int:

    if n < 0 or r < 0:
        raise ValueError(
            "n and r must be non-negative."
        )

    if r > n:
        raise ValueError(
            "r cannot exceed n."
        )

    return (
        factorial(n)
        // (
            factorial(r)
            * factorial(n - r)
        )
    )


# ============================================================
# BASIC PROBABILITY
# ============================================================

def probability_from_counts(
    favorable: float,
    total: float,
) -> float:

    if total <= 0:
        raise ValueError(
            "Total count must be positive."
        )

    if favorable < 0:
        raise ValueError(
            "Favorable count cannot be negative."
        )

    if favorable > total:
        raise ValueError(
            "Favorable count cannot exceed total."
        )

    return favorable / total


def probability_complement(
    probability: float,
) -> float:

    if probability < 0 or probability > 1:
        raise ValueError(
            "Probability must be between 0 and 1."
        )

    return 1 - probability


def probability_union_independent(
    probability_a: float,
    probability_b: float,
) -> float:

    validate_probability(
        probability_a
    )

    validate_probability(
        probability_b
    )

    return (
        probability_a
        + probability_b
        - probability_a * probability_b
    )


def probability_intersection_independent(
    probability_a: float,
    probability_b: float,
) -> float:

    validate_probability(
        probability_a
    )

    validate_probability(
        probability_b
    )

    return (
        probability_a
        * probability_b
    )


def conditional_probability(
    joint_probability: float,
    conditioning_probability: float,
) -> float:

    validate_probability(
        joint_probability
    )

    validate_probability(
        conditioning_probability
    )

    if conditioning_probability == 0:
        raise ValueError(
            "Conditioning probability cannot be zero."
        )

    return (
        joint_probability
        / conditioning_probability
    )


def bayes_probability(
    prior_probability: float,
    likelihood: float,
    evidence_probability: float,
) -> float:

    validate_probability(
        prior_probability
    )

    validate_probability(
        likelihood
    )

    validate_probability(
        evidence_probability
    )

    if evidence_probability == 0:
        raise ValueError(
            "Evidence probability cannot be zero."
        )

    return (
        prior_probability
        * likelihood
        / evidence_probability
    )


def validate_probability(
    probability: float,
) -> None:

    if probability < 0 or probability > 1:
        raise ValueError(
            "Probability must be between 0 and 1."
        )


# ============================================================
# BINOMIAL DISTRIBUTION
# ============================================================

def binomial_probability(
    n: int,
    k: int,
    probability: float,
) -> float:

    if n < 0 or k < 0:
        raise ValueError(
            "n and k must be non-negative."
        )

    if k > n:
        raise ValueError(
            "k cannot exceed n."
        )

    validate_probability(
        probability
    )

    return (
        combinations(n, k)
        * probability ** k
        * (1 - probability) ** (
            n - k
        )
    )


def binomial_mean(
    n: int,
    probability: float,
) -> float:

    validate_probability(
        probability
    )

    return (
        n * probability
    )


def binomial_variance(
    n: int,
    probability: float,
) -> float:

    validate_probability(
        probability
    )

    return (
        n
        * probability
        * (1 - probability)
    )


def binomial_standard_deviation(
    n: int,
    probability: float,
) -> float:

    return math.sqrt(
        binomial_variance(
            n,
            probability,
        )
    )


# ============================================================
# DISCRETE UNIFORM DISTRIBUTION
# ============================================================

def discrete_uniform_probability(
    lower: int,
    upper: int,
) -> float:

    if lower > upper:
        raise ValueError(
            "Lower bound cannot exceed upper bound."
        )

    return 1 / (
        upper - lower + 1
    )


# ============================================================
# CONTINUOUS UNIFORM DISTRIBUTION
# ============================================================

def uniform_probability(
    lower: float,
    upper: float,
    event_lower: float,
    event_upper: float,
) -> float:

    if lower >= upper:
        raise ValueError(
            "Lower bound must be less than upper bound."
        )

    if event_lower > event_upper:
        raise ValueError(
            "Event lower bound cannot exceed event upper bound."
        )

    overlap_lower = max(
        lower,
        event_lower,
    )

    overlap_upper = min(
        upper,
        event_upper,
    )

    if overlap_upper <= overlap_lower:
        return 0.0

    return (
        overlap_upper
        - overlap_lower
    ) / (
        upper - lower
    )


def uniform_mean(
    lower: float,
    upper: float,
) -> float:

    if lower >= upper:
        raise ValueError(
            "Lower bound must be less than upper bound."
        )

    return (
        lower + upper
    ) / 2


def uniform_variance(
    lower: float,
    upper: float,
) -> float:

    if lower >= upper:
        raise ValueError(
            "Lower bound must be less than upper bound."
        )

    return (
        (upper - lower) ** 2
        / 12
    )


# ============================================================
# NORMAL DISTRIBUTION
# ============================================================

def normal_pdf(
    value: float,
    mean: float,
    standard_deviation: float,
) -> float:

    if standard_deviation <= 0:
        raise ValueError(
            "Standard deviation must be positive."
        )

    coefficient = (
        1
        / (
            standard_deviation
            * math.sqrt(2 * math.pi)
        )
    )

    exponent = -0.5 * (
        (
            value - mean
        )
        / standard_deviation
    ) ** 2

    return (
        coefficient
        * math.exp(exponent)
    )


def normal_cdf(
    value: float,
    mean: float,
    standard_deviation: float,
) -> float:

    if standard_deviation <= 0:
        raise ValueError(
            "Standard deviation must be positive."
        )

    standardized = (
        value - mean
    ) / (
        standard_deviation
        * math.sqrt(2)
    )

    return 0.5 * (
        1
        + math.erf(standardized)
    )


# ============================================================
# STANDARD NORMAL DISTRIBUTION
# ============================================================

def standard_normal_pdf(
    value: float,
) -> float:

    return normal_pdf(
        value,
        0,
        1,
    )


def standard_normal_cdf(
    value: float,
) -> float:

    return normal_cdf(
        value,
        0,
        1,
    )


# ============================================================
# POISSON DISTRIBUTION
# ============================================================

def poisson_probability(
    events: int,
    rate: float,
) -> float:

    if events < 0:
        raise ValueError(
            "Number of events must be non-negative."
        )

    if rate < 0:
        raise ValueError(
            "Poisson rate must be non-negative."
        )

    return (
        math.exp(-rate)
        * rate ** events
        / factorial(events)
    )


def poisson_mean(
    rate: float,
) -> float:

    if rate < 0:
        raise ValueError(
            "Poisson rate must be non-negative."
        )

    return rate


def poisson_variance(
    rate: float,
) -> float:

    if rate < 0:
        raise ValueError(
            "Poisson rate must be non-negative."
        )

    return rate


# ============================================================
# STANDARD ERROR
# ============================================================

def standard_error(
    values,
) -> float:

    return (
        sample_standard_deviation(values)
        / math.sqrt(len(values))
    )


# ============================================================
# COEFFICIENT OF VARIATION
# ============================================================

def coefficient_of_variation(
    values,
) -> float:

    mean = arithmetic_mean(values)

    if mean == 0:
        raise ValueError(
            "Coefficient of variation is undefined for zero mean."
        )

    return (
        sample_standard_deviation(values)
        / abs(mean)
    )


# ============================================================
# ROOT-MEAN-SQUARE
# ============================================================

def root_mean_square(
    values,
) -> float:

    if not values:
        raise ValueError(
            "At least one value is required."
        )

    return math.sqrt(
        sum(
            value ** 2
            for value in values
        )
        / len(values)
    )
