# --------------------------------------------------
# MATHEMATICAL RESPONSE RENDERER- New
# --------------------------------------------------

# def render_assistant_response(response: str):
#     """
#     Render AI-generated Markdown and LaTeX
#     using Streamlit's native Markdown renderer.
#     """

#     if not response:
#         return

#     response = response.replace("\r\n", "\n").strip()

#     # Remove unnecessary display commands.
#     response = response.replace(
#         r"\displaystyle",
#         "",
#     )

#     # Fix common malformed derivative notation.
#     response = re.sub(
#         r"(\\frac\{d\}\{dx\})\s*,\s*",
#         r"\1",
#         response,
#     )

#     response = re.sub(
#         r"(\\frac\{dy\}\{dx\})\s*,\s*",
#         r"\1",
#         response,
#     )

#     # Render Markdown and LaTeX together.
#     st.markdown(
#         response,
#         unsafe_allow_html=False,
#     )

#--------------------------------------------------
#MATHEMATICAL RESPONSE RENDERER
#--------------------------------------------------

def render_assistant_response(response: str):
    """
    Render Markdown and mathematical expressions.

    Supports:
    - [ equation ]
    - ( equation )
    - $$ equation $$
    - Inline mathematics
    - Common malformed derivative notation
    - Multiple equations on separate lines
    """

    if not response:
        return

    response = response.replace("\r\n", "\n")
    response = clean_latex(response)

    lines = response.split("\n")

    text_buffer = []

    def flush_text():

        if text_buffer:

            text = "\n".join(text_buffer).strip()

            if text:

                st.markdown(
                    text,
                    unsafe_allow_html=False,
                )

            text_buffer.clear()

    def render_equation(equation):

        equation = clean_latex(equation)

        if equation:

            flush_text()

            st.latex(equation)

    collecting_math = False
    math_delimiter = None
    math_buffer = []

    for line in lines:

        stripped = line.strip()

        if not stripped:

            if not collecting_math:
                text_buffer.append("")

            continue

        # ------------------------------------------
        # MULTILINE EQUATIONS
        # ------------------------------------------

        if collecting_math:

            if math_delimiter == "square":

                if "]" in stripped:

                    content = stripped.rsplit("]", 1)[0]

                    if content:
                        math_buffer.append(content)

                    render_equation(
                        "\n".join(math_buffer)
                    )

                    math_buffer.clear()
                    collecting_math = False
                    math_delimiter = None

                else:

                    math_buffer.append(stripped)

                continue

            elif math_delimiter == "dollar":

                if "$$" in stripped:

                    content = stripped.split("$$", 1)[0]

                    if content:
                        math_buffer.append(content)

                    render_equation(
                        "\n".join(math_buffer)
                    )

                    math_buffer.clear()
                    collecting_math = False
                    math_delimiter = None

                else:

                    math_buffer.append(stripped)

                continue

        # ------------------------------------------
        # SQUARE-BRACKET EQUATIONS
        # ------------------------------------------

        if stripped.startswith("["):

            content = stripped[1:].strip()

            if "]" in content:

                equation = content.rsplit("]", 1)[0].strip()

                if (
                    "=" in equation
                    or r"\frac" in equation
                    or r"\boxed" in equation
                    or r"\begin{" in equation
                ):

                    render_equation(equation)

                    continue

            elif (
                "=" in content
                or r"\frac" in content
                or r"\boxed" in content
            ):

                flush_text()

                collecting_math = True
                math_delimiter = "square"

                math_buffer.append(content)

                continue

        # ------------------------------------------
        # DOLLAR DISPLAY EQUATIONS
        # ------------------------------------------

        if stripped.startswith("$$"):

            content = stripped[2:]

            if "$$" in content:

                equation = content.split("$$", 1)[0].strip()

                render_equation(equation)

                continue

            flush_text()

            collecting_math = True
            math_delimiter = "dollar"

            if content.strip():
                math_buffer.append(content.strip())

            continue

        # ------------------------------------------
        # PARENTHESIZED DERIVATIVE EQUATIONS
        # ------------------------------------------

        if (
            stripped.startswith("(")
            and stripped.endswith(")")
            and r"\frac" in stripped
            and "=" in stripped
        ):

            equation = stripped[1:-1].strip()

            render_equation(equation)

            continue

        # ------------------------------------------
        # INLINE MATHEMATICS
        # ------------------------------------------

        # Fix common malformed derivative expressions
        stripped = re.sub(
            r"(\\frac\{d\}\{dx\})\s*,\s*",
            r"\1",
            stripped,
        )

        text_buffer.append(stripped)

    # Render remaining content

    if collecting_math and math_buffer:

        render_equation(
            "\n".join(math_buffer)
        )

    flush_text()
