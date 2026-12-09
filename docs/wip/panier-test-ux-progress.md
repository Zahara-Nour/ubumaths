# Chantier `panier-test-ux` — « Ma série » et passage d'une série

## Reprendre ici

_Mis à jour le 2026-12-09, PR B ouverte (revues faites)._

- **État** : PR B (branche `feat/panier-test-ux-serie`) faite pour les décisions 3, 4, 5 : modèles de la série seuls (`/api/questions/templates/series`), plein écran (calque + navigateur au clic), champ de réponse centré sans ☰ ni texte d'aide. Revues `code-reviewer` + `security-auditor` faites et corrigées ; PR ouverte, CI à suivre puis merge.
- **Décision 6 (cadre)** : cause trouvée, pas corrigée. MathLive 0.111.4 refuse `display` dans `\htmlStyle` : le cadre a la hauteur de la police, une fraction ou une racine en déborde, dans le bloc `aligned` comme ailleurs. `\bbox[3px, border: …]` entoure juste, mais coins carrés. Comparaison sur `/dev/cadres` (colonne `bbox`, section « bloc aligné »).
- **En attente de David** : cadre carré par `\bbox` tout de suite, ou garder l'arrondi (défectueux) jusqu'à arnog/mathlive#3108 ?
- **Pièges en cours** : serveur de dev du worktree sur 5177, lancé par `env -u PUBLIC_SUPABASE_URL …` ; données de test : modèle local `e32c95b0-6da2-42bd-8628-5aced23320c2`. Le libellé lu (aria-label) d'une solution encadrée épelle « htmlStyle d i s p l a y… », et son MathML perd la solution : écart d'accessibilité à inscrire.
- **Worktree / branche** : `../ubumaths-wt-panier-test-ux-serie`, `feat/panier-test-ux-serie`.

## Décisions de phase 0 (David, 2026-12-09)

1. Panier : la carte « Actions disponibles » devient une barre sous le titre, icônes seules + infobulles ; Partager ouvre une fenêtre ; Vider rejoint la barre ; Commencer seul en couleur d'accent. **Export PDF gardé** (encore une alerte « à venir »).
2. Répétitions à 0 : la ligne reste, atténuée, « 0 question : ignorée » ; seule la corbeille la retire ; les lignes à 0 n'entrent ni dans le test, ni dans le lien, ni dans l'enregistrement ; toutes à 0 → actions indisponibles.
3. Plein écran : niveau 2 (sans en-tête ni menu, comme l'Atelier) automatique, niveau 1 (navigateur) au clic qui lance ; **toutes les formes** de série.
4. Lenteur : la page de test lit tous les modèles publiés (15,6 Mo, 3 Mo compressés, 2,4 à 4,6 s avant le premier octet, mesuré en prod le 2026-12-09) → ne lire que ceux de la série.
5. Champ de réponse : ☰ retiré et « Remplissez les blancs » supprimé **partout** ; centré **dans les séries seulement**.
6. Cadre de la correction : contournement `\htmlStyle` déjà en place (commit `7d31315`, PR MathLive arnog/mathlive#3108 toujours ouverte) ; défaut restant dans le bloc `aligned` (réponse fausse + solution).

## Journal

- 2026-12-09 — PR A : `questionCart` accepte 0 (`activeItems`), `CartQuestionCard` atténuée à 0, `IconActionButton`, barre d'actions et fenêtre de partage. Tests : store (rouges sans le correctif), page, carte. Rendu vu (Playwright, ordi) : barre, infobulle, ligne à 0, fenêtre de partage.
- 2026-12-09 — Revue Sonnet de la PR A : 3 points (totaux du catalogue avec lignes à 0, infobulle au clavier, « Ajouter » d'un lien qui remet une ligne à 0 en jeu). Arrêt pour `/clear` avant les corrections.

### 2026-12-09 — revue de la PR A corrigée

- `MySeriesPreview` et `MySeriesDock` comptent sur `activeItems` : « 1 question · environ 1 min · 1 à 0 », ligne à 0 listée en « ×0 », estompée ; la barre du téléphone reste tant qu'il y a des lignes.
- `IconActionButton` : les propriétés du déclencheur passent de l'enveloppe au bouton (l'enveloppe était un second arrêt de tabulation et le focus du bouton n'ouvrait rien) ; le bouton indisponible garde le survol (`aria-disabled:pointer-events-auto`). Test rouge sur l'ancienne version, vert après.

### 2026-12-09 — PR B

- Décision 4 : `fetchSeriesTemplates(ids)` (cache) + route `templates/series` (anonyme, publiés, ≤ 50 UUID, en-têtes de cache partagés avec `/all`). Test de page rouge sur l'ancienne page (lisait `/all`), vert après.
- Décision 5 : ☰ masqué dans toute case de `FillBlanksInput`, texte d'aide retiré ; `centerBlanks` dans Contrôle blanc, Course, Saisie. Rendu vu (Playwright, ordi et téléphone).
- Décision 3 : calque `.series-fullscreen` (toutes formes) ; `browser-fullscreen.ts` au « Commencer » du panier (sauf En classe) et à « C'est parti ! » ; sortie au départ de la page. Rendu vu : 5 formes sans en-tête ni menu.
- Décision 6 : voir « Reprendre ici ». Flash-cards : le « x = ? » statique reste aligné à gauche (pas de champ de réponse, hors décision 5).
- Revues : `security-auditor` sans finding bloquant (`/series` sorti du handle d'élévation, comme `/all`) ; `code-reviewer` : « Retour en haut » de la Course mort dans le calque (corrigé : conteneur qui défile ; test rouge sans), série sans modèle publié démarrée vide (message), erreur de lecture journalisée, hauteur d'« En classe » sans l'en-tête.
