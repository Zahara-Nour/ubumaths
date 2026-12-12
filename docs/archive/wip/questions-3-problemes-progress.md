# Chantier « questions-3-problemes » — problèmes de 3e (fractions, notation scientifique, racine carrée)

> Démarche : [couvrir-un-niveau.md](../../pratiques/couvrir-un-niveau.md) (skill `couvrir-niveau`).
> Chantier `questions-3` clos le 2026-11-17 (`docs/archive/wip/questions-3-progress.md`) ; celui-ci le
> complète sur trois points seulement.

## Reprendre ici

_Mis à jour le 2026-12-12 : chantier CLOS._

- **État** : 10 modèles publiés (3-003 ×3, 3-007 ×4, 3-009 ×3), relus et validés par David, statut relu en
  base · **Prochaine action** : aucune · **En attente de David** : rien · **Pièges** : versés dans
  `docs/pratiques/couvrir-un-niveau.md` (« Pièges vus en 3e ») · **Worktree / branche** : aucun.

## 1. Pourquoi ce lot

La rubrique « Nombres et calcul » (3N1) de l'autre plateforme est **vide** (titres seulement, aucun
fichier d'exercice, vérifié le 2026-12-12 dans `extern/banque-exercices`) : ses intitulés (rationnels en
problèmes, racine carrée en problèmes, puissances et notation scientifique en problèmes) n'ont été
repris par aucune session `/idees-rubrique`. On écrit nous-mêmes.

## 2. Relevé (prod, lecture seule, 2026-12-12)

| Point | Libellé                                                                | Modèles                                                                                                                                           |
| ----- | ---------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| 3-003 | Résoudre des problèmes faisant appel à des fractions                   | 1 : « Problèmes avec des fractions » (93998734, 3 variations : fraction restante d'un collège, argent de poche « du reste » à rebours, réservoir) |
| 3-007 | Résoudre des problèmes notamment en utilisant la notation scientifique | 1 : « Problèmes et notation scientifique » (35f82aad, 4 variations : préfixe → puissance, conversion, lumière en c × 10ᵖ s, bactéries dans 1 cm)  |
| 3-009 | Résoudre des problèmes utilisant la racine carrée                      | 1 : « Problèmes avec la racine carrée » (70449b92, 4 variations : toutes « côté d'un carré d'aire donnée »)                                       |

Rangement des existants : `Nombres et calculs > Fractions : calculs > fraction d'une quantité`,
`… > Puissances : sens et écritures > notation scientifique`, `… > Racines carrées : calculs > techniques de calcul`.

Bornes (`cycle4.json`, et « Exemples pour la mise en œuvre » cycle 4, p. 18-20) :

- 3-003 : les quatre opérations sur les fractions ; exemple du muguet (3/4 le matin, 2/5 du reste,
  il reste 12) ; schémas en barres.
- 3-007 : préfixes de nano à giga « en fonction des besoins » ; exemple : lumière à 3 × 10⁸ m/s,
  Soleil à 150 millions de km, temps du trajet. Exemple de 3-006 : comparer électron
  (0,0091094 × 10⁻²⁸ kg) et proton (1672,6 × 10⁻³⁰ kg).
- 3-009 : aucune borne ; exemple : intersection d'un cercle et d'une droite selon la distance de la
  droite au centre.

## 3. Phase 0 — dix modèles neufs (proposition)

Chaque modèle a un seul point, des variations de difficulté croissante (niveaux 1 à 3), un coup de
pouce par variation et trois erreurs prévues par case quand elles existent vraiment.

### Fractions (3-003)

**F1 « Vendre une partie, puis une partie du reste »** — sous-notion _fraction d'une quantité_.
Exemple : « Un fleuriste a 80 bouquets. Il vend les 3/4 le matin et les 2/5 du reste l'après-midi.
Combien en a-t-il vendu l'après-midi ? » → 8.

- v1 : on donne le total, on demande une quantité (entier).
- v2 : on demande la **fraction du total** vendue l'après-midi (2/5 × 1/4 = 1/10).
- v3 : l'exemple du BO à rebours (il reste 12 → total) — même structure que la variation « argent de
  poche » du modèle existant, mais en partant de deux fractions non unitaires.
- Erreurs prévues : 2/5 pris du total au lieu du reste ; 3/4 + 2/5 additionnés.

**F2 « Ce qui reste du gâteau »** — sous-notion _addition et soustraction_.
Exemple : « Paul mange 2/5 d'une tarte, Léa 3/8. Quelle fraction de la tarte reste-t-il ? » → 9/40.

- v1 : dénominateurs dont l'un est multiple de l'autre ; v2 : dénominateurs quelconques ;
  v3 : « combien de parts de plus a mangé Paul que Léa ? » (différence).
- Erreurs prévues : numérateurs et dénominateurs additionnés (5/13), oubli de « reste » (31/40).

**F3 « Une partie d'une partie »** — sous-notion _multiplication_.
Exemple : « Un jardin de 600 m² ; 2/3 sont un potager, dont 3/4 sont plantés de tomates. Quelle
fraction du jardin est plantée de tomates ? Quelle aire ? » → 1/2 ; 300 m².

- v1 : fraction du total ; v2 : aire ; v3 : à rebours (aire des tomates donnée → aire du jardin).
- Erreur prévue : fractions additionnées.

### Notation scientifique (3-007)

**N1 « Le trajet de la lumière »** (exemple du BO) — sous-notion _notation scientifique_.
Exemple : « La lumière va à 3 × 10⁸ m/s. Le Soleil est à 150 millions de km. Combien de secondes met
sa lumière pour arriver ? » → 500 s.

- v1 : distances qui tombent juste (Soleil, Lune à 384 000 km → 1,28 s) ;
  v2 : distance donnée en notation scientifique (km), réponse arrondie à la seconde ;
  v3 : temps donné (minutes) → distance en km en notation scientifique.
- Erreurs prévues : km non convertis en m (facteur 1 000), multiplication au lieu de division.

**N2 « Lequel est le plus lourd, et combien de fois ? »** (exemple du BO, 3-006 en problème) —
sous-notion _notation scientifique_.
Exemple : « Électron : 0,0091094 × 10⁻²⁸ kg ; proton : 1672,6 × 10⁻³⁰ kg. Combien de fois le proton
est-il plus lourd ? Arrondis à l'unité. » → 1 836.

- v1 : choix parmi **trois** écritures (« la plus grande masse est… »), jamais Oui / Non ;
  v2 : rapport arrondi ; v3 : nombres tirés, écritures non normalisées des deux côtés.
- Erreurs prévues : rapport inversé, exposants soustraits dans le mauvais sens.

**N3 « Beaucoup de très petits »** — sous-notion _notation scientifique_.
Exemple : « Une goutte d'eau contient environ 1,7 × 10²¹ molécules. Combien de molécules dans
200 gouttes ? Notation scientifique. » → 3,4 × 10²³.

- v1 : produit simple ; v2 : produit avec renormalisation (8 × 5 = 40 → 4 × 10ⁿ⁺¹) ;
  v3 : masse d'une molécule × nombre → masse totale.
- Réponse en deux cases (« ? × 10^? ») comme le modèle existant, ou une case en notation
  scientifique exigée (question 3 du § 4).

**N4 « Méga, giga : fichiers et clés USB »** — sous-notion _puissances de 10_.
Exemple : « Une clé USB de 16 Go ; des photos de 4 Mo. Combien de photos peut-on y mettre ? » → 4 000.

- v1 : Go / Mo ; v2 : Go / ko ; v3 : vitesse de téléchargement (Mo/s) → durée.
- Erreurs prévues : 1 Go = 100 Mo, 1 Go = 1 024 Mo (vrai en informatique : la consigne dira
  « 1 Go = 1 000 Mo » pour lever l'ambiguïté).

### Racine carrée (3-009)

**R1 « Une droite et un cercle »** (exemple du BO) — sous-notion _techniques de calcul_.
Exemple : « Cercle de centre O, rayon 5 cm ; une droite passe à 3 cm de O. Combien de points communs ?
Quelle longueur entre eux ? » → 2 points ; 8 cm (2 × √(25 − 9)).

- v1 : nombre de points communs, choix « 0 / 1 / 2 » selon d < r, d = r, d > r ;
  v2 : longueur de la corde qui tombe juste ; v3 : valeur exacte (2√21) ou arrondi au mm.
- Texte seul, sans figure (question 4 du § 4).
- Erreurs prévues : oubli du « × 2 », √(r² + d²), r − d.

**R2 « Échelle contre un mur »** — sous-notion _techniques de calcul_.
Exemple : « Une échelle de 5 m, son pied à 1,5 m du mur. À quelle hauteur arrive-t-elle ? Arrondis
au cm. » → 4,77 m.

- v1 : triplets qui tombent juste (3-4-5, 6-8-10) ; v2 : arrondi ; v3 : écran (diagonale en pouces,
  largeur → hauteur).
- Erreur prévue : carrés additionnés au lieu de soustraits.

**R3 « Doubler l'aire »** — sous-notion _techniques de calcul_.
Exemple : « Un carré de 6 cm de côté. On veut un carré d'aire double. Quel côté ? » → 6√2 ≈ 8,49 cm.

- v1 : aire multipliée par 4 ou 9 (côté doublé, triplé) ; v2 : aire doublée, valeur exacte ;
  v3 : disque d'aire donnée → rayon arrondi (√(A/π)).
- Erreurs prévues : côté doublé (12), aire divisée par 2.

### Migration et accès

La migration ne fait que **ranger et étiqueter** ces dix modèles (nœud + point), comme pour les lots
précédents. **Question d'accès : qui pourra lire quoi, qu'il ne pouvait pas lire avant ?** Personne :
aucune donnée d'élève, aucune policy ; les modèles publiés sont lisibles comme tous les autres modèles
publiés.

## 4. Questions à David

1. **Modèles neufs ou variations ajoutées** aux trois modèles publiés ? Je propose des modèles neufs
   (dix situations différentes, chacune son titre) ; ajouter des variations aux publiés passerait
   par `migration-contenu.ts` et changerait ce que voient déjà les élèves.
2. **Les dix, ou une partie ?** (F1-F3, N1-N4, R1-R3.)
3. **Réponses en notation scientifique** : deux cases « ? × 10^? » (comme le modèle existant) ou une
   seule case où l'élève tape `3,4×10^23`, notation scientifique exigée ?
4. **R1 avec ou sans figure** (cercle, droite, distance au centre) ? Sans figure, le lot ne dépend
   d'aucun outil.
5. **À côté du lot** : le point 3-002 « Rendre irréductible une fraction » (0 modèle) dit la même chose
   que 3-001 (3 modèles). Le laisser vide, ou y étiqueter les mêmes modèles ?

## 5. Décisions de David (2026-12-12 : « ok pour tes recos »)

1. Dix **modèles neufs** ; les trois modèles publiés ne bougent pas.
2. Les dix, **sans F1 v3** (doublon de la variation « argent de poche » publiée) : F1 garde deux variations.
3. Notation scientifique : **une seule case**, forme exigée et annoncée dans la consigne — à condition que
   le juge refuse `34×10^22` ; sinon deux cases, et le dire à David.
4. R1 en **texte seul**, sans figure (géométrie en refonte).
5. 3-002 **laissé vide** (même contenu que 3-001 ; ADR 0020 : un point par programme sur un modèle) ;
   le noter comme doublon dans les bornes.

## 6. Lot écrit (2026-12-12)

- Script `docs/wip/questions/lot-3-problemes.py` → 10 fichiers `scripts/questions/3-problemes/`, 30 variations,
  88 specs, chaque variation avec un coup de pouce ; erreurs prévues sur toutes les cases non arrondies.
- `create-questions` (simulation) : 10/10 verts ; 15 tirages par modèle relus ; 529 formules passées à
  `validateLatex` (MathLive) + accolades : 0 problème (`\unit` exclu, commande de l'appli).
- Base locale : créés puis mis à jour depuis une copie (les `id` locaux ne vont pas dans les fichiers du lot) ;
  aperçus admin capturés (`pnpm voir --compte admin --chrome`) de R1, N3 et F2 : rendu juste, 0 erreur de console.
- Décision 3 vérifiée : motif `a:number & gte(1) & lt(10) * 10^n:integer`, message « Écris le résultat en notation
  scientifique… » ; `3,4×10^23` juste, `34×10^22`, `0,34×10^24`, `340000` refusés (forme).
- Pièges rencontrés : variable `e` réservée (Euler) et `i` (imaginaire) → `f`, `w` ; messages d'erreur prévue
  réécrits par le juge (`10^3` → `10^{3}`, `[AB]` → `\left[ AB \right]`, `-(-10)` → `\left( -10 \right)`, décimal
  écrit avec un point) : écrire le message sous sa forme réécrite, sans décimal ; une spec de forme déclare
  `constraintViolations: ['form']` ; `1 × 10^23` est jugé perfectible (mantisse 1 écartée) ; deux erreurs prévues de
  même valeur sur un tirage (2(r − d) = h) → triplets choisis pour l'éviter.
- Prod, à lancer par **David** après le merge (depuis le dépôt principal à jour, chemin absolu) :
  `pnpm tsx scripts/create-questions.ts --dir /Users/david/Coding/js/ubumaths/scripts/questions/3-problemes --publier`

## 7. Brouillons en prod et rangement (2026-12-12)

- `create-questions --publier` lancé par David : 10 créés en brouillon. Identifiants : 01 `1764d709`,
  02 `ac63bdae`, 03 `eede19fb`, 04 `d95b5eff`, 05 `f0ad3ff0`, 06 `3a27da01`, 07 `65d05984`,
  08 `9fa43ab4`, 09 `b14419e7`, 10 `d9eb247d`.
- Migration générée : `supabase/migrations/20261212194451_questions_3_problemes_rangement_tags.sql`
  (+ fixture `rangement-tags/`), branche `feat/questions-3-problemes-rangement`, avec les `id` des
  fichiers. Accès : personne ne gagne ni ne perd d'accès (aucune règle ne change, brouillons seulement).
- #3911 mergée ; `db:migrate` le 2026-12-12 (seule migration en attente) ; relevé prod : les 10
  brouillons sur leur nœud, avec leur point (3-003 ×3, 3-007 ×4, 3-009 ×3).

## 8. Publication et clôture (2026-12-12)

- David valide tout (« je valide ») ; aucun verdict « À revoir » en base. `publier-lot.ts --publier` lancé par
  David : 10/10 publiés, vérifié en base.
- Décision 5 (3-002) : déjà faite, le point est archivé en base depuis le 2026-10-17 et signalé comme seul
  doublon du BO dans `docs/systeme/programmes/arbre-des-notions.md` ; rien à ajouter aux bornes.
