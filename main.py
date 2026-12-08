# /// script
# dependencies = [
#     "marimo",
#     "matplotlib==3.11.2",
# ]
# requires-python = ">=3.14"
# ///

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", layout_file="layouts/main.slides.json")


@app.cell
def _():
    import marimo as mo
    import matplotlib.pyplot as plt

    return mo, plt


@app.cell
def _(mo):
    mo.vstack(
        align="center",
        items=[
            mo.md(r"""
    #
    #
    #
    # Fully Homomorphic Encryption

    ## Computations Over Ciphertexts
    """)
        ],
    )
    return


@app.cell
def _(plt):
    # Function for drawing/visualizing components used in schemes
    def component(equation, person_1, person_2, arrow, font_size):
        fig, ax = plt.subplots(figsize=(2.5, 1))
        fig.patch.set_alpha(0)
        ax.axis("off")
        ax.set_xlim(0, 6)
        ax.set_ylim(0, 3)
        if arrow:
            ax.annotate(
                "",
                xy=(5, 1.5),
                xytext=(1, 1.5),
                arrowprops=dict(arrowstyle="->", color="white"),
            )
            ax.text(
                3,
                3.2,
                equation,
                color="white",
                ha="center",
                fontsize=font_size,
            )
            ax.text(
                1,
                1.5,
                person_1,
                ha="right",
                va="center",
                color="white",
                fontsize=font_size,
            )
            ax.text(
                5,
                1.5,
                person_2,
                ha="left",
                va="center",
                color="white",
                fontsize=font_size,
            )
        else:
            ax.text(
                3,
                2.5,
                equation,
                color="white",
                ha="center",
                fontsize=font_size,
            )
            ax.text(
                3,
                0.8,
                person_1,
                ha="center",
                va="center",
                color="white",
                fontsize=font_size,
            )
        return fig

    return (component,)


@app.cell
def _(component, mo):
    mo.vstack(
        [
            mo.md(r"""
    ## Encryption Schemes (Recap)
    """),
            mo.center(
                mo.hstack(
                    [
                        component(
                            r"$e_{k_e}(x) = y$",
                            person_1="Alice",
                            person_2="Bob",
                            arrow=True,
                            font_size=15,
                        ),
                        component(
                            r"$d_{k_d}(y) = x$",
                            person_1="Bob",
                            person_2="",
                            arrow=False,
                            font_size=15,
                        ),
                    ]
                )
            ),
        ]
    )
    return


@app.cell
def _(component, mo):
    mo.vstack(
        [
            mo.md(r"""
    ## Encryption Schemes (Example)
    Alice wants Bob to tally the votes for $B$
    """),
            mo.center(
                mo.hstack(
                    align="center",
                    items=[
                        mo.md(r"""
                    $$
                    \begin{array}{|c|c|c|}
                    \hline
                    User & Vote & x_i \\
                    \hline
                    U_1 & A & 0 \\
                    U_2 & B & 1 \\
                    U_3 & A & 0 \\
                    U_4 & B & 1 \\
                    U_5 & B & 1 \\
                    \hline
                    \end{array}
                    $$
            """),
                        component(
                            r"$e_{k_e}(x_i) = y_i$",
                            person_1="Alice",
                            person_2="Bob",
                            arrow=True,
                            font_size=15,
                        ),
                        component(
                            r"$d_{k_d}(y_i) = x_i$",
                            person_1="Bob",
                            person_2="",
                            arrow=False,
                            font_size=15,
                        ),
                    ],
                )
            ),
        ],
    )
    return


@app.cell
def _(component, mo):
    mo.vstack(
        [
            mo.md(r"""
    ## Encryption Schemes (Example)
    Alice wants Bob to tally the votes for $B$
    """),
            mo.center(
                mo.hstack(
                    [
                        mo.md(r"""
                    $$
                    \begin{array}{|c|c|c|}
                    \hline
                    User & Vote & x_i \\
                    \hline
                    U_1 & A & 0 \\
                    U_2 & B & 1 \\
                    U_3 & A & 0 \\
                    U_4 & B & 1 \\
                    U_5 & B & 1 \\
                    \hline
                    \end{array}
                    $$
            """),
                        component(
                            r"$e_{k_e}(x_i) = y_i$",
                            person_1="Alice",
                            person_2="Bob",
                            arrow=True,
                            font_size=15,
                        ),
                        component(
                            r"$d_{k_d}(y_i) = x_i$",
                            person_1="Bob",
                            person_2="",
                            arrow=False,
                            font_size=15,
                        ),
                        mo.md(r"""
            $$x' = \sum x_i = 3$$
            """),
                    ],
                    align="center",
                )
            ),
        ],
    )
    return


@app.cell
def _(component, mo):
    mo.vstack(
        [
            mo.md(r"""
    ## Encryption Schemes (Example)
    Alice wants Bob to tally the votes for $B$
    """),
            mo.center(
                mo.hstack(
                    [
                        mo.md(r"""
                    $$
                    \begin{array}{|c|c|c|}
                    \hline
                    User & Vote & x_i \\
                    \hline
                    U_1 & A & 0 \\
                    U_2 & B & 1 \\
                    U_3 & A & 0 \\
                    U_4 & B & 1 \\
                    U_5 & B & 1 \\
                    \hline
                    \end{array}
                    $$
            """),
                        component(
                            r"$e_{k_e}(x_i) = y_i$",
                            person_1="Alice",
                            person_2="Bob",
                            arrow=True,
                            font_size=15,
                        ),
                        component(
                            r"$d_{k_d}(y_i) = x_i$",
                            person_1="Bob",
                            person_2="",
                            arrow=False,
                            font_size=15,
                        ),
                        mo.md(r"""
            $$x' = \sum x_i = 3$$
            """),
                    ],
                    align="center",
                )
            ),
            mo.center(
                mo.hstack(
                    [
                        component(
                            r"$e_{k_e}(x') = y'$",
                            person_1="Bob",
                            person_2="Alice",
                            arrow=True,
                            font_size=15,
                        ),
                        component(
                            r"$d_{k_d}(y') = x'$",
                            person_1="Alice",
                            person_2="",
                            arrow=False,
                            font_size=15,
                        ),
                    ]
                )
            ),
        ],
    )
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    ## What if Alice Doesn't Trust Bob?
    """),
        ]
    )
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    ## What if Alice Doesn't Trust Bob?
    - Alice wants Bob to perform some computation $f$ on $\{x_1, x_2, \dots, x_n\}$ without knowing the actual values of $x_i$'s
    """),
        ]
    )
    return


@app.cell
def _(component, mo):
    mo.vstack(
        [
            mo.md(r"""
    ## What if Alice Doesn't Trust Bob?
    - Alice wants Bob to perform some computation $f$ on $\{x_1, x_2, \dots, x_n\}$ without knowing the actual values of $x_i$'s
    """),
            mo.center(
                mo.hstack(
                    [
                        component(
                            r"$\text{{enc}}_{k_1}(x_i) = y_i$",
                            person_1="Alice",
                            person_2="Bob",
                            arrow=True,
                            font_size=15,
                        ),
                        component(
                            r"$\text{{eval}}_{k_2}(f, y_1, y_2, \dots, y_n) = y'$",
                            person_1="Bob",
                            person_2="Alice",
                            arrow=True,
                            font_size=15,
                        ),
                        component(
                            r"$\text{{dec}}_{k_3}(y') = x'$",
                            person_1="Alice",
                            person_2="",
                            arrow=False,
                            font_size=15,
                        ),
                    ]
                )
            ),
        ]
    )
    return


@app.cell
def _(component, mo):
    mo.vstack(
        [
            mo.md(r"""
    ## What if Alice Doesn't Trust Bob?
    - Alice wants Bob to perform some computation $f$ on $\{x_1, x_2, \dots, x_n\}$ without knowing the actual values of $x_i$'s
    """),
            mo.center(
                mo.hstack(
                    [
                        component(
                            r"$\text{{enc}}_{k_1}(x_i) = y_i$",
                            person_1="Alice",
                            person_2="Bob",
                            arrow=True,
                            font_size=15,
                        ),
                        component(
                            r"$\text{{eval}}_{k_2}(f, y_1, y_2, \dots, y_n) = y'$",
                            person_1="Bob",
                            person_2="Alice",
                            arrow=True,
                            font_size=15,
                        ),
                        component(
                            r"$\text{{dec}}_{k_3}(y') = x'$",
                            person_1="Alice",
                            person_2="",
                            arrow=False,
                            font_size=15,
                        ),
                    ]
                )
            ),
            mo.md(r"""
            $$
            \begin{array}{|c|c|c|}
            \hline
             & \text{{Alice}} & \text{{Bob}} \\
            \hline
            k_1 & \text{{✅}} & \text{{❌}} \\
            k_2 & \text{{❌}} & \text{{✅}} \\
            k_3 & \text{{✅}} & \text{{❌}} \\
            \hline
            \end{array}
            $$
                    """),
        ]
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Group Homomorphism

    A function $f: (G_1, *) \rightarrow (G_2, *')$ is homomorphic if

    $$f(x * y) = f(x) *' f(y) \qquad \forall x, y \in G_{1}$$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Examples
    $$f:(\mathbb{Z_3}, +) \rightarrow (\mathbb{Z_3}, +), \qquad f(x) = 2x$$

    $$
    \begin{array}{|c|c|c|c|c|c|}
    \hline
    x_1 & x_2 & f(x_1) & f(x_2) & f(x_1) + f(x_2) & f(x_1+x_2)\\
    \hline
    0 & 0 & 0 & 0 & \colorbox{green}{0} & \colorbox{green}{0} \\
    0 & 1 & 0 & 2 & \colorbox{green}{2} & \colorbox{green}{2} \\
    0 & 2 & 0 & 1 & \colorbox{green}{1} & \colorbox{green}{1} \\
    1 & 0 & 2 & 0 & \colorbox{green}{2} & \colorbox{green}{2} \\
    1 & 1 & 0 & 2 & \colorbox{green}{2} & \colorbox{green}{2} \\
    1 & 2 & 2 & 1 & \colorbox{green}{0} & \colorbox{green}{0} \\
    2 & 0 & 1 & 0 & \colorbox{green}{1} & \colorbox{green}{1} \\
    2 & 1 & 1 & 2 & \colorbox{green}{0} & \colorbox{green}{0} \\
    2 & 2 & 1 & 1 & \colorbox{green}{2} & \colorbox{green}{2} \\
    \hline
    \end{array}
    $$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Examples
    $$f:(\mathbb{Z_3}, +) \rightarrow (\mathbb{Z_3}, +), \qquad f(x) = x + 1$$

    $$
    \begin{array}{|c|c|c|c|c|c|}
    \hline
    x_1 & x_2 & f(x_1) & f(x_2) & f(x_1) + f(x_2) & f(x_1+x_2)\\
    \hline
    0 & 1 & 1 & 2 & \colorbox{red}{0} & \colorbox{red}{2} \\
    \hline
    \end{array}
    $$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Is RSA Homomorphic?
    $$e_{k_\text{pub}}(x) = x^e \bmod n \\
    d_{k_\text{pr}}(y) = y^d \bmod n$$

    ### Multiplication?
    $$e_{k_\text{pub}}(x_1 \cdot x_2) = e_{k_\text{pub}}(x_1) \cdot e_{k_\text{pub}}(x_2) \space \text{?} \\
    d_{k_\text{pr}}(y_1 \cdot y_2) = d_{k_\text{pr}}(y_1) \cdot d_{y_\text{pr}}(y_2) \space \text{?}$$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Is RSA Homomorphic?
    $$e_{k_\text{pub}}(x) = x^e \bmod n \\
    d_{k_\text{pr}}(y) = y^d \bmod n$$

    ### Multiplication ✅
    $$e_{k_\text{pub}}(x_1 \cdot x_2) = e_{k_\text{pub}}(x_1) \cdot e_{k_\text{pub}}(x_2) \\
    e_{k_\text{pub}}(x_1 \cdot x_2) = (x_1 \cdot x_2)^e = x_1^e \cdot x_2^e  = e_{k_\text{pub}}(x_1) \cdot e_{k_\text{pub}}(x_2) \\
    d_{k_\text{pr}}(y_1 \cdot y_2) = d_{k_\text{pr}}(y_1) \cdot d_{k_\text{pr}}(y_2) \\
    d_{k_\text{pr}}(y_1 \cdot y_2) = (y_1 \cdot y_2)^d = y_1^d \cdot y_2^d  = d_{k_\text{pr}}(y_1) \cdot d_{k_\text{pr}}(y_2)$$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Is RSA Homomorphic?
    $$e_{k_\text{pub}}(x) = x^e \bmod n \\
    d_{k_\text{pr}}(y) = y^d \bmod n$$

    ### Addition?
    $$e_{k_\text{pub}}(x_1 + x_2) = e_{k_\text{pub}}(x_1) + e_{k_\text{pub}}(x_2) \space \text{?} \\
    d_{k_\text{pr}}(y_1 + y_2) = d_{k_\text{pr}}(y_1) + d_{k_\text{pr}}(y_2) \space \text{?}$$
    """)
    return


@app.cell
def _(mo):
    # Sliders for the RSA addititive homomorphism counter-example
    x_1 = mo.ui.slider(
        start=1, stop=10, step=1, value=5, label="x_1", show_value=True
    )
    x_2 = mo.ui.slider(
        start=1, stop=10, step=1, value=5, label="x_2", show_value=True
    )
    return x_1, x_2


@app.cell(hide_code=True)
def _(mo, x_1, x_2):
    mo.vstack(
        [
            mo.md(r"""
    ### Addition ❌
    """),
            mo.center(
                mo.hstack(
                    align="center",
                    items=[
                        mo.vstack([mo.md(rf"$n = 77, e = 3$"), x_1, x_2]),
                        mo.md(rf"""$$
    \small\begin{{aligned}}
    & e_{{k_\text{{pub}}}}(x_1 + x_2) = e_{{k_\text{{pub}}}}({x_1.value} + {x_2.value}) = e_{{k_\text{{pub}}}}({x_1.value + x_2.value}) = {x_1.value + x_2.value}^3 \equiv {(x_1.value + x_2.value) ** 3 % 77} \bmod 77 \\
    & e_{{k_\text{{pub}}}}(x_1) + e_{{k_\text{{pub}}}}(x_2) = {x_1.value}^3 + {x_2.value}^3 = {(x_1.value) ** 3 % 77} + {(x_2.value) ** 3 % 77} \equiv {((x_1.value) ** 3 + (x_2.value) ** 3) % 77} \bmod 77 \\
    & \implies e_{{k_\text{{pub}}}}(x_1 + x_2) = {(x_1.value + x_2.value) ** 3 % 77} \neq {((x_1.value) ** 3 + (x_2.value) ** 3) % 77} = e_{{k_\text{{pub}}}}(x_1) + e_{{k_\text{{pub}}}}(x_2)
    \end{{aligned}}
               $$"""),
                    ],
                    gap=5,
                )
            ),
        ],
        gap=0,
    )
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    ## How Can We Leverage Homomorphisms?
    """),
        ]
    )
    return


@app.cell
def _(component, mo):
    mo.vstack(
        gap=0,
        items=[
            mo.md(r"""
    ## How Can We Leverage Homomorphisms?
    - <small>Alice wants Bob to perform some computation $f$ on $\{x_1, x_2, \dots, x_n\}$ without knowing the actual values of $x_i$'s </small>
    """),
            mo.center(
                mo.hstack(
                    [
                        component(
                            r"$\text{{enc}}_{k_1}(x_i) = y_i$",
                            person_1="Alice",
                            person_2="Bob",
                            arrow=True,
                            font_size=10,
                        ),
                        component(
                            r"$\text{{eval}}_{k_2}(f, y_1, y_2, \dots, y_n) = y'$",
                            person_1="Bob",
                            person_2="Alice",
                            arrow=True,
                            font_size=10,
                        ),
                        component(
                            r"$\text{{dec}}_{k_3}(y') = x'$",
                            person_1="Alice",
                            person_2="",
                            arrow=False,
                            font_size=10,
                        ),
                    ]
                )
            ),
        ],
    )
    return


@app.cell
def _(component, mo):
    mo.vstack(
        gap=0,
        items=[
            mo.md(r"""
    ## How Can We Leverage Homomorphisms?
    - <small>Alice wants Bob to perform some computation $f$ on $\{x_1, x_2, \dots, x_n\}$ without knowing the actual values of $x_i$'s </small>

    """),
            mo.center(
                mo.hstack(
                    [
                        component(
                            r"$\text{{enc}}_{k_1}(x_i) = y_i$",
                            person_1="Alice",
                            person_2="Bob",
                            arrow=True,
                            font_size=10,
                        ),
                        component(
                            r"$\text{{eval}}_{k_2}(f, y_1, y_2, \dots, y_n) = y'$",
                            person_1="Bob",
                            person_2="Alice",
                            arrow=True,
                            font_size=10,
                        ),
                        component(
                            r"$\text{{dec}}_{k_3}(y') = x'$",
                            person_1="Alice",
                            person_2="",
                            arrow=False,
                            font_size=10,
                        ),
                    ]
                )
            ),
            mo.md(r"""
            $$\small y' = \text{{eval}}_{k_2}(f, y_1, y_2, \dots, y_n) \\
            f(y_1 + y_2) = f(y_1) + f(y_2) \\
            \text{dec}_{k_3}(y') = f(x_1, \dots, x_n)$$
            """),
        ],
    )
    return


@app.cell
def _(component, mo):
    mo.vstack(
        gap=0,
        items=[
            mo.md(r"""
    ## How Can We Leverage Homomorphisms?
    - <small>Alice wants Bob to perform some computation $f$ on $\{x_1, x_2, \dots, x_n\}$ without knowing the actual values of $x_i$'s </small>

    """),
            mo.center(
                mo.hstack(
                    [
                        component(
                            r"$\text{{enc}}_{k_1}(x_i) = y_i$",
                            person_1="Alice",
                            person_2="Bob",
                            arrow=True,
                            font_size=10,
                        ),
                        component(
                            r"$\text{{eval}}_{k_2}(f, y_1, y_2, \dots, y_n) = y'$",
                            person_1="Bob",
                            person_2="Alice",
                            arrow=True,
                            font_size=10,
                        ),
                        component(
                            r"$\text{{dec}}_{k_3}(y') = x'$",
                            person_1="Alice",
                            person_2="",
                            arrow=False,
                            font_size=10,
                        ),
                    ]
                )
            ),
            mo.center(
                mo.hstack(
                    gap=5,
                    items=[
                        mo.md(r"""
            $$\small y' = \text{{eval}}_{k_2}(f, y_1, y_2, \dots, y_n) \\
            f(y_1 + y_2) = f(y_1) + f(y_2) \\
            \text{dec}_{k_3}(y') = f(x_1, \dots, x_n)$$
            """),
                        mo.md(r"""
            $$\small f(x_i, x_j) = x_i + x_j \\
            y' = \text{{eval}}_{k_2}(f, y_1, y_2) = f(y_1, y_2) = y_1 + y_2 \\
            \text{dec}_{k_3}(y') = \text{dec}_{k_3}f(y_1, y_2) = f(y_1, y_2)$$
            """),
                    ],
                )
            ),
        ],
    )
    return


@app.cell
def _(component, mo):
    mo.vstack(
        gap=0,
        items=[
            mo.md(r"""
    ## How Can We Leverage Homomorphisms?
    - <small>Alice wants Bob to perform some computation $f$ on $\{x_1, x_2, \dots, x_n\}$ without knowing the actual values of $x_i$'s </small>

    """),
            mo.center(
                mo.hstack(
                    [
                        component(
                            r"$\text{{enc}}_{k_1}(x_i) = y_i$",
                            person_1="Alice",
                            person_2="Bob",
                            arrow=True,
                            font_size=10,
                        ),
                        component(
                            r"$\text{{eval}}_{k_2}(f, y_1, y_2, \dots, y_n) = y'$",
                            person_1="Bob",
                            person_2="Alice",
                            arrow=True,
                            font_size=10,
                        ),
                        component(
                            r"$\text{{dec}}_{k_3}(y') = x'$",
                            person_1="Alice",
                            person_2="",
                            arrow=False,
                            font_size=10,
                        ),
                    ]
                )
            ),
            mo.center(
                mo.hstack(
                    gap=5,
                    items=[
                        mo.md(r"""
            $$\small y' = \text{{eval}}_{k_2}(f, y_1, y_2, \dots, y_n) \\
            f(y_1 + y_2) = f(y_1) + f(y_2) \\
            \text{dec}_{k_3}(y') = f(x_1, \dots, x_n)$$
            """),
                        mo.md(r"""
            $$\small f(x_i, x_j) = x_i + x_j \\
            y' = \text{{eval}}_{k_2}(f, y_1, y_2) = f(y_1, y_2) = y_1 + y_2 \\
            \text{dec}_{k_3}(y') = \text{dec}_{k_3}f(y_1, y_2) = f(y_1, y_2)$$
            """),
                    ],
                )
            ),
            mo.md("""
            - <small>Bob can compute $f$ without knowing $\{x_1, x_2, \dots, x_n\}$ **AND** Alice can decrypt $y'$ with $k_3$ </small>
            """),
        ],
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Why Addition and Multiplication?
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Why Addition and Multiplication?
    - We can reduce many complex algorithms down to just addition and multiplcation operations </small>
        - Polynomial interpolation, linear regression, square and multiply, double and add, etc. </small>
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.hstack(
        [
            mo.vstack(
                [
                    mo.md(r"""
    ### Learning With Errors (LWE) - Setup


    Alice computes the pairs $(a, b)$ where

    $$b = a \cdot s + e \bmod 23 \\
    s = 5, \quad e \in \{0, 1, 2\} \\
    a = 1; \quad b = 1 \cdot 5 + 0 \equiv 5 \bmod 23 \implies (1, 5) \\
    a = 2; \quad b = 2 \cdot 5 + 1 \equiv 11 \bmod 23 \implies (2, 11) \\
    a = 3; \quad b = 3 \cdot 5 + 2 \equiv 4 \bmod 23 \implies (3, 4) \\
    \vdots$$

    """)
                ]
            )
        ]
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.hstack(
        [
            mo.vstack(
                gap=0,
                items=[
                    mo.md(r"""
    ### Learning With Errors (LWE) - Problem

    Given only the pairs $(1, 5), (2, 11), (3, 4), \dots$, can Bob determine $s$? Assume $(a, b)$ pairs, $s \in \mathbb{Z_{23}}, e \in \{0, 1, 2\}$, and $b = a \cdot s + e \bmod 23$ are public
    """),
                ],
            ),
        ]
    )
    return


@app.cell
def _(mo):
    mo.hstack(
        [
            mo.vstack(
                gap=0,
                items=[
                    mo.md(r"""
    ### Learning With Errors (LWE) - Problem

    Given only the pairs $(1, 5), (2, 11), (3, 4), \dots$, can Bob determine $s$? Assume $(a, b)$ pairs, $s \in \mathbb{Z_{23}}, e \in \{0, 1, 2\}$, and $b = a \cdot s + e \bmod 23$ are public
    """),
                    mo.md(r"""
                    $$b = a \cdot s + e \bmod 23 \\
                    \implies b - a \cdot s = e \bmod 23$$"""),
                ],
            ),
        ]
    )
    return


@app.cell
def _(mo):
    mo.hstack(
        [
            mo.vstack(
                gap=0,
                items=[
                    mo.md(r"""
    ### Learning With Errors (LWE) - Problem

    Given only the pairs $(1, 5), (2, 11), (3, 4), \dots$, can Bob determine $s$? Assume $(a, b)$ pairs, $s \in \mathbb{Z_{23}}, e \in \{0, 1, 2\}$, and $b = a \cdot s + e \bmod 23$ are public
    """),
                    mo.md(r"""
                    $$b = a \cdot s + e \bmod 23 \\
                    \implies b - a \cdot s = e \bmod 23$$"""),
                    mo.center(
                        mo.hstack(
                            [
                                mo.md(r"""
                        $$\text{{First Pair:}} \hspace{{5pt}} 5 - 1 \cdot s \in \{{0, 1, 2\}} \\
                        5 - 1 \cdot s = 0 \bmod 23 \implies \colorbox{green}{s = 5} \\
                        5 - 1 \cdot s = 1 \bmod 23 \implies \colorbox{red}{s = 4} \\
                        5 - 1 \cdot s = 2 \bmod 23 \implies \colorbox{blue}{s = 3}$$
                        """),
                            ]
                        )
                    ),
                ],
            ),
        ]
    )
    return


@app.cell
def _(mo):
    mo.hstack(
        [
            mo.vstack(
                gap=0,
                items=[
                    mo.md(r"""
    ### Learning With Errors (LWE) - Problem

    Given only the pairs $(1, 5), (2, 11), (3, 4), \dots$, can Bob determine $s$? Assume $(a, b)$ pairs, $s \in \mathbb{Z_{23}}, e \in \{0, 1, 2\}$, and $b = a \cdot s + e \bmod 23$ are public
    """),
                    mo.md(r"""
                    $$b = a \cdot s + e \bmod 23 \\
                    \implies b - a \cdot s = e \bmod 23$$"""),
                    mo.center(
                        mo.hstack(
                            [
                                mo.md(r"""
                        $$\text{{First Pair:}} \hspace{{5pt}} 5 - 1 \cdot s \in \{{0, 1, 2\}} \\
                        5 - 1 \cdot s = 0 \bmod 23 \implies \colorbox{green}{s = 5} \\
                        5 - 1 \cdot s = 1 \bmod 23 \implies \colorbox{red}{s = 4} \\
                        5 - 1 \cdot s = 2 \bmod 23 \implies \colorbox{blue}{s = 3}$$
                        """),
                                mo.md(r"""
                        $$\text{{Second Pair:}} \hspace{{5pt}} 11 - 2 \cdot s \in \{{0, 1, 2\}} \\
                        11 - 2 \cdot s = 0 \bmod 23 \implies \colorbox{maroon}{s = 17} \\
                        11 - 2 \cdot s = 1 \bmod 23 \implies \colorbox{green}{s = 5} \\
                        11 - 2 \cdot s = 2 \bmod 23 \implies \colorbox{purple}{s = 16}$$
                        """),
                            ]
                        )
                    ),
                ],
            ),
        ]
    )
    return


@app.cell
def _(mo):
    mo.hstack(
        [
            mo.vstack(
                gap=0,
                items=[
                    mo.md(r"""
    ### Learning With Errors (LWE) - Problem

    Given only the pairs $(1, 5), (2, 11), (3, 4), \dots$, can Bob determine $s$? Assume $(a, b)$ pairs, $s \in \mathbb{Z_{23}}, e \in \{0, 1, 2\}$, and $b = a \cdot s + e \bmod 23$ are public
    """),
                    mo.md(r"""
                    $$b = a \cdot s + e \bmod 23 \\
                    \implies b - a \cdot s = e \bmod 23$$"""),
                    mo.center(
                        mo.hstack(
                            [
                                mo.md(r"""
                        $$\text{{First Pair:}} \hspace{{5pt}} 5 - 1 \cdot s \in \{{0, 1, 2\}} \\
                        5 - 1 \cdot s = 0 \bmod 23 \implies \colorbox{green}{s = 5} \\
                        5 - 1 \cdot s = 1 \bmod 23 \implies s = 4 \\
                        5 - 1 \cdot s = 2 \bmod 23 \implies s = 3$$
                        """),
                                mo.md(r"""
                        $$\text{{Second Pair:}} \hspace{{5pt}} 11 - 2 \cdot s \in \{{0, 1, 2\}} \\
                        11 - 2 \cdot s = 0 \bmod 23 \implies s = 17 \\
                        11 - 2 \cdot s = 1 \bmod 23 \implies \colorbox{green}{s = 5} \\
                        11 - 2 \cdot s = 2 \bmod 23 \implies s = 16$$
                        """),
                            ]
                        )
                    ),
                ],
            ),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ### Learning With Errors (LWE) - Comments
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ### Learning With Errors (LWE) - Comments
    - $e \in \{0, 1, 2\}$ is known as the "error"
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Learning With Errors (LWE) - Comments
    - $e \in \{0, 1, 2\}$ is known as the "error"
    - $s \in \mathbb{Z_q}$ can be thought of as a secret key
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ### Learning With Errors (LWE) - Comments
    - $e \in \{0, 1, 2\}$ is known as the "error"
    - $s \in \mathbb{Z_q}$ can be thought of as a secret key
    - Computing pairs $(a, b)$ is computationaly easy/efficient
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ### Learning With Errors (LWE) - Comments
    - $e \in \{0, 1, 2\}$ is known as the "error"
    - $s \in \mathbb{Z_q}$ can be thought of as a secret key
    - Computing pairs $(a, b)$ is computationaly easy/efficient
    - Finding $s$ gets very difficult when considering $b = a \cdot s + e \bmod q, \quad e \in \mathbb{Z_{q}}$ for large $q$
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ### Learning With Errors (LWE) - Comments
    - $e \in \{0, 1, 2\}$ is known as the "error"
    - $s \in \mathbb{Z_q}$ can be thought of as a secret key
    - Computing pairs $(a, b)$ is computationaly easy/efficient
    - Finding $s$ gets very difficult when considering $b = a \cdot s + e \bmod q, \quad e \in \mathbb{Z_{q}}$ for large $q$
    - One way function (like factorization, discrete logarithm problem)
    """)
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
            ### Fully Homomorphic Encryption (Putting Everything Together)
            """),
        ]
    )
    return


@app.cell
def _(component, mo):
    mo.vstack(
        [
            mo.md(r"""
            ### Fully Homomorphic Encryption (Putting Everything Together)
            """),
            mo.center(
                mo.hstack(
                    [
                        component(
                            r"$\text{{enc}}_{k_1}(x_i) = (a_i, b_i)$",
                            person_1="Alice",
                            person_2="Bob",
                            arrow=True,
                            font_size=10,
                        ),
                        component(
                            r"$\text{{eval}}_{k_2}(f, (a_1, b_1), (a_2, b_2), \dots, (a_n, b_n)) = (a', b')$",
                            person_1="Bob",
                            person_2="Alice",
                            arrow=True,
                            font_size=10,
                        ),
                        component(
                            r"$\text{{dec}}_{k_3}(a', b') = x'$",
                            person_1="Alice",
                            person_2="",
                            arrow=False,
                            font_size=10,
                        ),
                    ]
                )
            ),
        ]
    )
    return


@app.cell
def _(component, mo):
    mo.vstack(
        [
            mo.md(r"""
            ### Fully Homomorphic Encryption (Putting Everything Together)
            """),
            mo.center(
                mo.hstack(
                    [
                        component(
                            r"$\text{{enc}}_{k_1}(x_i) = (a_i, b_i)$",
                            person_1="Alice",
                            person_2="Bob",
                            arrow=True,
                            font_size=10,
                        ),
                        component(
                            r"$\text{{eval}}_{k_2}(f, (a_1, b_1), (a_2, b_2), \dots, (a_n, b_n)) = (a', b')$",
                            person_1="Bob",
                            person_2="Alice",
                            arrow=True,
                            font_size=10,
                        ),
                        component(
                            r"$\text{{dec}}_{k_3}(a', b') = x'$",
                            person_1="Alice",
                            person_2="",
                            arrow=False,
                            font_size=10,
                        ),
                    ]
                )
            ),
            mo.md(r"""
            $$\small \text{private: } s \in \mathbb{Z_q}, e \in \mathbb{Z_q} \quad \text{public: } q, f, \Delta \\
            \text{{enc}}_{k_1}(x_i) = (a_i, a_i \cdot s + \Delta \cdot x_i + e) \bmod q, \quad e \in \mathbb{Z_q}$$
            """),
        ]
    )
    return


@app.cell
def _(component, mo):
    mo.vstack(
        [
            mo.md(r"""
            ### Fully Homomorphic Encryption (Putting Everything Together)
            """),
            mo.center(
                mo.hstack(
                    [
                        component(
                            r"$\text{{enc}}_{k_1}(x_i) = (a_i, b_i)$",
                            person_1="Alice",
                            person_2="Bob",
                            arrow=True,
                            font_size=10,
                        ),
                        component(
                            r"$\text{{eval}}_{k_2}(f, (a_1, b_1), (a_2, b_2), \dots, (a_n, b_n)) = (a', b')$",
                            person_1="Bob",
                            person_2="Alice",
                            arrow=True,
                            font_size=10,
                        ),
                        component(
                            r"$\text{{dec}}_{k_3}(a', b') = x'$",
                            person_1="Alice",
                            person_2="",
                            arrow=False,
                            font_size=10,
                        ),
                    ]
                )
            ),
            mo.md(r"""
            $$\small \text{private: } s \in \mathbb{Z_q}, e \in \mathbb{Z_q} \quad \text{public: } q, f, \Delta \\
            \text{{enc}}_{k_1}(x_i) = (a_i, a_i \cdot s + \Delta \cdot x_i + e) \bmod q, \quad e \in \mathbb{Z_q} \\
            (a', b') = \text{{eval}}_{k_2}(f, (a_1, b_1), (a_2, b_2), \dots, (a_n, b_n))$$
            """),
        ]
    )
    return


@app.cell
def _(component, mo):
    mo.vstack(
        [
            mo.md(r"""
            ### Fully Homomorphic Encryption (Putting Everything Together)
            """),
            mo.center(
                mo.hstack(
                    [
                        component(
                            r"$\text{{enc}}_{k_1}(x_i) = (a_i, b_i)$",
                            person_1="Alice",
                            person_2="Bob",
                            arrow=True,
                            font_size=10,
                        ),
                        component(
                            r"$\text{{eval}}_{k_2}(f, (a_1, b_1), (a_2, b_2), \dots, (a_n, b_n)) = (a', b')$",
                            person_1="Bob",
                            person_2="Alice",
                            arrow=True,
                            font_size=10,
                        ),
                        component(
                            r"$\text{{dec}}_{k_3}(a', b') = x'$",
                            person_1="Alice",
                            person_2="",
                            arrow=False,
                            font_size=10,
                        ),
                    ]
                )
            ),
            mo.md(r"""
            $$\small \text{private: } s \in \mathbb{Z_q}, e \in \mathbb{Z_q} \quad \text{public: } q, f, \Delta \\
            \text{{enc}}_{k_1}(x_i) = (a_i, a_i \cdot s + \Delta \cdot x_i + e) \bmod q, \quad e \in \mathbb{Z_q} \\
            (a', b') = \text{{eval}}_{k_2}(f, (a_1, b_1), (a_2, b_2), \dots, (a_n, b_n)) \\
            (a_i, b_i) + (a_j, b_j) = (a_i + a_j, b_i + b_j)$$
            """),
        ]
    )
    return


@app.cell
def _(component, mo):
    mo.vstack(
        [
            mo.md(r"""
            ### Fully Homomorphic Encryption (Putting Everything Together)
            """),
            mo.center(
                mo.hstack(
                    [
                        component(
                            r"$\text{{enc}}_{k_1}(x_i) = (a_i, b_i)$",
                            person_1="Alice",
                            person_2="Bob",
                            arrow=True,
                            font_size=10,
                        ),
                        component(
                            r"$\text{{eval}}_{k_2}(f, (a_1, b_1), (a_2, b_2), \dots, (a_n, b_n)) = (a', b')$",
                            person_1="Bob",
                            person_2="Alice",
                            arrow=True,
                            font_size=10,
                        ),
                        component(
                            r"$\text{{dec}}_{k_3}(a', b') = x'$",
                            person_1="Alice",
                            person_2="",
                            arrow=False,
                            font_size=10,
                        ),
                    ]
                )
            ),
            mo.md(r"""
            $$\small \text{private: } s \in \mathbb{Z_q}, e \in \mathbb{Z_q} \quad \text{public: } q, f, \Delta \\
            \text{{enc}}_{k_1}(x_i) = (a_i, a_i \cdot s + \Delta \cdot x_i + e) \bmod q, \quad e \in \mathbb{Z_q} \\
            (a', b') = \text{{eval}}_{k_2}(f, (a_1, b_1), (a_2, b_2), \dots, (a_n, b_n)) \\
            (a_i, b_i) + (a_j, b_j) = (a_i + a_j, b_i + b_j) \\
            (a_i, b_i) \cdot (a_j, b_j) = (a_i \cdot a_j, a_i \cdot a_j + b_i \cdot b_j, b_i \cdot b_j) \underset{\text{relinearization}}{\rightarrow} (a_i', b_i')$$
            """),
        ]
    )
    return


@app.cell
def _(component, mo):
    mo.vstack(
        [
            mo.md(r"""
            ### Fully Homomorphic Encryption (Putting Everything Together)
            """),
            mo.center(
                mo.hstack(
                    [
                        component(
                            r"$\text{{enc}}_{k_1}(x_i) = (a_i, b_i)$",
                            person_1="Alice",
                            person_2="Bob",
                            arrow=True,
                            font_size=10,
                        ),
                        component(
                            r"$\text{{eval}}_{k_2}(f, (a_1, b_1), (a_2, b_2), \dots, (a_n, b_n)) = (a', b')$",
                            person_1="Bob",
                            person_2="Alice",
                            arrow=True,
                            font_size=10,
                        ),
                        component(
                            r"$\text{{dec}}_{k_3}(a', b') = x'$",
                            person_1="Alice",
                            person_2="",
                            arrow=False,
                            font_size=10,
                        ),
                    ]
                )
            ),
            mo.md(r"""
            $$\small \text{private: } s \in \mathbb{Z_q}, e \in \mathbb{Z_q} \quad \text{public: } q, f, \Delta \\
            \text{{enc}}_{k_1}(x_i) = (a_i, a_i \cdot s + \Delta \cdot x_i + e) \bmod q, \quad e \in \mathbb{Z_q} \\
            (a', b') = \text{{eval}}_{k_2}(f, (a_1, b_1), (a_2, b_2), \dots, (a_n, b_n)) \\
            (a_i, b_i) + (a_j, b_j) = (a_i + a_j, b_i + b_j) \\
            (a_i, b_i) \cdot (a_j, b_j) = (a_i \cdot a_j, a_i \cdot a_j + b_i \cdot b_j, b_i \cdot b_j) \underset{\text{relinearization}}{\rightarrow} (a_i', b_i') \\
            \text{{dec}}_{k_3}(a', b') = \text{round}(\frac{b' - a' \cdot s \bmod q}{\Delta})$$
            """),
        ]
    )
    return


@app.cell
def _(component, mo):
    mo.vstack(
        [
            mo.md(r"""
            ### Fully Homomorphic Encryption (Putting Everything Together)
            """),
            mo.center(
                mo.hstack(
                    [
                        component(
                            r"$\text{{enc}}_{k_1}(x_i) = (a_i, b_i)$",
                            person_1="Alice",
                            person_2="Bob",
                            arrow=True,
                            font_size=10,
                        ),
                        component(
                            r"$\text{{eval}}_{k_2}(f, (a_1, b_1), (a_2, b_2), \dots, (a_n, b_n)) = (a', b')$",
                            person_1="Bob",
                            person_2="Alice",
                            arrow=True,
                            font_size=10,
                        ),
                        component(
                            r"$\text{{dec}}_{k_3}(a', b') = x'$",
                            person_1="Alice",
                            person_2="",
                            arrow=False,
                            font_size=10,
                        ),
                    ]
                )
            ),
            mo.md(r"""
            $$\small \text{private: } s \in \mathbb{Z_q}, e \in \mathbb{Z_q} \quad \text{public: } q, f, \Delta \\
            \text{{enc}}_{k_1}(x_i) = (a_i, a_i \cdot s + \Delta \cdot x_i + e) \bmod q, \quad e \in \mathbb{Z_q} \\
            (a', b') = \text{{eval}}_{k_2}(f, (a_1, b_1), (a_2, b_2), \dots, (a_n, b_n)) \\
            (a_i, b_i) + (a_j, b_j) = (a_i + a_j, b_i + b_j) \\
            (a_i, b_i) \cdot (a_j, b_j) = (a_i \cdot a_j, a_i \cdot a_j + b_i \cdot b_j, b_i \cdot b_j) \underset{\text{relinearization}}{\rightarrow} (a_i', b_i') \\
            \text{{dec}}_{k_3}(a', b') = \text{round}(\frac{b' - a' \cdot s \bmod q}{\Delta})$$
            """),
            mo.md("""
            - <small> "Bootstrapping" is a technique that prevents "noise overflow" </small>
            """),
        ]
    )
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
            ### Full Example
            """),
            mo.center(
                mo.hstack(
                    [
                        mo.md(r"""
                    $$
                    \begin{array}{|c|c|c|}
                    \hline
                    User & Vote & x_i \\
                    \hline
                    U_1 & A & 0 \\
                    U_2 & B & 1 \\
                    U_3 & A & 0 \\
                    \hline
                    \end{array}
                    $$
            """),
                        mo.md(r"""
                    $$q = 64, s = 5, \Delta = 16, e \in \mathbb{Z_{64}} \\
                    f(x_1, x_2, \dots, x_n) = \sum_{i = 1}^{n} x_i$$
                    """),
                    ],
                    gap=5,
                ),
            ),
        ]
    )
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
            ### Full Example
            """),
            mo.center(
                mo.hstack(
                    [
                        mo.md(r"""
                    $$
                    \begin{array}{|c|c|c|}
                    \hline
                    User & Vote & x_i \\
                    \hline
                    U_1 & A & 0 \\
                    U_2 & B & 1 \\
                    U_3 & A & 0 \\
                    \hline
                    \end{array}
                    $$
            """),
                        mo.md(r"""
                    $$q = 64, s = 5, \Delta = 16, e \in \mathbb{Z_{64}} \\
                    f(x_1, x_2, \dots, x_n) = \sum_{i = 1}^{n} x_i$$
                    """),
                    ],
                    gap=5,
                ),
            ),
            mo.md(r"""
                    $$\scriptsize \text{{enc}}_{k_1}(x_i) = (a_i, a_i \cdot s + \Delta \cdot x_i + e \bmod q) \\
                    a = 1, e = 2 \implies \text{{enc}}_{k_1}(x_1) = (a_i, a_i \cdot s + \Delta \cdot x_i + e \bmod q) = (1, 1 \cdot 5 + 16 \cdot 0 + 2 \bmod 64) = (1, 7) \\
                    a = 2, e = 11 \implies \text{{enc}}_{k_1}(x_1) = (a_i, a_i \cdot s + \Delta \cdot x_i + e \bmod q) = (2, 2 \cdot 5 + 16 \cdot 1 + 11 \bmod 64) = (2, 37) \\
                    a = 3, e = 53 \implies \text{{enc}}_{k_1}(x_1) = (a_i, a_i \cdot s + \Delta \cdot x_i + e \bmod q) = (3, 3 \cdot 5 + 16 \cdot 0 + 53 \bmod 64) = (3, 4)$$
                    """),
        ]
    )
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
            ### Full Example
            """),
            mo.center(
                mo.hstack(
                    [
                        mo.md(r"""
                    $$
                    \begin{array}{|c|c|c|}
                    \hline
                    User & Vote & x_i \\
                    \hline
                    U_1 & A & 0 \\
                    U_2 & B & 1 \\
                    U_3 & A & 0 \\
                    \hline
                    \end{array}
                    $$
            """),
                        mo.md(r"""
                    $$q = 64, s = 5, \Delta = 16, e \in \mathbb{Z_{64}} \\
                    f(x_1, x_2, \dots, x_n) = \sum_{i = 1}^{n} x_i$$
                    """),
                    ],
                    gap=5,
                ),
            ),
            mo.md(r"""
                    $$\text{Alice} \rightarrow (1, 7), (2, 37), (3, 4)$$
                    """),
        ]
    )
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
            ### Full Example
            """),
            mo.center(
                mo.hstack(
                    [
                        mo.md(r"""
                    $$
                    \begin{array}{|c|c|c|}
                    \hline
                    User & Vote & x_i \\
                    \hline
                    U_1 & A & 0 \\
                    U_2 & B & 1 \\
                    U_3 & A & 0 \\
                    \hline
                    \end{array}
                    $$
            """),
                        mo.md(r"""
                    $$q = 64, s = 5, \Delta = 16, e \in \mathbb{Z_{64}} \\
                    f(x_1, x_2, \dots, x_n) = \sum_{i = 1}^{n} x_i$$
                    """),
                    ],
                    gap=5,
                ),
            ),
            mo.md(r"""
                    $$\text{Alice} \rightarrow (1, 7), (2, 37), (3, 4) \\
                    \text{Bob} \rightarrow f((a_1, b_1), (a_2, b_2), (a_3, b_3)) = (\sum_{i = 1}^{3} a_i, \sum_{i = 1}^{3} b_i) = (6, 48)$$
                    """),
        ]
    )
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
            ### Full Example
            """),
            mo.center(
                mo.hstack(
                    [
                        mo.md(r"""
                    $$
                    \begin{array}{|c|c|c|}
                    \hline
                    User & Vote & x_i \\
                    \hline
                    U_1 & A & 0 \\
                    U_2 & B & 1 \\
                    U_3 & A & 0 \\
                    \hline
                    \end{array}
                    $$
            """),
                        mo.md(r"""
                    $$q = 64, s = 5, \Delta = 16, e \in \mathbb{Z_{64}} \\
                    f(x_1, x_2, \dots, x_n) = \sum_{i = 1}^{n} x_i$$
                    """),
                    ],
                    gap=5,
                ),
            ),
            mo.md(r"""
                    $$\text{Alice} \rightarrow (1, 7), (2, 37), (3, 4) \\
                    \text{Bob} \rightarrow f((a_1, b_1), (a_2, b_2), (a_3, b_3)) = (\sum_{i = 1}^{3} a_i, \sum_{i = 1}^{3} b_i) = (6, 48) \\
                    \text{Alice} \rightarrow \text{{dec}}_{k_3}(6, 48) = \text{round}(\frac{48 - 6 \cdot 5 \bmod 64}{16}) = \text{round}(\frac{18}{16}) = \text{round}(1.125) \\
                    \equiv 1 \bmod 64$$
                    """),
        ]
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Different Schemes
    - ### BFV
    - ### BGV
    - ### CKKS
    - ### TFHE
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Applications
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Applications
    ### - Private Voting
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Applications
    ### - Private Voting
    ### - Private Cloud Computing
    - ### Healthcare, Finance, etc.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Applications
    ### - Private Voting
    ### - Private Cloud Computing
    - ### Healthcare, Finance, etc.
    ### - Privacy-Preserving Data Analysis / ML
    """)
    return


@app.cell
def _(mo):
    mo.md("""
    ## Applications
    ### - Private Voting
    ### - Private Cloud Computing
    - ### Healthcare, Finance, etc.
    ### - Privacy-Preserving Data Analysis / ML
    ### - Any Algorithm Comprised of Addition and Multiplication Operations
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## References
    "Introduction to Fully Homomorphic Encryption", Inferara, https://inferara.com/blog/fhe-intro/

    "A High-Level Technical Overview of Fully Homomorphic Encryption", Jeremy Kun, https://www.jeremykun.com/2024/05/04/fhe-overview/

    "Frequently Asked Questions about FHE", Jeremy Kun, https://www.jeremykun.com/frequently-asked-questions-about-fhe/
    """)
    return


if __name__ == "__main__":
    app.run()
