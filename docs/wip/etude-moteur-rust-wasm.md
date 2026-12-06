# Étude — un moteur de calcul en Rust compilé en WASM vaut-il le coup pour l'Atelier ?

_Étude du 2026-12-06, demandée par David. Aucun code de production, aucune branche. David tranche._

> **Décision de David, 2026-12-06** : on recommencera les mesures quand le chantier `lois-post-bac`
> sera terminé et que la machine sera moins chargée. D'ici là, rien n'est lancé en Rust. Les chiffres
> ci-dessous sont un premier relevé, pris sur une machine très chargée (§ 3.1).

## Recommandation en 10 lignes

1. **Non, pas maintenant.** Aucun calcul réel de l'élève ou du prof n'est lent : sur les 315 lignes
   du corpus de l'Atelier, la médiane est de 0,23 ms et la pire ligne prend 17,5 ms (Mac mini).
2. **Le symbolique (mathAST, 235 000 lignes, 16 000 tests) ne gagnerait rien** : ses arbres ont 5
   nœuds en médiane, et les faire passer entre JS et WASM coûte 20 à 90 fois l'opération elle-même.
3. **Le numérique gagnerait peu** : fonctions de répartition, égalité (× 0,95) ; grands entiers
   exacts, Rust plus lent à n = 1000 (× 0,6) ; grille de courbe implicite, × 1,6 à 1,9 seulement si
   la fonction est connue d'avance, ce qui n'est jamais le cas (c'est l'élève qui la tape).
4. **Seul vrai gain mesuré : la simulation** (1 000 × 1 000 tirages, × 4,5 à × 10), soit 3 à 7 ms
   gagnées sur un calcul qui en prend 8.
5. **Les lenteurs trouvées viennent des algorithmes**, pas du langage : six points, tous aux bornes
   maximales, tous corrigeables en TypeScript (§ 4.3).
6. **Le coût serait élevé pour un seul développeur** : deux langages, deux chaînes de build, des
   API aujourd'hui synchrones à rendre asynchrones, des tests à dédoubler.
7. **Alternative recommandée** : TypeScript optimisé là où une mesure le demande ; Web Worker si un
   calcul réel dépasse un jour 100 ms.
8. **La partie statistiques et probabilités est provisoire** : le chantier `lois-post-bac` n'a pas
   encore de code. À reprendre à sa clôture, liste des mesures au § 6.
9. **Critère chiffré pour rouvrir la question** au § 7 ; pas de brouillon d'ADR puisque la
   recommandation est de ne pas y aller.
10. **Limite principale** : tout est mesuré sur le Mac mini (Node, moteur de Chrome), rien sur
    iPhone ni Safari.

## 1. Lectures préalables

- `docs/adr/` (50 décisions) : aucune ne porte sur un moteur de calcul en Rust ou en WASM. Le WASM
  n'y apparaît que pour Typst (ADR 0004, PDF dans le navigateur) et pour QuickJS-wasm, écarté
  (ADR 0039).
- Décisions qui cadrent l'étude :
  - ADR 0001 et 0015 : la correction tourne dans le navigateur, sauf les évaluations notées,
    corrigées par le serveur. Le moteur doit donc tourner des deux côtés.
  - ADR 0007 et 0024 : un seul moteur de simplification. Une seconde implémentation en Rust irait
    contre l'esprit de cette décision tant que les deux coexisteraient.
  - ADR 0048 et 0049 : le calcul est un étage sans mémoire (registre des commandes, géométrie,
    formules de la grille), appelé de façon synchrone par l'Atelier, la calculatrice et `pnpm math`.
- `docs/systeme/mathast/README.md` : bibliothèque pure, sans réseau ni `eval`.

## 2. Inventaire des moteurs

Comptages du 2026-12-06 par `wc -l` et `grep` des `it(` / `test(` (les `it.each` comptent pour un).

| Moteur                               | Code hors tests              | Tests (cas)          | Nature                                                                                                                        | Où il tourne                  | Dépendance de calcul      |
| ------------------------------------ | ---------------------------- | -------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ----------------------------- | ------------------------- |
| `src/lib/mathAST/`                   | 626 fichiers, 235 081 lignes | 640 fichiers, 16 029 | Symbolique sur des arbres (réécriture, motifs), entiers exacts en `BigInt` (120 fichiers)                                     | Navigateur et serveur         | Aucune                    |
| dont `cli/` (registre des commandes) | 94 fichiers, 28 196 lignes   | 1 148                | Aiguillage vers les moteurs                                                                                                   | Navigateur, `pnpm math`       | Aucune                    |
| `src/lib/atelier/`                   | ~35 300 lignes               | 315 fichiers         | Mémoire des objets, affichage, appels du registre                                                                             | Navigateur                    | Aucune                    |
| `src/lib/geometry-core/`             | 77 fichiers, 37 392 lignes   | 174 fichiers, 3 562  | Un tiers numérique (~12 500 lignes : Newton, échantillonnage, lieux, courbes implicites), le reste langage de figure et rendu | Navigateur                    | Aucune (`zod`, `roughjs`) |
| `src/lib/constructions-v2/`          | 40 fichiers, 13 733 lignes   | 29 fichiers, 474     | Animation, aucun solveur                                                                                                      | Navigateur (1 import serveur) | Aucune                    |
| `src/lib/statistics/`                | 21 fichiers, 2 926 lignes    | 202                  | Lois exactes en fractions (`BigInt`), densités en flottants, simulation                                                       | Navigateur                    | Aucune                    |
| `src/lib/calculator/`                | 3 802 lignes                 | 332                  | Calculatrice                                                                                                                  | Navigateur                    | Aucune                    |
| `src/lib/grapheur/`                  | 4 840 lignes                 | 515                  | Racines par dichotomie, intersections, intégrale                                                                              | Navigateur                    | Aucune                    |
| `src/lib/ciphers/`                   | 2 062 lignes                 | 216                  | Arithmétique modulaire sur `number`                                                                                           | Navigateur                    | Aucune                    |
| `src/lib/math/` (intervalles)        | 1 930 lignes                 | 305                  | Intervalles                                                                                                                   | Les deux                      | Aucune                    |

Autres faits utiles :

- **Aucune bibliothèque de calcul n'est utilisée.** `mathjs` figure dans `package.json` mais aucun
  fichier de `src/` ne l'importe.
- **Le serveur utilise bien les moteurs** : 34 fichiers serveur importent mathAST, les questions,
  les statistiques ou la géométrie (correction des évaluations, publication et relecture des
  modèles).
- **Forme des arbres** : objets JS simples, discriminés par `type` (29 variantes, `types.ts`),
  sérialisables en JSON.
- **WASM déjà présent dans l'appli** : Typst et Pyodide, chargés depuis un CDN à la demande ; la
  CSP autorise `wasm-unsafe-eval`. Aucun fichier `.wasm` dans le dépôt.
- **Tout le calcul de l'Atelier est synchrone, sur le fil principal**, sans Web Worker (le seul
  Worker de l'appli est celui de Pyodide).
- **Points d'entrée appelés par l'Atelier** : `WebReplEngine.execute`
  (`mathAST/cli/web/web-repl-engine.ts`), avec un contexte de calcul fabriqué par
  `atelier/engine.ts` ; puis `pedagogical-simplify` (développer, factoriser), `differentiation`,
  `limits`, `integration`, `reciprocal`, `cli/core/law-commands.ts` (lois), `src/lib/statistics/`
  (séries, simulation), `geometry-core/compute/` (mesures).
- **Chantier `lois-post-bac`** : phase 0 du lot 1 validée, aucun code. Prévu : Poisson, Student,
  khi-deux, quantiles de toutes les lois, aire coloriée à bornes glissantes, loi d'une somme,
  calculs précis en queue, n > 1000 ; puis tests et intervalles de confiance ; puis graphiques de
  données et de simulation.

## 3. Mesures

### 3.1 Contexte

- Machine : Mac mini, Apple M6, 12 cœurs, 24 Go. Node 22.23.3 (moteur V8, celui de Chrome), code
  lancé par `tsx`, sans bundle Vite. Rust 1.100.1, cible `wasm32-unknown-unknown`, profil
  `release` (`opt-level=3`, `lto`).
- Échauffement puis 20 à 30 répétitions par cas (5 au-delà de 200 ms) ; on lit la **médiane**.
- **La machine était très chargée** (charge moyenne de 19 à 40 pour 12 cœurs : les trois séries de
  mesures tournaient ensemble, avec d'autres sessions). Les médianes sont des bornes hautes, les
  maxima sont peu fiables.
- **Rien n'est mesuré sur iPhone ni dans Safari.** Ni la vitesse du JS, ni celle du WASM, ni le
  comportement des grands entiers n'y sont connus.
- Scripts jetables, dans le scratchpad de la session (ils peuvent disparaître) :
  `/private/tmp/claude-501/s/368452433038/scratchpad/mesures-symbolique/`,
  `/private/tmp/claude-501/s/368452433038/scratchpad/mesures-numerique/`,
  `/private/tmp/claude-501/s/368452433038/scratchpad/banc-wasm/`.

### 3.2 Calcul symbolique sur des cas réels

**Corpus de l'Atelier** (`tests/fixtures/mathast/registre-corpus.ts`, 315 lignes, moteur neuf par
ligne) :

| Mesure                                                  | Valeur            |
| ------------------------------------------------------- | ----------------- |
| Médiane                                                 | 0,23 ms           |
| 90 % des lignes sous                                    | 2,98 ms           |
| 99 % des lignes sous                                    | 13,3 ms           |
| Ligne la plus lente                                     | 17,5 ms           |
| Somme des 315 lignes                                    | 340 ms            |
| Lignes sous 1 ms / de 1 à 5 ms / de 5 à 20 ms / au-delà | 240 / 55 / 20 / 0 |

Lignes les plus lentes : `.dériver (x^2+1)*e^x/2` 17,5 ms · `.dériver (x+1)e^x/4` 15,3 ms ·
`.intégrer e^x de 0 à 1` 14,2 ms · `.réciproque sin(x)` 13,3 ms · `(1+1/1000)^1000` 13,2 ms ·
`.intégrer x^2 de 0 à 1` 11,9 ms.

**Correction d'une réponse** (`parseLatex` + `areEquivalent`, 468 paires) : médiane 0,029 ms, 99 %
sous 0,48 ms, maximum 16,8 ms. Hors grosses puissances (`(1+1/1000)^1000`), tout est sous 0,5 ms.
Réserve : ces paires viennent des tests et du corpus, pas de vraies réponses d'élèves, et le chemin
complet `validateAnswer` n'a pas été chronométré.

**Chargement à froid** : import du moteur 419 ms en médiane sous `tsx`, transpilation comprise ;
ce chiffre surestime le chargement d'un bundle compilé et ne dit rien du navigateur.

**Où part le temps** (profils CPU des cas les plus lents) :

| Cas                      | Diagnostic              | Preuve                                                                                                                                                                          |
| ------------------------ | ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `.dériver (x^2+1)*e^x/2` | Algorithme              | Une dérivation d'un arbre de 9 nœuds fait 217 mises au propre (`tidy`), 10 454 `mapNode`, 8 539 `hashMathNode`, ~390 000 appels de fonctions. Profil plat, ramasse-miettes 7 %. |
| `.réciproque sin(x)`     | Algorithme              | 230 `normalize`, 6 541 `mapNode` ; `evaluateToRational` répété (13,6 %).                                                                                                        |
| `.intégrer e^x de 0 à 1` | Numérique               | 80 % dans le balayage de points qui cherche les singularités (`scanDiscontinuity`, fonction compilée de `eval/compile.ts`).                                                     |
| `(1+1/1000)^1000`        | Écriture d'une fonction | 83 % dans `bitLength` + `gcd` : `bitLength` vaut `x.toString(2).length` (`normal/rational.ts:603`), rappelé à chaque tour du pgcd sur des entiers de ~10 000 bits.              |

**Taille des arbres** (280 lignes du corpus) : 5 nœuds en médiane, 21 au maximum ; 208 octets en
JSON en médiane, 941 au maximum.

### 3.3 Calcul numérique existant (TypeScript)

Statistiques et probabilités (`src/lib/statistics/`) :

| Cas                                                      | Taille              | Médiane                                                       |
| -------------------------------------------------------- | ------------------- | ------------------------------------------------------------- |
| Binomiale exacte, p = 1/3                                | n = 50 / 200 / 1000 | 0,01 / 0,02 / 0,49 ms                                         |
| Binomiale exacte, p = 0,37                               | n = 50 / 200 / 1000 | 0,02 / 0,17 / 6,2 ms                                          |
| Binomiale exacte, p à 15 chiffres (borne du code)        | n = 1000            | **156 ms**, plus 253 ms pour convertir le résultat en décimal |
| Loi normale, répartition ou quantile                     | 1 appel             | 30 à 47 ns                                                    |
| Simulation d'un dé                                       | 100 000 tirages     | 1,8 ms                                                        |
| Échantillons d'un dé                                     | 1 000 × 1 000       | 26 ms                                                         |
| Échantillons d'une loi normale                           | 1 000 × 1 000       | **126 ms**                                                    |
| Moyenne, écart type, quartiles                           | 30 / 10 000 valeurs | 0,01 / 0,93 ms                                                |
| Régression en flottants                                  | 30 / 10 000 points  | 0,006 / 0,14 ms                                               |
| Régression exacte en fractions                           | 30 / 10 000 points  | 0,11 / 59 ms                                                  |
| Ligne de loi par le registre (`.binomial X 1000 0,37 …`) | 1 ligne             | 4,6 ms                                                        |

Géométrie (`src/lib/geometry-core/`) :

| Cas                                                            | Médiane        |
| -------------------------------------------------------------- | -------------- |
| Échantillonner une courbe, 200 points                          | 0,04 à 0,21 ms |
| Courbe implicite, grille 200 × 200                             | 1,0 à 5,4 ms   |
| Intersection de deux courbes paramétrées                       | 0,22 à 0,41 ms |
| Lieu de 200 points                                             | 1,0 à 1,9 ms   |
| Déplacer un point d'une figure de 22 objets et tout recalculer | 0,02 à 0,19 ms |

Le budget d'une image fluide est de 16 ms : le calcul de géométrie en consomme environ 1 %. Le
rendu SVG n'a pas été mesuré, et ce n'est pas un calcul qu'un moteur Rust remplacerait.

Grapheur, sur une expression jamais vue : analyse complète d'une fonction (racines, extremums,
asymptotes) 3 à 34 ms ; intégrale 11 à 17 ms. Rappelée, la même expression répond en 0,05 ms
(mémoïsation).

Évaluation numérique (`mathAST/eval/compile.ts`) : la fonction compilée par le moteur coûte de 1,0
à 5,3 fois le JS écrit à la main (10 à 88 ns par évaluation).

Dépassements : au-delà de 100 ms, seulement la binomiale à 15 chiffres et les échantillons d'une
loi normale, tous deux à la borne maximale du code. Entre 16 et 100 ms : régression exacte sur
10 000 points, analyse à froid de `(x²−1)/(x−2)`, échantillons 1 000 × 1 000.

Profils des plus lents : binomiale exacte, 96 % dans les grands entiers ; échantillons d'une loi
normale, 69 % dans `normalQuantile`, appelé une fois par tirage (tirage par inversion, choix écrit
dans `simulation.ts`) ; régression exacte, 68 % dans le pgcd ; analyse du grapheur, 33 % dans
`extractPerfectPower` (symbolique).

### 3.4 JS contre Rust/WASM, mêmes algorithmes

Bancs écrits pour l'étude, sans code de bibliothèque. Rapport = temps JS ÷ temps WASM (au-dessus de
1, le WASM gagne).

| Banc                                                | JS               | WASM                 | Rapport    |
| --------------------------------------------------- | ---------------- | -------------------- | ---------- |
| Répartition de Student (bêta incomplète), par appel | 80 ns            | 83 ns                | 0,96       |
| Répartition binomiale en flottants, par appel       | 106 ns           | 111 ns               | 0,95       |
| Quantile par bissection (50 évaluations)            | 4,4 µs           | 4,6 µs               | 0,89       |
| Bernoulli 1 000 × 1 000, JS courant                 | 7,5 à 8,0 ms     | 0,7 à 0,9 ms         | **9 à 10** |
| Bernoulli 1 000 × 1 000, JS optimisé à la main      | 4,0 ms           | 0,9 ms               | **4,5**    |
| Loi normale (Box-Muller), 100 000 tirages           | 1,5 à 1,7 ms     | 1,1 à 1,2 ms         | 1,4        |
| C(1000, 500) exact                                  | 57 µs (`BigInt`) | 85 µs (`num-bigint`) | 0,67       |
| P(X ⩽ 500) exacte, binomiale n = 1000               | 112 µs           | 182 µs               | 0,61       |
| Mêmes calculs exacts à n = 100                      | 2,3 à 3,0 µs     | 1,5 à 2,4 µs         | 1,25 à 1,5 |

Grille 200 × 200 (cœur d'une courbe implicite), par grille, pour `x²+y²−4` puis pour une
expression chargée (sinus, racine, exponentielle) :

| Variante                                        | Simple  | Chargée |
| ----------------------------------------------- | ------- | ------- |
| JS, fonction écrite en dur                      | 0,14 ms | 0,92 ms |
| WASM, fonction écrite en dur en Rust            | 0,07 ms | 0,58 ms |
| WASM qui rappelle la fonction JS à chaque point | 0,46 ms | 0,97 ms |
| WASM avec un interpréteur d'expression en Rust  | 0,60 ms | 2,18 ms |
| JS avec un interpréteur d'arbre                 | 1,40 ms | 5,68 ms |
| JS avec une fonction fabriquée à la volée       | 0,37 ms | 0,94 ms |

La fonction de l'élève n'est connue qu'à l'exécution. Le WASM ne garde donc pas son avantage de
× 1,6 à 1,9 : un interpréteur Rust est 1,6 à 2,3 fois **plus lent** qu'une fonction JS fabriquée à
la volée.

### 3.5 Coût du passage entre JS et WASM

- Appel vide : 1,8 ns. Négligeable.
- Tableau de 10 000 nombres : 4,2 µs pour l'aller et le retour. Négligeable.
- Arbres d'expression, aller-retour sans rien calculer :

| Taille de l'arbre | Remplacer x par 2, tout en JS | Aller-retour par JSON | Aller-retour par `serde-wasm-bindgen` |
| ----------------- | ----------------------------- | --------------------- | ------------------------------------- |
| 15 nœuds          | 0,18 µs                       | 8,7 µs                | 26 µs                                 |
| 60 nœuds          | 1,0 µs                        | 33 µs                 | 80 µs                                 |
| 400 nœuds         | 6,7 µs                        | 208 µs                | 553 µs                                |

Le passage coûte 20 à 90 fois l'opération. Et l'opération elle-même, écrite en Rust de façon
directe, est plus lente qu'en JS (10,9 µs contre 6,7 µs à 400 nœuds), parce qu'elle clone des
chaînes et des boîtes. Un moteur symbolique en Rust ne serait rentable qu'en gardant tous les
arbres côté Rust, donc en réécrivant tout mathAST d'un bloc.

### 3.6 Poids et chargement d'un module WASM

| Module                                   | Brut   | Compressé (gzip) | Compilation Rust à froid |
| ---------------------------------------- | ------ | ---------------- | ------------------------ |
| Noyau numérique seul                     | 36 Ko  | 14 Ko            | 0,5 s                    |
| + grands entiers (`num-bigint`)          | 92 Ko  | 34 Ko            | 3,1 s                    |
| + JSON (`serde_json`)                    | 168 Ko | 63 Ko            | 9,5 s                    |
| + `wasm-bindgen` et `serde-wasm-bindgen` | 155 Ko | 55 Ko            | 10,2 s                   |

Compilation et instanciation dans Node : moins de 0,5 ms. Pour comparaison, les morceaux JS du
build local du 2026-11-11 qui contiennent le moteur pèsent de l'ordre de 0,8 à 1,6 Mo bruts (0,2 à
0,45 Mo compressés) ; chiffre approximatif, build ancien.

## 4. Analyse

### 4.1 Candidats à Rust/WASM

| Candidat                                           | Gain attendu                                                             | Coût de réécriture                                      | Risque de régression                                                                                                    | Avis                                              |
| -------------------------------------------------- | ------------------------------------------------------------------------ | ------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------- |
| mathAST entier (symbolique)                        | Nul à négatif : pire cas réel 17,5 ms, et il vient de l'algorithme       | 235 000 lignes et 16 000 tests, des mois à plein temps  | Très fort : deux moteurs pendant toute la transition, contre l'ADR 0007 ; chaque écart du registre à corriger deux fois | Non                                               |
| Une partie de mathAST (dérivation, simplification) | Négatif : le passage des arbres coûte 20 à 90 fois l'opération           | Élevé, les modules s'appellent entre eux par des arbres | Fort                                                                                                                    | Non                                               |
| Géométrie numérique (Newton, lieux, grilles)       | 1 à 3 ms au mieux par grille ; rien sur un déplacement de point (0,2 ms) | ~12 500 lignes, 3 562 tests à garder verts              | Moyen : les fonctions tapées par l'élève restent en JS                                                                  | Non                                               |
| Lois en flottants (répartitions, quantiles)        | Nul (× 0,95)                                                             | Faible                                                  | Faible                                                                                                                  | Non                                               |
| Lois exactes en grands entiers                     | Négatif à n = 1000 (× 0,6)                                               | Faible                                                  | Faible                                                                                                                  | Non                                               |
| Simulation                                         | × 4,5 à × 10, soit 3 à 7 ms gagnées sur 8 ms                             | Faible (noyau de 14 Ko compressés)                      | Moyen : les tirages à graine doivent rester identiques au bit près, deux générateurs à garder d'accord                  | Pas aujourd'hui, seul candidat crédible plus tard |

### 4.2 Contraintes

- **API synchrones.** `WebReplEngine.execute`, `areEquivalent`, `validateAnswer` sont synchrones et
  appelés partout. Un module WASM se charge de façon asynchrone : soit on le charge au démarrage
  (poids payé par toutes les pages), soit on rend asynchrones les appelants, Atelier compris.
- **SSR SvelteKit et serveur.** Le moteur tourne aussi sur le serveur (34 fichiers) : il faudrait
  initialiser le module dans les fonctions Vercel et au rendu serveur, avec deux chemins de
  chargement à tenir.
- **Build Vercel.** Soit Rust s'installe à chaque build (temps en plus, à mesurer, et un build déjà
  sensible à la mémoire, même si Vite 8 a ramené le pic à 4,9 Go sur 8), soit on commite le `.wasm`
  compilé : un binaire dans un dépôt public, que rien ne relie à sa source sans une garde de CI.
- **CI.** Une étape Rust de plus (compilation 1 à 10 s à froid selon les dépendances, hors
  installation de l'outillage, 58 s pour `wasm-bindgen-cli`), plus des tests Rust à côté de vitest.
  La CI dure aujourd'hui environ 7 min.
- **Poids sur iPhone.** Le module s'ajouterait au JS du moteur, il ne le remplacerait pas : + 14 à
  63 Ko compressés. Supportable en chargement paresseux.
- **Dépôt public et `extern/`.** Réécrire en Rust ne change rien à la règle : on s'inspire, on ne
  copie ni ne traduit.
- **Un seul développeur.** Deux langages, deux outillages, deux jeux de tests, et des agents à
  briefer sur les deux.

### 4.3 Lenteurs trouvées : toutes d'algorithme

Aucune n'est ressentie par un élève aujourd'hui, toutes sont aux bornes. Les gains ne sont pas
mesurés : ce sont des pistes.

1. `bitLength` par `toString(2)` dans `normal/rational.ts` : 83 % du temps de `(1+1/1000)^1000`
   (13 à 17 ms).
2. Dérivation : 217 mises au propre pour un arbre de 9 nœuds (17,5 ms).
3. Échantillons d'une loi normale : un quantile par tirage (126 ms pour 1 000 × 1 000). Un autre
   tirage changerait les suites à graine : c'est une décision, pas une retouche.
4. Binomiale exacte à p décimal : 6 ms à deux chiffres, 156 ms à quinze.
5. Régression exacte sur 10 000 points : pgcd à chaque opération (59 ms).
6. Analyse du grapheur à froid : `extractPerfectPower` (34 ms sur une fraction rationnelle).

## 5. Alternatives

| Alternative                                | Ce qu'elle apporte                                                  | Ce qu'elle coûte                                                                                                       | Avis                                                   |
| ------------------------------------------ | ------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------ |
| TypeScript optimisé, sur mesure            | Traite les six lenteurs à la racine ; tests existants inchangés     | Quelques heures par point                                                                                              | Recommandée, au cas par cas                            |
| Web Worker                                 | Ne rend rien plus rapide mais libère l'écran pendant un calcul long | API de l'Atelier à rendre asynchrone pour le calcul déporté                                                            | À garder pour le jour où un calcul réel dépasse 100 ms |
| Bibliothèque existante (JS ou WASM)        | Lois et tests tout faits                                            | Contraire à la décision D8 de `lois-post-bac` (on réimplémente) ; et les répartitions ne sont pas plus rapides en WASM | Non, sauf demande de David                             |
| Rust limité au numérique, symbolique en TS | Gain réel sur la simulation seulement                               | Tout le coût d'outillage du § 4.2 pour 3 à 7 ms                                                                        | Pas aujourd'hui                                        |
| Rust pour tout                             | Rien de mesurable                                                   | Voir § 4.1                                                                                                             | Non                                                    |

## 6. Statistiques et probabilités : partie provisoire

David, le 2026-12-06 : le chantier `lois-post-bac` est en cours, l'analyse est à reprendre quand il
sera terminé. Les mesures du § 3.3 portent sur le code d'avant le chantier.

La reprise refait **toutes** les mesures du § 3 (symbolique, numérique, bancs Rust/WASM), pas
seulement les statistiques, sur une machine au repos : une seule série à la fois, aucune autre
session en cours. Les scripts de ce premier relevé sont gardés hors du dépôt (§ 10, point 7).

À mesurer à la clôture du chantier, sur les cas de ses propres tests :

- quantiles de Student, du khi-deux et de Poisson (boucles d'inversion) ;
- calculs en queue de distribution et binomiale au-delà de n = 1000 ;
- loi d'une somme (un produit de convolution croît comme le carré de la taille : candidat sérieux) ;
- aire coloriée à bornes glissantes et nuage de points déplaçable : temps par image, budget 16 ms ;
- simulation du théorème central limite aux bornes de `SIMULATION_LIMITS` ;
- tests et intervalles de confiance sur des listes de 10 000 valeurs.

## 7. Si la question se rouvre : critère et pilote

Rouvrir seulement si les trois conditions sont réunies :

1. un cas réel (ligne du corpus, modèle publié, cas d'un test de `lois-post-bac`) dépasse **100 ms
   en médiane sur un iPhone**, ou 50 ms sur le Mac mini ;
2. son profil montre **plus de 70 % du temps dans des boucles sur des nombres flottants**, sur une
   fonction connue à la compilation (ni arbre, ni grand entier, ni fonction tapée par l'élève) ;
3. une optimisation en TypeScript, bornée à une journée, ne l'a pas ramené sous le seuil.

Pilote, le cas échéant : un seul noyau numérique (la simulation), sans dépendance, chargé à la
demande, avec la version TypeScript gardée comme référence des tests. **Abandon** si le gain mesuré
dans Safari sur iPhone est inférieur à × 3, si le module dépasse 20 Ko compressés, ou si la CI
s'allonge de plus de 30 s. Un brouillon d'ADR ne s'écrirait qu'à ce moment-là.

## 8. Ce qui n'a pas été mesuré

- Safari et iPhone (JavaScriptCore), pour le JS comme pour le WASM.
- Le chemin complet de l'Atelier (`runInput`, classe `Atelier` à runes) et `validateAnswer` ;
  seuls le registre des commandes et `areEquivalent` ont été chronométrés.
- De vraies réponses d'élèves pour la correction.
- Le rendu (SVG, MathLive, Svelte), la mémoire, le chargement d'un bundle compilé.
- Le temps d'un build Vercel avec Rust.
- Tout ce que `lois-post-bac` ajoutera (§ 6).

## 9. Questions pour David

1. **On s'arrête là pour Rust, et on rouvre à la fin de `lois-post-bac` avec le critère du § 7 ?**
   Exemple : si la « loi d'une somme » met 300 ms sur un iPhone et qu'une journée de TypeScript ne
   suffit pas, on lance le pilote ; sinon on ne fait rien.
2. **Veux-tu une mesure sur iPhone avant de classer le sujet ?** Tout est mesuré sur le Mac mini.
   Exemple : la dérivée la plus lente prend 17 ms ici ; sur un vieil iPhone d'élève c'est peut-être
   50 ou 100 ms, je ne le sais pas. Il faudrait une petite page de développement qui chronomètre le
   corpus, donc un peu de code, hors du cadre de cette étude.
3. **Que faire des six lenteurs du § 4.3 ?** Aucun élève ne les ressent aujourd'hui. Exemple :
   `(1+1/1000)^1000` met 17 ms au lieu de 2 ou 3 probablement. Les laisser dans ce rapport, ou les
   inscrire quelque part pour les traiter ?
4. **Le tirage d'une loi normale reste-t-il « par inversion » ?** Exemple : 1 000 échantillons de
   1 000 tirages prennent 126 ms ; une autre méthode de tirage irait environ 8 fois plus vite mais
   une même graine ne donnerait plus les mêmes nombres.
5. **Rust reste-t-il installé sur le Mac mini ?** Il occupe environ 770 Mo (`~/.cargo`,
   `~/.rustup`, avec `wasm-bindgen` et `wasm-opt`). Il ne sert à rien tant que la question n'est
   pas rouverte ; `rustup self uninstall` l'enlève.
6. **Veux-tu un relevé nocturne du temps de calcul du corpus ?** Exemple : aujourd'hui les 315
   lignes prennent 340 ms au total ; la tâche de nuit pourrait alerter si ce total double, comme
   elle le fait déjà pour la CI.

## 10. Décisions de David (2026-12-06, « je valide tes recos »)

1. **Rust** : rien n'est lancé. Toutes les mesures du § 3 se refont à la clôture de `lois-post-bac`,
   machine au repos, une série à la fois : elles sont prises par la tâche de nuit, jamais à la main
   en journée (déroulé : [etude-rust-wasm-progress.md](etude-rust-wasm-progress.md)).
2. **iPhone** : mesuré à la reprise, dans la même campagne (petite page de développement qui
   chronomètre le corpus).
3. **Les six lenteurs du § 4.3** : pas de chantier, elles restent dans ce rapport. `bitLength` se
   corrige à la première occasion où `normal/rational.ts` est touché. La binomiale à p décimal, la
   régression exacte et le tirage normal ont été signalés à la session `lois-post-bac` le
   2026-12-06. La dérivation (217 mises au propre) est à signaler à `fusion-moteurs` quand ce
   chantier rouvrira : il n'a pas de session ouverte aujourd'hui.
4. **Tirage d'une loi normale** : l'inversion reste. À revoir seulement si le lot 3 de
   `lois-post-bac` anime la simulation en continu, en commençant par le calcul du quantile.
5. **Rust reste installé** sur le Mac mini (rustup, cible `wasm32-unknown-unknown`,
   `wasm-bindgen-cli`, `wasm-opt`).
6. **Relevé nocturne du temps de calcul du corpus** : oui, posé en premier à la reprise par une
   petite PR ; c'est lui qui porte les nouvelles mesures. Sur la convention de `pnpm durees` (référence changée par David seul, alerte au-delà de 1,5 fois).
7. **Scripts du premier relevé** : copiés hors du dépôt dans `~/Coding/js/ubumaths-etude-rust-wasm/`
   (trois dossiers : `mesures-symbolique`, `mesures-numerique`, `banc-wasm`).
8. **Rappel de la reprise** : demandé le 2026-12-06 à la session `lois-post-bac`, qui l'ajoute à la
   liste de clôture de son journal : « refaire les mesures de `docs/wip/etude-moteur-rust-wasm.md` ».
