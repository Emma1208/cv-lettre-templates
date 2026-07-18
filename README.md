# CV & Lettre de Motivation — Templates réutilisables

Templates multi-format (PDF / DOCX / LaTeX) pour KAKESA MUDIMBA Emmanuel-Dieudonné,
pensés pour être réutilisés à chaque nouvelle candidature sans repartir de zéro.

## Contenu

| Dossier | Description |
|---------|-------------|
| `cv-master-template/` | CV (sections I→VIII), palette navy, photo, puces. Générateurs PDF/DOCX/LaTeX. |
| `lettre-motivation-template/` | Lettre de motivation (modèle RDC). Générateurs PDF/DOCX/LaTeX + PDF template. |

## Utilisation rapide

### CV
1. Remplir `cv-master-template/scripts/cv_data.py`
2. `python3 cv-master-template/scripts/make_pdf.py`
3. `python3 cv-master-template/scripts/make_docx_raw.py`
4. Compiler `cv-master-template/templates/CV_template.tex` avec `pdflatex`

### Lettre de motivation
1. Remplir `lettre-motivation-template/scripts/lettre_data.py`
2. `python3 lettre-motivation-template/scripts/make_lettre_pdf.py`
3. `python3 lettre-motivation-template/scripts/make_lettre_docx.py`
4. Compiler `lettre-motivation-template/templates/LETTRE_MOTIVATION.tex` avec `pdflatex`

Le PDF de lettre prêt (`LETTRE_MOTIVATION.pdf`) est dans
`lettre-motivation-template/assets/`.

## Environnement
Généré sous Termux PRoot (Pillow indisponible) → PDF via `fpdf2` + polices DejaVu ;
DOCX généré à la main (OOXML) ; puce `⮚` dans DOCX/LaTeX, `►` dans le PDF.
