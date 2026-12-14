# Chantier `series-6e-symetrie` — séries « Je vérifie que j'ai compris », médiatrice et symétrie axiale (6e)

## Reprendre ici

_Mis à jour le 2026-12-14, chantier clos._

- **État** : clos. 20 modèles neufs publiés, erreurs prévues ajoutées à eadf2049, 18 séries en prod (17 typées + 1
  Préparation), rattachées au modèle « Construire en miroir : médiatrice et symétrie axiale » · **Prochaine action** :
  aucune ; chapitre suivant `/series-chapitre 6` · **En attente de David** : rien · **Pièges en cours** : 0 chapitre de
  classe lié (séries publiées nulle part tant qu'une classe n'est pas liée) · **Worktree / branche** : aucun après le
  merge.

---

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« Construire en miroir : médiatrice et symétrie axiale »**,
  `83723d23-7e58-4882-905b-e78916866a9a`, grades `6`, `draft`. Chapitres de classe liés : **0**. Aucune série
  rattachée. Six sections, dont « Préparation ». Nom court du niveau : « 6e ».
- 5 points reliés : 6-165 (définition de la médiatrice), 6-166 (propriété caractéristique), 6-167 (problèmes avec la
  médiatrice), 6-179 (définition du symétrique d'un point), 6-180 (propriétés de la symétrie axiale, constructions).
- Arbre : 6-165 à 6-167 → « Géométrie › Figures planes › médiatrice et bissectrice » (`4f60ebf4`) ; 6-179, 6-180 →
  « Géométrie › Symétrie axiale » (`4ca0318e`). Nœud commun « Géométrie », trop large : deux parties, chacune avec un
  bilan dont la notion est le nœud de sa partie.
- BO (`cycle-3/6-espace.md`, « Médiatrice d'un segment », « Symétrie axiale ») : ni démonstration, ni
  approfondissement, ni algorithme. Supports variés : quadrillé, pointé, uni. Les médiatrices concourantes et le
  cercle circonscrit sont au ch. 12 (triangles).

## Inventaire (prod, publiés, 2026-12-14)

12 modèles de 6e publiés sur les 5 points, lus variation par variation (export dans le scratchpad) ; aucun brouillon.
**Aucun Cours** (sauf des « À savoir » à choix : 15f9d78b v2, 9e90342c v4, 9e83ea34 v1, e9b966de v4), **aucune
Méthode**.

| Point | Modèles publiés (id8)                                                                                                          |
| ----- | ------------------------------------------------------------------------------------------------------------------------------ |
| 6-165 | 15f9d78b (2 var., définition), c52b5ea3 (3, tracer sur quadrillage)                                                            |
| 6-166 | ed444b1d (2, construire), 9e90342c (7, propriété caractéristique)                                                              |
| 6-167 | eadf2049 (3, calculer), 1b2ed3a5 (3, problèmes)                                                                                |
| 6-179 | 9e83ea34 (2, symétrique d'un point)                                                                                            |
| 6-180 | 62f506d2 (6, placer des symétriques), 59694d66 (5, construire), 5110b71f (2), 44b44f53 (4, pavage), e9b966de (4), e781301f (3) |

Préparation, de CM1-CM2 : 54c0f87f (perpendiculaires ?), 66b4d4ed (tracer une perpendiculaire), f521ccf8 (axes des
figures usuelles), 74e6d19d (compléter une figure symétrique), 0cb5aa4f (symétrique, axe sur une diagonale).
Écartés : modèles de CE2 (b307a9f9, 79e8e279, 49b8dc0b), 452b9a91 (doublé par 0cb5aa4f), 13908afe (2de, ch. 12).

**Erreurs prévues** (`question:specs --file` sur l'export, variations depuis 1) : retenus sans erreur prévue :
eadf2049 v1, v2, v3 (périmètres) et 9e90342c v1 (MB = MA, réponse recopiée). Hors composition : b307a9f9 v1,
f521ccf8 v1. Les autres cases sont à choix, à tracer ou à relier.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-14)

Données : [`questions/series-6e-symetrie-composition.py`](../../wip/questions/series-6e-symetrie-composition.py) (séries,
modèles × quantité, variations retenues, à écrire, notes, écartés ; `python3` le fichier donne les comptes). Page à
cocher par série : https://claude.ai/artifact/YA9WU3szzm9UWBPDFfNCgy (capacité `db`).

| Partie                        | Groupes · types                                                                                                                    | Séries | À écrire |
| ----------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. La médiatrice d'un segment | Définition et construction de la médiatrice C M A · Propriété de la médiatrice C M A · Problèmes avec la médiatrice P · Bilan (18) | 8      | 11       |
| 2. La symétrie axiale         | Symétrique d'un point C M A · Construire le symétrique d'une figure M A · Propriétés de la symétrie axiale C M A · Bilan (16)      | 9      | 9        |
| Préparation                   | La symétrie axiale au CM1 et au CM2 : 54c0f87f v1 · 66b4d4ed v1 · f521ccf8 v3, v4 · 74e6d19d v1 · 0cb5aa4f v1                      | 1      | 0        |

18 séries, **104 questions** (64 dans les groupes, 18 + 16 dans les bilans, 6 en Préparation). **20 modèles à écrire**
(`grades: ['6']`) : 4 cartes (médiatrice, propriété de la médiatrice, symétrique d'un point, ce que conserve la
symétrie), 4 vrai/faux, 11 Méthodes (reconnaître la médiatrice, la construire au compas, à la règle et l'équerre,
pourquoi le compas marche, savoir si un point est sur la médiatrice, trouver MB, construire un symétrique à
l'équerre, compter sur quadrillage, symétrique d'un triangle, d'un cercle, longueur ou angle conservé), 1 Problème
(trésor : médiatrice et cercle). Notion des séries : le nœud de leur groupe, rangement tel quel dans l'arbre.
« Construire le symétrique d'une figure · Applications » fait 10 questions : les 5 constructions de 59694d66 vont du
quadrillage au papier uni, comme le BO le demande.

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Préparation « La symétrie axiale au CM1 et au CM2 », `niveauxPreparation: ["CM1", "CM2"]` ? Recommandation : oui.
3. Erreurs prévues des 3 cases de eadf2049 dans ce chantier (phase 0 à part) ; 9e90342c v1 gardé sans erreur
   (réponse recopiée, aucune erreur d'élève réelle) ? Recommandation : oui.

### Réponse de David (2026-12-14)

« je valide » : composition validée ; **2. oui** (Préparation « La symétrie axiale au CM1 et au CM2 »,
`niveauxPreparation: ["CM1", "CM2"]`) ; **3. oui** (erreurs prévues de eadf2049 dans ce chantier, phase 0 à part ;
9e90342c v1 gardé sans erreur prévue, raison ci-dessus).

## Lot des modèles : phase 0 (proposée le 2026-12-14)

20 modèles neufs, en brouillon, `grades: ['6']`, un point de 6e par modèle, rangés sous le nœud de leur groupe
(« médiatrice et bissectrice » pour la partie 1, « Symétrie axiale » pour la partie 2). Formes : **Cours** = 4 cartes
(`courseCard`, chacune un modèle à part, non évaluable) et 4 vrai/faux ; **Méthodes** = choix **simple** de la
démarche, sans calcul, ou étapes à ranger ; **Problème** = choix simple sur une figure. Chaque variation a un coup de
pouce et une correction. Aucune case à saisie : pas d'erreur prévue à écrire (une case à choix n'en prend pas) ; le
piège de chaque mauvaise option est expliqué dans la correction. Titres préfixés « Cours : », « Méthode : »,
« Problème : », tous libres en prod (vérifié le 2026-12-14). Question d'accès : personne ne lit rien de neuf
(brouillons, visibles des seuls admin et prof).

**A. Définition et construction de la médiatrice · Cours** (nœud « médiatrice et bissectrice »)

1. C1 Carte « Cours : la médiatrice d'un segment » : la droite perpendiculaire au segment qui passe par son milieu ;
   codage (angle droit, deux longueurs égales) ; c'est un axe de symétrie du segment ; figure — 6-165.
2. C2 « Cours : vrai ou faux sur la médiatrice d'un segment », 3 var. : « la médiatrice de [AB] passe par le milieu de
   [AB] » (vrai, lettres tirées) ; « toute droite perpendiculaire à [AB] est sa médiatrice » (faux) ; « la médiatrice
   d'un segment est un segment » (faux : une droite) — 6-165. ×2

**B. Définition et construction de la médiatrice · Méthodes**

1. M1 « Méthode : ce qu'il faut vérifier pour reconnaître la médiatrice » : choix simple, qu'elle est perpendiculaire à
   [AB] **et** qu'elle passe par son milieu (pièges : seulement perpendiculaire ; seulement par le milieu ; qu'elle
   coupe [AB]) — 6-165. ×1
2. M2 « Méthode : les étapes pour construire la médiatrice au compas » : 3 étapes à ranger (un arc de centre A,
   écartement plus grand que la moitié de AB ; un arc de centre B, même écartement, qui coupe le premier en deux
   points ; tracer la droite qui passe par ces deux points) — 6-166. ×1
3. M3 « Méthode : les étapes pour construire la médiatrice à la règle et à l'équerre » : 3 étapes à ranger (mesurer
   AB ; placer le milieu I de [AB] ; tracer la perpendiculaire à [AB] qui passe par I) — 6-165. ×1
4. M4 « Méthode : pourquoi le compas donne la médiatrice » : choix simple, chacun des deux points est à la même
   distance de A et de B (pièges : ils sont sur le segment ; ils sont au milieu de [AB] ; les arcs sont perpendiculaires
   à [AB]) — 6-166. ×1

**C. Propriété de la médiatrice · Cours**

1. C3 Carte « Cours : la propriété de la médiatrice » : sur la médiatrice de [AB] ⇒ à la même distance de A et de B ;
   à la même distance de A et de B ⇒ sur la médiatrice ; figure (M sur la médiatrice, MA = MB codé) — 6-166.
2. C4 « Cours : vrai ou faux sur la propriété de la médiatrice », 3 var. : « si MA = MB, alors M est le milieu de
   [AB] » (faux) ; « tout point de la médiatrice de [AB] est à la même distance de A et de B » (vrai) ; « un point
   plus près de A que de B peut être sur la médiatrice de [AB] » (faux) — 6-166. ×2

**D. Propriété de la médiatrice · Méthodes**

1. M5 « Méthode : savoir si un point est sur la médiatrice » : sans la tracer, comparer MA et MB (pièges : vérifier que
   (AM) est perpendiculaire à (AB) ; regarder si M est au-dessus du milieu ; mesurer AB) — 6-166. ×1
2. M6 « Méthode : trouver une distance avec la médiatrice » : M sur la médiatrice de [AB], MA connu (tiré) ; MB = MA
   (pièges : le mesurer sur la figure ; MB = AB − MA ; MB = MA ÷ 2) — 6-166. ×1

**E. Problèmes avec la médiatrice · Problèmes**

1. P1 « Problème : le trésor, la médiatrice et le cercle » : le trésor est à la même distance des arbres A et B, et à
   r cm du puits P (r tiré) ; figure (A, B, P, sans la médiatrice) ; choix simple : aux points communs à la médiatrice
   de [AB] et au cercle de centre P de rayon r (pièges : au milieu de [AB] ; sur le cercle de centre A de rayon r ; en
   un seul point de la droite (AB)) — 6-167. ×1

**F. Symétrique d'un point · Cours** (nœud « Symétrie axiale »)

1. C5 Carte « Cours : le symétrique d'un point par rapport à une droite » : A' tel que d est la médiatrice de [AA'] ;
   si A est sur d, son symétrique est A lui-même ; figure codée — 6-179.
2. C6 « Cours : vrai ou faux sur le symétrique d'un point », 3 var. : « si A est sur d, son symétrique par rapport à d
   est A » (vrai) ; « A et son symétrique sont à la même distance de d » (vrai) ; « la droite (AA') est parallèle à
   d » (faux : perpendiculaire) — 6-179. ×2

**G. Symétrique d'un point · Méthodes**

1. M7 « Méthode : les étapes pour construire le symétrique d'un point » : 3 étapes à ranger (tracer la perpendiculaire
   à d qui passe par A, elle coupe d en H ; mesurer AH ; placer A' sur cette perpendiculaire, de l'autre côté de d,
   avec HA' = AH) — 6-179. ×1
2. M8 « Méthode : placer un symétrique sur quadrillage » : choix simple, 2 var. (axe vertical ; axe sur une diagonale
   des carreaux), figure ; A à n carreaux de d (n tiré) : à n carreaux de l'autre côté, en suivant la perpendiculaire
   à d (pièges : 2n carreaux ; n carreaux mais sur une autre ligne ; n carreaux vers le haut) — 6-179. ×1

**H. Construire le symétrique d'une figure · Méthodes**

1. M9 « Méthode : construire le symétrique d'un triangle » : construire les symétriques des trois sommets, puis tracer
   le triangle (pièges : recopier le triangle de l'autre côté de d sans le retourner ; le symétrique d'un seul sommet
   et reporter les longueurs ; le retourner à l'œil) — 6-180. ×1
2. M10 « Méthode : construire le symétrique d'un cercle » : construire le symétrique O' du centre, puis le cercle de
   centre O' de même rayon (pièges : les symétriques de trois points pris au hasard ; rayon double ; le même cercle)
   — 6-180. ×1

**I. Propriétés de la symétrie axiale · Cours**

1. C7 Carte « Cours : ce que conserve la symétrie axiale » : longueurs, angles, alignement, périmètres et aires ; le
   symétrique d'une droite est une droite, d'un segment un segment de même longueur, d'un cercle un cercle de même
   rayon ; la figure est retournée ; figure — 6-180.
2. C8 « Cours : vrai ou faux sur la symétrie axiale », 3 var. : « le symétrique d'un segment de ℓ cm mesure ℓ cm »
   (vrai, ℓ tiré) ; « la symétrie axiale change la mesure des angles » (faux) ; « le symétrique d'un cercle de rayon
   r cm est un cercle de rayon r cm » (vrai, r tiré) — 6-180. ×2

**J. Propriétés de la symétrie axiale · Méthodes**

1. M11 « Méthode : une longueur ou un angle par symétrie », 2 var. (longueur A'B' d'après AB ; angle
   $\widehat{A'B'C'}$ d'après $\widehat{ABC}$), mesure tirée : c'est la même mesure, la symétrie la conserve (pièges :
   la mesurer sur la figure ; le double ; on ne peut pas sans connaître d) — 6-180. ×1

Bilans : chaque neuf évaluable (cartes exclues) y entre une fois : partie 1 → C2, M1, M2, M3, M4, C4, M5, M6, P1 ;
partie 2 → C6, M7, M8, M9, M10, C8, M11.

## Erreurs prévues des modèles publiés : phase 0 (proposée le 2026-12-14)

1 modèle repris, **3 cases** sans erreur prévue (variations depuis 1 ; a, c, n en millimètres, réponses en cm). Chaque
erreur a son message au tutoiement et sa spec `incorrect` ; aucune ne coïncide avec la bonne réponse (a, c, n > 0).
Ensuite : export, `update-published-questions.ts` en simulation, lancé par David.

- **eadf2049 v1** (périmètre de MAB = 2a + c) : a + c (MB oublié : MB = MA) ; 2a (AB oublié) ; 2(a + c) (périmètre
  d'un quadrilatère, AB compté deux fois).
- **eadf2049 v2** (MA d'après le périmètre P = 2a + c) : P − c = 2a (÷ 2 oublié : MA + MB) ; P ÷ 2 (AB pas retiré) ;
  (P + c) ÷ 2 (AB ajouté au lieu d'être retiré).
- **eadf2049 v3** (périmètre de AMBN = 2a + 2n) : a + n (MB et NA oubliés) ; 2a + n (NA = NB oublié) ; a + 2n
  (MB = MA oublié).
- **9e90342c v1** : gardé sans erreur prévue (MB = MA, réponse recopiée de la figure ; aucune erreur d'élève réelle).

### Question posée à David

Les deux phases 0 (20 modèles neufs ; erreurs prévues de 3 cases) : oui ? Recommandation : oui.

### Réponse de David (2026-12-14)

« oui » : les deux phases 0 validées telles quelles (20 modèles neufs ; erreurs prévues de 3 cases).

## Lot des modèles : écriture (2026-12-14)

- Worktree `../ubumaths-wt-series-6e-symetrie`, branche `feat/series-6e-symetrie`. Générateur
  `docs/wip/questions/series-6e-symetrie.py` → `scripts/questions/6e-series-symetrie/` : **20** modèles,
  `grades: ['6']`, brouillons, rangés sous « médiatrice et bissectrice » et « Symétrie axiale ».
- Vérifié : `question:specs` 20/20 importables, specs vertes, sans avertissement ; simulation contre la prod : 20 à
  créer, 0 déjà en base ; créés en base locale (copie dans le scratchpad) ; aperçu admin (`pnpm voir --compte admin
--chrome --port 5177`) de C1, C3, C5, C7 (figures), P1, M8 : 0 erreur de console.
- Ordre affiché des étapes (`ranger-attendus.ts`) : M2, M3, M7 `['2', '0', '1']`.
- Corrigé en route : 10 mises en couleur hors des `$` (refusées par `question:specs`) ; aide `PM()` du générateur.

## Erreurs prévues des modèles publiés : écriture (2026-12-14)

- Générateur `docs/wip/questions/series-6e-symetrie-erreurs.py`, instantané `scripts/questions/6e-series-symetrie-publies/`
  → `scripts/questions/6e-series-symetrie-erreurs/` (1 modèle, 3 cases, **9** erreurs prévues), lot
  `symetrie-erreurs-6`. Même PR que le lot.
- Vérifié : `question:specs` 18/18 vertes, plus aucun « aucune erreur prévue » ; message cassé exprès → spec rouge ;
  simulation : 1 cible, seuls `variations` et `testSpecs` changent, 9 specs neuves rouges sur la prod.

## Écritures en prod et rangement (2026-12-14)

- `create-questions --publier` lancé par David : 20 brouillons (2f8cec2b, 672ea377, cd7ce400, cfe8b716, d5e7c9f6,
  4855cf55, ec5f54a1, 43af3427, 2d4b2b5a, f8d03d51, a12524c2, 593eb878, 00d5044f, 157acf82, 14cadd8e, 19fb5c7b,
  978b0ffe, cbe9702a, 48dea61e, d0a3c5af), ids écrits et commités ; vérifié en prod : 20 brouillons `grades {6}`,
  sans nœud ni point.
- `migration-rangement.ts` → `20261214212738_questions_6e_series_symetrie_rangement_tags.sql` + fixture ; test
  `migrations-rangement-tags` vert avec (703), **rouge sans** (5 échecs ; fichier écarté puis remis par git).
- `security-auditor` : aucun finding (diff au gabarit de la migration des pourcentages vide hors données ; 20 ids,
  seules écritures : nœud et tags ; question d'accès : personne ne gagne ni ne perd de lecture).
- Fichier des séries (générateur `series-6e-symetrie-fichier.py`) : `scripts/series/chapitres/6-mediatrice-et-symetrie-axiale.json`,
  18 séries, **108 éléments** (les 104 questions de la composition + les 4 cartes, que le compte de la composition
  oubliait) ; simulation contre la prod : 18 à créer, 36 refus, tous « pas publié » (les 20 neufs, 16 de plus dans les
  bilans).

## Relecture et fichier des séries (2026-12-14)

- Relecture des 20 brouillons dans `/dev/modeles` : validée par David (« je valide ») ; `publier-lot` simulé : 20
  passent.
- Essai local sur une copie (scratchpad) : le vrai modèle de chapitre existe en local (même id) ; chapitre d'essai
  `6a96e000-…-e2` dans la classe de 6e locale, lien posé, puis `source_id` de sa « Préparation » = celle du modèle ;
  les 20 neufs (brouillons locaux) publiés en local. 18 séries enregistrées, rattachées, publiées ; relance : rien
  d'écrit. Page prof (`pnpm voir --ordi --compte prof`) : Préparation dans sa section, 2 parties, groupes et types,
  bilan en fin de partie, tableau du prof, 0 erreur de console.

## Écritures en prod (2026-12-14)

- `publier-lot --publier` lancé par David : 20/20 publiés (statut relu en base).
- `creer-series-chapitre --publier` lancé par David : 18 enregistrées, 18 rattachées, 0 publication (aucun chapitre
  lié). Vérifié en prod : 18 séries, 18 rattachements, 17 typées toutes avec notion et partie, la Préparation seule
  sans type (voulu). Ids commités.
- Journal d'année (`sixieme-progress.md`) : ch. 9 coché (18 séries), ligne « Préparations à revoir » remplie.
- Préparations des autres années : aucune ligne « à revoir » des niveaux suivants ne parle de médiatrice ni de
  symétrie axiale (journaux `troisieme`, `seconde` relus par grep).

## Journal

- 2026-12-14 : chapitre retrouvé, 5 points, 12 modèles de 6e et 8 de CE2-CM2 exportés et lus ; composition et page
  publiées.
- 2026-12-14 : composition validée par David ; phases 0 du lot et des erreurs prévues proposées.
- 2026-12-14 : phases 0 validées ; lot écrit (20 modèles) et erreurs prévues (9), specs vertes, essai local.
- 2026-12-14 : brouillons créés en prod ; migration de rangement, test, revue ; fichier des séries simulé ; PR ouverte.
- 2026-12-14 : PR #4090 mergée ; seule notre migration en attente en prod.
- 2026-12-14 : erreurs prévues de eadf2049 publiées ; `db:migrate` ; 20 brouillons rangés ; publication simulée.
- 2026-12-14 : relecture validée ; essai local du fichier des séries réussi.
- 2026-12-14 : modèles publiés, séries écrites en prod ; chantier clos, journal archivé.
