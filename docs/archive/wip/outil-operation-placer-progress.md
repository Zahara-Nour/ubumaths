# Outil 119 : opération posée, placer les nombres

## Reprendre ici

_Mis à jour le 2026-12-10 : lot CLOS._

- **État** : clos. Outil 119 livré (#3838, addition et soustraction) ; durable versé dans
  `docs/systeme/ubumark.md` § « Nombres à placer », `questions.md`, `fiches-et-pdf.md` et le
  catalogue des blocs · **Suite** : les modèles de questions qui s'en servent (hors lot, sessions
  « questions » / « idées ») · **Laissé** : résultat à décimales nulles écrit sans virgule (voir
  Historique)

## But

Ligne 119 d'`outils-manquants.md` (recommandation validée par David le 2026-12-09) : aucun modèle
ne fait placer les nombres d'une opération posée, la grille arrive toujours alignée. Étape 1 faite
par le chantier `operation-alignement` (QCM « Quelle addition est bien posée ? », #3824, #3826,
#3829). Ici l'étape 2 : l'élève **place lui-même** les nombres, puis calcule.

Module : bloc ` ```operation ` (`operation-parser.ts`, `operation-scene.ts`, `Operation.svelte`,
`operation-answer.ts`, `operation-typst.ts`).

## Phase 0 : comportements proposés

### Nominal

1. L'auteur écrit :

   ````text
   ```operation
   calcul: 1245 + 87
   placer: oui
   ```
   ````

2. L'élève voit la grille avec chaque nombre sur sa ligne, **collé à gauche** :

   ```text
         1 2 4 5        ◀ ▶
     +   8 7            ◀ ▶
     ───────────
         _ _ _ _ _
   ```

   Chaque ligne a deux boutons ◀ ▶ : un appui décale le nombre d'une colonne. Pas de glisser
   (imprécis au doigt). Au clavier : la ligne prend le focus, flèches ← →.

3. L'élève appuie deux fois sur ▶ pour `87` (7 sous le 5), puis remplit le résultat `1 332` dans
   les cases, de droite à gauche comme aujourd'hui (retenues comprises).
4. Juste = **les deux** : nombres bien placés (unités sous unités, virgule sous virgule) **et**
   résultat juste (lu comme aujourd'hui).
5. Décimaux (CM1, 6e) : `12,5 + 3,75`. Les nombres arrivent collés à gauche avec leur virgule ;
   l'élève cale `3,75` d'une colonne à droite. La virgule du résultat **n'est pas dessinée**
   (elle dirait où aligner) : l'élève la pose dans une case, comme pour une multiplication (voir
   Q2).

### Limites

6. Un nombre ne sort pas de la grille : ◀ grisé contre le bord gauche, ▶ contre le bord droit. La
   grille a la largeur de l'opération bien posée (plus la colonne de la retenue finale), donc
   assez de place pour bien placer, et un peu de place pour se tromper.
7. Collés à gauche, des nombres qui ont autant de chiffres avant la virgule sont **déjà bien
   placés** (`45 + 37`, `12,5 + 34,75` : unités sous unités). Il n'y aurait rien à faire : voir
   Q3.
8. L'élève peut remplir le résultat avant de placer les nombres : rien ne l'empêche ; on juge à
   la fin.
9. Retour sur la question : les nombres sont remis où l'élève les avait laissés, le résultat
   aussi.

### Erreurs

10. Élève : `87` laissé sous `12` et résultat `1 332` → **faux** ; correction : les lignes mal
    placées sont surlignées (« Ce nombre est mal placé »), l'opération bien posée et résolue à
    côté (comme aujourd'hui pour un résultat faux).
11. Élève : bien placé, résultat `1 322` → faux comme aujourd'hui (chiffres faux surlignés).
12. Auteur : `placer: oui` avec `cases: aucune` ou `cases: termes`, avec `alignement:`, ou sur une
    multiplication ou une division → refusé (message à l'auteur).
13. PDF : voir Q5.

## Questions à David

- **Q1** Syntaxe : `placer: oui` (réglage neuf, à côté de `cases:` et `retenues:`) ?
  Recommandation : oui.
- **Q2** Décimaux : la virgule du résultat n'est pas dessinée, l'élève la pose (comme la
  multiplication) ? Sinon elle trahit l'alignement. Recommandation : oui.
- **Q3** Nombres déjà bien placés une fois collés à gauche (`45 + 37`) : le bloc les cale alors
  **à droite** au départ pour qu'il y ait un geste (`12,5 + 3,75` collé à droite : le 5 sous le
  5, faux), et s'ils sont bien placés des deux côtés (même nombre de chiffres avant **et** après
  la virgule : `45 + 37`), il laisse passer (le modèle s'en garde, comme pour `alignement:`) ?
  Recommandation : oui.
- **Q4** Résultat juste (calculé de tête) mais nombres mal placés : faux ? Recommandation : faux,
  avec le message « Ce nombre est mal placé » sur la ligne.
- **Q5** PDF (papier) : on ne peut pas décaler. Recommandation : le calcul écrit en ligne
  (« Pose et calcule : 1 245 + 87 ») au-dessus d'un quadrillage vide de la même taille, l'élève
  pose lui-même.
- **Q6** Découpage : PR 1 addition (entiers et décimaux, 2 ou 3 termes), PR 2 soustraction ?
  Ou les deux d'un coup (le geste est le même, la soustraction n'a que 2 termes) ?
  Recommandation : les deux d'un coup, une seule PR.

## Décisions (David, 2026-12-10)

« Je suis tes recos » : Q1 `placer: oui` ; Q2 virgule du résultat posée par l'élève ; Q3 collés à
gauche, à droite si déjà bien placés à gauche, le bloc laisse passer des nombres de même forme ;
Q4 faux, « Ce nombre est mal placé » ; Q5 PDF : calcul en ligne au-dessus d'un quadrillage vide ;
Q6 addition et soustraction dans une seule PR.

## Plan technique

- **Réponse** : toujours UNE case (comme aujourd'hui). Valeur = le résultat lu quand tous les
  nombres sont bien placés (`1\,332`, juge ordinaire inchangé) ; sinon le résultat suivi du
  décalage de chaque ligne par rapport à sa bonne place (`1\,332@0;-2`). `''` : rien saisi et
  nombres à leur place de départ. Le `@` ne sort jamais d'une opération ordinaire : le validateur
  juge faux toute valeur d'opération qui en porte un décalage non nul, avec le message. Retour
  sur la question : sans `@`, nombres à leur place ; avec, bonne place + décalage.
- **« Collés à gauche »** : chaque nombre commence à la colonne du nombre qui a le plus de
  chiffres avant la virgule (ex. ligne 119 : `87` sous `12` de `1 245`), pas dans la colonne de la
  retenue finale.
- Corrigé de fiche (`serie-automatismes.ts`) : la ligne `placer:` retirée avec `cases: aucune`.

## Historique

- 2026-12-10 — phase 0 tranchée (« je suis tes recos »). Tests rouges (clé `placer:` inconnue),
  puis code : parseur, scène (`operationPlacement`, `placedTermRow`), réponse (`placedAnswer`,
  `placementVerdict`), juge, corrigé, PDF, fiche d'automatismes, catalogue, écran. Précisé en
  codant : boutons grisés par `aria-disabled` (un bouton `disabled` perdait le focus au bord,
  test clavier rouge) ; 1332 s'écrit sans espace (groupement dès 5 chiffres). Rendu vu par
  captures Chromium (départ, placé et calculé, mal placé corrigé, décimaux, soustraction).
- 2026-12-10 — revue `code-reviewer` (Opus) : rien de bloquant. Corrigé : catalogue des blocs
  (`placer:`, exemple, erreur) ; message en double (le juge ne renvoie plus de remarque) ; `@`
  illisible → place de départ (sinon le premier chiffre retouché rendait la valeur « bien
  placée ») ; place annoncée au lecteur d'écran. **Laissé** : un résultat à décimales nulles
  (`3,5 + 2,5`) écrit sans virgule se lit comme un entier, où que soit le chiffre — comme la
  multiplication depuis le lot 2 ; à trancher si un cas réel d'élève le montre.
- 2026-12-10 — PR #3838, CI rouge (cliquet des types : `blanks[0].feedback` n'existe pas). Le test
  corrigé (remarques de la case) a montré un vrai défaut : sans remarque du juge, la relecture
  « faux sans un mot » lisait `1332@0;-2` comme une formule (« Nombre « 0 » écrit après un
  facteur… »). Corrigé : valeur à décalages écartée dès l'entrée de `validateSingleBlank`.
- 2026-12-10 — #3838 mergée (CI verte après le correctif). Lot clos, journal archivé.
