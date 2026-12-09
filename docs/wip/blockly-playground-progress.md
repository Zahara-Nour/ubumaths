# Chantier « blockly-playground » — un environnement de blocs général

## Reprendre ici

_Mis à jour le 2026-12-09, étape 1 et moteur neuf validés._

- **État** : phase 0, orientation validée par David (§ 3) : blocs génériques interprétés (Q5), sorties console + tortue, découpage en 3 étapes · **Prochaine action** : PR 1a, moteur neuf (`shared/blockly/programme/`), tests d'abord · **En attente de David** : rien · **Pièges en cours** : ADR 0039 (jamais de JavaScript généré puis exécuté) ; étape 3 = données d'élèves → question d'accès avant tout SQL ; l'entrée « Blocs » de la barre latérale attend l'étape 1 (cf. `accueil-infos-flottant-progress.md`) · **Worktree / branche** : `ubumaths-wt-blockly-playground` · `feat/blockly-playground`

---

## 1. Origine

Le 2026-12-09, en triant la barre latérale de l'accueil, David garde une entrée « Blockly/Scratch ».
Les deux bacs à sable existants (`/tortue`, `/programmes-de-calcul`) sont des cas particuliers faits
pour les modèles de questions. David veut rouvrir l'environnement général.

**Ce qui a existé** : le « Blockly Playground » (juin 2026, `/blockly/playground` puis `/dev/blockly`) :
blocs génériques de Blockly (Logique, Boucles, Math, Texte, Listes, Variables, Fonctions), code
JavaScript / Python généré, exécuté dans un worker, sortie en console, plein écran. Pas de scène ni de
lutin. **Retiré le 2026-11-16** (#2715, commit `144e47da19`) : le worker s'évadait (revue
`security-auditor` de #2627), d'où l'[ADR 0039](../adr/0039-blocs-interpretes-par-chiphre.md) : les
blocs sont interprétés par Chiphre, jamais évalués en JavaScript.

**Ce qui reste** : `BlocklyWorkspace.svelte`, `toolbox/standard.ts`, les générateurs (aperçu Python),
l'interpréteur des blocs tortue et calcul (`src/lib/shared/blockly/`). La page et la console retirées
sont dans `144e47da19^` (`BlocklyPlayground.svelte`, `BlocklyToolbar.svelte`, `BlocklyOutput.svelte`).
Doc : [blockly.md](../systeme/blockly.md).

## 2. Phase 0 — questions à David (2026-12-09)

- **Q1 — Quel genre d'environnement ?**
  (A) « à la Scratch » : une scène avec un personnage qui bouge, parle, change de costume ;
  événements « quand le drapeau est cliqué » ; (B) « des blocs qui écrivent du code » : boucles,
  variables, listes, texte, le programme affiche dans une console, on voit le Python équivalent ;
  (C) B d'abord, la scène ensuite.
- **Q2 — La tortue comme scène ?** Dans l'environnement, une zone de dessin avec la tortue (les blocs
  tortue existants) en plus des blocs génériques, plutôt qu'un personnage neuf.
- **Q3 — Qui, et garde-t-on les programmes ?** Public sans compte et rien d'enregistré (comme
  `/tortue`), ou programmes enregistrés pour l'élève connecté (données, RGPD) ?
- **Q4 — Partage ?** Un prof donne un programme de départ à ses élèves, un élève montre le sien :
  maintenant, plus tard, jamais ? (Tout programme venu d'un autre exige l'interpréteur, ADR 0039.)
- **Q5 — Exécution** (architecture, à trancher par David) : étendre l'interpréteur de Chiphre aux
  blocs génériques (dans la ligne de l'ADR 0039 ; recommandation), ou autre voie.

## 3. Décisions

- **2026-12-09 — Q5 : l'interpréteur** (David). Les blocs génériques passent par l'interpréteur de
  Chiphre (ADR 0039), en étendant le moteur commun (`creerMoteur`).
- **Option écartée : JavaScript dans un cadre isolé** (`<iframe sandbox="allow-scripts">`, origine
  opaque, worker interne coupé au délai). Jamais étudiée avant (rien dans le journal archivé
  `blockly`). Faisable pour le jeu libre, mais la correction l'exclut : en évaluation le serveur
  rejoue le programme (`evaluation-attempts.ts` → `validateAnswer` → `jugerProgrammeTortue`) ;
  exécuter du JS d'élève côté serveur est exclu, et un résultat envoyé par le navigateur se
  falsifie. Un montage mixte (cadre pour le jeu, interpréteur pour les exercices) ferait deux
  moteurs qui peuvent diverger, pour n'économiser que les blocs jamais corrigés.
- **2026-12-09 — « exercice Blocks »** (David) : l'élève fait ou complète un programme en blocs
  qui répond à une consigne, vérifié automatiquement. Ni une question (trop légère), ni un exercice
  de fiche (pas corrigé par la machine) : modèle = les **exercices Python** (`/python-exercises` :
  consigne, programme de départ, vérifications entrée → sortie ou contre une solution cachée,
  « Vérifier » / « Soumettre », affectation, résultats). Vérification par l'interpréteur, donc
  rejouable par le serveur.
- **2026-12-09 — Q1 à Q4 et découpage** (David, « oui » aux recommandations) :
  - **Q1** : B, blocs génériques (variables, boucles, conditions, listes, texte), sortie en console,
    aperçu Python ; pas de scène « à la Scratch ».
  - **Q2** : la tortue sert de scène, dans le même environnement (console + zone de dessin) ;
    `/tortue` et `/programmes-de-calcul` restent tels quels.
  - **Q3** : page libre sans compte, rien sur le serveur (dernier programme gardé dans le
    navigateur) ; les exercices affectés enregistrent les tentatives (étape 3).
  - **Q4** : partage prof → élèves = l'affectation d'un exercice Blocks (programme de départ
    compris) ; pas de partage entre élèves.
  - **Découpage** : (1) page « Blocs » libre ; (2) exercices Blocks, vérification par l'élève,
    rien d'enregistré ; (3) affectation et résultats (migration, question d'accès).
- **2026-12-09 — Étape 1 validée** (David, « je valide ») :
  - **Nom** : la page s'appelle « Blocs ».
  - **Blocs** : ceux déjà interprétés (nombres, variables, calculs, reste, comparaisons, ET / OU /
    NON, « si », « si… sinon », « répéter n fois », « répéter jusqu'à ») et la tortue ; **en
    plus** : « afficher », « pour i allant de a à b », texte (texte, joindre, longueur), listes
    (créer, ajouter, élément n° k, longueur), « nombre au hasard entre a et b ». **Pas encore** :
    fonctions (étape suivante), « demander un nombre » (les exercices donneront les valeurs).
  - **Listes numérotées à partir de 1** (comme Scratch et Blockly) ; l'aperçu Python convertit.
  - **Nominal** : page publique sans compte ; éditeur, Lancer, console, zone de dessin seulement si
    le programme utilise la tortue, « Voir en Python » replié ; dernier programme gardé dans le
    navigateur, « Effacer tout » ; `/tortue` et `/programmes-de-calcul` inchangées, liées ;
    entrée « Blocs » de la barre latérale.
  - **Limites** : boucle sans fin arrêtée au nombre de pas (« Programme trop long : il a été
    arrêté », affichages d'avant gardés) ; console bornée (~1 000 lignes, signalé) ; liste ou
    texte trop grands refusés ; programme vide → « Ajoute des blocs ».
  - **Erreurs** (message en français, bloc fautif surligné) : division par zéro ; variable
    utilisée avant d'avoir une valeur ; élément hors de la liste ; texte + nombre ; entrée vide là
    où il faut une valeur.
- **2026-12-09 — Moteur neuf pour « Blocs »** (David, B) : un interpréteur à part
  (`src/lib/shared/blockly/programme/`), valeurs typées (nombre, texte, liste, vrai / faux),
  règles strictes (variable sans valeur, entrée vide → erreur). Réutilise la lecture
  (`lecture.ts`) et le tracé de la tortue ; **ne touche pas** `creerMoteur` (questions tortue et
  calcul en prod). Écarté : agrandir `creerMoteur` avec un interrupteur de règles (risque sur les
  corrections en prod). Étape 1 = 2 PR : (1a) moteur seul et ses tests ; (1b) page « Blocs ».
