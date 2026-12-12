# Chantier `series-1spe-exponentielle` — séries « Je vérifie que j'ai compris », Fonction exponentielle (1re spé)

## Reprendre ici

_Mis à jour le 2026-12-12, à l'ouverture._

- **État** : découpage proposé (validation 1), pas encore validé · **Prochaine action** : après la validation,
  inventaire des modèles publiés, puis composition (page à cocher) · **En attente de David** : validation du
  découpage + 3 questions (ci-dessous) · **Pièges en cours** : modèle de chapitre en `draft`, 0 chapitre de classe
  lié · **Worktree / branche** : aucun (journal sur `main`). Session nommée « exponentielle ».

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

## Questions à David (validation 1)

1. Démonstrations : aucune (le BO n'en liste pas), ou une série tirée des approfondissements (302 « positive et
   croissante », 301) ?
2. Équations et inéquations eᵃ = eᵇ, eᵃ < eᵇ ⟺ a < b : le BO de 1re spé ne les nomme pas (points de Tle), mais la
   stricte croissance les donne. Dans la série « Signe et variations · Applications », ou laissées à la Terminale ?
3. Deux parties (proposé) ou trois (avec « Modéliser une croissance exponentielle » à part) ?
