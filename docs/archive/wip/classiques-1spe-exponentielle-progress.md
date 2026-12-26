---
title: Grands classiques — la fonction exponentielle, 1re spécialité
date: 2026-12-24
status: fini (2026-12-25)
---

# Chantier classiques-1spe-exponentielle

## Reprendre ici

_Clos le 2026-12-25._

- **État** : fini. Contenu mergé par #4571, écrit en prod par David le 2026-12-25 : « Grands classiques »
  `61326d4f-e648-47bc-8cc0-92c52a4e86aa` et « Pour aller plus loin » `94f717ef-6bef-4bc0-80d6-87c2abb8536e`, en brouillon.
- **Contrôle en prod** : 9 exercices, 4 sections, niveaux, thèmes et points conformes, 2 tags posés ; 8 PDF sans débord.
- **Reste à David** : relire et publier les deux brouillons.
- **Écarts inscrits en route** : L262 (test trop juste en CI), L264 (titres anglais dans `regen-depuis-base.ts`).

## Contenu

- **Grands classiques** (5) : méthode d'Euler, unicité, intérêts de Bernoulli, carbone 14, chaînette.
- **Pour aller plus loin** (4) : cloche de Gauss, croissance comparée ; e et les factorielles, irrationalité de e.
- **À marquer** : `52fa13d4`, `5fa9d234`.

## Journal

- 2026-12-24 : « Un encadrement du nombre e » `94ab6221` (déjà en base, fiche Applications et une fiche publiée) couvre une
  partie du classique n° 3, ce que le relevé de la liste n'avait pas vu. La liste étant validée en entier, le n° 3 s'écrit sous
  un autre angle : intérêts de Bernoulli, erreur en 3/n, panne des flottants. À signaler à David.
- 2026-12-24 : contrôles passés : 274 et 823 assertions, `check:ubumark` à 0 problème, 0 débord, toutes les pages relues.
  Carbone 14 : l'argument de `age` s'appelle `r`, car `p` désigne déjà la fonction.
