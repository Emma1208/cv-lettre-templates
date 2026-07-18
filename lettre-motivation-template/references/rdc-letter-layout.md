# Mise en page canonique — Lettre de motivation RDC (validée)

Convention validée par l'utilisateur après 3 corrections successives. Ne pas
improviseer l'ordre ni l'alignement.

## Ordre vertical (haut -> bas) et alignement
1. **LIGNE 1** (côte à côte, 2 minipages/cellules) :
   - GAUCHE : `expediteur.nom` (navy gras).
   - DROITE (aligné en haut, même ligne) : `date_lieu`.
   - ❌ La date ne va PAS sous le nom. ❌ Le destinataire ne va PAS sur cette ligne.
2. **Sous le nom, à GAUCHE** : adresse, tel, email de l'expéditeur (cellule
   gauche de la 2e ligne du tableau, ou minipage séparé).
3. **Destinataire** : EN-DESSOUS du bloc expéditeur, aligné à **DROITE**
   (cellule droite de la 2e ligne / minipage `\hfill \raggedleft`).
   Lignes : ligne1 « A Monsieur le Directeur des Ressources Humaines »,
   ligne2 « de DELOITTE RDC », ligne3 « KINSHASA / GOMBE ».
   ❌ Destinataire à gauche = correction demandée puis annulée ; rester à droite.
4. **Objet :** (navy gras, pleine largeur).
5. **Formule d'appel / salutation** (« Monsieur le Directeur, ») :
   AU-DESSUS du corps, DONC SOUS l'Objet. Ordre = Objet -> Salutation -> Corps.
   ❌ Ne jamais mettre la salutation au-dessus de l'Objet.
6. **Corps** (paragraphes), **formule de politesse** (2 lignes),
   **signature** (nom dactylographié, navy gras).
   - Convention signature validée (demande « dernier nom à droite ») : le
     post-nom / dernier élément est aligné à DROITE sur la même ligne que le
     début du nom. Rendu : `KAKESA MUDIMBA` (gauche) | `Emmanuel-Dieudonné`
     (droite). Implémentation par format :
       * fpdf2 : `pdf.cell(95,6, debut, new_x="RIGHT", new_y="TOP")` puis
         `pdf.cell(0,6, der, align="R", new_x="LMARGIN", new_y="NEXT")`.
       * DOCX : tableau 2 colonnes ; cellule gauche = debut, cellule droite =
         `der` avec `<w:jc w:val="right"/>`.
       * LaTeX : `\begin{minipage}{0.48\textwidth} debut \end{minipage} \hfill
         \begin{minipage}{0.48\textwidth}\raggedleft der \end{minipage}`.
   - ⚠️ AMBIGUÏTÉ « le nom en dessous du corps » : l'utilisateur parle de la
     **SIGNATURE** (bas de lettre), JAMAIS du bloc expéditeur (haut). Ne pas
     modifier l'expéditeur pour ce type de demande. En cas de doute, clarifier.

## Points de contrôle fréquents
- Quand on remplace l'identité de l'expéditeur, changer AUSSI `signature_nom`
  (champ séparé). Vérifier en fin de génération qu'aucune trace de l'ancienne
  identité ne subsiste (ex. plus de « MBULU » dans le PDF/DOCX).
- Numéros de référence masqués « **** » dans une source doivent être remplacés
  par les vrais chiffres une fois connus.

## Coordonnées fpdf2 typiques (A4)
- Marges 18 mm. `y0 = 18` (pt) pour la 1re ligne.
- Nom : `set_xy(MARGIN, y0)`, date : `set_xy(w - MARGIN - 80, y0)`.
- Destinataire droite : `set_xy(w - MARGIN - 80, exp_bottom + 4)`,
  `multi_cell(80, 5, ..., align="R")`.
