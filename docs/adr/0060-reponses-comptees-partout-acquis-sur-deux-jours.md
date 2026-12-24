# 0060 — Toute réponse compte ; un acquis se prouve sur deux jours

- **Statut** : acceptée — mise en œuvre par le chantier `regles-reponses` (journal :
  [`docs/archive/wip/regles-reponses-progress.md`](../archive/wip/regles-reponses-progress.md))
- **Date** : 2026-12-23 · **Décidée par** : David
- **Remplace** : [ADR 0016](0016-auto-evaluation-meilleur-resultat-du-jour.md) (le meilleur résultat du jour)

## Contexte

Un élève répond à des modèles de questions à beaucoup d'endroits : séries, contrôles, révisions, jeux de
classe, Descente, récréation. Les Comptes de Mère Ubu n'enregistrent rien, « Revoir » non plus. Et trois
règles différentes traitent plusieurs réponses le même jour : la dernière du jour (séries d'un chapitre),
les 3 ou 5 dernières sans regarder le jour (suivi d'un point), le meilleur du jour ou chaque réponse
(révisions, selon l'endroit).

L'ADR 0016 voulait empêcher un élève de repousser une question en se déclarant juste plusieurs fois.
Depuis la correction de l'algorithme (2026-11-15), répéter « Réussi » le même jour ne repousse plus rien. Mesuré sur
une question revue à 46 jours : juste une fois ou dix fois, 163 jours ; ratée puis juste, 3 jours, contre
163 avec « le meilleur du jour ».

## Décision

Le jour même, on apprend ; c'est un autre jour qu'on montre qu'on sait.

- **Enregistrer** : toute réponse d'un élève connecté à un modèle est enregistrée, juste ou fausse, où
  qu'elle soit donnée, **récréation comprise** (remplace « la récréation ne compte pas comme du travail »,
  2026-12-19).
- **Acquis** (série d'un chapitre et point du programme) : pour chaque modèle, la **dernière réponse du
  jour** (heure de Paris) ; il faut des réussites sur **deux jours différents**. Les autres conditions
  d'un point restent (deux modèles différents, ou cinq réussites, sans échecs récents).
- **Point « à remédier »** : au moins deux échecs parmi les dernières réponses (3 ou 5 selon le point),
  **chacune comptée**, sauf un échec **rattrapé le même jour** sur le même modèle.
- **Révisions** : **chaque réponse compte**, partout, auto-évaluation comprise.
- Les points déjà acquis en un seul jour sont **recalculés**.

## Écarté

- **Seul le premier essai compte** : refusé par David.
- **Le meilleur du jour pour les révisions** : une question oubliée, refaite juste après avoir lu la
  correction, ne reviendrait que cinq mois plus tard.
- **« À remédier » sur les seuls résultats de jour** : trois échecs le même soir n'en feraient plus qu'un ;
  en prod, 89 points signalés tomberaient à 16, et l'élève bloqué ne se verrait plus.
- **Garder acquis les points d'avant** : il faudrait une exception dans un calcul refait à chaque réponse.

## Conséquences

- 13 des 16 points acquis en prod (7 élèves, 2026-12-23) cessent de l'être jusqu'à une réussite un autre jour.
- Un élève qui se trompe le matin et réussit le soir revoit la question plus tôt ; sa journée reste réussie
  pour les acquis.
- Un Mathou ne doit pas s'endormir pour un point réussi un seul jour : la règle du « point perdu » change aussi.
