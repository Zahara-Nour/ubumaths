# Chantier `idees-6e-distances`

## Reprendre ici

_Mis à jour le 2026-11-29, avant toute PR._

- **État** : lot écrit et commité sur la branche (pas de PR) : 6 variations ajoutées à f06e45e8, 5f2c283f,
  f521ccf8 (`docs/wip/questions/idees-6e-distances-publies.py`) et 3 modèles neufs N1 à N3
  (`idees-6e-distances-neufs.py`). Simulation, `question:specs` et sonde des figures verts.
- **Prochaine action** : relire le lot dans le code ; essai en base locale (aperçu à l'écran, choix de
  figures sur téléphone, virgule des décimaux de F2) ; revue ; PR.
- **En attente de David** : rien avant la PR ; ensuite `create-questions --publier` des brouillons N1 à N3.
- **Pièges en cours** : à la relecture, vérifier qu'aucun leurre de N1 n'est un rectangle bien codé
  autrement (côtés opposés codés) ; erreurs prévues de f521ccf8 indice 3 imprécises (« −1 » pour une lettre sans axe ;
  message « demi-tour » aussi pour 3 sur une lettre à un axe), à resserrer ; équilibre de F2 un peu en
  défaveur de « quelconque » ; N3 au point 6-180 (rubrique 6G7) ; priorité des outils 85, 86 non tranchée.
- **Worktree / branche** : `../ubumaths-wt-idees-6e-distances`, `docs/idees-6e-distances`.

Page à cocher : https://claude.ai/artifact/999uMVftBBwPc7oxQ1rSrS (Oui / Non / Autrement + note, collection `verdicts`).

## Phase 0 (2026-11-29)

Fiches (détail sur la page à cocher et dans le relevé) :

| Fiche | Idée                                                         | Recommandation               | Point            |
| ----- | ------------------------------------------------------------ | ---------------------------- | ---------------- |
| F1    | Peut-on placer J ? longueurs tirées, sans Oui / Non          | 2 variations de f06e45e8     | 6-173            |
| F2    | Nature d'un triangle d'après ses longueurs (et conversions)  | 2 variations de 5f2c283f     | CM2-092          |
| F3    | Axes de symétrie des lettres et des chiffres                 | 2 variations de f521ccf8     | CM1-106          |
| N1    | Choisir la figure bien nommée et bien codée                  | nouveau modèle, 3 variations | CM2-088 (CM2, 6) |
| N2    | Droite, segment, demi-droite : notations                     | nouveau modèle, 3 variations | CM2-088 (CM2, 6) |
| N3    | Reconnaître deux figures symétriques                         | nouveau modèle, 2 variations | 6-180            |
| O1    | Tracer une demi-droite avec une droite, point sous condition | `outils-manquants.md`        | CM2-095          |
| O2    | Poser les codes et les noms des sommets                      | `outils-manquants.md`        | CM1-098, CM2-088 |
| R     | Placer J au compas (déjà f06e45e8 v1, v5) ; panneaux, Lego   | rien                         | —                |

Question d'accès : personne ne gagne d'accès (rangement de modèles, variations de modèles publiés).

## Journal

- 2026-11-29 : rubrique réservée sur `main` (7aa2a4d71f). Les 6 exercices 6G1 lus dans la copie locale ;
  nos modèles relevés en prod (6-160, 6-161, 6-164, 6-173, CM1-098 à CM2-095, CE2-072, CM1-106, 6-179,
  6-180). Page à cocher publiée.
- 2026-11-29 : David répond « je te suis » à la page à cocher (vide) : toutes les fiches acceptées
  telles que recommandées. Réservations et outils 85, 86 sur `main` (a3fd0a0b6e ; lien du journal
  remplacé par du texte par une autre session, ad48ba92b1, la garde des liens refusant un journal absent
  de `main`). Export de prod des trois modèles publiés dans `scripts/questions/idees-6e-distances-publies/`.
- 2026-11-29 : lot écrit par deux agents, vérifié de nouveau par la session : neufs 21, 20, 14 specs,
  publiés f06e45e8 8 var. / 41 specs, 5f2c283f 5 / 27, f521ccf8 5 / 23, tous « importable ».
  `sonde-figures` ne voit pas les figures d'un choix : sondées à part par les agents, 0 problème.
- 2026-11-29 : index de `docs/wip/outils-manquants.md` du dépôt principal remis sur HEAD (demande de David
  par la session « outils » ; disque = HEAD, lignes 85 et 86 présentes).
- 2026-11-29 : David valide mes recommandations (« ok ») : brouillons des agents supprimés ; carré juste
  = 4 angles droits + 4 côtés codés, rectangle juste = 4 angles droits sans traits, copie « tournée » de
  N3 = demi-tour ; trou de `sonde-figures` ajouté à `outils-manquants.md` (n° 87, 6a38c9dedd), non corrigé
  dans cette PR.
