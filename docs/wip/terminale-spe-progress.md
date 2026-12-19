# Chantier `terminale-spe` — modèles de chapitre de Terminale spécialité

## Reprendre ici

_Mis à jour le 2026-12-15, chapitre 14 fait (#4127, #4134) : les 14 chapitres ont leurs séries._

- **État** : 14 modèles de chapitre `T_SPE` en prod ; répartition des points validée ; **les 14 chapitres sont faits**
  (fichiers `scripts/series/chapitres/T_SPE-*.json`, journaux archivés), le dernier étant le chapitre 14 (Loi des grands
  nombres, 28 séries) · **Prochaine action** : aucune pour les séries de Tle spé · **En attente de David** : rien ·
  **Pièges en cours** : modèles de chapitre en `draft`, sans chapitre de classe lié : les séries rattachées ne sont
  publiées nulle part tant qu'une classe n'est pas liée · **Worktree / branche** : aucun (journal sur `main`).

---

## Existant (prod, lecture seule, 2026-12-12)

- Un seul modèle de chapitre `T_SPE` : « Continuité » (publié le 2026-12-02), à renommer (ch. 6).
- Style des titres de 1re spé : « à quoi sert la notion : la notion » (« Modéliser un phénomène discret : les
  suites », « Quantifier le hasard - les probabilités »).

## Choix de structure (validés par les titres retenus)

- Suites : un seul chapitre (récurrence + limites).
- Géométrie dans l'espace : trois chapitres espacés (ch. 4, 8, 10), comme le BO.
- Probabilités de fin d'année : un seul chapitre (sommes de variables + loi des grands nombres).
- Parties transversales (logique, algorithmique) réparties dans les chapitres, pas de chapitre propre.

## Découpage validé (2026-12-12)

| #   | Période       | Titre                                                                                    | Contenu du BO                                                                                   | Durée   |
| --- | ------------- | ---------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- | ------- |
| 1   | Sept. – oct.  | Prouver pas à pas, prédire à l'infini : récurrence et limites de suites                  | Récurrence, limites, comparaison, gendarmes, qⁿ, monotone bornée ; listes Python                | 4 sem.  |
| 2   | Oct.          | Compter sans tout énumérer : le dénombrement                                             | k-uplets, permutations, combinaisons, Pascal ; ensembles                                        | 2 sem.  |
| 3   | Oct. – nov.   | Décrire le comportement aux bords : les limites de fonctions                             | Limites, asymptotes, opérations, croissances comparées (exp)                                    | 2 sem.  |
| 4   | Nov.          | Se repérer et se déplacer dans l'espace : les vecteurs                                   | Combinaisons linéaires, coplanarité, bases, repères, positions relatives                        | 2,5 sem |
| 5   | Nov. – déc.   | Décrire la courbure d'une courbe : la convexité                                          | Dérivée d'une composée, dérivée seconde, convexité, point d'inflexion                           | 2 sem.  |
| 6   | Déc.          | Parcourir sans rupture : la continuité _(modèle existant « Continuité », à renommer)_    | TVI, image d'une suite convergente, uₙ₊₁ = f(uₙ) ; dichotomie                                   | 1,5 sem |
| 7   | Janv.         | Ramener l'immense à l'échelle humaine : la fonction logarithme                           | ln réciproque de exp, propriétés, équations, limites, croissances comparées                     | 3 sem.  |
| 8   | Janv. – févr. | Mesurer l'espace : le produit scalaire                                                   | Orthogonalité, projeté orthogonal, distances, bases orthonormées                                | 2 sem.  |
| 9   | Févr.         | Prévoir le nombre de succès sur plusieurs essais : la loi binomiale                      | Épreuves indépendantes, schéma de Bernoulli, loi binomiale                                      | 2 sem.  |
| 10  | Mars          | De la figure aux calculs : représenter les objets de l'espace par des équations          | Représentations paramétriques, vecteur normal, équation cartésienne, intersections              | 2 sem.  |
| 11  | Mars          | Modéliser un phénomène périodique : sinus et cosinus                                     | Dérivées, parité, périodicité, variations, courbes, sin(x)/x                                    | 1,5 sem |
| 12  | Mars – avr.   | Trouver une fonction à partir de sa vitesse de variation : les équations différentielles | Primitives, y′ = ay, y′ = ay + b                                                                | 2,5 sem |
| 13  | Avr. – mai    | Mesurer une aire, mesurer une variation : le calcul intégral                             | Intégrale et aire, théorème fondamental, propriétés, valeur moyenne, IPP, rectangles            | 3 sem.  |
| 14  | Mai           | Dompter le hasard à grande échelle : la loi des grands nombres                           | Linéarité de l'espérance, variance d'une somme, échantillon, Bienaymé-Tchebychev, concentration | 3 sem.  |

Environ 33 semaines ; juin : révisions, épreuves de spécialité, Grand oral.

Raisons de l'ordre : récurrence utile toute l'année ; dénombrement avant la binomiale ; continuité avant ln
(réciproque de exp) ; primitives avant intégrales ; loi des grands nombres en clôture des probabilités ; espace et
probabilités intercalés dans l'analyse.

Raisons de quelques titres (pour ne pas refaire le débat) : ch. 6 « parcourir sans rupture » (idée de David) ;
ch. 9 « nombre de succès », pas « répéter » (la répétition mène aussi à d'autres lois) ; ch. 12 « vitesse de
variation », pas « variations » (confusion avec le sens de variation) ; ch. 13 deux idées : aire algébrique
(mesure de la fonction) et variation totale (théorème fondamental) ; ch. 14 l'imprévisible devient régulier
à grande échelle.

## Création en prod (2026-12-12)

Script SQL passé par David dans l'éditeur de Supabase (une transaction) : renommage de « Continuité »
(`361aad6a`, publié, 0 chapitre lié) et 13 modèles `draft`, `grades = {T_SPE}`, auteur = celui des modèles de
1re spé, `created_at` décalé d'une seconde par chapitre pour l'ordre de l'année, 6 sections chacun. Relu en
lecture seule : 14 modèles, 6 sections chacun.

## Chapitres de l'année (suivi pour `/series-chapitre`)

Le skill prend ici le premier chapitre non coché, dans l'ordre. Une session propre par chapitre.

| #   | Modèle de chapitre (titre court) | Séries                                                                                                           | Chantier                     |
| --- | -------------------------------- | ---------------------------------------------------------------------------------------------------------------- | ---------------------------- |
| 1   | Récurrence et limites de suites  | ✅ 21 séries (`scripts/series/chapitres/T_SPE-suites.json`)                                                      | —                            |
| 2   | Dénombrement                     | ✅ 21 séries (`scripts/series/chapitres/T_SPE-denombrement.json`)                                                | —                            |
| 3   | Limites de fonctions             | ✅ 23 séries (`scripts/series/chapitres/T_SPE-limites-de-fonctions.json`)                                        | —                            |
| 4   | Vecteurs de l'espace             | ✅ 20 séries (`scripts/series/chapitres/T_SPE-vecteurs-de-l-espace.json`)                                        | —                            |
| 5   | Convexité                        | ✅ 21 séries (`scripts/series/chapitres/T_SPE-convexite.json`)                                                   | —                            |
| 6   | Continuité                       | ✅ 13 séries (`scripts/series/chapitres/T_SPE-continuite.json`, titre du modèle à mettre à jour dans ce fichier) | —                            |
| 7   | Logarithme                       | ✅ 33 séries (`scripts/series/chapitres/T_SPE-logarithme.json`)                                                  | —                            |
| 8   | Produit scalaire                 | ✅ 25 séries (`scripts/series/chapitres/T_SPE-produit-scalaire.json`)                                            | —                            |
| 9   | Loi binomiale                    | ✅ 24 séries (`scripts/series/chapitres/T_SPE-binomiale.json`)                                                   | `series-tspe-binomiale`      |
| 10  | Équations de l'espace            | ✅ 22 séries (`scripts/series/chapitres/T_SPE-equations-espace.json`)                                            | —                            |
| 11  | Sinus et cosinus                 | ✅ 19 séries (`scripts/series/chapitres/T_SPE-trigo.json`)                                                       | `series-tspe-trigo`          |
| 12  | Équations différentielles        | ✅ 26 séries (`scripts/series/chapitres/T_SPE-equa-diff.json`)                                                   | `series-tspe-equa-diff`      |
| 13  | Calcul intégral                  | ✅ 36 séries (`scripts/series/chapitres/T_SPE-integrales.json`)                                                  | `series-tspe-integrales`     |
| 14  | Loi des grands nombres           | ✅ 28 séries (`scripts/series/chapitres/T_SPE-grands-nombres.json`)                                              | `series-tspe-grands-nombres` |

## Répartition des points du programme entre les chapitres (validée par David le 2026-12-12)

326 points `T_SPE` en prod. **Règle par défaut : la rubrique du BO donne le chapitre** (un chapitre = une
rubrique, sauf la géométrie dans l'espace, déjà calée sur les trois rubriques du BO). Exceptions :

| Point                                                         | Rubrique du BO | Chapitre | Raison                                                            |
| ------------------------------------------------------------- | -------------- | -------- | ----------------------------------------------------------------- |
| TSPE-391 [D] limites de exp en ±∞                             | Suites         | 3        | limite de fonction ; la démonstration utilise le ch. 1, déjà fait |
| TSPE-304 démontrer par récurrence                             | Vocabulaire    | 1        |                                                                   |
| TSPE-302 négation avec quantificateurs                        | Vocabulaire    | 1        | définitions des limites de suites                                 |
| TSPE-301 n-uplets · TSPE-540 produit cartésien                | Vocabulaire    | 2        |                                                                   |
| TSPE-303 raisonner par équivalence, propriété caractéristique | Vocabulaire    | 7        | résolution d'équations et d'inéquations (exp, ln)                 |

Points laissés dans leur rubrique malgré un lien avec un autre chapitre (à citer, pas à recompter) :
limites de **suites** par croissances comparées (TSPE-402, 576-579, rubrique Limites) → ch. 3, après le ch. 1 ;
espérance et variance de la binomiale (TSPE-522, 621, 528, 623, rubrique Sommes) → ch. 14, comme le BO (il faut
la linéarité) ; projeté orthogonal : définition et démonstration au ch. 8, coordonnées (TSPE-369, 370) au ch. 10 ;
méthode de Newton (TSPE-396 Suites, TSPE-434 Continuité) : chacune dans son chapitre.

## Décisions pour le skill `series-chapitre` (David, 2026-12-12)

1. Répartition des points ci-dessus, faite une fois pour l'année ; les points doivent aussi **baliser** les
   modèles de chapitre : **(a) un vrai lien modèle de chapitre ↔ points du programme dans l'appli** (code,
   migration, ADR), chantier `points-modele-chapitre` (ADR 0055) : la répartition ci-dessus est reportée dans
   l'appli par une migration de données ; **les points reliés à chaque modèle font foi** désormais.
2. Le skill suit l'ordre de l'année : il prend le premier chapitre non coché du tableau ci-dessus.
3. Approfondissements possibles (hors exemples d'algorithme, qui ont déjà leur type) : une série à part par
   partie, hors bilan.
4. Section **Préparation** : à remplir avec les prérequis des niveaux antérieurs, mais ces niveaux ne sont pas
   complets → chaque Préparation se note ci-dessous pour être reprise et vérifiée plus tard.
5. Chantiers nommés `series-tspe-<chapitre court>`.
6. Validations 1 (découpage) et 2 (composition) réunies sur une seule page : à essayer sur le chapitre 1.

## Préparations à revoir

Une ligne par chapitre fait : prérequis retenus, niveaux antérieurs encore incomplets, date.

| Chapitre                           | Prérequis mis en Préparation                                                                                                                                                                                                                                                                                                                                                             | À revoir quand                                                                                                                                                                                                                                                                                                                                                                                                                             |
| ---------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 1. Récurrence et limites de suites | 5 séries neuves de modèles de 1re spé, rangées en Préparation (#3912, validées par David le 2026-12-12) : notations et calcul de termes ; sens de variation ; suites géométriques ; notion de limite ; seuil                                                                                                                                                                             | Clos le 2026-12-15 (`prepa-terminale-progress.md`) : uₙ₊₁ = f(uₙ) et arithmético-géométriques relèvent de la Tle, pas de la 1re ; 3 Cours et méthodes de 1re spé ajoutés en tête (définir une suite, démontrer « géométrique », seuil)                                                                                                                                                                                                     |
| 2. Dénombrement                    | 2 séries neuves de modèles de 2de (`niveauxPreparation: ["2"]`, composition validée par David le 2026-12-12) : ensembles (∈, ⊂, réunion, intersection, cardinal d'une réunion, couple de A × B) ; arbres et tirages (deux épreuves, urne numérotée, sans remise)                                                                                                                         | 2de sans modèle « dénombrer avec un tableau à double entrée » ni « lister les issues d'une expérience » : y revenir quand elle en aura                                                                                                                                                                                                                                                                                                     |
| 3. Limites de fonctions            | 2 séries neuves (`niveauxPreparation: ["2", "1_SPE"]`, composition validée par David le 2026-12-13) : fonctions de référence (carré, inverse, racine carrée, 2de) ; calculer avec l'exponentielle (courbe, signe, e⁻ˣ = 1/eˣ, quotient et puissance, croissance selon k, 1re spé)                                                                                                        | Clos le 2026-12-15 (`prepa-terminale-progress.md`) : fonction cube comblée en 2de (x³ = k et x³ < k sur le graphique, ajoutés en fin) ; « factoriser par la plus haute puissance » est une technique de Tle, déjà dans les séries du chapitre ; « Fonctions de référence » ouverte par 4 cartes de 2de (`88e0b0b9` carré, `9122223f` inverse, `87c4d22f` racine carrée, `efe5716d` cube ; 2026-12-15, chantier `series-seconde-reference`) |
| 4. Vecteurs de l'espace            | 2 séries neuves de modèles de 2de (`niveauxPreparation: ["2"]`, composition validée par David le 2026-12-13) : calculer avec les vecteurs du plan (Chasles, produit par un réel, colinéarité sur la figure, décomposition) ; coordonnées et colinéarité dans le plan (AB⃗, milieu, parallélogramme, critère, alignement)                                                                 | aucun manque relevé en 2de pour ces prérequis ; les points TSPE-326, 327, 328, 330 n'avaient pas de modèle avant ce chapitre (19 neufs écrits)                                                                                                                                                                                                                                                                                             |
| 5. Convexité                       | 2 séries neuves de modèles de 1re spé (`niveauxPreparation: ["1_SPE"]`, composition validée par David le 2026-12-13) : dériver avec les formules de 1re (dérivées usuelles, produit, quotient) ; tangente et sens de variation (équation de tangente, signe de f′, variations lues sur la courbe de f′)                                                                                  | aucun manque relevé en 1re spé (complète) ; 16 modèles neufs `T_SPE` (cartes et Cours de la composée, de la dérivée seconde, de la convexité, du point d'inflexion), réutilisables par le ch. 6 de Tle comp.                                                                                                                                                                                                                               |
| 7. Logarithme                      | 1 série neuve de modèles de 1re spé (`niveauxPreparation: ["1_SPE"]`, composition validée par David le 2026-12-13) : calculer et résoudre avec l'exponentielle (eᵃ⁺ᵇ, produit et quotient d'exponentielles, sens de variation, comparer, eᵘ = eᶜ, eᵘ = eᵛ, eᵘ < eᶜ)                                                                                                                      | aucun manque relevé en 1re spé (complète) ; 19 modèles `T_COMP` empruntés (`niveauxAcceptes`), 3 neufs `T_SPE` (croissances comparées de ln)                                                                                                                                                                                                                                                                                               |
| 8. Produit scalaire                | 2 séries neuves de modèles de 1re spé (`niveauxPreparation: ["1_SPE"]`, composition validée par David le 2026-12-14) : le produit scalaire dans le plan (projection, normes et angle, coordonnées, bilinéarité, norme d'une somme) ; orthogonalité et projeté dans le plan (caractériser l'orthogonalité, orthogonaux ou non, projeté orthogonal, vecteur normal ou directeur, Al-Kashi) | aucun manque relevé en 1re spé ; erreurs prévues ajoutées à 5 modèles de 1re spé de la Préparation ; équations de plan, représentations paramétriques et sphère laissées au chapitre 10                                                                                                                                                                                                                                                    |
| 9. Loi binomiale                   | 1 série neuve de modèles de 1re spé (`niveauxPreparation: ["1_SPE"]`, composition validée par David le 2026-12-14) : variable aléatoire et loi (définition, phrase ↔ notation, événements {X = a}, {X ⩽ a}, P(X ⩽ a) et P(X > a), loi à partir d'un arbre pondéré) ; arbres pondérés et probabilités totales mis dans la partie 1 du chapitre, que le programme de Tle spé redemande     | aucun manque relevé en 1re spé ; erreurs prévues ajoutées à 3 modèles de 1re spé de la Préparation ; espérance et variance laissées au chapitre 14                                                                                                                                                                                                                                                                                         |
| 10. Équations de l'espace          | 2 séries neuves (`niveauxPreparation: ["1_SPE", "2"]`, composition validée par David le 2026-12-14) : équations de droites dans le plan (équation cartésienne, vecteur directeur, vecteur normal, 2de et 1re spé) ; systèmes de deux équations (2de)                                                                                                                                     | aucun manque relevé en 2de ni en 1re spé ; 13 modèles neufs `T_SPE` (cartes, Cours, Méthodes, problèmes dans un cube et un tétraèdre) ; erreurs prévues ajoutées à 17 modèles publiés                                                                                                                                                                                                                                                      |
| 11. Sinus et cosinus               | 2 séries neuves de modèles de 1re spé (`niveauxPreparation: ["1_SPE"]`, composition validée par David le 2026-12-14) : le cercle trigonométrique (radian, réel associé à un point, ramener dans ]−π ; π]) ; cosinus et sinus d'un réel (valeurs remarquables, signes, angles associés)                                                                                                   | aucun manque relevé en 1re spé ; 14 modèles neufs `T_SPE` (cartes, Cours, Méthodes, deux problèmes) ; erreurs prévues ajoutées à 20 modèles publiés ; `679a2e3e` (1re spé) garde deux anciennes erreurs prévues qui égalent la bonne réponse sur certains tirages (écart L194)                                                                                                                                                             |
| 12. Équations différentielles      | 1 série neuve de modèles de 1re spé (`niveauxPreparation: ["1_SPE"]`, composition validée par David le 2026-12-14), la même qu'au ch. 8 de Tle comp. : « Dériver pour reconnaître une primitive (rappels de 1re) » (dérivées usuelles, de exp et de e^(at), polynôme, e^(ax + b), fonction de dérivée nulle)                                                                             | aucun manque relevé en 1re spé ; 15 modèles `T_COMP` empruntés (`niveauxAcceptes`), 7 neufs `T_SPE` (cartes sinus/cosinus et (v′∘u)×u′, méthode des formes, groupe y′ = ay + f) ; erreurs prévues ajoutées à 5 modèles publiés                                                                                                                                                                                                             |
| 13. Calcul intégral                | 2 séries (`niveauxPreparation: ["5", "1_SPE"]`, composition validée par David le 2026-12-15) : aires des figures usuelles (rappels, 5e et 1re spé) ; dériver un produit (rappels de 1re, pour l'IPP)                                                                                                                                                                                     | aucun manque relevé ; 24 modèles `T_COMP` empruntés (`niveauxAcceptes`), 4 neufs `T_SPE` (cartes linéarité/positivité et IPP, méthodes IPP et suites d'intégrales) ; erreurs prévues ajoutées à 7 modèles publiés ; `496f958d` (1re spé, dériver un produit affine × exp) écarté : spec rouge, V293                                                                                                                                        |
| 14. Loi des grands nombres         | 1 série neuve de modèles de 1re spé (`niveauxPreparation: ["1_SPE"]`, composition validée par David le 2026-12-15) : espérance, variance, écart type (rappels de 1re : définitions, E(aX + b), espérance, variance et écart type à partir de la loi)                                                                                                                                     | aucun manque relevé en 1re spé ; 14 modèles neufs `T_SPE` (cartes, vrai ou faux, Méthodes, trois problèmes) ; 5 modèles `T_COMP` empruntés (`niveauxAcceptes`) ; erreurs prévues ajoutées à 20 modèles publiés ; `ec2ccb2b` (1re spé, comparer deux dispersions) écarté : `\textcolor` hors `$`, V297                                                                                                                                      |

**2026-12-13 : la 1re spé est complète** (séries des 8 chapitres faites, journal `premiere-spe-progress.md`). Relu
d'après la nouvelle étape de `/series-chapitre` § 6 :

- Manques toujours là (recherche par titre en prod, aucun modèle publié de 1re spé) : ch. 1, suites
  arithmético-géométriques et uₙ₊₁ = f(uₙ) ; ch. 3, « factoriser par la plus haute puissance » et fonction cube.
- Gain possible sur toutes les Préparations faites avant : y mettre en tête les Cours et Méthodes de 1re spé écrits
  depuis (outil n° 123, `completer-serie`, pas encore livré ; jamais à la main dans l'appli).
- Prévu (recommandation validée par David le 2026-12-13) : rien tout de suite ; les chapitres restants puisent dans
  la 1re spé complète ; après l'outil n° 123, une session courte « Préparations de Terminale » (Tle spé et Tle comp.
  ensemble) : Cours de 1re spé en tête des Préparations faites, et petit lot de modèles de 1re spé proposé pour les
  manques ci-dessus.
- **Fait le 2026-12-15** (journal `prepa-terminale-progress.md`, phase 0 validée par David) : Cours, méthodes et
  cartes de 1re spé ajoutés en tête de 15 Préparations (12 Tle spé, 3 Tle comp.) ; aucun modèle neuf, les manques
  restants relevant de la Tle.
