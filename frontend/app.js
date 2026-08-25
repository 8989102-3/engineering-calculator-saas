
const API_BASE = "";

let calculators = [];

let currentCalculator = null;

let currentMetadata = null;

let authToken =
    localStorage.getItem(
        "engineering_calculator_token"
    );


const $ = (id) =>
    document.getElementById(id);


// ============================================================
// INITIALIZATION
// ============================================================

document.addEventListener(
    "DOMContentLoaded",
    async () => {

        setupEventListeners();

        await checkApiHealth();

        await loadCalculators();

        await restoreAuthentication();

    }
);


// ============================================================
// EVENT LISTENERS
// ============================================================

function setupEventListeners() {

    $("login-form")
        .addEventListener(
            "submit",
            handleLogin
        );


    $("register-form")
        .addEventListener(
            "submit",
            handleRegister
        );


    $("logout-button")
        .addEventListener(
            "click",
            logout
        );


    $("calculator-search")
        .addEventListener(
            "input",
            filterCalculators
        );


    $("category-filter")
        .addEventListener(
            "change",
            filterCalculators
        );


    $("calculator-select")
        .addEventListener(
            "change",
            handleCalculatorSelection
        );


    $("calculate-button")
        .addEventListener(
            "click",
            calculate
        );


    $("copy-results-button")
        .addEventListener(
            "click",
            copyResults
        );


    $("clear-history-button")
        .addEventListener(
            "click",
            clearHistory
        );

}


// ============================================================
// API HEALTH
// ============================================================

async function checkApiHealth() {

    const status =
        $("api-status");


    try {

        const response =
            await fetch(
                `${API_BASE}/api/health`
            );


        if (!response.ok) {

            throw new Error(
                "API unavailable"
            );

        }


        status.textContent =
            "API: online";


    } catch (error) {

        status.textContent =
            "API: offline";

    }

}


// ============================================================
// AUTHENTICATION
// ============================================================

async function handleLogin(
    event
) {

    event.preventDefault();


    const email =
        $("login-email")
        .value
        .trim();


    const password =
        $("login-password")
        .value;


    setMessage(
        "login-message",
        ""
    );


    try {

        const response =
            await fetch(
                `${API_BASE}/api/auth/login`,
                {

                    method:
                        "POST",

                    headers: {

                        "Content-Type":
                            "application/json",

                    },

                    body:
                        JSON.stringify({

                            email,

                            password,

                        }),

                }
            );


        const data =
            await response.json();


        if (!response.ok) {

            throw new Error(
                data.detail
                ||
                "Login failed."
            );

        }


        saveToken(
            data.access_token
        );


        $("login-password")
            .value = "";


        setMessage(
            "login-message",
            "Signed in successfully."
        );


        await restoreAuthentication();


    } catch (error) {

        setMessage(
            "login-message",
            error.message,
            true
        );

    }

}


async function handleRegister(
    event
) {

    event.preventDefault();


    const email =
        $("register-email")
        .value
        .trim();


    const password =
        $("register-password")
        .value;


    setMessage(
        "register-message",
        ""
    );


    try {

        const response =
            await fetch(
                `${API_BASE}/api/auth/register`,
                {

                    method:
                        "POST",

                    headers: {

                        "Content-Type":
                            "application/json",

                    },

                    body:
                        JSON.stringify({

                            email,

                            password,

                        }),

                }
            );


        const data =
            await response.json();


        if (!response.ok) {

            throw new Error(
                data.detail
                ||
                "Registration failed."
            );

        }


        saveToken(
            data.access_token
        );


        $("register-password")
            .value = "";


        setMessage(
            "register-message",
            "Account created successfully."
        );


        await restoreAuthentication();


    } catch (error) {

        setMessage(
            "register-message",
            error.message,
            true
        );

    }

}


function saveToken(
    token
) {

    authToken =
        token;


    localStorage.setItem(

        "engineering_calculator_token",

        token

    );

}


function clearToken() {

    authToken =
        null;


    localStorage.removeItem(
        "engineering_calculator_token"
    );

}


async function restoreAuthentication() {

    if (!authToken) {

        showAnonymousState();

        return;

    }


    try {

        const response =
            await fetch(
                `${API_BASE}/api/auth/me`,
                {

                    headers:
                        authHeaders(),

                }
            );


        if (!response.ok) {

            throw new Error(
                "Authentication expired."
            );

        }


        const user =
            await response.json();


        showAuthenticatedState(
            user
        );


        await loadHistory();


    } catch (error) {

        clearToken();

        showAnonymousState();

    }

}


function authHeaders() {

    return authToken

        ? {

            Authorization:
                `Bearer ${authToken}`,

        }

        : {};

}


function showAuthenticatedState(
    user
) {

    $("auth-forms")
        .classList
        .add(
            "hidden"
        );


    $("user-panel")
        .classList
        .remove(
            "hidden"
        );


    $("history-section")
        .classList
        .remove(
            "hidden"
        );


    $("user-email")
        .textContent =
        user.email;


    if (user.is_premium) {

        $("premium-badge")
            .classList
            .remove(
                "hidden"
            );

    } else {

        $("premium-badge")
            .classList
            .add(
                "hidden"
            );

    }


    updateUsage(
        user.usage
    );

}


function showAnonymousState() {

    $("auth-forms")
        .classList
        .remove(
            "hidden"
        );


    $("user-panel")
        .classList
        .add(
            "hidden"
        );


    $("history-section")
        .classList
        .add(
            "hidden"
        );

}


function updateUsage(
    usage
) {

    if (!usage) {

        $("usage-display")
            .textContent =
            "Usage unavailable.";

        return;

    }


    $("usage-display")
        .textContent =

        `Usage: ${usage.used} / `
        +
        `${usage.limit} `
        +
        `${usage.period}`;


}


async function logout() {

    clearToken();

    showAnonymousState();

    $("history-list")
        .innerHTML = "";

    $("history-empty")
        .classList
        .remove(
            "hidden"
        );

}


// ============================================================
// CALCULATORS
// ============================================================

async function loadCalculators() {

    try {

        const response =
            await fetch(
                `${API_BASE}/api/calculators`
            );


        if (!response.ok) {

            throw new Error(
                "Unable to load calculators."
            );

        }


        const data =
            await response.json();


        calculators =
            data.calculators
            ||
            [];


        populateCategories();

        filterCalculators();


    } catch (error) {

        showCalculationError(
            error.message
        );

    }

}


function populateCategories() {

    const select =
        $("category-filter");


    const categories =
        [
            ...new Set(

                calculators.map(
                    calculator =>
                        calculator.category
                )

            )
        ]
        .sort();


    select.innerHTML = `
        <option value="">
            All categories
        </option>
    `;


    for (
        const category
        of categories
    ) {

        const option =
            document.createElement(
                "option"
            );


        option.value =
            category;


        option.textContent =
            category;


        select.appendChild(
            option
        );

    }

}


function filterCalculators() {

    const search =
        $("calculator-search")
        .value
        .trim()
        .toLowerCase();


    const category =
        $("category-filter")
        .value;


    const filtered =
        calculators.filter(
            calculator => {

                const matchesSearch =

                    !search
                    ||
                    calculator.name
                        .toLowerCase()
                        .includes(search)
                    ||
                    calculator.id
                        .toLowerCase()
                        .includes(search);


                const matchesCategory =

                    !category
                    ||
                    calculator.category
                    ===
                    category;


                return (
                    matchesSearch
                    &&
                    matchesCategory
                );

            }
        );


    populateCalculatorSelect(
        filtered
    );

}


function populateCalculatorSelect(
    items
) {

    const select =
        $("calculator-select");


    select.innerHTML = "";


    if (!items.length) {

        select.innerHTML = `

            <option value="">
                No calculators found
            </option>

        `;


        currentCalculator =
            null;

        currentMetadata =
            null;


        $("calculator-form")
            .innerHTML = "";


        return;

    }


    for (
        const calculator
        of items
    ) {

        const option =
            document.createElement(
                "option"
            );


        option.value =
            calculator.id;


        option.textContent =
            calculator.name;


        select.appendChild(
            option
        );

    }


    handleCalculatorSelection();

}


async function handleCalculatorSelection() {

    const calculatorId =
        $("calculator-select")
        .value;


    if (!calculatorId) {

        return;

    }


    try {

        const response =
            await fetch(

                `${API_BASE}/api/calculators/`
                +
                `${calculatorId}`

            );


        if (!response.ok) {

            throw new Error(
                "Unable to load calculator."
            );

        }


        const data =
            await response.json();


        currentCalculator =
            data;


        currentMetadata =
            data.metadata;


        renderCalculator();

    } catch (error) {

        showCalculationError(
            error.message
        );

    }

}


function renderCalculator() {

    const form =
        $("calculator-form");

    form.innerHTML = "";

    const inputs =
        currentMetadata &&
        currentMetadata.inputs
        ?
        currentMetadata.inputs
        :
        {};

    for (
        const [name, field]
        of Object.entries(inputs)
    ) {

        form.appendChild(
            createField(
                name,
                field
            )
        );

    }

}


function createField(
    name,
    field
) {

    /*
     * Variadic numeric input.
     *
     * Example:
     *
     * forces = [10, -5, 20]
     *
     * The generated controls allow the user
     * to add/remove individual numeric values.
     */

    if (
        field.type === "number_list"
    ) {

        return createNumberListField(
            name,
            field
        );

    }


    /*
     * Variadic 2D vector input.
     *
     * Example:
     *
     * forces = [
     *     [10, 20],
     *     [-5, 3]
     * ]
     */

    if (
        field.type === "vector2_list"
    ) {

        return createVector2ListField(
            name,
            field
        );

    }


    const wrapper =
        document.createElement(
            "div"
        );

    wrapper.className =
        "field-group";

    wrapper.dataset.inputName =
        name;


    const label =
        document.createElement(
            "label"
        );

    label.textContent =
        field.label ||
        name;


    const input =
        document.createElement(
            "input"
        );

    input.name =
        name;

    input.type =
        field.type === "integer" ||
        field.type === "number"
        ?
        "number"
        :
        "text";


    if (
        input.type === "number"
    ) {

        input.step =
            field.type === "integer"
            ?
            "1"
            :
            "any";

    }


    if (
        field.default !== undefined &&
        field.default !== null
    ) {

        input.value =
            field.default;

    }


    if (
        field.minimum !== undefined &&
        field.minimum !== null
    ) {

        input.min =
            field.minimum;

    }


    if (
        field.maximum !== undefined &&
        field.maximum !== null
    ) {

        input.max =
            field.maximum;

    }


    input.required =
        field.required !== false;


    wrapper.appendChild(
        label
    );

    wrapper.appendChild(
        input
    );


    if (
        field.units &&
        field.units.length > 0
    ) {

        const unit =
            document.createElement(
                "select"
            );

        unit.name =
            field.unit_parameter;

        unit.className =
            "unit-selector";


        for (
            const unitName
            of field.units
        ) {

            const option =
                document.createElement(
                    "option"
            );

            option.value =
                unitName;

            option.textContent =
                unitName;


            if (
                unitName ===
                field.default_unit
            ) {

                option.selected =
                    true;

            }


            unit.appendChild(
                option
            );

        }


        wrapper.appendChild(
            unit
        );

    }


    return wrapper;

}


/*
 * Create a repeatable scalar-value field.
 */
function createNumberListField(
    name,
    field
) {

    const wrapper =
        document.createElement(
            "div"
        );

    wrapper.className =
        "field-group";

    wrapper.dataset.inputName =
        name;


    const label =
        document.createElement(
            "label"
        );

    label.textContent =
        field.label ||
        name;


    wrapper.appendChild(
        label
    );


    const description =
        document.createElement(
            "div"
        );

    description.className =
        "field-description";

    description.textContent =
        field.description ||
        "Enter one or more values.";

    wrapper.appendChild(
        description
    );


    const valuesContainer =
        document.createElement(
            "div"
        );

    valuesContainer.className =
        "variadic-values";


    const defaults =
        Array.isArray(field.default) &&
        field.default.length > 0
        ?
        field.default
        :
        [0];


    defaults.forEach(
        value => {

            addNumberListValue(
                valuesContainer,
                value,
                field
            );

        }
    );


    const addButton =
        document.createElement(
            "button"
        );

    addButton.type =
        "button";

    addButton.className =
        "secondary-button";

    addButton.textContent =
        "Add Value";


    addButton.addEventListener(
        "click",
        () => {

            addNumberListValue(
                valuesContainer,
                0,
                field
            );

        }
    );


    wrapper.appendChild(
        valuesContainer
    );

    wrapper.appendChild(
        addButton
    );


    return wrapper;

}


function addNumberListValue(
    container,
    value,
    field
) {

    const row =
        document.createElement(
            "div"
        );

    row.className =
        "variadic-row";


    const input =
        document.createElement(
            "input"
        );

    input.type =
        "number";

    input.step =
        "any";

    input.value =
        value;


    if (
        field.minimum !== undefined &&
        field.minimum !== null
    ) {

        input.min =
            field.minimum;

    }


    if (
        field.maximum !== undefined &&
        field.maximum !== null
    ) {

        input.max =
            field.maximum;

    }


    const removeButton =
        document.createElement(
            "button"
        );

    removeButton.type =
        "button";

    removeButton.className =
        "secondary-button";

    removeButton.textContent =
        "Remove";


    removeButton.addEventListener(
        "click",
        () => {

            row.remove();

        }
    );


    row.appendChild(
        input
    );

    row.appendChild(
        removeButton
    );

    container.appendChild(
        row
    );

}


/*
 * Create a repeatable 2D-vector field.
 */
function createVector2ListField(
    name,
    field
) {

    const wrapper =
        document.createElement(
            "div"
        );

    wrapper.className =
        "field-group";

    wrapper.dataset.inputName =
        name;


    const label =
        document.createElement(
            "label"
        );

    label.textContent =
        field.label ||
        name;


    wrapper.appendChild(
        label
    );


    const description =
        document.createElement(
            "div"
        );

    description.className =
        "field-description";

    description.textContent =
        field.description ||
        "Enter one or more [Fx, Fy] vectors.";

    wrapper.appendChild(
        description
    );


    const valuesContainer =
        document.createElement(
            "div"
        );

    valuesContainer.className =
        "variadic-values";


    const defaults =
        Array.isArray(field.default) &&
        field.default.length > 0
        ?
        field.default
        :
        [[0, 0]];


    defaults.forEach(
        vector => {

            addVector2Value(
                valuesContainer,
                vector,
                field
            );

        }
    );


    const addButton =
        document.createElement(
            "button"
        );

    addButton.type =
        "button";

    addButton.className =
        "secondary-button";

    addButton.textContent =
        "Add Force";


    addButton.addEventListener(
        "click",
        () => {

            addVector2Value(
                valuesContainer,
                [0, 0],
                field
            );

        }
    );


    wrapper.appendChild(
        valuesContainer
    );

    wrapper.appendChild(
        addButton
    );


    return wrapper;

}


function addVector2Value(
    container,
    vector,
    field
) {

    const row =
        document.createElement(
            "div"
        );

    row.className =
        "variadic-row";


    const xInput =
        document.createElement(
            "input"
        );

    xInput.type =
        "number";

    xInput.step =
        "any";

    xInput.value =
        Array.isArray(vector)
        ?
        vector[0]
        :
        0;

    xInput.placeholder =
        "Fx";


    const yInput =
        document.createElement(
            "input"
        );

    yInput.type =
        "number";

    yInput.step =
        "any";

    yInput.value =
        Array.isArray(vector)
        ?
        vector[1]
        :
        0;

    yInput.placeholder =
        "Fy";


    if (
        field.minimum !== undefined &&
        field.minimum !== null
    ) {

        xInput.min =
            field.minimum;

        yInput.min =
            field.minimum;

    }


    if (
        field.maximum !== undefined &&
        field.maximum !== null
    ) {

        xInput.max =
            field.maximum;

        yInput.max =
            field.maximum;

    }


    const removeButton =
        document.createElement(
            "button"
        );

    removeButton.type =
        "button";

    removeButton.className =
        "secondary-button";

    removeButton.textContent =
        "Remove";


    removeButton.addEventListener(
        "click",
        () => {

            row.remove();

        }
    );


    row.appendChild(
        xInput
    );

    row.appendChild(
        yInput
    );

    row.appendChild(
        removeButton
    );

    container.appendChild(
        row
    );

}


// ============================================================
// CALCULATION
// ============================================================// ============================================================
// CALCULATION
// ============================================================

async function calculate() {

    if (!currentCalculator) {

        showCalculationError(
            "Select a calculator first."
        );

        return;

    }


    clearCalculationError();


    const inputs =
        collectInputs();


    try {

        const response =
            await fetch(

                `${API_BASE}/api/calculators/`
                +
                `${currentCalculator.id}`
                +
                `/calculate`,

                {

                    method:
                        "POST",

                    headers: {

                        "Content-Type":
                            "application/json",

                        ...authHeaders(),

                    },

                    body:
                        JSON.stringify({
                            inputs
                        }),

                }

            );


        const data =
            await response.json();


        if (!response.ok) {

            throw new Error(
                data.detail
                ||
                "Calculation failed."
            );

        }


        renderResults(
            data.results
        );


        if (authToken) {

            await refreshUser();

            await loadHistory();

        }


    } catch (error) {

        showCalculationError(
            error.message
        );

    }

}


/*
 * Collect all calculator inputs.
 *
 * Standard fields:
 *     inputs[name] = value
 *
 * number_list:
 *     inputs[name] = [value1, value2, ...]
 *
 * vector2_list:
 *     inputs[name] = [
 *         [x1, y1],
 *         [x2, y2],
 *         ...
 *     ]
 */
function collectInputs() {

    const form =
        $("calculator-form");


    const inputs = {};


    const metadataInputs =
        currentMetadata &&
        currentMetadata.inputs
        ?
        currentMetadata.inputs
        :
        {};


    for (
        const [
            name,
            field
        ]
        of Object.entries(
            metadataInputs
        )
    ) {

        /*
         * ----------------------------------------------------
         * REPEATABLE SCALAR VALUES
         * ----------------------------------------------------
         */

        if (
            field.type ===
            "number_list"
        ) {

            const wrapper =
                form.querySelector(
                    `[data-input-name="${name}"]`
                );


            if (!wrapper) {

                continue;

            }


            const elements =
                wrapper.querySelectorAll(
                    'input[type="number"]'
                );


            const values = [];


            for (
                const element
                of elements
            ) {

                if (
                    element.value === ""
                ) {

                    continue;

                }


                values.push(
                    Number(
                        element.value
                    )
                );

            }


            inputs[name] =
                values;

            continue;

        }


        /*
         * ----------------------------------------------------
         * REPEATABLE 2D VECTORS
         * ----------------------------------------------------
         */

        if (
            field.type ===
            "vector2_list"
        ) {

            const wrapper =
                form.querySelector(
                    `[data-input-name="${name}"]`
                );


            if (!wrapper) {

                continue;

            }


            const rows =
                wrapper.querySelectorAll(
                    ".variadic-row"
                );


            const vectors = [];


            for (
                const row
                of rows
            ) {

                const numberInputs =
                    row.querySelectorAll(
                        'input[type="number"]'
                    );


                if (
                    numberInputs.length <
                    2
                ) {

                    continue;

                }


                const x =
                    numberInputs[0].value;

                const y =
                    numberInputs[1].value;


                if (
                    x === "" ||
                    y === ""
                ) {

                    continue;

                }


                vectors.push([
                    Number(x),
                    Number(y),
                ]);

            }


            inputs[name] =
                vectors;

            continue;

        }


        /*
         * ----------------------------------------------------
         * STANDARD SCALAR INPUT
         * ----------------------------------------------------
         */

        const element =
            form.querySelector(
                `[name="${name}"]`
            );


        if (!element) {

            continue;

        }


        let value =
            element.value;


        if (
            element.type ===
            "number"
            &&
            value !== ""
        ) {

            value =
                Number(value);

        }


        inputs[name] =
            value;

    }


    return inputs;

}



function renderResults(results) {

    const container =
        $("results");

    container.innerHTML = "";

    if (
        !results ||
        typeof results !== "object"
    ) {

        container.textContent =
            "No results returned.";

        $("result-panel")
            .classList.remove("hidden");

        return;
    }


    for (
        const [name, value]
        of Object.entries(results)
    ) {

        const row =
            document.createElement(
                "div"
            );

        row.className =
            "result-row";


        const label =
            document.createElement(
                "div"
            );

        label.className =
            "result-label";

        label.textContent =
            formatResultLabel(name);


        const resultValue =
            document.createElement(
                "div"
            );

        resultValue.className =
            "result-value";

        resultValue.textContent =
            formatResultValue(value);


        row.appendChild(
            label
        );

        row.appendChild(
            resultValue
        );

        container.appendChild(
            row
        );

    }


    $("result-panel")
        .classList.remove("hidden");

}


function formatResultLabel(name) {

    const outputMetadata =
        currentMetadata &&
        currentMetadata.outputs
        ?
        currentMetadata.outputs[name]
        :
        null;


    if (
        outputMetadata &&
        outputMetadata.label
    ) {

        return outputMetadata.label;

    }


    return name
        .replace(
            /_/g,
            " "
        )
        .replace(
            /\b\w/g,
            character =>
                character.toUpperCase()
        );

}


function formatResultValue(value) {

    if (
        Array.isArray(value)
    ) {

        return JSON.stringify(
            value
        );

    }


    if (
        value !== null &&
        typeof value === "object"
    ) {

        return JSON.stringify(
            value
        );

    }


    if (
        typeof value === "number"
    ) {

        return Number.isInteger(
            value
        )
        ?
        String(value)
        :
        String(
            Number(
                value.toPrecision(12)
            )
        );

    }


    return String(value);

}


// ============================================================
// COPY RESULTS
// ============================================================

async function copyResults() {

    const text =
        $("results")
        .innerText;


    if (!text) {

        return;

    }


    try {

        await navigator.clipboard.writeText(
            text
        );


        $("copy-results-button")
            .textContent =
            "Copied";


        setTimeout(
            () => {

                $("copy-results-button")
                    .textContent =
                    "Copy results";

            },
            1500
        );


    } catch (error) {

        showCalculationError(
            "Unable to copy results."
        );

    }

}


// ============================================================
// USER REFRESH
// ============================================================

async function refreshUser() {

    if (!authToken) {

        return;

    }


    try {

        const response =
            await fetch(

                `${API_BASE}/api/auth/me`,

                {

                    headers:
                        authHeaders(),

                }

            );


        if (!response.ok) {

            throw new Error(
                "Authentication expired."
            );

        }


        const user =
            await response.json();


        showAuthenticatedState(
            user
        );


    } catch (error) {

        clearToken();

        showAnonymousState();

    }

}


// ============================================================
// HISTORY
// ============================================================

async function loadHistory() {

    if (!authToken) {

        return;

    }


    try {

        const response =
            await fetch(

                `${API_BASE}/api/history`,

                {

                    headers:
                        authHeaders(),

                }

            );


        if (!response.ok) {

            throw new Error(
                "Unable to load history."
            );

        }


        const data =
            await response.json();


        renderHistory(
            data.history
            ||
            []
        );


    } catch (error) {

        console.error(
            error
        );

    }

}


function renderHistory(
    history
) {

    const list =
        $("history-list");


    list.innerHTML = "";


    if (!history.length) {

        $("history-empty")
            .classList
            .remove(
                "hidden"
            );


        return;

    }


    $("history-empty")
        .classList
        .add(
            "hidden"
        );


    for (
        const record
        of history
    ) {

        const item =
            document.createElement(
                "article"
            );


        item.className =
            "history-item";


        const header =
            document.createElement(
                "div"
            );


        header.className =
            "history-item-header";


        const title =
            document.createElement(
                "strong"
            );


        title.textContent =
            record.calculator_name;


        const deleteButton =
            document.createElement(
                "button"
            );


        deleteButton.type =
            "button";


        deleteButton.className =
            "danger-button";


        deleteButton.textContent =
            "Delete";


        deleteButton.addEventListener(
            "click",
            () =>
                deleteHistory(
                    record.id
                )
        );


        header.appendChild(
            title
        );


        header.appendChild(
            deleteButton
        );


        item.appendChild(
            header
        );


        const category =
            document.createElement(
                "div"
            );


        category.className =
            "history-category";


        category.textContent =
            record.category;


        item.appendChild(
            category
        );


        const date =
            document.createElement(
                "div"
            );


        date.className =
            "history-date";


        date.textContent =
            formatDate(
                record.created_at
            );


        item.appendChild(
            date
        );


        const results =
            document.createElement(
                "div"
            );


        results.className =
            "history-results";


        for (
            const [
                key,
                value
            ]
            of Object.entries(
                record.results
            )
        ) {

            const row =
                document.createElement(
                    "div"
                );


            row.textContent =

                `${formatLabel(key)}: `
                +
                `${formatValue(value)}`;


            results.appendChild(
                row
            );

        }


        item.appendChild(
            results
        );


        list.appendChild(
            item
        );

    }

}


async function deleteHistory(
    historyId
) {

    if (
        !confirm(
            "Delete this calculation?"
        )
    ) {

        return;

    }


    try {

        const response =
            await fetch(

                `${API_BASE}/api/history/`
                +
                `${historyId}`,

                {

                    method:
                        "DELETE",

                    headers:
                        authHeaders(),

                }

            );


        if (!response.ok) {

            throw new Error(
                "Unable to delete history."
            );

        }


        await loadHistory();


    } catch (error) {

        showCalculationError(
            error.message
        );

    }

}


async function clearHistory() {

    if (
        !confirm(
            "Delete all calculation history?"
        )
    ) {

        return;

    }


    try {

        const response =
            await fetch(

                `${API_BASE}/api/history`,

                {

                    method:
                        "DELETE",

                    headers:
                        authHeaders(),

                }

            );


        if (!response.ok) {

            throw new Error(
                "Unable to clear history."
            );

        }


        await loadHistory();


    } catch (error) {

        showCalculationError(
            error.message
        );

    }

}


function formatDate(
    value
) {

    if (!value) {

        return "";

    }


    try {

        return new Date(
            value
        ).toLocaleString();

    } catch (error) {

        return String(
            value
        );

    }

}


// ============================================================
// UI HELPERS
// ============================================================

function setMessage(
    elementId,
    message,
    error = false
) {

    const element =
        $(elementId);


    element.textContent =
        message;


    element.style.color =
        error
        ?
        "#991b1b"
        :
        "#166534";

}


function showCalculationError(
    message
) {

    const element =
        $("calculation-error");


    element.textContent =
        message;


    element.classList
        .remove(
            "hidden"
        );

}


function clearCalculationError() {

    $("calculation-error")
        .classList
        .add(
            "hidden"
        );

}


// ============================================================
// BILLING
// ============================================================

async function loadPlans() {

    try {

        const response =
            await fetch(
                "/api/billing/plans"
            );


        if (!response.ok) {

            return;

        }


        const data =
            await response.json();


        const plans =
            data.plans
            ||
            [];


        for (
            const plan
            of plans
        ) {

            if (
                plan.id
                ===
                "free"
            ) {

                const element =
                    document.getElementById(
                        "free-plan-limit"
                    );


                if (element) {

                    element.textContent =

                        `${plan.monthly_calculations} `
                        +
                        "calculations/month";

                }

            }


            if (
                plan.id
                ===
                "premium"
            ) {

                const element =
                    document.getElementById(
                        "premium-plan-limit"
                    );


                if (element) {

                    element.textContent =

                        `${plan.monthly_calculations} `
                        +
                        "calculations/month";

                }

            }

        }

    } catch (error) {

        console.error(
            error
        );

    }

}


async function upgradeToPremium() {

    if (!authToken) {

        alert(
            "Please sign in before upgrading."
        );

        return;

    }


    const button =
        document.getElementById(
            "upgrade-button"
        );


    const message =
        document.getElementById(
            "billing-message"
        );


    if (!button) {

        return;

    }


    button.disabled =
        true;


    button.textContent =
        "Preparing checkout...";


    try {

        const response =
            await fetch(

                "/api/billing/checkout",

                {

                    method:
                        "POST",

                    headers:
                        authHeaders(),

                }

            );


        const data =
            await response.json();


        if (!response.ok) {

            throw new Error(
                data.detail
                ||
                "Unable to start checkout."
            );

        }


        if (
            data.checkout_url
        ) {

            window.location.href =
                data.checkout_url;

            return;

        }


        message.textContent =
            data.message
            ||
            "Stripe checkout is not configured yet.";


    } catch (error) {

        message.textContent =
            error.message;


    } finally {

        button.disabled =
            false;


        button.textContent =
            "Upgrade to Premium";

    }

}


document.addEventListener(
    "DOMContentLoaded",
    () => {

        loadPlans();


        const button =
            document.getElementById(
                "upgrade-button"
            );


        if (button) {

            button.addEventListener(
                "click",
                upgradeToPremium
            );

        }

    }
);

