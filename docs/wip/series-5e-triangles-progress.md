# Chantier `series-5e-triangles` — séries « Je vérifie que j'ai compris », Triangles (5e)

## Reprendre ici

_Mis à jour le 2026-12-19 : composition validée._

- **État** : composition validée (2026-12-19) · **Prochaine action** : phase 0 du lot
  (33 modèles neufs + erreurs prévues de 6 publiés) · **En attente de David** :
  phase 0 du lot, à venir · **Pièges** : 6bf0a792 porte `intent: proof` mais va
  en Applications ; la 6e a déjà un chapitre Triangles complet, la 5e n'en reprend qu'une question par idée ·
  **Worktree** : aucun (journal sur `main`).

---

Skill `series-chapitre`, niveau `5`, chapitre 6 du [journal d'année](cinquieme-progress.md).

## Chapitre (prod, lecture seule, 2026-12-19)

- Modèle de chapitre **« Prouver avec les angles : les triangles »**, `d54c9a30-cf75-4da0-9823-438ebad11eb3`, grades
  `5`, `draft`, six sections dont « Préparation ». Chapitres de classe liés : **0**. Aucune série rattachée.
- 14 points reliés. Arbre (`curriculum_points.node_id`) : 5-058, 5-130, 5-059, 5-060, 5-062, 5-131, 5-063, 5-064,
  5-132, 5-065, 5-066 → « triangles » (`892e4d01`, sous-notion de Figures planes, Géométrie) ; 5-061 → « triangle
  quelconque » (`c686ea35`, sous Aires, Grandeurs et mesures) ; 5-105 → « Variables et instructions » (`506c3771`) ;
  5-106 → « boucle bornée » (`62ad4a4b`), tous deux sous Algorithmique. Aucun nœud commun entre « triangles » et
  « triangle quelconque » (deux branches).
- BO : **deux démonstrations** (5-130 somme des angles, 5-065 médiane et aires) ; automatismes : reconnaître un
  triangle codé, troisième angle, médiatrice et cercle circonscrit ; prolongements historiques et culturels
  seulement (droite d'Euler, ogives, rosaces), pas d'approfondissement.

## Inventaire (prod, publiés, 2026-12-19)

Export dans le scratchpad, lus variation par variation ; `question:specs --file` : 15/15 modèles de 5e code 0, specs
vertes.

| Point        | 5e (publiés)                                                                    |
| ------------ | ------------------------------------------------------------------------------- |
| 5-058        | 6bf0a792 (troisième angle, 5 var., `intent: proof` à tort)                      |
| 5-130, 5-065 | — (démonstrations)                                                              |
| 5-059        | — (6e : f06e45e8, b9060b9c, 6e7cab1e, 74faa0b3, f4f9235d, ec60179c…)            |
| 5-060        | 0b7c4059 (cercle circonscrit d'un triangle rectangle ou isocèle)                |
| 5-061        | 72ac333e, f3ae46e9 (aire), 4a1e0767 (base), 91c0f9a0 (hauteur), d006d936 (côté) |
| 5-062, 5-131 | 80bfd3d6 (reconnaître), 9dc37ad2 (tracer)                                       |
| 5-063        | 2b80162e                                                                        |
| 5-064, 5-132 | 500804ed, 28cbee57                                                              |
| 5-066        | d8991c01                                                                        |
| 5-105, 5-106 | 7cb0e200, 51636342 (tortue : carrés, rectangles, escaliers ; aucun triangle)    |

**Aucun Cours ni Méthode de 5e.** La 6e a un chapitre Triangles complet (4 cartes, 4 vrai/faux, 11 Méthodes,
4 Problèmes : somme des angles, triangles particuliers, construction, médiatrices). 2de et 4e : niveaux suivants.

**Erreurs prévues manquantes** (cases à saisie) : 6bf0a792 v0–v4 · 0b7c4059 v1 · d8991c01 v0 · 4a1e0767, 91c0f9a0,
d006d936 v0–v6.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-19)

Données : [`questions/series-5e-triangles-composition.py`](questions/series-5e-triangles-composition.py) (totaux par
script). Page à cocher : https://claude.ai/artifact/SVNg6SWtQcHvkFSaZP3APG (capacité `db`).

| Partie                                      | Groupes · types                                                                                                                                                                                 | Séries | À écrire |
| ------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Les angles d'un triangle                 | Somme des angles C M A P · Démontrer la somme des angles D · Construire un triangle C M A · Tracer un triangle avec un programme Alg · Bilan (10) ; tous « triangles »                          | 10     | 13       |
| 2. Hauteurs, médianes et cercle circonscrit | Hauteurs C M A · Médianes C M A · Triangles particuliers C M A P · Bilan (12) ; tous « triangles »                                                                                              | 11     | 13       |
| 3. L'aire d'un triangle                     | Aire d'un triangle C M A P (« triangle quelconque ») · Une médiane partage l'aire en deux D (« triangles ») · Bilan (8, « triangle quelconque »)                                                | 6      | 7        |
| Préparation                                 | Médiatrice, milieu, perpendiculaire et aire du rectangle en 6e : 050cfad9 v0, 7b64a012, 3ec74bbc v1, 66b4d4ed, 2f8cec2b, 15f9d78b v1, 9e90342c v3, 5969f1a7, ec11ca90 v0, 1cc0d48a, 6aef6255 ×2 | 1      | 0        |

27 séries typées + 1 de Préparation, **134 questions + 7 cartes** dans le bloc (compte du script) ; Préparation 8
questions + 4 cartes. **33 modèles à écrire** (`grades: ['5']`) : 5 cartes, 5 vrai/faux, 7 Méthodes, 5
Démonstrations, 3 Algorithmes (tortue), 2 Applications, 6 Problèmes. Empruntés à la 6e dans le bloc : 2 cartes et
1 vrai/faux (somme des angles), 3 Méthodes (troisième angle, isocèle, rectangle), 7a3e2bc9 v3, v4, 9c4db29c ;
construction : b9060b9c, 6e7cab1e v2, 74faa0b3, f4f9235d, ec60179c, f06e45e8 (v1, v2, v4, v5, v7).

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Somme des angles et construction : déjà tout un chapitre en 6e. Emprunter ses modèles (une question par idée) et
   n'écrire que ce que la 5e ajoute (démonstration, angles et parallèles, données partielles) ? Recommandation : oui.
3. Algorithmes : 3 modèles tortue neufs sur le triangle (5-105, 5-106) plutôt que les tortues de 5e existantes
   (carrés, escaliers) ? Recommandation : oui.
4. Préparation « Médiatrice, milieu, perpendiculaire et aire du rectangle en 6e », `niveauxPreparation: ["6", "CM2",
"CM1"]`, et `niveauxAcceptes: ["6"]` pour les emprunts du bloc ? Recommandation : oui.
5. Erreurs prévues des 6 publiés repris (6bf0a792, 0b7c4059, d8991c01, 4a1e0767, 91c0f9a0, d006d936), et retrait de
   l'`intent: proof` de 6bf0a792 (c'est une application), dans ce chantier ? Recommandation : oui.

### Réponse de David (2026-12-19)

« oui », en réponse au message qui reprenait la composition et les cinq recommandations : composition validée ;
**2. oui** (emprunts de 6e, une question par idée) ; **3. oui** (3 tortues neuves sur le triangle) ; **4. oui**
(`niveauxPreparation: ["6", "CM2", "CM1"]`, `niveauxAcceptes: ["6"]`) ; **5. oui** (erreurs prévues des 6 publiés,
`intent: proof` retiré de 6bf0a792). Page à cocher : aucun verdict enregistré.
