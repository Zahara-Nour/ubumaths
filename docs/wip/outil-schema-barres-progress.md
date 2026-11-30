---
title: Lot d'outils schema-barres (outils 33, puis 32)
date: 2026-11-30
status: outil 33 livré (#3467) ; outil 32 à faire
---

# Lot `schema-barres` — outils 33, puis 32

## Reprendre ici

_Mis à jour le 2026-11-30, après #3467._

- **État** : outil 33 livré (#3467, mergé ; ligne passée au § 4 d'`outils-manquants.md`). Reste l'outil 32.
- **Prochaine action** : phase 0 du 32 (l'élève écrit les étiquettes dans les barres : 6-142, CM1-063, CM2-066),
  `pnpm prevenir question`, attendre David. Worktree à recréer (`pr:merger` l'a retiré).
- **En attente de David** : rien.
- **Pièges en cours** : `docs/systeme/ubumark.md` est touché par les autres lots d'outils (ligne des dates) :
  `merge origin/main` avant la PR.
- **Worktree / branche** : `../ubumaths-wt-outil-schema-barres` · `feat/outil-schema-barres` (à recréer).

## 1. Outil 33 : accolade sur une partie de barre — phase 0

Cas réel : modèle 3 v2 du lot 13 (6-142), « Léa a 3 fois plus de billes que Tom, soit 48 de plus ». Aujourd'hui
l'écart 48 reste dans l'énoncé : `= 48` mettrait l'accolade sous toute la barre de Léa.

**Syntaxe proposée** : des crochets autour des segments couverts, `= texte` en fin de ligne comme aujourd'hui.

````text
```schema-barres
Tom : ?
Léa : ? ; [? ; ?] = 48
```
````

- **Nominal** : l'accolade est dessinée sous les seuls segments entre crochets (ici les 2 derniers), le texte
  « 48 » centré dessous. Sans crochets, rien ne change (`= 9 €` sous toute la barre).
- **Partie manquante** dans les crochets : `Bronze : ? (2,5) ; [-80 (1,5)] = 80` met l'accolade sous les
  pointillés (« 80 de moins »).
- **Limite** : crochets au début (`[? ; ?] ; ? = 30`) ou autour d'un seul segment (`? ; [?] ; ? = 16`) :
  accolade sous ces segments-là. Écran et PDF pareils.
- **Erreurs** (« Ligne N : … », pour le prof seul) : `[` sans `]` ; deux paires de crochets sur une ligne ;
  crochets sans `= texte` ; crochets vides ; `=` écrit dans les crochets.

**Questions** :

1. Syntaxe des crochets `[? ; ?] = 48` ? (recommandé : se lit comme « ces parts-là valent 48 »)
2. Une seule accolade par barre (entière **ou** partielle) ? (recommandé : deux accolades sous une barre se
   chevauchent)
3. Accolade toujours **sous** la barre, comme aujourd'hui ? (recommandé)
4. Le modèle 3 v2 qui s'en servirait n'est pas dans le lot (règle 5) : le noter pour les sessions « questions » ?

**Réponse de David (2026-11-30)** : « je te suis » (recommandations retenues) : crochets `[? ; ?] = 48`, une seule
accolade par barre, toujours sous la barre ; le modèle 3 v2 reste aux sessions « questions ».

### 1.1 Livré sur la branche (2026-11-30)

- `braceSegments` { from, to } dans la barre (`types/schema-barres.ts`) ; `splitBracketedSegments` du parseur ;
  la scène prend l'accolade du début du premier au bout du dernier segment couvert (écran et PDF lisent la même
  scène). Fiche du catalogue : réglage, exemple « Trois fois plus, soit 48 de plus », erreur « crochets sans accolade ».
- Revue `code-reviewer` : un défaut corrigé (crochets dans le texte de l'accolade, `= 48 [€]`, refusés : seuls
  comptent les crochets avant le `=`), test ajouté. Assumé : une étiquette `[1]` sans `=` est refusée (crochets
  sans accolade) ; aucun modèle publié n'a de crochet dans un schéma.
- Tests : 11 rouges puis verts (`schema-barres-accolade-partielle.test.ts`), 80/80 sur le dossier, catalogue 493/493.
- Vu à l'écran : `pnpm voir /aide-ecriture/blocs/schema-barres --compte prof` (iPhone, 0 erreur de console),
  accolade « 48 » sous les deux dernières parts de Léa.
- **Pour les sessions « questions »** : le modèle 6e `03-n-fois-plus` v2 peut maintenant dessiner l'écart
  (`Léa : ? ; [? ; ?] = 48`) au lieu de le laisser dans l'énoncé seul.
