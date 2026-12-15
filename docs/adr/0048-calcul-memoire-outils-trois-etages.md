# 0048 — Calcul, mémoire, outils : trois étages

- **Statut** : acceptée — complète l'[ADR 0046](0046-registre-en-langue-interne-une-porte-traduit.md)
  (mise en œuvre : chantier `registre-reference`, `docs/archive/wip/registre-reference-progress.md`)
  · point ouvert fermé par l'[ADR 0049](0049-memoire-six-genres-calcul-trois-calculateurs.md)
- **Date** : 2026-12-01 · **Décidée par** : David (« je valide », sur la forme en trois étages puis
  sur les deux termes)

## Contexte

Le registre des commandes est la référence commune de l'Atelier, de `pnpm math` et de la future
calculatrice. En y descendant les calculs de l'Atelier, une question est restée sans règle. David,
le 2026-12-01 : « le problème dans la descente vers le registre, c'est la distinction entre la partie
calcul du registre et la partie "mémoire" de l'atelier qui articule tous les objets entre eux ».

Mesuré le même jour (trois inventaires, puis une sonde de 22 suites de lignes) :

- **deux mémoires**. Celle de l'Atelier (`atelier.svelte.ts`) : les objets par leur texte, leurs
  liens, prêt / en attente / en erreur, renommage et suppression en cascade. Celle du registre
  (`EvalState`) : un sac à plat de valeurs, fonctions et récurrences, apparu pendant la descente
  pour les outils sans Atelier ;
- **trois mécanismes à la fois** entre les deux : l'Atelier recopie ses objets dans le sac du
  registre (`syncEngine`), il remplace aussi lui-même les noms dans le texte de la commande, et le
  registre sait lire `f` dans son sac — lecture qui ne sert jamais dans l'Atelier. Ce que le sac ne
  porte pas passe à la main, argument par argument (`startsAt`, le rang de départ d'une carte) ;
- **`pnpm math`** passe par un quatrième chemin (`repl.ts`), sans virgule décimale, sans fonctions
  dépliées, sans récurrences ;
- des **divergences** qui ne sont pas des calculs mais des règles de mémoire : `a = 2` crée une
  valeur dans l'Atelier et répond « faux » au registre ; `f(x) = a*x`, `a := 2`, `f(3)` répond 6
  dans l'Atelier et « Écriture non reconnue » au registre ; `b <- 5` tapé dans l'Atelier pose une
  valeur dans le moteur sans créer d'objet (`b+1` → 6, sans carte).

Critère donné par David : « il me faut le résultat le plus propre et le plus maintenable, quelle que
soit la quantité de travail demandée ».

## Décision

Trois étages, et un seul sens : chaque étage ne connaît que celui du dessous.

1. **Le calcul** — le registre des commandes. Il reçoit une ligne et un **contexte de calcul**, il
   rend une réponse. Il ne retient rien d'un appel à l'autre. Une ligne qui définit (`f(x) = 2x+3`,
   `u(0) = 3`) est lue par le calcul, qui répond « ceci définit f » ; il ne range rien.
2. **La mémoire des objets** — un module commun, sans écran, hors des commandes. Il range les
   objets, sait ce qui les relie (qui cite qui, qui attend un paramètre, qui est en erreur), porte
   les règles de nom (définir, redéfinir, renommer, supprimer) et fabrique le contexte de calcul. Il
   appelle le calcul ; le calcul ne le lit jamais.
3. **Les outils** — l'Atelier, la calculatrice, `pnpm math`. Chacun crée **sa** mémoire des objets
   (une instance, son propre contenu) et n'y ajoute que ce qui lui est propre : cartes, tracés,
   figures, grille, annulation et rangement pour l'Atelier ; touches et écran pour la calculatrice ;
   terminal pour `pnpm math`. Tous passent par la porte de l'ADR 0046.

Le **contexte de calcul** est tout ce qu'un calcul a le droit de savoir d'un objet : sa formule et
sa lettre, son ensemble écrit (« sur », morceaux), pour une suite son genre (explicite ou
récurrence), son premier rang et son premier terme, une valeur, le paramètre attendu, le mode exact
ou approché, l'unité d'angle. Jamais une couleur, une carte ou un tracé.

## Écarté

- **Chaque outil écrit sa mémoire** (trois codes) : les règles de nom s'écrivent trois fois et
  divergent — c'est ce qui est mesuré entre l'Atelier et le registre (`a = 2`, un premier terme
  `1/3`, `a(n) = 3` qui écrase une valeur `a`).
- **La mémoire dans les commandes du registre** (l'`EvalState` d'aujourd'hui, étendu) : la réponse
  d'une commande dépend alors de ce qui a été tapé avant (la valeur fantôme de `b <- 5`), et
  l'Atelier, qui a des objets que le registre ne connaît pas (listes, points, figures), garde deux
  sources à remettre d'accord.
- **Les deux mémoires, avec une règle de recopie écrite** : l'état actuel mis par écrit ; les
  doublons restent.
- **Un petit sac pour la calculatrice et `pnpm math`, la mémoire de l'Atelier à part** (ma première
  recommandation, moins de travail) : deux codes de mémoire au lieu de trois, même défaut. Écartée
  par le critère de David.

## Conséquences

- L'`EvalState` cesse d'être un état caché du registre : ce qu'il porte devient le contexte de
  calcul, donné à chaque appel. Les commandes qui écrivent un état (`.def`, `.let`, `.undef`,
  `.unset`, `.clear`, `.inv`, `.def'`) deviennent des gestes de la mémoire des objets.
  **Précisé le 2026-12-05** (Q-C9-2 (a), David : « je valide » ; fait en PR C9b) : ces sept
  commandes sont **retirées** du registre, avec `.vars`, `.fns`, `:=` et `<-`, plutôt que gardées
  comme autres écritures des gestes — les gestes existent déjà (`f(x) = …`, `a = 2`,
  `.supprimer f`, `.objets`, `.valeurs`, `.fonctions`). `a := 2` répond la phrase de l'Atelier
  (« Pour définir « a », écris a = 2. ») ; `pnpm math` garde ses phrases pour les commandes
  retirées. Sans contexte, le registre calcule sur le contexte vide : entre deux appels, il ne
  garde rien (le mode et la dernière réponse sont tenus par la mémoire depuis la PR C9a).
- L'Atelier cesse de recopier ses objets dans le moteur et de remplacer les noms dans le texte : une
  seule lecture des noms, celle du calcul, dans le contexte. Les arguments passés à la main
  (`startsAt`) disparaissent dans le contexte.
- La partie de la classe `Atelier` qui articule les objets sort de l'Atelier et de Svelte pour
  devenir le module commun ; l'Atelier garde l'écran. C'est le gros du travail, accepté.
- Précise deux décisions antérieures : « l'atelier détient les noms » (en-tête de
  `atelier/engine.ts`) — c'est désormais sa mémoire des objets ; « le remplacement se fait une fois,
  à l'entrée du registre » (journal, 2026-11-30) — il s'y fait toujours, depuis le contexte.
- **Le rangement** (précisé le 2026-12-01, validé par David : « oui ») : la liste des objets est
  rangée dans un tableau que l'outil peut **prêter** à sa mémoire. Un outil à écran (l'Atelier, la
  calculatrice graphique) prête un tableau que son écran suit, pour ne redessiner que l'objet qui
  change ; la mémoire y écrit sans savoir qu'il est suivi. Le prêt est facultatif : sans lui
  (`pnpm math`), la mémoire a son propre tableau. **Seule la mémoire écrit dans le rangement** :
  l'outil qui le prête le lit, il n'y écrit jamais à côté. Un test garde cette règle à la fin de
  l'étape A du chantier, comme un autre garde l'absence d'écran dans le module. Écarté : la
  mémoire garde sa liste et l'outil la recopie — deux listes à tenir d'accord, et le suivi objet
  par objet à réécrire dans chaque outil à écran.
  Depuis l'étape A3 (validé par David le 2026-12-01 : « oui »), le rangement prêté porte aussi la
  grille — cellules sans nom, titres, valeurs des formules — et **les entrées des colonnes
  nommées** (`listEntries`) : la grille les relit à chaque cellule affichée, et un outil à écran
  les garde d'un changement à l'autre au lieu de laisser chaque cellule suivre tous les objets.
  Un outil sans écran les calcule à la demande (`listEntriesOf`).
  Depuis l'étape A6 (validé par David le 2026-12-01 : « je te suis »), il porte aussi **l'unité
  d'angle** : un réglage du contexte de calcul, donc tenu par la mémoire (`setAngleUnit`, qui
  recalcule les mesures d'angle), et rangé là pour que l'écran de l'outil le suive. Écarté :
  l'outil garde le réglage et le donne à chaque calcul — chaque outil referait ce passage, et une
  mémoire seule ne saurait plus calculer un angle.
- Reste inchangé : les étapes de résolution vivent dans l'Atelier (D3 du chantier) ; statistiques,
  lois, `.tabuler`, `.relever` aussi (Q1), avec leurs listes.
  **Précisé le 2026-12-05** (étape C, PR C8a, C8b, C8c ; Q-C8c-5 (a), David : « je valide ») : le
  CALCUL de `.stats`, `.ajustement`, des cinq lois et de `.tabuler` est passé au registre, qui le
  rend en texte et rangé ; l'Atelier garde son geste (listes, scène du bloc ```loi, formules de la
  grille). Les commandes de données (`.relever`, `.simuler`, `.fréquence`, `.échantillons`,
  `.croiser`, `.filtrer`, `.comparer`) restent à l'Atelier, hors du registre et hors de la mémoire :
  elles créent leurs listes par une étape qu'on annule, et personne d'autre ne les appelle (le
  tirage reste à la calculatrice).
- **Ouvert, à étudier avant le code** : les liens traversent les genres d'objets (un point sur une
  courbe cite une fonction, une formule de liste cite une valeur). La mémoire des objets
  connaît-elle les six genres de l'Atelier, ou trois (valeur, fonction, suite) avec des genres
  ajoutés par l'outil ?
