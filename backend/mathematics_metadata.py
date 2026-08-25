
"""
Metadata for Regalia Mathematics calculators.
"""

CALCULATOR_METADATA = {

    "mathematics-addition": {
        "inputs": {
            "a": {
                "type": "number",
                "label": "First Number",
                "required": True,
            },
            "b": {
                "type": "number",
                "label": "Second Number",
                "required": True,
            },
        },
        "outputs": {
            "result": {
                "label": "Sum",
                "unit": "",
            },
        },
    },

    "mathematics-subtraction": {
        "inputs": {
            "a": {
                "type": "number",
                "label": "First Number",
                "required": True,
            },
            "b": {
                "type": "number",
                "label": "Second Number",
                "required": True,
            },
        },
        "outputs": {
            "result": {
                "label": "Difference",
                "unit": "",
            },
        },
    },

    "mathematics-multiplication": {
        "inputs": {
            "a": {
                "type": "number",
                "label": "First Number",
                "required": True,
            },
            "b": {
                "type": "number",
                "label": "Second Number",
                "required": True,
            },
        },
        "outputs": {
            "result": {
                "label": "Product",
                "unit": "",
            },
        },
    },

    "mathematics-division": {
        "inputs": {
            "a": {
                "type": "number",
                "label": "Numerator",
                "required": True,
            },
            "b": {
                "type": "number",
                "label": "Denominator",
                "required": True,
            },
        },
        "outputs": {
            "result": {
                "label": "Quotient",
                "unit": "",
            },
        },
    },

    "mathematics-power": {
        "inputs": {
            "base": {
                "type": "number",
                "label": "Base",
                "required": True,
            },
            "exponent": {
                "type": "number",
                "label": "Exponent",
                "required": True,
            },
        },
        "outputs": {
            "result": {
                "label": "Power",
                "unit": "",
            },
        },
    },

    "mathematics-square-root": {
        "inputs": {
            "value": {
                "type": "number",
                "label": "Value",
                "required": True,
                "minimum": 0,
            },
        },
        "outputs": {
            "result": {
                "label": "Square Root",
                "unit": "",
            },
        },
    },

    "mathematics-nth-root": {
        "inputs": {
            "value": {
                "type": "number",
                "label": "Value",
                "required": True,
            },
            "degree": {
                "type": "number",
                "label": "Root Degree",
                "required": True,
            },
        },
        "outputs": {
            "result": {
                "label": "Nth Root",
                "unit": "",
            },
        },
    },

    "mathematics-absolute-value": {
        "inputs": {
            "value": {
                "type": "number",
                "label": "Value",
                "required": True,
            },
        },
        "outputs": {
            "result": {
                "label": "Absolute Value",
                "unit": "",
            },
        },
    },

    "mathematics-natural-logarithm": {
        "inputs": {
            "value": {
                "type": "number",
                "label": "Value",
                "required": True,
                "minimum": 0,
            },
        },
        "outputs": {
            "result": {
                "label": "Natural Logarithm",
                "unit": "",
            },
        },
    },

    "mathematics-common-logarithm": {
        "inputs": {
            "value": {
                "type": "number",
                "label": "Value",
                "required": True,
                "minimum": 0,
            },
        },
        "outputs": {
            "result": {
                "label": "Common Logarithm",
                "unit": "",
            },
        },
    },

    "mathematics-logarithm": {
        "inputs": {
            "value": {
                "type": "number",
                "label": "Value",
                "required": True,
            },
            "base": {
                "type": "number",
                "label": "Base",
                "required": True,
            },
        },
        "outputs": {
            "result": {
                "label": "Logarithm",
                "unit": "",
            },
        },
    },

    "mathematics-exponential": {
        "inputs": {
            "value": {
                "type": "number",
                "label": "Exponent",
                "required": True,
            },
        },
        "outputs": {
            "result": {
                "label": "Exponential",
                "unit": "",
            },
        },
    },

    "mathematics-sine": {
        "inputs": {
            "angle": {
                "type": "number",
                "label": "Angle (radians)",
                "required": True,
            },
        },
        "outputs": {
            "result": {
                "label": "Sine",
                "unit": "",
            },
        },
    },

    "mathematics-cosine": {
        "inputs": {
            "angle": {
                "type": "number",
                "label": "Angle (radians)",
                "required": True,
            },
        },
        "outputs": {
            "result": {
                "label": "Cosine",
                "unit": "",
            },
        },
    },

    "mathematics-tangent": {
        "inputs": {
            "angle": {
                "type": "number",
                "label": "Angle (radians)",
                "required": True,
            },
        },
        "outputs": {
            "result": {
                "label": "Tangent",
                "unit": "",
            },
        },
    },

    "mathematics-inverse-sine": {
        "inputs": {
            "value": {
                "type": "number",
                "label": "Value",
                "required": True,
                "minimum": -1,
                "maximum": 1,
            },
        },
        "outputs": {
            "result": {
                "label": "Inverse Sine",
                "unit": "rad",
            },
        },
    },

    "mathematics-inverse-cosine": {
        "inputs": {
            "value": {
                "type": "number",
                "label": "Value",
                "required": True,
                "minimum": -1,
                "maximum": 1,
            },
        },
        "outputs": {
            "result": {
                "label": "Inverse Cosine",
                "unit": "rad",
            },
        },
    },

    "mathematics-inverse-tangent": {
        "inputs": {
            "value": {
                "type": "number",
                "label": "Value",
                "required": True,
            },
        },
        "outputs": {
            "result": {
                "label": "Inverse Tangent",
                "unit": "rad",
            },
        },
    },

    "mathematics-degrees-to-radians": {
        "inputs": {
            "degrees": {
                "type": "number",
                "label": "Degrees",
                "required": True,
            },
        },
        "outputs": {
            "result": {
                "label": "Radians",
                "unit": "rad",
            },
        },
    },

    "mathematics-radians-to-degrees": {
        "inputs": {
            "radians": {
                "type": "number",
                "label": "Radians",
                "required": True,
            },
        },
        "outputs": {
            "result": {
                "label": "Degrees",
                "unit": "deg",
            },
        },
    },

    "mathematics-vector-addition": {
        "inputs": {
            "a": {
                "type": "vector2_list",
                "label": "Vector A",
                "required": True,
            },
            "b": {
                "type": "vector2_list",
                "label": "Vector B",
                "required": True,
            },
        },
        "outputs": {
            "result": {
                "label": "Vector Sum",
                "unit": "",
            },
        },
    },

    "mathematics-vector-subtraction": {
        "inputs": {
            "a": {
                "type": "vector2_list",
                "label": "Vector A",
                "required": True,
            },
            "b": {
                "type": "vector2_list",
                "label": "Vector B",
                "required": True,
            },
        },
        "outputs": {
            "result": {
                "label": "Vector Difference",
                "unit": "",
            },
        },
    },

    "mathematics-vector-dot-product": {
        "inputs": {
            "a": {
                "type": "vector2_list",
                "label": "Vector A",
                "required": True,
            },
            "b": {
                "type": "vector2_list",
                "label": "Vector B",
                "required": True,
            },
        },
        "outputs": {
            "result": {
                "label": "Dot Product",
                "unit": "",
            },
        },
    },

    "mathematics-vector-magnitude": {
        "inputs": {
            "vector": {
                "type": "vector2_list",
                "label": "Vector",
                "required": True,
            },
        },
        "outputs": {
            "result": {
                "label": "Magnitude",
                "unit": "",
            },
        },
    },

    "mathematics-unit-vector": {
        "inputs": {
            "vector": {
                "type": "vector2_list",
                "label": "Vector",
                "required": True,
            },
        },
        "outputs": {
            "result": {
                "label": "Unit Vector",
                "unit": "",
            },
        },
    },

    "mathematics-circle-area": {
        "inputs": {
            "radius": {
                "type": "number",
                "label": "Radius",
                "required": True,
                "minimum": 0,
            },
        },
        "outputs": {
            "result": {
                "label": "Area",
                "unit": "",
            },
        },
    },

    "mathematics-circle-circumference": {
        "inputs": {
            "radius": {
                "type": "number",
                "label": "Radius",
                "required": True,
                "minimum": 0,
            },
        },
        "outputs": {
            "result": {
                "label": "Circumference",
                "unit": "",
            },
        },
    },

    "mathematics-rectangle-area": {
        "inputs": {
            "length": {
                "type": "number",
                "label": "Length",
                "required": True,
            },
            "width": {
                "type": "number",
                "label": "Width",
                "required": True,
            },
        },
        "outputs": {
            "result": {
                "label": "Area",
                "unit": "",
            },
        },
    },

    "mathematics-triangle-area": {
        "inputs": {
            "base": {
                "type": "number",
                "label": "Base",
                "required": True,
            },
            "height": {
                "type": "number",
                "label": "Height",
                "required": True,
            },
        },
        "outputs": {
            "result": {
                "label": "Area",
                "unit": "",
            },
        },
    },

    "mathematics-sphere-volume": {
        "inputs": {
            "radius": {
                "type": "number",
                "label": "Radius",
                "required": True,
                "minimum": 0,
            },
        },
        "outputs": {
            "result": {
                "label": "Volume",
                "unit": "",
            },
        },
    },

    "mathematics-sphere-surface-area": {
        "inputs": {
            "radius": {
                "type": "number",
                "label": "Radius",
                "required": True,
                "minimum": 0,
            },
        },
        "outputs": {
            "result": {
                "label": "Surface Area",
                "unit": "",
            },
        },
    },
}
