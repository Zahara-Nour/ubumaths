# Chantier `idees-6e-distances`

## Reprendre ici

_Mis à jour le 2026-11-29, PR des migrations en cours._

- **État** : brouillons N1 à N3 publiés en prod par David (ids 050cfad9, 7685b599, 5110b71f, commités) ;
  migrations générées : rangement des neufs (20261129095002) et contenu des publiés (20261129095008),
  tests d'intégration des fixtures verts.
- **Prochaine action** : `security-auditor`, PR, `check:migrations --pr`, merge, `db:migrate` (4 conditions),
  vérification en prod ; puis relecture dans `/dev/modeles` (brouillons `?point=CM2-088`, `?point=6-180`,
  série de relecture pour les publiés) et `publier-lot.ts`.
- **En attente de David** : rien avant le `db:migrate` ; ensuite la relecture dans `/dev/modeles`.
- **Pièges en cours** : un dessin dans un choix est plafonné à 12rem de haut (`taille: petite` y garde les
  noms lisibles) ; équilibre de F2 un peu en défaveur de « quelconque », gardé ; outils 85, 86 non tranchés.
- **Worktree / branche** : `../ubumaths-wt-idees-6e-distances-rangement`, `feat/idees-6e-distances-rangement`.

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
- 2026-11-29 : relecture du lot. Leurres de N1 vérifiés : aucun n'est la figure demandée bien codée
  (le rectangle codé « côtés opposés » n'apparaît que comme leurre du carré, sans angle droit dans la
  question du rectangle). f521ccf8 indice 3 : erreurs prévues choisies selon le nombre d'axes z
  (0 → 1, 2, 3 ; 1 → 2, 0, 3 ; 2 → 3, 1, 4), messages résolus selon z, plus de « −1 » ; 13 specs.
  Essai en base locale : copies des trois publiés en brouillons homonymes « (essai local) » (un modèle
  publié n'est pas réécrit par le script), aperçus `pnpm voir` sans erreur. N1 en `taille: grande` :
  noms des sommets illisibles dans un choix → `taille: petite` pour N1 et N3.
- 2026-11-29 : #3357 mergée. David publie les brouillons N1 à N3 en prod ; ids commités. Migrations
  générées (rangement des neufs : CM2-088 ×2, 6-180 ; contenu des publiés : +2 variations chacun),
  fixtures rejouées vertes en local.
