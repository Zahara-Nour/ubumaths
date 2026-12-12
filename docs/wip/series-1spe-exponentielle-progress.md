# Chantier `series-1spe-exponentielle` — séries « Je vérifie que j'ai compris », Fonction exponentielle (1re spé)

## Reprendre ici

_Mis à jour le 2026-12-12, composition proposée._

- **État** : découpage validé (+ Démonstrations) ; composition proposée (validation 2), page à cocher
  https://claude.ai/artifact/XogUT4NmYPaXkhReaZF77o · **Prochaine action** : après la validation, phase 0 du lot des
  30 modèles à écrire · **En attente de David** : validation de la composition, sens de « non tagués », niveau 1re gén.
  · **Pièges en cours** : modèle de chapitre en `draft`, 0 chapitre de classe lié · **Worktree / branche** : aucun
  (journal sur `main`). Session nommée « exponentielle ».

---

## Chapitre (prod, lecture seule, 2026-12-12)

- Modèle de chapitre **« Modéliser un phénomène explosif : la fonction exponentielle »**,
  `e1405a47-2aeb-46a5-891f-9cdf6a6a209c`, grades `1_SPE`, statut `draft`, créé le 2026-12-12.
- Chapitres de classe liés (non détachés) : **0**. Aucune série rattachée.
- Plan : Préparation · Le cours · Les exercices · Méthodes · Résumé · Bilan.
- Nom court du niveau : « 1ère Spé ». Chapitres déjà faits en 1re spé : probabilités, suites, dérivation.
- La Dérivation a laissé ici 10 modèles d'exponentielle (`2f0add65`, `496f958d`, `4c5c5839`, `cffdd283`,
  `9765d776`, `15d3aaa0`, `a86fc757`, `9a04eb9f`, `c7b5130d`, `f61ddbbb`) ; les Suites ont gardé
  « croissance linéaire ou exponentielle » (1SPE-379) dans leur partie Modéliser.

## BO (transcription `1_SPE.md` et PDF `static/programmes/1re-specialite.pdf`, identiques)

- Contenus : définition (unique fonction dérivable, f′ = f, f(0) = 1, admise ; exp(x)) ; exp(x + y) = exp(x)exp(y),
  exp(x)exp(−x) = 1, nombre e, notation eˣ ; signe, sens de variation, courbe ; lien avec les suites géométriques.
- Capacités : transformer une expression (propriétés algébriques) ; dérivée de t ↦ e^{at} ; représenter
  t ↦ e^{−kt} et t ↦ e^{kt} (k > 0) ; modéliser une croissance / décroissance exponentielle (capital à taux fixe,
  radioactivité ; l'introduction de l'Analyse cite aussi la dilution).
- Algorithmes : méthode d'Euler ; valeur approchée de e par ((1 + 1/n)ⁿ).
- **Démonstrations : aucune.** Le BO n'a qu'une rubrique « Approfondissements possibles » : unicité (300),
  exp(x + y) = exp(x)exp(y) (301), exp strictement positive et croissante (302).

## Points du programme (prod)

Notion **Fonction exponentielle** (branche Fonctions).

| Rangement                                   | Points de 1re spé                                                                           |
| ------------------------------------------- | ------------------------------------------------------------------------------------------- |
| notion Fonction exponentielle               | 289 définition · 292 signe · 298 [algo] Euler · 299 [algo] e · 300 [approf.] unicité        |
| sous-notion propriétés algébriques          | 290 exp(x + y) · 404 exp(x)exp(−x) = 1 · 291 nombre e, eˣ · 294 transformer · 301 [approf.] |
| sous-notion variations                      | 405 sens de variation · 302 [approf.] positive et croissante                                |
| sous-notion courbe                          | 406 courbe · 296 e^{−kt} · 407 e^{kt}                                                       |
| sous-notion dérivée                         | 295 dérivée de t ↦ e^{at}                                                                   |
| sous-notion croissance et décroissance exp. | 293 et 374 lien avec les suites géométriques · 297 modéliser                                |

Autres niveaux sous la même notion (pour l'inventaire) : 1re gén. (fonctions aˣ, croissance exponentielle),
Tle techno (aˣ, propriétés), Tle spé / Tle comp. (équations et inéquations, transformer une écriture).

## Découpage proposé (validation 1)

| Partie                   | Groupe                                    | Rangement                              | Types                                       |
| ------------------------ | ----------------------------------------- | -------------------------------------- | ------------------------------------------- |
| Définition et propriétés | Définition et nombre e (nommé)            | notion Fonction exponentielle          | Cours                                       |
| Définition et propriétés | Propriétés algébriques                    | sous-notion propriétés algébriques     | Cours · Méthodes · Applications             |
| Définition et propriétés | Valeur approchée de e (nommé)             | notion Fonction exponentielle          | Algorithmes                                 |
| Définition et propriétés | Bilan                                     | —                                      | Bilan                                       |
| Étude et modélisation    | Signe et variations (nommé)               | notion Fonction exponentielle          | Cours · Applications                        |
| Étude et modélisation    | Courbe                                    | sous-notion courbe                     | Cours · Applications                        |
| Étude et modélisation    | Dérivée                                   | sous-notion dérivée                    | Cours · Méthodes · Applications             |
| Étude et modélisation    | Méthode d'Euler (nommé)                   | notion Fonction exponentielle          | Algorithmes                                 |
| Étude et modélisation    | Croissance et décroissance exponentielles | sous-notion croissance et décroissance | Cours · Méthodes · Applications · Problèmes |
| Étude et modélisation    | Bilan (sans doute Bilan 1 / Bilan 2)      | —                                      | Bilan                                       |

19 séries. Choix faits :

- **Pas de Démonstrations** : le BO n'en liste aucune (question 1).
- Pas d'Applications pour la définition : la vérifier (f′ = f, f(0) = 1) tient en deux questions de Cours.
- Pas de Méthodes pour le signe, les variations, la courbe : une seule démarche à chaque fois.
- Méthodes de la Dérivée : reconnaître la forme (k·e^{at}, produit u·e^{at}, quotient) et choisir la formule ;
  étudier les variations de x ↦ (ax + b)eˣ (le signe de f′ = signe du facteur affine, car eˣ > 0).
- Méthodes de la croissance exponentielle : temps discret (suite géométrique) ou continu (e^{kt}) ; croissance ou
  décroissance selon le signe de k.
- Deux parties et non trois : une partie « Modéliser » d'un seul groupe aurait un bilan presque identique à ses
  Applications et Problèmes.

## Questions posées à David (validation 1)

1. Démonstrations : aucune (le BO n'en liste pas), ou une série tirée des approfondissements (302 « positive et
   croissante », 301) ?
2. Équations et inéquations eᵃ = eᵇ, eᵃ < eᵇ ⟺ a < b : le BO de 1re spé ne les nomme pas (points de Tle), mais la
   stricte croissance les donne. Dans la série « Signe et variations · Applications », ou laissées à la Terminale ?
3. Deux parties (proposé) ou trois (avec « Modéliser une croissance exponentielle » à part) ?

## Réponses de David (2026-12-12)

Recommandations demandées, puis :

1. **Démonstrations : on les fait, « non tagués (hors programme) »**. Ajoutées au découpage : une série
   Démonstrations par groupe concerné (Définition et nombre e : unicité ; Propriétés algébriques : exp(x + y) ;
   Signe et variations : positive et croissante). Les 3 modèles existent déjà, publiés et **tagués** sur les points
   d'approfondissement 300, 301, 302 : le sens de « non tagués » est reposé à David (retirer ces tags ?).
2. **Équations et inéquations eᵃ = eᵇ, eᵃ < eᵇ : oui**, forme directe seulement (pas de ln, pas de changement de
   variable), dans « Signe et variations · Applications ».
3. **Deux parties.**

## Inventaire des modèles existants (prod, publiés, 2026-12-12)

Tous les modèles publiés rangés sous la notion Fonction exponentielle ou tagués d'un de ses points, plus les 10
laissés par la Dérivation : 66 modèles. Aucun brouillon. Les 48 utiles ont été exportés
(`export-question-templates.ts`, scratchpad) et lus variation par variation. Laissés sans export : fonctions aˣ de
1re gén. et de Tle techno (hors 1re spé), `8a28feb1` (Tle spé). Il manque les **Cours** (seulement 6 petits
choix existants) et **toutes les Méthodes** ; les Problèmes n'ont aucun modèle de 1re spé.

## Composition (validation 2)

Page à cocher par série : https://claude.ai/artifact/XogUT4NmYPaXkhReaZF77o (export de la prod en lecture seule,
`page-a-cocher.ts`, fiches rangées par série, capacité `db`). `×n` = `quantity`. **23 séries, 124 questions
tirées de l'existant, 30 modèles à écrire.**

| #   | Série                                          | Modèles (× quantité) (questions)                                                                                                  | À écrire                                                                                                                        |
| --- | ---------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| 1   | Définition et nombre e · Cours                 | `ac3e6395`, `09432575` (2)                                                                                                        | 3 : définition f′ = f, f(0) = 1 (choix, 3 var.) ; notation eˣ, e = exp(1) (choix) ; carte                                       |
| 2   | Définition et nombre e · Démonstrations        | `57e21851` ×4 (4)                                                                                                                 | —                                                                                                                               |
| 3   | Propriétés algébriques · Cours                 | `c24d21e1` ×2, `56ec6a7c` ×2 (4)                                                                                                  | 3 : e^(a−b), (eᵃ)ⁿ (choix) ; vrai ou faux (e^(a+b) = eᵃ + eᵇ…) ; carte                                                          |
| 4   | Propriétés algébriques · Méthodes              | — (0)                                                                                                                             | 3 : quelle propriété pour écrire e^… (choix, 4 var.) ; simplifier : étapes à ranger ; développer (eˣ + a)² (choix)              |
| 5   | Propriétés algébriques · Applications          | `e6b429b4`, `6137a555`, `bd45ed7f`, `a4272b10`, `a540eb67`, chacun ×2 (10)                                                        | —                                                                                                                               |
| 6   | Propriétés algébriques · Démonstrations        | `98acee83` ×4 (4)                                                                                                                 | —                                                                                                                               |
| 7   | Valeur approchée de e · Algorithmes            | `3762e1e9` ×3, `39028797` ×3 (6)                                                                                                  | —                                                                                                                               |
| 8   | Définition et propriétés · Bilan               | les 9 évaluables de la partie ×1 (9)                                                                                              | + les neufs évaluables (≈ 6)                                                                                                    |
| 9   | Signe et variations · Cours                    | `68166a11` ×3 (3)                                                                                                                 | 3 : exp strictement croissante (choix) ; eᵃ < eᵇ ⟺ a < b (vrai ou faux) ; carte                                                 |
| 10  | Signe et variations · Applications             | `6fe11613`, `7179a3b5` ×2, `e572933c`, `6a5e58da` ×2, `d73d7929` ×2, `9a4592bf` ×2, `a90f018e`, `b72f757b` (12)                   | —                                                                                                                               |
| 11  | Signe et variations · Démonstrations           | `14e1838e` ×4 (4)                                                                                                                 | —                                                                                                                               |
| 12  | Courbe · Cours                                 | — (0)                                                                                                                             | 3 : courbe de exp, (0 ; 1), tangente y = x + 1 (choix) ; e^(kt) / e^(−kt) selon k (choix) ; carte                               |
| 13  | Courbe · Applications                          | `a2852ea5` ×3, `5a132ffc` ×3, `f40e8a4a` ×3, `9765d776` (10)                                                                      | —                                                                                                                               |
| 14  | Dérivée · Cours                                | — (0)                                                                                                                             | 3 : (e^(at))′ = a·e^(at) (choix) ; vrai ou faux ; carte                                                                         |
| 15  | Dérivée · Méthodes                             | — (0)                                                                                                                             | 3 : reconnaître la forme → formule (choix) ; variations de (ax + b)eˣ : étapes à ranger ; signe de (ax + b)e^(kx) (choix)       |
| 16  | Dérivée · Applications                         | `227f2c9c` ×2, `cffdd283`, `496f958d`, `2f0add65`, `4c5c5839` ×2, `15d3aaa0`, `9a04eb9f`, `c7b5130d`, `f61ddbbb`, `a86fc757` (12) | —                                                                                                                               |
| 17  | Méthode d'Euler · Algorithmes                  | `a6d5ec1e` ×3, `3907ac69` ×3 (6)                                                                                                  | —                                                                                                                               |
| 18  | Croissance et décroissance exp. · Cours        | — (0)                                                                                                                             | 3 : C·e^(kt) croissante / décroissante selon k (choix) ; (e^(kn)) géométrique de raison eᵏ (choix) ; carte discret ↔ continu    |
| 19  | Croissance et décroissance exp. · Méthodes     | — (0)                                                                                                                             | 3 : discret ou continu ? (choix) ; facteur sur une durée d : e^(kd) (choix) ; taux fixe → suite géométrique (étapes)            |
| 20  | Croissance et décroissance exp. · Applications | `ca8f40c2` ×2, `22141fa4` ×3, `245b4eb1` ×2, **1re gén.** `6c83bcee` ×2, `33098914` (10)                                          | —                                                                                                                               |
| 21  | Croissance et décroissance exp. · Problèmes    | — (0)                                                                                                                             | 3 : radioactivité m₀e^(−kt) ; capital (géométrique et continu, taux équivalent eᵏ − 1) ; dilution, seuil par tableau de valeurs |
| 22  | Étude et modélisation · Bilan 1                | signe, variations, courbe : 13 ×1 (13)                                                                                            | + neufs évaluables (≈ 4)                                                                                                        |
| 23  | Étude et modélisation · Bilan 2                | dérivée, croissance : 15 ×1 (15)                                                                                                  | + neufs évaluables (≈ 10)                                                                                                       |

Recommandations (à valider) :

1. **`niveauxAcceptes: 1_GEN`** pour `6c83bcee` (reconnaître une évolution exponentielle, discret / continu) et
   `33098914` (ordre de grandeur). `4de7638a` écarté : il modélise par aˣ (0,9ᵗ), que la 1re spé ne définit pas.
2. Écartés, Terminale : `560effd0`, `66f033c1`, `f0a6ec4e` (ces deux-là demandent ln).
3. Algorithmes : « faire tourner / compléter » puis « écrire » : une progression, les deux modèles gardés.
4. `15d3aaa0` (tangente en a) en Dérivée · Applications ; `9765d776` (tangente en 0) en Courbe.
5. Dérivée · Applications ramenée à 12 questions (8 dériver, 4 étudier) ; Signe et variations · Applications : 12
   questions, 8 démarches distinctes.
6. Bilans : un exemplaire de chaque modèle évaluable de la partie (ni algorithme, ni démonstration, ni carte) + les
   neufs évaluables ; partie 2 coupée en Bilan 1 / Bilan 2.
