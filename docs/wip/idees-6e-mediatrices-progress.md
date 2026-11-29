# Chantier `idees-6e-mediatrices` — idées de la rubrique « Médiatrices » (6G3) de 6e

## Reprendre ici

_Mis à jour le 2026-11-29, après #3409._

- **État** : #3409 mergée (5 variations, migration de contenu 20261129180441 jouée en prod : ed444b1d a 2
  variations, 9e90342c en a 7) ; série de relecture `scripts/series/6-relecture-idees-6e-mediatrices-publies.json`
  enregistrée en prod (96912504) · **Prochaine action** : lire les verdicts de `question_template_reviews` après la
  relecture de David, corriger, puis rubrique « publiée » et réservations levées · **En attente de David** : la
  relecture de la série dans `/dev/modeles` · **Pièges en cours** : le dépôt principal porte des modifications
  d'autres sessions (pull refusé) : journal mis à jour dans le worktree · **Worktree / branche** :
  `../ubumaths-wt-idees-6e-mediatrices-relecture`, `chore/idees-6e-mediatrices-relecture`

## Phase 0 (fiches, recommandations)

Points : 6-165 (définition), 6-166 (propriété caractéristique), 6-167 (problèmes). Rien de hors programme. Aucun
modèle neuf : des variations de deux modèles publiés, donc pas de migration de rangement ; question d'accès :
personne ne gagne d'accès (contenu de modèles).

- **F1 — Construire la médiatrice à la règle graduée et à l'équerre** (1 variation ajoutée à ed444b1d, publié,
  6-166). Chez eux (6G3B, « avec une perpendiculaire ») : placer le milieu, puis tracer la perpendiculaire. Chez
  nous : le compas seul sur papier uni, l'équerre seulement sur quadrillage. (b) papier uni,
  `outils: droite, regle, point, equerre`, `verifier: droite m = mediatrice(A, B)` (outil n° 38) ; [AB] de 4 à 8 cm
  en nombre pair de mm, oblique ou non ; consigne « avec la règle graduée et l'équerre ». Coup de pouce : « Commence
  par placer le milieu de $[AB]$. »
- **F2 — La propriété, dans les deux sens, et justifier** (3 variations ajoutées à 9e90342c, publié, 6-166).
  Chez eux (6G3B-2, 6G3C) : compléter les deux phrases ; « C appartient-il à la médiatrice ? Justifier » et
  « C est-il équidistant de A et de B ? Justifier ». Chez nous : pas de justification, pas de phrase à compléter,
  distances jamais lues sur la figure. Case choix (une raison se choisit, elle ne se tape pas).
  - (d) « Si un point est sur la médiatrice d'un segment, alors … » ou la réciproque (« Si un point est à égale
    distance des extrémités d'un segment, alors … ») : il est à égale distance des extrémités / il est sur la
    médiatrice / il est le milieu du segment / il est sur le segment. Erreurs prévues : le milieu ; la phrase de
    l'autre sens.
  - (e) Figure : [AB], CA et CB cotés au mm sur la figure (segments en tirets), égaux ou non (écart de 2 à 5 mm).
    « $C$ est-il sur la médiatrice de $[AB]$ ? » : oui, car $CA = CB$ / non, car $CA \neq CB$ / oui, car $C$ est
    au-dessus du milieu de $[AB]$. Erreur prévue : juger à l'œil.
  - (f) Figure : la médiatrice de [AB] tracée et codée, C dessus ou décalé d'au moins 6 mm. « $C$ est-il à la même
    distance de $A$ et de $B$ ? » : oui, car $C$ est sur la médiatrice de $[AB]$ / non, car $C$ n'est pas sur la
    médiatrice de $[AB]$ / on ne peut pas savoir sans mesurer. Erreur prévue : « on ne peut pas savoir ».
- **F3 — Lire une région : la médiatrice ou un demi-plan** (1 variation ajoutée à 9e90342c, 6-166). Chez eux
  (6G3C-1) : M sur la droite rouge ou dans le demi-plan grisé, signe à remplir. Chez nous : le sens inverse
  seulement (v2, distances → position). (g) figure : [AB], sa médiatrice codée, et soit le demi-plan du côté de A
  grisé, soit celui du côté de B, soit la médiatrice seule en couleur ; « $M$ est un point de la partie en
  couleur. Que peut-on dire ? » : $M$ est plus près de $A$ que de $B$ / plus près de $B$ que de $A$ / $MA = MB$.
  En mots (pas de signe à remplir), comme 9e90342c v2. Erreur prévue : le côté inversé.
- **Rien** : 6G3B-2 « la médiatrice d'un segment est … » (15f9d78b v2).
- **Outil proposé** (à `outils-manquants.md` si David le veut) :
  - **O1 — Plusieurs droites à construire et leur point d'intersection** dans une même figure à compléter :
    deux ou trois `droite m = mediatrice(…)` puis `point I = intersection(m, m')` (6G3B à plusieurs médiatrices,
    6G3B-1). Voisin du n° 98 (le triangle puis son cercle circonscrit). 6-166, 6-177.

## Journal

- 2026-11-29 : #3409 mergée ; `db:migrate` lancé par David (deux migrations en attente, la mienne et celle de
  `questions-2de`) ; contenu vérifié en prod. Série de relecture écrite et enregistrée par David
  (96912504).
- 2026-11-29 : lot écrit. Specs : ed444b1d 12/12 (+7), 9e90342c 31/31 (+23). Essai en base locale (copies
  « — essai », une par variation, vues par `pnpm voir --ordi`) : F1 palette Règle · Règle graduée · Point ·
  Équerre sur papier uni ; e, f, g lisibles ; g corrigée (contour du polygone hors de la fenêtre). Migration
  20261129180441 (contenu) générée.
- 2026-11-29 : David valide toutes les fiches (« je valide »). ed444b1d et 9e90342c réservés, outil O1 → n° 99 de
  `outils-manquants.md` (même commit sur `main`) ; modèles exportés de prod.
- 2026-11-29 : rubrique réservée (f9e8314cb4), relevé et phase 0 écrits ; page à cocher : https://claude.ai/artifact/YRuaHg8TXBMwoubNDHiP37 (collection `verdicts`).
