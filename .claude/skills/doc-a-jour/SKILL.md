---
name: doc-a-jour
description: Mettre à jour la doc système que touche un changement de code, dans la même PR. Utiliser quand la garde `pnpm docs:check-a-jour` signale une doc à mettre à jour, avant d'ouvrir une PR qui modifie du code couvert par une doc (en-tête `couvre:` de docs/systeme/ ou docs/pratiques/), ou quand David demande de remettre une doc d'accord avec le code.
---

# Mettre la doc à jour avec le code

Règle de Chiphre : **chaque PR met à jour la doc du code qu'elle change**. La garde
`pnpm docs:check-a-jour --depuis origin/main` la vérifie : elle échoue quand on la lance soi-même et
**en CI** (PR rouge), et refuse le push au `pre-push`. Ce skill dit comment le
faire bien. Carte module → doc : [docs/README.md](../../../docs/README.md).

## 1. Trouver les docs concernées

```bash
pnpm docs:check-a-jour --depuis origin/main
```

Elle liste, pour chaque doc, les fichiers modifiés qu'elle couvre (en-tête `couvre:`), puis les
**zones sans doc** que la PR touche (`⛔ Doc d’abord`, voir §5).

## 2. Pour chaque doc : relire ce que le diff change

`git diff origin/main...HEAD -- <fichiers listés>` puis, dans la doc, chercher **chaque passage qui
parle de ce code** : carte du code, modèle, invariants, « comment étendre », tests, écarts connus.

- Comportement changé → réécrire le passage pour qu'il dise le **nouveau** comportement.
- Fichier, fonction, route, table renommés ou supprimés → corriger le renvoi.
- Nouveau fichier ou module → l'ajouter à la carte du code **et** au `couvre:` si le glob ne l'attrape pas.
- Écart connu corrigé par la PR → le retirer de la section « écarts connus ».
- Nouvel écart découvert (code mort, commentaire faux) → l'ajouter, sans le corriger hors périmètre.

## 3. Vérifier, pas affirmer

- Chaque symbole, chemin, commande cité **existe** : `git grep -w`, `git ls-files`.
- Un comportement décrit se **lit dans le code** (ou dans un test), pas dans un ancien journal.
- `pnpm docs:check-refs --strict` et `pnpm docs:check-links` : 0.
- Date de vérification **dans la section touchée**, à sa fin : « _Vérifié le AAAA-MM-JJ._ » (remplacer celle qui y est). **Jamais** dans la ligne « Vérifié contre le code » d'en tête : elle ne bouge plus. Toutes les PR la rallongeaient, d'où un conflit à chaque merge (2026-12-01, accord de David).
- **`verifie:` de l'en-tête YAML : n'y pas toucher.** Il date la dernière revérification **complète** de la doc (chantier `page-documentation`, 2026-12-08), qui décide de son affichage en prod ; une PR qui met une section à jour date la section, pas la doc.
- Conflit sur cette ligne d'en tête (branche partie avant le 2026-12-01) : garder celle de `main`, mettre la date dans la section.

## 3 bis. Pas de gros tableau

Un inventaire (fichiers, natures, pages) s'écrit en **liste**, une puce par entrée (`` - `chemin` — rôle ``), jamais en tableau : prettier réaligne tout le tableau quand une cellule s'allonge, et deux PR qui ajoutent chacune une ligne se heurtent. Tableau seulement s'il est court (cellules brèves) et sert à comparer.

## 3 ter. La section « En clair »

Une doc qui a une section `## En clair` (la partie écrite pour David, affichée seule sur la page
Documentation ; chantier `doc-en-clair`) : la **relire** quand la PR change un comportement qu'elle
raconte (ce que ça fait, comment s'en servir, décisions, améliorations possibles), et la corriger
dans les mêmes mots simples : vocabulaire de l'écran et de `CONTEXT.md`, aucun nom de fichier, de
table, de fonction ni de code d'écart. Une amélioration listée que la PR réalise en sort.

Pièges de forme (chantier `doc-en-clair`, 2026-12-20) : la section va du `## En clair` au `##`
suivant, et **tout ce qui suit est replié** sous « Détails techniques » : n'y renvoyer jamais par
« ci-dessous », écrire « dans les détails techniques » ; un encadré ou un tableau destiné à David
se place avant le `##` suivant. Une doc de `docs/systeme/` sans `verifie:` n'est **pas publiée** sur
la page Documentation : son « En clair » ne se lit que dans le dépôt. Une doc publiée porte aussi
`rubrique:` (rangement de l'accueil, liste dans [docs/README.md § Rubrique](../../../docs/README.md#rubrique--rubrique)) :
sans elle, tests et build échouent. Sa ligne de résumé est la première phrase de « Ce que ça fait » :
qu'elle se lise seule.

Une image déclarée (`<!-- capture: … -->` au-dessus d'elle) montre un écran que la PR change :
`pnpm doc:captures <doc>` dans le worktree, image regardée, commitée avec la doc
([captures-de-la-doc.md](../../../docs/pratiques/captures-de-la-doc.md)).

## 4. Quand la doc ne change pas

Si le comportement décrit est **réellement** inchangé (renommage interne, refactor, typage, perf sans
effet visible), ne pas toucher la doc pour la forme : ajouter à un commit de la PR une ligne

```
Doc-inchangée: <raison précise>
```

C'est un choix assumé et visible dans l'historique. « Pas le temps » n'est pas une raison.

## 5. Le code n'a pas encore de doc : la doc d'abord

Règle de David (2026-10-10) : **une PR qui modifie un fichier d'une zone listée dans `trous`
(`scripts/doc-a-jour.config.ts`) écrit d'abord la doc de cette zone**, puis la retire de `trous`.
Les docs naissent là où le code bouge, au moment où quelqu'un le connaît.

- Une doc par zone (la `note` de l'entrée), au gabarit de [docs/README.md](../../../docs/README.md),
  avec son `couvre:`, écrite **à partir du code** et vérifiée comme au §3 ; ajouter sa ligne à la carte.
- Retirer de `trous` toutes les entrées de la zone ; `pnpm docs:check-a-jour --couverture` doit rester à 0.
  Elle échoue aussi sur un trou **périmé** (zone déjà décrite par une doc, ou glob qui ne désigne
  plus rien) : une doc écrite sans retirer son trou ne passe pas le `pre-push`.
- Zone très grosse au regard d'un petit correctif : le dire à David avant d'écrire, il tranche.
  Écrire la partie que la PR touche, et laisser le reste en trou, est une réponse possible
  (2026-10-12, #1152). S'il reporte toute la doc : une ligne `Doc-reportée: <raison>` dans un
  commit de la PR, qui fait taire la garde.
- Un fichier qu'une doc cite seulement dans un index reste dans sa zone sans doc : citer n'est pas
  décrire. Seul `couvre:` compte (la clé `indexe:` a disparu le 2026-10-12).

La garde `--depuis` signale ces zones (`⛔ Doc d’abord`, avec la `note` de chaque zone touchée) ;
avant le 2026-10-12 rien ne les vérifiait, et une PR a touché une zone sans doc sans que personne
le voie.

Fichier hors de toute doc **et** hors `trous` : la garde `--couverture` échoue → l'ajouter au
`couvre:` de la doc qui le décrit (ou, s'il ouvre une zone nouvelle, écrire sa doc).
