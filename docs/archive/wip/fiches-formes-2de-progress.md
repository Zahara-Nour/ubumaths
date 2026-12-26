---
title: Fiches de la revue de Seconde qui attendaient un outil (formes et messages)
date: 2026-11-28
status: clos (relu et validé par David le 2026-11-29)
---

# Fiches `fiches-formes-2de` : les fiches qui attendaient un outil

## Reprendre ici

_Mis à jour le 2026-11-29, à la clôture (#3356)._

- **État** : **chantier clos**. Les 6 modèles sont en prod (#3345), relus dans `/dev/modeles`
  (série `2d31a751-d8da-490f-b1cb-93dbae613717`, #3356) et validés par David.
- **Prochaine action** : aucune. Reste hors chantier : c2-07-0 attend l'outil n° 77
  (`docs/wip/outils-manquants.md`).
- **Pièges versés** dans `docs/pratiques/couvrir-un-niveau.md` § 9 (motif `m:number`, gras dans un message).
- **Worktree / branche** : aucun.

## Origine

Revue de la forme du lot « nombres et calculs » de Seconde, passe 2
([journal archivé](idees-format/idees-format-progress.md), § « Passe 2 tranchée »,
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

### 2026-11-29 — phase 0 et lot

**Essai avant les questions** (sonde du statut et du message lu par l'élève) :

- c1-03 : la case passe à un motif sans rien casser (16 specs d'origine vertes), à condition de
  fixer la base du tirage dans le motif (`(-{{a}})^n:integer`, `{{a}}^n:integer & lt(0)`) :
  sinon `(−4)²` passe pour une puissance de (−2), `2⁻⁴` pour une puissance de 4.
- c1-07 : le motif de la fiche (`m & gte(1) & lt(10) * 10^n:integer`) refuse aussi `5,2 × 10⁻⁴` ;
  il faut `m:number`. Avec lui, 23 specs vertes.
- b-12 : `primeFactorsPowers` met `2 × 2 × 3 × 7` à ½ point (2 specs de prod changent) ; le réglage
  « produits » rallumé ne change aucune spec.
- a-05 : `|x − 5|`, `|5 − x|`, `|−x + 5|` justes ; `|x + 5|`, `x − 5`, `−|x − 5|` faux.

**Phase 0 tranchée** (David : « je te suis », mes recommandations) :

1. c1-03, `3²` pour (−3)² : l'erreur prévue « Tu as perdu le signe » garde la main (elle passe
   avant le message de forme) ; le message de la fiche se lit sur `9`, `4²`, `(−4)²`.
2. c1-03 v2 : message « C'est égal, mais on demande une puissance de 5 avec un exposant négatif :
   1/aⁿ = a⁻ⁿ. »
3. b-12 : `primeFactorsPowers` (½ point et message de regroupement), les 2 specs de prod suivent.
4. b-12 : réglage « produits » rallumé (`options` gardé, `constraints` vide : retirer le champ
   effacerait la prod, la migration le refuse).

**Lot** (script de scratchpad, pas de fichier de lot) :

- Messages des fiches écrits pour un tirage précis (`2 + 7/5`) : chacun devient **une erreur prévue
  de même valeur** au texte de la fiche (`{{eval:q-1}} + (r+d)/d`, `b × (q−1) + (r+b)`) plus **un
  message de forme général** pour les autres écritures (`17/5`, `3,4`, `157`, `12 × 14 − 11`).
- a-05 v6 (nouvelle) : distance entre x et ±c, trois erreurs prévues (signe, valeur absolue
  oubliée, `|x| − c`).
- Gras retiré des messages de forme : `**plus petite que $1$**` s'affichait avec ses étoiles
  (vu à l'écran). Migration b régénérée (`…071936`) ; base locale remise par le bloc de retour de
  l'ancienne (`…071406`, jamais poussée) puis `db:a-jour`.
- `question:specs` verts (6 modèles) ; `migrations-contenu-publie` vert ; `check:incremental` 0.
- Vu à l'écran (base locale, aperçu admin) : 9 cas de `e2e/verifs/fiches-formes-2de.spec.ts`, en
  clair et en sombre (virgule décimale du message de c1-07, parenthèses de (−3), ½ point de b-12).

### 2026-11-29 — merge et prod

#3345 mergée (CI verte). `db:migrate` lancé par David (seules ces 3 migrations attendaient).
`migration-contenu.ts` après coup : les 6 modèles « inchangé ». Série de relecture écrite,
simulation verte.

### 2026-11-29 — relecture et clôture

Série de relecture enregistrée par David (`--publier`), id commité par #3356. Relecture dans
`/dev/modeles` : David « je valide » pour les 6 modèles. Verdicts non comptés en base (MCP Supabase
sans jeton dans cette session). Pièges versés dans `couvrir-un-niveau.md` § 9 ; journal archivé.
