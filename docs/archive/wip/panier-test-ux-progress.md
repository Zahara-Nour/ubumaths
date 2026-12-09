# Chantier `panier-test-ux` — « Ma série » et passage d'une série

## Reprendre ici

_Mis à jour le 2026-12-09, après #3816._

- **État** : **chantier CLOS le 2026-12-09** (journal archivé). Décisions 1 à 6 de la phase 0 toutes livrées et mergées : PR A #3811 (décisions 1, 2), PR B #3814 (3, 4, 5), PR C #3816 (6, cadre de la solution mesuré, V279 clos). Rien de déployé.
- **Prochaine action** : aucune. Durable dans `docs/systeme/questions.md` (panier, lignes à 0, lenteur, champ de réponse), `evaluations.md` (plein écran), `ubumark.md` (cadre mesuré).
- **En attente de David** : mise en prod (`pnpm deploy:prod`) à sa demande seulement.
- **Pièges en cours** : cadre mesuré à revoir si arnog/mathlive#3108 (`\enclose{roundedbox}` à la taille du contenu) est publiée ; règle `:host` sans `!important` battue par `* { padding: 0 }` de la page.
- **Worktree / branche** : aucun.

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

### 2026-12-09 — PR C (décision 6)

- Cadre de la solution mesuré : `colorLatex(…, boxed)` écrit `\class{cadre-mesure}{\hspace{6px}…\hspace{6px}}` (`framedLatex`, `src/lib/utils/measured-frame-latex.ts`) ; `MathInline` attache `measuredFrames` (`src/lib/components/markdown/measured-frame.ts`) aux formules marquées : caractères mesurés dans le shadow DOM, cadre arrondi posé par-dessus, couleur des caractères. Tous les lieux passent par `MathInline` (correction en ligne, bloc aligné, réponse attendue seule, `solutionMarkdown`, verso de FlashCard).
- Repère local par trois sondes : juste sur la carte retournée (miroir 3D) ; recalage au rendu paresseux, au redimensionnement, à la fin d'une transition.
- Verso de carte : le cadre débordait de la formule et la zone qui défile le rognait → la formule est rembourrée en hauteur juste assez (feuille adoptée `:host`, `!important`, jamais de style en ligne : le test de sécurité du résultat attendu interdit `style=` dans le HTML).
- Bloc aligné : interligne `\\[6px]`, le cadre ne touche plus la ligne du dessus.
- V279 clos : `\class`, `\htmlStyle`, `\cssId` lus par leur contenu, `\hspace`/`\kern` muets (« x différent de 3, puis, égale moins 9 sur 7 »).
- Tests : `cadre-mesure.svelte.test.ts` (fraction dans le cadre, cadre dans la boîte, miroir, aucun `style` ; rouge sans le correctif : aucun cadre), `french.test.ts` (3 cas rouges avant). Rendu vu : `/dev/cadres` (Chromium clair et sombre, Firefox, grande taille), verso de `/dev/carte-question` (Chromium).
- CI de #3816 : 1er passage rouge sur `cadre-mesure.svelte.test.ts` (cadre comparé avant le recalage dû au chargement des polices) ; test qui attend le recalage (`expect.poll`), vert au 2e passage. Mergée le 2026-12-09.
