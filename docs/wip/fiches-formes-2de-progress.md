---
title: Fiches de la revue de Seconde qui attendaient un outil (formes et messages)
date: 2026-11-28
status: préparé, pas commencé
---

# Fiches `fiches-formes-2de` : les fiches qui attendaient un outil

## Reprendre ici

_Mis à jour le 2026-11-28, à l'ouverture (rien de fait)._

- **État** : chantier préparé. Les 6 fiches sont validées par David (passe 2, 2026-11-28) et leurs
  outils sont livrés (n° 75 #3329, n° 76 #3337, n° 79 #3331).
- **Prochaine action** : phase 0 courte (§ « Points à trancher »), puis un seul lot : JSON des 6
  modèles, specs, migration de contenu, relecture dans `/dev/modeles`.
- **En attente de David** : les réponses de la phase 0.
- **Pièges en cours** : modèles publiés en prod → migration de contenu, les specs déjà en prod
  restent vertes ; une erreur prévue de même valeur ne se lit que si l'élève l'écrit telle quelle.
- **Worktree / branche** : aucun. À créer : `ubumaths-wt-fiches-formes-2de`, `feat/fiches-formes-2de`.

## Origine

Revue de la forme du lot « nombres et calculs » de Seconde, passe 2
([journal archivé](../archive/wip/idees-format/idees-format-progress.md), § « Passe 2 tranchée »,
2026-11-28). Huit fiches attendaient un outil. Six outils sont livrés ; c2-07-0 attend encore le
n° 77 (« sans racine au dénominateur », `outils-manquants.md`), et a-01-0 a été traitée par
l'outil n° 78, trouvé déjà livré.

La page à cocher de la revue garde le texte complet des fiches :
https://claude.ai/artifact/NzDUsxMUyjn8Ke1rSJf2Af (fiches `b-04-entier-plus-fraction-1`, etc.).

Méthode : celle des sessions de modèles (skill `idees-rubrique`, étapes « appliquer » et
« relecture »), comme la passe 2 appliquée (`7647e8c3c2`).

## Les 6 fiches

Fichiers sous `scripts/questions/`. Variations numérotées à partir de v0, comme dans les JSON.

| Fiche   | Modèle (fichier)                                | Outil                         | Ce qu'il faut faire                                                                                                                                                                                                                                |
| ------- | ----------------------------------------------- | ----------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| b-04-1  | `2de-nombres-b/04-entier-plus-fraction`         | n° 75 (message de forme)      | v3 à v5 (une case, motif `e + p/w`, p < w) : ajouter un `message` au motif. Exemple de la fiche : `2 + 7/5` → « 7/5 n'est pas plus petite que 1 : il reste encore un entier dedans. »                                                              |
| b-10-1  | `2de-nombres-b/10-division-euclidienne`         | n° 75                         | v3 (une case, motif `b×k + r`, r < b) : ajouter un `message`. Exemple : `12 × 12 + 13` → « 13 est plus grand que 12 : tu peux encore faire un paquet de 12. »                                                                                      |
| c1-03-1 | `2de-nombres-c1/03-notation-puissance`          | n° 75                         | v1, v2 (base nommée dans la consigne, faite en passe 2) : message propre à la mauvaise forme. Exemple : `3²` pour (−3)×(−3) → « C'est égal, mais on demande une puissance de (−3) : chaque facteur vaut −3. »                                      |
| c1-07-0 | `2de-nombres-c1/07-ecriture-scientifique`       | n° 75                         | v0 : message de forme. Exemple : `52×10⁻⁵` → « C'est égal, mais le nombre devant 10ⁿ doit être compris entre 1 et 10 : 5,2×10⁻⁴. » Motif vérifié dans la fiche : `m & gte(1) & lt(10) * 10^n:integer`.                                             |
| b-12-1  | `2de-nombres-b/12-nombre-premier-decomposition` | n° 76 (facteurs premiers)     | v3, v4 (une case, faites en passe 2 par la forme de la réponse attendue et le réglage « produits » coupé pour tout le modèle) : passer à la forme `primeFactorsPowers` (ou `primeFactors`), qui coupe la remarque « produits » pour sa case seule. |
| a-05-2  | `2de-nombres-a/05-distance-entre-deux-nombres`  | n° 79 (\|a − b\| = \|b − a\|) | Nouvelle variation : « Écris, avec une valeur absolue, la distance entre x et 5. » \|x − 5\| et \|5 − x\| justes.                                                                                                                                  |

Rien à refaire sur les erreurs prévues de b-04 et b-10 : celles de même valeur (« fraction ≥ 1 »,
« reste ≥ diviseur ») deviennent le message de la forme ; celles de valeur différente restent.

## Points à trancher (phase 0)

1. **c1-03 v1, v2 et c1-07 v0** : leur case est jugée sur l'écriture exacte, pas par un motif. Le
   message du n° 75 se pose sur un motif. Passer ces cases à un motif (`(−a)^n:integer`,
   `a^n:integer & lt(0)`, `m & gte(1) & lt(10) * 10^n:integer`) en vérifiant que les réponses
   justes d'aujourd'hui restent justes ? À essayer avant de poser la question.
2. **b-12** : après le passage à `primeFactorsPowers`, rallumer le réglage « produits » du modèle
   (il ne servait qu'à v3, v4) ? Les specs déjà en prod doivent rester vertes. La consigne
   de v3, v4 dit « Écris un facteur qui se répète **avec une puissance** » : donc
   `primeFactorsPowers` (2 × 2 × 3 × 7 à ½ point, avec le message de regroupement), sauf avis contraire.
3. **Textes des messages** : ceux des fiches, tels quels, sauf avis contraire.

## Journal

### 2026-11-28 — préparation

Chantier ouvert à la demande de David (« On va clôturer, prépare le chantier pour les fiches de
reprendre »), à la clôture du lot `formes-messages`. Relevé : statut et variations des 6 JSON lus
sur `main` ; contenu des fiches tiré de la page à cocher.
