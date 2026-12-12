# Chantier `series-seconde-reels` — séries « Je vérifie que j'ai compris », Nombres réels (2de)

## Reprendre ici

_Mis à jour le 2026-12-13, après la publication du lot._

- **État** : 19 modèles publiés (David) ; fichier `scripts/series/chapitres/2-nombres-reels.json` (26 séries, dont 3 de
  Préparation) généré par `docs/wip/questions/series-seconde-reels-fichier.py`, commité sur la branche ; simulation
  prod : 26 prêtes ; essai local OK · **Prochaine action** : après l'écriture, vérifier en prod (26 séries, 26
  rattachements, 3 dans la section Préparation), commiter les ids, PR, merge ; puis cocher le ch. 1 dans
  `seconde-progress.md` · **En attente de David** :
  `pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-seconde-reels-series/scripts/series/creer-series-chapitre.ts --fichier /Users/david/Coding/js/ubumaths-wt-series-seconde-reels-series/scripts/series/chapitres/2-nombres-reels.json --publier`
  · **Pièges en cours** : modèle de chapitre en `draft`, 0 chapitre lié (0 publication attendue) · **Worktree /
  branche** : `ubumaths-wt-series-seconde-reels-series` · `data/series-seconde-reels-series`.

---

## Chapitre (prod, lecture seule, 2026-12-12)

- Modèle de chapitre **« Situer et encadrer un nombre : les nombres réels »**, `ce0c5746-a661-42fa-9cd2-9e5f38aaec5e`,
  grades `2`, statut `draft`. Chapitres de classe liés : **0**. Aucune série rattachée.
- 33 points reliés (ADR 0055) : Nombres réels 2-243 à 259, 420 à 422 (dont démonstrations 255, 256 ; algorithme
  257 ; approfondissements 258, 259) ; vocabulaire ensembliste 2-201, 403, 202, 404, 405, 203, 204, 407 ; logique
  2-210, 408, 217 ; automatismes 2-502, 503.
- Arbre : branche « Ensembles » (notion « Ensembles de nombres » : appartenance et inclusion, intervalles, ℕ ℤ 𝔻 ℚ ℝ,
  nombres irrationnels ; notion « Opérations sur les ensembles ») ; « Fonction valeur absolue » (définition et
  distance, équations et inéquations) ; « Décimaux : numération » (encadrement, arrondis et ordres de grandeur) ;
  Logique (et, ou, non ; par l'absurde) ; Algorithmique (boucle bornée, pour 2-257).

## Inventaire (prod, publiés, 2026-12-12)

Chaque point a 1 à 5 modèles publiés de 2de : 54 modèles lus variation par variation (export dans le scratchpad).
Aucun modèle de cours (cartes, définitions de 𝔻 et ℚ, notations d'intervalles, encadrement, chiffres
significatifs), aucune Méthode. Deux modèles sans point : `37b3a637` (|x − a| > r), `896125d8` (plusieurs valeurs
absolues). Alerte de la page brute : `3b0a04c0` (placer un réel) a des graduations à 11-15 px sur téléphone.
Préparation : modèles publiés de 5e (droite graduée, comparer), 4e (racines carrées, rationnel), 3e (inéquations).

## Découpage et composition (validations 1 et 2, proposées le 2026-12-12)

Données : [`questions/series-seconde-reels-composition.py`](questions/series-seconde-reels-composition.py)
(23 séries + 3 de Préparation, modèles × quantité, à écrire, notes, écartés). Page à cocher, une fiche par série :
https://claude.ai/artifact/RjhaECxJjUkBaCr9E281sM (capacité `db`, page brute de `page-a-cocher.ts` sur 57 modèles,
regroupée par série par un script jetable du scratchpad).

| Partie                                   | Groupe                         | Notion                         | Types                                       |
| ---------------------------------------- | ------------------------------ | ------------------------------ | ------------------------------------------- |
| Ensembles de nombres                     | Ensembles et symboles          | Ensembles (branche)            | Cours · Applications                        |
| Ensembles de nombres                     | ℕ, ℤ, 𝔻, ℚ, ℝ                  | Ensembles de nombres           | Cours · Applications                        |
| Ensembles de nombres                     | Démonstrations du cours        | nombres irrationnels           | Démonstrations                              |
| Ensembles de nombres                     | —                              | Ensembles (branche)            | Bilan                                       |
| Ensembles de nombres                     | Pour aller plus loin           | ℕ, ℤ, 𝔻, ℚ, ℝ                  | Applications (hors bilan)                   |
| Droite numérique, intervalles, val. abs. | Droite numérique               | ℕ, ℤ, 𝔻, ℚ, ℝ                  | Applications                                |
| Droite numérique, intervalles, val. abs. | Intervalles                    | intervalles                    | Cours · Applications                        |
| Droite numérique, intervalles, val. abs. | « Et », « ou » et intervalles  | et, ou, non                    | Applications                                |
| Droite numérique, intervalles, val. abs. | Valeur absolue et distance     | Fonction valeur absolue        | Cours · Méthodes · Applications             |
| Droite numérique, intervalles, val. abs. | —                              | Ensembles de nombres (Q3)      | Bilan                                       |
| Encadrer, arrondir, estimer              | Encadrements décimaux          | encadrement                    | Cours · Applications                        |
| Encadrer, arrondir, estimer              | Encadrer √2 par balayage       | encadrement                    | Algorithmes                                 |
| Encadrer, arrondir, estimer              | arrondis et ordres de grandeur | arrondis et ordres de grandeur | Cours · Méthodes · Applications · Problèmes |
| Encadrer, arrondir, estimer              | —                              | Décimaux : numération          | Bilan                                       |

23 séries, ~134 questions de l'existant (bilans compris), **19 modèles à écrire** : Cours (cartes et choix, 13),
Méthodes (4 : valeur absolue → distance → intervalle ; chiffres significatifs à garder, contrôler un résultat),
Problèmes (2 : arrondi adapté en géométrie, en physique). Écartés : |expression littérale| (hors programme), les
modèles de la fonction valeur absolue (ch. 10), deux doublons, entiers (ch. 3), boucles (ch. 5).

### Questions posées à David

1. Préparation : trois séries du collège (droite graduée et comparaison, 5e ; racines carrées et rationnels, 4e ;
   inéquations, 3e), `niveauxPreparation: ["5", "4", "3"]` ? Recommandation : oui.
2. Démonstrations : ouvrir la série par `d9a627e4` « Raisonner par l'absurde » ×2 (point 2-217 ; sinon dans aucune
   série) ? Recommandation : oui.
3. Bilan de la partie 2 (groupes dans trois branches, sans nœud commun) rangé sous « Ensembles de nombres » ?
   Recommandation : oui.

### Réponse de David (2026-12-12)

« Je valide », en réponse au message qui reprenait les trois recommandations : **1. oui** (Préparation 5e, 4e,
3e, `niveauxPreparation: ["5", "4", "3"]`) ; **2. oui** (`d9a627e4` ×2 en ouverture des Démonstrations) ; **3. oui**
(bilan de la partie 2 sous « Ensembles de nombres »). Aucun verdict dans la page à cocher : la validation porte sur
toute la composition.

## Lot des modèles : phase 0 (proposée le 2026-12-12)

19 modèles neufs, en brouillon, `grades: ['2']`, un point par modèle (codes de prod). Formes : **Cours** = 6 cartes à
retourner, chacune un modèle à part (`courseCard`, non évaluable), et 7 modèles à choix ou vrai/faux ; **Méthodes** =
choix **simple** de la démarche, jamais de calcul ; **Problèmes** = cases. Chaque variation a un coup de pouce ;
chaque case d'écriture mathématique, ses erreurs prévues. Titres choisis distincts des modèles de la prod. Question
d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

**A. Ensembles et symboles · Cours** (+ `e41081cc` ×2, `c22d387e` ×2 → 6)

1. Carte « élément (∈), sous-ensemble (⊂), ensemble vide (∅), intersection (dans A et dans B), réunion (dans A ou
   dans B) » — 2-203
2. Intersection ou réunion ? « les éléments qui sont dans A et dans B », « dans A ou dans B », « dans au moins un des
   deux » (choix, 3 var. ; piège : « ou » lu comme exclusif) — 2-404

**B. ℕ, ℤ, 𝔻, ℚ, ℝ · Cours** (+ `5062197a` ×1 → 5)

3. Carte « ℕ ⊂ ℤ ⊂ 𝔻 ⊂ ℚ ⊂ ℝ ; décimal = a/10ⁿ ; rationnel = p/q (q ≠ 0) ; irrationnel = réel non rationnel (√2, π) »
   — 2-243
4. Définitions : un décimal s'écrit… ; un rationnel s'écrit… ; un irrationnel est… (choix, 3 var. ; pièges : « a un
   nombre fini de chiffres » pour un rationnel, « a une infinité de décimales » pour un irrationnel) — 2-247
5. Vrai ou faux : « tout entier relatif est décimal », « tout décimal est rationnel », « 1/3 est décimal », « π est
   rationnel », « √9 est irrationnel » (vrai/faux, 5 var.) ×2 — 2-248

**C. Intervalles · Cours** (3)

6. Carte « [a ; b], ]a ; b[, [a ; +∞[, ]−∞ ; a] ; crochet tourné vers le nombre = borne comprise ; du côté de l'infini,
   toujours ouvert » — 2-244
7. Notation : quel intervalle pour « a ⩽ x < b », pour « x > a » ; « [a ; +∞] » est-il juste ? ; [a ; b] contient-il a ?
   (choix, 3 var.) ×2 — 2-407

**D. Valeur absolue et distance · Cours** (+ `a0018475` ×1 → 3)

8. Carte « |a| = distance de a à 0 ; |a − b| = distance entre a et b ; |x − a| ⩽ r ⟺ x ∈ [a − r ; a + r] » — 2-245
9. Lire une valeur absolue comme une distance : |x − 3| est la distance entre x et… ; |x + 2|, entre x et… (piège : 2
   au lieu de −2) ; |a − b| = |b − a| ? (choix, 3 var.) — 2-420

**E. Valeur absolue et distance · Méthodes** (4)

10. Pour résoudre |x − a| ⩽ r : que faire ? lire « la distance de x à a est au plus r », puis prendre l'intervalle
    centré en a de rayon r (pièges : x ⩽ a + r seul, centré en −a, rayon 2r) (choix simple, 3 var.) ×2 — 2-246
11. |x − a| ⩽ r ou |x − a| ⩾ r : les solutions sont-elles l'intervalle centré en a, ou ce qui est en dehors ? (choix
    simple, 2 var., sans calcul) ×2 — 2-246

**F. Encadrements décimaux · Cours** (3)

12. Carte « encadrement à 10⁻ⁿ près : a ⩽ x ⩽ a + 10⁻ⁿ, a décimal à n chiffres après la virgule ; amplitude ;
    troncature » — 2-421
13. Quel encadrement est à 10⁻² près ? Quelle est l'amplitude de 1,41 < √2 < 1,42 ? (choix, 3 var.) ×2 — 2-253

**G. Arrondis et ordres de grandeur · Cours** (3)

14. Carte « chiffres significatifs (les zéros de tête ne comptent pas, ceux de queue si) ; pas plus précis que la donnée
    la moins précise ; la calculatrice donne des valeurs approchées » — 2-254
15. Vrai ou faux : « 0,0340 a trois chiffres significatifs », « 12 et 12,0 disent la même chose », « 0,333 333 333 3
    affiché par la calculatrice est égal à 1/3 », « 2,50 m est plus précis que 2,5 m » (vrai/faux, 4 var.) ×2 — 2-254

**H. Arrondis et ordres de grandeur · Méthodes** (4)

16. Combien de chiffres significatifs garder ? données à 2 et 3 chiffres significatifs → résultat à 2 ; choisir la
    règle, sans calculer (choix simple, 3 var.) ×2 — 2-254
17. Comment contrôler ce résultat de calculatrice ? un ordre de grandeur (pièges : refaire le même calcul, arrondir)
    (choix simple, 3 var. : virgule mal placée, facteur 10, signe) ×2 — 2-503

**I. Arrondis et ordres de grandeur · Problèmes** (+ `22b0a9d6` ×2, `c1efaedb` ×2 → 6)

18. Géométrie : diagonale d'un carré de côté mesuré (c√2), hauteur d'un triangle équilatéral, périmètre d'un cercle,
    arrondis au nombre de chiffres significatifs de la mesure (case, 3 var.) — 2-254
19. Physique : vitesse, masse volumique, débit à partir de deux mesures de précisions différentes, résultat au bon
    nombre de chiffres significatifs (case, 3 var.) — 2-254

Bilans : chaque neuf évaluable (cartes exclues) y entre une fois : partie 1 → 2, 4, 5 ; partie 2 → 7, 9, 10, 11 ;
partie 3 → 13, 15, 16, 17, 18, 19.

## Journal

- 2026-12-12 : chapitre retrouvé, 33 points relevés, 54 modèles de 2de et 11 du collège exportés et lus ;
  découpage et composition publiés sur une seule page.
- 2026-12-12 : découpage et composition validés par David en une fois ; phase 0 du lot des 19 modèles proposée.
- 2026-12-12 : phase 0 validée par David (« oui »).
- 2026-12-13 : lot des 19 modèles écrit ; `question:specs` 19/19 importables (147 specs vertes) ; essai local (19
  créés, page à cocher : seule alerte « sans point · sans nœud », attendue avant le rangement ; rendu vérifié à 390 px) ;
  PR #3922.
- 2026-12-13 : #3922 mergée ; worktree de rangement ouvert ; création des brouillons en prod demandée à David.
- 2026-12-13 : 19 brouillons créés en prod (David) ; migration de rangement mergée (#3926) ; `db:migrate` en attente, avec celle de `series-tcomp-suites`.
- 2026-12-13 : `db:migrate` joué par David (avec la migration de `series-tcomp-suites`) ; 19 modèles rangés et tagués, vérifiés en prod ; relecture demandée.
- 2026-12-13 : lot publié par David (19/19), validé sans verdict saisi dans `/dev/modeles` (« je valide »).
- 2026-12-13 : fichier des séries (26) ; simulation prod OK ; essai local (modèle « Nombres réels (essai) »
  `2ee1ce00…`, classe Seconde Locale ; `76fad8ba`, `c1efaedb` absents en local, retirés de la copie) : 26
  enregistrées, rattachées, publiées ; relance = 0 écriture ; vu côté prof, téléphone et ordi, 0 erreur de console.
  Piège d'essai : un modèle de chapitre local créé en SQL ne recopie pas sa section « Préparation » dans le chapitre
  lié (l'appli le fait) → séries de Préparation en « Non classé » ; corrigé à la main (`source_id`). Groupe sans nom
  (« arrondis et ordres de grandeur ») affiché en minuscules → nom de groupe posé, avec la majuscule.
