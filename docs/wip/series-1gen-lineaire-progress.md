# Chantier `series-1gen-lineaire` — séries « Je vérifie que j'ai compris », la variation linéaire (1re générale)

## Reprendre ici

_Mis à jour le 2026-12-15, PR #4149 mergée (rangement), migration appliquée._

- **État** : 12 brouillons créés en prod, rangés (nœud + point, vérifié en prod) ; 20 publiés complétés (« relu
  conforme ») · **Prochaine action** : après la publication des 12 par David, worktree `series-1gen-lineaire-fichier`
  depuis `origin/main`, `python3 docs/wip/questions/series-1gen-lineaire-fichier.py <worktree>`, simulation (confirme
  les nœuds « Suites » et « Fonctions affines »), essai local, `--publier` par David · **En attente de David** :
  relecture et publication des 12 brouillons, `/dev/modeles?noeud=1_GEN&statut=draft` (aucun brouillon d'un autre
  chantier) · **Pièges** : 7d6cf480 hors lot (lot `series-2de-droites`) · **Worktree** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Ajouter la même quantité : la variation linéaire »**, `33488b06-ef58-4d3c-9c89-6e6e63759c65`,
  grades `1_GEN`. Chapitres de classe liés : **0**. Aucune série rattachée. Nom court du niveau : « 1ère G ».
- 15 points reliés : 013 à 021, 048 à 051 (variation linéaire), 063, 064 (automatismes droites).
- Arbre : Suites › Suites arithmétiques (015, 018, 049) › définition (013), › terme général (014) ; Suites ›
  Généralités › représentation graphique (016, 019, 050) ; Fonctions affines › expression et droite (020, 051), ›
  coefficient directeur et ordonnée à l'origine (064) ; Géométrie repérée › équations de droites (063) ; Suites ›
  Modèles d'évolution (017, 048), › seuil (021).
- BO (`1_GEN.md`, « Variation linéaire ») : ni démonstration ni algorithme ; pas de somme de termes ; notation `u(n)`
  avant `u_n` ; fonctions affines « travail succinct », sens de variation mis en parallèle avec les suites ;
  situations : intérêts simples, motifs en T ou en croix, Celsius-Fahrenheit, offre et demande, impôt par morceaux,
  niveau des océans.

## Inventaire (prod, publiés, 2026-12-15)

Chaque point a au moins un modèle publié `1_GEN` (22 modèles). Les Cours et Méthodes viennent de 1re spé
(`series-1spe-suites`), de 1re techno, de 2de et de 3e. 55 modèles retenus, exportés et lus variation par variation
(scratchpad). Specs et tirages : tous verts (`question:specs --template`).

**Erreurs prévues absentes** (21 modèles retenus, à compléter dans le lot) : 7703e625, 7247dbb0, 337d31c3, 8ed02829,
a8b51d16, 74333045, 45da9678, c23840b6, 1315d326, 0af4bf32, 98c3f740, 8d4e5302, e17ce5be, 89594aa7, 05edc72b,
7d6cf480 (v3 seule), eb9517ed, bd27e002, 65e96f31 (v1), 373fc5b4, 103cf8d9. Détail des cases :
`question:specs`, seulement sur les variations retenues.

Manquent : le sens de variation d'une fonction affine en Cours, le discret et le continu, la croissance linéaire
sans géométrique, les Méthodes de modélisation et de seuil, les contextes du BO (Celsius-Fahrenheit, océans, offre
et demande), le seuil d'une fonction affine et en contexte.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-15)

Données : [`questions/series-1gen-lineaire-composition.py`](questions/series-1gen-lineaire-composition.py) (séries,
modèles × quantité, variations retenues, à écrire, notes, écartés). Page à cocher par série :
https://claude.ai/artifact/TFHedX93xq3CwVAKQhGBgu (capacité `db`).

| Partie                               | Groupes · types                                                                                            | Séries | À écrire |
| ------------------------------------ | ---------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Suites arithmétiques              | Définition et sens de variation C M A · Terme de rang n C M A · Représentation des termes C A · Bilan (20) | 9      | 1        |
| 2. Fonctions affines                 | Droite d'une fonction affine C M A · Coefficient directeur C M A · Bilan (13)                              | 7      | 1        |
| 3. Modéliser une croissance linéaire | Reconnaître et modéliser C M P · Seuil M A P · Bilan (18)                                                  | 7      | 10       |
| Préparation                          | Fonctions affines et inéquations : 15ddcc75 · 9414e0a3 · 75439740 · ab668c94                               | 1      | 0        |

24 séries, 182 questions (script de la composition ; 4 cartes non comptées). **12 modèles à écrire** (`grades:
['1_GEN']`) : C1 sens de variation d'une fonction affine, C2 discret ou continu, C3 croissance linéaire vrai/faux,
M1 terme de rang donné, M2 suite ou fonction affine, M3 relevé linéaire, M4 seuil (étapes), A1 seuil d'une fonction
affine, P1 Celsius-Fahrenheit, P2 niveau des océans, P3 offre et demande, P4 seuil en contexte.

Écartés : sommes de termes (hors programme), démonstrations, algorithmes, les modèles qui parlent de taux constant ou
de géométrique (ch. 4), doublons.

### Questions posées à David (réponse : oui aux quatre, 2026-12-15)

1. Découpage et composition : oui ? Recommandation : oui.
2. `niveauxAcceptes` : `1_SPE`, `1_TECHNO`, `2`, `3` (Cours et Méthodes empruntés) ; Préparation
   `niveauxPreparation: ["3", "2"]` ? Recommandation : oui.
3. Erreurs prévues des 21 modèles publiés repris : les écrire dans ce chantier, avec une phase 0 à part ?
   Recommandation : oui.
4. L'impôt sur le revenu (fonction affine par morceaux, situation du BO) : écarté, ou une série « Pour aller plus
   loin » de la partie 3 ? Recommandation : écarté (situation, pas contenu exigible).

## Lot des modèles : phase 0 (validation 3, proposée le 2026-12-15)

12 modèles neufs, `grades: ['1_GEN']`, `level` 1. Rédaction selon
[enonces-redaction.md](../pratiques/enonces-redaction.md) : phrase à trou au lieu d'une question, consignes à
l'impératif ; aucune consigne commune ne s'applique ici (énoncés en contexte). Notation `u(n)` dans les énoncés neufs,
`u_n` en rappel quand la série emprunte des modèles qui l'écrivent ainsi. Nœud et point : le point est sur le nœud
ou sur sa notion (`node_id` lu en prod). Les cases à choix, à associer ou à ranger n'ont pas d'erreur prévue : le
piège de chaque option est dit dans la correction. Chaque case à saisir a trois erreurs prévues, vérifiées sur tous
les tirages (aucune n'égale la bonne réponse, deux erreurs d'une case ne tombent pas sur le même nombre).

| #   | Titre                                                 | Forme                    | Ce qu'il demande                                                                                                                                                                                                                                                                  | Nœud · point                             |
| --- | ----------------------------------------------------- | ------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------- |
| C1  | Cours : sens de variation d'une fonction affine       | choix, 3 var.            | f(x) = mx + p avec m > 0 / m < 0 / m = 0 : croissante, décroissante, constante ; v3 : la suite arithmétique de raison r et la fonction x ↦ rx + u(0) ont le même sens de variation. Pièges : le signe de p, « on ne peut pas savoir »                                             | expression et droite · 1GEN-051          |
| C2  | Cours : phénomène discret ou continu ?                | associer, 2 var.         | 4 situations → « suite arithmétique » ou « fonction affine » : versement chaque mois, prix selon les km parcourus, rangs d'un théâtre, Celsius → Fahrenheit, niveau des océans relevé chaque année ou au fil du temps                                                             | Modèles d'évolution · 1GEN-017           |
| C3  | Cours : croissance linéaire, vrai ou faux             | vrai/faux, 4 var.        | même quantité ajoutée à pas constant → croissance linéaire (V) ; doubler chaque année est linéaire (F) ; les points d'une croissance linéaire sont alignés (V) ; +3 par an, donc +30 en 10 ans (V)                                                                                | Modèles d'évolution · 1GEN-017           |
| M1  | Méthode : quel calcul pour un terme de rang donné ?   | choix simple, 3 var.     | u(0) et r connus, u(50) = u(0) + 50r ; u(1) et r connus, u(50) = u(1) + 49r ; u(3) et u(7) connus : d'abord r = (u(7) − u(3))/4. Pièges : u(0) + 49r, u(1) + 50r, 50r, calculer les termes un par un                                                                              | terme général · 1GEN-049 (sur la notion) |
| M2  | Méthode : suite arithmétique ou fonction affine ?     | choix simple, 3 var.     | une situation : quel modèle et pourquoi (relevé à chaque étape → u(n) = u(0) + nr ; grandeur qui varie en continu → f(x) = mx + p). Pièges : r et u(0) échangés, mauvais pas de temps, un modèle linéaire pour un pourcentage                                                     | Modèles d'évolution · 1GEN-048           |
| M3  | Méthode : un relevé est-il linéaire ?                 | choix simple, 3 var.     | pas constant → comparer les écarts successifs ; pas irrégulier → comparer les taux Δy/Δx ; nuage → points alignés. Pièges : comparer les quotients, seulement le premier et le dernier relevé                                                                                     | Modèles d'évolution · 1GEN-017           |
| M4  | Méthode : problème de seuil d'une croissance linéaire | étapes à ranger, 2 var.  | discret : u(n) = u(0) + nr, poser u(n) > S, résoudre n > …, prendre le plus petit entier ; continu : f(x) = mx + p, poser f(x) ⩾ S, résoudre, conclure dans le contexte                                                                                                           | seuil · 1GEN-021                         |
| A1  | Seuil d'une fonction affine                           | saisie, 2 var.           | « f(x) = mx + p. On a f(x) ⩾ S dès que x ⩾ ? » (m > 0) ; v2 m < 0, « f(x) ⩽ S dès que x ⩾ ? ». Valeur décimale exacte (tirages choisis). Erreurs : (S + p)/m, S/m − p, (S − p) × m (v2 : aussi −(S − p)/m à la place de la 3e)                                                    | seuil · 1GEN-021                         |
| P1  | Problème : degrés Celsius et Fahrenheit               | saisie, 3 var.           | v1 : 0 °C = 32 °F et 100 °C = 212 °F, « F = ? » (1,8C + 32) ; erreurs 1,8C, 32C + 1,8, 2,12C + 32. v2 : convertir C tiré en °F ; erreurs 1,8C, 1,8(C + 32), C + 32. v3 : température égale dans les deux échelles (−40) ; erreurs 40, −32/1,8 ≈ −17,8, 32/2,8 ≈ 11,4              | Modèles d'évolution · 1GEN-048           |
| P2  | Problème : niveau moyen des océans                    | saisie, 3 var.           | hausse de r mm par an depuis une année de référence. v1 : niveau (écart en mm) en une année donnée, h0 + rΔ ; erreurs rΔ, h0 + r(Δ + 1), h0 + r(Δ − 1). v2 : hausse sur une période, rΔ ; erreurs r(Δ + 1), r, Δ. v3 : r par deux relevés, Δh/Δt ; erreurs Δh, Δt/Δh, Δh/(Δt + 1) | Modèles d'évolution · 1GEN-048           |
| P3  | Problème : offre et demande                           | saisie, 2 var. (2 cases) | offre O(p) = ap + b, demande D(p) = d − cp ; prix d'équilibre (d − b)/(a + c) ; erreurs (d − b)/(a − c), (d + b)/(a + c), (b − d)/(a + c) ; quantité échangée O(p*) ; erreurs p*, d, b                                                                                            | Modèles d'évolution · 1GEN-048           |
| P4  | Problème de seuil d'une croissance linéaire           | saisie, 4 var.           | économies qui dépassent un prix, abonnement plus cher qu'un autre, niveau des océans qui dépasse une cote, réservoir qui se vide ; « au bout de ? mois/années ». Erreurs : N − 1, N + 1, le quotient non arrondi (S − u(0))/r                                                     | seuil · 1GEN-021                         |

Titres vérifiés : aucun n'existe en prod (2026-12-15).

## Erreurs prévues des modèles publiés repris : phase 0 (proposée le 2026-12-15)

21 modèles, variations retenues seulement (numérotées depuis 1, comme dans l'appli). Trois erreurs par case, avec un
message court qui dit l'erreur. Corrigé par `export-question-templates` puis `update-published-questions` (David lance
`--publier`). Une erreur qui égale la bonne réponse sur un tirage est gardée par un `{{if}}`.

| Modèle (id8) | Var. · case        | Erreurs prévues                                                                                     |
| ------------ | ------------------ | --------------------------------------------------------------------------------------------------- |
| 7703e625     | v1 bn + c          | b(a + c) ; ba (c oublié) ; b(a + 1) + c (rang suivant)                                              |
| 7703e625     | v2 bn²             | (ba)² ; 2ab ; ba                                                                                    |
| 7703e625     | v4 n² − bn         | 2a − ba (a² pris pour 2a) ; a² + ba ; a² − b                                                        |
| 7247dbb0     | v1 terme suivant   | b − a (précédent) ; ab ; a (la raison)                                                              |
| 337d31c3     | v1 terme précédent | b + a (suivant) ; a − b ; b (rien soustrait)                                                        |
| 8ed02829     | v1 u(a + k)        | v + (k − 1)r ; v + (k + 1)r ; v + r                                                                 |
| a8b51d16     | v1 u(b), b > a     | v + br ; v + (b − a − 1)r ; v + (b − a + 1)r                                                        |
| a8b51d16     | v2 u(b), b < a     | v + kr (sens) ; v − (k − 1)r ; v − (k + 1)r                                                         |
| 74333045     | v1 u_0 + ?         | (n − 1)r ; n + r ; r                                                                                |
| 74333045     | v2 u_1 + ?         | nr ; (n + 1)r ; r                                                                                   |
| 45da9678     | v1 a + rn          | r + an (échangés) ; a + r + rn (départ à u_1) ; a + n                                               |
| 45da9678     | v4 u_1 = a         | a + rn (décalage oublié) ; r + an ; a + r + rn                                                      |
| c23840b6     | v1 raison          | (b − a)d (écart non divisé) ; −d ; écart divisé par b − a + 1                                       |
| 1315d326     | v1 raison          | −d ; c + d (le terme) ; c                                                                           |
| 0af4bf32     | v1 a + bn          | b + an ; a + b + bn (départ à u_1) ; bn (gardée si a ≠ 0)                                           |
| 98c3f740     | v1 a + 9r          | a + 8r ; a + 10r ; 9r                                                                               |
| 98c3f740     | v2 r               | 5r (variation totale) ; −r ; 5r/6 (six années comptées)                                             |
| 98c3f740     | v3 a + (k − 1)r    | a + kr ; (k − 1)r ; ak                                                                              |
| 8d4e5302     | v1 u0 · r          | u0 : a + r (u1 lu), r, −a · r : −r, a + r, 1/r                                                      |
| 8d4e5302     | v2 u0 · r = s/2    | u0 : a + s/2, s/2, −a · r : s (un carreau pour 1), −s/2, 2s                                         |
| e17ce5be     | v1 f(c)            | (c − b)/a (antécédent lu) ; ac ; b                                                                  |
| e17ce5be     | v2 antécédent      | f(c) lu à la place ; −c ; b                                                                         |
| e17ce5be     | v3 ax + b          | bx + a ; −ax + b ; ax − b                                                                           |
| 89594aa7     | v1 3k + 1          | 3k ; 4k ; 3k + 4 (étape suivante)                                                                   |
| 89594aa7     | v2 4k + 1          | 4k ; 5k ; 4k + 5                                                                                    |
| 05edc72b     | v1 3n + 4 − 3p     | 3n ; 4n ; l'autre départ (3n + 1 ↔ 3n + 4)                                                          |
| 05edc72b     | v2 4n + 5 − 4p     | 4n ; 5n ; l'autre départ (4n + 1 ↔ 4n + 5)                                                          |
| 7d6cf480     | v2 dy/dx           | dx/dy ; −dy/dx ; dy                                                                                 |
| eb9517ed     | v1, v2 seuil N     | N − 1 (dernier rang qui ne dépasse pas) ; (A − a)/r non arrondi ; seuil sans le premier terme (A/r) |
| bd27e002     | v2 ax + b          | bx + a ; ax ; ax + (a + b) (u1 pris pour l'ordonnée à l'origine)                                    |
| bd27e002     | v3 par u2 et u6    | 4ax + b' (écart non divisé) ; ax + u2 ; bx + a                                                      |
| 65e96f31     | v1 a + rn          | r + an ; a − r + rn ; rn (gardée si a ≠ 0)                                                          |
| 373fc5b4     | v1 u_1 = c         | c + rn (décalage oublié) ; c + r + rn ; r + cn                                                      |
| 373fc5b4     | v2 u_p = c         | c + rn ; c + pr + rn ; c − (p − 1)r + rn                                                            |
| 103cf8d9     | v1 capital         | Cnt/100 (intérêts seuls) ; C(1 + t/100)ⁿ (intérêts composés) ; C(1 + t/100) (une seule année)       |

### Questions posées à David

1. Phase 0 du lot (12 modèles) : oui ? Recommandation : oui.
2. Phase 0 des erreurs prévues (21 modèles publiés) : oui ? Recommandation : oui.

## Journal

- 2026-12-15 : chapitre retrouvé, 15 points, 55 modèles retenus exportés et lus ; composition et page publiées.
- 2026-12-15 : composition validée par David (4 × oui) ; phases 0 du lot et des erreurs prévues proposées.
- 2026-12-15 : phases 0 validées par David (« oui ») ; worktree ouvert pour le lot.
- 2026-12-15 : 12 modèles neufs écrits (specs vertes, erreurs vérifiées sur tous les tirages, simulation prod OK) ; P3 v2 : prix « en dizaines d'euros » corrigé après l'aperçu.
- 2026-12-15 : erreurs prévues des 20 publiés (agent), PR #4145 mergée ; défauts de prod hors lot inscrits (V300, V301).
- 2026-12-15 : brouillons créés et 20 publiés complétés par David ; PR #4149 (rangement) mergée, `db:migrate` par David, rangement vérifié en prod.
