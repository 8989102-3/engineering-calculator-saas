"""
Phase 5 Statistics and Probability calculator adapters.
"""

from backend.calculators.classical_mechanics.registry_adapter import (
    FunctionCalculator,
)

from backend.calculators.mathematics.statistics import (
    arithmetic_mean,
    weighted_mean,
    median,
    mode,
    data_range,
    population_variance,
    sample_variance,
    population_standard_deviation,
    sample_standard_deviation,
    covariance,
    population_covariance,
    correlation_coefficient,
    percentile,
    first_quartile,
    third_quartile,
    interquartile_range,
    z_score,
    factorial,
    permutations,
    combinations,
    probability_from_counts,
    probability_complement,
    probability_union_independent,
    probability_intersection_independent,
    conditional_probability,
    bayes_probability,
    binomial_probability,
    binomial_mean,
    binomial_variance,
    binomial_standard_deviation,
    discrete_uniform_probability,
    uniform_probability,
    uniform_mean,
    uniform_variance,
    normal_pdf,
    normal_cdf,
    standard_normal_pdf,
    standard_normal_cdf,
    poisson_probability,
    poisson_mean,
    poisson_variance,
    standard_error,
    coefficient_of_variation,
    root_mean_square,
)


CALCULATORS = [

    (
        "mathematics-arithmetic-mean",
        "Arithmetic Mean",
        arithmetic_mean,
    ),

    (
        "mathematics-weighted-mean",
        "Weighted Mean",
        weighted_mean,
    ),

    (
        "mathematics-median",
        "Median",
        median,
    ),

    (
        "mathematics-mode",
        "Mode",
        mode,
    ),

    (
        "mathematics-data-range",
        "Data Range",
        data_range,
    ),

    (
        "mathematics-population-variance",
        "Population Variance",
        population_variance,
    ),

    (
        "mathematics-sample-variance",
        "Sample Variance",
        sample_variance,
    ),

    (
        "mathematics-population-standard-deviation",
        "Population Standard Deviation",
        population_standard_deviation,
    ),

    (
        "mathematics-sample-standard-deviation",
        "Sample Standard Deviation",
        sample_standard_deviation,
    ),

    (
        "mathematics-covariance",
        "Covariance",
        covariance,
    ),

    (
        "mathematics-population-covariance",
        "Population Covariance",
        population_covariance,
    ),

    (
        "mathematics-correlation-coefficient",
        "Correlation Coefficient",
        correlation_coefficient,
    ),

    (
        "mathematics-percentile",
        "Percentile",
        percentile,
    ),

    (
        "mathematics-first-quartile",
        "First Quartile",
        first_quartile,
    ),

    (
        "mathematics-third-quartile",
        "Third Quartile",
        third_quartile,
    ),

    (
        "mathematics-interquartile-range",
        "Interquartile Range",
        interquartile_range,
    ),

    (
        "mathematics-z-score",
        "Z Score",
        z_score,
    ),

    (
        "mathematics-factorial",
        "Factorial",
        factorial,
    ),

    (
        "mathematics-permutations",
        "Permutations",
        permutations,
    ),

    (
        "mathematics-combinations",
        "Combinations",
        combinations,
    ),

    (
        "mathematics-probability-from-counts",
        "Probability From Counts",
        probability_from_counts,
    ),

    (
        "mathematics-probability-complement",
        "Probability Complement",
        probability_complement,
    ),

    (
        "mathematics-probability-union-independent",
        "Independent Probability Union",
        probability_union_independent,
    ),

    (
        "mathematics-probability-intersection-independent",
        "Independent Probability Intersection",
        probability_intersection_independent,
    ),

    (
        "mathematics-conditional-probability",
        "Conditional Probability",
        conditional_probability,
    ),

    (
        "mathematics-bayes-probability",
        "Bayes Probability",
        bayes_probability,
    ),

    (
        "mathematics-binomial-probability",
        "Binomial Probability",
        binomial_probability,
    ),

    (
        "mathematics-binomial-mean",
        "Binomial Mean",
        binomial_mean,
    ),

    (
        "mathematics-binomial-variance",
        "Binomial Variance",
        binomial_variance,
    ),

    (
        "mathematics-binomial-standard-deviation",
        "Binomial Standard Deviation",
        binomial_standard_deviation,
    ),

    (
        "mathematics-discrete-uniform-probability",
        "Discrete Uniform Probability",
        discrete_uniform_probability,
    ),

    (
        "mathematics-uniform-probability",
        "Uniform Probability",
        uniform_probability,
    ),

    (
        "mathematics-uniform-mean",
        "Uniform Mean",
        uniform_mean,
    ),

    (
        "mathematics-uniform-variance",
        "Uniform Variance",
        uniform_variance,
    ),

    (
        "mathematics-normal-pdf",
        "Normal PDF",
        normal_pdf,
    ),

    (
        "mathematics-normal-cdf",
        "Normal CDF",
        normal_cdf,
    ),

    (
        "mathematics-standard-normal-pdf",
        "Standard Normal PDF",
        standard_normal_pdf,
    ),

    (
        "mathematics-standard-normal-cdf",
        "Standard Normal CDF",
        standard_normal_cdf,
    ),

    (
        "mathematics-poisson-probability",
        "Poisson Probability",
        poisson_probability,
    ),

    (
        "mathematics-poisson-mean",
        "Poisson Mean",
        poisson_mean,
    ),

    (
        "mathematics-poisson-variance",
        "Poisson Variance",
        poisson_variance,
    ),

    (
        "mathematics-standard-error",
        "Standard Error",
        standard_error,
    ),

    (
        "mathematics-coefficient-of-variation",
        "Coefficient Of Variation",
        coefficient_of_variation,
    ),

    (
        "mathematics-root-mean-square",
        "Root Mean Square",
        root_mean_square,
    ),
]


def register_statistics_calculators(
    registry,
):

    registered = []

    for (
        calculator_id,
        name,
        function,
    ) in CALCULATORS:

        calculator = FunctionCalculator(
            calculator_id,
            name,
            "Mathematics",
            (
                "Mathematics — Statistics & "
                "Probability: "
                + name
                + "."
            ),
            function,
        )

        if calculator_id in registry._calculators:

            registry._calculators[
                calculator_id
            ] = calculator

        else:

            registry.register(
                calculator
            )

        registered.append(
            calculator_id
        )

    return registered
