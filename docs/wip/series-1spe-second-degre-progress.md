# Chantier `series-1spe-second-degre` — séries « Je vérifie que j'ai compris », Second degré (1re spé)

## Reprendre ici

_Mis à jour le 2026-12-12, découpage proposé._

- **État** : découpage proposé (validation 1) · **Prochaine action** : inventaire et composition après la réponse
  de David · **En attente de David** : validation du découpage et 4 questions (section « Questions posées ») ·
  **Pièges en cours** : aucun · **Worktree / branche** : aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-12)

- Modèle de chapitre **« Sortir du modèle linéaire : le second degré »**, `0be4f7e7-9e33-48b8-857c-417dcc974dae`,
  `1_SPE`, `draft`. Chapitres de classe liés : **0**. Aucune série rattachée. Premier chapitre fait avec la
  section « Préparation » (outil n° 121, #3907).
- 28 points reliés (ADR 0055) : 22 de la rubrique du second degré, plus 1SPE-201, 202, 366, 205 (vocabulaire et
  logique) et 438, 432 (automatismes), répartis ici par le journal d'année.

## BO (transcription `1_SPE.md`)

- Contenus : forme factorisée (racines, signe, somme et produit) ; forme canonique, discriminant, factorisation
  éventuelle, résolution, signe.
- Capacités : signe d'une forme factorisée (251) ; polynômes s'annulant en deux réels (252) ; factoriser en
  diversifiant les stratégies (racine évidente, somme et produit, identité remarquable, formules) (253) ; choisir
  une forme adaptée (équation, inéquation, optimisation, variations) (254).
- **Démonstration** : résolution de l'équation du second degré (255).
- **Algorithmes : aucun.**
- Approfondissements : degré 3 admettant une racine (256, 387) ; xⁿ − 1 et xⁿ − aⁿ (257) ; deux réels de somme s
  et de produit p (258).
- Commentaire : forme canonique par complétion du carré dans des cas simples seulement ; factorisation directe
  (racines apparentes, b = 0, racines entières par somme et produit).

## Points du programme et rangement (prod)

| Rangement                                            | Points                                     |
| ---------------------------------------------------- | ------------------------------------------ |
| notion Second degré (`d5dc9b32`)                     | 244 racines · 253 factoriser (stratégies)  |
| sous-notion formes (`41026638`)                      | 243 · 246 canonique · 385 · 254            |
| sous-notion racines (`b428ad5b`)                     | 252                                        |
| sous-notion somme et produit (`7540aaa9`)            | 245 · 383 · 258 [approf.]                  |
| sous-notion parabole (`0bd9281a`)                    | 247 sommet · 384 axe                       |
| sous-notion signe (`c0113c26`)                       | 382 · 249 · 251                            |
| Équations : second degré › discriminant (`34c8c2c8`) | 248 · 386 · 255 [démo]                     |
| notion Inéquations : second degré (`600a88c8`)       | 250                                        |
| Équations polynomiales › degré 3 (`e9f8063d`)        | 256 · 387 [approf.]                        |
| Calcul littéral › factorisation                      | 257 [approf.] · 438 [autom.]               |
| Généralités sur les fonctions › signe                | 432 [autom.]                               |
| Logique (3 notions)                                  | 201 CN/CS · 202, 366 statut · 205 contrap. |

Variations d'un trinôme par la dérivée (287, 402, 403) : chapitre 3, déjà dans ses séries (« Second degré et
dérivation »). Ici, le sommet et l'axe se lisent sur la forme canonique, sans dérivée.

## Découpage proposé (validation 1)

| Partie             | Groupe                          | Rangement                         | Nom de groupe | Types                                   |
| ------------------ | ------------------------------- | --------------------------------- | ------------- | --------------------------------------- |
| Formes et racines  | Formes d'un trinôme             | sous-notion formes                | oui           | Cours · Méthodes · Applications         |
| Formes et racines  | Racines et factorisation        | notion Second degré               | oui           | Cours · Méthodes · Applications         |
| Formes et racines  | Parabole                        | sous-notion parabole              | non           | Cours · Applications                    |
| Formes et racines  | Pour aller plus loin (257, 258) | notion Second degré               | oui           | Problèmes, hors bilan                   |
| Formes et racines  | Bilan                           | notion Second degré               | —             | Bilan                                   |
| Équations et signe | Équations du second degré       | sous-notion discriminant          | oui           | Cours · Méthodes · Applications · Démo. |
| Équations et signe | Signe d'un trinôme              | sous-notion signe                 | oui           | Cours · Applications                    |
| Équations et signe | Inéquations                     | notion Inéquations : second degré | oui           | Méthodes · Applications                 |
| Équations et signe | Choisir une forme pour résoudre | notion Second degré               | oui           | Problèmes                               |
| Équations et signe | Pour aller plus loin (256, 387) | notion Équations polynomiales     | oui           | Problèmes, hors bilan                   |
| Équations et signe | Bilan (peut-être Bilan 1 / 2)   | notion Second degré (voir Q4)     | —             | Bilan                                   |

**21 séries** (22 si le bilan 2 est coupé), plus la Préparation. Choix faits :

- Méthodes des Formes : quelle forme pour quelle question (racines → factorisée, sommet ou extremum →
  canonique, f(0) → développée) (254).
- Méthodes des Racines : quelle stratégie de factorisation (racine évidente, somme et produit, identité
  remarquable, b = 0 ou c = 0, discriminant) (253).
- Méthodes des Équations : résoudre sans Δ quand on peut (b = 0, c = 0, forme factorisée, identité) ou avec Δ ;
  nombre de solutions selon le signe de Δ.
- Méthodes des Inéquations : étapes à ranger (tout à gauche, racines, signe de a, lire l'ensemble).
- Pas de Méthodes pour la parabole ni le signe : une seule démarche (la règle « signe de a à l'extérieur des
  racines »), qui va en Cours.
- Problèmes « Choisir une forme pour résoudre » : optimisation et problèmes géométriques qui se ramènent au second
  degré (BO, commentaire).
- Pas d'Algorithmes : le BO n'en donne pas.
- Automatismes : 438 (développer, factoriser) dans Formes · Applications ; 432 (signe lu sur une courbe) dans
  Signe · Applications.

### Préparation (prérequis de 2de, séries neuves et courtes)

| Série de Préparation   | Ce qu'elle reprend (modèles publiés de 2de)        |
| ---------------------- | -------------------------------------------------- |
| Identités remarquables | développer (a ± b)², factoriser par une identité   |
| Équation produit nul   | produit nul, x² = a                                |
| Signe d'un produit     | tableau de signes d'un produit de facteurs affines |
| Fonction carré         | courbe, variations, signe de x²                    |

## Questions posées à David (validation 1)

1. **Vocabulaire et logique** (201 CN/CS, 202 et 366 statut des égalités et des lettres, 205 contraposée ; 4
   modèles publiés) : (a) répartis dans les groupes — statut des égalités et des lettres dans Formes · Cours,
   CN/CS et contraposée dans Équations · Cours et Applications (« si Δ < 0, pas de racine ») —, rangés selon
   leur groupe ; ou (b) une série « Vocabulaire et logique » à part, rangée sous la branche Logique.
   Recommandation : (a).
2. **Pour aller plus loin** : une série par partie (proposé) ou une seule, en fin de chapitre ?
3. **Deux parties** (proposé) ou trois (« Parabole » à part avec le signe) ?
4. **Rangement du bilan de la partie 2** : ses groupes sont sous trois notions (Second degré, Équations : second
   degré, Inéquations : second degré) ; leur nœud commun est la branche. Proposé : notion Second degré.
