---
title: Lot d'écarts tests-instables-3 (L275)
date: 2026-12-26
status: clos (sans code, déjà corrigé par #4607)
---

# Lot tests-instables-3

## Reprendre ici

- **État** : lot clos sans code. L275 était déjà corrigé par #4607 (L266) et est barré au registre.
- **Prochaine action** : aucune.
- **En attente de David** : rien.
- **Pièges** : le numéro de ligne d'un échec de CI se lit dans le fichier **du commit joué**, pas
  dans celui d'aujourd'hui.

## Journal

### 2026-12-26

- **L'issue #4573 et L275 désignaient la mauvaise attente.** Le passage rouge (run 51683385430,
  commit `8691881954`) échoue ligne 195. Dans le fichier de ce commit, c'est la **première**
  attente de K7-N3 : l'historique, après `f(x)=2x+3` puis Entrée. La question « Remplacer f ? »
  est attendue plus bas, ligne 203 : le test n'y est jamais arrivé.
- **Cause : celle de L266.** Entrée tapée avant le vrai focus de MathLive part dans la page. Le
  commit joué ne contenait pas #4607, mergée le lendemain.
- **Preuve**, K7-N3 joué 60 fois en local, à vitesse normale :
  - test du commit rouge : 7 échecs sur 60 ; le détail affiché donne « attente trop longue » en
    195:18, comme en CI ;
  - test actuel (`readyField` attend le vrai focus) : 0 échec sur 60, seconde saisie comprise.
- Ni la calculatrice ni l'attente de 10 s n'ont été touchées.
