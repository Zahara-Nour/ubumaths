---
couvre:
  - 'src/lib/calculator/**'
  - 'src/lib/components/calculator/**'
  - 'src/routes/(public)/nouvelle-calculatrice/**'
---

# La calculatrice

> En construction (chantier [`calculatrice`](../wip/calculatrice-progress.md), décisions et phase 0
> dans son journal). Écrite à K1 (2026-12-02) ; complétée à chaque PR, versée en entier à la fin.
> À ne pas confondre avec les **guides calculatrices** ([guides-calculatrices.md](guides-calculatrices.md))
> ni avec la page NumWorks `(protected)/calculatrice`.

## À quoi ça sert

Une calculatrice à nous : sur une page publique (devoirs à la maison) et, plus tard, dans un modèle
de question (K3). Un moteur, deux **préréglages**, Collège et Lycée, qui ne diffèrent que par leurs
applications, leurs commandes et l'unité des angles (`presets.ts`).

## Ce qui est là (K1)

- **Page** `/nouvelle-calculatrice` (adresse provisoire), **404 hors développement** : masquée en
  prod jusqu'à ce que David l'ouvre.
- **Coquille** (`Calculator.svelte`) : choix Collège / Lycée la première fois, accueil à tuiles ;
  les applications pas encore construites sont marquées « Bientôt » (`READY_APPS`).
- **Calculs** (`CalculsApp.svelte`, `calculs.ts`) : la saisie est le `NaturalField` de l'Atelier ;
  sa ligne LaTeX devient un texte par `calcTextOf`, puis passe par la porte du registre
  (`WebReplEngine.executeTyped`) avec un contexte de calcul sans noms (`names` vide,
  `fullPrecision: true`, `angleUnit`). **La calculatrice ne calcule rien elle-même** : elle choisit
  ce qu'elle accepte et habille la réponse.
  - Refusés avant le registre : une opération en tête (`+3` ; pas d'`Ans` implicite), les
    définitions (`a = 5` : « pas encore », au collège comme au lycée, d'ici K7), les commandes
    hors préréglage, `log`, et au collège ln / exp / e / valeur absolue / racine n-ième, derrière une
    commande aussi (`simplifier ln(x)`). Après un
    refus, la ligne reste dans la saisie, à corriger ; le refus s'inscrit dans l'historique.
  - Commandes en mots (`PRESET_COMMANDS`) : factoriser, développer, simplifier dans les deux
    préréglages ; dériver, limite, domaine, réciproque au lycée seulement. Les lettres d'un
    calcul passent aux deux (`3x + 2x` → `5x`, réponse du registre), sauf `e`, toujours le nombre
    d'Euler, refusé au collège.
  - `Ans` : la dernière réponse de calcul, entre parenthèses ; la pleine précision quand l'exacte
    garde une fonction trigonométrique (elle serait relue dans l'unité du moment).
  - Habillage (`significant.ts`) : exacte `=` / `≈` approchée à 7 chiffres significatifs, lue sur
    `fullDecimal` sans flottant ; notation scientifique à partir de 10¹⁰ et sous 10⁻⁴ ; en degrés,
    une exacte qui garde cos / sin / tan ou une réciproque n'est montrée qu'en approchée.
- **État** (`storage.ts`) : dans le `localStorage` (`chiphre-calculatrice`), un état par
  préréglage (application ouverte, 100 lignes, `Ans`) ; relu par Zod ligne par ligne, chaque
  formule passée par `isSafeLatex` (elle est rendue en `{@html}`). Rien ne part au serveur.

## Le clavier (K2)

- **Jamais le clavier de MathLive** sur la saisie : `NaturalField` reçoit `mathliveKeyboard={false}`
  (`mathVirtualKeyboardPolicy = 'manual'`, icône ⌨ cachée) ; le clavier du téléphone ne s'ouvre pas
  non plus (MathLive écoute un élément `inputmode="none"`). Les touches passent par
  `NaturalField.press(action)`, qui insère comme une frappe (un opérateur finit le mot et sort d'un
  dénominateur simple). Les touches ne prennent pas le focus (`pointerdown` empêché).
- **Contenu** (`keyboard.ts`) : pavé fixe 4 × 6 (`fixedPad` : 7 8 9 ( ) ⌫ · 4 5 6 × ÷ ▢/▢ · 1 2 3
  - − x · 0 , ×10ⁿ Ans ↵), la touche de l'application en accent (`x` ; « ÷ reste » au collège
    viendra avec K6) ; bloc de 12 touches par préréglage (`appBlock`) ; « Outils » par familles
    (`toolFamilies` : commandes acceptées, comparer, trigonométrie, puissances et racines, lettres).
    Ni appui long, ni « 2nde ».
- **Selon l'appareil** (`CalculsApp.svelte`, `matchMedia`) : au doigt (`pointer: coarse`), le
  clavier entier sous la saisie, ⌄ le cache, « Clavier » le rend, RAD / DEG et « Tout effacer »
  dans sa barre fine ; tablette à l'horizontale (≥ 768 px), saisie à gauche et clavier à droite,
  sans refaire le champ (la saisie survit à la rotation). À la souris : les 12 touches sous la
  saisie avec leur raccourci en petit (`sqrt`, `^2`, `abs`…), « Pavé » ouvre le clavier entier.
- **Raccourcis** : chaque raccourci affiché donne la touche (test de composant) ; `abs`, absent de
  MathLive, est ajouté au seul champ de la calculatrice (`CALCULATOR_SHORTCUTS`, prop
  `extraShortcuts` de `NaturalField`).
- Entrée répétée sur une ligne refusée ne la remet pas dans l'historique (`isRepeatedRefusal`) ;
  ↑ après un refus rend la ligne d'avant, pas celle déjà affichée (`NaturalField.recall`).

## Pièges

- Une écriture hors de la liste blanche de `isSafeLatex` (`\unit{…}`, `\placeholder{}`) fait
  tomber sa ligne du stockage à la relecture.
- L'unité des angles n'est pas gardée : le lycée rouvre toujours en radians (décision 23).
