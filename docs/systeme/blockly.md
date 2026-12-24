---
rubrique: outils
couvre:
  - 'src/lib/shared/blockly/**'
  - 'src/lib/components/blockly/**'
  - 'src/routes/(public)/blocs/**'
  - 'src/routes/api/blockly-exercises/**'
  - 'src/lib/server/blockly-exercises.ts'
  - 'src/lib/server/blockly-exercises-pages.ts'
  - 'src/lib/server/blockly-exercise-assignments.ts'
  - 'src/routes/(public)/tortue/**'
  - 'src/routes/(public)/programmes-de-calcul/**'
  - 'static/blockly/**'
verifie: 2026-12-13
---

# Programmer avec des blocs (Blockly)

> Écrite à partir du code (chantiers `blockly`, `tortue-variables`, `tortue-nombres`,
> `blockly-playground`, `blockly-suites`, journaux archivés dans `docs/archive/wip/`). Revérifiée en entier le 2026-12-08 (`verifie:`).

## En clair

### Ce que ça fait

L'élève **programme en assemblant des blocs**, comme dans Scratch : il pioche des blocs dans une
colonne à gauche (« Afficher », « Calcul », « Boucles »…) et les emboîte. C'est l'algorithmique par
blocs du programme du collège, et un relais vers Python au lycée : chaque programme peut se lire
en Python (« Voir en Python »), mais seulement pour le regarder.

On programme à quatre endroits, tous ouverts sans compte :

- **Blocs** (dans la barre de gauche) : la page pour programmer librement. Tous les blocs y sont :
  afficher, calculs, variables, conditions, boucles, texte, listes, fonctions, tortue, et
  « demander un nombre ». Ce que le programme affiche s'écrit dans une **console**. Si le programme
  fait dessiner la tortue, un quadrillage apparaît. Une erreur s'affiche en français, et le bloc
  fautif est surligné. Le dernier programme reste sur l'appareil ; « Effacer tout » l'oublie ;
- **La Tortue** : une tortue qui dessine sur un quadrillage, en avançant et en tournant, avec une
  animation (« Tout de suite » saute à la fin). Trois choix de blocs : « base », « 4e » (avec
  des variables et des calculs) et « 3e » (avec des conditions) ;
- **Programmes de calcul** : « choisir un nombre, ajouter 2, multiplier par 4… ». On essaie le
  programme sur un nombre (« Essayer avec »), avec les blocs de 5e, de 4e ou de 3e ;
- **Exercices Blocs** (dans la barre de gauche) : des exercices écrits par le prof. L'élève lit
  la consigne, part d'un programme de départ, et clique sur « Vérifier » : Chiphre essaie son
  programme sur plusieurs cas, dont certains cachés, et dit lesquels sont réussis.

Les deux pages La Tortue et Programmes de calcul ne sont plus dans la barre de gauche depuis le
2026-12-09 : on y arrive depuis Blocs.

<!-- capture: /blocs/exercices/b10c0000-0000-4000-8000-000000000001 format=ordi -->

![Un exercice Blocs, « Somme de 1 à n », sur ordinateur : la consigne, l'exigence « Utilise une boucle », « Vérifier » sur 2 cas dont 1 caché, et deux blocs de départ figés, en pointillés](images/blockly-exercice.webp)

**Un exercice Blocs**, pour le prof, se compose ainsi :

- une consigne et un niveau (école, collège, lycée) ;
- un **programme de départ**. Le prof peut **figer** des blocs : l'élève ne peut ni les bouger ni
  les effacer, et ils s'affichent en pointillés ;
- des **cas** : par exemple, « n vaut 4 ». Un cas est visible ou caché. Pour un cas caché, l'élève
  ne voit que « Réussi » ou « Pas encore », parfois avec un court message d'erreur, jamais les
  nombres ni les lignes attendues ;
- ce qui est attendu : soit les lignes que la console doit afficher pour chaque cas, soit la
  solution du prof, lancée sur les mêmes cas, dont on compare ce qu'elle affiche ou dessine ;
- des **exigences** : utiliser une boucle, une condition ou une fonction, au plus N blocs, des
  blocs interdits.

Avant d'enregistrer, Chiphre vérifie que la solution du prof réussit tous les cas et tient les
exigences.

Le prof **donne** ensuite l'exercice, le sien ou un exercice public, de deux façons :

- « **Ouvrir à une classe** » : sans date limite, car l'échéance se donne dans le cahier de texte ;
- « **Donner à des élèves choisis** » : avec une date limite si on veut. L'exercice arrive dans
  « Mon travail » de l'élève, une carte qui mène à l'exercice. Ouvert à une classe, il n'y arrive
  pas : on y mène par le cahier de texte.

Dans les deux cas, le prof peut fixer un nombre d'essais. Sur un exercice donné, **chaque
« Vérifier » de l'élève est un essai enregistré** ; « Lancer » reste libre. La page
« Résultats » montre, par élève, « Réussi », « Pas encore » ou « Pas commencé », le nombre
d'essais et la date du dernier. Le prof peut ouvrir chaque essai : le programme de l'élève, en
lecture seule, et ce que Chiphre lui a répondu. Un exercice se cite aussi dans le cahier de texte
(« Ajouter au cahier de texte »).

**Dans une question**, la tortue et les programmes de calcul servent aussi de réponse :

- **tortue** : l'élève assemble son programme dans la carte. Il est jugé sur son **dessin** :
  au même endroit, ou à la même forme près (déplacée, tournée d'un quart de tour, retournée…),
  selon le modèle. Le modèle peut limiter le nombre de blocs (« Au plus 3 blocs ») ;
- **programme de calcul** : jugé sur ce qu'il affiche pour plusieurs nombres de départ. En 3e, il
  peut **tirer au hasard** (« nombre aléatoire entre 1 et 6 ») : il est alors jugé sur ce qu'il
  _peut_ afficher, et avec quelles chances. Pour juger, rien n'est tiré : Chiphre donne au dé
  chacune de ses valeurs et compte, comme dans un tableau à double entrée (deux dés : 36 cas).

Après la validation, la tortue montre le dessin de l'élève en vert ou en rouge, avec le dessin
attendu en pointillés (jamais dans une évaluation notée). Le programme de calcul passe dans un
cadre vert ou rouge. Le corrigé montre « Ton programme » et « Un programme juste », plus, pour le
calcul, un tableau de ce que chaque programme affiche (ou, avec du hasard, des résultats possibles
et de leurs chances : « 7 : 6 sur 36 »). Sur une fiche PDF, la question devient un
cadre « À faire sur Chiphre » (sous la figure à reproduire, pour la tortue).

### Comment s'en servir

1. **Élève, pour programmer librement** : « Blocs » dans la barre de gauche → assembler les blocs
   → « Lancer ». Sur téléphone, deux onglets : « Blocs » et « Résultat ».
2. **Élève, pour un exercice** : « Exercices Blocs » → choisir un exercice → compléter le programme
   → « Lancer » pour essayer, puis « Vérifier ». « Recommencer » remet le programme de départ. Sur
   un exercice donné par le prof, la page de l'exercice montre aussi les essais faits et « Mes
   essais » (« Reprendre ce programme »).
3. **Prof, pour créer** : « Exercices Blocs » → « Nouvel exercice ». Écrire la consigne, le départ
   (clic droit sur un bloc → « Figer ce bloc », ou « Tout figer »), la solution, les cas et les
   exigences, puis « Essayer » pour voir la page de l'élève, et « Créer l'exercice » (« Enregistrer »
   quand on le modifie). « Mes exercices »
   liste ses exercices, avec « Donner », « Résultats », et les copies et archives.
4. **Prof, pour donner** : sur la page de l'exercice, « Donner » → « Ouvrir à une classe » ou
   « Donner à des élèves choisis ». Suivre ensuite les « Résultats ».
5. **Prof, dans une question** : un modèle de question peut porter un bloc tortue ou programme de
   calcul (voir la doc des questions et d'ubumark).

### Les décisions et pourquoi

- **Chiphre lit les blocs lui-même et ne lance jamais de JavaScript** (ADR 0039, 2026-11-14).
  Blockly sait transformer les blocs en JavaScript, et le premier prototype lançait ce code. Une
  revue de sécurité a montré qu'un programme pouvait s'en échapper et agir avec la session de
  l'élève. Chiphre suit donc les blocs un par un et refuse tout bloc qu'il ne connaît pas. Le
  prototype a été retiré le 2026-11-16. Le Python n'est qu'un aperçu.
- **Le serveur rejoue le programme pour le juger** : un résultat envoyé par le navigateur se
  falsifie.
- **La page Blocs a son propre moteur** (2026-12-09) : agrandir celui des questions aurait mis en
  risque les corrections déjà en ligne.
- **Les pages libres n'enregistrent rien sur le serveur** : le programme reste sur l'appareil.
- **Une classe n'a pas de date limite** : l'échéance se donne dans le cahier de texte. « Mon
  travail » ne montre que les exercices donnés à l'élève à son nom.
- **L'essai compte d'office** (David, 2026-12-09) : un élève à qui l'exercice est donné fait un
  essai à chaque « Vérifier », sur l'exercice donné à son nom d'abord, sinon sur celui de sa
  classe. Sans nombre fixé, les essais s'arrêtent à 200.
- **Un exercice public reste vérifiable sans compte, sans limite** (David, 2026-12-09). La page
  « Donner » le dit au prof. Pour une vraie limite, il donne un exercice non public.
- **On archive plutôt qu'on supprime** (2026-12-10) : un exercice archivé sort des listes et ne se
  donne plus, mais ce qui a été donné continue. Un exercice donné ou qui a des essais ne se
  supprime pas.
- **« renvoyer » plutôt que « retourner »** dans les blocs de fonction (David, 2026-12-10).
- **Dans une question, la réponse est le programme écrit en texte** (« répéter 4 [ avancer 3 ;
  tourner à droite 90 ] ») : il tient dans la place d'une réponse, et se relit en blocs.
- **Un programme qui tire au hasard est jugé sur tous ses cas** (David, 2026-12-24). Écartés :
  donner les mêmes tirages aux deux programmes (« gagné si 1 » et « gagné si 2 » sur une pièce
  s'opposeraient, alors que c'est la même expérience) ; comparer des centaines de lancements
  (verdict approché) ; regarder quels blocs sont posés (refuse des écritures justes, en accepte de
  fausses). Conséquence : « 100 lancers » ne s'impose pas (trop de cas) ; l'élève choisit le nombre
  de lancers, et il est jugé sur 1 et 2 lancers.
- **Aucune image ni aucun son venu d'un autre site** : les images de Blockly sont servies par
  Chiphre.

### Ce qu'on pourrait améliorer

- **Les cas cachés se devinent** par essais successifs : chaque « Vérifier » dit si chaque cas
  caché est réussi. C'est inhérent aux cas cachés ; sur un exercice donné, le nombre d'essais le
  freine.
- **Imposer des blocs** à l'élève, et **limiter le nombre de blocs d'un programme de calcul** dans
  une question (idées notées le 2026-11-16, à faire si un modèle le demande).
- Placé **dans un item de liste** d'un texte, un bloc tortue ou programme de calcul ne s'affiche
  pas à l'écran (E64, relevé sur les fiches ; laissé tant qu'aucun contenu n'en a besoin).

## À quoi ça sert

L'élève assemble des **blocs** (Blockly) ; Chiphre les **interprète** lui-même, sans jamais
exécuter de JavaScript ([ADR 0039](../adr/0039-blocs-interpretes-par-chiphre.md)) ; la sortie
s'affiche dans une console, le **Python** équivalent n'est qu'un aperçu. Programme visé : algorithmique par blocs du cycle 3
et du cycle 4 (Scratch au BO), relais vers Python au lycée.

Trois bacs à sable, rien n'est enregistré sur le serveur (plus les exercices Blocs, § Exercices
Blocs) :

- **`/blocs`, « Blocs »** (publique, sans connexion, dans le menu et le sitemap ; chantier
  `blockly-playground`, étape 1) : blocs généraux — afficher, calculs (+ − × ÷ ^, reste, nombre
  au hasard), variables, conditions, boucles (« répéter », « pour i allant de … à … par pas
  de … », « tant que » / « jusqu'à »), texte (« joindre », longueur), listes (créer, ajouter,
  élément n°, longueur), tortue. Exécutés par `executerProgramme` (§ Moteur de la page
  « Blocs »), **aucun JavaScript exécuté**. Console (lignes affichées, arrêt signalé au-delà de
  1 000) ; zone de dessin et « Tout de suite » **seulement si le programme a un bloc tortue** ;
  message en français sous la console, **bloc fautif surligné** (`highlightBlock(blocId)`) ;
  « Voir en Python » replié (`apercuPython`). Le dernier programme est gardé dans le navigateur
  (`localStorage`, clé `chiphre:blocs:programme`, illisible → oublié) ; « Effacer tout » l'oublie.
  Onglets Blocs / Résultat sous `lg`. Renvoie vers `/tortue` et `/programmes-de-calcul`.
- **`/tortue`, « La Tortue »** (publique, sans connexion, liée depuis Blocs et dans le sitemap ; hors du menu depuis le 2026-12-09) : bac à
  sable de la tortue seule. **Aucun JavaScript n'y est exécuté** : seul l'interpréteur de blocs
  tourne ; le code Python est un aperçu replié (« Voir en Python »), au niveau de base seulement.
  Sélecteur « Blocs : base · 4e · 3e » (boutons `aria-pressed`, base par défaut) : changer de
  niveau change la boîte à outils (`toolboxTortue`), les blocs posés restent ; un bloc au-dessus
  du niveau choisi est refusé au lancer ; en 4e / 3e, pas d'aperçu Python (les blocs de calcul
  n'ont pas de générateur).
- **`/programmes-de-calcul`, « Programmes de calcul »** (publique, sans connexion, liée depuis Blocs
  et dans le sitemap ; hors du menu depuis le 2026-12-09) : bac à sable des blocs de calcul, avec le même éditeur que le geste ```calcul
  (`CalculEditeur`, espace vide au départ) : « Essayer avec » un nombre, Lancer, affichages. Rien
  n'est jugé ; **aucun JavaScript exécuté** (interpréteur seul) ; pas d'aperçu Python (les blocs de
  calcul n'ont pas de générateur). Sélecteur « Blocs : 5e · 4e · 3e » (boutons `aria-pressed`, 5e
  par défaut) : changer de niveau change la boîte à outils, les blocs posés restent ; un bloc
  au-dessus du niveau choisi est refusé au lancer (« Ce bloc n'est pas pris en charge… »). Chaque bac à sable renvoie vers l'autre (« Essaie aussi … »).
- **Plus de page admin** : le prototype `/dev/blockly` (programme exécuté dans un worker) est
  retiré avec son sandbox, qui s'évadait ([ADR 0039](../adr/0039-blocs-interpretes-par-chiphre.md)). Pour essayer des blocs : `/blocs`, `/tortue`,
  `/programmes-de-calcul`.

Dans une question (bloc ubumark ```tortue, cf. [ubumark](ubumark.md) et
[questions](questions.md)), la réponse de l'élève est son programme, écrit en **notation texte**
et jugé sur son tracé (§ Programme tortue en réponse), avec les blocs dans la carte, un corrigé
dessiné et un PDF « À faire sur Chiphre » (§ L'écran d'une question tortue).

_Vérifié le 2026-12-08._

## Carte du code

| Fichier                                                        | Rôle                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| -------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `src/routes/(public)/blocs/+page.svelte`                       | Page publique « Blocs », monte `BlocsBacASable`                                                                                                                                                                                                                                                                                                                                                                                               |
| `src/lib/components/blockly/BlocsBacASable.svelte`             | Éditeur de la page « Blocs » : Lancer / Tout de suite (tortue) / Effacer tout, console, zone de dessin si bloc tortue, bloc fautif surligné, aperçu Python replié, programme gardé dans `localStorage` ; onglets Blocs / Résultat sous `lg`. Sert aussi aux exercices : `depart` (« Recommencer »), `cleSauvegarde` (par exercice, `null` : rien gardé), `valeursDeDepart` (« Lancer »), `figer`, emplacements `actions` / `enTete` / `apres` |
| `src/lib/components/blockly/figer.ts`                          | Blocs figés : `figerBloc` / `figerTout` (trois drapeaux de Blockly), menu « Figer ce bloc » limité aux espaces de `permettreDeFiger`, contour en pointillés (`marquerFiges`)                                                                                                                                                                                                                                                                  |
| `src/lib/components/blockly/ExerciceBlocsEleve.svelte`         | Page élève d'un exercice : consigne, exigences (`exigencesEnPhrases`), éditeur avec le départ, choix du cas visible lancé, « Vérifier » (fonction donnée par le parent), verdict par cas                                                                                                                                                                                                                                                      |
| `src/lib/components/blockly/VerdictBlocs.svelte`               | Verdict par cas (attendu / obtenu, cas caché sans valeurs), pour « Vérifier » et pour un essai relu par le prof                                                                                                                                                                                                                                                                                                                               |
| `src/lib/shared/blockly/exercices/verdict-lu.ts`               | Verdict relu : `estVerdict` (forme vérifiée avant affichage), `resumeVerdict` (une phrase pour l'historique)                                                                                                                                                                                                                                                                                                                                  |
| `src/routes/(public)/blocs/exercices/[id]/{donner,resultats}/` | Pages du prof : donner, tableau des résultats, essais d'un élève (`resultats/[eleveId]`)                                                                                                                                                                                                                                                                                                                                                      |
| `src/lib/components/blockly/ExerciceBlocsFormulaire.svelte`    | Formulaire du prof : exercice, départ (figer), solution (« Lancer » sur un cas), cas, exigences ; « Essayer » (page élève, vérifiée dans le navigateur), « Enregistrer » (`envoyer-exercice.ts`)                                                                                                                                                                                                                                              |
| `src/lib/shared/blockly/exercices/saisie.ts`                   | Saisie du prof ↔ configuration : `lireValeur` / `ecrireValeur` (`4`, `2,5`, `vrai`, `"4"`, `[1; 2]`), `lireAffichages` ; phrases pour l'élève : `resumeDesValeurs`, `exigencesEnPhrases`                                                                                                                                                                                                                                                      |
| `src/lib/shared/blockly/exercices/formulaire.ts`               | `FormulaireExercice` ↔ corps de l'API : `corpsDepuisFormulaire` (erreurs nommées par cas), `formulaireDepuisExercice` (modifier, copier), `NIVEAUX_EXERCICE`, `BLOCS_PAR_NOM`                                                                                                                                                                                                                                                                 |
| `src/lib/shared/blockly/programme/blocs.ts`                    | `definirBlocsProgramme` (`liste_ajouter`, `liste_element` et leurs générateurs Python), `MESSAGES_PROGRAMME` (« pour … allant de », « joindre », passés à l'espace de la page seule), `apercuPython` (`math_change` s'écrit `x = x + 1` le temps de l'aperçu seulement, sans `x = None`, noms accentués décodés, `x_10` gardé) ; importe Blockly                                                                                              |
| `src/lib/shared/blockly/programme/toolbox.ts`                  | `PROGRAMME_TOOLBOX` : Afficher, Calcul, Variables, Conditions, Boucles, Texte, Listes, Tortue — uniquement des blocs de `BLOCS_PROGRAMME` ; sans import de Blockly                                                                                                                                                                                                                                                                            |
| `src/routes/(public)/tortue/+page.svelte`                      | Page publique « La Tortue », sélecteur de niveau (base, 4e, 3e), monte `TortueBacASable`                                                                                                                                                                                                                                                                                                                                                      |
| `src/lib/components/blockly/TortueBacASable.svelte`            | Blocs tortue du niveau, boutons Lancer / Tout de suite / Effacer, quadrillage animé, aperçu Python replié (base seulement) ; onglets Blocs / Tortue sous `lg`                                                                                                                                                                                                                                                                                 |
| `src/routes/(public)/programmes-de-calcul/+page.svelte`        | Page publique « Programmes de calcul », sélecteur de niveau, monte `CalculEditeur` (programme vide), rien de jugé                                                                                                                                                                                                                                                                                                                             |
| `src/lib/components/blockly/BlocklyWorkspace.svelte`           | `Blockly.inject` ; charge la locale française (`blockly/msg/fr`) puis `francaiserBlocsCalcul` et les `textes` propres à l'espace (prop, page « Blocs »), définit les blocs tortue, calcul et de la page « Blocs » avant                                                                                                                                                                                                                       |
| `src/lib/shared/blockly/config.ts`                             | `BLOCKLY_CONFIG` (limites), `DEFAULT_WORKSPACE_OPTIONS`, thème `CHIPHRE_THEME`, messages d'erreur                                                                                                                                                                                                                                                                                                                                             |
| `src/lib/shared/blockly/toolbox/standard.ts`                   | Boîte à outils : Logique, Boucles, Math, Texte, Listes, Variables, Fonctions                                                                                                                                                                                                                                                                                                                                                                  |
| `src/lib/shared/blockly/generators/`                           | `generateCode` (générateurs Blockly, aperçu « Voir en Python »), enveloppes `wrapJavaScriptCode` / `wrapPythonCode`, garde-fous (longueur, boucles infinies)                                                                                                                                                                                                                                                                                  |
| `src/lib/shared/blockly/lecture.ts`                            | Lecture commune (tortue, calcul) : état sérialisé → `BlocLu` vérifié (`lirePiles`), `premierBlocInconnu`, `nombreDeTours` ; chaque `BlocLu` garde son `id` Blockly et son `extra` (`extraState` brut)                                                                                                                                                                                                                                         |
| `src/lib/shared/blockly/programme/interpreteur.ts`             | `executerProgramme(etat, { alea, limitePas, valeursDeDepart })` : moteur de la page « Blocs », à part de `creerMoteur` ; valeurs typées, règles strictes ; rend sorties de console, tracé de la tortue, erreur avec `blocId` ; `messageErreurProgramme`, `ecrireValeur`, `BLOCS_PROGRAMME` (blocs exécutés) (cf. § Moteur de la page « Blocs »)                                                                                               |
| `src/lib/shared/blockly/exercices/configuration.ts`            | Exercices Blocs : `configurationSchema` (Zod : cas, mode, exigences), `NOMS_DES_BLOCS` / `nomDuBloc` (cf. § Exercices Blocs)                                                                                                                                                                                                                                                                                                                  |
| `src/lib/shared/blockly/exercices/verification.ts`             | `verifierExercice` (programme → blocs figés → exigences → cas), `problemesDeLaSolution`, `memesAffichages`, `figesIntacts`, `exigencesManquantes` (cf. § Exercices Blocs)                                                                                                                                                                                                                                                                     |
| `src/lib/shared/blockly/nombres.ts`                            | Nombres des programmes (tortue, calcul) : `ecrireSansExposant`, `messageExposant` (refus de `1e2`), `toursEntiers` (nombre de tours entier ≥ 0 à l'arrondi du calcul près)                                                                                                                                                                                                                                                                    |
| `src/lib/shared/blockly/calcul/interpreteur.ts`                | `executerCalcul(etat, nombre, niveau)` : interprète un programme de calcul (5e, 4e, 3e) pour un nombre de départ (ADR 0039), rend les nombres affichés ; `branchesNonParcourues` ; **moteur commun** `creerMoteur` / `preparerProgramme` (variables, calculs, conditions, « si », répétitions), partagé avec la tortue                                                                                                                        |
| `src/lib/shared/blockly/calcul/notation.ts`                    | `etatVersTexteCalcul` / `texteVersEtatCalcul` : `mettre résultat à nombre + 2 ; afficher résultat × 4` ↔ état Blockly ; `messageNiveau`, `conditionsDuProgramme`                                                                                                                                                                                                                                                                              |
| `src/lib/shared/blockly/calcul/jugement.ts`                    | `jugerProgrammeCalcul` (mêmes affichages sur chaque essai), `dependDuNombre`, `lireProgrammeCalcul`, `lireEssais` / `ecrireEssais`, `ESSAIS_PAR_DEFAUT`                                                                                                                                                                                                                                                                                       |
| `src/lib/shared/blockly/calcul/bilan.ts`                       | Programmes qui tirent au hasard : `bilanDuTexte` (tous les cas, chances exactes en `bigint`), `comparerBilans`, `memesBilans`, `ecrireChances`, `tireAuHasard`, `utiliseNombreChoisi`                                                                                                                                                                                                                                                         |
| `src/lib/shared/blockly/calcul/blocs.ts`                       | `definirBlocsCalcul` (blocs de calcul, « si », « répéter jusqu'à », sans générateur), `francaiserBlocsCalcul`, `surveillerNomsDeVariables` ; **seul fichier de `calcul/` qui importe Blockly**                                                                                                                                                                                                                                                |
| `src/lib/shared/blockly/calcul/toolbox.ts`                     | `toolboxCalcul(niveau)` (5e = `CALCUL_TOOLBOX` : Calcul, Résultat, Afficher, Boucles avec `controls_repeat` seul ; 4e / 3e : cf. § Niveaux), `COULEURS_CALCUL`, `operation`, `CATEGORIE_DES_VARIABLES`, `categorieConditions` (repris par la tortue) ; sans import de Blockly                                                                                                                                                                 |
| `src/lib/components/blockly/CalculEditeur.svelte`              | Éditeur d'une question de calcul (blocs du niveau, « Essayer avec », Lancer, affichages) ; rend le programme en texte à chaque modification ; chargé à la demande                                                                                                                                                                                                                                                                             |
| `src/lib/shared/blockly/tortue/interpreteur.ts`                | `executerTortue(etat, niveau)` : interprète l'état sérialisé des blocs tortue (ADR 0039) par le moteur commun, avec les blocs du niveau (`base`, `4e`, `3e`) ; rend segments, tortue finale et étapes                                                                                                                                                                                                                                         |
| `src/lib/shared/blockly/tortue/niveaux.ts`                     | Tortue de 4e / 3e : `texteVersEtatTortue` / `etatVersTexteTortue` (notation de base ou celle du calcul étendue), `nombreDeBlocsTortue`, `messageNiveauTortue`                                                                                                                                                                                                                                                                                 |
| `src/lib/shared/blockly/tortue/animation.ts`                   | `imageAnimation` (image à l'étape i), `rythmeAnimation` (durée d'un tic, étapes par tic)                                                                                                                                                                                                                                                                                                                                                      |
| `src/lib/shared/blockly/tortue/segments.ts`                    | Arrondi, `normaliserSegments` / `memesTraces` (comparer deux tracés sans le chemin), `memesFormes` (8 symétries + translation), `sortDuCadre`                                                                                                                                                                                                                                                                                                 |
| `src/lib/shared/blockly/tortue/notation.ts`                    | `etatVersTexte` / `texteVersEtat` : programme en notation texte (`répéter 4 [ avancer 3 ; tourner à droite 90 ]`) ↔ état Blockly                                                                                                                                                                                                                                                                                                              |
| `src/lib/shared/blockly/tortue/jugement.ts`                    | `jugerProgrammeTortue` (comparaison `position` ou `forme`, niveau), `lireProgrammeTortue` (segments ou message d'erreur)                                                                                                                                                                                                                                                                                                                      |
| `src/lib/shared/blockly/tortue/blocs.ts`                       | `definirBlocsTortue` : définitions Blockly et générateurs d'aperçu JS / Python (`from turtle import *`)                                                                                                                                                                                                                                                                                                                                       |
| `src/lib/shared/blockly/tortue/toolbox.ts`                     | `toolboxTortue(niveau)` : base = `TORTUE_TOOLBOX` (Tortue, « répéter n fois » `controls_repeat` à champ entier ≥ 0, nombre) ; 4e / 3e : cf. § Tortue de 4e et 3e — uniquement des blocs interprétés au niveau                                                                                                                                                                                                                                 |
| `src/lib/components/blockly/TortueCanvas.svelte`               | Quadrillage fixe 20 × 20 en SVG, segments coupés au cadre, dépassement signalé ; figure modèle en gris, attendu en pointillés, tracé vert / rouge ; sans Blockly                                                                                                                                                                                                                                                                              |
| `src/lib/components/blockly/TortueEditeur.svelte`              | Éditeur d'une question tortue (blocs du niveau, Lancer, quadrillage, onglets sous `lg`) ; rend le programme en texte au niveau à chaque modification ; chargé à la demande                                                                                                                                                                                                                                                                    |
| `static/blockly/media/`                                        | Médias de Blockly (corbeille, sprites, icônes), servis par Chiphre                                                                                                                                                                                                                                                                                                                                                                            |

_Vérifié le 2026-12-08._

## Moteur de la page « Blocs »

`programme/interpreteur.ts` (chantier `blockly-playground`, décision du 2026-12-09) : un moteur
**à part** de `creerMoteur`, qui n'en dépend pas et ne le change pas (les questions tortue et
calcul gardent leurs règles). Sans Blockly : il tournera aussi sous Node pour corriger les
exercices (garde `calcul/__tests__/sans-blockly.test.ts`).

Options écartées (2026-12-09, journal archivé `blockly-playground` § 3) :

- **JavaScript dans un cadre isolé** (`<iframe sandbox>`, worker coupé au délai) : faisable pour
  le jeu libre, exclu par la correction. Le serveur rejoue le programme pour rendre le verdict ;
  il n'exécute jamais de JavaScript d'élève, et un résultat envoyé par le navigateur se falsifie.
  Un montage mixte ferait deux moteurs qui peuvent diverger.
- **Agrandir `creerMoteur`** avec un interrupteur de règles : risque sur les corrections des
  questions tortue et calcul en prod.

- **Blocs** : `text_print` (« afficher »), `variables_set` / `variables_get` / `math_change`,
  `controls_if` (« sinon si », « sinon » : `elseIfCount` lu dans `extra` et dans les entrées),
  `controls_repeat`, `controls_repeat_ext`, `controls_whileUntil` (tant que / jusqu'à),
  `controls_for` (sens de `de` vers `à`, pas pris en valeur absolue, comme Blockly ; marge
  d'arrondi : de 0 à 1 par 0,1 va jusqu'à 1), `math_number`, `math_arithmetic` (+ − × ÷ ^),
  `math_modulo` (reste euclidien), `math_random_int` (bornes comprises, ordre indifférent,
  tirage `alea` injectable), `logic_*` (comparer, ET / OU courts, NON, vrai / faux), `text`,
  `text_join`, `text_length`, `lists_create_with`, `lists_length`, `liste_ajouter`,
  `liste_element` (blocs propres, `programme/blocs.ts`), les 6 blocs tortue, les **fonctions**
  (ci-dessous). Tout autre bloc est refusé **avant** l'exécution (`bloc-inconnu`, avec son
  `blocId`).
- **Fonctions** (chantier `blockly-suites`, 2026-12-10) : blocs de Blockly
  `procedures_defnoreturn` (« pour … »), `procedures_defreturn` (« pour … renvoyer »),
  `procedures_callnoreturn`, `procedures_callreturn`, `procedures_ifreturn` (« si … renvoyer » ; « renvoyer » plutôt que le « retourner » de Blockly, décision de David du 2026-12-10, `MESSAGES_PROGRAMME`),
  catégorie dynamique `PROCEDURE` de la boîte à outils. Une définition est une pile à part,
  jamais exécutée à sa place ; elle est retrouvée par son nom **sans tenir compte des
  majuscules** (comme Blockly) ; désactivée = absente ; deux du même nom = illisible.
  **Paramètres propres à l'appel** : arguments calculés avant l'appel avec les valeurs de
  l'appelant, puis la variable du paramètre retrouve sa valeur d'avant (ou aucune) ; **les autres
  variables sont communes** à tout le programme (l'aperçu Python écrit `global` pour elles).
  Récursion permise, bornée à 200 appels imbriqués (`APPELS_IMBRIQUES_MAX`) et à 1 000 blocs en cours d'exécution imbriqués (`IMBRICATION_EXECUTION_MAX`, garde de la pile de JavaScript, même borne au serveur et au navigateur) → `trop-d-appels` ;
  les pas faits dans une fonction comptent. Erreurs : `fonction-inconnue` (appel d'une fonction
  supprimée ou désactivée), `parametre-sans-valeur` (nomme le paramètre et la fonction),
  `rendre-hors-fonction`, `fonction-sans-resultat` (fonction sans résultat utilisée comme
  valeur) ; « renvoyer » vide d'une fonction à résultat → `entree-vide`. Une fonction à résultat
  appelée comme instruction : résultat ignoré.
- **« Demander un nombre »** (`demander_nombre`, chantier `blockly-suites`, Q4 A, 2026-12-10) :
  **page « Blocs » seulement** (`OptionsProgramme.demander`, prop `demander` de
  `BlocsBacASable`, boîte `PROGRAMME_TOOLBOX` ; les exercices ont `PROGRAMME_TOOLBOX_EXERCICE`).
  Ailleurs le bloc est refusé avant l'exécution, même désactivé (`bloc-non-permis`, « Ce bloc
  n'est pas permis ici », erreur de programme pour la vérification) et n'est pas proposé dans
  les blocs à interdire du formulaire (`BLOCS_PAGE_SEULEMENT`). **Par rejeu** : l'exécution
  s'arrête à la première question sans réponse (`question`, avec son texte et son `blocId`) ; la
  page montre un champ dans la console et relance le programme **depuis le début** avec les
  réponses données (`reponses`) et la **même graine** de hasard (tirée à « Lancer ») ; le tracé
  de la tortue repart d'où il en était. Une réponse s'écrit dans la console après la question
  (« a ? 3 », comme `input` en Python). Réponse lue par `lireNombreEcrit` (virgule ou point,
  signe −, sans exposant) ; sinon « Écris un nombre. », le champ reste. « Arrêter » →
  « Programme arrêté. » ; plus de 50 questions dans une exécution → `trop-de-questions`
  (`QUESTIONS_MAX`). Aperçu Python : `float(input('…'))`.
- **Valeurs** : nombre, texte, vrai / faux, liste. Listes numérotées **à partir de 1**, partagées
  comme en Python. Égalité : nombres à la marge du calcul (`egauxCalcul`), textes exacts, listes
  élément par élément ; `1 = "1"` est faux. `<`, `>` : nombres seulement.
- **Règles strictes** : variable sans valeur, entrée vide, texte dans un calcul (« utilise
  « joindre » »), condition qui n'est pas vrai / faux, rang hors de la liste ou non entier, pas
  nul, nombre de tours non entier → erreur qui nomme le bloc (`blocId`). Variables repérées par
  leur **id** Blockly (« Côté » et « cote » restent deux variables).
- **Bornes** : 200 000 pas (`LIMITE_PAS_PROGRAMME`) ; **chaque bloc évalué compte un pas**,
  feuilles comprises, ainsi que chaque élément comparé (`egales`) ou écrit (`ecrireValeur`) :
  deux listes faites de morceaux partagés (`a = [a, a]` répété) ne font pas exploser la
  comparaison (revue de la PR 1a). 1 000 lignes et 100 000 caractères de console gardés
  (`sortiesTronquees`, l'exécution continue), listes de 10 000 éléments (`lists_create_with` compris, refusé avant
  d'évaluer), textes de 10 000 caractères, 50 variables. Une liste qui se contient s'écrit
  `[…]` ; au-delà de 50 niveaux d'imbrication, deux listes sont dites différentes.
- **Calculs** : un champ de nombre vide est illisible (jamais 0) ; un résultat infini →
  `nombre-trop-grand`, sans résultat (`(−8) ^ 0,5`) → `calcul-impossible` ; `0 ^ (−1)` →
  division par zéro. « longueur de » accepte un texte ou une liste dans ses deux blocs.
- **Affichage** (`ecrireValeur`) : nombres à la française à 12 chiffres significatifs
  (0,1 + 0,2 → `0,3`), `vrai` / `faux`, listes `[1 ; 2,5 ; 3]`.
- **Valeurs de départ** (`valeursDeDepart`, par nom de variable) : posées avant l'exécution
  (exercices : « n vaut 4 ») ; nom absent du programme ignoré, lu par `Object.hasOwn` (une
  variable « constructor » ne lit pas le prototype), listes copiées.

## Exercices Blocs

`exercices/` (chantier `blockly-playground`, étape 2, phase 0 du 2026-12-09) : vérification
automatique d'un programme d'élève, sans base ni Blockly (elle tournera sur le serveur).
Configuration (`configurationSchema`) : 1 à 20 **cas** (valeurs de départ, au plus 10 variables,
listes d'une seule profondeur ; visible ou caché, au moins un visible), un **mode** et des
**exigences**.

- **Mode `solution`** : la solution du prof et le programme de l'élève sont lancés avec les
  valeurs du cas et **le même hasard** (graine = rang du cas) ; on compare les affichages, et le
  tracé (`memesTraces`) si l'un des deux utilise la tortue.
- **Mode `affichages`** : les lignes tapées par le prof pour chaque cas (pas de dessin).
- **Comparaison** (`memesAffichages`) : espaces et lignes vides de fin ignorés, deux nombres
  égaux (`4`, `4,0`, `4.0`) égaux, le reste exact (majuscules comptées).
- **Ordre** (`verifierExercice`) : (1) le programme se lit et n'est pas vide (`etape:
'programme'`) ; (2) **blocs figés** du programme de départ intacts (`deletable: false` ; même
  id, **unique** dans le programme, type, champs, forme `extraState`, place sous le même bloc et
  dans la même entrée, actif — désactiver un bloc désactive ce qu'il contient, pas son suivant) ;
  (3) **exigences** : boucle, condition, fonction (une définition **et** un appel actifs, même jamais exécutés, comme `boucle` et `condition` ;
  clé absente des exercices écrits avant le 2026-12-10, lue fausse par `.default(false)`), au
  plus N blocs, blocs interdits ; (4) les cas.
- **Blocs regardés** : ce que l'interpréteur exécute — ombres comprises (un calcul glissé en ombre
  reste un calcul interdit), sans les piles qui commencent par un bloc valeur (jamais exécutées).
  « Au plus N blocs » ne compte pas les ombres simples (nombre, texte par défaut).
- **Cas caché** : ne rend que `reussi`, `cache` et le message d'une erreur, sans nombre calculé
  (`entier-attendu`, `hors-liste` ont un message générique : « 7,5 » trahirait n = 7).
- **Coût borné** : `BUDGET_DE_PAS` (5 × 200 000) pour tous les cas de l'élève, autant pour la
  solution ; une console coupée (> 1 000 lignes ou 100 000 caractères) n'est jamais égale.
- **Enregistrement** (`problemesDeLaSolution`) : la solution garde les figés, tient les
  exigences, réussit chaque cas sans erreur, dans le budget et sans console coupée ; en mode `solution`, elle affiche ou dessine
  quelque chose (sinon tout programme réussirait).

**En base et par l'API** (PR 2b ; accès : [base-de-donnees.md § Blocs](base-de-donnees.md#blocs-exercices-de-programmation)) :
l'exercice dans `blockly_exercises`, sa solution et sa configuration à part dans
`blockly_exercise_solutions` (auteur seul). `src/lib/server/blockly-exercises.ts` : schémas
(`exerciceBlocsSchema` ; programme ≤ 120 000 octets, configuration ≤ 300 000, sous les bornes de
la base qui compte le texte jsonb, plus long ; `octetsJson` rend `Infinity` pour un JSON trop
imbriqué : 400, pas 500), `lireCorpsJson` (lecture du flux arrêtée au plafond : 413),
`configurationPublique` (cas visibles, nombre de cas cachés, exigences : ce que reçoit l'élève,
« Lancer » a besoin des valeurs), `lireSolution`, `enregistrerExercice` (fonction
`save_blockly_exercise`, SECURITY INVOKER : exercice et solution dans une transaction).

- `GET /api/blockly-exercises` : exercices publics non archivés (anon compris), `?mine=true` ceux
  du prof non archivés, `&archived=true` ses archivés ; sans `author_id` ni programme de départ ;
  au-delà du total, liste vide.
- `POST /api/blockly-exercises`, `PUT` / `DELETE /api/blockly-exercises/[id]` : prof auteur
  (l'admin non : contenu pédagogique) ; refus (400, `problemes`) si `problemesDeLaSolution` n'est
  pas vide ; exercice d'un autre → 404.
- `PATCH /api/blockly-exercises/[id]` (`{ archive: boolean }`, corps ≤ 200 octets) : l'auteur
  archive ou désarchive (`archived_at`) ; `updated_at` ne bouge pas (il nomme le programme gardé
  par l'élève et l'essai) ; élève, admin 403 ; exercice qu'il ne possède pas 404.
- `GET /api/blockly-exercises/[id]` : 404 si la RLS ne rend pas l'exercice ; l'auteur reçoit
  solution et configuration, les autres `configurationPublique`, sans `author_id`.
- `POST /api/blockly-exercises/[id]/verifier` : ouvert sans compte, 20 par minute (personne, ou
  adresse sans compte : préfixe /64 en IPv6, `rateLimitSubject`), corps ≤ 121 000 octets ; rend `{ verdict }` de `verifierExercice`. Sur un exercice
  **donné** à l'élève connecté, c'est un **essai**, avec ou sans `affectationId` (§ Affectations
  et essais) ; sinon, rien n'est enregistré.
- **Taille du verdict bornée** : la console d'un lancement garde au plus 1 000 lignes et
  `CARACTERES_SORTIES_MAX` (100 000) caractères ; le verdict ne **montre** que
  `LIGNES_MONTREES_MAX` (50) lignes de `CARACTERES_LIGNE_MONTREE_MAX` (200) caractères par
  console (`affichagesCoupes`), la comparaison portant sur tout (revue de sécurité : 184 Mo
  sans ces bornes).
- **Limite assumée** : chaque « Vérifier » dit si chaque cas caché est réussi ; avec 20 essais
  par minute, un élève peut deviner une valeur cachée par essais successifs. Inhérent aux cas
  cachés ; sur un exercice donné, le nombre d'essais de l'affectation le freine.
- **Nombre d'essais, limites voulues** (David, 2026-12-09) : il ne vaut que pour l'élève
  **connecté**. Un exercice **public** donné reste vérifiable sans compte, sans limite et sans
  essai enregistré : la page « Donner » le dit au prof ; pour une vraie limite, il donne un
  exercice non public (anon : 404). Le nombre se compte **par affectation** : donné à l'élève à
  son nom ET à sa classe, il a deux quotas (le nominal est un rattrapage) ; sa page n'en montre
  qu'un, celle à son nom d'abord, comme « Vérifier ».

**Pages** (PR 2c) : les `load` lisent par l'API (fetch de SvelteKit, cookies de la personne,
`src/lib/server/blockly-exercises-pages.ts`) : la frontière d'accès reste celle de l'API.

- **`/blocs/exercices`** (publique, menu, plan du site) : exercices publics, filtre par niveau
  (`?niveau=`), 100 au plus (le nombre total est dit au-delà) ; un prof voit « Nouvel exercice »
  et « Mes exercices ».
- **`/blocs/exercices/[id]`** (publique si l'exercice l'est ; sinon son auteur seul, 404 pour les
  autres) : `ExerciceBlocsEleve`. « Lancer » dans le navigateur avec les valeurs du cas visible
  choisi ; « Vérifier » appelle l'API (429 → « attends une minute ») ; verdict : un par cas,
  attendu / obtenu pour un cas visible raté, rien d'un cas caché sauf son verdict et son message ;
  bloc fautif surligné. Programme gardé par exercice (`chiphre:blocs:exercice:<id>:<updated_at>` : un exercice modifié par le prof repart du nouveau départ) ;
  « Recommencer » remet le départ. L'auteur reçoit la même page (configuration publique, rien de
  la solution dans le navigateur), avec « Modifier ». Ouverte depuis l'aperçu d'un modèle de
  chapitre (`?depuis=apercu-modele&modele=<uuid>`), son bouton retour y ramène
  (`templatePreviewReturn`).
- **Blocs figés** : le prof fige par clic droit (« Figer ce bloc » / « Libérer ce bloc ») ou
  « Tout figer » ; ce qu'il voit est ce que l'élève reçoit (drapeaux sérialisés). Les valeurs
  posées dans les entrées d'un bloc figé (ombres) restent modifiables : ce qui est dans ses
  entrées est à l'élève (règle de `figesIntacts`) ; pour figer une valeur, y poser un vrai bloc
  et le figer.
- **Archiver** (journal `blockly-suites` § 2, Q6 A, 2026-12-10) : un exercice archivé sort de la
  liste publique et de l'onglet « En cours » de « Mes exercices » (onglet « Archivés »,
  `?onglet=archives`, bouton « Désarchiver ») ; rien n'est effacé ; il **ne se donne plus**
  (409 de l'API, refus de la RLS) ; ce qui a déjà été donné continue (« Mon travail »,
  « Vérifier », résultats) ; le lien direct reste ouvert ; il se modifie comme les autres. Sa page
  porte le badge « Archivé » pour un prof ; « Donner » n'y montre plus le formulaire, seulement
  les affectations et « Retirer ».
- **`/blocs/exercices/mes-exercices`**, **`/nouveau`** (`?copie=<id>` : un de ses exercices,
  titre « (copie) », jamais public d'office), **`/[id]/modifier`** : prof (connexion d'abord,
  403 pour un autre rôle ; modifier : l'auteur, seul à recevoir la solution). Avant l'envoi, le
  formulaire lit la saisie (`corpsDepuisFormulaire`) et vérifie la solution dans le navigateur
  (`problemesDeLaSolution`) ; le serveur refait les deux. « Partir du programme de départ » copie le départ (figés compris) dans la solution.

### Affectations et essais

Étape 3 (phase 0 validée le 2026-12-09, journal `blockly-playground` § 11 ; PR 3a = base et
API). Le prof **donne** un exercice (le sien ou un public) à une classe ou à un élève, avec date
limite et nombre d'essais facultatifs ; sur un exercice donné, **chaque « Vérifier » de l'élève
est un essai enregistré** (« Lancer » reste libre). Accès et tables :
[base-de-donnees.md § Blocs](base-de-donnees.md#blocs-exercices-de-programmation).
`src/lib/server/blockly-exercise-assignments.ts` : `affectationSchema` (classe **ou** élève),
`trouverAffectation`, `plafondEssais`, `enregistrerEssai`, `compterEssais`, `lireEssais`,
`lireResultats`, `statutEleve`.

- `POST /api/blockly-exercises/[id]/verifier` avec `affectationId` : élève seulement (prof 403,
  anon 401) ; affectation lue sous sa RLS (404 sinon). **Sans** `affectationId`, un élève
  connecté à qui l'exercice est donné fait quand même un essai, compté d'office sur son
  affectation : **à son nom d'abord, sinon celle de sa classe** (David, 2026-12-09) ; « Vérifier »
  ne contourne donc pas le nombre d'essais. Essais épuisés → 409 « Tu as utilisé tes N essais »
  **avant** de vérifier. Sans nombre fixé par le prof, **plafond caché de 200**
  (`ESSAIS_PLAFOND_CACHE`, « Tu as utilisé tes 200 essais »). Puis vérification, et l'essai
  écrit par le **client service** (numéro = essais déjà faits + 1 ; contrainte unique : un envoi
  simultané → 409 « réessaie ») ; essai refusé par une contrainte de taille (23514) → 413 ;
  après la date limite, permis et marqué `enRetard`. Rend
  `{ verdict, essai: { numero, max, enRetard } }` (`max` : celui du prof, `null` sinon).
- `GET|POST /api/blockly-exercises/[id]/affectations` (prof) : liste (classe ou élève, date,
  essais) ; donner → 201, déjà donné → 409, classe absente ou compte qui n'est pas un élève
  inscrit → 404, classe ET élève → 400. `DELETE …/affectations/[affectationId]` : celui qui l'a
  faite ; les essais restent.
- `GET /api/blockly-exercises/[id]/essais` : l'élève, ses essais (plus récents d'abord,
  programme compris, au plus 100, pour « Reprendre ce programme »), ses affectations avec
  `essaisFaits` (compté en base, pas sur les essais relus) et `aSonNom`, et `reussi` (un essai
  réussi sur l'exercice, compté en base : acquis même hors des 100 essais relus, `aReussi`) ;
  le prof, `?eleve=<uuid>` (un autre rôle : 403).
- `GET /api/blockly-exercises/[id]/resultats` (prof) : par élève (membres **actifs** des classes
  données, élèves à leur nom, et tout élève qui a des essais) : `reussi` (un essai réussi suffit,
  pour de bon), `pas_encore`, `pas_commence`, nombre d'essais, date du dernier — totaux agrégés
  en base (`blockly_exercise_attempt_totals`), jamais coupés à 1 000 lignes.
- `POST /api/blockly-exercises/[id]/affectations` : exercice archivé → 409 (« désarchive-le »
  pour l'auteur).
- `DELETE /api/blockly-exercises/[id]` : 409 tant que l'exercice est donné ou a des essais.
- **Verdict enregistré** = celui que l'élève a reçu (cas cachés réduits à leur verdict) ; un
  essai garde le verdict de la version vérifiée (`exercise_updated_at`).

### Pages des exercices donnés

PR 3b (journal `blockly-playground` § 13). Les `load` lisent par l'API (fetch de SvelteKit) :
l'accès reste celui de l'API et de la RLS.

- **`/blocs/exercices/[id]/donner`** (prof ; l'exercice à lui ou public, 404 sinon) : deux
  modes. **« Ouvrir à une classe »** : l'exercice s'ouvre à la classe et ses essais s'enregistrent ;
  **pas de date limite** (l'échéance se donne dans le cahier de texte, la page renvoie vers
  « Ajouter au cahier de texte »), nombre d'essais (1 à 100, vide = pas de nombre fixé)
  facultatif. **« Donner à des élèves choisis »** (élèves de ses classes et hors classe) : date
  limite et nombre d'essais facultatifs ; l'exercice arrive dans « Mon travail » de l'élève.
  Exercice public → « les élèves peuvent aussi l'essayer sans compte, sans limite » ; liste des
  affectations, « Retirer » (les essais restent). `affectationSchema` refuse une date limite avec
  une classe (400, « Pas de date limite pour une classe : l'échéance se donne dans le cahier de
  texte. »).
- **`/blocs/exercices/[id]/resultats`** (prof) : tableau Réussi / Pas encore / Pas commencé,
  essais, dernier essai ; un élève qui a des essais → **`…/resultats/[eleveId]`** : ses essais
  (100 derniers), le programme choisi dans l'éditeur **en lecture seule** (`BlocsBacASable`
  `lectureSeule` : ni boîte à outils ni « Recommencer » ; « Lancer » avec les valeurs du premier
  cas visible) et le verdict reçu (`VerdictBlocs`) ; essai antérieur à une modification de
  l'exercice → « le verdict est celui d'alors ».
- **Page de l'exercice** (`/blocs/exercices/[id]`) : tout prof y a « Donner », « Résultats » et « Ajouter au cahier de texte ».
  Élève connecté à qui l'exercice est donné : **une** affectation montrée, à son nom d'abord ;
  essais faits (« Essais : 2 sur 3 », sans « sur » quand le prof n'a pas fixé de nombre), badge
  « Réussi », date limite (« en retard » après) ; au plafond, « Vérifier » grisé et « Tu as utilisé
  tes N essais » ; « Mes essais » (numéro, `resumeVerdict`, date, en retard) et « Reprendre ce
  programme » (`chargerProgramme` ; programme illisible → le programme en cours reste, message). Après chaque
  « Vérifier », `invalidateAll` relit le compte et l'historique.
- **« Mon travail »** : source `blockly` de `getStudentWorkInbox`, **seulement les affectations à
  son nom** : une affectation à une classe ouvre l'exercice sans l'y mettre (ADR 0053) ; « fait » =
  un essai réussi (date du premier) ; une seule carte par exercice. Un exercice ouvert à la classe
  y arrive par le travail à faire du cahier qui le cite (§ suivant).
- **Cité dans le cahier de texte** (mon-travail PR 4) : `[[blockly_exercise:<id>|libellé]]`
  (préfixe `blocs:` du sélecteur `[[`) ; la page `/blocs/exercices/<id>` est la même pour tous les
  rôles, la RLS décide. Pour l'élève, la référence reste inerte (« Pas encore ouvert par ton
  professeur ») tant que l'exercice ne lui est pas ouvert : affectation à la classe de la ligne ou
  à son nom (`journal-homework-blockly.ts`). Une ligne qui ne fait que citer est « faite » quand
  chaque exercice Blocs cité a un essai réussi. Côté prof, l'éditeur de la séance montre l'état
  par classe (`CitedBlocks`) et « L'ouvrir à la classe » (`openBlocklyToClass` : affectation à la
  classe sans date ni nombre d'essais). Raccourci : sur la page de l'exercice, « Ajouter au
  cahier de texte » (prof, `AddBlocklyToJournalDialog`). Détail :
  [cours-et-chapitres.md](cours-et-chapitres.md#séance-et-travaux-à-faire).
- **Modifier** un exercice donné : avertissement (anciens essais gardent leur verdict, nouveau
  départ = éditeur de l'élève remis à zéro). **Supprimer** un exercice donné : le message 409 de
  l'API s'affiche dans « Mes exercices Blocs », qui porte aussi « Donner » et « Résultats ».
- Programme et verdict relus de la base : rendus **en texte** seulement ; le verdict passe par
  `estVerdict` (`exercices/verdict-lu.ts`) avant tout affichage.

## Invariants

- **Aucune requête vers un tiers depuis le navigateur des élèves** : `DEFAULT_WORKSPACE_OPTIONS.media`
  vaut `BLOCKLY_MEDIA_PATH` (`/blockly/media/`). Une montée de Blockly recopie
  `node_modules/blockly/media` dans `static/blockly/media` ; `media.test.ts` échoue sinon. Sons
  coupés.
- **Aucun JavaScript généré n'est exécuté** ([ADR 0039](../adr/0039-blocs-interpretes-par-chiphre.md)) :
  les blocs passent par l'interpréteur ; le code JS / Python n'est qu'un aperçu. Garde :
  `__tests__/aucun-javascript-execute.test.ts` refuse dans `src/` tout fichier `js-sandbox*` et
  toute mention de `JsExecutor`, `BlocklyExecutor` ou `blockly/execution` (l'ancien exécuteur).
- **Générateurs remplacés** (`installerGenerateursChiphre`, appelée avant chaque génération, jamais
  au chargement du module) : `text_print` s'écrit `console.log` dans l'aperçu (Blockly génère
  `window.alert`).
- Renderer `thrasos` explicite (défaut depuis Blockly 13).

_Vérifié le 2026-12-13._

## Tortue

- **Exécutée par l'interpréteur, jamais par le code généré** ([ADR 0039](../adr/0039-blocs-interpretes-par-chiphre.md)).
  `executerTortue` lit `Blockly.serialization.workspaces.save` (sans dépendre de Blockly) ; le
  code JS / Python n'est qu'un aperçu. Un bloc inconnu, même dans une entrée valeur, refuse tout
  le programme (rien n'est tracé).
- Blocs : `tortue_avancer` / `tortue_reculer` (entrée `VALEUR`), `tortue_gauche` /
  `tortue_droite` (entrée `ANGLE`), `tortue_lever_stylo`, `tortue_baisser_stylo` ;
  `controls_repeat` / `controls_repeat_ext` (nombre de tours entier ≥ 0, cf. § Tortue de 4e et 3e,
  Exécution ; le champ de `controls_repeat` est entier ≥ 0 par Blockly, et lu à l'entier
  inférieur s'il ne l'était pas — état fabriqué seulement), `math_number`. Entrée vide → 0, bloc désactivé → ignoré, nombre posé seul → ignoré. Piles
  exécutées de haut en bas ; les suivants (`next`) sont lus en boucle, seule l'imbrication
  (bornée à 1 000) fait récursion.
- Repère : unité = un carreau, départ en (0, 0), cap 0 = vers la droite, tourner à gauche = sens
  direct, stylo baissé. Coordonnées arrondies au milliardième après chaque déplacement.
- **`LIMITE_PAS` = 10 000** (blocs exécutés et tours de boucle, même vides) : au-delà, arrêt
  `trop-long` avec le tracé partiel. **`DISTANCE_MAX` = 1 000 000** carreaux du départ : au-delà,
  arrêt `trop-loin` avant tout `Infinity` / `NaN`. Toute autre exception → `programme-illisible` :
  `executerTortue` ne lève jamais.
- **Étapes** : après chaque déplacement, virage ou changement de stylo (pas pour une boucle),
  l'interpréteur note la tortue et le nombre de segments déjà tracés (`etapes`). Programme refusé
  → aucune étape ; arrêt `trop-long` → étapes jusqu'au tracé partiel.
- **Boîte à outils** : `controls_repeat` (champ entier ≥ 0 : ni virgule ni négatif ne se
  saisissent) ; l'interpréteur lit encore `controls_repeat_ext`, qui revient avec les variables
  (§ Tortue de 4e et 3e).
- **Moteur commun** : `executerTortue` passe par le moteur des programmes de calcul
  (`creerMoteur`) ; les blocs tortue lui sont confiés comme instructions propres au domaine. Le
  nombre de tours calculé suit la règle de tous les niveaux (entier ≥ 0, sinon arrêt
  `tours-non-entier`).
- Quadrillage fixe 20 × 20 (`DEMI_COTE_CADRE`). Sur `/tortue`, **animé** : pause de 600 ms au départ (`PAUSE_DEPART_MS`, tortue au départ, rien de
  tracé), puis 300 ms par étape jusqu'à 40 étapes, au-delà l'animation entière dure
  12 s (plusieurs étapes par tic sous 16 ms) ; « Tout de suite » saute à la fin, toute
  modification des blocs arrête l'animation et vide le quadrillage ; le message (fin ou erreur)
  s'affiche à la fin de l'animation.
- **Téléphone et tablette en portrait** (sous `lg`, 1024 px) : onglets « Blocs » / « Tortue », un
  panneau à la fois ; « Lancer » bascule sur Tortue. L'espace de blocs est masqué, jamais démonté
  (le programme reste) ; Blockly se redimensionne au retour (`ResizeObserver`). Au-dessus de `lg`,
  les deux panneaux côte à côte, sans onglets ; les boutons sont au-dessus des deux.

_Vérifié le 2026-12-08._

## Programme tortue en réponse

- **Notation texte** (`notation.ts`) : `avancer n`, `reculer n`, `tourner à droite n`,
  `tourner à gauche n`, `lever le stylo`, `baisser le stylo`, `répéter n [ … ]`, séparées par `;`
  ou un retour à la ligne (`\r\n` compris, blancs autour admis). Lecture souple (accents, majuscules, espaces, virgule ou point
  décimal) ; écriture canonique (accents, virgule, `;`, `[ … ]` espacés). C'est ce que l'auteur
  écrit dans `attendu:` et ce qui est **enregistré** comme réponse de l'élève : une réponse fait au
  plus 2 000 caractères (`MAX_ANSWER_LENGTH`) et l'état Blockly sérialisé est trop bavard (un
  carré ≈ 700 caractères, non vérifié le 2026-12-08). `LONGUEUR_MAX_PROGRAMME` = `MAX_ANSWER_LENGTH - 1` : l'envoi tronque
  une réponse trop longue à `MAX_ANSWER_LENGTH`, un programme de cette longueur exacte peut avoir
  été coupé (et rejoué comme un autre programme) : il est refusé (« Programme trop long »).
- `etatVersTexte` suit l'exécution : piles de haut en bas, blocs désactivés et nombres posés
  seuls ignorés, entrée vide → 0 ; nombre de tours d'un `controls_repeat_ext` écrit tel quel (non
  entier : la relecture le refuse) ; nombres toujours écrits sans exposant (`nombres.ts`,
  `ecrireSansExposant`) ; un bloc inconnu refuse tout.
  `texteVersEtat` rend une seule pile (`controls_repeat`, ombres `math_number`), rejouable par
  `executerTortue` et rechargeable dans l'espace de blocs. Refus : instruction inconnue (le
  message la cite), nombre absent ou illisible, nombre à exposant (« « 1e2 » : écrire le nombre en
  entier (100). », `messageExposant`), `répéter` sans entier ≥ 0 ou sans crochets,
  crochets mal appariés, plus de 50 répétitions imbriquées, texte trop long. Un aller-retour
  texte → blocs → texte rend le même texte.
- **Jugement** (`jugement.ts`) : les deux programmes rejoués, segments comparés sans ordre ni
  chemin. `position` : même figure au même endroit (`memesTraces`) ; `forme` : à une translation,
  un quart de tour, un demi-tour ou un retournement près (`memesFormes`, les 8 symétries du
  quadrillage, chaque tracé ramené au coin bas gauche de son encadrement). Une rotation d'un
  autre angle ne compte pas. Réponse vide → faux sans message ; illisible, trop longue ou trop
  loin → faux avec le message de la tortue ; attendu illisible ou sans trait → jamais juste.
- **Nombre maximal de blocs** (`blocs: N` du bloc, réponse attendue `position | blocs 3 |
<programme>` ; sans limite, la forme d'avant) : `nombreDeBlocs` compte, sur le texte, chaque
  instruction et chaque `répéter` (les nombres, ombres, ne comptent pas ; un carré en `répéter` =
  3). Au-delà : faux avec « Ton programme utilise 8 blocs ; il en faut au plus 3. »
  (`depassementDeBlocs`), même si le tracé est juste ; un programme illisible garde son message de
  lecture. Programmes de calcul : pas de limite (« un bloc » y est flou).
- `normaliserSegments` range chaque droite dans une case de taille 1e-6 (direction, décalage) et
  cherche sa pareille dans les cases voisines : deux morceaux d'une même droite à cheval sur une
  frontière d'arrondi sont fusionnés (une clé arrondie les séparerait).

_Vérifié le 2026-12-08._

### Tortue de 4e et 3e

Chantier `tortue-variables` (journal `docs/archive/wip/tortue-variables-progress.md`). Même bloc ```tortue, clé `niveau: 4e | 3e` ; absente →
`base`, rien ne change (modèles publiés compris). Écran : boîtes à outils par niveau, carte et
corrigé au niveau, sélecteur de `/tortue` (§ L'écran d'une question tortue, § Trois pages).

- **Blocs admis** (`NIVEAU_DES_BLOCS` de `tortue/interpreteur.ts`, `connusTortue(niveau)`) :
  `base` = blocs tortue, `controls_repeat`, `controls_repeat_ext`, `math_number` ; **4e** + les
  variables (`variables_set`, `variables_get`, `math_change`) et `calcul_operation` (+ − × ÷)
  dans les entrées ; **3e** + `calcul_si`, `calcul_si_sinon`, `logic_compare`, `logic_operation`,
  `logic_negate`, `calcul_repeter_jusqua`. Jamais les blocs propres au calcul (`afficher`,
  `nombre`, `résultat`, `reste`) : bloc inconnu.
- **Boîtes à outils** (`toolboxTortue`) : **4e** = Tortue, Calcul (+ − × ÷, nombre), Variables
  (catégorie dynamique de Blockly : « Créer une variable… », mettre, ajouter, lire), Boucles
  (`controls_repeat_ext` seul, nombre de tours calculé) ; **3e** + Conditions (« si », « si /
  sinon », comparaisons, et / ou / non) et « répéter jusqu'à ». Un nom de variable refusé l'est
  dès sa création (`surveillerNomsDeVariables`, message `.tortue-nom-refuse` sous les blocs).
- **Exécution** : celle du moteur commun, mêmes règles que le calcul (variable jamais mise = 0,
  20 variables au plus, noms réservés refusés, condition vide fausse, égalité à la marge).
  **Nombre de tours** (`controls_repeat_ext`), à tous les niveaux : entier ≥ 0 à l'arrondi du
  calcul près (`toursEntiers`, `0,1 × 30` = 3), jamais arrondi en silence ; sinon arrêt
  `tours-non-entier` avec le tracé partiel (« Répéter : le nombre de fois vaut 2,5, il faut un
  nombre entier (0, 1, 2…). »). Écrit non entier ou négatif (`répéter 2,5 [ … ]`, `répéter -2`) :
  refusé dès la lecture. Les programmes de calcul (répétition calculée de 4e / 3e) gardent
  l'arrondi à l'entier le plus proche (Scratch).
  Distance négative = recule ; angle non entier admis. Arrêts :
  ÷ 0 → `division-par-zero` (« on ne peut pas diviser par 0 ») ; nombre infini → `trop-loin` ;
  boucle sans fin → `trop-long` (10 000 pas, une opération ou une comparaison comptent un pas).
  Étapes de l'animation : une par instruction tortue, aucune pour une variable ou un « si ».
- **Notation** (`tortue/niveaux.ts`) : sans niveau, celle de la tortue (`notation.ts`) ; en 4e /
  3e, celle des programmes de calcul (`calcul/notation.ts`, option `tortue`) avec en plus
  `avancer <calcul>`, `reculer <calcul>`, `tourner à droite <calcul>`, `tourner à gauche
<calcul>`, `lever le stylo`, `baisser le stylo` : `mettre n à 6 ; répéter n [ avancer 3 ;
tourner à gauche 360 ÷ n ]`. Écriture canonique du calcul (`−`, `×`, `÷`, virgule). Les mots
  propres au calcul sont refusés à la lecture en les nommant (« « afficher » n'existe pas pour la
  tortue… », de même `nombre`, `résultat`, `reste de`) ; les exemples des messages sont ceux de la
  tortue (`si n > 0 alors [ avancer 1 ]`, `n > 0`).
- **Compte des blocs** (`nombreDeBlocsTortue`) : en 4e / 3e, les instructions (mettre, ajouter,
  avancer, reculer, tourner, stylo, répéter, si, jusqu'à), jamais les calculs ni les conditions des
  entrées (l'hexagone ci-dessus = 4 blocs).
- **Jugement** inchangé (tracés comparés, `position` ou `forme`), rejoué au niveau ; réponse
  attendue `4e | position | blocs 4 | <programme>` (sans niveau : la forme d'avant).
- **Pour l'auteur** (`messageNiveauTortue`) : le bloc du niveau le plus haut qui dépasse, lu dans la
  notation de 4e / 3e même sans niveau (« « mettre … à » est un bloc de 4e (ajouter niveau: 4e) »
  plutôt qu'« instruction inconnue ») ; nom du bloc par `messageBlocAuDessus`, commun au calcul.
  Variable lue jamais mise : refusée dans `attendu:` (faute de frappe), admise dans `départ:`
  (« complète le programme » : `départ: répéter n [ … ]`, l'élève met `n`).

_Vérifié le 2026-12-08._

## Programme de calcul en réponse

Programmes de calcul de 5e (« choisir un nombre, ajouter 2, multiplier par 4 »), bloc `calcul
d'une question ([ubumark](ubumark.md)) ; écran : cf. « L'écran d'une question de calcul ».

- **Blocs interprétés** (`calcul/interpreteur.ts`, ADR 0039) : `calcul_nombre_choisi` (le nombre
  de départ, lu seulement : la variable de 5e « en lecture d'une donnée saisie »), `math_number`,
  `calcul_operation` (champ `OP` : `ADD`, `MINUS`, `MULTIPLY`, `DIVIDE`, entrées `A` et `B`),
  `calcul_resultat` (l'unique variable, 0 au départ), `calcul_mettre_resultat`,
  `calcul_afficher`, `controls_repeat` (nombre de tours écrit dans le bloc). L'élève ne crée pas
  de variable en 5e (cf. « Niveaux 4e et 3e »). Entrée vide
  → 0 ; blocs désactivés et calculs posés seuls ignorés ; piles de haut en bas. Erreurs : bloc
  inconnu (même dans une entrée, `math_arithmetic` compris), opération inconnue (illisible),
  division par zéro, nombre devenu infini, plus de 10 000 pas (`LIMITE_PAS_CALCUL` ; une opération compte un pas, comme une instruction
  ou un tour de boucle : un long calcul répété reste borné) ; les
  affichages déjà faits sont rendus.
- **Notation texte** (`calcul/notation.ts`) : `afficher <calcul>`, `mettre résultat à <calcul>` (ou
  `résultat = <calcul>`, plus court pour l'auteur), `répéter n [ … ]`, séparées par `;` ou un retour à la ligne.
  Calculs : nombres, `nombre` (ou `nombre choisi`), `résultat`, `+ − × ÷` (aussi `- * / :`),
  parenthèses ; × et ÷ avant + et −, de gauche à droite ; `−` devant un nombre en fait un
  négatif (`nombre + -3` d'une variable tirée), devant autre chose c'est refusé (écrire `0 − …`).
  Écriture canonique : `mettre résultat à …` (les mots du bloc ; en 5e, `résultat = résultat × 3`
  se lirait comme une égalité), `−`, `×`, `÷`, virgule décimale, sans exposant (`1e21` ne se relirait
  pas), parenthèses là seulement où l'arbre les exige — à droite d'une opération de même
  priorité aussi (`2 × (3 × 4)` reste tel quel) et autour d'un négatif opérande (`nombre + (−3)`).
  Un nombre trop grand pour être lu est refusé (jamais lu 0). Même longueur maximale que la tortue (`LONGUEUR_MAX_PROGRAMME`). Un nombre dans une entrée part
  en ombre ; un calcul, posé sur une ombre 0.
- **Jugement** (`calcul/jugement.ts`) : référence et réponse rejouées sur chaque nombre d'essai
  (`essais:`, sinon `ESSAIS_PAR_DEFAUT` = −3 ; 0 ; 1 ; 2 ; 5 ; 10 ; 0,5 — un seul essai ne
  sépare pas `× 2` de `+ 2`) ; juste si mêmes nombres affichés, dans le même ordre, ni plus ni
  moins, pour chaque essai (`memesAffichages`, marge relative 1e-9 : 0,1 + 0,2 = 0,3, pas 0,3001 ; près de 0, marge absolue 1e-12 : 10⁻¹¹ ≠ 0).
  Réponse vide → faux sans message ; illisible → le message de lecture ; erreur sur un essai →
  « Avec le nombre 0 : Division par zéro… » ; rien d'affiché sur aucun essai → « Ton programme
  n'affiche rien. » ; référence illisible, muette sur un essai ou en erreur, ou aucun essai →
  jamais juste (refusée à la publication).
  **Dépendre du nombre** : quand l'attendu affiche des choses différentes selon le nombre choisi,
  la réponse doit en dépendre aussi, sinon elle est fausse même si ses affichages coïncident
  sur les essais (« pour 3, affiche 10 » à un seul essai : `afficher 10`, `nombre × 0 + 10`) →
  « Ton programme affiche toujours la même chose, quel que soit le nombre choisi. »
  (`PROGRAMME_CONSTANT`). Mesuré par `dependDuNombre` sur les nombres témoins
  (`ESSAIS_PAR_DEFAUT`), un témoin en erreur ignoré, moins de deux témoins utilisables → on ne
  sait pas, rien refusé. Une réponse déjà fausse sur les essais garde son verdict sans message ;
  un attendu constant ne déclenche rien.

_Vérifié le 2026-12-08._

### Niveaux 4e et 3e

Même bloc ```calcul, même
interpréteur, même jugement ; la clé `niveau:` (5e par défaut) choisit les blocs **admis**
(`NIVEAU_DES_BLOCS` de `calcul/interpreteur.ts`) : un bloc au-dessus du niveau est un bloc inconnu
(`executerCalcul(etat, nombre, niveau)`, 5e par défaut : les appelants d'avant ne changent pas).

- **4e** : variables créées par l'élève — `variables_set` (« mettre x à », entrée `VALUE`),
  `variables_get`, `math_change` (« ajouter … à x », entrée `DELTA`), champ `VAR: { id }` résolu
  par la liste `variables` de l'état (`nomsDesVariables`) ; une variable jamais mise vaut 0 ; noms
  comparés sans majuscules ni accents (`Côté` = `cote`) ; 20 variables au plus (`VARIABLES_MAX`),
  nom de 20 caractères au plus, lettres / chiffres / `_`, jamais un mot du langage (`nombre`,
  `résultat`, `afficher`, `si`, `et`, `reste`, `par`, `faux`… : `verifierNomDeVariable`).
  « si » : `calcul_si` (entrées `CONDITION`, `ALORS`), `calcul_si_sinon` (+ `SINON`) ;
  comparaisons `logic_compare` (`EQ NEQ LT LTE GT GTE`), égalité à la marge du jugement
  (`egauxCalcul` : 0,1 + 0,2 = 0,3, et n'est pas < 0,3) ; condition vide = fausse ; un nombre à
  la place d'une condition (ou l'inverse) → illisible. Reste `math_modulo` (`DIVIDEND`,
  `DIVISOR`) : euclidien, jamais négatif (−7 par 3 → 2), par 0 → division par zéro.
  `controls_repeat_ext` (tours calculés) : arrondi à l'entier le plus proche, négatif → 0.
- **3e** : `logic_operation` (`AND` / `OR`, évaluation courte), `logic_negate`,
  `calcul_repeter_jusqua` (« répéter jusqu'à », entrées `CONDITION`, `DO` ; condition déjà vraie →
  aucun tour ; sans fin → « trop long »). Pas de « tant que » (Python du lycée).
- **3e, hasard** : `calcul_nombre_aleatoire` (entrées `A`, `B`), un entier entre deux entiers, bornes
  comprises, ordre indifférent ; borne non entière → `tirage-non-entier` ; voir « Nombre aléatoire ».
  Pas pour la tortue.
- Une comparaison, un ET / OU / NON, un reste, un tirage comptent un pas ; un tour de « jusqu'à » aussi.
- **Notation** : `mettre x à …` (ou `x = …`), `ajouter … à x`, `si <condition> alors [ … ]
sinon [ … ]`, `répéter <calcul> [ … ]` (un entier écrit reste le bloc de 5e), `répéter jusqu’à
<condition> [ … ]`, `reste de a par b` (a, b : nombre, nom, ou calcul entre parenthèses).
  Conditions : `= ≠ < > ≤ ≥` (lus aussi `!= <> <= >=`), `et` avant `ou`, `non (…)` toujours
  entre parenthèses, `faux` = condition vide. Un nom garde sa première écriture. L'état écrit
  porte la liste `variables` seulement s'il y en a (la 5e est écrite comme avant). La notation lit
  tous les niveaux ; `messageNiveau(texte, niveau)` dit à l'auteur le bloc qui dépasse (celui du
  niveau le plus haut) et le niveau à demander.
- **Contrôle du modèle** : chaque « si » de la référence doit être vrai et faux au moins une
  fois sur les essais (`branchesNonParcourues`), sinon refus : « « si nombre > 100 » n'est jamais
  vrai sur les essais : ajouter à essais: un nombre qui le rend vrai ». Un « si » jamais atteint
  compte comme jamais vrai. Une variable lue mais jamais mise (ni `mettre`, ni `ajouter`) dans
  `attendu:` ou `départ:` est refusée (`variableJamaisMise` : « « nombr » est lue mais jamais
  mise (faute de frappe ?) », dit avant le niveau ; revue #2716). Règle d'écriture qui en découle
  avec « la référence affiche quelque chose sur chaque essai » : un `afficher` seul dans un « si »
  sans « sinon » ne passe pas (les essais qui le rendent faux n'affichent rien) ; écrire un
  « sinon » ou un `afficher` hors du « si ».
- **Réponse attendue** : `4e | <essais> | <programme>` (rien devant en 5e : les réponses publiées
  ne changent pas) ; le jugement et le corrigé rejouent au niveau lu.
- **Blocs Blockly** (`calcul/blocs.ts`) : `calcul_si` (« si … alors », entrée `CONDITION` de
  type `Boolean`), `calcul_si_sinon`, `calcul_repeter_jusqua` ; les blocs génériques (`variables_set`,
  `math_change`, `math_modulo`) gardent leur définition Blockly, mais `francaiserBlocsCalcul`
  réécrit leurs textes comme la notation (« mettre x à », « ajouter 1 à x », « reste de la
  division de 7 par 2 », « Créer une variable… »), après `Blockly.setLocale` (qui les remettrait).
- **Boîtes à outils** (`toolboxCalcul(niveau)`) : 4e = Calcul (+ reste), Variables (catégorie
  dynamique `custom: 'VARIABLE'` de Blockly : bouton « Créer une variable… », « mettre », « ajouter »,
  lecture), Afficher, Conditions (« si », « si … sinon », les 6 comparaisons), Boucles
  (`controls_repeat_ext`) ; **pas de Résultat** ; 3e ajoute et / ou / non et « répéter jusqu'à ».
  Couleurs des catégories Conditions et Variables = celles des blocs génériques du thème Classic.
- **Noms de variables à la création** (`surveillerNomsDeVariables`, branché par `CalculEditeur`
  hors lecture seule) : à la création ou au renommage, un nom que l'interpréteur refuserait (mot
  du langage, mal écrit) ou confondrait (`Côté` après `cote` : `refusDeNouveauNom`) est retiré
  (création) ou remis à l'ancien nom (renommage) ; message sous les blocs (`.calcul-nom-refuse`),
  effacé à la prochaine action sur les blocs ou au prochain nom accepté. Comparé aux variables
  déjà acceptées, pas à celles présentes : Blockly envoie ses événements au tour suivant.
- **Boîte de saisie** (« Créer une variable… », « Renommer ») : le `<dialog class="blocklyDialog">`
  de Blockly 13, restylé dans `src/app.css` (la remise à zéro de Tailwind l'envoyait en haut à
  gauche, sans marges).

_Vérifié le 2026-12-08._

### Nombre aléatoire

Outil 125 (phase 0 validée le 2026-12-24, journal `docs/archive/wip/outil-125-progress.md`).

- **Notation** : `nombre aléatoire entre a et b` (a, b : nombre, nom, ou calcul entre parenthèses,
  comme `reste de a par b`) ; le « et » des bornes est lu avec elles, jamais par les conditions.
  Une variable peut s'appeler `aléatoire` (seul « nombre » suivi de ce mot est le bloc).
- **Lancer** : `executerCalcul` tire vraiment ; son dernier argument `tirer(n)` décide des tirages
  dans les tests.
- **Tous les cas** (`parcourirCas`) : le programme est rejoué en donnant à chaque tirage chacune de
  ses valeurs ; un cas a la probabilité 1 / produit des nombres de valeurs de ses tirages. Au plus
  `CAS_MAX` = 20 000 cas par nombre choisi et `LIMITE_PAS_CAS` = 1 000 000 pas pour tous les essais ;
  au-delà, ou pour « jusqu'à obtenir un 6 » : trop de cas.
- **Jugement** (`jugerAvecHasard`, dès qu'un des deux programmes contient le bloc) : bilans égaux sur
  chaque essai — mêmes affichages (à la marge `egauxCalcul`, dans l'ordre), mêmes chances exactes.
  Messages : `MANQUE_LE_HASARD`, `TOUJOURS_PAREIL` (il tire sans effet), `HASARD_EN_TROP`, `TROP_DE_CAS`, une erreur dans un seul cas suffit
  (division par zéro). Sans « nombre choisi » dans le programme, un seul bilan sert à tous les
  essais. La règle « dépendre du nombre » compare les bilans des témoins. Un programme sans hasard
  des deux côtés garde l'ancien jugement.
- **Limite connue** : un élève qui simule juste, mais avec bien plus de cas que l'attendu (six pièces
  jouées avec un dé : 46 656 cas), reçoit « trop de tirages ». Donner peu de tirages à `attendu:`.
- **Contrôle du modèle** : trop de cas → refus qui propose `répéter nombre [ … ]` avec
  `essais: 1 ; 2` ; un « si » doit être vrai et faux dans au moins un cas ; un cas sans affichage est
  admis si un autre affiche quelque chose.
- **Écran** : sans « nombre choisi » dans le programme, « Essayer avec » disparaît et `Lancer` porte
  `data-calcul-focus` (« Le programme affiche : 4 »). 1 000 lancers d'un ou deux dés tiennent dans
  `LIMITE_PAS_CALCUL`. Corrigé : tableau « Résultat affiché → chances » (20 lignes au plus), un seul
  sans nombre choisi, sinon un par essai (les faux d'abord, 3 au plus).

_Vérifié le 2026-12-24._

## L'écran d'une question tortue

- **Carte** : `TortueProgramme.svelte` (nœud ubumark, `components/markdown/nodes/`), monté par
  `FillBlanksInput` à la place du bloc (case `data-construire-case`). Il montre d'abord le
  quadrillage seul (rendu serveur, figure `montrer: oui` en gris), puis charge
  `TortueEditeur.svelte` par `import()` au montage : Blockly n'est téléchargé que par une carte
  tortue. Chaque modification des blocs donne `etatVersTexteTortue` ; la réponse de la case est ce texte,
  ou `''` quand le programme est vide, trop long (> `LONGUEUR_MAX_PROGRAMME`, message « Programme
  trop long », gardé après la validation) ou illisible. Une réponse déjà donnée revient en blocs
  (`texteVersEtat`) sans être renvoyée, même écrite autrement que `etatVersTexte` (point décimal).
  `FillBlanksInput` recrée la carte quand le bloc change (`{#key node.source}`).
- **`blocs:`** : « Au plus N blocs » au-dessus de l'éditeur (dès le rendu serveur), puis le
  compteur « Blocs : 5 / 3 » (`data-compteur-blocs`, `data-depasse`, rouge au-delà), compté comme le
  serveur. Dépasser est permis : Blockly ne bloque rien, la réponse part et le serveur la juge
  fausse. Le corrigé redit le message sous « Ton programme ».
- **Après la validation** (case verrouillée) : l'espace de blocs est recréé en lecture seule
  (`BlocklyWorkspace`, `readonly`), sans « Effacer » ; le quadrillage montre tout de suite le tracé
  final du programme de l'élève, vert juste ou rouge faux, et l'attendu en pointillés quand il est
  connu : réponse attendue de la case (`position | <programme>`), sinon `attendu:` du bloc. Jamais
  en évaluation notée (`attendu: ?`, case masquée). « Lancer » rejoue l'animation.
- **Corrigé** (copie corrigée, bonne réponse) : `TortueCorrige.svelte` via `BuildAnswer`, sans
  Blockly : quadrillage (tracé de l'élève et attendu en pointillés, ou tracé juste seul) et
  programmes en texte (« Ton programme », « Un programme juste »). La ligne `build` de
  `simple-correction.ts` porte la réponse attendue (`expected`), seul endroit où un énoncé masqué
  garde le programme de référence.
- **Hors question** (aperçu de l'éditeur riche, aide à l'écriture, `MarkdownRenderer` et
  `StaticBlockNode`) : la même carte, geste libre, rien de jugé.
- **`niveau: 4e | 3e`** : la carte passe le niveau du bloc à l'éditeur (boîte à outils, notation
  de la réponse, tracé verrouillé) et compte les blocs au niveau (`nombreDeBlocsTortue`) ; l'attendu
  en pointillés et le corrigé se lisent au niveau de la réponse attendue (`4e | …`), sinon à celui
  du bloc (gardé dans l'énoncé masqué).
- **PDF** (`ubumark/generators/tortue-typst.ts`) : cf. [ubumark](ubumark.md).

_Vérifié le 2026-12-08._

## L'écran d'une question de calcul

- **Carte** : `CalculProgramme.svelte`, monté par `FillBlanksInput` (case `data-construire-case`),
  `MarkdownRenderer` et `StaticBlockNode` (geste libre). Cadre d'attente au rendu serveur, puis
  `CalculEditeur.svelte` chargé par `import()`, avec le `niveau:` du bloc (boîte à outils et
  exécution de « Lancer » à ce niveau). Mêmes règles de réponse que la tortue : texte
  `etatVersTexteCalcul`, `''` si vide, trop long (« Programme trop long ») ou illisible ; réponse
  déjà donnée rechargée sans être renvoyée ; `{#key node.source}`.
- **« Essayer avec »** : champ (`data-calcul-focus`, focalisé à l'ouverture de la question),
  5 proposé, lu par `lireEssais` (virgule, `−`) ; « Lancer » ou Entrée → `executerCalcul` sur ce
  nombre : « Avec 2,5, le programme affiche : 18 ; 4,5 » (50 affichages au plus), « n'affiche
  rien », ou le message d'erreur (division par zéro…) sous les affichages déjà faits. Nombre
  illisible → « Écris un nombre… ». Toute modification des blocs efface le dernier lancer.
- **`départ:`** (calcul et tortue) : posé dans l'espace de travail quand la case est vide et pas
  jugée (aussi projeté en classe) ; il ne devient la réponse qu'au premier changement (Valider reste grisé tant que
  l'élève n'y a pas touché). Espace vidé puis carte recréée (autre question et retour) : le départ
  revient (réponse vide = pas répondu, retour à l'état de départ). Case jugée sans réponse : espace
  vide, jamais le départ.
- **Après la validation** : blocs en lecture seule, sans « Effacer », cadre vert ou rouge ;
  « Essayer avec » marche encore.
- **Corrigé** : `CalculCorrige.svelte` via `BuildAnswer`, sans Blockly : « Ton programme », « Un
  programme juste » (réponse attendue de la case, sinon `attendu:`), tous deux réécrits en
  écriture canonique (`reecrireCalcul` : « mettre résultat à », jamais `résultat =`), tableau « Nombre choisi →
  Ton programme affiche / Il fallait afficher » sur les essais, lignes fausses marquées
  (`data-juste`) ; « erreur », « rien » dans une cellule ; message de l'élève sous le tableau
  (référence connue : celui de `jugerProgrammeCalcul`, « affiche toujours la même chose » compris).
  Référence inconnue (`attendu: ?`) : la colonne de l'élève seule.
- **PDF** (`ubumark/generators/calcul-typst.ts`) : le cadre « À faire sur Chiphre » seul.

_Vérifié le 2026-12-08._

## Comment étendre

- Nouveau bloc de calcul : définition dans `calcul/blocs.ts`, entrée dans `toolboxCalcul` au bon niveau
  (et `NIVEAU_DES_BLOCS`), cas
  dans `executerCalcul` (et `INSTRUCTIONS` / `VALEURS` de `calcul/interpreteur.ts`), écriture et lecture dans `calcul/notation.ts` (l'aller-retour doit
  garder le calcul : `notation.test.ts`).
- Nouveau bloc tortue : définition et aperçu dans `tortue/blocs.ts`, cas dans l'`instruction` du
  domaine de `executerTortue` (et dans `NIVEAU_DES_BLOCS` / `INSTRUCTIONS`), lecture et écriture
  dans `tortue/notation.ts` et dans l'option `tortue` de `calcul/notation.ts`, entrée dans
  `TORTUE_TOOLBOX` ; `blocs.test.ts` vérifie
  que chaque bloc de la boîte à outils est interprétable.
- Bloc générique de Blockly (logique, variables… pour la 4e / 3e) : il ne s'exécute **que** par
  l'interpréteur, comme les blocs tortue et calcul ; ses générateurs ne servent qu'à l'aperçu
  (modèle de test d'aperçu : `generators/__tests__/print.test.ts`).
- Nouveau bloc de la page « Blocs » : cas dans `executerProgramme` (et `INSTRUCTIONS` / `VALEURS`
  de `programme/interpreteur.ts`, d'où `BLOCS_PROGRAMME`), définition et aperçu Python dans
  `programme/blocs.ts` s'il n'est pas de Blockly, entrée dans `PROGRAMME_TOOLBOX` ;
  `programme/__tests__/blocs.test.ts` refuse un bloc de la boîte à outils que le moteur
  n'exécute pas.
- Générateur Blockly inadapté à l'aperçu : le remplacer dans `installerGenerateursChiphre`.

_Vérifié le 2026-12-08._

## Tests

- `src/lib/shared/blockly/__tests__/` : configuration, médias, `aucun-javascript-execute.test.ts` (ADR 0039).
- `src/lib/shared/blockly/generators/__tests__/` : enveloppes, garde-fous, aperçu du bloc `print`.
- `src/lib/shared/blockly/tortue/__tests__/` : interpréteur (nominal, limites, erreurs), segments,
  blocs passés par un vrai `Blockly.Workspace` sérialisé (dont le champ de `controls_repeat`),
  étapes et `imageAnimation` ; `niveaux.test.ts` (4e / 3e : spirale, polygone, calculs dans les
  entrées, « si », « jusqu'à », blocs admis, ÷ 0, trop loin, trop long, noms, notation, compte des
  blocs, jugement) ; `niveaux-blockly.test.ts` : chaque bloc de la boîte à outils d'un niveau est
  admis à ce niveau, blocs passés par un vrai `Blockly.Workspace`.
  `src/lib/ubumark/__tests__/tortue/tortue-niveau.test.ts` : `niveau:` du parseur, réponse
  attendue avec niveau.
- `src/lib/shared/blockly/calcul/__tests__/` : interpréteur (opérations, variable, répétition,
  erreurs), `niveaux.test.ts` (4e / 3e : variables, conditions, reste, boucles, niveaux, état mal
  formé, aller-retours, branches, jugement), notation (priorités, lecture souple, refus expliqués, aller-retour), jugement (calcul
  écrit autrement, essais, marge, messages), `lireEssais` ; `sans-blockly.test.ts` : ni
  l'interpréteur, ni la notation, ni le jugement n'importent Blockly (imports suivis) ; `blocs.test.ts` : chaque
  bloc de la boîte à outils d'un niveau est défini et admis au niveau, programmes 4e / 3e passés
  par un vrai `Blockly.Workspace` (exécutés, réécrits à l'identique), textes français des blocs,
  noms refusés à la création et au renommage.
- `src/lib/components/markdown/nodes/__tests__/CalculProgramme.svelte.test.ts` (navigateur) :
  blocs → réponse, « Essayer avec » (Lancer, Entrée), messages, lancer effacé, programme vidé,
  trop long, `départ:` (calcul et tortue), verrouillé, question générée, `niveau: 4e` ; corrigé
  (`CalculCorrige`).
- `src/routes/(public)/programmes-de-calcul/__tests__/page.svelte.test.ts` (navigateur) : bac à
  sable, sélecteur de niveau (catégories, nominal 4e, « jusqu'à » en 3e, bloc au-dessus du niveau,
  nom refusé).
- `src/lib/components/blockly/__tests__/tortue-telephone.svelte.test.ts` (navigateur, 390 px et
  1280 px) : onglets, bascule au « Lancer », programme gardé, pause au départ.
- `src/lib/components/markdown/nodes/__tests__/TortueProgramme.svelte.test.ts` (navigateur) :
  figure montrée ou non, blocs → réponse en texte, programme vidé, trop long refusé, verrouillé
  (tracé rouge, attendu en pointillés), évaluation notée sans attendu, téléphone, question
  générée dans `FillBlanksInput` ; corrigé (`TortueCorrige`).
- `src/lib/shared/blockly/programme/__tests__/` : `interpreteur.test.ts` (moteur de la page
  « Blocs ») ; `blocs.test.ts` : boîte à outils ⊂ `BLOCS_PROGRAMME` et définie dans Blockly,
  programmes passés par un vrai `Blockly.Workspace` (listes, « si … sinon »), aperçu Python
  (indice − 1, `append`, `x = x + 1`, noms accentués, sans `= None`).
- `src/lib/shared/blockly/exercices/__tests__/` : `verification.test.ts` (2a) ; `saisie.test.ts`
  (valeurs tapées et relues à l'identique, lignes attendues, phrases) ; `formulaire.test.ts`
  (corps de l'API, erreurs nommées par cas, aller-retour, copie).
- `src/lib/components/blockly/__tests__/ExerciceBlocsEleve.svelte.test.ts` (navigateur) :
  consigne et exigences, « Pas encore » (cas visible détaillé, cas caché muet), « Bravo »,
  programme gardé repris, « Lancer » avec le cas choisi, « Recommencer », bloc figé.
- `src/routes/(public)/blocs/__tests__/page.svelte.test.ts` (navigateur) : console, pas de zone
  de dessin sans tortue, aperçu Python, tortue (zone et segments), erreur en français et bloc
  surligné, programme vide, programme gardé puis « Effacer tout ».
- `src/routes/(public)/tortue/__tests__/page.svelte.test.ts` (navigateur) : sélecteur de niveau
  (base avec aperçu Python, 4e, 3e), nominal 4e, bloc au-dessus du niveau, nom réservé.
- `src/lib/components/markdown/nodes/__tests__/TortueProgramme-niveau.svelte.test.ts` (navigateur) :
  carte tortue de 4e (boîte à outils, réponse en notation de 4e, `départ:` à compléter, compte des blocs).
- `src/lib/components/__tests__/Sidebar.svelte.test.ts` : « La Tortue » visible sans connexion.

_Vérifié le 2026-12-08._

## Écarts connus

Les écarts de cette zone sont au [registre des écarts](../ecarts/registre.md) : `pnpm ecarts`. Un écart s'écrit là-bas, jamais ici.

_Vérifié le 2026-12-08._
