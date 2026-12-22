# Chantier `series-5e-volumes` — séries « Je vérifie que j'ai compris », Volumes (5e)

## Reprendre ici

_Mis à jour le 2026-12-22 : découpage et composition proposés._

- **État** : chapitre lu, inventaire fait, page unique (découpage + composition) créée · **Prochaine action** : après
  le « oui » de David, phase 0 du lot (29 modèles neufs, 7 publiés à compléter) · **En attente de David** : les 4
  questions ci-dessous · **Pièges** : aucun chapitre de classe lié au modèle ; « disque » est sous « Aires », pas sous
  « Volumes » · **Worktree** : aucun (à ouvrir au premier fichier hors `docs/`).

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

## Journal

- 2026-12-22 : chapitre retrouvé, 9 points relevés, inventaire ; page unique créée ; validation demandée.
