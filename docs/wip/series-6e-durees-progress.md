# Chantier `series-6e-durees` — séries « Je vérifie que j'ai compris », horaires et durées (6e)

## Reprendre ici

_Mis à jour le 2026-12-15, composition proposée._

- **État** : découpage et composition proposés (page à cocher publiée), rien d'écrit en base · **Prochaine action** :
  lire la réponse de David aux 4 questions, puis phases 0 (21 modèles neufs ; erreurs prévues de 22 modèles repris)
  · **En attente de David** : validations 1 et 2 (questions ci-dessous) · **Pièges en cours** : aucun ·
  **Worktree / branche** : aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Organiser son temps : horaires et durées »**, `4d84b36f-8e75-42d5-91ed-219b241e626b`, grades
  `6`, brouillon. Chapitres de classe liés : **0**. Aucune série rattachée. Nom court du niveau : « 6e ».
- 5 points reliés : 6-156 (jours d'une année, siècle, millénaire) et 6-159 (convertir des durées) sur « Grandeurs et
  mesures › Durées › conversions » (`04611ba1`) ; 6-157 (horaire ou durée à partir des deux autres), 6-158
  (problèmes), 6-206 (calculer sur des durées) sur « … › calcul de durées » (`04cc82a4`). Troisième sous-notion de
  « Durées » (`e03bc9cc`) : « lecture de l'heure » (`22a537d4`), sans point de 6e.
- BO (`cycle-3/6-grandeurs.md`, « Le repérage dans le temps et les durées ») : automatismes (lire l'heure à la
  seconde, placer les aiguilles, unités et relations, jours d'une année, siècle, millénaire, quart et demi-heure) ;
  objectifs : calculs sur horaires et durées, problèmes, conversions. Ni démonstration, ni algorithme, ni
  approfondissement (calendriers et clepsydres : mise en perspective historique). `6-nombres.md` relie la
  numération sexagésimale à la division euclidienne.

## Inventaire (prod, publiés, 2026-12-15)

Tous publiés, aucun brouillon ; exportés et lus variation par variation (scratchpad). **Aucun Cours** (sauf
fa2e1ec0 v2, « À savoir » à choix), **aucune Méthode**, **aucune soustraction de deux durées** (663fafd3 et 0bb7a4ca
partent de deux horaires).

| Point | Modèles publiés de 6e (id8, nb de var.)                                                                                                                                                                                                                                                                |
| ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 6-156 | ffca5b4a (3, siècles, millénaires, jours d'une année)                                                                                                                                                                                                                                                  |
| 6-159 | 11 « Convertir des durées » à 1 var. (018c28a6, 0d7faf05, 5c5b5d76, b409c04c, ebdc9d34, 3e21300d, ed61b1c5, 4c1139bc, 65c32979, 35ce2472, 38ba3458) + 311bf024 (2) ; fc244fa1 (6, j, semaines, mois) ; d48bdef9 (4, avec les s) ; ee8d7130 (4, heures décimales) ; fa2e1ec0 (4, unités, quart d'heure) |
| 6-206 | de806bd6, 90aaf9dd, 7a1bce0f, 2f3b42a3, 66348f97, 75956b22 (1 chacun, « Ajouter des durées » ×3 niveaux, en cases h/min ou en réponse libre) ; 4e63215d (3, avec les s)                                                                                                                                |
| 6-157 | c98a5fc6 (4, horaire de fin, de début, après minuit) ; 663fafd3, 0bb7a4ca (1 chacun, durée d'après deux horaires)                                                                                                                                                                                      |
| 6-158 | ee82f057 (3)                                                                                                                                                                                                                                                                                           |

Doublons : 5c5b5d76 et b409c04c, ebdc9d34 et 3e21300d diffèrent par les minutes tirées (dizaines ou quelconques) ;
90aaf9dd, 2f3b42a3, 75956b22 sont les « Ajouter » de de806bd6, 7a1bce0f, 66348f97 en réponse libre.

Préparation : CM1-CM2 sous « lecture de l'heure » et « calcul de durées » (16d78592, 35ba6a94, 9e655e1a, dd81eefb,
f3f00294, 68134013, cdec9199, 99f80f5e, 2fda6db8, 57846784) ; CE1-CE2 écartés.

**Erreurs prévues** : 22 modèles retenus (Préparation comprise) ont des cases sans erreur prévue, 41 cases (liste
dans le fichier de composition, `ERREURS_A_ECRIRE`). fa2e1ec0, fc244fa1, d48bdef9, ee8d7130, 4e63215d, c98a5fc6 en
ont.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-15)

Données : [`questions/series-6e-durees-composition.py`](questions/series-6e-durees-composition.py) (séries,
modèles × quantité, variations retenues, à écrire, notes, écartés ; totaux par le script). Page à cocher par série :
https://claude.ai/artifact/J37aRN751pkGWezjJbrzXu (capacité `db`).

| Partie                      | Groupes · types                                                                                                                          | Séries | À écrire |
| --------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Convertir des durées     | Unités de durée C A · Heures, minutes et secondes M A · Heures décimales C M A · Bilan (14)                                              | 8      | 8        |
| 2. Calculer avec des durées | Ajouter et soustraire des durées C M A · Horaires et durées C M A · Problèmes d'horaires et de durées P · Bilan (17)                     | 8      | 13       |
| Préparation                 | Lire l'heure et calculer des durées au CM1 et au CM2 : 16d78592 v1 · 35ba6a94 v1 · 9e655e1a v3 · f3f00294 v2 · 2fda6db8 v2 · 68134013 v1 | 1      | 0        |

Rangement : partie 1 → « conversions », partie 2 → « calcul de durées » (bilans compris) ; chaque groupe a un nom
de groupe. 17 séries, 101 questions (script de la composition ; cartes pour 0). **21 modèles à écrire**
(`grades: ['6']`) : 4 cartes (unités, heures décimales, ajouter et soustraire, horaire et durée), 4 vrai/faux,
8 Méthodes, 1 Application (soustraire des durées), 4 Problèmes (correspondance, nuit, matinée de cours, gâteau).

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Préparation « Lire l'heure et calculer des durées au CM1 et au CM2 », `niveauxPreparation: ["CM1", "CM2"]` (lire
   l'heure et placer les aiguilles : automatismes de 6e sans point de 6e) ? Recommandation : oui.
3. Erreurs prévues des 22 modèles repris (41 cases) dans ce chantier, phase 0 à part ? Recommandation : oui.
4. Écarter les 5 doublons (90aaf9dd, 2f3b42a3, 75956b22 ; 5c5b5d76, 3e21300d) ? Recommandation : oui.

## Journal

- 2026-12-15 : chapitre retrouvé (5 points, 0 série) ; 28 modèles de 6e et 10 de CM exportés et lus ; composition et
  page publiées.
