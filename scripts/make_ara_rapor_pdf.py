from pathlib import Path

from fpdf import FPDF


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "Ara_Rapor.md"
OUT = ROOT / "Ara_Rapor.pdf"


def clean(text: str) -> str:
    return (
        text.replace("**", "")
        .replace("`", "")
        .replace("×", "x")
        .replace("—", "-")
        .replace("–", "-")
        .replace("‑", "-")
        .replace(r"\(B = 500n\)", "B = 500n")
        .replace(r"\(B = 200n\)", "B = 200n")
        .replace(r"\(n\)", "n")
        .replace("$", "")
        .replace(r"\(", "")
        .replace(r"\)", "")
        .replace(r"\times", "x")
        .replace(r"\*", "*")
    )


def main() -> None:
    lines = SRC.read_text(encoding="utf-8").splitlines()
    pdf = FPDF(format="A4")
    pdf.set_margins(18, 18, 18)
    pdf.set_auto_page_break(auto=True, margin=18)
    pdf.add_page()
    pdf.add_font("ArialTR", "", r"C:\Windows\Fonts\arial.ttf")
    pdf.add_font("ArialTR", "B", r"C:\Windows\Fonts\arialbd.ttf")
    usable = pdf.w - pdf.l_margin - pdf.r_margin

    for raw in lines:
        line = clean(raw.rstrip())
        if not line:
            pdf.ln(3)
            continue
        if set(line) <= {"-", " "}:
            continue
        if line.startswith("# "):
            pdf.set_font("ArialTR", "B", 14)
            pdf.multi_cell(usable, 8, line[2:])
            pdf.ln(2)
        elif line.startswith("## "):
            pdf.ln(2)
            pdf.set_font("ArialTR", "B", 12)
            pdf.multi_cell(usable, 7, line[3:])
            pdf.ln(1)
        elif line.startswith("### "):
            pdf.set_font("ArialTR", "B", 11)
            pdf.multi_cell(usable, 6, line[4:])
        elif line.startswith("|"):
            pdf.set_font("ArialTR", "", 8)
            pdf.multi_cell(usable, 4.5, line)
        else:
            pdf.set_font("ArialTR", "", 10)
            pdf.multi_cell(usable, 5.5, line)

    pdf.output(str(OUT))
    print(OUT, OUT.stat().st_size)


if __name__ == "__main__":
    main()
