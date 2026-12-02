# Chantier `series-tspe-continuite` — séries « Je vérifie que j'ai compris », Continuité (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-02, fichier des séries prêt._

- **État** : 34 modèles publiés en prod (vérifié) ; fichier `scripts/series/chapitres/T_SPE-continuite.json` (13 séries, 68 questions) généré par `docs/wip/questions/series-tspe-continuite-fichier.py` ; simulation en prod : 13 prêtes, 0 refus.
- **Prochaine action** : après l'écriture par David, vérifier en prod (13 séries, 13 rattachements, 0 publication : aucun chapitre lié), commiter les ids, PR, merge, versement du journal.
- **En attente de David** : `creer-series-chapitre.ts --publier` sur le fichier du worktree (chemins absolus).
- **Pièges en cours** : modèle de chapitre sans chapitre de classe lié (0 diffusion tant qu'une classe ne le prend pas). f(x + y) = f(x) + f(y) exclu (1c4204c4 non touché).
- **Worktree / branche** : `../ubumaths-wt-series-tspe-continuite`, `feat/series-tspe-continuite-fichier`.

## Chapitre (prod, lecture seule, 2026-12-02)

- Modèle de chapitre **« Continuité »**, `361aad6a-afa7-4ac7-bfa1-23daad057502`, grades `T_SPE`.
- Chapitres de classe liés (non détachés) : **0**.
- Plan : Préparation · Le cours · Les exercices · Méthodes · Résumé · Bilan. Aucune série rattachée ;
  aucune série typée en T_SPE.
- Nom court du niveau : « Term Spé ».

## Points du programme (prod)

| Code                 | Point                                                                     | Nœud                            |
| -------------------- | ------------------------------------------------------------------------- | ------------------------------- |
| TSPE-425             | Continuité en un point (limites), sur un intervalle                       | continuité en un point          |
| TSPE-426             | Toute fonction dérivable est continue                                     | continuité en un point          |
| TSPE-437             | Prolongement par continuité (approfondissement)                           | continuité en un point          |
| TSPE-427             | Image d'une suite convergente par une fonction continue                   | point fixe (Suites récurrentes) |
| TSPE-432             | Suite u(n+1) = f(u(n)), f continue d'un intervalle dans lui-même          | Suites récurrentes              |
| TSPE-428             | Théorème des valeurs intermédiaires                                       | valeurs intermédiaires          |
| TSPE-429             | Cas des fonctions continues strictement monotones                         | valeurs intermédiaires          |
| TSPE-430             | Solutions de f(x) = k : existence, unicité                                | valeurs intermédiaires          |
| TSPE-435             | Démonstration par dichotomie du TVI (approfondissement)                   | valeurs intermédiaires          |
| TSPE-431             | Encadrer les solutions de f(x) = k                                        | encadrement d'une solution      |
| TSPE-433 / 434 / 592 | Dichotomie / Newton / sécante (algorithmes, approfondissement)            | encadrement d'une solution      |
| TSPE-436             | Fonctions continues telles que f(x + y) = f(x) + f(y) (approfondissement) | Continuité                      |

Aucune démonstration [D] listée par le BO pour ce chapitre.

## Découpage proposé (validation 1)

| Partie                 | Groupe                                                            | Rangement                              | Types                                       |
| ---------------------- | ----------------------------------------------------------------- | -------------------------------------- | ------------------------------------------- |
| Continuité             | Continuité en un point (dont dérivable ⇒ continue, prolongement)  | sous-notion continuité en un point     | Cours · Méthodes · Applications             |
| Continuité             | Suites et fonctions continues (TSPE-427, 432)                     | notion Suites récurrentes              | Cours · Applications                        |
| Continuité             | Bilan                                                             | —                                      | Bilan                                       |
| Valeurs intermédiaires | Théorème des valeurs intermédiaires (TVI, cas monotone, f(x) = k) | sous-notion valeurs intermédiaires     | Cours · Méthodes · Applications · Problèmes |
| Valeurs intermédiaires | Encadrer une solution (balayage, dichotomie)                      | sous-notion encadrement d'une solution | Applications · Algorithmes                  |
| Valeurs intermédiaires | Bilan                                                             | —                                      | Bilan                                       |

13 séries. Pas de Démonstrations (aucune [D]). Pas de Méthodes pour l'encadrement ni pour les suites
(une seule démarche). Algorithmes : dichotomie seulement (Newton, sécante : approfondissements laissés).

## Réponses de David (2026-12-02)

- Découpage validé tel quel.
- TSPE-436 (f(x + y) = f(x) + f(y)) : hors séries ; « n'a rien à faire dans [un] modèle, c'est plus
  un vrai exercice ». Le modèle publié `1c4204c4` n'est pas touché (à trancher par David s'il faut
  le dépublier ou en faire un exercice).

## Inventaire des modèles existants (prod, publiés, 2026-12-02)

| Série                                        | Modèles existants                                                    | Manque (proposition) |
| -------------------------------------------- | -------------------------------------------------------------------- | -------------------- |
| Continuité en un point · Cours               | `7ea93a82` dérivable ⇒ continue (choix)                              | ≈ 5                  |
| Continuité en un point · Méthodes            | aucun                                                                | ≈ 5                  |
| Continuité en un point · Applications        | `10393ff9` courbe, `a94acfec` par morceaux, `ec4fa70f` prolongement  | 1 (paramètre)        |
| Suites et fonctions continues · Cours        | aucun                                                                | ≈ 4                  |
| Suites et fonctions continues · Applications | `3603141b` limite de f(uₙ), `667a3618` escalier, `57063ada` ℓ = f(ℓ) | 1                    |
| TVI · Cours                                  | `c10096eb` hypothèse du TVI, `fe7f5218` cas monotone                 | ≈ 3                  |
| TVI · Méthodes                               | aucun                                                                | ≈ 5                  |
| TVI · Applications                           | `bb7dc033` équation donnée, `2491dd75` nombre de solutions           | 2                    |
| TVI · Problèmes                              | aucun                                                                | ≈ 4                  |
| Encadrer une solution · Applications         | `d3ae0f61` tableau de valeurs                                        | ≈ 3                  |
| Encadrer une solution · Algorithmes          | `641e5a83` faire tourner, `a48f550e` écrire (progression)            | 1 (nombre d'étapes)  |

Laissés : `1c4204c4` (David), `3c6d8ed7` démontrer le TVI par dichotomie (approfondissement, pas [D]),
Newton / sécante (`85a3aec6`, `f8d3aff1`, `3bc7b3c9`, `f310b803`), `87044276` Héron et `f64ab8f3`
(point fixe, chapitre Suites). Bilans : un modèle par notion, pris dans les séries. ≈ 35 à écrire.

Composition **validée par David le 2026-12-02** (« je valide », aucun verdict à revoir).

## Lot des modèles : phase 0 (proposée le 2026-12-02)

34 modèles neufs, en brouillon, `grades: T_SPE`, un point par modèle (codes de prod). Formes :
**Cours** = questions de cours (choix, vrai/faux, petite case) et 2 cartes à retourner, chacune un
modèle à part (`courseCard`) ; **Méthodes** = choix simple de la démarche, jamais de calcul ;
**Applications / Problèmes / Algorithmes** = cases. Chaque variation a un coup de pouce ; chaque case
d'écriture mathématique, ses erreurs prévues. Question d'accès : personne ne lit rien de neuf
(brouillons, visibles des seuls admin et prof).

**A. Continuité en un point · Cours** (+ `7ea93a82` → 6)

1. Définition : f continue en a ⟺ lim f(x) = f(a) quand x → a (choix parmi 4) — TSPE-425
2. Carte « énonce la définition de la continuité en a » — TSPE-425
3. Fonction par morceaux : continue en a ⟺ limite à gauche = limite à droite = f(a) (vrai/faux) — TSPE-425
4. Réciproque fausse : continue n'implique pas dérivable ; choisir le contre-exemple (|x| ou √x en 0) — TSPE-426
5. Fonctions usuelles : cocher celles qui sont continues sur ℝ (polynôme, exp, |x|, 1/x, √x) — TSPE-425

**B. Continuité en un point · Méthodes** (5)

1. Fonction par morceaux, continuité en a : que faut-il calculer ? — TSPE-425
2. Trouver le paramètre qui rend f continue : quelle égalité écrire ? — TSPE-425
3. Sur une courbe : saut (non continue) ou point anguleux (continue, non dérivable) ? — TSPE-425
4. Montrer que f n'est pas dérivable en a : quelle limite étudier ? (taux d'accroissement) — TSPE-426
5. Prolonger f par continuité en a : que calculer et quelle valeur donner à f(a) ? — TSPE-437

**C. Continuité en un point · Applications** (+ 3 → 4)

1. Paramètre : f définie par morceaux (affine / second degré / exponentielle), valeur de a qui la rend continue (case) — TSPE-425

**D. Suites et fonctions continues · Cours** (4)

1. Si uₙ → ℓ et f continue en ℓ, alors f(uₙ) → f(ℓ) (choix) — TSPE-427
2. uₙ₊₁ = f(uₙ) convergente, f continue : la limite vérifie ℓ = f(ℓ) (choix) — TSPE-432
3. Vrai ou faux : une solution de f(x) = x est forcément la limite ; sans continuité, ℓ = f(ℓ) peut tomber — TSPE-432
4. Intervalle stable : f([a ; b]) ⊂ [a ; b] et u₀ ∈ [a ; b] ⟹ uₙ ∈ [a ; b] pour tout n (choix) — TSPE-432

**E. Suites et fonctions continues · Applications** (+ 3 → 4)

1. ℓ = f(ℓ) avec f(x) = ax/(x + c) : deux solutions, garder celle compatible avec la minoration donnée (case) — TSPE-432

**F. Théorème des valeurs intermédiaires · Cours** (+ `c10096eb`, `fe7f5218` → 5)

1. Conclusion du TVI : « au moins une » / « exactement une » / « aucune » solution (choix) — TSPE-428
2. Carte « énonce le théorème des valeurs intermédiaires » — TSPE-428
3. Fonction non continue avec f(a) < 0 < f(b) : le TVI s'applique-t-il ? f s'annule-t-elle forcément ? (vrai/faux) — TSPE-428

**G. Théorème des valeurs intermédiaires · Méthodes** (5)

1. Montrer que f(x) = k a au moins une solution sur [a ; b] : que vérifier ? — TSPE-428
2. Montrer qu'il y en a exactement une : que faut-il de plus ? — TSPE-429
3. Nombre de solutions sur ℝ d'après un tableau de variations : comment procéder ? — TSPE-430
4. Rédaction du cas strictement monotone : ranger les étapes (continuité, monotonie, k entre les images, conclusion) — TSPE-430
5. Intervalle ouvert ou infini : par quoi remplacer f(a) et f(b) ? (les limites) — TSPE-429

**H. Théorème des valeurs intermédiaires · Applications** (+ 2 → 4)

1. f(x) = x³ + 3x − c sur [a ; b] : signe de f′, f(a), f(b), nombre de solutions de f(x) = 0 (cases) — TSPE-430
2. g(x) = eˣ + x sur ℝ : limites aux bornes, nombre de solutions de g(x) = k (case) — TSPE-430

**I. Théorème des valeurs intermédiaires · Problèmes** (4)

1. Bénéfice B(x) (cubique sur [0 ; 5], tableau donné) : nombre de productions pour un bénéfice nul (case) — TSPE-430
2. Température continue sur une journée, T(0) et T(12) donnés : a-t-elle valu 20 °C ? (choix justifié) — TSPE-428
3. Population strictement croissante : le seuil est atteint une seule fois, année encadrée par un tableau (cases) — TSPE-430
4. Altitude d'un objet lancé, strictement décroissante après le sommet : instant unique où h = h₀ (case) — TSPE-430

**J. Encadrer une solution · Applications** (+ `d3ae0f61` → 4)

1. Balayage au pas 0,01 : tableau donné, encadrement d'amplitude 0,01 (cases) — TSPE-431
2. Une étape de dichotomie à la main : f(m) donné, intervalle suivant (cases) — TSPE-431
3. Arrondi au centième de α à partir d'un encadrement et du signe de f au milieu (case) — TSPE-431

**K. Encadrer une solution · Algorithmes** (+ `641e5a83`, `a48f550e` → 3)

1. Dichotomie : nombre d'étapes pour une amplitude ≤ 10⁻ᵖ en partant de [a ; b] (case) — TSPE-433

Bilans : un modèle publié par notion, choisis à la composition du fichier des séries.

## Lot des modèles : écriture (2026-12-02)

- Générateurs `docs/wip/questions/series-tspe-continuite-{a,b}.py` → `scripts/questions/tspe-series-continuite-{a,b}/` : 16 (A–E) + 18 (F–K) = **34** modèles, tous `T_SPE`.
- Écarts à la phase 0 : B3 a une 3e variation (courbe lisse) pour que les propositions ne se devinent pas ; C1 note `c` le réel de raccord (`a` reste le paramètre) ; H2 a une 2e variation $\mathrm{e}^x - x = k$ (0 ou 2 solutions : $\mathrm{e}^x + x$ en donne toujours 1) ; I1 a une 2e variation (0 ou 2 solutions) ; G4 : l'étape « k entre les images » s'appuie sur la monotonie, pour un ordre unique.
- Vérifié : simulation 16 + 18 verts ; `question:specs` toutes vertes ; créés en base locale (copie des fichiers) et aperçus rendus pour les 34, 0 erreur de console.
- Corrigé à l'aperçu : le tableau de J1 (7 colonnes) cachait le changement de signe sur petit téléphone → tableau vertical.
- Pièges : `cleanCoefficients` ne nettoie pas l'intérieur d'un `\begin{cases}` (« 1x ») → ±1 écartés des tirages ; fraction non simplifiée ou « 3,0 » = « forme non optimale » ; cocher une partie des bonnes réponses = « forme non optimale ».

## Fichier des séries (2026-12-02)

- 13 séries dans l'ordre du découpage ; partie toujours écrite ; groupe écrit sauf pour les bilans. Notions : continuité en un point, Suites récurrentes, valeurs intermédiaires, encadrement d'une solution ; bilan « Continuité » sans notion (continuité en un point + Suites récurrentes : rien de commun), bilan « Valeurs intermédiaires » sur la notion Continuité.
- Bilans (10 questions chacun, pas de carte) : Continuité = A1, A4, B2, `10393ff9`, `a94acfec`, C1, `ec4fa70f`, D2, `3603141b`, `57063ada` ; Valeurs intermédiaires = F1, G2, G3, `bb7dc033`, `2491dd75`, H2, I1, J1, `d3ae0f61`, K1.
- Séries de moins de 5 questions, comme la composition validée : Continuité en un point · Applications (4), Suites · Cours (4), Suites · Applications (4), TVI · Applications (4), TVI · Problèmes (4), Encadrer · Applications (4), Encadrer · Algorithmes (3).
- `niveauxAcceptes` vide : tous les modèles retenus sont T_SPE.
- Simulation en prod : 13 prêtes, 0 refus, 0 chapitre lié. Essai local (copie sans ids, modèle d'essai « Continuité (essai) » `daafa0ef…` lié à un chapitre de la classe locale de Terminale spé, 34 brouillons locaux publiés, 4 modèles absents en local retirés de la copie) : 13 enregistrées, rattachées, publiées ; relance = 0 écriture ; vu côté prof (`pnpm voir --compte prof`) : bloc, deux parties, groupes, bilans en fin de partie, 0 erreur de console.

## Journal

- 2026-12-02 : chapitre retrouvé, points relevés, découpage proposé puis validé ; inventaire ;
  composition publiée en page à cocher.
- 2026-12-02 : phase 0 validée ; 34 modèles écrits, simulés, essayés en local.
- 2026-12-02 : David a créé les 34 brouillons en prod (vérifié : 34 `draft`, `T_SPE`) ; migration de rangement générée, test d'intégration vert.
- 2026-12-02 : #3617 mergée (34 modèles + migration de rangement) ; `db:migrate` à lancer par David.
- 2026-12-02 : `db:migrate` lancé par David ; vérifié en prod : 34 rangés, 34 tags, 34 brouillons.
- 2026-12-02 : relecture validée par David dans la conversation ; simulation de `publier-lot` : 16 + 18 passent.
- 2026-12-02 : 34 modèles publiés par David ; fichier des séries généré, simulé, essayé en local.
