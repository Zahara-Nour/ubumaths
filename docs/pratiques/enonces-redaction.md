---
couvre: []
verifie: 2026-12-15
---

# Rédiger l'énoncé d'un modèle de question — au plus court

Règle de rédaction des énoncés de modèles, décidée par David le 2026-12-15 (chantier
`corrections-modeles`, décision R2). Elle vaut pour **tout modèle neuf**, quelle que soit la skill qui
l'écrit (`couvrir-niveau`, `idees-rubrique`, `automatismes`, `series-chapitre`). Les énoncés publiés qui ne
la suivent pas seront repris par un lot relu sur une page à cocher (étape 6 du chantier), jamais au fil de
l'eau. Pour la correction, voir [corrections-redaction.md](corrections-redaction.md).

**Pourquoi** : la **correction simple** (voir [CONTEXT.md](../../CONTEXT.md)) recopie les lignes de
l'énoncé qui portent une case, complétées. Un énoncé court donne une correction courte. Une consigne qui
répète la phrase à trou, ou une question suivie d'une case seule, s'y retrouvent en double.

## Les quatre règles

1. **La phrase à trou remplace la question.** Ce que l'élève doit trouver est la case d'une phrase
   affirmative, pas la réponse à une question posée avant.
2. **Pas de consigne qui répète la phrase à trou.** Si la phrase à trou dit déjà ce qu'on cherche, la
   consigne en tête est en trop.
3. **Pas de question suivie d'une case seule** (sur sa ligne, ou après « Réponse : »). La question devient la
   phrase à trou, et une précision attendue (l'unité, l'arrondi) reste entre parenthèses dans la phrase.
4. **Un calcul à faire est seul sur sa ligne** : `Calcule :` puis `$$3+5=?$$`, et non `Calcule $3+5=?$.`
   dans la phrase.

## Exemples

| À éviter                                                                                             | À écrire                                                                                           |
| ---------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------- |
| `Une suite arithmétique a pour raison $3$. Calcule le terme qui suit $5$. Le terme suivant est $?$.` | `Une suite arithmétique a pour raison $3$. L'un de ses termes vaut $5$. Le terme suivant est $?$.` |
| `Quelle est la durée de cet épisode ? (n'oublie pas l'unité)` puis `$?$` sur sa ligne                | `La durée de cet épisode est $?$ (n'oublie pas l'unité).`                                          |
| `Quelle est l'image de $3$ par $f$ ?` puis `Réponse : $?$`                                           | `L'image de $3$ par $f$ est $?$.`                                                                  |
| `Calcule $3+5=?$.`                                                                                   | `Calcule :` puis, à la ligne, `$$3+5=?$$`                                                          |
| `Simplifie la fraction $\dfrac{12}{18}$. Sous forme simplifiée, $\dfrac{12}{18}=?$.`                 | `Simplifie :` puis, à la ligne, `$$\dfrac{12}{18}=?$$`                                             |

## Ce que la règle ne change pas

- Une **consigne utile** reste : celle qui dit la forme exigée (« en écriture décimale », « une puissance
  de $(-3)$ », voir [couvrir-un-niveau.md](couvrir-un-niveau.md) § 5) ou la méthode imposée (« sans
  calculatrice »). Seule celle qui redit la phrase à trou part.
- Une question **sans case de saisie** garde sa forme de question : choix (QCM), geste (placer, tracer,
  ranger), figure à compléter.
- Le contexte d'un problème (données, situation) reste avant la phrase à trou.
- La consigne d'exercice commune à une série imprimée (`exerciseInstruction`) n'est pas l'énoncé.

## Rendu vérifié

Le calcul seul sur sa ligne a été rendu le 2026-12-15 dans une série imprimée (`buildSerie`, puis
`pnpm fiche:verifier`, avec le compilateur de la prod). À l'énoncé, il est centré et la case devient
« …… ». Au corrigé, la réponse est en gras à la place de la case. Une fraction (`\dfrac`) y reste lisible,
et aucune colonne ne déborde. À l'écran, c'est déjà la forme de 113 énoncés publiés (relevé du
2026-12-14).
