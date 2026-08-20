
const form =
    document.getElementById(
        "reynolds-form"
    );


const resultSection =
    document.getElementById(
        "result"
    );


const errorSection =
    document.getElementById(
        "error"
    );


const reynoldsNumberElement =
    document.getElementById(
        "reynolds-number"
    );


const flowRegimeElement =
    document.getElementById(
        "flow-regime"
    );


const formulaElement =
    document.getElementById(
        "formula"
    );


const siValuesElement =
    document.getElementById(
        "si-values"
    );


form.addEventListener(
    "submit",
    async (event) => {

        event.preventDefault();


        resultSection.classList.add(
            "hidden"
        );

        errorSection.classList.add(
            "hidden"
        );


        const density =
            Number(
                document.getElementById(
                    "density"
                ).value
            );


        const velocity =
            Number(
                document.getElementById(
                    "velocity"
                ).value
            );


        const diameter =
            Number(
                document.getElementById(
                    "diameter"
                ).value
            );


        const dynamicViscosity =
            Number(
                document.getElementById(
                    "dynamic-viscosity"
                ).value
            );


        const densityUnit =
            document.getElementById(
                "density-unit"
            ).value;


        const velocityUnit =
            document.getElementById(
                "velocity-unit"
            ).value;


        const diameterUnit =
            document.getElementById(
                "diameter-unit"
            ).value;


        const dynamicViscosityUnit =
            document.getElementById(
                "dynamic-viscosity-unit"
            ).value;


        try {

            const response =
                await fetch(
                    "/api/calculators/reynolds",
                    {

                        method: "POST",

                        headers: {
                            "Content-Type":
                                "application/json"
                        },

                        body: JSON.stringify({

                            density:
                                density,

                            velocity:
                                velocity,

                            diameter:
                                diameter,

                            dynamic_viscosity:
                                dynamicViscosity,

                            density_unit:
                                densityUnit,

                            velocity_unit:
                                velocityUnit,

                            diameter_unit:
                                diameterUnit,

                            dynamic_viscosity_unit:
                                dynamicViscosityUnit
                        })
                    }
                );


            const data =
                await response.json();


            if (!response.ok) {

                throw new Error(
                    data.detail ||
                    "Calculation failed."
                );
            }


            const result =
                data.result;


            reynoldsNumberElement.textContent =
                result.reynolds_number
                    .toFixed(4);


            flowRegimeElement.textContent =
                result.flow_regime;


            formulaElement.textContent =
                result.formula;


            const si =
                result.si_values;


            siValuesElement.innerHTML = `

                <p>
                    Density:
                    ${si.density} kg/m³
                </p>

                <p>
                    Velocity:
                    ${si.velocity} m/s
                </p>

                <p>
                    Diameter:
                    ${si.diameter} m
                </p>

                <p>
                    Dynamic viscosity:
                    ${si.dynamic_viscosity} Pa·s
                </p>

            `;


            resultSection.classList.remove(
                "hidden"
            );

        }

        catch (error) {

            errorSection.textContent =
                error.message;

            errorSection.classList.remove(
                "hidden"
            );
        }
    }
);
