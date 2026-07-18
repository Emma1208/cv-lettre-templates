# -*- coding: utf-8 -*-
"""Lettre de motivation ciblée ENSEIGNANT (professeur de comptabilité / cours
commerciaux). Identité KAKESA. Réutilise la structure validée du template :
expéditeur (nom gauche + date même ligne droite), destinataire en dessous à
droite aligné à gauche, Objet→Salutation→Corps, signature toute à droite.
Orthographe et accents corrigés."""

LETTRE = {
    "expediteur": {
        "nom": "KAKESA MUDIMBA Emmanuel-Dieudonné",
        "adresse": "N° 3, AV. TUNGILA, Q/ BIANDA, C/ MONT NGAFULA",
        "tel": "Tel : +243 81 849 16 01",
        "email": "Email : kakesamudimba@gmail.com",
    },
    "date_lieu": "Kinshasa, 01 / 06 / 2026",
    "destinataire": {
        "ligne1": "A Monsieur le Directeur",
        "ligne2": "de l'Établissement scolaire",
        "ligne3": "KINSHASA",
    },
    "salutation": "Monsieur le Directeur,",
    "objet": "Candidature au poste de Professeur de Comptabilité et de cours à caractère commercial",
    "corps": [
        "Par la présente, j'ai l'honneur de soumettre ma candidature au poste "
        "de Professeur de Comptabilité et de cours à caractère commercial au sein "
        "de votre établissement.",
        "Titulaire d'une Licence en Sciences économiques et de gestion, option "
        "Gestion Financière de l'Université de Kinshasa, j'exerce depuis 2024 comme "
        "professeur de Comptabilité et de cours commerciaux au Complexe Scolaire "
        "Sagesse2, ainsi que comme professeur de Mathématiques au Complexe Scolaire "
        "Minga la Paix, où j'assure le suivi pédagogique et l'évaluation des élèves.",
        "Ma pratique de l'encadrement à domicile en Comptabilité 1 et 2, jointe à "
        "un stage à la Direction Règlementation et Qualité Comptable du ministère "
        "des Finances, m'a permis de développer une pédagogie claire, structurée et "
        "adaptée au rythme des apprenants. Je maîtrise les référentiels OHADA et "
        "l'usage des outils bureautiques (Word, Excel).",
        "Dynamique, rigoureux et sensible à la réussite des élèves, je souhaite "
        "mettre mon savoir-faire au service de votre institution et contribuer à "
        "la formation d'une jeunesse compétente en gestion et en finance.",
        "Je vous remercie de l'attention accordée à ma candidature et me tiens à "
        "votre entière disposition pour un entretien. Vous trouverez ci-joint mon "
        "curriculum vitae.",
    ],
    # ---- Formule de politesse (1 ligne : suite directe après la virgule) ----
    "formule": [
        "Je vous prie d'agréer, Monsieur le Directeur, l'assurance de ma considération distinguée.",
    ],
    "signature_nom": "KAKESA MUDIMBA Emmanuel-Dieudonné",
    "signature_image": None,
    "photo": None,
}
