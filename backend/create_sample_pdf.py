import os
import fitz


def main() -> None:
    os.makedirs("backend/uploads", exist_ok=True)
    doc = fitz.open()
    page = doc.new_page()
    text = (
        "Cong thuc mau (nhieu hon):\n"
        "$E=mc^2$\n"
        "$$x = \\frac{-b \\pm \\sqrt{b^2-4ac}}{2a}$$\n"
        "\\(a^2+b^2=c^2\\)\n"
        "\\[\\int_0^1 x^2 dx = 1/3\\]\n"
        "$\\sin^2 x + \\cos^2 x = 1$\n"
        "$\\tan x = \\frac{\\sin x}{\\cos x}$\n"
        "$$\\frac{d}{dx}\\left(\\ln x\\right) = \\frac{1}{x}$$\n"
        "$$\\sum_{k=0}^{n} \\binom{n}{k} x^{k} y^{n-k}$$\n"
        "\\(\\lim_{x \\to 0} \\frac{\\sin x}{x} = 1\\)\n"
        "\\[\\int_0^{\\infty} e^{-ax} \\cos(bx) \\, dx = \\frac{a}{a^2+b^2}\\]\n"
        "$\\nabla \\cdot \\vec{E} = \\frac{\\rho}{\\varepsilon_0}$\n"
        "$\\nabla \\times \\vec{E} = -\\frac{\\partial \\vec{B}}{\\partial t}$\n"
        "$$\\iint_D (x^2 + y^2) \\, dx \\, dy$$\n"
        "\\(\\forall \\epsilon > 0, \\exists \\delta > 0\\)\n"
        "$$\\int_a^b f(x)\\,dx \\approx \\sum_{i=1}^n f(x_i)\\,\\Delta x$$\n"
        "$\\Pr(A \\mid B) = \\frac{\\Pr(A \\cap B)}{\\Pr(B)}$\n"
        "$\\mathrm{Var}(X)=E[X^2]-E[X]^2$\n"
        "$$f(x) = \\begin{cases} x^2, & x \\ge 0 \\\\ -x, & x < 0 \\end{cases}$$\n"
        "\\[\\iint_{\\mathbb{R}^2} e^{-(x^2+y^2)} \\, dx \\, dy = \\pi\\]\n"
        "$$\\frac{1}{n} \\sum_{i=1}^{n} x_i$$\n"
        "$\\log_a b = \\frac{\\ln b}{\\ln a}$\n"
        "$$\\alpha^2 + \\beta^2 + \\gamma^2 = 1$$\n"
        "\\(\\oint_C \\vec{F} \\cdot d\\vec{r}\\)\n"
        "$$\\det\\begin{pmatrix} a & b \\\\ c & d \\end{pmatrix} = ad - bc$$\n"
        "$\\lim_{n\\to\\infty} (1+\\frac{1}{n})^n = e$\n"
        "$$\\mathcal{L}\\{f(t)\\} = \\int_0^{\\infty} e^{-st} f(t) dt$$\n"
        "\\[\\sum_{n=1}^{\\infty} \\frac{1}{n^2} = \\frac{\\pi^2}{6}\\]"
    )
    page.insert_text((72, 72), text, fontsize=12)
    doc.save("backend/uploads/sample_formulas.pdf")
    doc.close()
    print("Created backend/uploads/sample_formulas.pdf")


if __name__ == "__main__":
    main()
