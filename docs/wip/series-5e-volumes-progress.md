# Chantier `series-5e-volumes` — séries « Je vérifie que j'ai compris », Volumes (5e)

## Reprendre ici

_Mis à jour le 2026-12-22 : 29 brouillons créés en prod, PR du lot et du rangement ouverte._

- **État** : 29 brouillons en prod (ids dans les fichiers) ; une seule PR (lot, erreurs, ids, migration de rangement)
  · **Prochaine action** : une fois mergée, `db:migrate` par David, vérifier le rangement en prod, relecture
  (`/dev/modeles?noeud=5&statut=draft`), publication, puis fichier des séries (worktree `series-5e-volumes-fichier`) ·
  **En attente de David** : `update-published-questions --lot volumes-erreurs-5 --publier` (depuis le dépôt principal
  une fois la PR mergée), puis `db:migrate` · **Pièges** : `pr:merger` retire le worktree · **Worktree** :
  `../ubumaths-wt-series-5e-volumes` jusqu'au merge.

---

Skill `series-chapitre`, niveau `5`, chapitre 15 (le dernier) du [journal d'année](cinquieme-progress.md).

## Chapitre (prod, lecture seule, 2026-12-22)

- Modèle de chapitre **« Mesurer ce que contient un solide : les volumes »**, `e8148409-22ca-42ed-abc4-bc6bf2a772bf`,
  grades `5`, `draft`. Chapitres de classe liés : **0**. Aucune série rattachée. Section « Préparation » :
  `fc991f47-713e-464a-a096-58bb87effb6c`.
- 9 points reliés, aucun nœud archivé :
  - « perspective cavalière » (`5becbd79`, sous Solides) : **5-144**, **5-048** ;
  - « patrons » (`20e4f657`, sous Solides) : **5-049** ;
  - « cube et pavé » (`c89807d4`, sous Volumes) : **5-050** ;
  - « conversions » (`84d96a67`, sous Volumes) : **5-051**, **5-129** ;
  - « prisme et cylindre » (`9cad2e9a`, sous Volumes) : **5-108**, **5-053** ;
  - « disque » (`940cf7df`, sous **Aires**) : **5-052**.
- Nœuds communs : Solides `e567352e`, Volumes `773d6f5c`.
- BO (`cycle-4/5-espace.md`) : ni démonstration ni algorithme dans cette rubrique.

## Inventaire (prod, publiés, 2026-12-22)

| Groupe                | 5e (publiés)                                                                                  | Sans erreur prévue        |
| --------------------- | --------------------------------------------------------------------------------------------- | ------------------------- |
| Perspective cavalière | e2419609 (5-144, 2 var.), 9cc1336b (5-048, 3 var.)                                            | choix : sans objet        |
| Patron d'un solide    | b4c9a2a1 (5-049, 3 var.)                                                                      | choix : sans objet        |
| Volume d'un pavé      | 0761124d (5-050, 4 var.)                                                                      | v0, v2                    |
| Conversions           | b79d4cb7 (5-051, 5 var.), 355bd41a (5-129, 8 var.)                                            | toutes                    |
| Volume d'un prisme    | 9dea9199 (5-108, 3 var.)                                                                      | v0, v1                    |
| Aire d'un disque      | 8db109a5 (2 var.), 28d7ad74 (4 var.) (5-052)                                                  | 8db109a5 ; 28d7ad74 v0 v1 |
| Volume d'un cylindre  | 47971d3d (3 var.), 55b26d32 (1 var.) (5-053)                                                  | 55b26d32                  |
| Préparation           | b80d1619, 0a155341, 2bbf37c8, 650dcfc6, 1cc0d48a, 8cf3a394, cfb4c692, e297293d (CM1, CM2, 6e) | —                         |

**Aucun Cours, aucune Méthode, aucun Problème de 5e** sur ces points.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-22)

Données : [`questions/series-5e-volumes-composition.py`](questions/series-5e-volumes-composition.py) (totaux par
script : **29 séries typées + 1 de Préparation, 114 questions + 9 cartes** dans le bloc, Préparation 8 items, **29
modèles à écrire**, 7 publiés à compléter). Page à cocher : https://claude.ai/artifact/Vit6xTvMKdVSMP7XTMsxiG

| Partie                              | Groupes (rangement) · types                                                                                                                                            | Séries |
| ----------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ |
| 1. Représenter un solide            | Perspective cavalière C M A (« perspective cavalière ») · Patron d'un solide C M A (« patrons ») · Bilan (10, « Solides »)                                             | 7      |
| 2. Pavés droits et unités de volume | Volume d'un pavé droit C M A P (« cube et pavé ») · Convertir des volumes et des contenances C M A P (« conversions ») · Bilan (12, « Volumes »)                       | 9      |
| 3. Prismes, disques et cylindres    | Volume d'un prisme droit C M A P (« prisme et cylindre ») · Aire d'un disque C M A P (« disque ») · Volume d'un cylindre C M A P (« prisme et cylindre ») · Bilan (15) | 13     |
| Préparation                         | « Solides, aires, cercles et contenances avant la 5e »                                                                                                                 | 1      |

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Notion du Bilan « Prismes, disques et cylindres » : « disque » est sous « Aires », les deux autres groupes sous
   « Volumes », pas de nœud commun utile. Recommandation : « Volumes » (deux groupes sur trois).
3. `niveauxPreparation: ["6", "CM2", "CM1"]`, aucun `niveauxAcceptes` ? Recommandation : oui.
4. Erreurs prévues des 7 publiés repris (0761124d, b79d4cb7, 355bd41a, 9dea9199, 8db109a5, 28d7ad74, 55b26d32) dans
   le lot ? Recommandation : oui.

### Réponse de David (2026-12-22)

« oui », en réponse au message qui donnait une recommandation pour chacune des quatre questions : composition validée ;
**2.** Bilan de la partie 3 sur « Volumes » ; **3.** `niveauxPreparation: ["6", "CM2", "CM1"]`, aucun
`niveauxAcceptes` ; **4.** erreurs prévues des 7 publiés dans ce lot.

## Lot des modèles : phase 0 (proposée le 2026-12-22)

29 modèles neufs, en brouillon, `grades: ['5']`, un point de 5e par modèle, rangés sur le nœud de leur point. Titres
libres en prod (vérifié, les 29). Question d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls
admin et prof).

Formes : **Cours** = 9 cartes (`courseCard`, chacune un modèle à part) et 7 vrai/faux, `intent: "course"` ;
**Méthodes** = choix **simple** sans calcul, ou étapes à ranger, `intent: "method"` ; A1 et les Problèmes sans intention.
Énoncés : phrases à trou, unité écrite après la case ; $\pi \approx 3{,}14$ dit dans l'énoncé. Les cases choix, vrai/faux
et à ranger n'ont pas d'erreur prévue (le piège de chaque option va dans la correction) ; chaque case à écrire en a
trois, vérifiées par script sur tous les tirages.

| Id  | Titre                                                   | Point | Variations                                                                                                                                                                                            |
| --- | ------------------------------------------------------- | ----- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| C1  | Cours : la perspective cavalière                        | 5-048 | carte, pavé dessiné : face de devant en vraie grandeur ; arêtes fuyantes parallèles et raccourcies ; arêtes cachées en pointillés                                                                     |
| C2  | Cours : le prisme droit et le cylindre                  | 5-048 | carte, deux dessins : deux bases parallèles et superposables ; faces latérales rectangulaires, ou surface qui s'enroule                                                                               |
| C3  | Cours : vrai ou faux sur la perspective cavalière       | 5-048 | 4 : arêtes cachées en pointillés (vrai) ; arêtes parallèles dessinées parallèles (vrai) ; arêtes d'un cube toutes dessinées de même longueur (faux) ; faces d'un cube toutes dessinées carrées (faux) |
| M1  | Méthode : dessiner un solide en perspective cavalière   | 5-048 | 2 : étapes à ranger pour un pavé ; choix : quelle face d'un pavé se dessine en vraie grandeur                                                                                                         |
| C4  | Cours : le patron d'un solide                           | 5-049 | carte : pavé, 6 rectangles ; prisme, 2 bases et un rectangle par côté de la base ; cylindre, 2 disques et un rectangle (hauteur × périmètre du disque)                                                |
| C5  | Cours : vrai ou faux sur les patrons de solides         | 5-049 | 3 : prisme triangulaire, 2 triangles et 3 rectangles (vrai) ; un seul patron par solide (faux) ; rectangle du cylindre, une dimension est le diamètre (faux)                                          |
| M2  | Méthode : du solide au patron                           | 5-049 | 3, choix : calcul de la longueur du rectangle d'un cylindre ; nombre de rectangles d'un prisme pentagonal ; que vérifier sur un patron de pavé                                                        |
| A1  | Dimensions du patron d'un cylindre ou d'un prisme       | 5-049 | 2 : rectangle du cylindre (2 cases, π ≈ 3,14) ; longueur de la bande de rectangles d'un prisme triangulaire (1 case)                                                                                  |
| C6  | Cours : le volume du pavé droit et du cube              | 5-050 | carte : longueur × largeur × hauteur ; a × a × a = a³ ; même unité partout                                                                                                                            |
| C7  | Cours : vrai ou faux sur le volume d'un pavé droit      | 5-050 | 3 : cube de 3 cm d'arête, 9 cm³ (faux) ; hauteur doublée, volume doublé (vrai) ; ordre des facteurs indifférent (vrai)                                                                                |
| M3  | Méthode : calculer avec le volume d'un pavé droit       | 5-050 | 3, choix : unités différentes, que faire d'abord ; hauteur connaissant volume et base ; solide formé de deux pavés                                                                                    |
| P1  | Problème : cartons et pavés droits                      | 5-050 | 3 : hauteur d'un carton de volume connu ; volume d'une marche en deux pavés ; nombre de boîtes dans un carton                                                                                         |
| C8  | Cours : les unités de volume                            | 5-051 | carte : 1 m³ = 1 000 dm³, 1 dm³ = 1 000 cm³, car 10 × 10 × 10                                                                                                                                         |
| C9  | Cours : volume et contenance                            | 5-129 | carte : 1 L = 1 dm³ ; 1 mL = 1 cm³ ; 1 m³ = 1 000 L                                                                                                                                                   |
| C10 | Cours : vrai ou faux sur les volumes et les contenances | 5-129 | 4 : 1 m³ = 100 dm³ (faux) ; 1 dm³ contient 1 L (vrai) ; 1 m³ d'eau, 1 000 L (vrai) ; 1 cL = 1 cm³ (faux)                                                                                              |
| M4  | Méthode : convertir un volume ou une contenance         | 5-129 | 3 : dm³ → cm³, opération et facteur (choix) ; cm³ → m³ (choix) ; cm³ → cL, étapes à ranger (mL, puis cL)                                                                                              |
| P2  | Problème : combien de litres ?                          | 5-129 | 3 : aquarium en cm ; bassin en m ; citerne en m³ et arrosoirs de 10 L                                                                                                                                 |
| C11 | Cours : le volume du prisme droit                       | 5-108 | carte, prisme couché : aire de la base × hauteur ; hauteur = distance entre les deux bases ; un pavé est un prisme                                                                                    |
| C12 | Cours : vrai ou faux sur le volume d'un prisme droit    | 5-108 | 3 : la base est la face posée (faux) ; même aire de base et même hauteur, même volume (vrai) ; base triangle rectangle, côtés × hauteur sans moitié (faux)                                            |
| M5  | Méthode : volume d'un prisme droit                      | 5-108 | 2 : étapes à ranger ; choix, tente dessinée : quelle longueur est la hauteur du prisme                                                                                                                |
| P3  | Problème : tente, rampe et abreuvoir                    | 5-108 | 3 : volume d'une tente ; béton d'une rampe (longueur de la pente donnée en trop) ; contenance en L d'un abreuvoir                                                                                     |
| C13 | Cours : l'aire d'un disque                              | 5-052 | carte, disque dessiné : π × R × R, en cm² ; à côté du périmètre 2 × π × R, en cm ; valeur exacte, valeur approchée                                                                                    |
| C14 | Cours : vrai ou faux sur l'aire d'un disque             | 5-052 | 3 : l'aire est 2 × π × R (faux) ; rayon 3 cm, 9π cm² (vrai) ; rayon doublé, aire doublée (faux : × 4)                                                                                                 |
| M6  | Méthode : quel calcul pour un disque ?                  | 5-052 | 3, choix : diamètre donné, que faire d'abord ; clôture ou gazon, périmètre ou aire ; couronne, grand disque moins petit                                                                               |
| P4  | Problème : pizzas, allée et massif                      | 5-052 | 3 : diamètre multiplié par 2 ou 3, aire multipliée par ? ; allée autour d'un bassin rond ; carré de gazon percé d'un disque                                                                           |
| C15 | Cours : le volume du cylindre                           | 5-053 | carte : aire de la base × hauteur = π × R × R × h                                                                                                                                                     |
| C16 | Cours : vrai ou faux sur le volume d'un cylindre        | 5-053 | 3 : hauteur doublée, volume doublé (vrai) ; rayon doublé, volume doublé (faux : × 4) ; π × diamètre × hauteur donne le volume (faux)                                                                  |
| M7  | Méthode : volume d'un cylindre                          | 5-053 | 2 : étapes à ranger à partir du diamètre ; choix du calcul (rayon et hauteur donnés)                                                                                                                  |
| P5  | Problème : canette, citerne et verres                   | 5-053 | 3 (π ≈ 3,14) : canette en mL ; citerne en m, contenance en L ; deux verres (2 volumes, puis lequel contient le plus)                                                                                  |

**Erreurs prévues des modèles neufs** (cases à écrire) :

| Modèle | Case                             | Erreurs prévues                                                                          |
| ------ | -------------------------------- | ---------------------------------------------------------------------------------------- |
| A1 v0  | côté égal à la hauteur           | le rayon ; le diamètre ; la hauteur doublée                                              |
| A1 v0  | côté enroulé (2 × 3,14 × R)      | 3,14 × R (demi-périmètre) ; 3,14 × R × R (aire) ; le diamètre                            |
| A1 v1  | longueur de la bande (a + b + c) | a + b (un côté oublié) ; la hauteur du prisme ; a + b + c + hauteur                      |
| P1 v0  | hauteur (V ÷ (L × l))            | V ÷ L (une seule dimension) ; V ÷ (L + l) ; V − L × l                                    |
| P1 v1  | volume de la marche              | pavé du bas seul ; pavé du haut seul ; grand pavé qui entoure la marche                  |
| P1 v2  | nombre de boîtes                 | une seule couche ; somme des nombres de boîtes par côté ; volume du carton               |
| P2 v0  | aquarium en L (÷ 1 000)          | nombre de cm³ recopié ; ÷ 100 ; ÷ 10                                                     |
| P2 v1  | bassin en L (× 1 000)            | nombre de m³ recopié ; × 100 ; × 10                                                      |
| P2 v2  | nombre d'arrosoirs               | nombre de litres (pas divisé par 10) ; 1 m³ pris pour 100 L ; m³ ÷ 10                    |
| P3 v0  | tente (b × h ÷ 2 × L)            | moitié oubliée ; aire de la base seule ; b + h au lieu de b × h                          |
| P3 v1  | rampe                            | moitié oubliée ; pente prise pour un côté de l'angle droit ; aire de la base seule       |
| P3 v2  | abreuvoir en L                   | moitié oubliée ; longueur en m non convertie ; ÷ 100 au lieu de ÷ 1 000                  |
| P4 v0  | aire multipliée par k²           | k ; 2 × k ; k³                                                                           |
| P4 v1  | allée (3,14 × (R² − r²))         | grand disque seul ; 3,14 × (R − r)² ; différence des périmètres                          |
| P4 v2  | gazon (c² − 3,14 × r²)           | disque ajouté ; périmètre du disque retiré ; diamètre pris pour rayon, sinon disque seul |
| P5 v0  | canette en mL                    | diamètre pris pour rayon ; 3,14 × R × h (carré oublié) ; 2 × 3,14 × R × h                |
| P5 v1  | citerne en L                     | nombre de m³ recopié ; × 100 ; diamètre pris pour rayon                                  |
| P5 v2  | volume de chaque verre (2 cases) | 3,14 × R × h ; 2 × 3,14 × R × h ; diamètre pris pour rayon                               |

**Erreurs prévues des publiés repris** (`export-question-templates.ts`, puis `update-published-questions.ts` par David) :

| Modèle                     | Var.              | Erreurs prévues                                                         |
| -------------------------- | ----------------- | ----------------------------------------------------------------------- |
| `0761124d` cube et pavé    | v0 (a³)           | 3 × a ; a² (aire d'une face) ; 6 × a² (aire des six faces)              |
| `0761124d`                 | v2 (piscine)      | somme ; aire du fond ; aire des six faces (comme v1)                    |
| `b79d4cb7` m³, dm³, cm³    | v0, v2, v3, v4    | facteur 10 (longueurs) ; facteur 100 (aires) ; sens inverse             |
| `b79d4cb7`                 | v1 (cm³ → m³)     | ÷ 1 000 (une unité oubliée) ; ÷ 10 000 (aires) ; ÷ 100 (longueurs)      |
| `355bd41a` volume et litre | v0, v1, v6, v7    | facteur 100 ; facteur 10 ; nombre recopié                               |
| `355bd41a`                 | v2, v4 (égalités) | × 1 000 ; ÷ 1 000 ; × 10                                                |
| `9dea9199` prisme          | v0 (B × h)        | B + h ; moitié prise à tort ; tiers (pyramide), si entier, sinon B seul |
| `9dea9199`                 | v1 (triangle)     | moitié oubliée ; aire de la base seule ; a + b au lieu de a × b         |
| `8db109a5` disque, exact   | v0 (rayon)        | 2πR (périmètre) ; πR (carré oublié) ; π oublié                          |
| `8db109a5`                 | v1 (diamètre)     | πD² (diamètre pris pour rayon) ; πD (périmètre) ; π oublié              |
| `28d7ad74` disque, 3,14    | v0, v1            | périmètre ; carré oublié ; diamètre pris pour rayon                     |
| `55b26d32` cylindre, 3,14  | v0                | carré oublié ; 2 × 3,14 × R × h ; diamètre pris pour rayon              |

Une erreur qui égale la bonne réponse ou une autre erreur sur un tirage (`a = 6` : 6a² = a³ ; `R = 2` : 2πR = πR²) est
gardée par un `{{if}}` qui la remplace par une autre vraie erreur, ou le tirage est écarté dans un modèle neuf.
`355bd41a` v3 et v5, hors séries, reçoivent les erreurs de v2 et v4 pour ne pas laisser le modèle à moitié complété.

### Réponse de David (2026-12-22)

« oui » : phase 0 validée, avec l'ajout (355bd41a v3 et v5 complétées aussi).

## Lot écrit (2026-12-22)

- `questions/series-5e-volumes.py` → 29 modèles dans `scripts/questions/5e-series-volumes/` ;
  `questions/series-5e-volumes-erreurs.py` → les 7 publiés (export `5e-series-volumes-publies/`) complétés dans
  `5e-series-volumes-erreurs/`, lot `volumes-erreurs-5` d'`update-published-questions.ts`.
- Erreurs vérifiées sur tous les tirages (`soucis : 0`) ; `question:specs` : 36 fichiers importables, specs vertes, aucun
  avertissement. Simulation prod : 29 à créer, 0 homonyme ; 7 cibles prêtes, preuves rouges sur le contenu actuel.
- Base locale : 29 brouillons ; toutes les variations relues à l'écran (0 erreur de console).
- Repris après relecture : M5 (« repérer la hauteur » pouvait se placer avant « calculer l'aire »), tente plus large que
  haute, correction des deux verres.
- Écarts à la phase 0 : P1 v0, tirages limités à L + l = 5, 8 ou 10 (V ÷ (L + l) reste décimal) ; `9dea9199` v0,
  « B seul » partout au lieu du tiers (la pyramide est de 4e) ; P4 v0, « 2 × k » seulement pour k = 3 ; P4 v2,
  « diamètre pris pour rayon » partout.

## Création et rangement en prod (2026-12-22)

- `create-questions --publier` par David : 29 brouillons (ids sur la branche du lot).
- Migration `20261222171707_questions_5_series_volumes_rangement_tags.sql` : 29 rangés, 0 refus ;
  `migrations-rangement-tags` vert (1 009 passés, rollback compris).

## Journal

- 2026-12-22 : chapitre retrouvé, 9 points relevés, inventaire ; page unique créée ; validation demandée.
- 2026-12-22 : découpage et composition validés (« oui », 4 recommandations) ; phase 0 proposée.
- 2026-12-22 : phase 0 validée (« oui ») ; lot écrit et essayé en local.
- 2026-12-22 : 29 brouillons créés par David ; migration de rangement écrite, PR ouverte.
