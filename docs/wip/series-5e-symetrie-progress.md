# Chantier `series-5e-symetrie` — séries « Je vérifie que j'ai compris », Symétrie centrale (5e)

## Reprendre ici

_Mis à jour le 2026-12-19, découpage et composition proposés._

- **État** : découpage + composition proposés (validations 1 et 2 réunies), page à cocher en artefact · **Prochaine
  action** : réponse de David, puis phase 0 du lot (19 modèles neufs + erreurs prévues de 3 publiés) · **En attente de
  David** : les 4 questions ci-dessous · **Pièges** : 0 chapitre de classe lié ; « Angles » et « perpendiculaires et
  parallèles » sans nœud commun (bilan de la partie 2) · **Worktree** : aucun (journal sur `main`).

---

Skill `series-chapitre`, niveau `5`, chapitre 3 du [journal d'année](cinquieme-progress.md).

## Chapitre (prod, lecture seule, 2026-12-19)

- Modèle de chapitre **« Faire un demi-tour : la symétrie centrale »**, `c1265c44-be1d-4490-830d-7f29c7c9dfe7`,
  grades `5`, `draft`, six sections dont « Préparation ». Chapitres de classe liés : **0**. Aucune série rattachée.
- 4 points reliés. Arbre (`curriculum_points.node_id`) : 5-054 (définir le demi-tour), 5-055 (propriétés) →
  « Symétrie centrale » (notion, sous Géométrie) ; 5-056 (angles de l'équerre, automatisme) → « Angles » (notion,
  sous Grandeurs et mesures) ; 5-057 (alternes-internes, correspondants) → « perpendiculaires et parallèles »
  (sous-notion de Figures planes, Géométrie).
- BO : ni démonstration, ni algorithme, ni approfondissement ; prolongements historiques (rosaces, Euclide I.27).
  Automatismes des angles (adjacents, opposés par le sommet, supplémentaires) et de la symétrie axiale → Préparation.

## Inventaire (prod, publiés, 2026-12-19)

6 modèles de 5e publiés, lus variation par variation (export dans le scratchpad) ; rien de 4e ni 3e sur ces nœuds.
**Aucune Méthode** ; Cours : seulement deux choix (017b381a v0, ddf4a07c v2).

| Point | Modèles publiés (id8)                                                                             |
| ----- | ------------------------------------------------------------------------------------------------- |
| 5-054 | 017b381a (définition, choix ; reconnaître parmi 4 points), 0d4760f8 (placer, figure, au compas)   |
| 5-055 | b05fcd29 (longueur, angle conservés ; droite image parallèle)                                     |
| 5-056 | ddf4a07c (angles égaux d'une équerre, troisième angle, quelle équerre)                            |
| 5-057 | a69eb7f7 (angle égal, parallèles ou non, v2 triangle), aac77fdb (reconnaître, 6 positions tirées) |

**Erreurs prévues** (`question:specs --file`, 6/6 code 0, specs vertes) : sans erreur prévue sur une case à saisie :
a69eb7f7 v0 · b05fcd29 v0, v1 · ddf4a07c v0, v1. a69eb7f7 v2 écartée : somme des angles d'un triangle (ch. 6).

Préparation (6e) : d5e7c9f6, 4855cf55, 9e83ea34, ec5f54a1, e9b966de, a12524c2 (symétrie axiale) ; 9afeabba,
c8741112, 816e2b9a (angles).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-19)

Données : [`questions/series-5e-symetrie-composition.py`](questions/series-5e-symetrie-composition.py) (totaux par
script). Page à cocher : https://claude.ai/artifact/FYNMDJ4wc6oZcJZXAC2QLK (capacité `db`).

| Partie                  | Groupes (rangement) · types                                                                                                                                                              | Séries | À écrire |
| ----------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. La symétrie centrale | Le symétrique d'un point (Symétrie centrale) C M A · Ce que conserve la symétrie centrale (Symétrie centrale) C M A · Centre de symétrie d'une figure (Symétrie centrale) P · Bilan (13) | 8      | 11       |
| 2. Angles et parallèles | Les angles de l'équerre (Angles) C A · Angles alternes-internes et correspondants (perpendiculaires et parallèles) C M A P · Bilan (11, rangé sous « perpendiculaires et parallèles »)   | 7      | 8        |
| Préparation             | Symétrie axiale et angles en 6e : d5e7c9f6 (carte), 4855cf55, 9e83ea34 (v0), ec5f54a1 (carte), e9b966de ×2 (v0, v2), a12524c2, 9afeabba (carte), c8741112 ×2 (v1, v2), 816e2b9a (v1)     | 1      | 0        |

15 séries typées + 1 de Préparation, **70 questions** dans le bloc (compte du script), plus 4 cartes ; **19 modèles
à écrire** (`grades: ['5']`) : 4 cartes (symétrique d'un point, ce que conserve la symétrie centrale, angles de
l'équerre, alternes-internes et correspondants), 3 vrai/faux, 6 Méthodes, 4 Applications (longueurs et milieu ;
rayon, périmètre, aire de l'image ; accoler deux angles d'équerre ; angle supplémentaire), 2 Problèmes (centre de
symétrie ; parallèles en situation).

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Bilan de la partie 2 rangé sous « perpendiculaires et parallèles » (« Angles » est sous Grandeurs et mesures :
   pas de nœud commun) ? Recommandation : oui (autre choix : la série « Les angles de l'équerre » dans la partie 1,
   peu naturel).
3. Problèmes « Centre de symétrie d'une figure » (le BO ne nomme pas le centre de symétrie) : on le garde ?
   Recommandation : oui (seuls Problèmes de la partie 1).
4. Préparation « Symétrie axiale et angles en 6e », `niveauxPreparation: ["6"]` ; erreurs prévues des 3 publiés
   repris dans ce chantier ? Recommandation : oui aux deux.
