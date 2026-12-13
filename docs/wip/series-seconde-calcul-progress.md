# Chantier `series-seconde-calcul` — séries « Je vérifie que j'ai compris », Calcul algébrique (2de)

## Reprendre ici

_Mis à jour le 2026-12-13, découpage et composition proposés._

- **État** : découpage et composition publiés sur une seule page (validations 1 et 2) · **Prochaine action** : après
  la réponse de David, phase 0 du lot (11 neufs, 16 publiés à compléter) · **En attente de David** : validation de la
  composition et des 4 questions · **Pièges en cours** : modèle de chapitre en `draft`, lié à aucune classe ·
  **Worktree / branche** : aucun (ouvert au premier fichier hors `docs/`).

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Choisir la bonne écriture : le calcul algébrique »**, `b84ee4d9-a6f8-4549-992a-9708bfeb47f4`,
  grades `2`, statut `draft`. Chapitres de classe liés : **0**. Aucune série rattachée.
- 23 points reliés (ADR 0055) : puissances 2-260, 270 (« Puissances : calculs »), 283 (« boucle non bornée ») ; racines
  carrées 2-261, 423, 282 (« propriétés »), 271 (« techniques de calcul ») ; calcul littéral 2-262, 275, 489
  (« Calcul littéral »), 272 (« expressions fractionnaires »), 273, 274 (« isoler une variable »), 496
  (« substitution »), 284, 285 (« identités remarquables ») ; variables 2-218, 223 (« types »), 219, 224, 225
  (« variables et affectation »), 220, 414 (« Variables et instructions »).

## Inventaire (prod, publiés, 2026-12-13)

~90 modèles lus variation par variation (export dans le scratchpad) : 2de, 3e, 4e, 1re spé. **Chaque point a au moins
un modèle publié de 2de.** Cours et Méthodes de **puissances** : ceux de 3e suffisent (carte, vrai/faux, quelle règle,
étapes à ranger). **Aucun Cours** de 2de sur les racines carrées, les identités (a + b + c)² et (a + b)³, les
quotients ; **aucune Méthode** hors puissances. Modèle sans point : `304f7238` (somme d'inverses).

Publiés retenus **sans erreur prévue** sur une case d'écriture (16, relevé sur l'export ; `question:specs` le
confirmera en phase 0) : `1bb39e2d`, `33d8874a`, `37ef27bc`, `3cacefc5` (v1), `610a25fb`, `b1e27739`, `bcc687bb`,
`bfbd40fc` (v0 c2), `bfdb42c0`, `c1c9cfc3` (v0 à v4), `d7aa3f33`, `ec690625` (v0 à v4), `efd6bdb4` (v0), `f44a9209`
(v0, v1), `f57c0a5a`, `f5cc8558` (v0, v1). Écartés pour la même raison quand un autre modèle les couvre : v0, v1 de
`777c5d31`, `d1648508`, `34e569e7` ; les « Développer (a ± b)² » de 2de (`1338da34`, `6909bfde`, `85f6e96e`,
`288c2bf0`, couverts par `a1f649aa`).

## Découpage et composition (validations 1 et 2, proposées le 2026-12-13)

Données : [`questions/series-seconde-calcul-composition.py`](questions/series-seconde-calcul-composition.py)
(25 séries + 2 de Préparation, modèles × quantité, variations, à écrire, notes, questions). Page à cocher, une fiche
par série : https://claude.ai/artifact/9ZCEfZBH1ynqq7FVQz8izo (capacité `db`, page brute de `page-a-cocher.ts` sur 68
modèles, regroupée par série par un script jetable du scratchpad).

| Partie                        | Groupe                                    | Notion                     | Types                                       |
| ----------------------------- | ----------------------------------------- | -------------------------- | ------------------------------------------- |
| Puissances et racines carrées | Règles de calcul sur les puissances       | Puissances : calculs       | Cours · Méthodes · Applications             |
| Puissances et racines carrées | Puissances de 10 et écriture scientifique | Puissances : calculs       | Applications                                |
| Puissances et racines carrées | Première puissance qui dépasse un seuil   | boucle non bornée          | Algorithmes                                 |
| Puissances et racines carrées | Racines carrées                           | Racines carrées : calculs  | Cours · Méthodes · Applications · Démonstr. |
| Puissances et racines carrées | —                                         | Nombres et calculs         | Bilan (~20)                                 |
| Calcul littéral               | Développer et réduire                     | Calcul littéral            | Cours · Applications                        |
| Calcul littéral               | Factoriser                                | Calcul littéral            | Méthodes · Applications                     |
| Calcul littéral               | Expressions fractionnaires                | expressions fractionnaires | Cours · Méthodes · Applications · Problèmes |
| Calcul littéral               | Formules : isoler une variable            | Calcul littéral            | Méthodes · Applications                     |
| Calcul littéral               | Choisir la forme adaptée                  | Calcul littéral            | Méthodes · Applications · Problèmes         |
| Calcul littéral               | Variables et affectations en Python       | Variables et instructions  | Algorithmes                                 |
| Calcul littéral               | —                                         | Calcul littéral            | Bilan (~25)                                 |

**11 modèles à écrire** : 3 cartes (racines carrées ; identités remarquables avec (a + b + c)² et (a + b)³ ; calculer
avec des quotients), 2 vrai/faux (développer ; quotients), 6 Méthodes (bases cachées des puissances ; racines ;
factoriser ; un seul quotient ; isoler une variable ; choisir la forme). Préparation : « Puissances (3e) » (5
questions) et « Développer et réduire (3e) » (6 questions).

### Questions posées à David

1. Emprunter des modèles de 3e (Cours et Méthodes de puissances : `3ec2075b`, `50c3bc2f`, `31f959ed`, `97ca2ef8`,
   `78029184`, `69b33e85`, `58e55361` ; Problèmes : `bfbd40fc`), `niveauxAcceptes: ["3"]` ? Recommandation : oui.
2. Bilan de la partie 1 sous « Nombres et calculs » (nœud commun à « Puissances : calculs » et « Racines carrées :
   calculs ») ? Recommandation : oui.
3. Série Python « Variables et affectations » dans la partie Calcul littéral (aucun bilan ne la reprend) ?
   Recommandation : oui.
4. Préparation : deux séries de 3e, `niveauxPreparation: ["3"]` ? Recommandation : oui.

## Journal

- 2026-12-13 : chapitre retrouvé, 23 points relevés, ~90 modèles lus ; découpage et composition publiés sur une seule
  page.
