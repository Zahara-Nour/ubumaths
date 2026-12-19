# Chantier `series-5e-proportionnalite` — séries « Je vérifie que j'ai compris », Proportionnalité et pourcentages (5e)

## Reprendre ici

_Mis à jour le 2026-12-19, découpage et composition proposés._

- **État** : inventaire fait, découpage et composition proposés sur une page (validations 1 et 2 réunies).
- **Prochaine action** : la réponse de David aux quatre questions ci-dessous, puis la phase 0 du lot (28 modèles neufs,
  erreurs prévues de 3 publiés).
- **En attente de David** : validation du découpage et de la composition (page
  https://claude.ai/artifact/9MGC9vQusCi78JgRkeqLzD).
- **Pièges** : `40a9edf0` (5-099) est relié au ch. 14, pas à ce chapitre ; `8a3191ce` et `ae7a332e` n'ont aucun point.
- **Worktree** : aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-19)

- Modèle de chapitre **« Raisonner sur des parts : proportionnalité et pourcentages »**,
  `a703e2b8-7f74-4138-bda0-3cdc2a49183b`, grades `5`, `draft`, six sections dont « Préparation ». Chapitres de classe
  liés : **0**. Aucune série rattachée.
- 9 points reliés. Arbre (`curriculum_points.node_id`) : 5-085, 5-086, 5-140 → « calculs de pourcentages »
  (`a013145c`, sous « Pourcentages ») ; 5-087, 5-090, 5-141, 5-091 → « caractérisation » (`026bc8f6`) ; 5-088 →
  « coefficient de proportionnalité » (`71f16931`) ; 5-089 → « Situations de proportionnalité » (`4c009853`, parent
  des deux précédents).
- BO : ni démonstration, ni algorithme, ni approfondissement. Automatismes : reconnaître la proportionnalité ;
  linéarité et retour à l'unité (recette pour 4 → 2, 8, 6 personnes ; prix de 4,3 kg) ; pourcentages des voix d'une
  élection (6, 12, 3, 3 sur 24) ; prendre 1 %, 10 %, 50 % d'un nombre (rubrique Nombres).

## Inventaire (prod, publiés, 2026-12-19)

69 modèles publiés de 5e, 6e et CM sous « Proportionnalité » exportés et lus variation par variation (instantané dans
le scratchpad de la session).

| Nœud                           | 5e                                                                                                                                               | 6e (empruntables)                                                                                                                                                               |
| ------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| caractérisation                | 06df72fd (situations, choix multiple, 3 var.) ; 570a6e6b (quotients, erreurs) ; 9567cb1d, 6191801f (graphique, choix) ; 40a9edf0 (5-099, ch. 14) | cartes e39bbc4f, 73f8782c, 1843ccd9 ; V/F 223de1d8, e289a547 ; Méthodes c1ff646a, 521bb830 ; 496ac62e, d01e97d6 (tableau, choix) ; d960edfb, c26597b4, 376e7768, 5600e665       |
| Situations de proportionnalité | 5ae1954a (placer les points d'un tableau)                                                                                                        | cartes 5465dec6, dabfc4a5 ; V/F 2a8958d3, 6755bb84 ; Méthodes d1aac3e8, 17eefe40 ; 3838457d (tableau, coefficient) ; e0ccaf84                                                   |
| coefficient                    | 8a3191ce (entier, sans erreur, sans point) ; ae7a332e (fractionnaire, sans point) ; 24a8e2b1, c1a54695 (échelle, sans erreur, sans correction)   | —                                                                                                                                                                               |
| calculs de pourcentages        | 950cfa36 (1 %, sans erreur) ; ade95ae4 (proportion → %, sans erreur) ; ef08a256 (réduction, erreurs)                                             | cartes f68cfe27, 278487f5 ; V/F e862989b, f6b91980 ; Méthodes da43d9e0, cd20df0e ; 892540a1, 0e4284e3, 625ef069, ab9fa42c, 75b46e1c, fc34853f, f2ffb9fd, 35754c24, 5c8a6da6     |
| définition, quatrième prop.    | —                                                                                                                                                | carte 52b7b516 ; f9e9637c, 62590cd3, 8fd459da, a7e84152 ; 447b5613, 4b080eed, 33d2cad7, 057a1424, 3cfccd63 ; échelle 52bf3fb9, 5e4e5e9d, 2a976308, c4c39f2c, 0875dd5f, 7ca80535 |

**Aucun Cours ni Méthode de 5e.** Ce qui est propre à la 5e manque presque partout : le critère des quotients (un seul
modèle, 570a6e6b), le graphique (pas de carte), le coefficient dans les contextes du BO (prix unitaire, **vitesse
moyenne** : aucun modèle, échelle sans erreur ni correction), la proportion à **total quelconque** (12 sur 48 :
ade95ae4 seul), le **pourcentage quelconque** d'une quantité (950cfa36 seul, par 1 %).

**Erreurs prévues** : retenus sans erreur, à compléter dans le lot : **950cfa36** (3 var., 4 cases), **ade95ae4**
(3 var.), **8a3191ce**. Les autres retenus en ont, ou sont des choix ou des points à placer.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-19)

Données : [`questions/series-5e-proportionnalite-composition.py`](questions/series-5e-proportionnalite-composition.py)
(totaux par script). Page à cocher : https://claude.ai/artifact/9MGC9vQusCi78JgRkeqLzD.

| Partie                                         | Groupes (rangement) · types                                                                                                                                                                                                      | Séries | À écrire |
| ---------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Reconnaître et utiliser la proportionnalité | Reconnaître une situation de proportionnalité C M A (« caractérisation ») · Proportionnalité et graphique C M A (« Situations de proportionnalité ») · Le coefficient de proportionnalité C M A P (« coefficient ») · Bilan (16) | 11     | 16       |
| 2. Proportions et pourcentages                 | Exprimer une proportion en pourcentage C M A P · Appliquer un pourcentage C M A P · Bilan (15) ; tous rangés sous « calculs de pourcentages »                                                                                    | 9      | 12       |
| Préparation                                    | Proportionnalité et pourcentages en 6e : dabfc4a5 (carte), 057a1424 v0, 3cfccd63 v0, 33d2cad7 v0, 52b7b516 (carte), f9e9637c v0, 892540a1, 0e4284e3                                                                              | 1      | 0        |

20 séries typées + 1 de Préparation, **120 questions + 5 cartes** dans le bloc (compte du script) ; Préparation
6 questions + 2 cartes. **28 modèles à écrire** (`grades: ['5']`) : 5 cartes, 5 vrai/faux, 9 Méthodes (dont 2 étapes à
ranger), 4 Applications, 5 Problèmes. Bilan de la partie 1 : notion « Situations de proportionnalité », nœud commun
aux trois groupes.

Écartés (raisons dans la page et le script) : 24a8e2b1, c1a54695 (échelle sans erreur ni correction, remplacés par
A4) ; ae7a332e (couples écrits en lignes, lecture de travers) ; 40a9edf0 (ch. 14) ; cartes de 6e sans le geste de 5e ;
quatrième proportionnelle et linéarité de 6e (en Préparation) ; échelle de 6e (longueur réelle) ; CM ; 4e et 3e.

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Préparation, `niveauxPreparation: ["6"]`, et `niveauxAcceptes: ["6"]` pour les emprunts du bloc ? Recommandation :
   oui.
3. Erreurs prévues des 3 publiés de 5e repris (950cfa36, ade95ae4, 8a3191ce) dans ce chantier ? Recommandation : oui.
4. Échelle : écarter 24a8e2b1 et c1a54695 (sans erreur prévue, c1a54695 sans correction) et écrire A4 à la place,
   plutôt que de les compléter ? Recommandation : oui.
