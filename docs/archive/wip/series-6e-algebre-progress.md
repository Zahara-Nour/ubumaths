# Chantier `series-6e-algebre` — séries « Je vérifie que j'ai compris », schémas en barre et motifs (6e)

## Reprendre ici

_Mis à jour le 2026-12-15, chantier clos._

- **État** : chantier clos ; 19 séries en prod, rattachées au modèle de chapitre (0 chapitre de classe lié, donc
  publiées nulle part pour l'instant) · **Prochaine action** : aucune ; chapitre suivant `/series-chapitre 6`
  (ch. 12, triangles) · **En attente de David** : rien · **Pièges** : les séries se diffuseront quand une classe
  sera liée au modèle · **Worktree / branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Trouver le nombre caché : schémas en barre et motifs »**, `86186bbc-e4c4-44c4-9286-0e20be399acc`,
  grades `6`, `draft`. Chapitres de classe liés : **0**. Aucune série rattachée. Six sections, dont « Préparation ».
- 3 points reliés : 6-142 (schémas en barre, nœud « nombre inconnu » `b71cd23f`), 6-143 (motif évolutif, nœud « suites de
  motifs » `c330a893`), 6-196 (répéter à la main une séquence, `algorithme`, nœud « Préalgorithmique » `3854295b`). Nœud
  commun des deux premiers : « Algèbre › Premiers pas algébriques » (`76ec9d1e`).
- BO (`cycle-3/6-nombres.md` § Algèbre) : quantités inconnues en mots, dessins, « éventuellement » lettres ; pas de lettres
  formelles avant le cycle 4. Exemples de réussite 6e : les primes d'une course (or, argent, bronze), la pastèque et
  l'ananas, les maisons d'allumettes (1, 4, 25 maisons ; tableau 6 + 24 × 5). Ni démonstration, ni approfondissement.

## Inventaire (prod, publiés, 2026-12-15)

Export dans le scratchpad, lu variation par variation. **Aucun Cours** (ni carte, ni « À savoir »). Méthodes : seulement
des choix sans calcul (a9c37578 schéma, 9e0a8c36 calcul, 3ffa86cd CM2 calcul de l'étape n).

| Point | Modèles de 6e publiés (id8, nb de variations)                                                                                                                                                                                                                                                              |
| ----- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 6-142 | a9c37578 (6, choisir le schéma), 9e0a8c36 (4, choisir le calcul), 660db94b (4, compléter l'énoncé), d79ea0bc (2, n fois plus), 2af325bb (3, parts et reste), 399342ff (4, somme et écart), e97ca3dd (2, trois parts), 4c967bde (2, deux achats), a06458ad (4, balances), 4048d9c5 (5, billets, devinettes) |
| 6-143 | 974dd27b (4, construire l'étape 4), 39bafe0e (7, régularité), 048246da (3, nombre dans la suite), b407006d (3, motif répétitif)                                                                                                                                                                            |
| 6-196 | a8ec4c14 (6, boucle « répéter »)                                                                                                                                                                                                                                                                           |

Aussi : 54fd68a7 (tableur, sans point, nœud Préalgorithmique) ; CM1/CM2 : c4011427, b28c7f78, 98f558e4, d962df2c (nombre
inconnu), 557f32a9, 37dd213b, ac5fcd5c, 4baa1364, 6223743f, dcb448fb, 3ffa86cd (motifs), b47f2699, e59976bf, 4d75350c,
1b122322 (suites) ; égalités à trous (818d5e6b, ba899229, f3bf4c64, CM2 et 6e) laissées hors chapitre.

**Erreurs prévues** (`question:specs --file` sur l'export) : 12 modèles retenus ont des cases sans erreur prévue —
`ERREURS_A_ECRIRE` du fichier de composition (dont 5 de la Préparation). Les cases à choix n'en prennent pas.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-15)

Données : [`questions/series-6e-algebre-composition.py`](../../wip/questions/series-6e-algebre-composition.py) (`python3` le
fichier donne les comptes). Page à cocher par série : https://claude.ai/artifact/54Gc63JKXYcoCZLdVdjPty (capacité `db`).

| Partie           | Groupes · types (rangement)                                                                                                                                                                     | Séries | À écrire |
| ---------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| Schémas en barre | Lire un schéma en barres C M A · Parts égales M A · Somme et écarts M A · Problèmes à deux nombres inconnus M P · Bilan (18) — tous « nombre inconnu »                                          | 10     | 12       |
| Motifs           | Motifs évolutifs C M A · Motifs répétitifs M A · Problèmes de motifs P (« suites de motifs ») · Répéter une séquence Algo (« Préalgorithmique », hors bilan) · Bilan (12, « suites de motifs ») | 8      | 5        |
| Préparation      | Nombres inconnus et motifs au CM1 et au CM2 : c4011427 v1, v3 · b28c7f78 v2 · d962df2c v2 · b47f2699 v1 · 37dd213b v3                                                                           | 1      | 0        |

19 séries, **98 questions** (+ 2 cartes). **17 modèles à écrire** (`grades: ['6']`) : 2 cartes (C1 schéma en barres, C3
motif évolutif), 2 vrai/faux, 8 Méthodes (combien de parts, par quoi commencer, combien d'ajouts, quelle étape, forme
n° R), 5 Problèmes (P1 à P3 sans schéma donné : l'élève le fait, la correction le dessine ; P4 maisons d'allumettes du
BO ; P5 tables accolées). Tous les groupes ont un nom de groupe. Titres libres dans `scripts/series/chapitres/6-*.json`.

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Deux parties (Schémas en barre, Motifs) avec un bilan chacune, plutôt qu'un seul bilan sous « Premiers pas
   algébriques » ? Recommandation : deux (deux savoir-faire distincts, bilans de 18 et 12).
3. Modèle de CM2 dans les séries de 6e (3ffa86cd, choisir le calcul de l'étape n, en Méthodes et au bilan), donc
   `niveauxAcceptes: ["CM2"]` ? Recommandation : oui.
4. Préparation « Nombres inconnus et motifs au CM1 et au CM2 », `niveauxPreparation: ["CM1", "CM2"]` ? Recommandation : oui.
5. Erreurs prévues des 12 modèles publiés retenus (dont 5 de la Préparation) dans ce chantier ? Recommandation : oui.

### Réponse de David (2026-12-15)

« je valide » : composition validée ; **2. oui** (deux parties, un bilan chacune) ; **3. oui**
(`niveauxAcceptes: ["CM2"]`, 3ffa86cd) ; **4. oui** (Préparation « Nombres inconnus et motifs au CM1 et au CM2 »,
`niveauxPreparation: ["CM1", "CM2"]`) ; **5. oui** (erreurs prévues des 12 modèles publiés dans ce chantier).

## Lot des modèles : phase 0 (validation 3, proposée le 2026-12-15)

17 modèles neufs, en brouillon, `grades: ['6']`, un point de 6e par modèle, rangés sous le nœud de leur point (lu en
prod : 6-142 → « nombre inconnu » `b71cd23f`, 6-143 → « suites de motifs » `c330a893`, les nœuds des groupes ; aucun
rangement refusé à prévoir). Formes : **Cours** = 2 cartes (`courseCard`, modèle à part, non évaluable) et 2 vrai/faux ;
**Méthodes** = choix **simple**, sans calcul, le piège de chaque mauvaise option expliqué dans la correction (une case
à choix ne prend pas d'erreur prévue) ; **Problèmes** = saisie, **trois erreurs prévues par case**, au tutoiement, spec
`incorrect`, aucune ne coïncide avec la bonne réponse sur les tirages (parcourus par script). Chaque variation a un coup
de pouce et une correction ; les Problèmes P1 à P3 ne donnent pas le schéma, la correction le dessine. Titres libres en
prod (vérifié le 2026-12-15). Question d'accès : personne ne lit rien de neuf (brouillons, admin et prof seuls).

**A. Schémas en barre** (6-142, nœud « nombre inconnu »)

1. C1 Carte « Cours : le schéma en barres » : une barre par quantité ; même longueur = même quantité ; « n fois plus » =
   n parts égales ; « de plus », « de moins » = l'écart au bout de la barre ; accolade = le total ; « ? » = ce qu'on
   cherche ; exemple dessiné (Léa et Tom).
2. C2 « Cours : vrai ou faux sur le schéma en barres », 3 var. : même longueur = même quantité (vrai) ; « 5 billes de
   plus que Tom : la barre de Tom est la plus longue » (faux) ; « 3 fois plus : 3 parts égales à celle de Tom » (vrai). ×2
3. M1 « Méthode : combien de parts égales dans un schéma en barres ? », 2 var. : n fois plus et le total → n + 1 parts
   (pièges : n ; n − 1 ; 2) ; n fois plus et l'écart → n − 1 parts (pièges : n ; n + 1 ; 1). ×2
4. M2 « Méthode : des objets identiques et un objet en plus, par quoi commencer ? » : retirer b du total, puis partager
   en a (pièges : c ÷ a ; c ÷ (a + 1) ; ajouter b puis diviser).
5. M3 « Méthode : une somme et un écart, par quoi commencer ? », 2 var. (« de plus », « de moins ») : retirer l'écart
   du total, puis partager en deux (pièges : total ÷ 2 ; ajouter l'écart puis ÷ 2 ; retirer l'écart seulement).
6. M4 « Méthode : trois primes et leurs écarts, par quoi commencer ? » (exemple du BO) : T − u + v, puis ÷ 3 (pièges :
   T ÷ 3 ; T − u − v puis ÷ 3 ; T + u − v puis ÷ 3).
7. M5 « Méthode : deux nombres inconnus, par quoi commencer ? », 2 var. (deux achats ; billets de 5 € et 10 €,
   « si tous étaient des billets de 5 € ») : comparer les deux lignes / faire l'hypothèse (pièges : total ÷ nombre
   d'objets ; ajouter les deux totaux ; chaque total ÷ 2). ×2
8. P1 « Problème : la veste et le pantalon » : ensemble T €, la veste coûte d € de plus ; 2 cases (pantalon, veste) ;
   erreurs : T ÷ 2 (et T ÷ 2 + d) ; (T + d) ÷ 2 pour le pantalon ; T − d sans ÷ 2.
9. P2 « Problème : l'album et le livre » : ensemble T €, l'album coûte n fois plus (n de 3 à 6) ; 2 cases ; erreurs :
   T ÷ n ; T ÷ 2 ; T ÷ (n − 1).
10. P3 « Problème : un partage de billes en trois » : N billes ; Léa 2 fois plus que Tom, Zoé k de plus que Tom ;
    3 cases ; erreurs : N ÷ 3 ; k oublié (N ÷ 4) ; k ajouté au lieu de retiré.

**B. Motifs** (6-143, nœud « suites de motifs »)

11. C3 Carte « Cours : le motif évolutif » : étapes numérotées ; ce qu'on ajoute d'une étape à la suivante ; étape n =
    étape 1 + (n − 1) × l'ajout ; tableau étape / nombre ; les maisons d'allumettes du BO (6 + 24 × 5 = 126).
12. C4 « Cours : vrai ou faux sur le motif évolutif », 3 var., toutes fausses avec leur raison : 10 ajouts jusqu'à
    l'étape 10 ; « étape 20 = 3 × 20 » quand l'étape 1 compte 4 ; doubler l'étape double le nombre. ×2
13. M6 « Méthode : combien d'ajouts jusqu'à l'étape n ? » : n − 1 fois l'ajout à l'étape 1 (pièges : n fois ; n fois
    à partir de 0 ; étape 1 × n), n tiré.
14. M7 « Méthode : à quelle étape le motif compte-t-il N éléments ? » : retirer l'étape 1, diviser par l'ajout, ajouter 1
    (pièges : N ÷ l'ajout ; N − l'étape 1 seulement ; oublier + 1).
15. M8 « Méthode : la forme n° R d'un motif répétitif » : le reste de R ÷ b donne la place dans le bloc (pièges : le
    quotient ; R − b ; R ÷ b arrondi), b et R tirés, reste non nul.
16. P4 « Problème : les maisons d'allumettes » (BO) : 3 cases (1, 4, n maisons, n de 20 à 40) ; erreurs : 6 × n ;
    5 × n ; 6 + n × 5.
17. P5 « Problème : les tables accolées » : table carrée à 4 places, tables en ligne ; 2 cases (places pour n tables,
    tables pour N personnes) ; erreurs : 4 × n ; 2 × n ; N ÷ 4.

Une erreur prévue qui égale la bonne réponse sur un tirage est remplacée par une autre vraie erreur, ou le tirage
écarté (dit dans le journal).

**C. Erreurs prévues de 12 modèles publiés** (`export-question-templates.ts` puis `update-published-questions.ts`,
lancé par David ; seuls `expectedErrors` et leurs specs changent, contrôlé par script) : celles de `ERREURS_A_ECRIRE`
du [fichier de composition](../../wip/questions/series-6e-algebre-composition.py), trois par case : d79ea0bc v1, v2 ; 2af325bb
v1, v2 ; 399342ff v1, v2 ; e97ca3dd v1, v2 ; 4c967bde v1, v2 ; 39bafe0e v1 à v4 ; a8ec4c14 v3 ; et pour la
Préparation c4011427 v1, v3 ; b28c7f78 v2 ; d962df2c v2 ; b47f2699 v1 ; 37dd213b v3. Une case où aucune erreur ne
se prévoit sans coïncider garde l'avertissement, raison au journal.

**Ensuite** : lot dans le worktree `ubumaths-wt-series-6e-algebre` (agents `pedagogy-expert` : un pour A, un pour B,
un pour C), `question:specs` vert, simulation `create-questions` contre la prod, essai local, puis brouillons créés
par David, migration de rangement, relecture dans `/dev/modeles`.

### Question posée à David

Phase 0 du lot (17 modèles neufs) et des erreurs prévues (12 modèles publiés) : oui ? Recommandation : oui.

### Réponse de David (2026-12-15)

« oui » : phase 0 du lot et des erreurs prévues validée.

## Lot écrit (2026-12-15)

Trois agents en parallèle : générateurs `questions/series-6e-algebre-a.py` (schémas en barre, C1, C2, M1–M5, P1–P3),
`-b.py` (motifs, C3, C4, M6–M8, P4, P5), `-erreurs.py` (publiés). Sorties `scripts/questions/6e-series-algebre/` (17,
préfixes `a-`, `b-`), `…-erreurs/` (12), instantané `…-publies/` (12), lot `algebre-erreurs-6`.

- `question:specs` : code 0 sur les 29 fichiers ; aucun avertissement sur les 17 neufs. Les avertissements restants
  des publiés portent sur des variations hors séries (37dd213b v1, v2, v4 ; b28c7f78 v1, v3 ; b47f2699 v2 à v4 ;
  c4011427 v2, v4 ; d962df2c v1, v3).
- Tirages énumérés : P1 748, P2 14, P3 65, motifs 1 543, publiés 1 370 745 ; aucune erreur n'égale la bonne réponse,
  aucune paire d'erreurs d'une même case ne coïncide (neufs).
- `create-questions` simulé contre la prod : 17 à créer, 0 en base. Essai local : 17 créés ; aperçus de C1, C3, P4,
  P5 vus (Chrome : 0 erreur de console ; verso des cartes en miroir dans la capture WebKit, artefact connu).
- Simulation `update-published-questions --lot algebre-erreurs-6` : 12 cibles, 112 specs neuves ; contrôle par script
  (moi) : seuls `expectedErrors` neufs et `testSpecs` ajoutées changent, aucune erreur existante touchée.
  `check:incremental` : 0 erreur.

Écarts avec la phase 0 :

- **P2** : n de 4 à 6 (pour n = 3, « total ÷ (n − 1) » = « total ÷ 2 ») ; livre = m × n × (n − 1) ≤ 90 €, 14 tirages.
  Erreurs de la case album : total ÷ 2, le total, le prix du livre. **P1**, **P3** : erreurs des autres cases
  reportées de la case de base (veste : total ÷ 2 + écart, prix du pantalon, total − écart ; Léa et Zoé de même).
- **M1** : n de 4 à 7 (total) et 3 à 6 (écart), sinon deux options identiques ; **M2** : règle ≠ cahier ; **M3**
  « de moins » : la question porte sur la plus petite quantité ; **M4** : u ≠ v.
- **P4** case « 1 maison » : 6 × n = 6 ; erreurs 4 (toit oublié), 7, 5. **P5** : trois erreurs par case (places :
  4n, 2n, 3n + 1 ; tables : N ÷ 4, N ÷ 2, (N + 2) ÷ 2), t impair de 9 à 25, n ≠ t. **C4 v1** : étape tirée de 8 à 15.
- Publiés, erreurs remplacées ou sous `{{if}}` : d79ea0bc (Léa : total − total ÷ n ; v2 n > 2), 399342ff (p > d),
  e97ca3dd (u ≠ v ; argent : « pas partagé en trois »), 4c967bde v1 (prix inversés), 39bafe0e v2 (trois erreurs
  propres à « ce qu'on ajoute »), a8ec4c14 v3 (« distance ÷ pas arrondi » est juste → « pas recopié »), d962df2c
  (n > 2), b47f2699 (« décalage » = « écart doublé » → « +1 au lieu de l'écart »).

- PR du lot #4126 mergée (2026-12-15).

## Brouillons et rangement (2026-12-15)

- `create-questions --publier` (David) : 17 brouillons créés en prod, ids commités sur la branche de rangement.
- `update-published-questions --lot algebre-erreurs-6 --publier` (David) : 12 modèles modifiés, relus conformes,
  toujours publiés.
- Migration `20261215105336_questions_6e_algebre_rangement_tags.sql` (17 modèles, 6-142 et 6-143 sur leurs nœuds) ;
  test `migrations-rangement-tags` vert.
- `security-auditor` : aucun finding bloquant (même forme que la migration des périmètres, 17 ids seuls touchés, gardes vérifiées sur la prod).
- Question d'accès : David d'accord (personne ne gagne d'accès). PR #4129 mergée ; en prod, seule cette migration est en attente.
- `db:migrate` (David) : migration appliquée ; vérifié en prod : 10 brouillons sous « nombre inconnu » (6-142), 7 sous « suites de motifs » (6-143), un tag chacun.
- Relecture (validation 4) : David « je valide » (2026-12-15), aucune correction. Simulation `publier-lot` : 17 brouillons passent le contrôle.

## Fichier des séries (2026-12-15)

- Publication des 17 modèles (`publier-lot --publier`, David) : 17/17 publiés, statut relu.
- `docs/wip/questions/series-6e-algebre-fichier.py` → `scripts/series/chapitres/6-nombre-cache-schemas-et-motifs.json` :
  19 séries (dont la Préparation), 100 items (98 questions + 2 cartes, comme la composition).
- Simulation contre la prod : 19 séries prêtes, 0 refus ; modèle de chapitre : 0 chapitre lié (séries rattachées au
  modèle, publiées nulle part pour l'instant).
- Essai local (vrai modèle de chapitre présent en local ; chapitre d'essai dans « 6A West Bay », lien, `source_id` de
  sa Préparation ; 17 neufs publiés en local) : 19 enregistrées, rattachées, publiées ; relance : rien d'écrit. Page du
  chapitre côté prof (`--ordi`) : Préparation, deux parties, groupes, bilans en fin de partie, 0 erreur de console.
- `creer-series-chapitre --publier` (David) : 19 séries enregistrées, 19 rattachées au modèle, 0 publication
  (0 chapitre lié). Vérifié en prod : 19 rattachements, aucune série typée sans notion ni partie, 1 Préparation.
