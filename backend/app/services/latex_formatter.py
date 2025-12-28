import re


def escape_latex(text: str) -> str:
    replacements = {
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
    }

    for k, v in replacements.items():
        text = text.replace(k, v)
    return text


def bullet_to_latex(text: str, keywords: list[str]) -> str:
    latex = text

    for kw in keywords:
        latex = latex.replace(
            kw,
            rf"\textbf{{{kw}}}"
        )

    return r"\item " + latex

