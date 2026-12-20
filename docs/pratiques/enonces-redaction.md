---
rubrique: claude
couvre:
  - src/lib/questions/review/statement-style.ts
verifie: 2026-12-15
---

# Rédiger l'énoncé d'un modèle de question

Règle de rédaction des énoncés de modèles, décidée par David le 2026-12-15 (chantier
`corrections-modeles`, décisions R2 et R10). Elle vaut pour **tout modèle neuf**, quelle que soit la skill qui
l'écrit (`couvrir-niveau`, `idees-rubrique`, `automatismes`, `series-chapitre`). Les énoncés publiés qui ne
la suivent pas seront repris par un lot relu sur une page à cocher (étape 6 du chantier), jamais au fil de
l'eau. Pour la correction, voir [corrections-redaction.md](corrections-redaction.md).

**Pourquoi** : la **correction simple** (voir [CONTEXT.md](../../CONTEXT.md)) recopie les lignes de
l'énoncé qui portent une case, complétées. Un énoncé court donne une correction courte. Une consigne qui
répète la phrase à trou, ou une question suivie d'une case seule, s'y retrouvent en double.

## En clair

### Ce que ça fait

Cette page fixe la façon d'écrire l'énoncé d'un modèle de question : le plus court possible, sous
forme de phrase à compléter plutôt que de question. La raison : la correction que voit l'élève
recopie l'énoncé avec la bonne réponse à la place de la case. Si l'énoncé dit deux fois la même
chose, la correction aussi.

Exemple : au lieu de « Quelle est l'image de 3 par f ? » puis « Réponse : … », on écrit « L'image
de 3 par f est … ». Au lieu de « Calcule 3 + 5 = … » dans chaque question, la consigne « Calcule. »
est écrite une fois pour toute la série, et chaque question ne garde que « 3 + 5 = … ». Sur une
fiche imprimée, cela donne :

```text
Calcule.
1) 3 + 4 = ……
2) 7 + 8 = ……
```

### Comment s'en servir

**David** a fixé les règles et la liste des consignes communes. Une consigne nouvelle (« Calcule
mentalement. », par exemple) ne s'utilise qu'après avoir été ajoutée à cette liste.

**Claude**, quand il écrit un modèle neuf, quelle que soit la skill :

- remplace la question par une phrase à compléter ;
- ne répète pas en tête ce que la phrase à compléter dit déjà ;
- écrit les consignes courtes à l'impératif, au tutoiement, avec un point (« Calcule. », jamais
  « Calculer : ») ;
- range une consigne sans donnée (« Calcule. », « Factorise. », « Résous. ») dans la consigne de
  l'exercice, et prend la forme exacte de la liste ;
- garde dans l'énoncé ce qui est utile : la forme exigée (« en écriture décimale »), la méthode
  (« sans calculatrice »), le contexte d'un problème.

La commande qui envoie les modèles en prod vérifie ces règles : un modèle neuf qui ne les suit pas
est refusé ; un modèle déjà en base reçoit seulement un avertissement.

### Les décisions et pourquoi

- **Énoncé court, correction courte** (décisions R2 et R10 de David, 2026-12-15) : la correction
  recopie les lignes de l'énoncé qui portent une case.
- **Impératif et tutoiement, du CP à la Terminale** : c'est la voix de Chiphre, celle des coups de
  pouce et des corrections.
- **Une liste fermée de 13 consignes communes** : les formes relevées en prod (« Calcule »,
  « Calculer », « Calcule : »…) se ramènent à une seule écriture, pour qu'une fiche puisse écrire
  la consigne une seule fois au-dessus de questions qui se suivent.
- **Équations : « Résous. », ℝ sous-entendu** ; on ne précise l'ensemble que s'il n'est pas ℝ.
  Au collège la case est « x = … » ; à partir de la Seconde, une seule case « S = … », parce que
  « x = … ou x = … » souffle le nombre de solutions et ne permet pas de répondre « aucune
  solution ».
- **Un modèle s'écrit une fois, l'affichage s'adapte** : sur une fiche, le calcul suit le numéro ;
  à l'écran, la case est l'endroit où l'élève tape ; sur une flash-card, le recto montre le calcul
  seul.
- **Les énoncés déjà publiés ne se reprennent pas au fil de l'eau** : un lot à part, relu par
  David sur une page à cocher, les reprendra tous.

### Ce qu'on pourrait améliorer

- **528 des 4 052 modèles publiés ne suivent pas encore la règle** (mesure du 2026-12-15) ; le lot
  de reprise est la dernière étape (6) du chantier `corrections-modeles`, qui en est à l'étape 3.
- **La vérification ne s'applique pas aux modèles écrits par un professeur dans l'éditeur** : elle
  n'est faite que par la commande qui envoie les modèles écrits par Claude.

## Les règles

1. **La phrase à trou remplace la question.** Ce que l'élève doit trouver est la case d'une phrase
   affirmative, pas la réponse à une question posée avant.
2. **Pas de consigne qui répète la phrase à trou.** Si la phrase à trou dit déjà ce qu'on cherche, la
   consigne en tête est en trop.
3. **Pas de question suivie d'une case seule** (sur sa ligne, ou après « Réponse : »). La question devient la
   phrase à trou, et une précision attendue (l'unité, l'arrondi) reste entre parenthèses dans la phrase.
4. **Une consigne courte est à l'impératif, au tutoiement, terminée par un point** : `Calcule.`,
   `Développe.`, `Simplifie.`, `Résous.`, jamais `Calculer.` ni `Calcule :`. C'est la voix de Chiphre
   (coups de pouce, erreurs prévues et corrections tutoient l'élève), du CP à la Terminale.
5. **Une consigne qui peut être commune à plusieurs questions va dans la consigne d'exercice**
   (`"exerciseInstruction": "Calcule."` dans le fichier du modèle), et l'énoncé ne garde que le calcul :
   `$$3+5=?$$`. À l'écran, la consigne s'affiche au-dessus de l'énoncé ; dans une série imprimée, elle est
   écrite une seule fois au-dessus des questions qui se suivent avec la même consigne :

   ```text
   Calcule.
   1) 3 + 4 = ……
   2) 7 + 8 = ……
   ```

   Et non « 1) Calcule 3 + 4 », « 2) Calcule 7 + 8 ».

## Les consignes communes (liste fermée, validée le 2026-12-15)

Une consigne est mise en commun quand elle ne porte **aucune donnée** de la question (aucun nombre tiré)
et que le reste de l'énoncé est **une formule seule** avec sa case. Seules ces formes s'écrivent ; une
consigne nouvelle s'ajoute ici avant d'être utilisée.

| Consigne d'exercice                                            | Remplace (formes relevées en prod le 2026-12-15)                                           |
| -------------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| `Calcule.`                                                     | « Calcule », « Calculer », « Calcule : »                                                   |
| `Calcule astucieusement.`                                      | « Calcule de manière astucieuse. »                                                         |
| `Complète.`                                                    | « Complète : », « Complète l'égalité. »                                                    |
| `Complète avec le signe qui convient.`                         | « Complète avec le symbole qui convient. » (<, >, =)                                       |
| `Développe et réduis.`                                         | « Développe et réduis : »                                                                  |
| `Réduis.`                                                      | « Réduis : »                                                                               |
| `Factorise.`                                                   | « Factorise : »                                                                            |
| `Simplifie.`                                                   | « Simplifie : »                                                                            |
| `Convertis.`                                                   | « Convertis dans l'unité demandée. »                                                       |
| `Écris sous la forme d'une seule puissance.`                   | « … d'une seule puissance de $a$ », « … d'une seule puissance : »                          |
| `Donne l'écriture décimale.`                                   | « Écris ce nombre en écriture décimale. », « Réécris sous la forme d'un nombre décimal. »… |
| `Donne le résultat sous la forme d'une fraction irréductible.` | idem                                                                                       |
| `Résous.`                                                      | « Résous cette équation. », « Résous l'équation $…$ » (l'équation passe seule en dessous)  |

### Équations (décisions du 2026-12-15)

- **Consigne** : `Résous.`, ℝ **implicite** au lycée comme au collège ; on ne précise l'ensemble que s'il
  n'est pas ℝ (`Résous dans $]0 ; +\infty[$.`, `Résous dans $[0 ; 2\pi[$.`, `Résous dans $\mathbb{N}$.`),
  et cette consigne-là, qui porte une donnée, reste dans l'énoncé. Jamais « Résous dans $\mathbb{R}$ ».
- **Case de la réponse, selon le niveau** :
  - **collège (5e à 3e)** : `x = ?` ; équation produit nul de 3e : `x = ? ou x = ?` (toujours deux
    solutions) ;
  - **à partir de la Seconde** : `S = ?`, **une seule case**, `answerKind: 'intervalles'` (juge `{−2 ; 1}`,
    `∅`, « −2 ou 1 »). Jamais `x = ? ou x = ?`, qui souffle le nombre de solutions et ne sait pas dire
    « aucune solution ».

Restent dans l'énoncé : une consigne qui porte des données (« Écris un nombre compris entre $3$ et $4$. »,
« Encadre $\sqrt{7}$… », « Complète le tableau de signes de $f$… »), une consigne à exemple (« Décompose
comme dans cet exemple : »), et la question d'un problème.

## Affichage selon le support (décisions du 2026-12-15)

Le modèle s'écrit une seule fois ; l'affichage choisit :

- **fiche imprimée** : le calcul sur la ligne du numéro (« 1) 3 + 4 = …… »), pas en bloc centré ; le
  « = …… » est gardé (place pour écrire ; au corrigé « 3 + 4 = **7** ») ;
- **Saisie à l'écran** : le « = …… » est la case où l'élève tape ;
- **recto d'une flash-card** : le calcul seul (« 3 + 4 »), sans case ; une équation seule, sans champ de
  réponse ; le verso donne le résultat attendu en grand.

Ces trois points sont du code (étape 4 du chantier `corrections-modeles`), pas de l'écriture de modèle.

## Exemples

| À éviter                                                                                             | À écrire                                                                                           |
| ---------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------- |
| `Une suite arithmétique a pour raison $3$. Calcule le terme qui suit $5$. Le terme suivant est $?$.` | `Une suite arithmétique a pour raison $3$. L'un de ses termes vaut $5$. Le terme suivant est $?$.` |
| `Quelle est la durée de cet épisode ? (n'oublie pas l'unité)` puis `$?$` sur sa ligne                | `La durée de cet épisode est $?$ (n'oublie pas l'unité).`                                          |
| `Quelle est l'image de $3$ par $f$ ?` puis `Réponse : $?$`                                           | `L'image de $3$ par $f$ est $?$.`                                                                  |
| `Calcule $3+5=?$.` ou `Calculer :` puis `$$3+5=?$$`                                                  | consigne d'exercice `Calcule.`, énoncé `$$3+5=?$$`                                                 |
| `Simplifie la fraction $\dfrac{12}{18}$. Sous forme simplifiée, $\dfrac{12}{18}=?$.`                 | consigne d'exercice `Simplifie.`, énoncé `$$\dfrac{12}{18}=?$$`                                    |

## Ce que la règle ne change pas

- Une **consigne utile** reste : celle qui dit la forme exigée (« en écriture décimale », « une puissance
  de $(-3)$ », voir [couvrir-un-niveau.md](couvrir-un-niveau.md) § 5) ou la méthode imposée (« sans
  calculatrice »). Seule celle qui redit la phrase à trou part.
- Une question **sans case de saisie** garde sa forme de question : choix (QCM), geste (placer, tracer,
  ranger), figure à compléter.
- Le contexte d'un problème (données, situation) reste avant la phrase à trou.
- La consigne d'exercice commune à une série imprimée (`exerciseInstruction`) n'est pas l'énoncé.

## La garde

`create-questions` lit ces règles (`statementStyleIssues`, `src/lib/questions/review/statement-style.ts`) :
consigne commune en tête d'un énoncé fait de formules seules, consigne d'exercice hors de la liste, consigne à
l'infinitif (le verbe suivi d'un point, de deux-points ou d'une formule qui finit la phrase), « Résous dans
ℝ », équation de lycée à case `x = ?` (le modèle n'a que des classes de lycée, et sa consigne est « Résous »,
ou deux cases séparées par « ou »). Un écart **refuse** un modèle neuf, il n'est qu'un avertissement pour un
modèle déjà en base. `checkTemplate` ne la lit pas : la publication d'un modèle par le prof, dans l'éditeur,
n'y est pas soumise.

Mesure du 2026-12-15 sur les 4 052 modèles publiés de la prod : 528 avec au moins un écart (478 consignes
communes dans l'énoncé, 48 « Résous dans ℝ », 12 équations de lycée à case `x = ?`, 1 consigne d'exercice à
l'infinitif), 0 consigne commune suivie de mots hors des formules après le resserrement de la règle.

## Rendu vérifié

Le calcul seul sur sa ligne a été rendu le 2026-12-15 dans une série imprimée (`buildSerie`, puis
`pnpm fiche:verifier`, avec le compilateur de la prod). À l'énoncé, il est centré et la case devient
« …… ». Au corrigé, la réponse est en gras à la place de la case. Une fraction (`\dfrac`) y reste lisible,
et aucune colonne ne déborde. À l'écran, c'est déjà la forme de 113 énoncés publiés (relevé du
2026-12-14).
