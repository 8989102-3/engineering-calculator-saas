"""
REGALIA Mathematics Foundation
Phase 6 — Linear Algebra.

Pure-Python reusable matrix and vector mathematics.

The implementation intentionally avoids external numerical
libraries so the same mathematical foundation can be reused
by physics and engineering calculators.
"""

import math


# ============================================================
# VALIDATION HELPERS
# ============================================================

def _validate_vector(
    vector,
):

    if not isinstance(
        vector,
        (list, tuple),
    ):

        raise TypeError(
            "Vector must be a list or tuple."
        )

    if len(vector) == 0:

        raise ValueError(
            "Vector cannot be empty."
        )


def _validate_matrix(
    matrix,
):

    if not isinstance(
        matrix,
        (list, tuple),
    ):

        raise TypeError(
            "Matrix must be a list or tuple."
        )

    if len(matrix) == 0:

        raise ValueError(
            "Matrix cannot be empty."
        )

    if not all(
        isinstance(
            row,
            (list, tuple),
        )
        for row in matrix
    ):

        raise TypeError(
            "Matrix rows must be lists or tuples."
        )

    columns = len(matrix[0])

    if columns == 0:

        raise ValueError(
            "Matrix rows cannot be empty."
        )

    if not all(
        len(row) == columns
        for row in matrix
    ):

        raise ValueError(
            "Matrix must be rectangular."
        )


def matrix_shape(
    matrix,
) -> tuple:

    _validate_matrix(matrix)

    return (
        len(matrix),
        len(matrix[0]),
    )


def is_square_matrix(
    matrix,
) -> bool:

    rows, columns = matrix_shape(
        matrix
    )

    return rows == columns


# ============================================================
# VECTOR OPERATIONS
# ============================================================

def vector_add(
    a,
    b,
):

    _validate_vector(a)
    _validate_vector(b)

    if len(a) != len(b):

        raise ValueError(
            "Vectors must have equal length."
        )

    return [
        x + y
        for x, y in zip(a, b)
    ]


def vector_subtract(
    a,
    b,
):

    _validate_vector(a)
    _validate_vector(b)

    if len(a) != len(b):

        raise ValueError(
            "Vectors must have equal length."
        )

    return [
        x - y
        for x, y in zip(a, b)
    ]


def scalar_multiply_vector(
    scalar,
    vector,
):

    _validate_vector(vector)

    return [
        scalar * value
        for value in vector
    ]


def dot_product(
    a,
    b,
) -> float:

    _validate_vector(a)
    _validate_vector(b)

    if len(a) != len(b):

        raise ValueError(
            "Vectors must have equal length."
        )

    return sum(
        x * y
        for x, y in zip(a, b)
    )


def vector_magnitude(
    vector,
) -> float:

    _validate_vector(vector)

    return math.sqrt(
        sum(
            value ** 2
            for value in vector
        )
    )


def unit_vector(
    vector,
):

    magnitude = vector_magnitude(
        vector
    )

    if magnitude == 0:

        raise ValueError(
            "Zero vector has no unit vector."
        )

    return [
        value / magnitude
        for value in vector
    ]


def vector_projection(
    vector,
    onto,
):

    _validate_vector(vector)
    _validate_vector(onto)

    if len(vector) != len(onto):

        raise ValueError(
            "Vectors must have equal length."
        )

    denominator = dot_product(
        onto,
        onto,
    )

    if denominator == 0:

        raise ValueError(
            "Cannot project onto zero vector."
        )

    scale = (
        dot_product(
            vector,
            onto,
        )
        / denominator
    )

    return scalar_multiply_vector(
        scale,
        onto,
    )


def vector_angle(
    a,
    b,
) -> float:

    _validate_vector(a)
    _validate_vector(b)

    denominator = (
        vector_magnitude(a)
        * vector_magnitude(b)
    )

    if denominator == 0:

        raise ValueError(
            "Angle involving zero vector is undefined."
        )

    value = (
        dot_product(a, b)
        / denominator
    )

    value = max(
        -1.0,
        min(1.0, value),
    )

    return math.acos(value)


# ============================================================
# CROSS PRODUCT
# ============================================================

def cross_product_3d(
    a,
    b,
):

    if len(a) != 3 or len(b) != 3:

        raise ValueError(
            "Cross product requires 3D vectors."
        )

    return [
        a[1] * b[2]
        - a[2] * b[1],

        a[2] * b[0]
        - a[0] * b[2],

        a[0] * b[1]
        - a[1] * b[0],
    ]


# ============================================================
# MATRIX CREATION
# ============================================================

def zero_matrix(
    rows: int,
    columns: int,
):

    if rows < 1 or columns < 1:

        raise ValueError(
            "Matrix dimensions must be positive."
        )

    return [
        [0 for _ in range(columns)]
        for _ in range(rows)
    ]


def identity_matrix(
    size: int,
):

    if size < 1:

        raise ValueError(
            "Matrix size must be positive."
        )

    return [
        [
            1 if i == j else 0
            for j in range(size)
        ]
        for i in range(size)
    ]


# ============================================================
# MATRIX BASIC OPERATIONS
# ============================================================

def matrix_add(
    a,
    b,
):

    _validate_matrix(a)
    _validate_matrix(b)

    if matrix_shape(a) != matrix_shape(b):

        raise ValueError(
            "Matrices must have equal dimensions."
        )

    return [
        [
            x + y
            for x, y in zip(
                row_a,
                row_b,
            )
        ]
        for row_a, row_b
        in zip(a, b)
    ]


def matrix_subtract(
    a,
    b,
):

    _validate_matrix(a)
    _validate_matrix(b)

    if matrix_shape(a) != matrix_shape(b):

        raise ValueError(
            "Matrices must have equal dimensions."
        )

    return [
        [
            x - y
            for x, y in zip(
                row_a,
                row_b,
            )
        ]
        for row_a, row_b
        in zip(a, b)
    ]


def scalar_multiply_matrix(
    scalar,
    matrix,
):

    _validate_matrix(matrix)

    return [
        [
            scalar * value
            for value in row
        ]
        for row in matrix
    ]


def transpose(
    matrix,
):

    _validate_matrix(matrix)

    return [
        list(column)
        for column
        in zip(*matrix)
    ]


# ============================================================
# MATRIX MULTIPLICATION
# ============================================================

def matrix_multiply(
    a,
    b,
):

    _validate_matrix(a)
    _validate_matrix(b)

    rows_a, columns_a = matrix_shape(a)
    rows_b, columns_b = matrix_shape(b)

    if columns_a != rows_b:

        raise ValueError(
            "Inner matrix dimensions must agree."
        )

    return [
        [
            sum(
                a[i][k] * b[k][j]
                for k in range(columns_a)
            )
            for j in range(columns_b)
        ]
        for i in range(rows_a)
    ]


def matrix_vector_multiply(
    matrix,
    vector,
):

    _validate_matrix(matrix)
    _validate_vector(vector)

    rows, columns = matrix_shape(
        matrix
    )

    if columns != len(vector):

        raise ValueError(
            "Matrix columns must equal vector length."
        )

    return [
        sum(
            matrix[i][j] * vector[j]
            for j in range(columns)
        )
        for i in range(rows)
    ]


# ============================================================
# DETERMINANT
# ============================================================

def determinant(
    matrix,
) -> float:

    _validate_matrix(matrix)

    if not is_square_matrix(matrix):

        raise ValueError(
            "Determinant requires a square matrix."
        )

    n = len(matrix)

    if n == 1:

        return matrix[0][0]

    if n == 2:

        return (
            matrix[0][0] * matrix[1][1]
            - matrix[0][1] * matrix[1][0]
        )

    result = 0

    for column in range(n):

        minor = [
            [
                matrix[i][j]
                for j in range(n)
                if j != column
            ]
            for i in range(1, n)
        ]

        sign = (
            1
            if column % 2 == 0
            else -1
        )

        result += (
            sign
            * matrix[0][column]
            * determinant(minor)
        )

    return result


# ============================================================
# MINOR / COFACTOR
# ============================================================

def matrix_minor(
    matrix,
    row,
    column,
):

    _validate_matrix(matrix)

    if not is_square_matrix(matrix):

        raise ValueError(
            "Minor requires a square matrix."
        )

    n = len(matrix)

    if n == 1:

        return 1

    return [
        [
            matrix[i][j]
            for j in range(n)
            if j != column
        ]
        for i in range(n)
        if i != row
    ]


def cofactor(
    matrix,
    row,
    column,
):

    minor = matrix_minor(
        matrix,
        row,
        column,
    )

    sign = (
        1
        if (row + column) % 2 == 0
        else -1
    )

    return (
        sign
        * determinant(minor)
    )


def cofactor_matrix(
    matrix,
):

    _validate_matrix(matrix)

    if not is_square_matrix(matrix):

        raise ValueError(
            "Cofactor matrix requires a square matrix."
        )

    n = len(matrix)

    return [
        [
            cofactor(
                matrix,
                i,
                j,
            )
            for j in range(n)
        ]
        for i in range(n)
    ]


# ============================================================
# ADJUGATE
# ============================================================

def adjugate(
    matrix,
):

    return transpose(
        cofactor_matrix(matrix)
    )


# ============================================================
# MATRIX INVERSE
# ============================================================

def matrix_inverse(
    matrix,
):

    _validate_matrix(matrix)

    if not is_square_matrix(matrix):

        raise ValueError(
            "Inverse requires a square matrix."
        )

    det = determinant(matrix)

    if abs(det) < 1e-14:

        raise ValueError(
            "Matrix is singular and has no inverse."
        )

    adj = adjugate(matrix)

    return [
        [
            adj[i][j] / det
            for j in range(len(adj))
        ]
        for i in range(len(adj))
    ]


# ============================================================
# TRACE
# ============================================================

def trace(
    matrix,
) -> float:

    _validate_matrix(matrix)

    if not is_square_matrix(matrix):

        raise ValueError(
            "Trace requires a square matrix."
        )

    return sum(
        matrix[i][i]
        for i in range(len(matrix))
    )


# ============================================================
# RANK
# ============================================================

def matrix_rank(
    matrix,
    tolerance: float = 1e-12,
) -> int:

    _validate_matrix(matrix)

    a = [
        [
            float(value)
            for value in row
        ]
        for row in matrix
    ]

    rows = len(a)
    columns = len(a[0])

    rank = 0

    for column in range(columns):

        pivot = None

        for row in range(
            rank,
            rows,
        ):

            if abs(
                a[row][column]
            ) > tolerance:

                pivot = row
                break

        if pivot is None:

            continue

        a[rank], a[pivot] = (
            a[pivot],
            a[rank],
        )

        pivot_value = (
            a[rank][column]
        )

        a[rank] = [
            value / pivot_value
            for value in a[rank]
        ]

        for row in range(rows):

            if row == rank:
                continue

            factor = (
                a[row][column]
            )

            if abs(factor) <= tolerance:
                continue

            a[row] = [
                a[row][j]
                - factor * a[rank][j]
                for j in range(columns)
            ]

        rank += 1

        if rank == rows:
            break

    return rank


# ============================================================
# GAUSSIAN ELIMINATION
# ============================================================

def solve_linear_system(
    matrix,
    vector,
):

    _validate_matrix(matrix)
    _validate_vector(vector)

    rows, columns = matrix_shape(
        matrix
    )

    if rows != columns:

        raise ValueError(
            "System matrix must be square."
        )

    if len(vector) != rows:

        raise ValueError(
            "Vector length must match matrix size."
        )

    augmented = [
        [
            float(matrix[i][j])
            for j in range(columns)
        ]
        + [float(vector[i])]
        for i in range(rows)
    ]

    for column in range(columns):

        pivot = max(
            range(
                column,
                rows,
            ),
            key=lambda row:
                abs(
                    augmented[row][column]
                ),
        )

        if abs(
            augmented[pivot][column]
        ) < 1e-14:

            raise ValueError(
                "Linear system has no unique solution."
            )

        augmented[column], augmented[pivot] = (
            augmented[pivot],
            augmented[column],
        )

        pivot_value = (
            augmented[column][column]
        )

        augmented[column] = [
            value / pivot_value
            for value in augmented[column]
        ]

        for row in range(rows):

            if row == column:
                continue

            factor = (
                augmented[row][column]
            )

            augmented[row] = [
                augmented[row][j]
                - factor * augmented[column][j]
                for j in range(columns + 1)
            ]

    return [
        augmented[i][columns]
        for i in range(rows)
    ]


# ============================================================
# EIGENVALUES — 2x2
# ============================================================

def eigenvalues_2x2(
    matrix,
):

    _validate_matrix(matrix)

    if matrix_shape(matrix) != (2, 2):

        raise ValueError(
            "This function requires a 2x2 matrix."
        )

    a, b = matrix[0]
    c, d = matrix[1]

    tr = a + d
    det = (
        a * d
        - b * c
    )

    discriminant = (
        tr ** 2
        - 4 * det
    )

    if discriminant >= 0:

        root = math.sqrt(
            discriminant
        )

        return [
            (tr + root) / 2,
            (tr - root) / 2,
        ]

    root = math.sqrt(
        -discriminant
    )

    return [
        complex(
            tr / 2,
            root / 2,
        ),
        complex(
            tr / 2,
            -root / 2,
        ),
    ]


# ============================================================
# MATRIX NORMS
# ============================================================

def frobenius_norm(
    matrix,
) -> float:

    _validate_matrix(matrix)

    return math.sqrt(
        sum(
            value ** 2
            for row in matrix
            for value in row
        )
    )


def vector_norm(
    vector,
    p: float = 2,
) -> float:

    _validate_vector(vector)

    if p <= 0:

        raise ValueError(
            "Norm order must be positive."
        )

    return (
        sum(
            abs(value) ** p
            for value in vector
        )
        ** (1 / p)
    )


# ============================================================
# MATRIX CONDITION / SYMMETRY HELPERS
# ============================================================

def is_symmetric(
    matrix,
) -> bool:

    _validate_matrix(matrix)

    if not is_square_matrix(matrix):

        return False

    transposed = transpose(
        matrix
    )

    return all(
        matrix[i][j] == transposed[i][j]
        for i in range(len(matrix))
        for j in range(len(matrix))
    )


# ============================================================
# OUTER PRODUCT
# ============================================================

def outer_product(
    a,
    b,
):

    _validate_vector(a)
    _validate_vector(b)

    return [
        [
            x * y
            for y in b
        ]
        for x in a
    ]
