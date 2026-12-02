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

## Pièges

- Une écriture hors de la liste blanche de `isSafeLatex` (`\unit{…}`, `\placeholder{}`) fait
  tomber sa ligne du stockage à la relecture.
- L'unité des angles n'est pas gardée : le lycée rouvre toujours en radians (décision 23).
