# Chantier `series-3e-vecteurs` — séries « Je vérifie que j'ai compris », Translations et vecteurs (3e)

## Reprendre ici

_Mis à jour le 2026-12-15, séries en prod, #4116 mergée._

- **État** : 17 séries en prod (`scripts/series/chapitres/3-vecteurs.json`, #4116) ; Préparation de 2de « Vecteurs et
  translations (3e) » à ouvrir par C3 et C5 (validé par David), worktree `../ubumaths-wt-series-2de-vecteurs-preparation`,
  branche `feat/series-2de-vecteurs-preparation` (commit local, simulation : + 2 modèles) · **Prochaine action** : après
  `--publier` de David, vérifier en prod, PR, merge ; puis clore (journal de 3e coché, ligne de 2de, archivage)
  · **En attente de David** : `creer-series-chapitre --publier` sur `2-vecteurs.json` du worktree · **Pièges en cours** :
  aucun · **Worktree / branche** : ci-dessus.

---

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« Décrire un glissement : translations et vecteurs »**, `8a50c265-45bf-4a78-830b-c321b00a7e70`,
  grades `3`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 4 points reliés :
  - **3-024** (translation, définition ponctuelle avec parallélogramme) → nœud « Translations » (`34971ab0`, notion,
    Géométrie) ;
  - **3-025** (vecteur, vecteurs égaux, nul, opposé) → nœud « Vecteurs » (`c3205350`, notion, Géométrie) ;
  - **3-026** (somme de deux vecteurs par enchaînement de deux translations), **3-027** (relation de Chasles) →
    « somme et relation de Chasles » (`145027b5`, sous-notion de Vecteurs).
- Sous-notions utiles : « égalité de vecteurs » (`5cc5fd1c`, sous Vecteurs) ; « frises et pavages » (`0e9a8fa4`),
  « translation et vecteur » (`649073f5`).
- Prolongements du BO (hexagone fait de triangles équilatéraux ; fractales de Koch, Sierpinski) : pas des points de
  l'arbre.

## Inventaire (prod, publiés, 2026-12-14)

3e sur les points, **tous à choix** : `ff3bd841` (vecteurs égaux, opposés, nul, 4 var.), `787cc937` (somme de deux
vecteurs, 3), `d157dfb2` (relation de Chasles, 4), `c8306505` (translation et parallélogramme, 4e et 3e, 3). 4e :
`0150ef82` (effet d'une translation, 4), `e7ef2835` (ce que conserve une translation, 5). Préparation (5e) :
`9920615f` (définir le parallélogramme), `95bea43b` (côtés opposés et diagonales), `b23f88b2` (est-ce un
parallélogramme ?), `fc22e0ae` (placer le 4e sommet). Aucun Cours ni Méthode de 3e ; aucun brouillon sur ces nœuds.
Modèles de vecteurs de 2de : niveau suivant, non repris.

Sans erreur prévue sur une case à nombre (`pnpm question:specs --template`, numéros depuis 0) : `e7ef2835` v2, v3 ;
`95bea43b` v1 → complétés dans le lot. Les autres avertissements portent sur des cases à choix (aucune erreur prévue
possible).

Aucun modèle publié n'attend une réponse tapée en vecteur (`\overrightarrow{…}`) ni en lettre de point : les modèles
neufs à case écrite demandent des **coordonnées de points** dans un repère.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-14)

Données : [`questions/series-3e-vecteurs-composition.py`](questions/series-3e-vecteurs-composition.py)
(`--total` : 85 questions dans le bloc, plus 4 cartes ; 6 en Préparation ; 16 séries du bloc).
Page unique : https://claude.ai/artifact/P9dFHRDYGX6L9BDTjFD4Q2 (découpage et composition en tête, puis les 10 modèles
publiés retenus).

| Partie      | Groupe                       | Notion                       | Types                                       |
| ----------- | ---------------------------- | ---------------------------- | ------------------------------------------- |
| Translation | —                            | Translations                 | Cours · Méthodes · Applications · Problèmes |
| Translation | —                            | Translations                 | Bilan (9 q.)                                |
| Vecteurs    | Vecteurs égaux, opposés, nul | égalité de vecteurs          | Cours · Méthodes · Applications             |
| Vecteurs    | Somme de deux vecteurs       | somme et relation de Chasles | Cours · Méthodes · Applications · Problèmes |
| Vecteurs    | Relation de Chasles          | somme et relation de Chasles | Cours · Méthodes · Applications             |
| Vecteurs    | —                            | Vecteurs                     | Bilan (15 q.)                               |

**19 modèles à écrire** (`grades: ['3']`) : 4 cartes (translation, vecteur, somme, Chasles), 4 vrai/faux, 4 Méthodes,
4 Applications (image d'un point dans un repère, placer D tel que AB = CD, deux translations à la suite, compléter
Chasles), 3 Problèmes (pavage, courant, deux déplacements). Préparation : « Parallélogramme » (6 q., 5e).

### Questions posées à David

1. Deux parties (Translation, sans nom de groupe ; Vecteurs, trois groupes), bilans rangés sous « Translations » et
   « Vecteurs » ? Recommandation : oui.
2. « Vecteurs égaux, opposés, nul » sous « égalité de vecteurs » ; somme et Chasles sous « somme et relation de
   Chasles » ? Recommandation : oui.
3. Modèles de 4e `0150ef82`, `e7ef2835` dans la partie 1 : `niveauxAcceptes` = `["4"]` ? Recommandation : oui.
4. Préparation « Parallélogramme » (5e), `niveauxPreparation` = `["5"]` ? Recommandation : oui.
5. Réponses tapées en coordonnées de points (A1, A2, A3, P2), jamais en vecteurs ni en coordonnées de vecteurs (2de) ?
   Recommandation : oui.

### Réponse de David

« oui » (2026-12-14) : les 5 recommandations sont retenues.

## Lot des modèles : phase 0 (proposée le 2026-12-14)

19 modèles neufs, en brouillon, `grades: ['3']`, un point de 3e par modèle, titres vérifiés libres en prod. Cartes =
modèles à part (`courseCard`, non évaluables) ; vrai/faux et Méthodes = choix **simple**, sans construction ni calcul (le
piège de chaque option va dans la correction : une case à choix ne porte pas d'erreur prévue) ; cases à écriture =
nombre (coordonnée, distance, nombre de carreaux), **3 erreurs prévues par case**, avec leur message ; tirages tels
qu'aucune erreur ne coïncide avec la bonne réponse (conditions vérifiées par script sur les tirages). Chaque variation
a un coup de pouce. Figures : bloc `figure` (quadrillage `grille: 1`, repère `axes: oui`, `vecteur`, `polygone`,
segments du pavage), outils existants, aucun outil neuf. Question d'accès : personne ne lit rien de neuf (brouillons,
visibles des seuls admin et prof). Rangement = nœud du point : 3-024 → « Translations » (P1 → « frises et pavages »,
sous Translations) ; 3-025 → « égalité de vecteurs » ; 3-026, 3-027 → « somme et relation de Chasles ».

**A. Translation** (3-024)

1. C1 « Cours : la translation et le parallélogramme », carte : la translation qui transforme A en B transforme M en
   M' tel que ABM'M est un parallélogramme (aplati si M est sur (AB)) ; chaque point glisse dans la même direction, le
   même sens, de la même longueur que de A à B ; elle conserve longueurs, angles, aires, parallélisme. Figure : A, B, M,
   M' et le parallélogramme.
2. C2 « Cours : translation, vrai ou faux », 4 var. : M' image de M ⇒ ABM'M parallélogramme (vrai) ; ⇒ ABMM'
   parallélogramme (faux : ordre des sommets) ; la translation qui transforme A en B transforme B en A (faux : c'est la
   translation qui transforme B en A) ; deux points et leurs images : même distance (vrai).
3. M1 « Méthode : translation, quelle démarche ? », choix simple, 3 var. : au quadrillage, placer l'image de M → appliquer
   à M le déplacement de A vers B compté en carreaux (pièges : de B vers A ; symétrique de M par rapport à B ; placer M'
   sur (AB)) ; sans quadrillage → construire M' tel que ABM'M soit un parallélogramme (pièges : ABMM' ; M' milieu de
   [MB] ; M' sur la droite (AB)) ; démontrer que ABDC est un parallélogramme → montrer que D est l'image de C par la
   translation qui transforme A en B (pièges : AB = CD seulement ; (AB) // (CD) seulement ; ABC rectangle).
4. A1 « Image d'un point par une translation dans un repère », deux cases (abscisse, ordonnée de M'), 2 var. (repère
   `axes: oui`, A, B, M lus aux nœuds ; v0 coordonnées de 0 à 8, v1 de −6 à 6). Erreurs, chaque case : x_M − (x_B − x_A)
   (« le déplacement est pris de B vers A ») ; x_M + x_B (« on ajoute les coordonnées de B au lieu du déplacement de A vers
   B ») ; x_B − x_A (« c'est le déplacement, pas le point d'arrivée »). Idem en y.
5. P1 « Problème : translations dans un pavage », choix simple (pièces numérotées), 2 var. : pavage de triangles
   équilatéraux (six forment un hexagone, dit en correction) : image du triangle k par la translation qui transforme A en
   B (pièges : le triangle retourné voisin, le déplacement inversé) ; pavage de parallélogrammes : image du motif k
   (pièges : déplacement inversé, une case de trop). Rangé sous « frises et pavages ».
6. P2 « Problème : un courant qui déplace les bateaux », deux cases (coordonnées d'arrivée), 2 var. : carte quadrillée
   repérée ; « un courant déplace tous les bateaux de la même façon : le bateau parti de A arrive en B ; où arrive le
   bateau parti de M ? » ; v1 : un tapis roulant d'aéroport sur un plan, valise partie de M. Erreurs : x_M − (x_B − x_A)
   (déplacement inversé) ; x_B (« le bateau ne rejoint pas B : il fait le même déplacement ») ; x_M + x_B.

**B. Vecteurs égaux, opposés, nul** (3-025)

7. C3 « Cours : vecteur, vecteurs égaux et opposés », carte : la translation qui transforme A en B est la translation de
   vecteur AB ; direction, sens, longueur ; AB = CD ⇔ ABDC parallélogramme (ordre des sommets) ; vecteur nul AA = 0 ;
   opposé de AB : BA. Figure : parallélogramme ABDC et les deux flèches.
8. C4 « Cours : vecteurs égaux et opposés, vrai ou faux », 5 var. : AB = BA (faux) ; ABDC parallélogramme ⇒ AB = CD
   (vrai) ; AB = CD ⇒ ABCD parallélogramme (faux : c'est ABDC) ; AB = CD (vecteurs) ⇒ AB = CD (longueurs) (vrai) ;
   l'opposé de AB est BA (vrai).
9. M2 « Méthode : démontrer avec des vecteurs égaux », choix simple, 2 var. : démontrer AB = DC (vecteurs) → montrer que
   ABCD est un parallélogramme (pièges : AB = DC en longueurs ; (AB) // (DC) ; ABDC parallélogramme) ; démontrer que I est
   le milieu de [AB] → AI = IB (pièges : AI = BI ; AI + IB = AB ; IA = IB en longueurs seulement).
10. A2 « Placer un point défini par une égalité de vecteurs », deux cases (coordonnées de D), 2 var. (repère, A, B, C aux
    nœuds) : D tel que AB = CD (D = C + B − A) ; D tel que AB = DC (D = C − B + A). Erreurs v0 : x_C − (x_B − x_A)
    (« l'ordre des lettres : AB = CD, D est l'extrémité ») ; x_C + x_B ; x_B − x_A. Erreurs v1 : x_C + (x_B − x_A)
    (« AB = DC : D est l'origine ») ; x_C + x_B ; x_A − x_B.

**C. Somme de deux vecteurs** (3-026)

11. C5 « Cours : somme de deux vecteurs et translations », carte : la translation de vecteur u puis celle de vecteur v =
    la translation de vecteur u + v ; v placé au bout de u ; même origine : diagonale du parallélogramme ; la longueur de
    u + v n'est pas la somme des longueurs. Figure : u, v bout à bout et u + v.
12. C6 « Cours : somme de deux vecteurs et translations, vrai ou faux », 3 var. : deux translations à la suite = une seule
    translation (vrai) ; longueur de u + v = somme des longueurs (faux) ; u + v = v + u (vrai).
13. M3 « Méthode : construire la somme de deux vecteurs », choix simple, 2 var. : construire u + v → placer l'origine de v
    à l'extrémité de u (pièges : ajouter les longueurs sur une droite ; relier les extrémités de u et v tracés du même
    point ; prendre le milieu) ; même origine A → parallélogramme sur u et v, u + v = diagonale issue de A (pièges :
    l'autre diagonale ; un côté ; le milieu de la diagonale).
14. A3 « Image d'un point par deux translations à la suite », deux cases (coordonnées), 2 var. (repère ; u et v dessinés
    à part sur le quadrillage, M aux nœuds ; v0 déplacements vers la droite et le haut, v1 dont un vers la gauche ou le
    bas). Erreurs, chaque case : x_M + u_x (« v est oublié ») ; x_M + u_x − v_x (« v est retranché ») ; x_M + v_x.
15. P3 « Problème : deux déplacements à la suite », une case, 2 var. : un bateau fait a km vers l'est puis b km vers le
    nord, distance au port (triplets 3-4-5, 6-8-10, 5-12-13, 8-15-17, 9-12-15) ; erreurs : a + b (« les longueurs ne
    s'ajoutent pas : Pythagore »), b − a, a² + b² (racine oubliée). Un robot sur un quadrillage fait a carreaux vers la
    droite et b vers le haut, puis c vers la droite et d vers le haut (c, d parfois négatifs, dits « vers la gauche »,
    « vers le bas ») ; « de combien de carreaux vers la droite est le déplacement unique ? » (a + c > 0) ; erreurs : a − c,
    a, c.

**D. Relation de Chasles** (3-027)

16. C7 « Cours : la relation de Chasles », carte : AB + BC = AC ; l'extrémité du premier est l'origine du second ;
    AB + BA = 0 ; changer l'ordre : BC + AB = AC ; passer par un point : AC = AM + MC.
17. C8 « Cours : relation de Chasles, vrai ou faux », 4 var. : AB + BC = AC (vrai) ; AB + AC = BC (faux) ; AB + BA = 0
    (vrai) ; AB + BC = AC donc les longueurs vérifient AB + BC = AC (faux, sauf si B est sur [AC]).
18. M4 « Méthode : relation de Chasles, quelle écriture ? », choix simple, 2 var. : simplifier BC + AB → changer l'ordre :
    AB + BC (pièges : on ne peut pas ; écrire BA + BC ; AB + CB) ; écrire AC en passant par M → AM + MC (pièges :
    AM + CM ; MA + MC ; AC + CM).
19. A4 « Compléter une relation de Chasles », choix simple de la lettre, 3 var., lettres tirées : AM + M… = AC ;
    …B + BC = AC ; AB + BC + C… = AD (pièges : la lettre déjà écrite, l'origine au lieu de l'extrémité).

**E. Modèles publiés à compléter** (erreurs prévues seulement, `export-question-templates.ts` puis
`update-published-questions.ts` lancé par David ; numéros depuis 0) :

- `e7ef2835` v2 (angle conservé) : 180 − α (« le supplémentaire : la translation conserve l'angle lui-même »), 90 − α
  (α < 90), 90 ; v3 (aire conservée) : 2 × aire (« la translation ne double pas l'aire »), aire / 2, aire + AD si la
  figure la donne, sinon deux erreurs seulement (raison au journal).
- `95bea43b` v1 (AO = AC / 2, Préparation) : AC (« les diagonales se coupent en leur milieu »), BD / 2 (« l'autre
  diagonale »), BD.

Ensuite : simulation `create-questions`, `question:specs` (fichier par fichier, codes de sortie lus), essai en base
locale, aperçu (`pnpm voir --petit`), brouillons créés en prod par David, migration de rangement (nœud + tag), relecture
dans `/dev/modeles`, publication par David ; puis le fichier des séries.

« oui » (2026-12-14) : phase 0 validée.

## Journal

- 2026-12-15 : lot écrit (`docs/wip/questions/series-3e-vecteurs.py`, `scripts/questions/3-series-vecteurs/`) ;
  simulation 19 prêts, `question:specs` vert fichier par fichier sans avertissement, `sonde-figures` 0 problème ;
  essai en base locale, aperçus vus sur petit téléphone (A1, A3, A4, P1 dans ses deux variations, carte C5).
  Corrigé à l'écran : A3 (fenêtre réduite à 15 × 12, M loin de l'axe), P1 (étiquette de A coupée en bas).
  Publiés complétés (`series-3e-vecteurs-publies.py`, lot `vecteurs-erreurs-3`) : e7ef2835 v1 à v3, deux erreurs
  chacune ; 95bea43b v1, deux erreurs (« BD » vaut AO pour m = 5, p = 2). Écart : e7ef2835 v1 (longueur DE)
  ajoutée, l'avertissement de `question:specs` numérote les variations depuis 1. Écart : P3 v1 à deux cases.
  PR #4102.
- Piège vu : l'aperçu admin (`pnpm voir`) a montré 10 fois sur 10 la même variation de P1, alors que le générateur
  tire 500/500 sur 1 000 graines ; pour voir une variation, créer en local une copie d'essai à une seule variation.
- 2026-12-15 : #4102 mergée (un conflit avec `main` sur la liste des lots, résolu en gardant les deux). Worktree de
  rangement ouvert ; écritures en prod demandées à David.
- 2026-12-15 : David crée les 19 brouillons en prod. Migration de rangement générée, test rouge sans elle (5 échecs),
  vert avec ; `security-auditor` sans finding ; #4105 mergée ; `db:migrate` et mise à jour des publiés demandés.
- 2026-12-15 : `db:migrate` de David : « up to date », la migration était déjà appliquée (par le `db:migrate` d'une
  autre session) ; rangement vérifié en prod (19 nœuds, 19 tags).
- 2026-12-15 : David lance `update-published-questions --lot vecteurs-erreurs-3 --publier` : 2 modifiés, relus
  conformes ; vérifié en prod (e7ef2835 : 3 cases avec erreurs prévues, 95bea43b : 1). Relecture demandée.
- 2026-12-15 : « je valide » : relecture des 19 brouillons validée. `publier-lot` simulé : 19 passent le contrôle ;
  `garde-niveaux-tags` : aucun niveau manquant. Publication demandée à David.
- 2026-12-15 : David publie les 19 modèles (19/19, statut relu). Fichier des séries généré depuis la composition
  (cartes en tête des séries de Cours) ; simulation prod : 17 prêtes. Essai local (copie aux ids locaux, chapitre
  d'essai dans une classe de 3e lié au vrai modèle) : 17 enregistrées, rattachées, publiées ; relance sans écriture ;
  page du prof vue (`--ordi`) : Préparation dans sa section, deux parties, groupes, bilans en fin de partie, tableau
  du prof, 0 erreur de console. `--publier` demandé à David.
- 2026-12-15 : écrit en prod par David : 17 séries enregistrées, 17 rattachées (0 chapitre lié) ; vérifié en prod (aucune
  sans notion ni partie) ; #4116 mergée. Préparation de 2de « Vecteurs et translations (3e) » : ouverte par C3
  (`435230fc`) et C5 (`5acd7521`), « oui » de David ; simulation : + 2 modèles ; écriture demandée.
