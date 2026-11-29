# Chantier `idees-6e-distances`

## Reprendre ici

_Mis à jour le 2026-11-29, avant toute PR._

- **État** : phase 0 validée par David (« je te suis », 2026-11-29 : toutes les fiches selon la
  recommandation). Lot en cours d'écriture : `docs/wip/questions/idees-6e-distances-publies.py`
  (F1 à F3) et `idees-6e-distances-neufs.py` (N1 à N3). Outils 85 et 86 ajoutés à
  `outils-manquants.md` ; f06e45e8, 5f2c283f, f521ccf8 réservés (sur `main`).
- **Prochaine action** : deux agents écrivaient le lot (scripts `.py` ci-dessus, JSON dans
  `scripts/questions/idees-6e-distances-{publies,neufs}/`) au moment du /clear : vérifier que les fichiers
  existent et sont complets (sinon reprendre l'écriture), les relire dans le code, relancer
  `create-questions` (simulation), `sonde-figures`, `question:specs --apercu 5`, essai en base locale, puis PR.
- **En attente de David** : rien pour l'instant ; ensuite `create-questions --publier` des brouillons.
- **Pièges en cours** : N3 est au point 6-180, que la session de la rubrique 6G7 voudra peut-être aussi ;
  priorité des outils 85 et 86 non tranchée.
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
