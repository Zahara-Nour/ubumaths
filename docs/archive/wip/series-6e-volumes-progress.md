# Chantier `series-6e-volumes` — séries « Je vérifie que j'ai compris », cubes et volumes (6e)

## Reprendre ici

_Mis à jour le 2026-12-15._

- **État** : ✅ chantier clos (2026-12-16) : 19 modèles publiés, erreurs prévues de 5 publiés, 17 séries écrites
  en prod et rattachées au modèle de chapitre (`scripts/series/chapitres/6-cubes-et-volumes.json`, PR #4178) ·
  **Prochaine action** : aucune · **En attente de David** : rien · **Worktree / branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Voir dans l'espace : cubes et volumes »**, `b613d126-0b5b-45e2-9dd9-9eed42becbf1`,
  grades `6`, brouillon. Chapitres de classe liés : **0**. Aucune série rattachée. Nom court du niveau : « 6e ».
- 6 points reliés : 6-153 (unité cm³) sur « Grandeurs et mesures › Volumes › conversions » (`84d96a67`) ;
  6-154 (comparer des volumes), 6-155 (volume par dénombrement d'assemblages de cubes) sur « … › Volumes »
  (`773d6f5c`) ; 6-181 (vues d'un assemblage), 6-208 (retrouver un assemblage d'après ses vues), 6-209
  (dénombrer les cubes) sur « Géométrie › Solides » (`e567352e`).
- BO (`cycle-3/6-grandeurs.md` « Les volumes » ; `6-espace.md` « La vision dans l'espace ») : cm³, comparer,
  déterminer un volume « en lien avec le dénombrement d'assemblages de cubes » ; vision dans l'espace par les
  assemblages de cubes, dans les deux sens (objet ↔ représentations planes), dénombrements. Automatisme :
  identifier pyramides, boules, cubes, cylindres, pavés, cônes, prismes droits (sans point de 6e). Ni
  démonstration, ni algorithme, ni approfondissement.

## Inventaire (prod, publiés, 2026-12-15)

Exportés et lus variation par variation (scratchpad) ; `question:specs` : specs vertes, tirages réussis.

| Point | Modèles publiés de 6e (id8, nb de var.)                                                               |
| ----- | ----------------------------------------------------------------------------------------------------- |
| 6-153 | 5db370fc (4 : volume d'un cube de 1 cm, n cubes → n cm³, choisir l'unité, définition à trous)         |
| 6-154 | 0464c3f6 (4 : le plus grand, formes différentes, combien ajouter, le plus petit face à un pavé)       |
| 6-155 | 650dcfc6 (4 : assemblage, pavé, pavé incomplet, pavé plein)                                           |
| 6-181 | 763d1183 (4 : colorier la vue de face, de dessus, de droite ou gauche ; reconnaître la vue de face)   |
| 6-208 | 37c6852c (3 : choisir l'assemblage d'après trois vues ; écrire les hauteurs d'après une ou deux vues) |
| 6-209 | ce3c4e11 (4 : une, deux, trois rangées ; compléter en grand cube)                                     |

**Aucune Méthode, aucune carte de cours** ; seul Cours : 5db370fc v1, v3, v4 (« À savoir » à choix et à trous).
Modèles de 5e (0761124d volume du pavé par formule, e2419609 perspective cavalière) : hors programme de 6e.
Préparation : CM1-CM2 sous « Solides » (b80d1619, af2d7e03, 281ad02d, 08337d34, patrons) ; CE1-CE2 écartés.

**Erreurs prévues** : 9 cases sans erreur prévue dans les modèles retenus (5db370fc v2, 0464c3f6 v3, 650dcfc6
v1 à v3, ce3c4e11 v1 à v3, 08337d34 v2 en Préparation). 763d1183 et 37c6852c : gestes et choix, sans case à
écriture mathématique.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-15)

Données : [`questions/series-6e-volumes-composition.py`](../../wip/questions/series-6e-volumes-composition.py) (séries,
modèles × quantité, variations retenues, à écrire, notes, écartés ; totaux par le script). Page à cocher par série :
https://claude.ai/artifact/FLn524biREr7nxsKy2ZpGw (capacité `db`).

| Partie                 | Groupes · types                                                                                                      | Séries | À écrire |
| ---------------------- | -------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Voir dans l'espace  | Compter les cubes C M A · Les vues d'un assemblage C M A · Problèmes d'assemblages P · Bilan (14)                    | 8      | 12       |
| 2. Mesurer des volumes | Le centimètre cube C · Déterminer un volume M A P · Comparer des volumes C M A · Bilan (11)                          | 8      | 7        |
| Préparation            | Les solides et les assemblages de cubes au CM1 et au CM2 : b80d1619 v1, v3 · af2d7e03 v2 · 281ad02d v3 · 08337d34 v2 | 1      | 0        |

Rangement : partie 1 → « Solides » ; partie 2 → « Volumes », sauf « Le centimètre cube » → « conversions » (nœud
de 6-153) ; bilan de la partie 2 → « Volumes » (nœud commun). Chaque groupe a un nom de groupe. 17 séries,
77 questions (script de la composition ; cartes pour 0). Titres libres (aucun dans `6-*.json`). **19 modèles à
écrire** (`grades: ['6']`) : 3 cartes (compter les cubes, les vues, le centimètre cube), 5 vrai/faux,
6 Méthodes (4 choix simples, 2 étapes à ranger), 5 Problèmes (au plus / au moins de cubes d'après deux vues,
cube peint, escalier, boîte de cubes, boîte de sucres).

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Préparation « Les solides et les assemblages de cubes au CM1 et au CM2 », `niveauxPreparation: ["CM1", "CM2"]`
   (nommer les solides : automatisme de 6e sans point de 6e) ? Recommandation : oui.
3. Erreurs prévues des modèles repris (9 cases) dans ce chantier, phase 0 à part ? Recommandation : oui.
4. Problèmes P1 et P2 (« au plus » et « au moins » combien de cubes d'après la vue de face et la vue de droite) :
   les garder, bien qu'ils soient les plus durs du chapitre ? Recommandation : oui, dans les Problèmes et le bilan.

### Réponse de David (2026-12-15)

« oui » : composition validée ; **2. oui** (Préparation « Les solides et les assemblages de cubes au CM1 et au CM2 »,
`niveauxPreparation: ["CM1", "CM2"]`) ; **3. oui** (erreurs prévues des modèles repris dans ce chantier) ; **4. oui**
(P1 et P2 gardés, dans les Problèmes et le bilan).

## Lot des modèles : phase 0 (proposée le 2026-12-15)

19 modèles neufs, en brouillon, `grades: ['6']`. Rangement : A à C sous « Solides » (`e567352e`, points 6-181,
6-208, 6-209) ; D sous « conversions » (`84d96a67`, 6-153) ; E et F sous « Volumes » (`773d6f5c`, 6-154, 6-155) :
chaque point est sur le nœud de son modèle (`curriculum_points.node_id` lu en prod), aucun refus de rangement à
prévoir. Formes : **Cours** = 3 cartes (`courseCard`, un modèle chacune, non évaluable) et 4 vrai/faux ;
**Méthodes** = choix **simple** de la démarche, sans compter, ou étapes à ranger (bloc `ranger`) ; **Problèmes** =
cases de nombre, **3 erreurs prévues par case**, de vraies erreurs d'élèves, message au tutoiement, vérifiées par
script sur tous les tirages (aucune n'égale la bonne réponse, deux erreurs d'une case jamais égales ; sinon `{{if}}`
ou tirage restreint). Cases à choix : pas d'erreur prévue (refusée par le générateur), le piège de chaque option va
dans la correction. Chaque variation a un coup de pouce et une correction (étapes non numérotées à la main).
Figures : bloc `cubes` (perspective, `vue: face | dessus | droite`), `tourner: oui` sur les perspectives sans geste.
Énoncés (`enonces-redaction.md`) : phrases à trou ; aucune consigne de la liste commune ne s'applique (chaque énoncé
porte ses données), donc pas d'`exerciseInstruction`. Titres vérifiés : aucun en prod. Question d'accès : personne
ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

**A. Compter les cubes** (6-209)

1. C1 Carte « Cours : compter les cubes d'un assemblage » : un cube est posé sur le sol ou sur un autre cube, donc
   sous le dessus d'une pile il y a toute la pile, même cachée ; compter pile par pile ou rangée par rangée ; pavé
   plein : cubes d'un étage × nombre d'étages ; pavé incomplet : pavé complet moins les cubes manquants ; figures.
2. C2 « Vrai ou faux : compter les cubes d'un assemblage », 4 var. : on ne compte que les cubes visibles (faux) ; en
   haut d'une pile de 3 cubes on en voit 1, 2 sont cachés dessous (vrai) ; un pavé de 3 étages de 2 rangées de 4
   cubes compte 24 cubes (vrai, dimensions tirées) ; un grand cube de 3 petits cubes sur chaque arête en compte 9
   (faux). ×2
3. M1 « Méthode : compter les cubes d'un assemblage » choix simple, 3 var., assemblage dessiné : piles de hauteurs
   différentes → additionner les hauteurs des piles ; pavé plein → cubes d'un étage × nombre d'étages ; pavé
   incomplet → pavé complet moins les cubes manquants (pièges : compter les cubes visibles ; additionner les trois
   dimensions ; multiplier les trois dimensions d'un assemblage qui n'est pas un pavé). ×2
4. M2 « Méthode : compléter un assemblage en grand cube » : 3 étapes à ranger (compter les cubes du grand cube,
   3 × 3 × 3 = 27 ; compter les cubes déjà là, pile par pile ; soustraire), assemblage tiré. ×1

**B. Les vues d'un assemblage** (C3, C4, M3 : 6-181 ; M4 : 6-208)

1. C3 Carte « Cours : les vues d'un assemblage de cubes » : un assemblage et ses vues de face, de dessus, de droite,
   dessinées ; dessus = un carré par pile (le fond en haut du dessin) ; face = la pile la plus haute de chaque
   colonne ; droite = la plus haute de chaque rangée, le devant à gauche ; une vue seule ne suffit pas.
2. C4 « Vrai ou faux : les vues d'un assemblage de cubes », 4 var. : la vue de dessus montre la hauteur des piles
   (faux) ; deux assemblages différents peuvent avoir la même vue de face (vrai, deux assemblages dessinés) ; la vue
   de face montre la pile la plus haute de chaque colonne (vrai) ; avec la vue de face seule on connaît le nombre de
   cubes (faux). ×2
3. M3 « Méthode : quelle vue regarder ? » choix simple, 3 var. : cases du sol occupées → vue de dessus ; pile la plus
   haute de chaque colonne → vue de face ; pile la plus haute de chaque rangée, du devant au fond → vue de droite
   (pièges : les deux autres vues ; « la perspective suffit »). ×2
4. M4 « Méthode : retrouver un assemblage d'après deux vues » : 4 étapes à ranger (placer les piles d'après la vue de
   dessus ; lire sur la vue de face la hauteur la plus grande de chaque colonne ; écrire ces piles-là ; compléter
   les autres sans les dépasser). ×1

**C. Problèmes d'assemblages** (P1, P2 : 6-208 ; P3, P4 : 6-209)

1. P1 « Problème : au plus combien de cubes ? » : vue de face et vue de droite d'un assemblage sur un sol de 3 × 3
   cases (tables fixes, 6 var. tirées par `k`) ; « Au plus, l'assemblage compte ? cubes » ; réponse = somme sur les
   9 cases de min(face de la colonne, droite de la rangée) ; erreurs : somme des hauteurs des deux vues ; somme
   d'une seule vue ; 9 × la plus grande hauteur. ×1
2. P2 « Problème : au moins combien de cubes ? » : mêmes vues ; réponse = somme, pour chaque hauteur h, de h × le
   plus grand des deux nombres de piles de hauteur h (face, droite) ; erreurs : le nombre « au plus » ; somme des
   hauteurs des deux vues ; somme d'une seule vue. ×1
3. P3 « Problème : le grand cube peint » : un grand cube de n petits cubes sur chaque arête (n = 3 ou 4, dessiné) est
   peint dehors puis démonté ; 2 var. : « 3 faces peintes ; 2 faces peintes » (8 ; 12(n − 2)) et « 1 face peinte ;
   aucune » (6(n − 2)² ; (n − 2)³) ; erreurs par case : 3 faces → 6 (les faces), 4, 12 (les arêtes) ; 2 faces → 12n, 8, 12(n − 1) ;
   1 face → 6n², (n − 2)², 6(n − 1)² ; aucune → 0, (n − 1)³, 6(n − 2)² (écarts vérifiés pour n = 3 et 4 : aucune
   ne tombe sur la réponse ni sur une autre erreur de sa case). ×2
4. P4 « Problème : l'escalier de cubes » : escalier de n marches (n de 3 à 6, une marche de plus à chaque fois), w
   cubes de large (w de 2 à 3), dessiné ; réponse w × n(n + 1)/2 ; erreurs : n × w ; n × n × w ; 1 + 2 + … + n sans
   la largeur. ×1

**D. Le centimètre cube** (6-153)

1. C5 Carte « Cours : le centimètre cube » : le volume d'un solide est la place qu'il occupe ; 1 cm³ = volume d'un
   cube de 1 cm d'arête ; cm longueur, cm² aire, cm³ volume ; n cubes de 1 cm d'arête → n cm³ ; figure.
2. C6 « Vrai ou faux : le centimètre cube », 4 var. : un cube de 2 cm d'arête a un volume de 2 cm³ (faux, 8 cm³) ;
   1 cm³ est le volume d'un cube de 1 cm d'arête (vrai) ; le cm² sert à mesurer un volume (faux) ; un pavé de n cubes
   de 1 cm d'arête a un volume de n cm³ (vrai, n tiré). ×2

**E. Déterminer un volume** (6-155)

1. M5 « Méthode : trouver le volume d'un assemblage de cubes » choix simple, 2 var., figure : assemblage de piles →
   compter les cubes (pièges : mesurer sa hauteur ; additionner ses trois dimensions ; compter les faces visibles) ;
   pavé de l rangées de p cubes sur h étages → p × l × h (pièges : p + l + h ; p × l ; compter les cubes visibles).
   ×2
2. P5 « Problème : ranger des cubes dans une boîte » : boîte en pavé L × l × h cm (entiers de 2 à 8, distincts),
   remplie de cubes de 1 cm d'arête ; « Le volume de la boîte est ? cm³ » ; erreurs : L + l + h ; L × l (un seul
   étage) ; L × h (la face de devant). ×1
3. P6 « Problème : la boîte de sucres » : 3 couches de a × b morceaux de sucre de 1 cm³ (a, b de 3 à 6), on en
   utilise n (de 5 à 15) ; « Il reste ? cm³ de sucre » ; erreurs : 3ab (n oublié) ; ab − n (une couche) ; 3ab + n.
   ×1

**F. Comparer des volumes** (6-154)

1. C7 « Vrai ou faux : comparer des volumes », 4 var. : le plus haut a toujours le plus grand volume (faux, deux
   assemblages dessinés) ; deux assemblages de 8 cubes identiques ont le même volume, même de formes différentes
   (vrai) ; pour comparer deux assemblages de cubes identiques, on compte leurs cubes (vrai) ; 10 gros cubes et 10
   petits cubes font le même volume (faux). ×2
2. M6 « Méthode : comparer les volumes de deux assemblages » choix simple, deux assemblages dessinés : compter les
   cubes de chacun et comparer (pièges : comparer leurs hauteurs ; comparer la place au sol ; comparer les cubes
   visibles). ×1

**Erreurs prévues des modèles repris** (9 cases, même lot ; `update-published-questions.ts` lancé par David) :
5db370fc v2 (n cubes → n cm³ : 6n, les faces ; 3n ; n²) ; 0464c3f6 v3 (cubes de B ; cubes de A ; différence des
cubes visibles) ; 650dcfc6 v1 à v3 (cubes visibles seulement ; un seul étage ou une seule rangée ; somme des
dimensions ; v3 : pavé complet sans retirer les manquants) ; ce3c4e11 v1 à v3 (nombre de piles ; cubes visibles ;
rangée de devant seule) ; 08337d34 v2 (nombre de piles ; cubes visibles ; rangée du fond seule). Chaque erreur est
vérifiée sur tous les tirages ; une erreur qui peut égaler la bonne réponse (pile unique, tout visible) est gardée
par `{{if}}`.

## Lot écrit (2026-12-15)

- Modèles neufs : `questions/series-6e-volumes.py` → `scripts/questions/6e-series-volumes/` (19 fichiers, sans id).
  Specs vertes sur les 19 (`question:specs --file`, 0 avertissement) ; erreurs des 6 problèmes vérifiées sur tous
  les tirages (227). `create-questions` simulé contre la prod : 19 à créer, 0 en base. Essai local (copie dans le
  scratchpad) : 19 brouillons créés ; aperçus admin vus (`pnpm voir --chrome`) de B-C3, C-P1, C-P3, C-P4, B-C4, A-M2 :
  0 erreur de console, vues de face et de droite conformes aux tables. Écarts à la phase 0 : P4, tirages où
  n × w = 1 + 2 + … + n exclus (`2*w!=n+1`) ; P5, tirages où L + l + h égale L × l ou L × h exclus.
- Erreurs prévues des publiés : `questions/series-6e-volumes-erreurs.py`, instantané
  `scripts/questions/6e-series-volumes-publies/` → `scripts/questions/6e-series-volumes-erreurs/`, lot
  `volumes-erreurs-6` (5 cibles, 9 cases, 3 erreurs par case sauf ce3c4e11 v1 : 2). Vérifiées sur 21 425 tirages
  (aucune n'égale la réponse ; une valeur répétée garde son message) ; une erreur qui tomberait sur la réponse ou sur
  une erreur précédente reprend la première (garde `{{if}}`, spec de repli). Contrôle par script : seuls
  `expectedErrors` et les specs ajoutées changent. Simulation du lot : 5 cibles, preuves rouges sur le contenu actuel.
  Écarts à la phase 0 : 5db370fc v2 → 6n, n³, 3n ; ce3c4e11 v1 (une rangée) → une pile = un cube (4 si toutes les
  piles valent 1), toutes à la plus haute ; ce3c4e11 v3 → piles, rangée de devant, toutes à la plus haute (selon
  la table) ; 650dcfc6 v2 → l'aire du tour, un étage, somme ; v3 → complet, un étage retiré, somme. 08337d34 garde
  l'avertissement sur v1 et v3 (hors des séries).

### Écriture en prod (David)

Brouillons des 19 neufs (écrit leurs ids dans les fichiers de la branche) : taper `!` à la main, puis coller

```
cd /Users/david/Coding/js/ubumaths-wt-series-6e-volumes && pnpm tsx scripts/create-questions.ts --dir /Users/david/Coding/js/ubumaths-wt-series-6e-volumes/scripts/questions/6e-series-volumes --publier
```

Erreurs prévues des 5 publiés (depuis le worktree tant qu'il existe) :

```
cd /Users/david/Coding/js/ubumaths-wt-series-6e-volumes && pnpm tsx scripts/update-published-questions.ts --lot volumes-erreurs-6 --publier
```

## Journal

- 2026-12-15 : chapitre retrouvé (6 points, 0 série) ; 6 modèles de 6e et 4 de CM exportés et lus ; composition et
  page publiées.
- 2026-12-15 : composition validée par David (4 × oui) ; phase 0 du lot proposée, puis validée (oui).
- 2026-12-15 : lot écrit et vérifié ; brouillons à créer par David.
- 2026-12-15 : 19 brouillons créés en prod par David (sans nœud, vérifié) ; migration de rangement générée
  (19 rangés, 0 refus), test d'intégration vert.
- 2026-12-15 : erreurs prévues des 5 publiés écrites par David ; audit de la migration sans bloquant ; deux
  fusions de `main` (liste des lots) ; faux rouge `pr-merger.test.ts` relancé ; PR #4171 mergée.
- 2026-12-16 : `db:migrate` par David (avec la migration de `series-3e-probabilites`) ; 19 modèles rangés et tagués
  en prod (Solides 12, Volumes 5, conversions 2). Relecture demandée.
- 2026-12-16 : 19 modèles publiés (David) ; fichier des séries généré, essai local (17 séries, page vue),
  écrit en prod par David (17 séries, 17 rattachements, 0 chapitre lié) ; PR #4178 mergée ; journal d'année coché ;
  aucune Préparation d'une année suivante n'attendait ces modèles. Chantier clos.
