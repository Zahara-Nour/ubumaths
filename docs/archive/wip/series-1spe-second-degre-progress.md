# Chantier `series-1spe-second-degre` — séries « Je vérifie que j'ai compris », Second degré (1re spé)

## Reprendre ici

_Mis à jour le 2026-12-12, après #3917 — chantier clos._

- **État** : clos. 27 modèles publiés (#3915), 25 séries écrites et rattachées au modèle de chapitre (#3917) ·
  **Prochaine action** : aucune ; chapitre suivant `/series-chapitre 1_SPE` (Trigonométrie) · **En attente de David** : rien · **Pièges en cours** : aucun (pièges versés
  dans le skill `series-chapitre`) · **Worktree / branche** : aucun.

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

## Réponse de David (validation 1, 2026-12-12)

« Je valide » : découpage validé tel que proposé (deux parties, un « Pour aller plus loin » par partie, bilan de la
partie 2 rangé sous la notion Second degré). **Q1 (logique répartie ou série à part) sans réponse explicite** :
reposée avec la composition.

## Inventaire des modèles existants (prod, publiés, 2026-12-12)

77 modèles exportés (`export-question-templates.ts`, scratchpad) et lus variation par variation : tous les modèles
publiés des nœuds du chapitre ou tagués d'un de ses points, plus les prérequis de 2de (identités remarquables,
produit nul, x² = a, tableau de signes, fonction carré). Aucune carte de cours ; il manque les **Cours** (seul un
vrai ou faux de 12 variations, `f8ccc8b6`, sans point) et **toutes les Méthodes** ; aucun **Problème** en contexte.

## Composition (validation 2)

Page à cocher par série : https://claude.ai/artifact/B4HXGdm5F6b3uPpSyXECPM (65 fiches, export de la prod en
lecture seule, `page-a-cocher.ts` puis rangement par série, capacité `db`). `×n` = `quantity`. **25 séries (dont 4
de Préparation), 26 modèles à écrire.**

| #   | Série                                                              | Modèles (× quantité) (questions)                                                                                                                     | À écrire                                                                                                                                                                                                                                                                                     |
| --- | ------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1   | Préparation · Identités remarquables                               | `85f6e96e`, `6909bfde`, `d1648508` ×3, `9c51a729` (6)                                                                                                | —                                                                                                                                                                                                                                                                                            |
| 2   | Préparation · Équations produit nul et x² = a                      | `bb3b8e76` ×3, `ac9579d6` ×3 (6)                                                                                                                     | —                                                                                                                                                                                                                                                                                            |
| 3   | Préparation · Signe d'un produit                                   | `f0163416` ×2, `6bb5ff09` ×2, `71174c9c` ×2 (6)                                                                                                      | —                                                                                                                                                                                                                                                                                            |
| 4   | Préparation · Fonction carré                                       | `602bd8d7`, `a1cd5403` ×2, `71c7933f` ×2, `8bc8159f` (6)                                                                                             | —                                                                                                                                                                                                                                                                                            |
| 5   | Formes d'un trinôme · Cours                                        | `2871990c` ×3, `44b58fce` ×3, `64e53490` ×2 (8) ; si Q1 (a) : `536c01bb` ×1 ; si Q1 (a) : `fb3b536c` ×1                                              | 2 : Les trois formes : développée ax² + bx + c, canonique a(x − α)² + β, factorisée a(x − x₁)(x − x₂) ; α = −b/(2a) — choix, 3 var. ; Carte : les trois formes et ce qu'on lit sur chacune                                                                                                   |
| 6   | Formes d'un trinôme · Méthodes                                     | — (0)                                                                                                                                                | 2 : Quelle forme utiliser pour : racines, sommet, extremum, f(0), signe ? — choix, 5 var. ; Forme canonique par complétion du carré, x² + 2ax = (x + a)² − a² : étapes à ranger                                                                                                              |
| 7   | Formes d'un trinôme · Applications                                 | `45e47034` ×2, `5d8d9436` ×2, `a9aece33` ×3, `87140df3`, `9e5c79e3` ×2 (10)                                                                          | —                                                                                                                                                                                                                                                                                            |
| 8   | Racines et factorisation · Cours                                   | `f8ccc8b6` ×4 (4)                                                                                                                                    | 3 : Racine : P(r) = 0 ; racines x₁, x₂ ⟺ P(x) = a(x − x₁)(x − x₂) — choix, 3 var. ; Somme et produit des racines : x₁ + x₂ = −b/a, x₁x₂ = c/a — choix, 2 var. ; Carte : racines, forme factorisée, somme et produit                                                                          |
| 9   | Racines et factorisation · Méthodes                                | — (0)                                                                                                                                                | 2 : Factoriser : quelle stratégie ? racine apparente, b = 0 (identité ou x² = k), c = 0 (facteur x), racines entières par somme et produit, sinon discriminant — choix, 5 var. ; Une racine connue, trouver l'autre : par le produit (ou la somme) — étapes à ranger                         |
| 10  | Racines et factorisation · Applications                            | `1b1a6d7b`, `eae2ff6a`, `a0089728`, `2dd2b712`, `aab8e41c` ×2, `9adefa88` ×2, `0dee4515`, `88a4432e`, `f6219e5a` (11)                                | —                                                                                                                                                                                                                                                                                            |
| 11  | Parabole · Cours                                                   | — (0)                                                                                                                                                | 3 : Sommet S(α ; β) de a(x − α)² + β, axe x = α — choix, 3 var. ; Orientation selon le signe de a, minimum ou maximum — vrai ou faux, 3 var. ; Carte : parabole, sommet, axe, orientation                                                                                                    |
| 12  | Parabole · Applications                                            | `56b1803f` ×3, `9f00da01`, `f81b8735`, `493adeb4`, `7efa9e79` ×2, `1acb6d47`, `6ea9ece7` (10)                                                        | —                                                                                                                                                                                                                                                                                            |
| 13  | Formes et racines · Pour aller plus loin · Problèmes (hors bilan)  | `aee1b98f` ×3, `6ace8b95` ×3 (6)                                                                                                                     | —                                                                                                                                                                                                                                                                                            |
| 14  | Formes et racines · Bilan                                          | les 22 évaluables ×1 (22)                                                                                                                            | 1 : + les neufs évaluables de la partie (≈ 7 : choix des Cours et des Méthodes, sans les cartes)                                                                                                                                                                                             |
| 15  | Équations du second degré · Cours                                  | `32993a13` ×3 (3) ; si Q1 (a) : `e5205176` ×2                                                                                                        | 3 : Discriminant Δ = b² − 4ac ; selon le signe de Δ, solutions et formules — choix, 3 var. ; Vrai ou faux : Δ < 0 ⇒ aucune solution ; Δ = 0 ⇒ x₀ = −b/(2a) ; a et c de signes contraires ⇒ deux solutions — 3 var. ; Carte : discriminant, les trois cas, formules                           |
| 16  | Équations du second degré · Méthodes                               | — (0)                                                                                                                                                | 3 : Résoudre sans Δ ou avec ? b = 0, c = 0, forme factorisée, identité remarquable, sinon Δ — choix, 5 var. ; Résoudre ax² + bx + c = k ou P(x) = Q(x) : tout ramener à un membre nul d'abord — étapes à ranger ; Résoudre ax² + bx + c = 0 avec Δ : étapes à ranger                         |
| 17  | Équations du second degré · Applications                           | `b09c430a`, `f69a6e9e` ×2, `c2e70ba1`, `25a7549a`, `ab2bfc54` ×2, `604f83b7` ×2, `f199b3c7`, `29f4ca68`, `80489c90` (12) ; si Q1 (a) : `ab663da7` ×1 | —                                                                                                                                                                                                                                                                                            |
| 18  | Équations du second degré · Démonstrations                         | `8865b98c` ×4 (4)                                                                                                                                    | —                                                                                                                                                                                                                                                                                            |
| 19  | Signe d'un trinôme · Cours                                         | — (0)                                                                                                                                                | 2 : Signe de ax² + bx + c : du signe de a sauf entre les racines ; Δ < 0 : du signe de a partout — choix, 3 var. ; Carte : signe d'un trinôme selon Δ, tableau de signes                                                                                                                     |
| 20  | Signe d'un trinôme · Applications                                  | `afe51ac4` ×2, `568c7bee` ×2, `b48d72dd` ×2, `82e40d16`, `33dffa7a`, `5397c20f` (9)                                                                  | —                                                                                                                                                                                                                                                                                            |
| 21  | Inéquations · Méthodes                                             | — (0)                                                                                                                                                | 2 : Résoudre une inéquation du second degré : étapes à ranger (tout dans un membre, racines, signe de a, lire l'ensemble) ; Solutions entre les racines ou à l'extérieur ? selon a et le sens de l'inégalité — choix, 4 var.                                                                 |
| 22  | Inéquations · Applications                                         | `9e1d084e` ×5, `878d57c5` ×2 (7)                                                                                                                     | —                                                                                                                                                                                                                                                                                            |
| 23  | Choisir une forme pour résoudre · Problèmes                        | — (0)                                                                                                                                                | 4 : Optimisation : enclos de périmètre fixé, aire maximale (forme canonique) ; Bénéfice R(x) − C(x) : quand est-il positif ? maximal ? ; Projectile : hauteur h(t), quand touche-t-il le sol, hauteur maximale ; Géométrie : longueur x qui donne une aire donnée (équation du second degré) |
| 24  | Équations et signe · Pour aller plus loin · Problèmes (hors bilan) | `1b062bd5` ×3, `d25bd762` ×3 (6)                                                                                                                     | —                                                                                                                                                                                                                                                                                            |
| 25  | Équations et signe · Bilan                                         | les 17 évaluables ×1 (17)                                                                                                                            | 1 : + les neufs évaluables de la partie (≈ 12 : choix des Cours et des Méthodes, les 4 Problèmes)                                                                                                                                                                                            |

Recommandations (à valider) :

1. **`niveauxAcceptes` : `1_GEN` et `1_TECHNO`** pour `9adefa88` (factoriser connaissant les racines, 1re techno),
   `f81b8735`, `493adeb4`, `7efa9e79` (parabole par la symétrie), `82e40d16` (signe d'une forme factorisée) : sans
   dérivée ni discriminant, ils vont avant l'outil de 1re spé. `niveauxPreparation : ["2"]` pour la Préparation.
2. **Écartés** : `18e26873` (doublon de `1b1a6d7b`) ; `129067e4`, `8a7e39b7` (allure selon a : dans le Cours à
   écrire) ; `e539088a`, `f95f05a0` (1re gén., redondants) ; `0113c53d`, `f900ea05` (variations, déjà en Dérivation) ;
   `610a25fb` (2de, deux formes seulement : les Méthodes à écrire le remplacent) ; `db7bb314` (factorisée à
   choisir, redondant avec `604f83b7`).
3. **Racines par le discriminant en partie 2** : `604f83b7` (factoriser, la plupart des variations passent par Δ) va
   en Équations · Applications ; la partie 1 factorise sans Δ (racines apparentes, somme et produit).
4. `f8ccc8b6` (vrai ou faux, 12 variations sur tout le chapitre) ×4 en Racines · Cours : ses variations sur la
   parabole et le signe se répètent dans les Cours de ces groupes ; il est sans point (à tagger 1SPE-244 ?).
5. Séries au-delà d'une dizaine : Racines · Applications (11, 9 démarches distinctes), Parabole · Applications (10),
   Équations · Applications (12 : Δ, racines exactes, racine double, ensemble des solutions, factoriser, forme
   canonique, paramètre, lecture graphique). Bilans : 22 + ≈ 7 neufs et 17 + ≈ 12 neufs, sous 30, pas coupés.
6. Problèmes « Choisir une forme pour résoudre » : 4 modèles neufs, dans le bilan de la partie 2.

### Questions (validation 2)

- **Q1 (reposée)** : vocabulaire et logique (a) répartis — `536c01bb`, `fb3b536c` en Formes · Cours ; `e5205176` en
  Équations · Cours ; `ab663da7` en Équations · Applications — ou (b) une série « Vocabulaire et logique » à part ?
- **Q5** : 1re gén. et 1re techno acceptés pour les 5 modèles de la recommandation 1 ?
- **Q6** : la Préparation de 2de telle que proposée (4 séries de 6 questions) ?

## Réponses de David sur la composition (2026-12-12)

Recommandations demandées, puis « je valide » :

1. **Logique répartie** : `536c01bb`, `fb3b536c` en Formes · Cours ; `e5205176` en Équations · Cours (×2) ; tous
   trois dans les bilans. **`ab663da7` écarté** (contraposée sur la parité, hors second degré), remplacé par un
   modèle neuf en Équations · Méthodes (contraposée de « si Δ < 0, pas de racine »).
2. **`niveauxAcceptes: ["1_GEN", "1_TECHNO"]`** : `9adefa88`, `f81b8735`, `493adeb4`, `7efa9e79`, `82e40d16`.
3. **Préparation validée**, `niveauxPreparation: ["2"]` ; dans « Fonction carré », `8bc8159f` remplacé par
   `37f39db3` (antécédents).
4. `f8ccc8b6` : tag 1SPE-244 à poser par David dans la page du modèle.

Composition validée : 25 séries, **27 modèles à écrire**.

## Lot des modèles : phase 0 (validation 3)

**27 modèles neufs**, en brouillon, `grades: ['1_SPE']`, un point de 1re spé par modèle. Marqueur « question de
cours » sur les Cours et les Méthodes ; **5 cartes** (`courseCard`, modèles à part, jamais en bilan). Chaque
variation a un coup de pouce ; chaque case d'écriture mathématique, ses erreurs prévues. Méthodes : choix simple ou
étapes à ranger, jamais de calcul. Pas de variable `e`. Question d'accès : personne ne lit rien de neuf (brouillons,
visibles des seuls admin et prof).

**A. Formes d'un trinôme · Cours** (2)

1. Les trois formes : reconnaître développée, canonique a(x − α)² + β (α = −b/(2a)), factorisée a(x − x₁)(x − x₂) ;
   que vaut α — choix, 3 var. — 1SPE-246
2. Carte : les trois formes et ce qu'on lit sur chacune (c = f(0), sommet, racines) — 1SPE-254

**B. Formes d'un trinôme · Méthodes** (2)

3. Quelle forme utiliser pour : les racines, le sommet, l'extremum, f(0), le signe ? — choix simple, 5 var. —
   1SPE-254
4. Forme canonique par complétion du carré, x² + 2ax = (x + a)² − a² : étapes à ranger — 1SPE-246

**C. Racines et factorisation · Cours** (3)

5. Racine : r racine ⟺ P(r) = 0 ; deux racines x₁, x₂ ⟺ P(x) = a(x − x₁)(x − x₂) — choix, 3 var. — 1SPE-244
6. Somme et produit : x₁ + x₂ = −b/a, x₁x₂ = c/a — choix, 2 var. — 1SPE-245
7. Carte : racines, forme factorisée, somme et produit — 1SPE-244

**D. Racines et factorisation · Méthodes** (2)

8. Factoriser : quelle stratégie ? racine apparente, b = 0 (identité ou x² = k), c = 0 (facteur x), racines
   entières par somme et produit, sinon discriminant — choix simple, 5 var. — 1SPE-253
9. Une racine connue, trouver l'autre par le produit : étapes à ranger — 1SPE-383

**E. Parabole · Cours** (3)

10. Sommet S(α ; β) de a(x − α)² + β, axe x = α — choix, 3 var. — 1SPE-247
11. Orientation selon le signe de a ; le sommet est un minimum si a > 0, un maximum si a < 0 — vrai ou faux, 3 var.
    — 1SPE-247
12. Carte : parabole, sommet, axe, orientation — 1SPE-384

**F. Équations du second degré · Cours** (3)

13. Discriminant Δ = b² − 4ac ; selon son signe, nombre de solutions et formules — choix, 3 var. — 1SPE-386
14. Vrai ou faux : Δ < 0 ⇒ aucune solution ; Δ = 0 ⇒ x₀ = −b/(2a) ; a et c de signes contraires ⇒ deux solutions —
    3 var. — 1SPE-248
15. Carte : discriminant, les trois cas, formules — 1SPE-248

**G. Équations du second degré · Méthodes** (4)

16. Résoudre sans Δ ou avec ? b = 0, c = 0, forme factorisée, identité remarquable, sinon Δ — choix simple, 5 var.
    — 1SPE-386
17. Résoudre P(x) = k ou P(x) = Q(x) : ramener à un membre nul d'abord — étapes à ranger — 1SPE-386
18. Résoudre ax² + bx + c = 0 avec Δ — étapes à ranger — 1SPE-386
19. Contraposée de « si Δ < 0, l'équation n'a pas de solution » ; « Δ ⩾ 0 » condition nécessaire, suffisante ? —
    choix, 3 var. — 1SPE-205

**H. Signe d'un trinôme · Cours** (2)

20. Signe de ax² + bx + c : du signe de a sauf entre les racines ; Δ < 0 : du signe de a partout ; Δ = 0 — choix,
    3 var. — 1SPE-249
21. Carte : signe selon Δ, les trois tableaux de signes — 1SPE-249

**I. Inéquations · Méthodes** (2)

22. Résoudre une inéquation du second degré : étapes à ranger (un membre nul, racines, signe de a, lire
    l'ensemble) — 1SPE-250
23. Solutions entre les racines ou à l'extérieur ? selon le signe de a et le sens de l'inégalité — choix, 4 var. —
    1SPE-250

**J. Choisir une forme pour résoudre · Problèmes** (4, Saisie, en contexte)

24. Enclos de périmètre fixé contre un mur : aire A(x), aire maximale par la forme canonique — 1SPE-254
25. Bénéfice B(x) = R(x) − C(x) : pour quelles quantités est-il positif ? (inéquation) — 1SPE-250
26. Projectile h(t) = −5t² + v₀t + h₀ : hauteur maximale (forme canonique), instant où il touche le sol (Δ) —
    1SPE-254
27. Géométrie : longueur x pour qu'une aire vaille une valeur donnée (équation du second degré) — 1SPE-386

Rangement (migration) : chaque modèle sous le nœud de son point ; le n° 19 sous « par contraposée » (Logique), sa
série restant rangée selon son groupe.

## Lot : essai (2026-12-12)

- Phase 0 validée par David (2026-12-12, « je valide »). Générateur `docs/wip/questions/series-1spe-second-degre.py`
  → 27 fichiers dans `scripts/questions/1spe-series-second-degre/`. Écart à la phase 0 : G4 v3 demande « que
  démontrer » (contraposée) au lieu de la condition nécessaire ou suffisante, que `e5205176` couvre déjà.
- `question:specs` : 27 importables. Corrigé en route : messages d'erreur avec `h(t)`, `A(x)`, `B(x)`, `a=-1<0`
  (réécrits à la résolution) remplacés par des mots ; tirages resserrés pour des fractions irréductibles (D1 v4 :
  a ∈ {2 ; 4}, b impair ; G1 v2 : b ∈ {7 ; 11 ; 13}) et sans « 1 x » (J2 v2 : q ⩾ 2). Les chaînes brutes `r"…"`
  du générateur gardaient `\n\n` littéral : converti à l'écriture (fonction `sauts`).
- Titres : aucun des 27 n'existe en prod (MCP, lecture seule).
- Base locale : 27 brouillons créés ; page à cocher tirée de la base locale, publiée
  (https://claude.ai/artifact/7dsYGHKDJbKpmJ1MZnYpTp, capacité `db`) ; ids locaux retirés des fichiers (fichiers
  régénérés identiques). `/dev/modeles` (serveur du worktree, admin) : 0 erreur de console, 0 requête en échec ;
  les alertes « sans point · sans nœud » sont attendues, le rangement vient de la migration.
- **Commande pour David** (brouillons en prod, ids écrits sur ma branche) :
  `pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-1spe-second-degre/scripts/create-questions.ts --dir /Users/david/Coding/js/ubumaths-wt-series-1spe-second-degre/scripts/questions/1spe-series-second-degre --publier`

## Brouillons en prod et rangement (2026-12-12)

- David a lancé `create-questions --publier` (chemin absolu du worktree) : 27 créés en brouillon, ids écrits sur la
  branche ; dépôt principal propre.
- `migration-rangement.ts` : 27 « rangé » (nœud + tag, un point de 1re spé chacun),
  `20261212202939_questions_1spe_series_second_degre_rangement_tags.sql`. Test `migrations-rangement-tags.test.ts`
  vert (pile de test). Question d'accès : personne ne lit rien de neuf.
- `security-auditor` (2026-12-12) : aucun finding bloquant (forme identique à la migration sœur, 27 ids seulement,
  gardes tout-ou-rien, aucun rangement écrasé, rollback juste ; prod mesurée : 27 brouillons sans nœud ni tag).
  Faible : la migration ne vérifie pas le statut brouillon (sans effet sur les accès).
- PR #3915 mergée (CI verte, `pr:merger`), worktree et branche retirés. `migration list --linked` : deux migrations
  en attente, la nôtre et `20261212201826_chapter_template_points_seconde` (autre chantier) → pas de `db:migrate`
  de ma part, signalé à David.
- `db:migrate` lancé par David (2026-12-12) : a appliqué la nôtre et trois migrations de points de chapitres
  (`chapter_template_points_seconde`, `_3e`, `_tcomp`, autres chantiers). Vérifié en prod : 27 modèles, 27 rangés,
  27 tagués, 27 en brouillon.
- Relecture : `creer-serie.ts` refuse un modèle non publié, donc pas de série de relecture pour des brouillons ;
  adresse `/dev/modeles?noeud=1_SPE&statut=draft` (30 brouillons de 1re spé, dont 3 d'autres chantiers).
- Relecture validée par David (2026-12-12, « je valide »). `publier-lot` en simulation contre la prod : 27 brouillons
  passent le contrôle, aucune alerte de niveau. Commande pour David :
  `pnpm tsx scripts/questions/publier-lot.ts --dir scripts/questions/1spe-series-second-degre --publier`
- 2026-12-12 : David a lancé `publier-lot --publier` : 27/27 publiés (statut relu en base).

## Fichier des séries (2026-12-12)

- Généré (script du scratchpad) depuis la composition validée et les ids lus en prod : 25 séries (4 de Préparation,
  `niveauxPreparation: ["2"]`, `niveauxAcceptes: ["1_GEN", "1_TECHNO"]`). Modèles neufs ×2 (carte ×1), Cours :
  neufs, puis publiés, carte en dernier. Notion = rangement du groupe (découpage) ; bilans sous Second degré ;
  « Pour aller plus loin » : Second degré (partie 1), Équations polynomiales (partie 2).
- Bilans : les neufs évaluables « à choix » (comme dit la composition, sans les étapes à ranger ni les cartes) →
  Formes et racines : 24 + 7 (A1, B1, C1, C2, D1, E1, E2) = **31 q.** ; Équations et signe : 18 + 10 (F1, F2, G1,
  G4, H1, I2, J1–J4) = **28 q.** Pas coupés (≈ 30).
- Simulation prod : 25 prêtes, 0 refus, 0 chapitre lié. Essai local (copie sans 2 modèles absents en local,
  27 brouillons locaux publiés, modèle d'essai `5ecd0d00…01` lié à « Le second degré (essai) » de 1SPE 1) :
  25 enregistrées, rattachées, publiées ; relance = 0 écriture ; vu (`pnpm voir --ordi --chrome`, prof) :
  Préparation dans sa section, 2 parties, groupes, bilans en fin de partie, tableau du bloc, 0 erreur de console.
  Piège d'essai : un lien modèle → chapitre posé à la main en SQL ne recopie pas les sections du modèle (l'appli
  le fait) → section liée posée à la main dans le chapitre d'essai.
- **Commande pour David** :
  `pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-1spe-second-degre/scripts/series/creer-series-chapitre.ts --fichier /Users/david/Coding/js/ubumaths-wt-series-1spe-second-degre/scripts/series/chapitres/1_SPE-second-degre.json --publier`
- 2026-12-12 : David a lancé `creer-series-chapitre --publier` : 25 enregistrées, 25 rattachées, 0 publication
  (0 chapitre lié). Vérifié en prod : 25 rattachements au modèle `0be4f7e7`, 4 dans sa section Préparation,
  0 série typée sans notion ni partie. Ids commités, PR #3917 mergée.

## Fin (2026-12-12)

- Journal d'année : ch. 1 coché (25 séries), ligne « Préparations à revoir » remplie (pas de Cours de 2de).
- Skill `series-chapitre` : quatre pièges ajoutés (relecture des brouillons par `statut=draft`, chaînes brutes
  Python, sections d'un essai local avec Préparation, message de fusion refusé par commitlint).
- Rien de neuf pour `docs/systeme/`. Journal archivé.

## Point 1SPE-244 sur `f8ccc8b6` (2026-12-12, après clôture)

- David : « oui » à une migration plutôt qu'au clic (question d'accès : personne ne gagne ni ne perd de lecture).
- Relevé prod : modèle publié, {1_SPE}, sous Fonctions > Second degré, 0 tag ; 1SPE-244 sur le même nœud → un
  tag ajouté, sans déplacement. Migration écrite à la main
  `20261212225432_questions_1spe_tag_244_vrai_faux_second_degre.sql` (modèle absent → rien ; gardes ; rollback).
- Test `questions-1spe-tag-244-vrai-faux-second-degre.test.ts` : 9/9 ; rouge sans la migration (3 échecs, suite
  principale arrêtée). Piège : un modèle a au plus un point par programme (trigger), le test du rollback remplace
  le point au lieu d'en ajouter un.
- `security-auditor` : aucun finding bloquant (une table, un id, gardes sous verrou, rollback gardé ; gardes
  passantes en prod).
- PR #3919 mergée (deux rouges de CI sans lien, verts à la relance). `db:migrate` lancé par David (2026-12-13),
  seule migration en attente. Vérifié en prod : `f8ccc8b6` porte exactement 1SPE-244, `updated_at` inchangé.
