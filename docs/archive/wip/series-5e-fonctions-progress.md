# Chantier `series-5e-fonctions` — séries « Je vérifie que j'ai compris », Notion de fonction (5e)

## Reprendre ici

_Mis à jour le 2026-12-22 : chantier clos, journal archivé._

- **État** : fini ; 25 séries en prod (24 du bloc + 1 de Préparation), rattachées au modèle de chapitre ; 19 modèles
  neufs publiés ; 3 publiés complétés ; V355 clos · **Prochaine action** : aucune (chapitre suivant :
  `/series-chapitre 5`, ch. 15 Volumes) · **En attente de David** : rien · **Pièges** : séries publiées dans aucune
  classe tant qu'aucun chapitre de classe n'est lié au modèle · **Worktree** : aucun.

---

Skill `series-chapitre`, niveau `5`, chapitre 14 du [journal d'année](../../wip/cinquieme-progress.md).

## Chapitre (prod, lecture seule, 2026-12-22)

- Modèle de chapitre **« Relier deux grandeurs : la notion de fonction »**, `8637466b-6e87-4113-b3fc-de5164e6e1c6`,
  grades `5`, `draft`. Chapitres de classe liés : **0**. Aucune série rattachée. Section « Préparation » :
  `eba66232-09e2-42cf-9e8b-cdf4a076cfda`.
- 11 points reliés : **5-092** à **5-098**, **5-142**, **5-143** sur la notion « Généralités sur les fonctions »
  (`acb6a17e`, sous « Fonctions ») ; **5-099** (caractériser graphiquement la proportionnalité) sur « caractérisation »
  (`026bc8f6`, sous « Proportionnalité › Situations de proportionnalité ») ; **5-101** (entrées et sorties d'un
  programme) sur « Variables et instructions » (`506c3771`, sous « Algorithmique »). Aucun nœud archivé.
- BO (`cycle-4/5-fonctions.md`, `5-informatique.md`) : ni démonstration ; un point d'algorithmique (5-101).

## Inventaire (prod, publiés, 2026-12-22)

| Groupe visé                 | 5e (publiés)                                                              | Autres niveaux utiles                                                        |
| --------------------------- | ------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| En fonction de              | fa0c8afd (5-092, 3 var., choix)                                           | —                                                                            |
| Lire un tableau             | 87e396e4 (5-094, erreurs), c3d20985 (5-142, choix)                        | —                                                                            |
| Produire un tableau         | ef117fcd (5-093, **sans erreur**), 5e4f9ecf (5-097, erreurs)              | —                                                                            |
| Formule d'une dépendance    | 2cc9db57 (5-098, erreurs) ; carte 7be2717d (ch. 11)                       | cartes et méthodes de 4e (écartées : niveau postérieur)                      |
| Entrées et sorties          | b9e88a6e (5-101, v2 **sans erreur**)                                      | —                                                                            |
| Lire un graphique           | 2b3be6d7 (5-095, placer), 6f3c6c5f (5-096, erreurs)                       | —                                                                            |
| Interpréter un graphique    | 832df844 (5-143, **sans erreur**)                                         | —                                                                            |
| Proportionnalité, graphique | 40a9edf0 (5-099) ; ch. 8 : a3422df8 (carte), 18f9ad8a, 6191801f, 9567cb1d | —                                                                            |
| Préparation                 | —                                                                         | 8435e844 (carte), c382e240, 4e196673, d88cabf0, a434bd68, 98f54315, 6aef6255 |

**Aucun Cours ni Méthode de 5e** sur les fonctions (sauf la partie proportionnalité, faite au ch. 8). Titre de groupe
« Écrire une formule » et « Proportionnalité et graphique » déjà pris en 5e (ch. 11 et 8) : groupes renommés.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-22)

Données : [`questions/series-5e-fonctions-composition.py`](../../wip/questions/series-5e-fonctions-composition.py) (totaux par
script : **24 séries typées + 1 de Préparation, 86 questions + 7 cartes** dans le bloc, Préparation 7 items, **19
modèles à écrire**). Page à cocher : https://claude.ai/artifact/L1DVPWHjWatum9286xuemu.

| Partie                             | Groupes (rangement) · types                                                                                                                                                                                                                                                | Séries |
| ---------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ |
| 1. Tableaux de valeurs et formules | En fonction de C A · Lire un tableau de valeurs C M A · Produire un tableau de valeurs C M A · Formule d'une dépendance C M A P (tous « Généralités sur les fonctions ») · Entrées et sorties d'un programme Algo (« Variables et instructions », hors bilan) · Bilan (14) | 14     |
| 2. Graphiques                      | Lire un graphique cartésien C M A · Interpréter un graphique cartésien C M A P (« Généralités sur les fonctions ») · Reconnaître la proportionnalité sur un graphique C A (« caractérisation ») · Bilan (11)                                                               | 10     |
| Préparation                        | « Lire un tableau, une courbe et appliquer une formule avant la 5e » : 8435e844, c382e240, 4e196673, d88cabf0, a434bd68, 98f54315, 6aef6255                                                                                                                                | 1      |

**19 modèles à écrire** (`grades: ['5']`) : 5 cartes (C1, C3, C5, C8, C10), 6 vrai/faux (C2, C4, C6, C7, C9, C11), 5
Méthodes (M1 à M5), 2 Problèmes (P1, P2), 1 Algorithme (AL1).

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Notion du Bilan « Graphiques » : pas de nœud commun entre « Généralités sur les fonctions » et « caractérisation ».
   Recommandation : « Généralités sur les fonctions » (deux groupes sur trois). Autre choix : une 3e partie
   « Proportionnalité et graphique » avec son bilan.
3. `niveauxPreparation: ["6", "CM2", "CM1"]`, aucun `niveauxAcceptes` ? Recommandation : oui.
4. Erreurs prévues des 3 publiés repris sans erreur (ef117fcd, 832df844, b9e88a6e v2) dans le lot ? Recommandation : oui.

### Réponse de David (2026-12-22)

« oui », en réponse au message qui donnait une recommandation pour chacune des quatre questions : composition validée ;
**2.** Bilan « Graphiques » sur « Généralités sur les fonctions » (les 2 questions de proportionnalité dedans) ; **3.**
`niveauxPreparation: ["6", "CM2", "CM1"]`, aucun `niveauxAcceptes` ; **4.** erreurs prévues de ef117fcd, 832df844 et
b9e88a6e v2 dans ce lot.

## Lot des modèles : phase 0 (proposée le 2026-12-22)

19 modèles neufs, en brouillon, `grades: ['5']`, un point de 5e par modèle. Rangement : tous sur « Généralités sur les
fonctions » (`acb6a17e`, nœud des points 5-092 à 5-098, 5-142, 5-143), sauf AL1 sur « Variables et instructions »
(`506c3771`, nœud de 5-101). Titres libres en prod (vérifié, les 19). Question d'accès : personne ne lit rien de neuf
(brouillons, visibles des seuls admin et prof).

Formes : **Cours** = 5 cartes (`courseCard`, chacune un modèle à part) et 6 vrai/faux, `intent: "course"` ;
**Méthodes** = choix **simple** sans calcul ni lecture, ou étapes à ranger, `intent: "method"` ; AL1 `intent:
"algorithm"` (bloc ```scratch, chapeau `quand @greenFlag est cliqué`) ; P1, P2 sans intention. Énoncés : phrases à trou
(« Le prix est $?$ €. ») ; `$$…$$` seulement en fin de phrase ; tableaux de 4 colonnes de valeurs au plus ; courbes au
pas de grille lisible sur petit téléphone (valeurs tirées sur les lignes de la grille). Les cases choix, vrai/faux et à
ranger n'ont pas d'erreur prévue (le piège de chaque option va dans la correction) ; chaque case à écrire en a trois,
vérifiées par script sur tous les tirages (aucune n'égale la bonne réponse, deux erreurs d'une case jamais égales).

| Id  | Titre                                                            | Point | Variations                                                                                                                                                                                         |
| --- | ---------------------------------------------------------------- | ----- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| C1  | Cours : « en fonction de » (carte)                               | 5-092 | carte : deux grandeurs liées ; « le prix en fonction du nombre de places » : on part du nombre de places, on obtient le prix ; p = 8n                                                              |
| C2  | Cours : vrai ou faux sur « en fonction de »                      | 5-092 | 3 : la distance dépend de la durée (vrai) ; dans p = 8n, n est exprimé en fonction de p (faux) ; l'âge est fonction de la taille (faux)                                                            |
| C3  | Cours : lire un tableau de valeurs (carte)                       | 5-094 | carte : 1re ligne = valeurs de départ, 2e = valeurs correspondantes ; lire dans les deux sens ; augmente si la 2e ligne grandit de gauche à droite                                                 |
| C4  | Cours : vrai ou faux sur la lecture d'un tableau de valeurs      | 5-142 | 3, tableau tiré : « à 3 correspond 12 » (vrai ou faux, tiré) ; « la grandeur augmente » (monte puis descend : faux) ; « 5 et sa valeur sont dans la même colonne » (vrai)                          |
| M1  | Méthode : où lire dans un tableau de valeurs ?                   | 5-094 | 3, choix simple : on connaît la valeur de départ ; on connaît la valeur obtenue ; savoir si la grandeur augmente                                                                                   |
| C5  | Cours : produire un tableau de valeurs (carte)                   | 5-093 | carte : choisir des valeurs de départ, calculer pour chacune avec la formule ou le programme, écrire dessous ; p = 3n + 2 pour n = 0, 1, 2, 5                                                      |
| C6  | Cours : vrai ou faux sur la production d'un tableau de valeurs   | 5-097 | 3 : p = 3n + 2, sous 4 on écrit 14 (vrai, tiré) ; on choisit les valeurs de la 1re ligne (vrai) ; A = c × c, sous 5 on écrit 10 (faux)                                                             |
| M2  | Méthode : compléter un tableau de valeurs à partir d'une formule | 5-097 | 2 : étapes à ranger (lire la valeur, la mettre à la place de la lettre, calculer avec les priorités, écrire dessous) ; choix du calcul sous 4 pour p = 3n + 2                                      |
| C7  | Cours : vrai ou faux sur la formule d'une dépendance             | 5-098 | 3 : p = 4 + 2n, 4 € une fois puis 2 € par film (vrai) ; 5 € par cahier : p = n + 5 (faux) ; une formule donne toutes les valeurs d'un tableau (vrai)                                               |
| M3  | Méthode : quelle forme pour la formule d'une dépendance ?        | 5-098 | 3, choix simple : prix par objet (p = an) ; prix fixe plus prix par objet (p = b + an) ; vitesse constante (d = vt) ; pièges a + n, n + b, an + bn                                                 |
| P1  | Problème : une formule pour comparer deux tarifs                 | 5-098 | 3 (cinéma avec ou sans carte, location de vélo, piscine) : formule de chaque tarif (2 cases), prix des deux pour n₀ (2 cases), le moins cher (choix)                                               |
| AL1 | Programme : entrée, sortie et tableau de valeurs                 | 5-101 | 2 (programme « × a puis + b », prix d'une commande « b + a × n ») : on tape trois nombres, compléter le tableau entrée → sortie (3 cases)                                                          |
| C8  | Cours : le graphique cartésien (carte)                           | 5-096 | carte : grandeur de départ en abscisse (axe horizontal), l'autre en ordonnée ; une colonne du tableau = un point (x ; y) ; lire l'ordonnée du point d'abscisse 2                                   |
| C9  | Cours : vrai ou faux sur le graphique cartésien                  | 5-095 | 3 : (3 ; 7) est à 3 sur l'axe horizontal (vrai) ; l'ordonnée se lit sur l'axe horizontal (faux) ; la colonne 4                                                                                     | 10 donne le point (10 ; 4) (faux) |
| M4  | Méthode : lire un graphique cartésien                            | 5-096 | 3, choix simple : ordonnée du point d'abscisse a ; abscisses des points d'ordonnée b ; placer le point d'une colonne                                                                               |
| C10 | Cours : interpréter un graphique cartésien (carte)               | 5-143 | carte : la courbe monte, la grandeur augmente ; elle descend, elle diminue ; « dépasse 10 » : droite horizontale d'ordonnée 10, partie au-dessus, ses abscisses                                    |
| C11 | Cours : vrai ou faux sur l'interprétation d'un graphique         | 5-143 | 3, courbe tirée : « la grandeur augmente entre 0 et 3 » (tiré) ; « dépasser 10 : points au-dessus de la droite d'ordonnée 10 » (vrai) ; « le point le plus haut a la plus grande abscisse » (faux) |
| M5  | Méthode : répondre à une question sur un graphique               | 5-143 | 3, choix simple : quand dépasse-t-elle k ? ; quand est-elle la plus grande ? ; augmente-t-elle entre a et b ?                                                                                      |
| P2  | Problème : lire et interpréter une courbe en situation           | 5-143 | 3 (réservoir, trajet à vélo, croissance d'une plante) : une lecture (valeur à une abscisse donnée), puis une interprétation (à partir de quand la grandeur dépasse k, ou combien de temps)         |

**Erreurs prévues des modèles neufs** (cases à écrire) :

| Modèle | Case                         | Erreurs prévues                                                                                           |
| ------ | ---------------------------- | --------------------------------------------------------------------------------------------------------- |
| P1     | formule avec prix fixe       | a + n (somme au lieu de produit) ; (a + b)n (prix fixe multiplié) ; bn + a (prix échangés)                |
| P1     | formule sans prix fixe       | c + n (somme) ; n (prix oublié) ; c (nombre recopié)                                                      |
| P1     | prix de chaque tarif pour n₀ | prix fixe oublié ; prix fixe multiplié par n₀ ; prix échangés (selon le tarif, trois de ces quatre)       |
| AL1    | chaque sortie (3 cases)      | (x + b) × a (instructions dans l'autre ordre) ; x (entrée recopiée) ; a × x (seconde instruction oubliée) |
| P2     | lecture                      | abscisse recopiée ; une graduation au-dessus ; une graduation au-dessous                                  |
| P2     | interprétation               | le seuil recopié ; une graduation trop tôt ; une graduation trop tard                                     |

**Erreurs prévues des publiés repris** (`export-question-templates.ts`, puis `update-published-questions.ts` par David) :

| Modèle                         | Var.         | Énoncé (réponse)                               | Erreurs prévues                                                                                                     |
| ------------------------------ | ------------ | ---------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| `ef117fcd` produire un tableau | v0 (4 cases) | tulipes à a €, livraison b € (ax + b)          | ax (livraison oubliée) ; (a + b)x (livraison payée par tulipe) ; bx + a (prix échangés)                             |
| `ef117fcd`                     | v1 (4 cases) | × a puis − b (ax − b)                          | (x − b) × a (ordre inversé) ; ax (soustraction oubliée) ; x + a − b (ajouté au lieu de × a)                         |
| `832df844` graphique cartésien | v0 (1 case)  | à partir de quand la température dépasse s (k) | s (ordonnée donnée) ; k − 1 ; k + 1 (graduation voisine)                                                            |
| `832df844`                     | v1 (2 cases) | de x₁ s à x₂ s                                 | case 1 : 0 (début du vol), 3 (sommet), s (seuil recopié) ; case 2 : 6 (fin), 3, s                                   |
| `b9e88a6e` entrées et sorties  | v2 (2 cases) | 2(p + q), puis pq                              | case 1 : p + q (× 2 oublié), pq (sorties échangées), 2p + q (priorités) ; case 2 : 2(p + q) (échangées), p + q, 2pq |

Une erreur qui égale la bonne réponse ou une autre erreur sur un tirage est gardée par un `{{if}}` qui la remplace par
une autre vraie erreur (`ef117fcd` v0 : bx + a égale ax + b pour x = 1).

Remarque hors lot : `832df844` v0 demande « à partir de combien de minutes la température **dépasse**-t-elle s », alors
qu'au bout de k min elle **atteint** s ; à corriger par le lot de reprise (écart V355).

### Réponse de David (2026-12-22)

« oui » : phase 0 validée telle quelle, et la consigne de `832df844` v0 corrigée dans ce lot (V355).

## Lot écrit (2026-12-22)

- Générateurs : `questions/series-5e-fonctions.py` → 19 modèles dans `scripts/questions/5e-series-fonctions/` ;
  `questions/series-5e-fonctions-erreurs.py` → les 3 publiés exportés de la prod (`scripts/questions/5e-series-fonctions-publies/`)
  complétés dans `scripts/questions/5e-series-fonctions-erreurs/` (contrôle contre l'export : seuls `expectedErrors`,
  `testSpecs` et, pour 832df844 v0, l'énoncé et la 2e étape de correction changent), lot `fonctions-erreurs-5` dans
  `update-published-questions.ts`. (Noms en texte jusqu'au merge de #4447.)
- Erreurs vérifiées sur tous les tirages (`soucis : 0`) ; gardes : `ef117fcd` v0 (« livraison payée par tulipe » et
  « prix échangés » égalent la bonne réponse pour 1 tulipe, ou a = b), v1 (« ajouté au lieu de multiplié »),
  `832df844` v1 (s = 6), `b9e88a6e` v2 (p = 6, q = 3 : pq = 2(p + q)) ; repli sur une erreur précédente de la case.
- `question:specs` : 22 fichiers importables, specs vertes, aucun avertissement ; P1 accepte « an + b » (spec).
  Simulation prod : 19 à créer, 0 homonyme ; `update-published-questions --lot fonctions-erreurs-5` : 3 cibles prêtes,
  preuves rouges sur le contenu actuel.
- Base locale : 19 brouillons (copie) ; aperçus admin (`pnpm voir --chrome`) de P1, P2, AL1 : rendu correct, 0 erreur
  de console.
- Écart à la phase 0 : P1, erreur « a + n » de la formule du tarif A écrite « b + a + n » (le prix fixe gardé).

## Création et rangement en prod (2026-12-22)

- `create-questions --publier` par David : 19 brouillons (ids écrits sur la branche de rangement, PR #4450).
- `update-published-questions --lot fonctions-erreurs-5 --publier` par David : 3 modèles relus conformes.
- Migration `20261222150041_questions_5_series_fonctions_rangement_tags.sql` : 19 rangés, 0 refus ; poussée par le
  `db:migrate` de la session annales-bac (avec sa `20261222150345`) ; vérifié en prod : 19 brouillons avec nœud et
  point.

## Publication et fichier des séries (2026-12-22)

- Relecture validée (« je valide ») ; `publier-lot --publier` par David : 19/19 publiés.
- Fichier `scripts/series/chapitres/5-fonctions.json` (générateur `questions/series-5e-fonctions-fichier.py`) : 25 séries,
  100 items (86 questions + 7 cartes du bloc, 7 de Préparation) ; simulation prod 25 prêtes, 0 chapitre lié.
- Essai local : modèle « Fonctions 5e (essai) » (`5e5e…d1`), chapitre `5e5e…d2` ; 4 modèles absents en local
  (18f9ad8a, 7be2717d, 8435e844, a3422df8) ôtés de la copie, d'où 24 séries ; enregistrées, rattachées, publiées ;
  relance sans écriture ; page prof vue (seule erreur de console : script Vercel bloqué en local, 403).
- `--publier` par David : 25 enregistrées et rattachées ; vérifié en prod (24 typées, aucune sans notion ni partie ;
  Préparation dans sa section). PR #4457 mergée.
- V355 clos (consigne de 832df844 v0 vérifiée en prod).
- Préparations des niveaux suivants : rien à compléter (la ligne de 4e « Programmes de calcul » est déjà faite).

## Journal

- 2026-12-22 : chapitre retrouvé, 11 points relevés, inventaire ; page unique créée (23 modèles existants).
- 2026-12-22 : découpage et composition validés (« oui », 4 recommandations) ; phase 0 proposée.
- 2026-12-22 : phase 0 validée (« oui ») ; lot écrit, essai local, PR #4447.
- 2026-12-22 : PR #4447 mergée ; brouillons créés et 3 publiés complétés par David ; rangement (PR #4450) mergé et
  appliqué en prod ; relecture demandée.
- 2026-12-22 : relecture validée, 19 publiés ; 25 séries créées en prod (PR #4457) ; V355 clos ; chantier clos.
