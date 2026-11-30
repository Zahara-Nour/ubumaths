---
title: Lot d'outils schema-barres (outils 33, puis 32)
date: 2026-11-30
status: outil 33 livré (#3467) ; outil 32 codé, PR à ouvrir
---

# Lot `schema-barres` — outils 33, puis 32

## Reprendre ici

_Mis à jour le 2026-11-30, après la revue de l'outil 32 (§ 2.2), avant la PR._

- **État** : outil 33 livré (#3467). Outil 32 codé, revu (bloquant `?{{if:` corrigé), vu à l'écran ; fusion
  d'`origin/main` faite (conflits avec le lot échiquier résolus, les deux gardés).
- **Prochaine action** : suites de tests après la fusion vertes → push, PR, `pnpm pr:merger <n>` ; puis sur
  `main` : ligne 32 au § 4 d'`outils-manquants.md`, lot `schema-barres` « fait » dans `outils-lots.md`, bloc réécrit.
- **En attente de David** : rien.
- **Pièges en cours** : les lots échiquier et autres touchent les mêmes listes (`assign-blank-indices`,
  `serie-automatismes`, docs) : `merge origin/main` juste avant le push.
- **Worktree / branche** : `../ubumaths-wt-outil-schema-barres` · `feat/outil-schema-barres`.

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

## 2. Outil 32 : l'élève écrit les nombres dans le schéma — phase 0

Cas réels : 6-142 (lot 13, modèle 2 « schéma donné » : aujourd'hui les nombres de l'énoncé sont déjà dessinés,
l'élève ne fait que calculer), CM1-063 et CM2-066 (le programme : « des relations faisant intervenir des nombres
inconnus peuvent être représentées par des schémas en barre »). Le geste qui manque : **traduire l'énoncé en
schéma**, c'est-à-dire mettre chaque nombre de l'énoncé à sa place (sur la bonne part, sur la bonne accolade).

**Exemple** — « Léa et Tom ont 84 billes en tout ; Léa en a 12 de plus que Tom. Complète le schéma. »

````text
```schema-barres
Tom : ?
Léa : ? ; ?12
total : ?84
```
````

L'élève voit les deux barres avec leurs `?`, une case vide dans la part en plus de Léa et une case vide au bout de
l'accolade du total ; il y tape 12 et 84.

**Écriture proposée** : `?` suivi d'un nombre = **valeur cachée** (une case), comme dans le tableau de variations
(`-2: ?4`). `?` seul garde son sens d'aujourd'hui (l'inconnue, dessinée « ? »). Partout où un texte s'écrit :
dans une part (`?12`), une partie manquante (`-?80`), une accolade (`= ?9 €`, `[? ; ?] = ?48`), le total
(`total : ?320 €`). Ce qui suit le nombre (`€`) reste écrit après la case.

- **Nominal** : une case par valeur cachée, numérotées dans l'ordre de lecture (barres de haut en bas, parts de
  gauche à droite, puis l'accolade de la barre, puis le total) ; seul le premier numéro s'écrit dans le bloc
  (`case: N`), comme le tableau de variations. Réponse attendue tirée du bloc, jamais écrite dans les réponses du
  modèle (refusée). Jugée comme un nombre (`1,5` = `1.5`, espaces de milliers admis).
- **Écran** : la case est posée **dans le dessin**, à la place du texte (dans la part, sous l'accolade, au bout
  du total). Sur téléphone, une part trop étroite pour la case s'élargit (le dessin n'est plus à l'échelle
  exacte : les longueurs restent écrites par le prof, jamais calculées).
- **PDF** : un petit cadre vide à la place du nombre ; corrigé : le schéma rempli.
- **Limite** : une seule valeur cachée ; toutes les valeurs cachées ; une valeur cachée décimale (`?2,5`).
- **Erreurs** (« Ligne N : … », pour le prof seul) : `?` suivi d'autre chose qu'un nombre (`?abc`) ; plus de 8
  cases dans un schéma ; schéma à compléter en retrait, cité ou dans une case « choix » (comme le tableau de
  variations) ; dans une carte de cours, le schéma s'affiche rempli, sans case.

**Questions** :

1. Écriture `?12` (valeur cachée = case), `?` seul = l'inconnue ? (recommandé : la même règle que le tableau de
   variations, que tu connais déjà)
2. Case **dans le dessin**, à la place du nombre ? Ou bien des lettres A, B… dans le dessin et les cases sous le
   schéma (« A = … ») ? (recommandé : dans le dessin, c'est le geste du programme ; les lettres reviennent aux
   cases sous le schéma qu'on a déjà)
3. L'élève ne place que des **nombres** ; les `?` (l'inconnue) et les noms des barres restent écrits par le prof ?
   (recommandé : oui ; placer aussi le `?` demanderait un autre geste)
4. Sur téléphone, une part trop étroite s'élargit pour tenir la case, au prix de l'échelle ? (recommandé : oui ;
   l'autre choix, une case plus petite que le doigt, est inutilisable)
5. Les modèles qui s'en serviront (6-142 « complète le schéma », CM1-063, CM2-066) restent aux sessions
   « questions » (règle 5 du lot) ? (recommandé : oui)

**Réponse de David (2026-11-30)** : « je te suis » (recommandations retenues) : `?12` = case, `?` seul =
l'inconnue ; case dans le dessin ; l'élève ne place que des nombres ; part trop étroite élargie ; modèles aux
sessions « questions ».

### 2.1 Livré sur la branche (2026-11-30)

- Bloc : `SchemaBarresCase` (rang, valeur, texte qui suit) sur part, accolade, total ; `spec.cases` ; clés `case:`
  et `solution:` ; `??` = masqué ; repérage `findSchemasBarresACompleter`. Scène : cadres vides (60 × 28 unités) ou
  nombres écrits (`fill`) ; la largeur de dessin monte pour qu'un cadre tienne dans sa part (toutes les barres
  s'allongent, l'échelle reste commune : c'est la façon retenue d'« élargir » une part étroite, question 4). PDF :
  cadres vides, nombres avec `solution: oui`.
- **Écart au texte de la phase 0** : « dans une carte de cours, le schéma s'affiche rempli » → hors question, le
  schéma montre des **cadres vides** (comme la grille yohaku) ; `solution: oui` l'affiche rempli. Raison : c'est la
  convention des autres blocs à geste, et l'énoncé imprimé d'une série en a besoin.
- Question : genre `schema-barres` des blocs à construire (une case `math` par nombre, réponse `'2.5'`, corrigé
  `2,5`) ; refus en liste, cité, dans un choix, `case:` écrite, réponse écrite, « ordre indifférent », `??` écrit
  par le prof ; énoncé d'évaluation masqué (`?12` → `??`) ; copie corrigée (nombres de l'élève verts ou rouges,
  « Le schéma juste : » dessous) ; série imprimée (cadres vides, `solution: oui` au corrigé).
- Écran : cases MathLive posées sur le dessin, sans menu ni bouton clavier, au moins 2,75 rem.
- Tests : `schema-barres-a-completer.test.ts` (11), `generation-schema-barres.test.ts` (16), série (1), composant
  (3), compilation Typst ; suites questions / ubumark / fiches / utils : 698 fichiers verts.
- Vu à l'écran : `pnpm test:verifs bloc-schema-barres-completer` (ordi-chrome et iphone, 4 verts, captures
  `.captures/verifs/bloc-schema-barres-completer/`) ; `pnpm voir /aide-ecriture/blocs/schema-barres --compte prof`
  (iPhone, 0 erreur de console, cadres vides de l'exemple). Corrigés en route : boutons MathLive qui élargissaient
  la case, teintes juste / faux écrasées par `currentColor`, case du total sur « billes ».
- **Pour les sessions « questions »** : 6-142 « complète le schéma » (lot 13, modèle 2 en variante), CM1-063,
  CM2-066 peuvent écrire `?12` dans le schéma.

### 2.2 Revue `code-reviewer` (Opus, 2026-11-30)

- **Bloquant corrigé** : `?{{if:n>3| ; ?|}}` (parts en nombre variable, modèle publié a9c37578 et 5 autres des
  fichiers publiés) était pris pour un nombre caché dans l'énoncé non résolu → variations refusées. `?{{if:` n'est
  plus jamais un nombre caché (test de non-régression).
- Corrigés : valeur tirée qui n'est pas un nombre (`?-5`, `?\dfrac{3}{2}`) → erreur au prof (avant : question sans
  case) ; nombres du schéma rempli à la française (`2{,}5`, `58\,578` et `2.5` du LaTeX ou de l'auteur →
  `schemaBarresNumberText`) ; espace insécable ou fine entre les milliers (réponse et masquage).
- Gardé tel que la phase 0 : `?` collé à un mot (`?abc`, `?€`) = erreur au prof. Aucun cas dans le contenu publié du
  dépôt (`tests/integration/fixtures/contenu-publie/`, `scripts/`, `data/`) ; la base de prod n'a pas pu être lue
  (MCP non connecté).
- Écarté : `?1 0000` lu « 1 000 » puis « 0 » (faute d'écriture improbable, masquage cohérent).
