# 0047 — Familles périodiques : une forme commune au domaine et au solveur

- **Statut** : acceptée, réalisée (#3371, #3384, #3393) — chantier `familles-periodiques`, clos le
  2026-11-29, journal
  [`docs/archive/wip/familles-periodiques-progress.md`](../archive/wip/familles-periodiques-progress.md)
- **Date** : 2026-11-29 · **Décidée par** : David (« je te suis »)
- Écarts visés : L117, V138 (domaine), V143, V144 (solveur).

## Contexte

Deux parties du moteur décrivent « des valeurs qui reviennent périodiquement » :

- le **domaine** (`PeriodicExclusion`, `domain/types.ts`) : **un** point de base et une période
  (`π/2 + kπ`). Ni deuxième point de base, ni point isolé à côté. D'où les refus de
  `1/(sin x cos 2x)`, `1/((x − 1) cos x)`, `tan x + 1/(x − 3)` ;
- le **solveur** (`PeriodicSolutionFamily`, `solve/types.ts`) : plusieurs points de base sur une
  période commune, mais pas de point isolé non plus. D'où `(x − 1) cos x = 0` qui oublie x = 1
  (V143). Et il ne sait pas retirer une famille d'une autre : `sin 2x / sin x = 0` jette toute la
  famille au lieu de garder π/2 + kπ (V144).

Chacun a sa réunion (`mergePeriodicFamilies`) : exacte en fractions de π côté domaine
(`domain/periodic-families.ts`), en valeurs approchées côté solveur (`solve/periodic.ts`). Deux
codes, deux règles d'écriture.

Relevé du 2026-11-29 : `PeriodicExclusion` est lu dans une quarantaine d'endroits (27 fichiers :
domaine, continuité, variations, signe, limites, réciproque, intégration, inéquations, Atelier) ;
la famille du solveur dans 17 fichiers.

## Décision

| Sujet                   | Décision                                                                                                                                                                                                                                                                                                                    |
| ----------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Forme commune           | Un ensemble de points = **des points de base** + **une période commune** + **des points isolés** : `{−π/4 ; 0 ; π/4} + kπ`, et à côté `{1}`. Module neuf `mathAST/periodic-points/`, sous le domaine et le solveur, qui n'appelle ni l'un ni l'autre                                                                        |
| Opérations de la brique | Réunion, points communs, différence (retirer une famille ou des points d'une autre), appartenance d'un point, mise en écriture. Une seule de chaque                                                                                                                                                                         |
| Calcul                  | **Exact** quand les points se lisent `c + qπ` (c, q rationnels) : c'est le code actuel du domaine, généralisé à plusieurs points de base. Sinon (`arcsin(1/3) + 2kπ`) : comparaison approchée, comme le solveur aujourd'hui, **pour le solveur seulement** ; le domaine refuse ce qui n'est pas exact                       |
| Écriture                | Celle du solveur aujourd'hui, portée par la brique : période la plus courte ; dans chaque famille le point de base le plus proche de 0 (le positif à égalité) ; points isolés d'abord, puis bases en ordre croissant. Le domaine et le solveur écrivent donc pareil sans s'appeler. **Amendé le 2026-11-29**, voir plus bas |
| Type du domaine         | `PeriodicExclusion` **change de forme sur place** (`basePoint` → plusieurs points de base, plus des points isolés), il ne gagne pas un type frère. Le compilateur désigne ainsi chaque lecteur, aucun ne peut ignorer la nouvelle forme en silence                                                                          |
| Lecteurs du domaine     | Chaque lecteur passe à « plusieurs points de base + points isolés » (boucle sur les bases) ou, s'il ne sait pas, **refuse** ce cas comme aujourd'hui. Aucune réponse existante ne change                                                                                                                                    |
| Type du solveur         | `PeriodicSolutionFamily` garde ses champs et gagne les **points isolés**. Le produit nul et le changement de variable les y rangent au lieu de rendre la main (V143) ; le quotient retire les pôles par la différence de la brique (V144)                                                                                   |
| Écriture « du manuel »  | `displayFamilies` inchangé (`sin 2x = sin x` garde 2kπ ; π/3 + 2kπ/3) : il reste prioritaire à l'affichage                                                                                                                                                                                                                  |
| Sens de dépendance      | Le domaine n'appelle toujours pas le solveur (le solveur appelle `computeDomain`). Le domaine obtient les zéros du dénominateur facteur par facteur, comme aujourd'hui, et les réunit par la brique                                                                                                                         |
| Garde-fous gardés       | Périodes sans commune mesure : refus. Plus de 512 points sur la période commune : refus. Famille à côté d'un intervalle (`tan x + √x`) : refus, hors chantier                                                                                                                                                               |

## Amendement du 2026-11-29 : la valeur sans π est la base

Décidé par David à l'ouverture de la PR 3, sur une sonde de 6 785 saisies (journal du chantier,
« PR 3 — sonde » et « deuxième sonde »).

- **Quand une valeur de la famille s'écrit sans π, c'est elle la base** : `sin(x + 2) = 0` rend
  −2 + kπ (et non π − 2 + kπ, pourtant plus proche de 0) ; `tan(x + 1) + cot(x + 1)` est défini sur
  ℝ ∖ {−1 + kπ/2}. C'est l'écriture du professeur (x + 2 = kπ), et le solveur ne se contredit plus
  (`sin(x + 1) = 0` rendait −1 + kπ, `sin(x + 2) = 0` rendait π − 2 + kπ).
- **Les autres bases de même décalage s'écrivent de part et d'autre d'elle** : la réponse sans
  décalage, décalée. `sin x cos 2x = 0` rend {−π/4 ; 0 ; π/4} + kπ ; `sin(x + 3) cos(2x + 6) = 0`
  rend {−3 − π/4 ; −3 ; π/4 − 3} + kπ.
- Rien ne change sans décalage, ni pour une famille dont aucune valeur ne s'écrit sans π
  (`cos(x + 2) = 0` garde π/2 − 2 + kπ), ni pour une seule fonction dans le domaine
  (`tan(x + 2)` garde l'écriture de son exclusion d'origine).
- Écarté : ranger les autres bases « à la suite » de la base sans π (1 ; 1 + π/4 ; 1 + 3π/4) :
  s'écarte de l'écriture sans décalage (−π/4 ; 0 ; π/4), 84 réponses de la sonde changées.

Code : `hasPiFreeSibling` et `turnsToCentre` (`periodic-points/exact.ts`), appliqués par la brique
(`aroundPiFreeBase`, pour le solveur) et par `domain/periodic-families.ts` (`closestToZero`).

## Découpage proposé

1. **Brique + changement de forme, sans changement de réponse.** Module `periodic-points`, ses
   tests ; `PeriodicExclusion` et la famille du solveur passent à la nouvelle forme ; les deux
   `mergePeriodicFamilies` deviennent des appels à la brique. Preuve : toute la suite mathAST et
   le registre des écarts rendent les mêmes réponses qu'avant.
2. **Domaine** : plusieurs familles et points isolés (L117, V138).
3. **Solveur** : point isolé à côté d'une famille (V143), famille moins ses pôles (V144).

Les preuves rouges (L117, V138, V143, V144) sont écrites dès l'étape 1 et verdissent aux étapes 2
et 3.

## Écarté

- **Un type frère à côté de `PeriodicExclusion`** (l'ancien pour une famille, un nouveau pour
  plusieurs) : moins de lignes touchées, mais un lecteur qui ne connaît pas le nouveau type le
  traiterait comme « autre chose » sans que rien ne le signale. Ces cas sont aujourd'hui des refus ;
  ils deviendraient des réponses fausses possibles dans les variations, le signe, la continuité.
- **Élargir le domaine seul** : le solveur garderait V143 et V144, et les deux réunions
  continueraient de diverger (écarté par David le 2026-11-29).
- **Le domaine appelle le solveur pour « dénominateur = 0 »** : boucle, le solveur appelle déjà le
  domaine.
- **Tout en valeurs approchées** : le domaine perdrait son calcul exact (kπ et π/2 + kπ → kπ/2
  démontré, pas constaté à 10⁻⁹ près).

## Conséquences

- Un gros diff mécanique à l'étape 1 (une quarantaine de lectures à reprendre), relu par
  `code-reviewer` en Opus.
- Le lot `mathast-second-degre` est resté en attente jusqu'à la fin du chantier (un seul lot
  mathAST à la fois) ; libéré à la clôture, le 2026-11-29.
- `tan x + √x` et les périodes sans commune mesure restent des refus honnêtes.
