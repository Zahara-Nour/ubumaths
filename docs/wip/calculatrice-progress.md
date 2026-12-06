# Calculatrice de Chiphre — journal de chantier

> Session `calc`, ouverte le 2026-12-01. Pas de worktree : rien n'est codé, le code viendra après
> l'étape D du chantier [`registre-reference`](../archive/wip/registre-reference-progress.md).

## Reprendre ici

_Mis à jour le 2026-12-06, après #3731 (ouverture : « oui » de David)._

- **État** : #3731 mergée, la calculatrice est publique (en ligne au prochain `deploy:prod`,
  demandé par David seul). PR du lien « Calculatrice » dans la barre et de la bulle de survol en
  français (`(1,5 ; 2,25)`) sur `feat/calculatrice-lien-bulle` (§ « Lien et bulle »).
- **Prochaine action** : merger la PR du lien et de la bulle (CI verte) ; puis versement : doc
  finale, journal archivé dans `docs/archive/`.
- **En attente de David** : rien. À lui proposer : bulle de survol dans le nuage de Suites (absente,
  points en surimpression) ; diamant de lecture qui reste sur l'axe quand f change.
- **Pièges en cours** : dossier `../ubumaths-wt-calculatrice-ouverture` (reste `.svelte-kit`) à
  effacer par David ; une sauvegarde `lint-staged automatic backup` dans `git stash`.
- **Worktree / branche** : `ubumaths-wt-calculatrice-lien` · `feat/calculatrice-lien-bulle`,
  serveur 5176 (lien du tailnet `:8444/calculatrice`).

---

## Le besoin (David, 2026-12-01)

Une calculatrice à nous, qu'on puisse par exemple mettre dans un modèle de question pour que
l'élève s'en serve. Elle doit être :

- **modulable** : on choisit telles fonctionnalités pour tel modèle de question ;
- **belle** graphiquement ;
- disponible en **deux modèles**, collège et lycée ;
- **ergonomique** : fonctionnalités faciles à trouver et à utiliser ;
- d'une **qualité excellente pour le tracé des courbes**.

Référence du commerce : la **NumWorks** (facile, puissante). Esprit : un **mini Atelier** centré sur
ce que les élèves utilisent régulièrement en cours, sans fonctionnalité inutile. À faire : la
liste explicite des fonctionnalités par modèle, les réglages, un fonctionnement par applications
comme la NumWorks ou non. Effort maximal sur la ligne de saisie : une saisie MathLive comme celle de
l'Atelier, pour des maths bien écrites.

## Déjà tranché ailleurs (ne pas reposer)

- **D1 de `registre-reference`** : le registre des commandes donne la réponse brute, la même pour
  l'Atelier, `pnpm math` et la calculatrice ; l'outil l'habille, ne la remplace jamais.
- **[ADR 0048](../adr/0048-calcul-memoire-outils-trois-etages.md)** : la calculatrice a SA mémoire
  des objets (même code que l'Atelier, son propre contenu) ; elle n'ajoute que touches et écran.
  Elle prête à sa mémoire un tableau que son écran suit.
- **[ADR 0049](../adr/0049-memoire-six-genres-calcul-trois-calculateurs.md)** : la mémoire connaît
  six genres ; la calculatrice dit lesquels elle accepte (elle peut refuser `A = (1 ; 2)`).
- **Q4 de `registre-reference`** : les commandes de noms (définir, effacer) restent au registre,
  pour la calculatrice. La virgule se pose à l'affichage.

## Décisions (2026-12-01)

1. **Les étapes restent à l'Atelier seul** (D3 confirmé). Raison : dans une question, des étapes
   feraient l'exercice à la place de l'élève ; une calculatrice donne un résultat. Piste laissée
   ouverte : « Ouvrir dans l'Atelier » sur une page publique, jamais dans une question.
2. **Statistiques, probabilités (dont la binomiale) et tableau de valeurs sont indispensables.**
   Ils devront descendre au registre (Q1 de `registre-reference` les gardait dans l'Atelier). On
   attend l'avancement de `registre-reference`, qui le fera confirmer avant de découper son étape C.
3. **Deux modèles, un seul moteur, deux préréglages** (« je confirme deux modèles sur un seul
   moteur avec deux préréglages »). Collège et Lycée sont deux listes de fonctions toutes faites ;
   le prof part d'un préréglage et retire ou ajoute. Pas de règles de calcul propres au collège :
   ce qui change selon le niveau est un réglage (angles en degrés au collège…). Élargit « calculatrice
   graphique de niveau lycée » du journal de `registre-reference`.
4. **Un module « résoudre » est possible au collège** (intérêt à voir) : la calculatrice habille
   la réponse du registre (`S = {3}` → `x = 3`, `S = ]−∞ ; 3[` → `x < 3`). Vérifié le
   2026-12-01 : `parseStudentDomainPieces` lit déjà les `answer` de `.résoudre` en LaTeX
   (fractions, racines, ln, réunions, ∅) une fois « S = » ôté, et `formatCondition` les réécrit en
   conditions ; seul défaut, un point isolé écrit `3 ≤ x ≤ 3` au lieu de `x = 3`. Rien à changer
   au registre ; l'écriture des réponses de `.résoudre` devient un contrat (dit à
   `registre-reference`).
5. **Où elle vit : dans un modèle de question ET sur une page publique `/calculatrice`**, seulement
   (« seulement a et b »). Dans une question, le prof l'active avec les fonctions de son choix
   (bouton « Calculatrice » sous l'énoncé). La page publique sert les devoirs à la maison. Écartés :
   un réglage « calculatrice autorisée » pour toute une série ou évaluation ; les fiches papier.
6. **Téléphone : la version « sans bandeau »** (maquettes 3 et 4 de la page des maquettes). La
   calculatrice prend tout l'écran ; « ▾ Question » (ou glisser vers le bas) la réduit en une barre
   en bas de la question, qui **montre la dernière ligne de calcul** ; toucher la barre la remonte
   dans l'état laissé. Écartés : le bandeau de consigne replié / déplié ; la coque dessinée (a) n'a
   pas d'intérêt (« quel est l'intérêt d'avoir une coque toujours présente qui prend plein de
   place ? »).
7. **Copier un résultat dans le champ réponse : toujours permis, sans réglage du prof** (« je
   valide »). On touche la valeur de la barre repliée (téléphone) ou d'une ligne de l'historique
   (ordinateur) : deux choix, valeur exacte (`√34`) ou approchée (`5,830952`) ; elle va dans le
   champ réponse où est le curseur. Raison : la calculatrice a déjà fait le calcul, coller évite
   les erreurs de recopie ; arrondir reste à l'élève (`5,830952` collé à « au mm près » est faux).
8. **Tablette et ordinateur** (« je valide ») : tablette à l'horizontale = question à gauche,
   calculatrice à droite, rien à basculer ; tablette à la verticale = comme le téléphone (plein
   écran + barre repliée) ; ordinateur = **panneau fixe à droite** de la question (jamais par-dessus),
   clavier physique, clavier dessiné à la demande, Ctrl + K ouvre et ferme, chaque ligne de
   l'historique copiable dans la réponse. Écartée : la fenêtre flottante.
9. **Applications : écran d'accueil à tuiles (c), pas d'onglets** (« je n'aime pas les onglets,
   ça alourdit encore l'interface. ok pour c »). Une seule application choisie par le prof → la
   calculatrice s'ouvre directement dedans, sans accueil ni « ‹ Applications » ; plusieurs →
   l'accueil, avec seulement celles-là ; page publique → toutes celles du préréglage. Elle rouvre
   toujours là où l'élève l'a laissée.
10. **Ce que le prof règle dans un modèle : le préréglage (Collège / Lycée) et les applications
    utiles, rien d'autre** (« oui »). Contexte dit par David : la calculatrice ne vient que dans
    les modèles plus complexes (les questions travaillent d'abord le calcul mental) ; la
    modularité sert à **alléger l'interface**, pas à interdire. Le reste s'allège tout seul : une
    application → ouverture directe (décision 9) ; le clavier ne montre que les touches de
    l'application ouverte ; le préréglage Collège n'a ni ln, ni exp, ni dérivée, ni lois. Écartés :
    le réglage touche par touche ; des « familles » à retirer (fractions exactes, résoudre…),
    pensées contre la triche — à ajouter seulement si un cas réel le demande.
11. **Les applications de chaque préréglage** (« je valide ») :
    - **Collège** : Calculs · Fonctions allégée (courbe, tableau de valeurs, lire une image ; ni
      extremums, ni asymptotes, ni points remarquables automatiques) · Statistiques · Hasard
      (nombre aléatoire, simulation, 4e-3e) ;
    - **Lycée** : Calculs · Fonctions · Suites · Statistiques (dont deux variables : point moyen,
      ajustement affine) · Probabilités (n!, k parmi n, binomiale) · Résoudre.
      Pas de Hasard au lycée (simulation en Python au programme, Python déjà dans Chiphre) ; pas de
      Résoudre au collège pour commencer (résoudre est ce qu'on y apprend ; l'habillage de la
      décision 4 est prêt si un modèle réel le demande). Laissés de côté : Python, tableur,
      régressions non affines, inférence, complexes, loi normale.
12. **Une seule touche « − », jamais de touche « opposé » distincte** (David : « c'est un non-sens
    mathématique et ça cause plein d'erreurs sur certaines calculatrices »). Le moins se lit
    d'après sa place, comme dans l'Atelier (`-3`, `2×(−3)`, `−2²` = −4).
13. **Contenu de Calculs** (« je valide ») — collège ET lycée : 4 opérations, priorités, parenthèses ; fractions (résultat irréductible) ; puissances, carré, cube ; √, π ;
    notation scientifique (×10ⁿ) ; cos, sin, tan et réciproques (degrés au collège ; degrés ou radians
    au lycée) ; `Ans`. Collège seul : division euclidienne (quotient et reste), décomposition en
    facteurs premiers. Lycée seul : exp, ln, e ; racine n-ième, exposant réel ; valeur absolue ;
    variables et fonctions nommées dans un calcul. Écartés : log décimal, complexes, degrés-minutes-
    secondes, binaire. Pas de variables au collège.
14. **Exact et approché affichés tous les deux** (« je valide ») : `√34 ≈ 5,830952`,
    `3/4 = 0,75` ; une seule valeur quand le résultat est un décimal exact (2 + 3 = 5). Pas de
    bouton de bascule.
15. **Contenu de Fonctions au lycée** (« je valide ») : en plus de la version collège (courbe,
    tableau de valeurs, image en touchant la courbe), un menu « Sur la courbe » avec six outils,
    résultat marqué sur le dessin : **zéros** ; **minimum / maximum** ; **antécédents de k** ;
    **intersection de deux courbes** ; **nombre dérivé et tangente** en un point (1re) ;
    **intégrale** avec l'aire coloriée (Tle). Valeurs : **exactes quand le registre les trouve,
    avec l'approchée** (`x = 2 − √3 ≈ 0,27`, règle de la décision 14), sinon l'approchée seule
    trouvée sur la courbe (`x ≈ 1,8955`), sans message. Écartés : tableau de variations
    automatique et coloriage de la zone f(x) < k (ils feraient l'exercice ; à ajouter seulement si
    un modèle réel le demande, décision 10), asymptotes automatiques, courbe de f′ seule, courbes
    paramétrées ou polaires.
16. **Contenu de Statistiques** (« je valide ») : données entrées en **liste de valeurs** ou en
    **tableau valeurs / effectifs** (collège et lycée ; pas de classes `[10 ; 12[` pour
    commencer). Un seul écran « Résumé ». **Collège** : effectif total, moyenne (pondérée avec
    effectifs), médiane, étendue, min, max, fréquences en %, effectifs cumulés (3e). **Lycée** : en
    plus Q1, Q3, écart interquartile, écart-type. **Quartiles du programme de 2de**, comme partout
    dans Chiphre ([statistiques.md](../systeme/statistiques.md)), jamais ceux des calculatrices du
    commerce. Graphiques : diagramme en bâtons (collège), plus boîte à moustaches (lycée) ; écartés
    pour commencer : diagramme circulaire, histogramme. **Deux variables (lycée)** : colonnes x, y →
    nuage, point moyen, droite d'ajustement tracée, coefficient r (Tle complémentaires), calcul de y
    pour un x donné (interpoler, extrapoler). **Changement de variable** (z = ln y, TCOMP-323,
    TTECHNO-052) : plus tard, seulement si un modèle réel le demande.
17. **Contenu de Hasard (collège seul)** (« je valide ») : tirer une fois un **entier entre a et
    b**, raccourcis **dé** et **pièce** (pas de décimal entre 0 et 1). **Simuler** n répétitions
    (10, 100, 1 000, 10 000 ou n tapé) d'un dé, d'une pièce, de la **somme de deux dés** ou d'une
    **urne** (nombre de boules de chaque couleur) → tableau effectifs et fréquences par issue,
    graphique de la fréquence d'une issue au fil des répétitions (stabilisation, 3e). Écartés :
    la probabilité théorique affichée à côté (ce serait l'exercice) ; les expériences écrites
    librement (sur cas réel seulement). Rien pour le registre : le tirage reste à la calculatrice.
18. **Contenu de Suites (lycée)** (« je valide ») : une ou plusieurs suites u, v, w, chacune
    **par formule** ou **par récurrence** ; **premier terme dans un champ de la définition**, départ
    u₀ ou u₁ au choix (répond à la question de `registre-reference` : pas de carte, ce champ en tient
    lieu). Donne : tableau des termes (n de a à b), nuage (n ; u(n)), **seuil** (premier n tel que
    u(n) < k), **somme** de u(a) à u(b). Limite conjecturée par l'élève en faisant défiler le
    tableau. Écartés : limite et sens de variation automatiques (ce serait l'exercice) ; escalier
    (toile d'araignée) sur cas réel seulement ; suites complexes et matricielles.
19. **Contenu de Probabilités (lycée)** (« je valide », 2026-12-02) : touches **n!** et **k parmi
    n**, résultat exact (pas d'arrangements). **Variable aléatoire par tableau** (valeurs,
    probabilités) → espérance, variance, écart-type ; prévient si la somme des probabilités ≠ 1.
    **Binomiale B(n ; p)** : P(X = k), P(X ≤ k), P(X ≥ k), P(a ≤ X ≤ b), tableau de la loi,
    diagramme en bâtons, **seuil** (plus petit k tel que P(X ≤ k) ≥ 0,95) ; pas d'espérance n·p
    automatique. **Loi géométrique** (TCOMP-298) : P(X = k), P(X ≤ k), même écran (ajout à la
    décision 11). **Exception à la décision 14** : probabilités des lois en **valeur approchée
    seule** (`P(X = 5) ≈ 0,1789`), l'exacte étant illisible ; n! et k parmi n restent exacts.
    Écartés : lois normale, exponentielle (via exp dans Calculs), uniforme ; arbres.
20. **Contenu de Résoudre (lycée)** (« je valide », 2026-12-02) : équations et inéquations à une
    inconnue (1er et 2nd degré, quotients, valeurs absolues, ln, exp), **systèmes 2 × 2**,
    **intervalle facultatif** (`cos(x) = 1/2 sur [0 ; 2π]`). Réponse **à la lycéenne** du registre
    (`S = {−1 ; 5/2}`, `S = ]e² ; +∞[`), sans l'habillage collège de la décision 4 ; exact et
    approché ensemble (décision 14) ; sans solution exacte trouvée → **valeurs approchées
    numériques** (`x ≈ 0,6823`), comme Fonctions (décision 15). Écartés : discriminant et étapes
    (décision 1), équations à paramètre, systèmes de 3 équations ou plus, équations
    différentielles.
21. **La saisie** (« oui. pour 1 : je veux les deux », 2026-12-02) : **les deux** — des
    **commandes en mots** dans la ligne de Calculs, comme à l'Atelier (`résoudre x² = 4`), ET les
    **cases propres à chaque application** (Résoudre : équation + intervalle ; Fonctions :
    `f(x) = …` ; Suites : formule + premier terme). Liste des commandes : décision 22.
    **Raccourcis** (`sqrt` → √, `pi` → π, `>=` → ≥), **complétion** des noms de fonctions, **refus
    qui expliquent** (« écris ln(x) avec des parenthèses »). **Modèles à trous** pour toute fonction
    à plusieurs nombres (`C(▢ ; ▢)`, ▢/▢, `∫ de ▢ à ▢`). **Reprendre un calcul** : ↑ ↓ à
    l'ordinateur ; toucher une ligne de l'historique propose exacte → réponse, approchée → réponse
    (décision 7) et « reprendre le calcul » (la remet dans la saisie). **Pas d'`Ans` implicite**
    (`+3` en début de ligne ≠ `Ans + 3`, sinon « − » et « + » se comporteraient autrement,
    décision 12) : on tape `Ans` ou on touche la ligne précédente.
22. **Commandes en mots de la ligne de Calculs** (2026-12-02). Proposé : une commande n'est
    acceptée que si l'application qui fait la même chose est présente — `résoudre` (Résoudre),
    `tabuler`, `évaluer` (Fonctions ou Suites), `intégrer` (Fonctions, lycée), `stats`,
    `ajustement` (Statistiques), `binomiale`, `géométrique` (Probabilités), `simuler` (Hasard),
    `aide` (toujours). **David ajoute** (« je veux ajouter ») : `factoriser`, `développer`,
    `simplifier`, `dériver`, `limite`, `domaine`, `réciproque`. Restent refusées : `variations`,
    `équivalent`, `taylor`, `normale`, `uniforme`, `exponentielle`, `exact`, `décimal` et les outils
    de l'Atelier (`latex`, `arbre`, `analyser`, `empreinte`, `exporter`, `mode`). **Graphies** :
    sans accents ET **conjuguées** acceptées (`derive`, « comme dans l'Atelier »), avec la même
    liste que l'Atelier : `CONJUGATIONS` de `src/lib/atelier/natural-input.ts` (saisie sans point ;
    `commands.ts` ne traite que les commandes à point, d'où une première vérification fausse le
    2026-12-02, corrigée par David). **Les sept commandes ajoutées : lycée seulement** (« je suis tes
    recos ») — `dériver`, `limite`, `domaine`, `réciproque` hors programme au collège (décision 10) ;
    `factoriser`, `développer`, `simplifier` sont ce qu'on y apprend (comme résoudre, décision 11) ;
    à ajouter au préréglage Collège si un modèle réel le demande (le prof ne règle pas commande
    par commande, décision 10).
23. **Unité des angles** (« a », 2026-12-02) : collège = degrés toujours, sans réglage. Lycée =
    **démarre toujours en radians**, l'élève bascule lui-même (étiquette DEG / RAD visible au-dessus
    de la saisie) ; **le prof ne règle rien** (décision 10 tenue). Écartée : l'unité imposée par le
    prof dans son modèle (recommandée, refusée par David). Puis confirmé (« je valide ») : touche °
    (`cos(60°)` en degrés quel que soit le réglage) ; pas de réglage du nombre de chiffres (7
    significatifs) ; notation scientifique automatique (≥ 10¹⁰, < 10⁻⁴), écrite `2,5 × 10⁻⁵` ; pas
    de mode examen ; virgule décimale, point-virgule séparateur.
24. **La ligne de Calculs = la saisie « Écriture mathématique » de l'Atelier** (« je veux le
    natural input comme dans l'atelier pour la ligne de calcul », 2026-12-02) : la logique de
    `src/lib/atelier/natural-input.ts` (champ `NaturalField.svelte`), reprise telle quelle — le
    premier mot décide (commande, définition ou calcul), sans point ; petits mots (de, à, sur…)
    seulement dans une commande ; modèles à trous ; graphies sans accent et conjuguées
    (`CONJUGATIONS`) ; propositions de complétion ; unités lues après « nombre + espace ». Bornée
    par les décisions 13 et 22 : commandes de la décision 22 seulement, pas de définitions
    (`f(x) = …`, `a = 5`) au collège.
25. **Aucune trace** (« oui », 2026-12-02) : rien n'est envoyé ni gardé sur le serveur ; le prof
    ne voit pas ce que l'élève a tapé. Historique et état restent **dans le navigateur de l'élève**
    (ce qui permet de rouvrir là où il l'a laissée, décision 9). Raisons : données d'élèves mineurs
    (RGPD), droit de tâtonner sans être observé, aucun besoin réel. Un besoin futur se rouvrira par
    la question d'accès des migrations.
26. **Le tracé : le moteur de l'Atelier, amélioré** (« je valide », 2026-12-02). Constat
    (`docs/systeme/grapheur.md`, `GraphSVG.svelte`) : tracé déjà fidèle (subdivision ≈ 1 px,
    pôles sans pont, spline sans crochet) ; les six outils de la décision 15 existent déjà
    (`analysis.ts`, `intersections.ts`, `image-reading.ts`). Manques retenus, à faire dans le
    moteur commun (profitent aussi à l'Atelier, décision 3) : (1) **zoom à deux doigts** et zoom
    sur un axe (aujourd'hui molette, boutons, un doigt pour déplacer) ; (2) touche **« Ajuster »**
    qui cadre la fenêtre sur la courbe (`fitViewport` de `geometry-core` existe, appelée nulle
    part) ; (3) **banc de courbes difficiles** (sin(1/x), ln près de 0, √x au bord, x·sin x sur
    une grande fenêtre, morceaux) tracées par notre moteur et par le simulateur NumWorks
    (`extern/numworks-epsilon`), images côte à côte ; chaque défaut devient un écart du registre.
    Écarté : un moteur de tracé propre à la calculatrice.
27. **Le clavier virtuel : un pavé fixe et un bloc propre à l'application** (« je valide »,
    2026-12-02, maquette C, rangée « Clavier virtuel » de la page des maquettes). **Pavé fixe**
    (4 rangées × 6) : chiffres, virgule, `( )`, `× ÷ + −`, `▢/▢`, `×10ⁿ`, `Ans`, ⌫, ↵, à la même
    place dans toutes les applications, au collège comme au lycée ; une seule touche y change, **la
    touche de l'application** (x en Calculs lycée et Fonctions, n en Suites, ⇥ dans les tableaux,
    « ÷ reste » en Calculs collège). **Au-dessus, 12 touches propres à l'application ouverte**
    (Calculs lycée : √, x², ▢^▢, |x|, π, e, sin, cos, tan, ln, eˣ, Outils ; collège : √, x², x³,
    ▢^▢, π, Outils, cos, sin, tan et leurs réciproques ; Statistiques : Ligne suivante, Case →,
    Effacer la ligne). **« Outils »** : une liste par familles (commandes, comparer, trigonométrie,
    puissances et racines, lettres), sans onglets ; toucher insère (modèle à trous pour une
    commande) et ramène le clavier. **Barre fine** au-dessus : ◀ ▶, ▢→ (case suivante), cacher le
    clavier, étiquette RAD / DEG au lycée seulement. Écartés : tout visible façon NumWorks (touches
    de 40 px, historique écrasé, pas de place pour les commandes) ; onglets façon Atelier (touches de
    36 px de large, chiffres qui disparaissent). Le contenu exact des blocs reste à ajuster avec les
    questions suivantes du n° 11.
28. **La touche qui calcule : ↵ partout** (« a », 2026-12-02), au collège comme au lycée, comme
    Entrée au clavier de l'ordinateur. Le signe « = » est une touche ordinaire : bloc de Résoudre
    et de Fonctions, « Outils › Comparer » en Calculs ; une commande prise dans « Outils » apporte
    son « = » (`résoudre ▢ = ▢`). Écartés : une grosse touche « = » qui calcule (deux touches « = »
    aux rôles différents, le piège de la décision 12) ; « = » au collège et ↵ au lycée (la touche
    changerait en 2de).
29. **Fonctions secondaires : dans « Outils » seulement** (« a », 2026-12-02), écrites en clair,
    ou tapées avec la complétion (`arcsin`, `<=` → ≤). Ni appui long, ni touche « 2nde » : aucun
    chemin caché, aucune touche qui change de sens selon un mode (même raison que la décision 12).
    Écartés : l'appui long en raccourci (invisible, déclenché par mégarde ; à retirer du clavier de
    l'Atelier si on le reprend pour la calculatrice) ; la touche « 2nde » des Casio, TI, NumWorks.
30. **Le clavier du champ réponse de la question ne change pas** (« a », 2026-12-02) : il reste
    celui de MathLive (onglets par défaut et ceux de la question). La copie d'un résultat
    (décision 7) évite déjà de retaper. Si l'écart entre les deux claviers gêne des élèves réels une
    fois la calculatrice en service, ce sera un chantier à part (même pavé fixe pour les réponses,
    toutes les questions en prod). Écarté : le pavé fixe seulement dans les questions qui ont la
    calculatrice (deux claviers de réponse selon la question).
31. **Ordinateur : le bloc de l'application toujours visible sous la saisie** (« ok pour b »,
    2026-12-02, maquette « Ordinateur (b) »). Les 12 touches du bloc (décision 27) restent sous la
    saisie, chacune avec en petit ce qu'on tape au clavier pour l'obtenir (`sqrt`, `^2`, `abs`,
    `pi`, `exp`) ; chiffres et opérations au clavier physique ; un bouton « Pavé » ouvre le clavier
    entier. La courbe garde 420 px (540 sans rien, 200 clavier entier ouvert). Écartés : le clavier
    entier fermé par défaut (fonctions introuvables sans l'ouvrir) ; rien de dessiné, raccourcis
    seulement (il faut connaître les noms).
32. **`f(x) = …` quand f existe déjà : demander, jamais remplacer en silence** (« c »,
    2026-12-02 ; question laissée par `registre-reference`). Exemple : f définie par
    `f(x) = x³ − 3x + 1`, l'élève tape `f(x) = 0` → « f est déjà définie : f(x) = x³ − 3x + 1.
    Remplacer f ou résoudre f(x) = 0 ? », deux boutons ; « Résoudre » seulement si l'application
    Résoudre est présente (décision 22), sinon « Remplacer f » et « Annuler ». Vaut pour toute
    ligne `f(x) = …` (`f(x) = x` peut aussi être une équation). Écartés : la redéfinition muette
    de l'Atelier (l'élève perd sa fonction et ses calculs suivants sont faux) ; redéfinir puis
    prévenir avec « Annuler ».

## Phase 0 (2026-12-02, À VALIDER par David)

Écrite d'après les décisions 1 à 32 et le découpage de l'étape C de `registre-reference` (son
journal, § « Étape C — découpage fin »). Lu dans le code : `object-memory.ts` (rangement prêté
`ObjectStore`, `plainStore`), `natural-input.ts`, `NaturalField.svelte`, `GraphSVG.svelte`,
`viewport.ts`, le type `QuestionTemplate` (`questions/types.ts`), la colonne `options` (jsonb)
de `question_templates`, les commandes du registre (`mathAST/cli/commands/`).

### Ce qui dépend du registre, ce qui n'en dépend pas

| Partie de la calculatrice                                                     | A besoin de                                                                   |
| ----------------------------------------------------------------------------- | ----------------------------------------------------------------------------- |
| Coquille, écrans, clavier, page publique, réglage dans un modèle, copie       | rien                                                                          |
| Calculs **sans noms** (`√34`, `3/4 + 1/6`, `cos(60°)`, `résoudre x² = 4`)     | rien : le registre répond déjà sans contexte (`execute(ligne, contexte)`, C1) |
| Hasard (tirages, simulations)                                                 | rien : le tirage reste à la calculatrice (décision 17)                        |
| Tracé amélioré (zoom à deux doigts, « Ajuster », banc NumWorks)               | rien : moteur commun du grapheur                                              |
| Division euclidienne, facteurs premiers (Calculs collège)                     | **deux commandes neuves au registre** (aucune n'existe ; sans mémoire)        |
| Variables et fonctions nommées dans Calculs, `f(x) = …` qui demande (déc. 32) | **C2** (lecture qui dit « ceci redéfinirait f ») et **C3**                    |
| Fonctions (courbe de f, image, « Sur la courbe »), Résoudre avec f            | **C3, C4** ; tableau de valeurs : **C8** (`.tabuler`)                         |
| Suites                                                                        | **C5** (et C8 pour le tableau des termes s'il passe par `.tabuler`)           |
| Statistiques, Probabilités                                                    | **C8**                                                                        |

La calculatrice ne calcule rien elle-même (D1) : sans la PR de `registre-reference` qui lui
manque, une partie attend, elle ne se contourne pas par un remplacement de texte maison (c'est ce
que l'étape C retire de l'Atelier).

### Découpage proposé (une PR = une session)

**Tout de suite (rien n'attend `registre-reference`)**

- **K1 — La coquille et Calculs sans noms.** Moteur commun aux deux préréglages ; page
  `/calculatrice` (masquée en prod, Q2) ; accueil à tuiles ; ligne de Calculs = saisie de
  l'Atelier (décision 24) bornée par les décisions 13 et 22 ; exact et approché (14) ; DEG / RAD
  (23) ; historique, ↑ ↓, « reprendre le calcul » (21) ; état dans le navigateur (25) ; mise en
  page ordinateur (31). Mémoire des objets : `new ObjectMemory()` avec son tableau, vide pour
  l'instant (les noms viennent en K7).
- **K2 — Le clavier virtuel et le téléphone.** Pavé fixe + bloc de l'application + « Outils » +
  barre fine (27 à 29) ; plein écran au téléphone, tablette verticale / horizontale (6, 8).
- **K3 — Dans un modèle de question.** Réglage du prof (préréglage + applications, décision 10)
  rangé dans `options.calculator` (colonne jsonb existante : **pas de migration**) ; bouton
  « Calculatrice » sous l'énoncé (Q3) ; barre repliée qui montre la dernière ligne ; copie
  exacte / approchée dans le champ réponse (7) ; panneau à droite et Ctrl + K à l'ordinateur (8).
- **K4 — Hasard (collège).** Décision 17.
- **K5 — Le tracé amélioré** (décision 26), dans le moteur commun : zoom à deux doigts et sur un
  axe, « Ajuster » (`fitViewport`), banc de courbes difficiles face au simulateur NumWorks, chaque
  défaut inscrit au registre des écarts. Profite aussi à l'Atelier.
- **K6 — Division euclidienne et facteurs premiers au registre**, puis leurs touches au collège
  (« ÷ reste », `Outils`). Deux commandes neuves, sans contexte ; prévenir `registre-reference`
  avant (fichiers voisins des siens).

**Après C4 de `registre-reference`**

- **K7 — Les noms au lycée** : `a = 5`, `f(x) = …`, `f(2)`, la question de la décision 32 ;
  commandes en mots avec des noms (`résoudre f(x) = 0`).
- **K8 — Fonctions** (collège allégée et lycée, « Sur la courbe », décision 15), sans le tableau
  de valeurs s'il attend C8.
- **K9 — Résoudre** (lycée, décision 20).

**Après C5** : **K10 — Suites** (décision 18). **Après C8** : **K11 — Statistiques** (16),
**K12 — Probabilités** (19), et le tableau de valeurs de Fonctions et Suites.

**Fin** : ouvrir la page en prod (Q2), doc système `docs/systeme/calculatrice.md`, versement du
journal.

### Comportements — nominal / limite / erreur

Les numéros suivent les PR. Les exemples sont ceux que les tests rejoueront.

**K1 — Coquille et Calculs**

- **K1-N1** `/calculatrice` → choix Collège / Lycée la première fois, puis l'accueil du préréglage
  retenu (changeable). Rouvrir la page → même préréglage, même application, même historique.
- **K1-N2** Collège : `3/4 + 1/6` ↵ → `11/12 ≈ 0,9166667` ; `2 + 3` → `5` seul ; `√34` →
  `√34 ≈ 5,830952` ; `−2²` → `−4` ; `cos(60)` → `1/2 = 0,5` (degrés, sans réglage).
- **K1-N3** Lycée : démarre en RAD ; `cos(π/3)` → `1/2 = 0,5` ; touche DEG puis `cos(60)` → même
  réponse ; `cos(60°)` → `1/2` quel que soit le réglage ; `ln(e²)` → `2`.
- **K1-N4** Notation scientifique : `0,00002 × 1,25` → `2,5 × 10⁻⁵` ; `2^40` → la valeur exacte
  et `≈ 1,099512 × 10¹²`.
- **K1-N5** `Ans + 1` reprend la dernière réponse ; `+3` en début de ligne → refus qui explique
  (« tape Ans + 3 ou touche la ligne du dessus ») ; ↑ remet la ligne précédente dans la saisie.
- **K1-N6** Lycée, commandes sans noms : `factoriser x² − 1`, `dériver x ln x`, `limite …` →
  réponse du registre, mot pour mot ; `derive x ln x` et `dérive` acceptés (`CONJUGATIONS`).
- **K1-L1** Une commande dont l'application n'est pas encore là (`résoudre`, `stats`…) → refus
  d'une phrase (« pas dans cette calculatrice ») ; au collège, `factoriser` → même refus.
- **K1-L2** Collège, `a = 5` ou `f(x) = 2x` → « pas de variables au collège ». Lycée, avant K7 →
  « pas encore » (provisoire).
- **K1-L3** Historique borné (100 lignes, la plus ancienne s'en va) ; bouton « Tout effacer ».
- **K1-L4** `localStorage` refusé ou plein (navigation privée) → la calculatrice marche, ne
  rouvre pas l'état, sans message d'erreur. Ce qui est relu est vérifié par Zod (données non
  fiables).
- **K1-E1** `1/0`, `√(−1)`, `ln(0)` → le refus du registre, mot pour mot ; `log(100)`,
  `variations …`, `latex …` → refus qui nomme ce qui existe.
- **K1-E2** Rien ne part vers le serveur : aucun appel réseau pendant un calcul (test).

**K2 — Clavier et téléphone**

- **K2-N1** Téléphone : plein écran, pavé fixe 4 × 6, 12 touches de l'application, « Outils »
  liste par familles ; toucher une commande insère son modèle à trous (`résoudre ▢ = ▢`) et rend
  le clavier.
- **K2-N2** Le clavier de MathLive ne s'ouvre jamais sur la ligne de la calculatrice.
- **K2-N3** Ordinateur : bloc de 12 touches sous la saisie avec le raccourci en petit (`sqrt`) ;
  « Pavé » ouvre le clavier entier ; la saisie au clavier physique reste la première.
- **K2-L1** Petit téléphone (largeur 360 px) : toutes les touches restent ≥ 44 px de haut,
  historique visible au-dessus (au moins trois lignes).
- **K2-L2** Rotation de la tablette : passage plein écran ↔ deux colonnes sans perte de saisie.
- **K2-E1** Aucun appui long, aucune touche « 2nde » (29) : test que le bloc n'en a pas.

**K3 — Dans un modèle de question**

- **K3-N1** Éditeur de modèle : case « Calculatrice » ; cochée → préréglage (Collège / Lycée,
  proposé d'après les niveaux du modèle) et applications à cocher, toutes cochées au départ.
- **K3-N2** Élève : bouton « Calculatrice » sous l'énoncé ; une application → elle s'ouvre
  dedans ; plusieurs → accueil avec celles-là seulement.
- **K3-N3** Téléphone : « ▾ Question » réduit en barre qui montre la dernière ligne ; toucher la
  barre la remonte dans l'état laissé. Toucher la valeur → « exacte » / « approchée » → elle va
  dans le champ réponse où est le curseur.
- **K3-N4** Ordinateur : panneau fixe à droite, jamais par-dessus ; Ctrl + K ouvre et ferme ;
  chaque ligne de l'historique copiable dans la réponse.
- **K3-N5** L'aperçu du prof (éditeur, `/dev/modeles`) montre le bouton, pour essayer.
- **K3-L1** Aucun champ réponse (QCM, carte de cours) → la copie ne se propose pas, la
  calculatrice reste.
- **K3-L2** Le réglage ne cite que des applications existantes ; une application retirée plus
  tard est ignorée sans casser la question.
- **K3-L3** Un modèle sans réglage → aucun bouton (toutes les questions en prod aujourd'hui).
- **K3-E1** `options.calculator` validé par Zod à l'enregistrement (préréglage parmi deux
  valeurs, applications parmi la liste, tableau borné) ; une valeur fausse en base → pas de
  calculatrice, la question s'affiche.
- **K3-E2** La correction et le verso ne montrent pas la calculatrice.

**K4 — Hasard**

- **K4-N1** Entier entre 1 et 6 (raccourci dé), pile ou face ; simuler 1 000 lancers de dé →
  tableau effectifs / fréquences, total 1 000 ; graphique de la fréquence d'une issue au fil des
  lancers.
- **K4-N2** Urne 3 rouges, 2 bleues, 100 tirages → issues « rouge », « bleue ».
- **K4-L1** n = 10 000 : réponse sans gel (< 1 s sur le téléphone de test) ; n > 100 000 → refus
  qui dit la borne.
- **K4-E1** a > b, n nul ou non entier, urne vide → refus d'une phrase. Aucune probabilité
  théorique affichée.

**K5 — Tracé**

- **K5-N1** Deux doigts écartent → zoom centré entre les doigts ; geste sur un axe → zoom sur cet
  axe seul. « Ajuster » cadre `x² − 40` sans qu'il faille chercher.
- **K5-N2** Banc : `sin(1/x)`, `ln x` près de 0, `√x` au bord, `x sin x` sur [−100 ; 100], une
  fonction par morceaux ; images de notre tracé et du simulateur NumWorks côte à côte, sur une
  page à regarder ; chaque défaut vu → un écart du registre (pas de correctif dans K5 sans cas
  réel).
- **K5-L1** L'Atelier garde ses gestes (molette, boutons, un doigt pour déplacer) : sa suite
  reste verte.

**K6 — Division euclidienne, facteurs premiers**

- **K6-N1** `17 ÷ reste 5` (touche « ÷ reste ») → `17 = 5 × 3 + 2`, quotient 3, reste 2 ;
  `360` dans « facteurs premiers » → `2³ × 3² × 5`.
- **K6-E1** Diviseur nul, nombre non entier ou négatif → refus d'une phrase ; nombre trop grand
  (> 10¹²) → refus qui dit la borne.

**K7 à K12** : chacun aura sa phase 0 courte au moment venu (les décisions 15 à 20 et 32 en
donnent déjà l'essentiel) ; elle reprendra la sonde de la PR de `registre-reference` dont il
dépend.

### Tests, revue, vérification

- Tests d'abord : unités pour la conduite (préréglage → commandes acceptées, habillage exact /
  approché, état relu par Zod), composants pour les claviers, Playwright téléphone et ordinateur
  pour l'ouverture, la barre repliée et la copie.
- Revue : `code-reviewer` (Sonnet) pour K1, K2, K4, K5 ; **K3 avec `security-auditor`** (élèves,
  stockage dans le navigateur, entrée du prof en base) ; K6 en Opus (mathAST).
- Rendu vu par la session : `pnpm voir` (iPhone) et Claude dans Chrome par `pnpm lien`.

### Questions à David

- **Q1 — Commencer maintenant ?** (a) Commencer tout de suite K1 à K6, qui n'attendent rien
  (reco : six PR utiles sans toucher au travail de `registre-reference`, qui avance en
  parallèle) ; (b) attendre la fin de l'étape D.
- **Q2 — Visible en prod pendant la construction ?** Exemple : après K1, un élève qui tape
  `/calculatrice` verrait une calculatrice sans courbes. (a) Page masquée en prod (pas de lien,
  pas dans Google) et case du prof masquée, jusqu'à ce que vous l'ouvriez après l'avoir essayée
  (reco) ; (b) ouverte dès K1.
- **Q3 — Où le bouton « Calculatrice » apparaît.** (a) Partout où l'élève voit l'énoncé pour
  répondre — séries, évaluations, cartes flash, panier — et dans l'aperçu du prof (reco : c'est
  le modèle qui décide, décision 5) ; (b) seulement dans les séries avec un champ réponse.
- **Q4 — Une mémoire ou plusieurs ?** Exemple : l'élève tape `f(x) = x² − 3` dans la question 3,
  passe à la question 4 qui a aussi la calculatrice Lycée : f est-elle encore là ? (a) Oui :
  une calculatrice par préréglage dans le navigateur, la même pour toutes les questions et la page
  publique, comme une vraie calculatrice qu'on garde dans son sac (reco : décision 9, « elle
  rouvre là où l'élève l'a laissée ») ; (b) non : une calculatrice neuve à chaque question.

### Réponses de David (2026-12-02)

- **Q3** : « c'est l'auteur du modèle qui décide si on peut utiliser la calculatrice » → le bouton
  suit le modèle partout où il apparaît (cartes flash comprises), sans autre condition ; la copie
  ne se propose que s'il y a un champ réponse (K3-L1).
- **Q4** : « revenir sur /calculatrice ce n'est pas la même chose que changer de question » → la
  page publique a SA calculatrice, à part de celle des questions.
  **Q4 bis** (« ok pour tes nouvelles recommandations ») : chaque question a sa calculatrice
  neuve ; rien ne passe d'une question à la suivante (un `f` laissé fausserait la suivante).
  L'état d'une question reste le temps qu'on y est (la barre repliée la rouvre telle quelle).
- **Q1** et **Q2** (« oui aux deux ») : K1 à K6 commencent tout de suite ; page `/calculatrice`
  et case du prof masquées en prod jusqu'à ce que David les ouvre après essai.

### Sonde du registre pour K1 (2026-12-02, `executeTyped` sans contexte, test jetable supprimé)

`3/4 + 1/6` → `11/12`, décimal `0,9167` (≈) · `2 + 3` → `5` (=) · `√34` → `√34`, `5,8310` ·
`−2^2` → `−4` · `cos(60)` → `cos(60)`, `−0,9524` (radians) · `cos(60°)` → `1/2` · `ln(e^2)` →
`2` · `2^40` → `1099511627776` · `1/0` → refus « Division par zéro » · `√(−1)` → `√−1` répondu,
sans refus · `ln(0)` → `ln(0)` répondu, sans refus · `log(100)` → `2` (le log décimal existe au
registre) · `.factor`, `.solve`, `.diff` : réponses attendues.

Trois écarts avec les décisions :

- **Q5 — Chiffres de la valeur approchée.** Le registre arrondit à 4 décimales pour tous
  (`5,8310`, règle Q3 de `registre-reference`) ; la décision 14 montre `√34 ≈ 5,830952` et la 23
  dit 7 chiffres significatifs. La calculatrice ne peut pas refaire le calcul elle-même (D1).
- **Q6 — Les degrés.** Le registre lit `cos(60)` en radians, toujours ; seul `cos(60°)` est en
  degrés. L'Atelier fait pareil (son réglage « Angles » ne touche que les mesures de figure). Le
  contexte de calcul ne porte pas d'unité d'angle. Or la calculatrice du collège est en degrés
  (décisions 13, 23) et celle du lycée a DEG / RAD.
- **Vus** : `√(−1)` et `ln(0)` répondus tels quels au lieu d'être refusés (« pas de valeur
  réelle ») → écart à inscrire au registre des écarts, la calculatrice montre la réponse du
  registre. `log(100)` : la calculatrice le refuse elle-même (décision 13), sans toucher au
  registre.

### Réponses de David à Q5 et Q6 (2026-12-02)

- **Q5** : « le registre calcule toujours la valeur approchée avec le plus de décimales possible,
  c'est l'outil qui s'adapte aussi ».
- **Q6** : « je suis ta reco » → (a), le contexte de calcul porte l'unité d'angle ; l'Atelier ne
  change pas.
- Transmis à `registre-reference` (dixième message, 2026-12-02).

### K0 — le registre pour la calculatrice (phase 0, 2026-12-02)

Une PR avant K1, branche `feat/calculatrice-k0`, **additive** pour ne pas croiser la C2 de
`registre-reference` : rien ne change pour l'Atelier, `pnpm math` ni le corpus. Retirer l'arrondi
à 4 décimales du registre (l'Atelier arrondit alors lui-même) revient à `registre-reference`,
quand elle le jugera bon.

- **K0-N1** Le registre rend, à côté de `decimal`, la valeur approchée à pleine précision (15
  chiffres significatifs, calculés sur la fraction exacte quand il y en a une) et si elle est
  exacte : `√34` → `5,83095189484530` (≈) ; `1/4` → `0,25` (=) ; `1/3` → `0,333333333333333`
  (≈) ; `2^40` → `1099511627776` (=) ; `0,3^1000` → mantisse de 15 chiffres × 10⁻⁵²³.
- **K0-N2** Contexte en degrés : `cos(60)` → `1/2` ; `sin(30) + 1` → `3/2` ; `tan(45)` → `1` ;
  `cos(1)` → `≈ 0,999847695156391` ; `cos(60°)` inchangé.
- **K0-N3** Réciproques en degrés : `arccos(1/2)` → `60`, `arctan(1)` → `45` (Q7).
- **K0-L1** Sans unité donnée : radians, comme aujourd'hui (corpus et suites de l'Atelier verts).
- **K0-L2** En radians, `cos(60°)` reste en degrés (décision 23).
- **K0-L3** Les commandes (`résoudre cos(x) = 1/2`) ne lisent pas encore l'unité : K0 ne touche
  que les lignes de calcul. Les commandes en degrés viendront avec Résoudre (K9).
- **K0-E1** Les refus du registre, inchangés (`tan(90)` en degrés → refus comme `tan(π/2)`).
- Revue : `code-reviewer` en Opus (mathAST).

**Réponse de `registre-reference` (2026-12-02)** : K0 additive ne gêne pas C2. C2 (pas encore
mergée) ajoute à `CalculationContext` un champ OBLIGATOIRE `names` (tous les noms pris et leur
genre) : mettre `angleUnit?` en fin d'interface, ajouter `names` aux contextes faits à la main
dans les tests après son merge. Dans `web-repl-engine.ts`, C2 touche `withContext` (champ privé
`this.context`) et un bloc juste avant « Les suites : u(n+1) = … » ; pas `decimalFields` ni
`approximation.ts`. Pour la décision 32 (K7) : `readDefinitionLine(ligne, noms)` rend
`definition = { name, parameter?, body }` sans ranger ; `planDefinition(mémoire, définition,
'text')` rend `existing` (l'objet qui serait remplacé) et `replacementNote` ; `storeDefinition`
range — « Remplacer f ? » se pose entre les deux. Règle de David côté C2 : la forme du membre de
gauche décide ; `f(x,y) = …` refusé. Elle reprendra plus tard le retrait de l'arrondi (corpus
compris) ; elle n'inscrit pas les écarts √(−1) et ln(0) sans demande de David.

**Q7 — tranchée (« a », 2026-12-02)**, après une première réponse « en radians » de David
(« quand on utilise arccos, c'est qu'on sait manipuler les radians ») et l'objection : en 3e et en
2de on calcule un angle de triangle en degrés avec arccos (`Â = arccos(0,6) ≈ 53,13°`), avant les
radians (1re spé). Donc les réciproques suivent l'étiquette DEG / RAD : collège toujours en
degrés (`arccos(0,6)` → `≈ 53,13010`) ; lycée en radians au départ (`≈ 0,9272952`), en degrés
après la bascule. La réponse est un nombre, sans `°`.

**Écarts inscrits** (« inscris les écarts ») : **V168** (`√(−1)` recopiée) et **V169** (`ln(0)`,
`ln(−2)` recopiés), au registre comme dans l'Atelier (vérifié par `runInput`).

### K0 — écriture et revue (2026-12-02)

- Commit `972eaa99aa` (agent mathast-expert) : champ `fullDecimal` / `fullDecimalExact` (15
  chiffres significatifs), `angleUnit?` en fin de `CalculationContext`, réécriture en degrés dans
  `mathAST/cli/core/angle-unit.ts`, 31 tests (`calculatrice-k0.test.ts`). Suites `cli` (2 227) et
  `atelier` (8 086) vertes, corpus inchangé.
- Revue `code-reviewer` Opus : aucune régression sans `angleUnit` ; à corriger (renvoyé à
  l'agent) : chiffres faux de `fullDecimal` quand un flottant passe par une puissance (`e^100`,
  `π^30`, `1.0000001^1000000` faux dès le 10ᵉ chiffre) → règle : aucun chiffre faux, moins de
  chiffres plutôt ; imbrications en degrés (`cos(arccos(1/2))` refusé, `arccos(cos(60))` → `60
rad`) ; `cot`, `sec` en degrés ; un commentaire.
- **Pour K7** (pas K0) : en degrés, une fonction de l'utilisateur garde les radians
  (`f(x) = cos(x)`, `f(60)` → `−0,9524`) ; une calculatrice en DEG donnerait `0,5` — à trancher
  dans la phase 0 de K7.
- **Q8 posée à David** : en degrés, `arccos(0,6)` a pour réponse exacte `180 arccos(3/5) / π` ;
  (a) n'afficher que `≈ 53,13010` quand l'exacte garde une réciproque en degrés (reco) ; (b) les
  deux.

### K1 — écriture (2026-12-02, branche `feat/calculatrice-k1`)

- **Logique** (`src/lib/calculator/`, identifiants anglais) : `presets.ts` (applications, commandes
  acceptées par préréglage, décisions 11 et 22) ; `significant.ts` (7 chiffres significatifs lus
  sur `fullDecimal`, chaîne de chiffres, sans flottant ; zéros gardés pour un arrondi `53,13010`,
  ôtés pour une valeur exacte `0,5`) ; `calculs.ts` (la ligne : refus d'une opération en tête,
  `Ans` remplacé par la dernière réponse entre parenthèses, définitions refusées, commandes
  acceptées / « pas dans cette calculatrice » / refus qui nomme ce qui existe, `log` refusé,
  ln / exp / e / |x| / racine n-ième refusés au collège, puis `executeTyped` avec
  `names: new Map()`, `fullPrecision: true`, `angleUnit`) ; `storage.ts` (un état par préréglage :
  application ouverte, 100 lignes, `Ans` ; Zod ligne par ligne, `isSafeLatex`, stockage refusé =
  silence). 57 tests (`__tests__/`), dont K1-E2 (`fetch` jamais appelé).
- **Habillage** (décision 14) : exacte `=`/`≈` approchée ; un décimal déjà écrit seul (`5`), sauf
  hors des bornes de la notation scientifique (`1099511627776 ≈ 1,099512 × 10¹²`) ; un décimal
  exact sous 10⁻⁴ en notation scientifique seule (`2,5 × 10⁻⁵`). **Q8 étendue aux fonctions
  directes** : en degrés, toute réponse exacte qui garde un cos / sin / tan (`cos(37)` →
  `cos(37π/180)`) n'est montrée qu'en approchée, comme les réciproques — même raison (l'exacte
  est écrite en radians). `Ans` prend alors la pleine précision (l'exacte serait relue en degrés
  une seconde fois).
- **Commandes** : `Ans` ne change pas après une commande (il ne suit que les calculs).
- **Écran** (`src/lib/components/calculator/`) : `Calculator.svelte` (choix Collège / Lycée la
  première fois, bascule en haut à droite, accueil à tuiles, les applications pas encore là
  marquées « Bientôt » et inactives) ; `CalculsApp.svelte` (historique, `NaturalField` de
  l'Atelier avec les seules commandes acceptées en complétion, RAD / DEG au lycée, « Tout
  effacer », toucher une ligne la remet dans la saisie). Test du composant (choix, réouverture,
  ligne, « Tout effacer »).
- **Vu à l'écran** (Playwright, Chromium 1280 px et WebKit iPhone 13, serveur du worktree) :
  choix, accueil, neuf lignes (calcul, √, Ans, `+3` refusé, factoriser, log refusé, `a = 5`
  refusé, 2^40, aide), réouverture identique après rechargement. Au téléphone s'ouvre encore le
  clavier de l'Atelier (onglets Calcul / Commandes, touche `log` qui sera refusée) : K2 le
  remplace. `Ans` s'écrit en italique comme un produit A·n·s (touche `Ans` en K2).

- **Revue `code-reviewer` (Sonnet)** : 7 constats, aucun bloquant. Corrigés : `Ans` garde la
  pleine précision dès que l'exacte a une fonction trigonométrique, EN RADIANS AUSSI (`sin(1)` en
  RAD puis bascule en DEG relisait sin(1°)) ; défilement de l'historique bloqué à 100 lignes ;
  majuscules des refus (« Ln n'est pas… »). Laissés : `√(−1)` répondu sans refus (le registre
  répond, D1, écart V168) ; lettres et unités au collège (Q10 ; `5 km + 300 m` y donne
  `5 k m + 300 m`) ; un refus vide le champ (Q11) ; `\unit{…}` et `\placeholder{}` hors de la
  liste blanche `isSafeLatex` : une ligne avec unité tomberait du stockage (pas atteint en K1, à
  voir quand les unités viendront) ; « Quelle calculatrice ? » clignote au rechargement avant la
  lecture du stockage (détail).

**Questions à David (K1)**

- **Q9 — L'adresse `/calculatrice` est prise.** Une page `(protected)/calculatrice` existe, en
  prod : le simulateur NumWorks dans un cadre, pour les élèves et profs connectés ; aucun lien du
  site n'y mène. Exemple : un élève qui a gardé `chiph.re/calculatrice` en favori y trouve la
  NumWorks aujourd'hui. (a) À l'ouverture de la nôtre en prod, elle prend `/calculatrice` et la
  page NumWorks part (le simulateur Upsilon reste sur `/upsilon`) — reco ; d'ici là, adresse
  provisoire `/nouvelle-calculatrice`, masquée en prod ; (b) garder les deux, la nôtre sous un
  autre nom définitif.
- **Q10 — Des lettres dans un calcul au collège.** `3x + 2x` → le registre répond `5x`. La
  décision 13 retire les variables au collège, et réduire est ce qu'on y apprend (comme
  `factoriser`, refusé). (a) Refuser toute lettre au collège (« la calculatrice du collège
  calcule avec des nombres ») — reco ; (b) laisser le registre répondre. K1 fait (b) pour
  l'instant, sans décision.
- **Écart vu** : en degrés, `tan(90)` est répondu `tan(π/2)` au lieu d'être refusé (K0-E1
  l'attendait refusé), comme `√(−1)` (V168). L'inscrire au registre des écarts ?
- **Q11 — Un refus vide la saisie.** `+3` refusé : la ligne part dans l'historique avec son
  refus et le champ se vide ; l'élève la reprend en touchant la ligne ou par ↑. (a) Garder la
  saisie dans le champ après un refus, le refus affiché dessous — reco, on corrige sans retaper ;
  (b) comme aujourd'hui.

### Q10 tranchée, décisions 13 et 22 révisées (David, 2026-12-02)

Question de David : « pourquoi refuser les variables et les fonctions au collège ? Les fonctions
font partie du programme de 3e. Le calcul littéral est commencé dès la 5e. » La décision 13 n'en
donnait aucune raison écrite, et la reco (a) de Q10 (« la calculatrice ferait l'exercice ») était
l'argument contre la triche que la décision 10 écarte. Réponse : « oui on ouvre aussi au collège ».

- **Q10 → (b)** : les lettres d'un calcul passent au collège, le registre répond (`3x + 2x` → `5x`).
- **Décision 13 révisée** : variables et fonctions nommées dans les **deux** préréglages, faites en
  K7 pour les deux (la Fonctions du collège, décision 11, en a besoin). D'ici K7, au collège comme
  au lycée, `a = 5` → « pas encore » (et non plus « pas de variables au collège »).
- **Décision 22 révisée** : `factoriser`, `développer`, `simplifier` aussi au collège. `dériver`,
  `limite`, `domaine`, `réciproque` restent au lycée (hors programme au collège : allègement,
  décision 10).
- **À coder** (petite PR, avant ou avec K2) : `presets.ts` (commandes du collège), `calculs.ts`
  (message des définitions), leurs tests (K1-L1, K1-L2, aide), `docs/systeme/calculatrice.md`.

### Q8 étendue, Q9, Q11, écart tan(90) — tranchés (David, 2026-12-02 : « je te suis pour les questions restantes »)

- **Q8 étendue confirmée** : en degrés, une exacte qui garde cos / sin / tan (directs ou
  réciproques) n'est montrée qu'en approchée (`cos(37)` → `≈ 0,7986355`). Déjà codé (K1).
- **Q9 → (a)** : à l'ouverture en prod, notre calculatrice prend `/calculatrice` et la page
  NumWorks `(protected)/calculatrice` part (Upsilon reste sur `/upsilon`). D'ici là,
  `/nouvelle-calculatrice`, 404 en prod. À faire dans la PR d'ouverture (fin du chantier) :
  déplacer la route, retirer la page NumWorks, mettre à jour `sitemap-pages.ts`.
- **Q11 → (a)** : après un refus, la saisie reste dans le champ, le refus affiché (dans
  l'historique, comme aujourd'hui). À coder dans la petite PR de § « Q10 tranchée » : `onsubmit`
  rend `false` sur un refus (`NaturalField` garde alors la ligne).
- **Écart inscrit** : **V175** (`tan(90)` en degrés répondu `tan(π/2)` au lieu d'être refusé).

### Q10 et Q11 — écriture (2026-12-02, branche `feat/calculatrice-commandes-college`)

- `PRESET_COMMANDS` remplace `LYCEE_COMMANDS` : factoriser / développer / simplifier aux deux
  préréglages, l'analyse au lycée. Aide des deux préréglages avec ses commandes. Définitions :
  « pas encore » partout. Refus d'une commande : nomme toujours les commandes présentes.
- Q11 : `onsubmit` rend `false` sur un refus (l'aide et une réponse vident le champ).
- **Revue `code-reviewer` (Sonnet)** : constat important corrigé — les refus d'écriture du
  collège (ln, exp, e, |x|, racine n-ième, log) ne s'appliquaient pas derrière une commande
  (`simplifier ln(x)` répondait) ; ils s'appliquent maintenant à toute ligne. Laissés : après un
  refus, le premier ↑ rend la ligne déjà affichée, et Entrée répétée sur une ligne refusée remplit
  l'historique de refus (à voir en K2 avec le clavier). `3e + 2e` reste refusé au collège (`e` =
  Euler).
- Vu à l'écran (Playwright, WebKit iPhone 13) : factoriser, `3x+2x` → `5x`, `a=5` « pas encore »,
  `+3` refusé et resté dans le champ ; aucune erreur de console.

### K2 — écriture (2026-12-02, branche `feat/calculatrice-k2`)

- **Logique** : `keyboard.ts` (pavé fixe, bloc par préréglage, « Outils » par familles,
  `isRepeatedRefusal`, `CALCULATOR_SHORTCUTS`), 14 tests. **Écran** : `CalculatorKeyboard.svelte`
  (modes `full` et `block`), branché dans `CalculsApp.svelte` ; `NaturalField` gagne
  `mathliveKeyboard`, `extraShortcuts` et `press(action)` (l'Atelier ne change pas : défauts
  identiques). 8 tests de composant (`clavier.svelte.test.ts`), dont « chaque raccourci affiché
  donne la touche » et la rotation simulée (`matchMedia` factice).
- **Choix faits sans question** (dans le cadre des décisions) : la touche de l'application est `x`
  aux deux préréglages, « ÷ reste » au collège viendra avec K6 (la commande n'existe pas) ; au
  doigt, RAD / DEG et « Tout effacer » vont dans la barre fine (place libre de la maquette C), à
  la souris ils restent au-dessus de la saisie ; raccourci de |x| = `abs`, ajouté au seul champ de
  la calculatrice (MathLive ne l'a pas ; `|` tapé sous Playwright cassait le champ) ; eˣ insère
  `e^{▢}`, raccourci affiché `e^` (et non `exp`, retiré en tête de ligne par l'Atelier) ; sur la
  page publique, « deux colonnes » = saisie et historique à gauche, clavier à droite.
- **Corrigés de la revue de Q11** : ↑ après un refus rend la ligne d'avant ; Entrée répétée sur
  une ligne refusée ne remplit plus l'historique.
- **Vu à l'écran** (Playwright Chromium tactile ; WebKit ne démarre plus sur macOS 27.2) :
  360 × 740 collège, toutes les touches ≥ 44 px, historique 173 px (deux à trois calculs) ;
  iPhone 390 × 844 ; tablette 820 × 1180 puis tournée en 1180 × 820 → deux colonnes, saisie
  `7 +` gardée ; « Outils » puis « dériver » → modèle à trous, clavier rendu ; ordinateur 1280 px :
  12 touches avec raccourcis, « Pavé » ; clavier de MathLive jamais visible ; aucune erreur de
  console. Le vrai iPhone reste à essayer par `pnpm lien` (clavier du système, zone de sécurité).
- **Revue `code-reviewer` (Sonnet)** : aucun bloquant, aucune régression de l'Atelier. Corrigés :
  une commande d'« Outils » touchée sur une ligne déjà tapée s'insérait au bout (`2+3résoudre ▢`)
  → elle ouvre la ligne, la saisie va dans sa première case (`factoriser x²−1`), une commande
  déjà en tête est remplacée ; deux colonnes seulement si l'écran a 600 px de haut (pas un
  téléphone couché) et le clavier est ouvert ; × et ÷ sortent d'un dénominateur simple
  (`1/4 × 3`) ; `role="group"` des blocs. Laissés : `*` au clavier physique ne sort pas du
  dénominateur (Atelier aussi, défaut antérieur) ; téléphone à l'horizontale (clavier plus haut
  que l'écran), cas non décidé.
- Test instable sous charge, sans lien : `liste-dans-calcul.svelte.test.ts` (Atelier), vert seul
  trois fois sur trois.

### K3 — écriture (2026-12-02, branche `feat/calculatrice-k3`)

- **Réglage** : `options.calculator = { preset, apps }` (jsonb existant, pas de migration).
  `calculator/question.ts` : `calculatorOptionSchema` strict à l'écriture (branché dans
  `optionsSchema` et la version stricte des modèles : préréglage parmi deux, applications du
  préréglage, sans doublon, au moins une), `readCalculatorOption` indulgente à la lecture
  (application inconnue ou retirée ignorée, valeur fausse → pas de calculatrice), préréglage
  proposé (Lycée si tous les niveaux sont au lycée, Collège sinon), `copyChoices`.
- **Éditeur** : `CalculatorOptionEditor.svelte` sous « Question de cours ». Les applications pas
  encore construites se cochent, marquées « (bientôt) » : l'élève les verra quand elles
  arriveront ; d'ici là il ne voit que les construites (Calculs), avertissement si aucune.
- **Élève** : `QuestionCalculator.svelte` (bouton, Ctrl + K, champ réponse visé, insertion) et
  `QuestionCalculatorPanel.svelte` (chargé à la première ouverture, rendu par portail dans
  `body` : la carte retournable est transformée). ≥ 1024 px : panneau de 24 rem à droite, la page
  se décale (`body.calculatrice-panneau`), chaque ligne de l'historique se copie (survol ; la
  dernière toujours). Sinon : plein écran, « ▾ Question » (ou glisser vers le bas, ou Échap)
  → barre repliée (dernière saisie à gauche, dernière valeur à droite) ; toucher la valeur →
  « Valeur exacte » / « Valeur approchée » (ou « Écriture décimale » si `=`), une seule → copiée
  tout de suite. Une calculatrice neuve par question, rien dans le navigateur (Q4 bis).
- **Où** (opt-in `showCalculator`, Q3) : Flash-cards, Saisie (cartes de cours comprises),
  révision, évaluation (`TestInteractive`), aperçus du prof (onglets Flash-card et Contrôle
  blanc, aperçu de l'éditeur). Pas dans les vignettes du catalogue, « En classe », combats.
  Carte de cours dans `QuestionCard` : pas de bouton (son verso est dans la même carte).
- **Copie** : dans le dernier champ réponse touché de la carte, sinon le premier ; case à trous
  pas sélectionnée → la première case vide. `insert` de MathLive, puis un `input` de plus.
- **Ctrl + K** : la dernière calculatrice montée dont le bouton se voit (l'aperçu garde ses
  onglets cachés montés).
- **Boutons flottants** (signaler un bug, compagnon) masqués tant qu'elle est ouverte
  (`data-sous-calculatrice`) ; « Signaler » du serveur de dev remonté au-dessus de la barre.
- **Tests** : `question.test.ts` (22), `question-calculatrice.svelte.test.ts` (7 : K3-L3, E1,
  E2, forme sans calculatrice, ordinateur avec copie et Ctrl + K, K3-L1 carte de cours,
  téléphone avec barre et copie), `reglage-calculatrice.svelte.test.ts` (2).
- **Vu à l'écran** (Playwright Chromium, brouillon LOCAL créé par l'API, `options.calculator`
  bien rangé) : ordinateur 1280 px, panneau à droite, page décalée de 384 px, `√34` puis
  « approchée » → `5,830952` dans la case, Ctrl + K ferme ; iPhone 13 : Calculs ouverte
  directement (Fonctions pas prête), barre repliée, choix exacte / approchée, copie dans la
  case ; éditeur : réglage relu. Aucune erreur de console.

- **Revues** : `security-auditor` (Opus) sans finding bloquant ; il a vu que l'évaluation notée
  ne reçoit que la question publique (`toPublicQuestion`, liste blanche) → le réglage y passe
  maintenant, relu par `readCalculatorOption` (identifiants de la liste fixe seuls), et
  `toDisplayInstance` le rend aux `options`. `code-reviewer` (Sonnet), sans bloquant ; corrigés :
  panneau orphelin d'un onglet caché de l'aperçu (il se cache avec son bouton, `ResizeObserver`)
  et classes de `body` comptées ; panneau reclé quand le réglage change ; copie retirée après
  « Valider » (case verrouillée) ; seul un champ réponse est mémorisé ; `input` manuel retiré
  (MathLive émet le sien, « Valider » s'active : testé) ; `aria-modal` retiré (pas de piège à
  focus) ; le curseur revient dans la saisie à la réouverture.
- Suite client des cartes et séries : 6 échecs sous charge (revues en parallèle), verts seuls
  (59 / 59), sans lien avec K3.
- Brouillons LOCAUX « Sonde calculatrice K3 » laissés dans la base de dev (sondes Playwright).

### Après C5 de `registre-reference` (#3613, 2026-12-02)

Message de la session `registre-reference` : avec contexte, `u(n+1) = …` est rendu comme une
définition (`recurrence`), `u(0) = 3` comme `firstTerm`. Sonde jetable (`runCalculsLine`,
lycée, radians), sur `main` après #3613 :

- `u(n+1)=2u(n)+1`, `u_{n+1}=2u_n` → refusés, mais le **message est l'écho de la définition**
  (`u(n+1) = 2u(n)+1`) : `calculs.ts` montre `result.output` quand `result.definition` est là.
  À corriger : la phrase « Les variables et les fonctions ne sont pas encore… » (suites comprises).
- `u(0)=3` → **répond « faux »** (lu comme une comparaison) au lieu d'un refus. À trancher avec
  la correction ci-dessus (petite PR avant K4/K5, ou avec K7 / K10).

**Recommandations suivies** (David, 2026-12-02 : « je te suis ») :

1. Petite PR tout de suite : une seule phrase pour toute définition, « Les variables, les
   fonctions et les suites ne sont pas encore dans cette calculatrice. », aussi quand le
   registre reconnaît la définition (plus jamais l'écho de la ligne).
2. `u(0) = 3`, `f(2) = 5` (lettre seule + parenthèse + `=`) refusés avec la même phrase ; « vrai
   / faux » reste pour les comparaisons de nombres (`2 + 3 = 5`, `cos(0) = 1`).
3. Ensuite K4 (Hasard) avant K5 (tracé).
4. **Téléphone à l'horizontale** : clavier replié au départ (saisie et historique seuls) ;
   « Clavier » l'ouvre par-dessus l'historique, la saisie reste visible. À faire dans une PR
   à venir (avec K4 ou à part).

Revue (`code-reviewer`, Sonnet) : corrigé `e(1) = e` / `i(2) = 2i` refusés à tort (e et i sont
des nombres). Laissés, sans cas réel : `f(2) + 1 = 5` répond encore « faux » (seul le début de
ligne est lu), `f(2) < 5` répond « Comparaison non évaluable » (seul `=` est visé) ; à reprendre
avec K7 / K10.

### K4 — écriture (2026-12-02, branche `feat/calculatrice-k4`)

- **Logique** : `calculator/hasard.ts` — `drawBetween` (bornes comprises, ≤ 10⁹), `flipCoin`,
  `simulate` (dé, pièce, somme de deux dés, urne avec remise ; 1 à 100 000 répétitions ;
  fréquence de chaque issue relevée en 500 points au plus), `formatFrequency` (exacte jusqu'à
  quatre décimales, sinon `≈`). Réglages gardés tels que tapés (`HasardSettings`, textes).
  24 tests (`hasard.test.ts`), dont 10 000 répétitions < 1 s et « aucune probabilité » (le
  résultat n'a que effectifs et fréquences observées).
- **Graphique** : `buildRunningFrequencyScene` (`simulation-scene.ts`), même scène « selon n » que
  `.fréquence` de l'Atelier, dont la droite de référence devient **facultative** (`reference?`,
  `StatChart` et la sortie Typst la sautent si absente). Graduation du bord droit (« 10 000 »)
  alignée à droite au lieu d'être coupée : profite aussi à l'Atelier.
- **Écran** : `HasardApp.svelte`, deux parties l'une sous l'autre (« Tirer au hasard »,
  « Simuler »), sans onglets ; toucher une issue du tableau fait suivre sa fréquence.
  Branchée dans la page publique (réglages dans le `localStorage`, champ `hasard`, Zod, abîmés →
  ceux de départ) et dans une question (état local). `READY_APPS` : Calculs et Hasard.
- **Choix faits sans question** (dans le cadre de la décision 17) : fréquences en écriture
  décimale (pas en %), cohérentes avec l'axe du graphique de 0 à 1 ; urne : huit couleurs au
  plus, 0 à 1000 boules, nom libre ; `simuler` tapé dans Calculs (décision 22) → « Les
  simulations se font dans l'application Hasard. » (le registre ne simule qu'avec des listes
  nommées) ; la dernière simulation et les tirages ne sont pas gardés au rechargement, les
  réglages oui ; aucune copie vers le champ réponse depuis Hasard (la barre repliée montre
  toujours la dernière ligne de Calculs).
- **Vu à l'écran** (Playwright Chromium, 1280 px et iPhone 13 en 390 px) : dé, pièce, entier,
  somme de deux dés sur 10 000 (≈ 50 ms, « 7 » suivie), urne 3 / 2 sur 100 ; aucune erreur de
  console. Corrigé après coup : `main li` impose 1rem (`app.css`, `!important`) → le dernier
  tirage passe dans un `span` pour être en gros.

## Choix à faire (un par un, avec David)

1. ~~Où vit la calculatrice~~ → décision 5.
2. ~~Son allure~~ → décisions 6 et 8 (reste le n° 3).
3. ~~Applications façon NumWorks~~ → décision 9.
4. ~~Ce que le prof règle dans un modèle~~ → décision 10.
5. ~~Liste explicite des fonctionnalités~~ → décisions 11, 13 et 15 à 20. Ancien texte :
   **Liste explicite des fonctionnalités** de chaque préréglage (base : le relevé des usages par
   niveau, [guides-calculatrices-taches.md](guides-calculatrices-taches.md) et
   [guides-calculatrices-progress.md](guides-calculatrices-progress.md) § Liste des tâches) ;
   graphique au collège ou non.
6. ~~La saisie~~ → décision 21 (reste la liste des commandes en mots). Ancien texte :
   **La saisie** : MathLive acquis ; commandes en mots (« résoudre »…) ou touches seulement ?
   Complétion, modèles à trous, rappel ↑ ↓ ?
7. ~~Exact, approché ou les deux~~ → décision 14.
8. ~~Les réglages~~ → décision 23. Ancien texte :
   **Les réglages** : degrés / radians, nombre de chiffres, notation scientifique, mode examen…
   lesquels à l'élève, lesquels au prof ?
9. ~~Ce qu'elle laisse derrière elle~~ → décisions 7 et 25. Ancien texte :
   **Ce qu'elle laisse derrière elle** : copier un résultat dans la réponse ? traces vues par le
   prof (données d'élèves, RGPD) ?
10. ~~Le tracé~~ → décision 26. Ancien texte :
    **Le tracé** : repartir du moteur du grapheur de l'Atelier, ou viser plus haut, et sur quoi ?
11. ~~Le clavier virtuel~~ → décisions 27 à 31. (Demande de David : « réfléchir profondément sur l'aspect, la
    disposition et l'ergonomie ») : touches, onglets, taille, ce qui change selon l'application et
    le préréglage.
12. ~~Copier la dernière ligne dans le champ réponse~~ → décision 7.

Questions laissées par `registre-reference` « pour la calculatrice » :

- ~~`f` définie, l'élève tape `f(x) = 0`~~ → décision 32.
- ~~« On peut simplifier davantage pour x ≠ 0 »~~ → déjà tranchée par David le 2026-11-29 (Q-H1 de
  `registre-reference` : la phrase vient du registre, donc la calculatrice la montre, D1 ; bouton
  et réglage restent à l'Atelier).
- ~~Premier terme d'une suite par récurrence~~ → décision 18 (champ de la définition).

## Ce qu'on reprend des essais passés

**L'ancienne `/calc`** (retirée le 2026-10-25, chantier
[`retrait-calc`](../archive/wip/retrait-calc-progress.md) ; code complet dans `518139d664^`) :
un seul champ, calcul ou commande ; sous chaque réponse « Tracer », « Étapes », « Copier » ; clavier
en deux temps (rangée scientifique sin, cos, ln, √, π…, puis « Plus ») ; ↑ ↓ pour rappeler.

**La console de l'Atelier** ([atelier.md](../systeme/atelier.md) § La console déroulante,
§ Réglages et écriture mathématique) : écriture mathématique MathLive ; le premier mot décide
(« résoudre … » sans point) ; modèles à trous (« intégrer ▢ de ▢ à ▢ ») ; complétion dès les
premières lettres ; refus qui expliquent (« écris ln(x) avec des parenthèses ») ; clavier virtuel à
onglets (Calcul, Commandes) ; saisie épinglée au-dessus du clavier au téléphone.

**Déjà dans Chiphre** : le simulateur Upsilon (`/upsilon`, `iframe`) ; les guides calculatrices
(NumWorks pilote, masqués en prod) ; le simulateur NumWorks compilé (`extern/numworks-epsilon`).

### K4 — corrigés de la revue (2026-12-02)

- Bloquant : `readWholeNumber` lisait les espaces par une classe avec une espace fine littérale
  (`no-irregular-whitespace`) → `/\s/g`, qui couvre l'espace fine insécable.
- Fréquence non nulle sous 0,00005 : `< 0,0001` au lieu de `≈ 0` (3 tests de plus).
- `aria-live` : retiré du tableau et de la liste des tirages ; deux zones cachées et courtes (le
  dernier tirage, relu par `{#key}` même s'il est égal ; « Simulation faite : … »).
- Panneau de question : `h2` caché « Hasard » avant les `h3` de `HasardApp`.
- `new Array(n).fill` → `Array.from` (unicorn) dans `hasard.ts`.
- Graduation du bord droit vue dans l'Atelier (`.fréquence L M 1000`, Chromium) : « 1000 » tient
  dans le cadre, alignée à droite ; aucune erreur de console.

### K5 — écriture (2026-12-02, branche `feat/calculatrice-k5`)

- **Deux doigts** (`pinchViewport`, `src/lib/grapheur/gestes-fenetre.ts`) : l'écart des doigts
  fixe le zoom (même rapport sur les deux axes), le point sous le milieu des doigts y reste ;
  glisser à deux doigts déplace. `GraphSVG` suit les pointeurs posés : le second doigt ouvre le
  geste (avant, il remplaçait le premier et la vue sautait), le doigt restant reprend le
  déplacement sans saut, `pointercancel` clôt le geste sans épingler. Doigt dont la levée s'est
  perdue : oublié au premier doigt suivant (`isPrimary`).
- **Zoom sur un axe** : existait déjà (glisser le long d'un axe, à 20 px près, souris ou doigt) ;
  rien de neuf.
- **« Ajuster »** (`fitToCurves`, bouton à côté de la maison) : abscisses gardées, ordonnées qui
  montrent les courbes et nuages visibles (comme ZoomFit). Les 2 % d'ordonnées extrêmes sont
  laissées hors du cadre seulement quand elles étirent la fenêtre plus de 4 fois (pôle) : x² − 40
  et eˣ sont montrés en entier, 1/x reste lisible. Rien à cadrer → message, vue inchangée.
  `fitViewport` de `geometry-core` (cadre sur des points) n'a pas servi : il ne sait pas écarter
  un pôle.
- Tests : 13 unitaires, 6 de composant (3 vérifiés rouges sur l'ancien `GraphSVG`).
- **Banc** (K5-N2) : `/dev/banc-trace`, six cas de `banc-trace.ts` (sin(1/x), ln x près de 0,
  √x au bord, x sin x sur [−100 ; 100], tan x, morceaux) tracés en direct à côté des captures
  du simulateur NumWorks (`scripts/banc-trace-numworks.ts` → `static/dev/banc-trace/`, même
  fenêtre imposée par le menu Axes). Simulateur recompilé ce jour (binaire dans
  `extern/numworks-epsilon/epsilon/output/…`, pas `output/…` comme le disait la mémoire).
- **Vu sur le banc** : tracé fidèle partout (ln descend au bas du cadre, √x touche l'origine,
  tan x sans barre entre branches, x sin x touche ses enveloppes, saut avec rond creux). Seul
  défaut : sur une courbe dense (tan x : six étiquettes d'asymptotes ; x sin x et sin(1/x) : des
  dizaines de zéros et extremums marqués), les marques de l'analyse couvrent les courbes →
  écart du registre, question à David (plafonner ?).
- **Vu à l'écran** : Chromium tactile (Pixel 7, événements tactiles CDP) sur
  `/grapheur?f=x^2-40` : écart des doigts ×4 → fenêtre de ±10 à ±2,5 ; « Ajuster » ensuite →
  y de −40 à −34 sur ces abscisses ; aucune erreur de console. iPhone SE (375 px) : la barre à
  huit boutons débordait de quelques pixels → espaces resserrés sous 640 px.

### K5 — corrigés de la revue (2026-12-02, `code-reviewer` Sonnet, aucun bloquant)

- Un troisième doigt qui se levait cassait le zoom (le pinch passait en déplacement) : seule la
  levée d'un doigt du zoom le termine, même garde sur `pointercancel`.
- `isPrimary` vaut par type de pointeur : la souris effaçait les doigts posés → on n'oublie que
  les pointeurs du même type.
- « Ajuster » écrêtait aussi les points des nuages (droite y = 2 + point (3 ; 50) : point hors
  cadre) → l'écrêtage ne porte que sur les courbes, points ajoutés ensuite, tous montrés.
- « Ajuster » ignorait les suites → termes des suites en rangs cadrés ; l'escalier non.
- Assumé et écrit (doc, commentaire) : un pic plus étroit que 4 % de la fenêtre passe pour un
  pôle. Laissé : dérive de l'ancre au-delà de 10¹⁰ ou sous 10⁻⁶ de large.
- 5 tests de plus (4 rouges sans la correction ; celui de l'épinglage après un zoom protège un
  comportement déjà juste). Doc : `grapheur.md`, `utilitaires-et-demos.md` (`/dev/banc-trace`).

### Téléphone couché — écriture (2026-12-03, branche `feat/calculatrice-horizontale`)

- **Décision 4 des recommandations suivies** : clavier replié au départ, « Clavier » l'ouvre à la
  place de l'historique, saisie visible. `CalculsApp` : requête `LYING_QUERY` (doigt, paysage,
  < 600 px de haut), l'historique caché (pas démonté) quand le clavier est ouvert, sans bordure
  au-dessus de la saisie.
- **Choix faits sans question** (pour que ça tienne, dans le cadre de la décision) : clavier
  couché en deux moitiés (barre fine + 12 touches à gauche, pavé à droite, quatre rangées de
  44 px, marge `p-1.5`, Outils de 8,75 rem) ; le téléphone qui se couche replie le clavier, qui
  revient en se redressant ; la saisie reste au-dessus du clavier (même ordre que debout).
  Page publique (dev) : sur un écran bas, la calculatrice prend `100dvh` sous l'en-tête.
- **Tests** : deux de plus dans `clavier.svelte.test.ts` (replié au départ / ouvert à la place
  de l'historique / ⌄ le rend ; rotation dans les deux sens, même champ, saisie gardée), rouges
  avant le code ; 31 / 31 dans `__tests__/` de la calculatrice.
- **Vu à l'écran** (Playwright Chromium, tactile, 844 × 340 et 667 × 320) : panneau d'une
  question (aperçu admin d'un brouillon local) : replié → historique + « Clavier » ; ouvert →
  saisie de 68 à 104 px, clavier de 110 à 312 px sur 320 (SE), aucun chevauchement ; Outils
  tient. Page publique : clavier en bas d'écran. Aucune erreur de console.
- **Revue** (`code-reviewer`, Sonnet). Corrigé : toucher la saisie couché ouvrait le clavier au
  `pointerdown`, la saisie remontait et le même toucher tapait la touche arrivée sous le doigt
  (sonde : `7` → `701`) → couché, seul « Clavier » l'ouvre (test rouge sans le correctif).
  Écarté, mesuré : « page publique plus haute que l'écran » (clavier en bas à 340 / 340).
  **Ouvert, question à David** : couché, clavier ouvert, Entrée → la réponse (ou le refus) va
  dans l'historique caché, l'élève ne la voit pas. Pistes : replier le clavier après chaque
  Entrée (la réponse se voit, « Clavier » pour le calcul suivant) ; ou une ligne « dernière
  réponse » au-dessus de la saisie (il manque ~30 px au petit iPhone, il faudrait les prendre
  ailleurs).
- **Tranché par David (« je te suis », 2026-12-03)** : a), couché, Entrée replie le clavier ; la
  réponse ou le refus se voit dans l'historique, « Clavier » pour le calcul suivant. Test rouge
  avant le code.

### V178 — plafonds des marques du grapheur (2026-12-03, branche `fix/calculatrice-v178`)

- **Fait** : au-delà de 3 étiquettes d'asymptotes dans la fenêtre (toutes courbes comptées,
  `LABEL_LIMIT` de `asymptote-labels.ts`), aucune au repos ; seule l'asymptote survolée (≤ 12 px
  du pointeur, `cursor` du magasin) montre la sienne. Au-delà de 12 zéros + extremums sur une
  courbe (`MARKER_LIMIT` de `SpecialPoints.svelte`), aucune marque au repos pour cette courbe ;
  l'aimant de `CurveHover` (sa propre analyse) et le clic restent. Au doigt : pas de survol, donc
  pointillés seuls.
- **Tests** : 7 dans `asymptote-labels.test.ts` (rouges avant le code ; les deux tests
  d'anti-chevauchement à six pôles passent `limit: Infinity`), 2 dans
  `SpecialPoints.svelte.test.ts` (sin x sur [−10 ; 10] = 13 points → rien ; sur [−9 ; 9] = 11 →
  marqué).
- **Vu à l'écran** : `/dev/banc-trace` (Chromium, ordi) : tan x en pointillés seuls, 7 zéros
  marqués ; x sin x et sin(1/x) sans marques ; ln x et sin(1/x) gardent leur unique étiquette.
  `/grapheur?f=\tan(x)` : survol à 3 px de x = π/2 → « x = π/2 » seule ; pointeur en x = 0 →
  aucune. Aucune erreur de console.
- Doc : `docs/systeme/grapheur.md` (§ étiquettes). Registre : V178 close.
- **Revue** (`code-reviewer`, Sonnet, aucun bloquant). Corrigé : le test « 12 points » en
  comptait 11 → fenêtre [−9 ; 9,5] qui en donne exactement 12 ; étiquettes calculées en
  `$derived`. Gardé, conforme à la décision : deux courbes de même asymptote comptent deux
  étiquettes (elles en posent deux).

### K7 — phase 0 : les noms (2026-12-03, À VALIDER par David)

C4 de `registre-reference` est mergée (#3610) : K7 passe avant K6. **Sonde jetable** (le chemin
de l'Atelier, `runInput` + `calculationContextOf`, test supprimé) :

- `a = 5`, `a + 1` → 6 ; `a = 7`, `a^2` → 49 ; `f(x) = x^2 − 3x + 1`, `f(2)` → −1, `f(a)` → 29 ;
  `g(x) = f(x) + a`, `g(1)` → 6 ; `A = 2`, `A + a` → 9 (majuscule ≠ minuscule) ; `3x + 2x` → 5x.
- `.résoudre f(x) = 0`, `.dériver f`, `.factoriser f(x)` répondent avec f (C4).
- `x = 3` refusé (« x » réservé) ; `f(x,y) = …`, `pi = 3`, `cos = 2` refusés avec une phrase.
- `f(x) = 0` sur f déjà définie : **remplace f en silence** (l'Atelier ; décision 32 l'interdit ici).
- `b = c + 1` (c inconnu) : rangé « en attente », `b` répond `c + 1`.
- `h(x) = cos(x)`, `h(60)` en DEG → **−0,952** (radians dans la fonction) : écart à trancher (K0).
- Pas de commande « effacer » au registre (l'Atelier efface par la carte).

**Comportements proposés** (collège ET lycée, décision 13 révisée) :

- **K7-N1** `a = 5` → la ligne `a = 5`, note « a est gardé » ; puis `a + 1` → 6. `a = 7` remplace
  a sans question (une valeur se remplace, comme sur toute calculatrice).
- **K7-N2** `f(x) = 2x + 3` → gardée ; `f(4)` → 11 ; `f(a)`, `g(x) = f(x) + 1`, commandes en mots
  avec les noms (`dériver f`, `factoriser f(x)`). Un nom changé change ceux qui le citent
  (`a = 7` → `g(1)` suit).
- **K7-N3** `f(x) = …` sur f existante (décision 32) : « f est déjà définie : f(x) = 2x + 3.
  Remplacer f ? » → « Remplacer f » / « Annuler » ; « Résoudre » s'y ajoutera avec K9.
- **K7-L1** Suites (`u(n) = …`, `u(n+1) = …`, `u(0) = 3`) : refus, « pas encore » au lycée (K10),
  « pas au collège » au collège.
- **K7-E1** `x = 3`, `f(x,y)`, `pi = 3`, `cos = 2` : la phrase du registre.
- **K7-E2** `f(2)` sans f → « f n'est pas définie. »

**Questions** (Q-K7-1 à 4) : voir le message à David du 2026-12-03 ; réponses ci-dessous.

**Réponses de David (2026-12-03, « je te suis »)** : phase 0 de K7 **validée** avec les quatre
recommandations.

- **Q-K7-1 → (a)** : une fonction de l'élève suit l'étiquette DEG / RAD (`h(x) = cos(x)`,
  `h(60)` en DEG → 0,5). Changement du registre : demandé à `registre-reference`.
- **Q-K7-2 → (a)** : bande « Mémoire » au-dessus de l'historique ; toucher un nom l'insère, ✕
  l'efface.
- **Q-K7-3 → (a)** : les noms vivent comme l'historique (navigateur, un jeu par préréglage, sur la
  page publique ; le temps de la question dans une question).
- **Q-K7-4 → (a)** : `b = c + 1` sans c → refus « c n'a pas de valeur : définis d'abord c. », rien
  n'est gardé.

### K7 — écriture (2026-12-03, branche `feat/calculatrice-k7`)

- **Q-K7-1** : `registre-reference` laisse le geste à la calculatrice (en plein C7b). Fait sans
  toucher à `mathAST` : en DEG, `contextOf` (`calculs.ts`) relit le corps de chaque fonction liée
  par `inAngleUnit`, sa lettre comptée comme un nombre ; le même contexte sert les calculs
  (`withContextCalls`) et les commandes (`withContextArgument`). L'Atelier ne change pas (pas
  d'`angleUnit`).
- **Mémoire** : `names.ts` (nouveau) — `ObjectMemory` + `planDefinition` / `storeDefinition`
  comme `pnpm math` ; refus des suites (aussi `u_0 = 3`, `v_1 = …` : un terme de suite, pas une
  valeur), listes, « sur », morceaux, points, grandeurs, plus de 30 noms ; Q-K7-4 : objet pas prêt
  → retiré, ou remis à sa définition d'avant ; décision 32 : `confirm` puis ligne rejouée avec
  `replace`. Bande « Mémoire » (`nameChipsOf`), ✕ = `removeWithDependents`. Gardés en lignes de
  texte (`savedNamesOf`, `names` de l'état, Zod : 30 × 500 car. au plus), relus par
  `restoreNames` (même geste, ce qui n'est pas prêt tombe). Question : une mémoire par panneau.
- **Tests** : `calculs-noms.test.ts` (35, rouges avant `names.ts`), 3 de `storage.test.ts`, 2 de
  composant (bande, réouverture, ✕ ; « Remplacer f » / « Annuler »). K1-L2 (refus des définitions)
  retiré de `calculs.test.ts`.
- **Vu à l'écran** (sonde Playwright Chromium, iPhone 13 et ordi 1440, serveur du worktree, sans
  erreur de console) : bande, historique « Gardé / Remplacé dans la mémoire », rechargement. Au
  téléphone, la question « Remplacer f ? » poussait la saisie sous le clavier entier → le clavier
  se replie tant qu'elle attend (corrigé, revu à l'écran).
- Doc : `docs/systeme/calculatrice.md` § « Les noms (K7) ».

### K6 — phase 0 détaillée (2026-12-03, À VALIDER par David)

La phase 0 du 2026-12-02 (K6-N1, K6-E1) ne disait pas comment la ligne s'écrit. Sonde du code :
aucune commande ni aucun signe de division euclidienne au registre ; une décomposition existe
déjà, privée (`primeFactorization`, `normal/normalize.ts`), et le tableur de l'Atelier a son
reste (`grid-functions.ts`). « par » est déjà un petit mot de commande (`SMALL_WORDS`).
Décision 13 : collège seul ; décision 27 : la touche « ÷ reste » remplace x dans le pavé du
collège (x reste dans « Outils › Lettres »).

**Comportements proposés** (avec les recommandations des questions) :

- **K6-N1** `diviser 17 par 5` (touche « ÷ reste » → `diviser ▢ par ▢`) → `17 = 5 × 3 + 2`,
  « quotient 3, reste 2 ». `diviser 15 par 5` → `15 = 5 × 3 + 0` ; `diviser 3 par 5` →
  `3 = 5 × 0 + 3`.
- **K6-N2** `décomposer 360` → `2³ × 3² × 5` ; `décomposer 17` → « 17 est un nombre premier. » ;
  `décomposer 1` → « 1 n'a pas de facteur premier. »
- **K6-N3** Un calcul qui vaut un entier est accepté : `décomposer 2^10`, `diviser Ans par 7`,
  `diviser a par 3` (a gardé, K7). `Ans` ne change pas (comme toute commande).
- **K6-L1** Lycée : « pas dans cette calculatrice » (décision 13). Les deux commandes dans
  « Outils › Commandes » au collège.
- **K6-E1** `diviser 17 par 0` → « On ne divise pas par 0. » ; `diviser 17,5 par 2`,
  `diviser -17 par 5`, `décomposer 2/3` → « … entre nombres entiers positifs » (une phrase) ;
  `décomposer 0` → refus ; au-delà de 10¹² → refus qui dit la borne.

**Questions** (Q-K6-1 à 4) : voir le message à David du 2026-12-03.

**Réponses de David (2026-12-03, « oui »)** : les quatre recommandations — Q-K6-1 (a) en mots,
`diviser 17 par 5` ; Q-K6-2 (a) `décomposer` ; Q-K6-3 (a) tout calcul qui vaut un entier (Ans,
noms) ; Q-K6-4 (a) aussi dans l'Atelier (rubrique « calculer »). Défauts laissés par la revue de
K7 (« je te suis ») : le 1 (mémoire perdue en entier si une ligne dépasse 500 caractères) corrigé
dans K6 ; les 2, 3, 4 laissés tant qu'aucun élève n'y tombe.

### K6 — écriture (2026-12-03, branche `feat/calculatrice-k6`)

- **Registre** : `DivideCommand`, `DecomposeCommand` (`mathAST/cli/commands/`), calcul dans
  `mathAST/eval/integer-arithmetic.ts` (BigInt ; essais de diviseurs jusqu'à la racine) ;
  `integer-argument.ts` lit l'argument : valeur approchée d'abord (l'exacte de `2^(10^9)` gèle,
  mesuré), puis l'exacte, entière ou refus. Noms de part et d'autre de « par » :
  `dividedArgument` (`context-arguments.ts`). `registre-reference` prévenue (C8 touchera aussi
  `commands/index.ts` et `atelier/commands.ts` : conflit simple, le second se met à jour).
- **Atelier** : traductions `diviser` / `décomposer` (rubrique « calculer »), « par » mot-clé de
  modèle (`diviser ▢ par ▢`), conjugaisons `divise`, `décompose` ; réponse LaTeX reprise dans
  `calcul.ts` (sinon la ligne n'avait que le texte).
- **Calculatrice** : `PRESET_COMMANDS.college` ; touche « ÷ reste » à la place de x au collège
  (`APP_KEYS`), x dans « Outils › Lettres ».
- **Défaut 1 de K7** : `savedNamesOf` ne garde plus une ligne > 500 caractères (test rouge
  sans le correctif, vert avec).
- **Tests** : `divide-decompose.test.ts` (registre), `calculs-k6.test.ts` (calculatrice),
  `commands.test.ts` (Atelier), `calculs-noms.test.ts` (défaut 1), `keyboard.test.ts` (touche).
  Rouges avant le code.
- **Vu à l'écran** (Playwright Chromium, iPhone 13, serveur du worktree, aucune erreur de
  console) : « ÷ reste » → `diviser ▢ par ▢`, 17 et 5 → `17 = 5 × 3 + 2`, « quotient 3,
  reste 2 » ; `décomposer 360` → `2³ × 3² × 5` ; `décomposer 17` → « 17 est un nombre premier. »
- **Hors corpus du registre** : aucune entrée ajoutée à `registre-corpus.ts` (un attendu s'y
  ajoute par la page à cocher de David) ; les tests de K6 tiennent lieu de contrat.
- Doc : `docs/systeme/calculatrice.md` § « Division euclidienne et facteurs premiers (K6) »,
  `docs/systeme/atelier-syntaxe.md` (deux lignes de la table).
- **Revue** (`code-reviewer`, Opus) : rien de bloquant. Corrigés : un entier trop grand pour un
  flottant (`2^(10^9)`, `20!`) recevait « pas un entier positif » → « Nombre trop grand »
  (raison « hors d'échelle » du calcul approché) ; une lettre sans valeur (`diviser x par 2`)
  reçoit la forme attendue. Laissés (cas exotiques) : `2^(10^9)/2^(10^9)` et voisins, qui valent
  un entier, sont refusés comme trop grands. Aucun gel trouvé.

### K8 — phase 0 : Fonctions (2026-12-03, À VALIDER par David)

**Sonde jetable** (test supprimé) : l'analyse du grapheur (`analyzeFunction`, celle de la vue
Graphe de l'Atelier, fenêtre [−10 ; 10]) et le registre (`.résoudre`, `.dériver`, `.intégrer`,
avec la mémoire de K7).

- **Grapheur** : zéros et extremums **exacts quand mathAST les trouve, approchés sinon**, et il
  le sait : x² − 4x + 1 → zéros `2 ± √3`, min (2 ; −3) ; x ln x → min (1/e ; −1/e) ; eˣ − 3 →
  `ln 3` ; x³ − 3x + 1 → `≈ −1,8794 ; 0,3473 ; 1,5321` (approchés), extremums exacts (−1 ; 3),
  (1 ; −1). Antécédents et intersections par les zéros de f − k et f − g, même chemin : `2 ± √6`,
  `0 ; 6`, `±√5 ; 0`. Les intersections de `intersections.ts` ne donnent que l'approchée
  (`≈ −0,4142`). Intégrale : exacte par `integrateDefinite` (−2/3, e − 4, 1 − cos 1), la même que
  `.intégrer f de 0 à 1`. Tangente : pente approchée seule (`2,718281828…`) ; l'exacte vient du
  registre par `f'(1)` (déjà accepté dans Calculs depuis K7 : `f'(2)` → 0).
- **Registre `.résoudre`** : deux défauts inscrits, **V189** (`x² − 4x + 1 = 3` et
  `f(x) = g(x)` → « Écriture non reconnue », sans message avec des noms) et **V190** (x³ − 3x + 1
  = 0 → fausses fractions exactes `−36706743/19531250`). Ils touchent aussi K9 (Résoudre).

**Comportements proposés** (avec les recommandations des questions) :

- **K8-N1** Application Fonctions (collège et lycée) : en haut, les fonctions de la calculatrice
  (`f(x) = x² − 4x + 1`), chacune avec sa couleur et un œil pour la cacher ; « + Fonction »
  ouvre une case `g(x) = ▢` (lettre suivante libre). Saisie : le champ de Calculs, son clavier,
  la décision 32 (« Remplacer f ? »). En dessous, la courbe (moteur commun, gestes de K5), cadrée
  par « Ajuster » au premier tracé.
- **K8-N2** Lire une image (collège et lycée) : toucher la courbe pose le point glissant de
  l'Atelier, pointillés vers les axes, `f(2) = −3` écrit.
- **K8-N3** Lycée, menu « Sur la courbe » (décision 15) : on choisit l'outil, puis la courbe s'il
  y en a plusieurs ; le résultat est marqué sur le dessin ET écrit en lignes sous la courbe :
  - Zéros → `x = 2 − √3 ≈ 0,2679492 ; x = 2 + √3 ≈ 3,732051` ;
  - Minimum / maximum → `minimum −3 en x = 2` ;
  - Antécédents de k (case k, droite y = k tracée) → `f(x) = 3 pour x = 2 − √6 ≈ −0,4494897 ou x = 2 + √6 ≈ 4,449490` ;
  - Intersection de f et g (seconde courbe à choisir) → `(0 ; 1) ; (6 ; 13)` ;
  - Nombre dérivé et tangente (case a) → `f′(1) = −2`, tangente tracée, `y = −2x` ;
  - Intégrale (cases a et b) → aire coloriée, `∫₀¹ f(x) dx = −2/3 ≈ −0,6666667`.
    Écriture exacte et approchée de la décision 14 (`significant.ts`) ; approchée seule quand
    l'exacte manque, sans message.
- **K8-N4** Les courbes suivent DEG / RAD comme les calculs (Q-K7-1) : en DEG, sin x a pour
  période 360.
- **K8-L1** Plus de 12 points dans la fenêtre (sin x sur [−100 ; 100]) → « Trop de points :
  resserre la fenêtre. » (même plafond que les marques du grapheur, V178).
- **K8-L2** Aucun point dans la fenêtre → « Aucun zéro dans la fenêtre. » (et ainsi de suite) ;
  l'élève déplace ou « Ajuste ».
- **K8-L3** Collège : ni menu « Sur la courbe », ni marques automatiques, ni asymptotes (décision 11).
- **K8-E1** Intégrale sur un pôle (1/x de −1 à 1) → le refus de `integrateDefinite`, mot pour mot ;
  a hors de l'ensemble de définition (tangente de √x en −1) → « f n'est pas définie en −1. »
- **K8-E2** Le tableau de valeurs n'est pas là : il attend C8c (`.tabuler`), la case « Tableau »
  n'apparaît pas avant.

**Questions** (Q-K8-1 à 5) :

- **Q-K8-1 — Une seule liste de fonctions ?** (a) Fonctions montre les fonctions de la mémoire
  de K7 : f tapée dans Calculs est tracée, f définie dans Fonctions sert à `f(2)` dans Calculs
  (reco : une calculatrice n'a qu'une mémoire, ADR 0048) ; (b) deux listes séparées.
- **Q-K8-2 — D'où viennent les valeurs de « Sur la courbe » ?** (a) de l'analyse du grapheur,
  celle que montre la vue Graphe de l'Atelier (exacte quand mathAST la trouve) ; nombre dérivé
  exact par `f′(a)` du registre (reco : même réponse que l'Atelier, et V189 / V190 n'y sont pas) ;
  (b) de `.résoudre` du registre, après correction de V189 et V190.
- **Q-K8-3 — Quels points ?** (a) tous ceux de la fenêtre, listés et marqués (reco : ce que fait
  l'Atelier) ; (b) un à la fois depuis le point glissant, « suivant » / « précédent » (NumWorks).
- **Q-K8-4 — Marques automatiques au lycée ?** (a) aucune : zéros et extremums n'apparaissent
  que par l'outil demandé (reco : décision 15, sinon les outils ne servent à rien et l'exercice
  est fait) ; (b) affichés d'office comme dans l'Atelier.
- **Q-K8-5 — Copier un résultat de « Sur la courbe » dans la réponse ?** (a) oui, toucher une
  ligne de résultat propose exacte / approchée, comme l'historique (reco : décision 7) ; (b) non,
  seulement depuis Calculs.

Tests prévus : unités (conduite des six outils sur les fonctions de la sonde, plafonds,
préréglages), composants (liste de fonctions, menu), Playwright téléphone et ordinateur.
Revue : `code-reviewer` en Opus (valeurs exactes, correction).

### Message de `registre-reference` : C8a mergée (#3633, 2026-12-03) — pour K11

- `result.quantities` (`AnswerQuantity`, `mathAST/cli/web/types.ts`), à côté d'`output`
  inchangé : `{ id, label, value, text, exact, fraction? }`. `value` = flottant sans arrondi (ne
  pas le recopier pour une valeur exacte) ; `text` = l'écriture d'`output`, arrondie comme lui,
  sans `=` ni `≈`, virgule, `−` typographique ; `exact` = `text` tombe juste ; `fraction` =
  valeur exacte (`5/2`) quand le calcul est exact.
- `.stats` : ids count, mean, median, q1, q3, iqr, d1, d9, min, max, range, variance, deviation
  (sans `fraction`). `.ajustement` (`.linreg`) : slope, intercept, meanX, meanY, correlation
  (`fraction` en affine ; pas avec un changement de variable).
- Manques (V188, pour K11) : pas de prévisions (`en x = 10`) ; rien ne dit que la droite est en z
  ou en t après un changement de variable.
- `.stats a ; 3`, `.stats f(2) ; 1/2`, `.ajustement … en x = a` lisent ce qui a une valeur ; lettre
  sans valeur → « « z » n'a pas de valeur. ». Suite : C8b (lois), puis C8c (`.tabuler`).

### Q-K8-2 tranchée : une seule porte, le registre (David, 2026-12-03)

David : « je veux l'architecture la plus propre et la plus maintenable quel que soit le montant
du travail à faire. » → **(b)**. Constat qui a mené là : le grapheur et `.résoudre` appellent
tous deux `solve` de mathAST, par deux chemins différents (`analysis/critical-points.ts` d'un
côté, la lecture de la ligne de `solve.command.ts` de l'autre) ; l'analyse du grapheur n'est
pas un des trois calculateurs de l'ADR 0049. Aucune raison de fond, seulement l'histoire du code.

Conséquences :

- Le registre apprend la question du dessin : « les zéros / extremums / antécédents de k /
  intersections de f et g entre a et b », nombre dérivé, intégrale, avec des **points rangés**
  (abscisse, ordonnée, exacte quand elle existe, approchée sinon), comme `quantities` de C8a.
  V189 et V190 corrigés avant.
- La vue Graphe de l'Atelier passe ensuite par lui (fin du chemin propre au grapheur) ; la
  calculatrice aussi. Le grapheur ne garde que le dessin.
- **K8 attend** ce travail. Forme, découpage, ADR (complément de l'ADR 0049) : phase 0 à faire
  avec David, par `registre-reference` (prévenue le 2026-12-03).
- Q-K8-1, 3, 4, 5 restent à trancher.
- **Réponse de `registre-reference`** (2026-12-03) : décision posée à David en phase 0 de son
  côté. Proposition : une étape à part, **C10 « questions du dessin »**, après C8c et avant C9
  (fin de la mémoire du registre) ; d'abord V189 et V190, puis un complément de l'ADR 0049 pour
  la place de l'analyse du grapheur. C8b en cours (4 défauts de revue). Elle redira la place de
  C10 une fois tranchée.

### Message de `registre-reference` : C8b mergée (#3634, 2026-12-03) — pour K12, et la porte unique

- Commandes de loi (`.binomiale`, `.geometrique`, `.uniforme`, `.exponentielle`, `.normale`) :
  `output` (phrase puis lignes du dessin), `chart` (scène du bloc ```loi), `law`
  (`{ variable, head, sentence }`), `quantities` (E, V, σ et chaque probabilité). Le `value`
  d'une grandeur = valeur MONTRÉE (arrondie si `exact` est faux) ; `fraction` quand le dessin
  l'écrit.
- Le registre ne retient pas la loi : pour que `P(X ⩽ 3)` seul réponde, `calculs.ts` appelle
  `memory.rememberLaw(result.law.variable, result.law.head)` ; le contexte la relit par `lawOf`.
- Paramètres valués comptés (`m`, `2a`, `f(3)`, `1-0,7`) ; paramètre seulement approché
  (`sqrt(2)`, `ln(2)/5`) refusé, la phrase donne la valeur approchée à taper.
- **Porte unique** : David a validé une **sonde d'abord, sans code** (ce que calculent la vue
  Graphe et la grille, chaque cas où elles répondent autrement que le registre), puis une phase 0
  qui complète l'ADR 0049. Règle recommandée par `registre-reference` : « une seule RÉPONSE par
  question », pas « une seule porte » (la géométrie reste un calculateur à part, la grille décidée
  d'après la sonde). K8 attend la suite.

### Message de `registre-reference` : C10, une seule réponse par question (2026-12-03)

- David a validé (« je valide ») la phase 0 qui complète l'[ADR 0049](../adr/0049-memoire-six-genres-calcul-trois-calculateurs.md)
  (§ « Complément du 2026-12-03 ») : **une seule réponse par question**, calculée au registre.
  La vue Graphe lui demande zéros, extremums, antécédents de k, intersections, nombre dérivé,
  intégrale et asymptotes ; il répond en **points rangés** (abscisse, ordonnée, exacte quand
  elle existe, approchée sinon). Le grapheur ne garde que le tracé et le choix de ce qui est
  montré dans la fenêtre, plus longueur d'arc et courbure. Q-K8-2 (b) tient, sous ce nom.
- **Place de C10** : avant C8c, puis C9. C10a corrige V189 et V190 (V190 couvre aussi
  `x^4-2x^2=0`), C10b traite les questions du dessin (**K8 attend C10b**), C10c la grille.
  C8c (`.tabuler`) vient après : K12 et les tableaux de valeurs attendent un peu plus.
- Vu à la sonde, utile pour K8 : l'analyse actuelle écarte un point hors de la fenêtre **en y**,
  donne intersections et tangente en approché seul, et se trompe sur |x − 2| (V195).

### Q-K8-1, 3, 4, 5 tranchées (David, 2026-12-03, « je te valide »)

Les quatre recommandations : **Q-K8-1 (a)** une seule liste de fonctions, celle de la mémoire de
K7 (Calculs et Fonctions la partagent) ; **Q-K8-3 (a)** tous les points de la fenêtre, listés et
marqués, « Trop de points : resserre la fenêtre. » au-delà de 12 ; **Q-K8-4 (a)** aucune marque
automatique au lycée, les points viennent des outils seuls ; **Q-K8-5 (a)** une ligne de résultat
de « Sur la courbe » se copie dans la réponse (exacte / approchée), comme l'historique. Phase 0
de K8 validée ; le code attend C10b (forme des points rangés à reprendre à sa merge).

### Message de `registre-reference` : C8a bis mergée (#3637, 2026-12-03) — pour K11a

- `quantities` de `.stats` : chaque grandeur rationnelle porte `fraction` (valeur pleine :
  moyenne de `12 ; 15 ; 9 ; 10 ; 13 ; 12 ; 12` → `'83/7'`, `value` = 83/7 en flottant ; `exact`
  garde son sens : `text` à 2 décimales tombe juste). Pas de `fraction` : valeur seulement
  approchée (`sqrt(2)`) ou ce qui en dépend, écart type de variance non carrée, fraction de plus
  de 40 caractères. `1/3` et `a` qui vaut 1/3 restent exacts dans une série.
- `result.frequencyRows` (`FrequencyRowQuantities`, `mathAST/cli/web/types.ts`) : une ligne
  par valeur, triées, valeurs égales réunies, aussi pour une liste simple ; quatre
  `AnswerQuantity` : `value`, `count`, `frequency` (`value: 0.4`, `text: '40 %'`,
  `fraction: '2/5'` = la proportion ; `33,33 %` → `exact: false`, `fraction: '1/3'`),
  `cumulativeCount`. Absent d'`output` (inchangé). Virgule posée par la porte.

### K11 coupée en deux (David, 2026-12-03, « je te suis »)

K11a — une variable — tout de suite ; K11b — deux variables — après V188 (prévisions de
`.ajustement` rangées), à demander à `registre-reference` sans passer devant C10.

### K11a — phase 0 : Statistiques à une variable (2026-12-03, À VALIDER par David)

**Sonde jetable** (`executeTyped`, test supprimé) :

- `.stats 12 ; 15 ; 9` → effectif 3, moyenne 12, médiane 12, Q1 9, Q3 15, écart interquartile 6,
  D1, D9, min, max, étendue, variance 6, écart type ≈ 2,45 ; tout dans `quantities` (C8a).
- Tableau valeurs : effectifs : `.stats 1 ; 2 ; 3 : 4 ; 5 ; 1` → effectif 10, moyenne 1,7 ;
  décimaux (`8,5`) et fractions (`1/3`) lus. Quartiles du programme de 2de (Q1 = 9 pour 12 ; 15 ;
  9, médiane 2,5 pour 1 ; 2 ; 3 ; 4).
- Refus clairs : effectif total nul, effectif négatif, nombres de valeurs et d'effectifs
  différents.
- **Arrondi** : `text` à deux décimales (`11,86`), `value` = flottant, **pas de `fraction`** pour
  `.stats` ; la calculatrice ne sait donc pas si 11,857142857… est exact.
- **Manquent** (décision 16) : les **fréquences en %** et les **effectifs cumulés** ; aucun
  `chart` pour `.stats`.
- Graphiques : les scènes existent (`buildStatChartScene` « barres », `buildBoxPlotScene`) ; la
  boîte reçoit ses cinq nombres, elle ne recalcule rien.

**Comportements proposés** :

- **K11a-N1** Saisie : une grille « Valeur | Effectif » ; colonne Effectif vide = liste simple
  (chaque ligne compte 1). Touches de la décision 27 (Ligne suivante, Case →, Effacer la
  ligne) ; décimaux et fractions. La grille fabrique la ligne `.stats …` envoyée au registre.
- **K11a-N2** Écran « Résumé » (décision 16), seulement ce que liste la décision :
  collège = effectif total, moyenne, médiane, étendue, min, max, puis tableau valeur / effectif /
  fréquence en % / effectif cumulé ; lycée = en plus Q1, Q3, écart interquartile, écart type.
  Ni variance, ni déciles (décision 10 : alléger).
- **K11a-N3** Graphique sous le Résumé : diagramme en bâtons (les deux) ; boîte à moustaches
  (lycée), nombres du registre.
- **K11a-N4** Chaque ligne du Résumé se copie dans la réponse (décision 7).
- **K11a-N5** `stats 12 ; 15 ; 9` tapé dans Calculs répond aussi (décision 22).
- **K11a-L1** Données gardées comme les noms (navigateur, un jeu par préréglage ; le temps de la
  question dans une question), relues par Zod ; 200 lignes au plus.
- **K11a-E1** Case non numérique → la case marquée, « Écris un nombre » ; refus du registre mot
  pour mot (effectif négatif, total nul).

**Questions** :

- **Q-K11-1 — Comment écrire la moyenne 83/7 ?** (a) `Moyenne ≈ 11,85714` (décimale seule, 7
  chiffres, `=` quand elle tombe juste : `Moyenne = 1,7`) ; il faut que le registre dise si la
  valeur est exacte (`fraction` pour `.stats`, à lui demander) (reco : c'est l'écriture de toutes
  les calculatrices et du cours de stats ; exception à la décision 14, comme les lois de la
  décision 19) ; (b) `Moyenne = 83/7 ≈ 11,85714` (décision 14 stricte).
- **Q-K11-2 — Fréquences et effectifs cumulés.** Une seule réponse par question : c'est au
  registre de les calculer, `.stats` ne les donne pas. (a) Demander à `registre-reference` de les
  ajouter à `.stats` (rangés par valeur), K11a attend ce petit ajout (reco : sans eux le Résumé du
  collège est incomplet) ; (b) K11a sans eux, ajoutés plus tard.

**Réponses de David (2026-12-03, « je te suis »)** : phase 0 de K11a **validée**. **Q-K11-1 (a)**
décimale seule, 7 chiffres, `=` si exacte, `≈` sinon (exception à la décision 14, comme la 19) ;
**Q-K11-2 (a)** fréquences et effectifs cumulés au registre, K11a les attend. Demandé à
`registre-reference` le 2026-12-03 : (1) l'exactitude des grandeurs de `.stats` (`fraction` ou
équivalent), (2) fréquences et effectifs cumulés rangés par valeur, (3) V188 pour K11b, sans
passer devant C10.

- **Réponse de `registre-reference`** (2026-12-03) : recommande à David une petite PR « C8a bis »
  (les deux ajouts à `.stats`) juste après C10a, avant C10b ; V188 reste pour K11b. Annonce pour
  C10a (non validé) : `.résoudre` écrirait `S ≈ {−1,8794 ; 0,3473 ; 1,5321}` (4 décimales) au lieu
  des fractions de V190. Répondu : il faut aussi les racines à pleine précision, rangées (Q5,
  7 chiffres significatifs à la calculatrice), et `S ≈` touche le contrat de la décision 4
  (`parseStudentDomainPieces`) ; prévenir avant le merge.
- **Suite** (2026-12-03) : contraintes ajoutées à la phase 0 de C10a (C10a-N4, à valider par
  David) : `.résoudre` rendra ses solutions rangées dans l'ordre (exacte si elle existe, approchée
  à pleine précision, drapeau « exacte ») ; un test vérifiera `parseStudentDomainPieces` sur
  `S ≈`. Forme exacte du champ donnée avant le merge.
- **Ordre validé par David** (message de `registre-reference`, 2026-12-03) : C10a (validée :
  `S ≈ {…}` à 4 décimales + solutions rangées à pleine précision), puis **C8a bis** (`.stats` :
  exactitude et valeur pleine par grandeur, tableau valeur / effectif / fréquence / effectif
  cumulé → K11a), puis C10b (→ K8), C10c, C8c, C9. V188 pour K11b. Prévenu avant chaque merge.
- **Forme finale de `.résoudre` (C10a, PR #3635, message de `registre-reference`, 2026-12-03)** :
  1. `answer` dès qu'une racine n'est qu'approchée : `S \approx \left\{ -1{,}8794 \,;\, 0{,}3473
\,;\, 1{,}5321 \right\}`, un seul « ≈ », 4 décimales ; une solution exacte au milieu s'écrit
     en décimal (`0`). Inéquation : `S \approx ]-1{,}8794 ; 0{,}3473[ \cup …` ; idem avec
     `dans [a ; b]`. Plus de `approximateLatex` dans ce cas.
  2. `quantities` seulement pour une équation à ensemble fini de solutions (ni inéquation, ni
     `dans`, ni famille périodique, ni paramètre, ni condition) : une entrée par solution, triées,
     `{ id: 'solution1', label: 'x₁', value: <nombre JS pleine précision>, text: 'sqrt(2)'
(exacte, écriture du terminal) ou '-1.8794' (approchée), exact, fraction?: '1/2' (exacte et
rationnelle) }`.
  3. Bicarrées exactes : `x^4-2x^2=0` → `S = {−√2 ; 0 ; √2}`.
  - ⚠️ Écart avec C10a-N4 : `parseStudentDomainPieces` **ne retire pas** « S ≈ » ; le test
    annoncé côté registre n'y est pas. À prévoir côté calculatrice (module « résoudre »,
    décision 4) : ôter « S ≈ » comme « S = », ou lire `quantities`. Aucun code de la calculatrice
    ne l'appelle encore (grep du 2026-12-03) : rien de cassé.

### Message de `registre-reference` : C10b-1 mergée (#3640, 2026-12-04) — pour K8

- C10b est découpée en quatre PR (David, 2026-12-04) : **C10b-1** zéros / antécédents /
  intersections (mergée), C10b-2 extremums, C10b-3 tangente et intégrale, C10b-4 asymptotes.
  K8 peut commencer « Zéros », « Antécédents de k », « Intersection » ; le reste suit.
- **`result.points`** (`AnswerPoint`, `mathAST/cli/web/types.ts`) sur `.résoudre` d'une équation
  à ensemble fini : `{ id: 'point1'…, x, y }`, chaque coordonnée `{ value, exact, text, latex,
node? }` (texte et LaTeX à la française par la porte ; `node` = valeur exacte). Triés par x ;
  y = membre de droite s'il est sans inconnue (`= 3` → 3), sinon membre de gauche en x
  (`f(x) = g(x)` → (0 ; 1), (6 ; 13)). Absents : inéquation, famille sans intervalle, condition,
  paramètre, degrés.
- La question se pose avec la fenêtre : `.résoudre f(x) = 0 dans ]a ; b[` ; l'exact est complété
  par une recherche approchée, l'ensemble s'écrit `S ≈ {…}` dès qu'un zéro n'est pas exact (le
  point garde son exactitude).
- **Nouveaux refus** (code `EQUATION_UNSOLVED`) : rien trouvé dans l'intervalle → « Je n’ai trouvé
  aucune solution dans cet intervalle. » (pour K8-L2 : « Aucun zéro dans la fenêtre. » peut se
  dire à partir de ce code avec `dans`) ; sans intervalle → « Je ne sais pas la résoudre
  exactement : donne un intervalle pour des valeurs approchées, comme .résoudre … dans
  [-10 ; 10]. »

### Message de `registre-reference` : C10b-2 mergée (#3643, 2026-12-04) — pour K8

- **Extremums** : `.variations f dans ]a ; b[` range ses extremums dans **`result.points`**
  (même forme que C10b-1 : `{ id, x, y }`, coordonnées `{ value, exact, text, latex, node? }`),
  avec un champ **`extremum`** : `local_minimum`, `local_maximum`, `global_minimum`,
  `global_maximum`. Triés par x ; absents s'il n'y en a aucun. Aussi sans `dans` (étude exacte).
- **`result.approached: true`** : l'étude exacte n'a pas conclu ou a manqué un extremum ; pas de
  tableau de variations, `answer` (LaTeX) dit les extremums (« Extremums approchés : minimum
  local : f(2) ≈ 0 ; … »), tous locaux. Les coordonnées gardent leur exactitude point par point.
  Une borne FERMÉE peut être un extremum (`[0 ; 5]`).
- **Refus** (code `VARIATIONS_UNSUPPORTED`) : aucun extremum trouvé (« …, et je n’ai trouvé aucun
  extremum dans cet intervalle. ») ; fenêtre trop dézoomée pour lister (« Trop d’extremums pour
  les lister dans cet intervalle : choisis un intervalle plus petit. », sin(100x) sur
  ]0 ; 1000[) ; dérivée non calculable sans intervalle (demande un intervalle).
- Ordonnées exactes réduites partout dans le registre (`2∛2`, `∜125/5`, `2√6/5`).
- Suite : C10b-3 (tangente, intégrale), C10b-4 (asymptotes).

### K8 — écriture (2026-12-05, branche `feat/calculatrice-k8`)

- Go de David (« go ») après les messages de `registre-reference` : C10b entier, C8c et C9 mergés.
- **Logique** `fonctions.ts` : `curveFunctionsOf` (mémoire de K7, corps du contexte de calcul,
  converti en DEG), `nextFunctionName`, `defineFunction` (la ligne `g(x) = …` par
  `runCalculsLine`), `runCurveTool` (six outils). Chemin retenu après sonde : lignes **tapées**
  (porte `executeTyped`) avec le contexte de la calculatrice lu en radians — la langue interne
  refuse `\pi` (`toCustom` l'écrit ainsi), et `.solve` ne range aucun point pour une réponse en
  degrés. Coordonnées habillées par `dressed` de `calculs.ts` (exportée, comme `contextOf`) : le
  registre relit l'écriture exacte pour donner `fullDecimal`.
- **Écran** `FonctionsApp.svelte` ; `GraphSVG` gagne `analysisMarks` et `overlay` (doc du
  grapheur) ; `outwardBounds` exporté de `registry-questions.ts`. Fonctions dans `READY_APPS` :
  `tabuler`, `évaluer`, `intégrer` (lycée) passent désormais dans Calculs.
- **Tests** : `fonctions.test.ts` (22, rouges avant le module), `fonctions.svelte.test.ts` (5) ;
  deux tests qui prenaient Fonctions pour une application « pas prête » passent à Suites /
  Statistiques.
- **Vu à l'écran** (sonde Playwright Chromium, iPhone 13 et ordi 1440, serveur du worktree, sans
  erreur de console) : deux fonctions, zéros, antécédents de 3 (droite y = 3), intersection,
  tangente en 1, intégrale de 0 à 1, saisie d'une case avec le clavier entier.
- Écart de choix (à dire à David) : l'outil s'applique à la **fonction choisie** dans la liste
  (pas de second choix de courbe après l'outil, sauf la seconde courbe d'une intersection).

### K8 — revue (2026-12-05, `code-reviewer` Opus : « à corriger »)

Corrigés (tests ajoutés, rouges sur l'ancien code d'après les sondes de la revue) :

- **Calculs en DEG** : `intégrer sin(x) de 0 à 90` répondait 1 − cos(90 rad) (commande ouverte par
  `READY_APPS`). Une commande d'analyse (`intégrer`, `évaluer`, `tabuler`, `dériver`, `limite`)
  qui écrit sin / cos / tan est refusée en DEG : « En degrés, définis d'abord la fonction
  (f(x) = sin(x)), puis tape la commande avec f. » (par une fonction nommée, le contexte la relit
  en degrés). Le défaut existait déjà pour `dériver`.
- **Commandes selon les applications de la question** (décision 22) : `commandStatus` /
  `acceptedCommands` prennent les applications cochées ; le panneau les passe à Calculs. En prod,
  aucun modèle n'a encore de réglage « Calculatrice » (requête en lecture, 2026-12-05) : rien
  de publié ne change.
- **Ensemble = toute la fenêtre** (`(x+1)²` et `x²+2x+1`, `f(x) = 3` et k = 3) : « Les courbes
  … sont confondues dans la fenêtre. » / « f(x) = 3 pour tout x de la fenêtre. » / « f est nulle
  sur toute la fenêtre. » au lieu de « Aucun… ».
- **DEG, case trigonométrique** : `cos(30)` passe par sa valeur exacte `sqrt(3)/2` ; `sin(10)` par
  son approchée, et tout ce qui en sort est approché (plus de fausse fraction à 15 chiffres).
  L'habillage suit l'unité réelle (Q8 : une exacte qui garde un cosinus, en DEG, approchée seule).
- **Intersection** à coordonnées mixtes `(1/2 ; 1)` : copie exacte proposée, plus de `1/2 = 0,5`.
- **Tangente** : f′(a) et l'équation sur deux lignes, chacune copiable ; titre « Tangente à f en a ».
- **Fenêtre en y aussi** : un point hors du dessin n'est ni listé ni marqué.
- Refus jamais vides ; fenêtre vide : « La fenêtre est vide : touche la maison. »
- **Zoom ou déplacement** après un outil à points : « La fenêtre a changé : relance l'outil. »,
  marques effacées ; marques d'une courbe cachée par l'œil masquées.

**Q-K8-6 — à trancher par David** : `.variations … dans ]a ; b[` dit « global » pour un extremum
global sur la FENÊTRE. x³ − 3x vue sur [−1,5 ; 1,5] → « maximum 2 en x = −1 », alors que sur ℝ
c'est un maximum local ; dézoomé, il devient « maximum local ». (a) écrire « maximum sur la
fenêtre » quand c'est global sur la fenêtre, « maximum local » sinon (reco : vrai et lisible,
le mot dit ce qui a été cherché) ; (b) toujours « maximum local » ; (c) demander à `.variations`
l'étude sur ℝ pour décider global / local (plus juste, mais l'étude exacte peut échouer).

**Q-K8-6 tranchée** (David, 2026-12-05 : « je préférerai c, à défaut a ») : la nature vient de
l'étude sur tout l'ensemble (`.variations f(x)` sans `dans`) — « maximum » / « maximum local » ;
à défaut (étude refusée, approchée, ou qui ne range pas ce point, comme sin), « maximum sur la
fenêtre » / « maximum local » d'après la fenêtre (`extremumName`, `extremaOnReals`).

### K11a — écriture (2026-12-05, branche `feat/calculatrice-k11a`)

- Go de David (« je te laisse choisir. go ») : K11a prise avant le tableau de valeurs, sa phase 0
  étant déjà validée.
- **Logique** `statistiques.ts` : `statsLineOf` (la grille → `.stats …`, case marquée),
  `runStatistics` (registre, grandeurs du préréglage, habillage Q-K11-1 (a) par division posée
  de `fraction`, tableau `frequencyRows`, blocs `barres et `boite-a-moustaches fabriqués),
  `nextCell` / `nextRow` / `clearRow`. **Écran** `StatistiquesApp.svelte` (Données / Résumé),
  branché dans la coquille et le panneau d'une question. Clavier : bloc et ⇥ de Statistiques
  (`appBlock` / `fixedPad` prennent l'application), action `grid`. Stockage : champ
  `statistiques` (Zod, `isSafeLatex`, 200 lignes). `READY_APPS` + `statistiques`.
- **Tests** : `statistiques.test.ts` (40, la commande `stats` de Calculs rouge avant
  `READY_APPS`), `statistiques.svelte.test.ts` (6), `storage.test.ts` (+3) ; deux tests qui
  prenaient Statistiques pour « pas prête » passent à Suites / binomiale.
- **Vu à l'écran** (sonde Playwright Chromium, iPhone 13 au clavier virtuel et ordi 1440 au
  clavier physique, serveur du worktree, sans erreur de console) : saisie, ⌄ / « Clavier »,
  Résumé lycée et collège, tableau, bâtons, boîte. Défauts trouvés et corrigés : Tab frappé juste
  après un chiffre perdait la case (`commitField`) ; en-tête de grille transparent ; clavier qui
  sortait de l'écran du téléphone ; « Case suivante » déjà le nom de ▢→ (renommée « Case à
  droite »).
- **Écarts de choix (à dire à David)** :
  1. ↵ (et Entrée) ouvre le Résumé (décision 28 : la touche qui calcule) ; Tab = Case →,
     Maj + Entrée = Ligne suivante au clavier de l'ordinateur.
  2. Copie : les lignes du Résumé seulement (K11a-N4), pas les cases du tableau.
  3. Fréquences en % écrites comme le Résumé : 7 chiffres, `≈ 14,28571 %`.
  4. `ajustement` tapé dans Calculs : lycée seulement (deux variables, décisions 11 et 16) ;
     sinon il passait au collège dès Statistiques prête.
  5. Pas de diagramme au-delà de 40 valeurs différentes (phrase à la place).
  6. Téléphone couché : pas d'agencement à part (Calculs en a un) ; le clavier entier, la page
     défile.

### K11a — revue (2026-12-05, `code-reviewer` Sonnet : « à corriger », aucun bloquant)

Corrigés, tests ajoutés :

- Fraction à numérateur négatif ou avec √ (`\frac{-1}{3}`, `\frac{\sqrt{2}}{2}`), π seul : refusés
  « Écris un nombre. » ; réécrits avant la ligne posée (`sqrt(…)`, `((a)/(b))`, π reste `\pi`,
  que le registre lit — `pi` en mot, non).
- Espace des milliers (`12 500`) : collée (12500) ; une case que le registre ne lit pas seule
  (`3-`) est marquée au lieu d'afficher la syntaxe `.stats`.
- Lecteur d'écran : chaque case dit son contenu (`speakLatexInFrench`), pas seulement sa place.
- Échap quitte la saisie (Tab rendu au navigateur, WCAG 2.1.2).
- Trou de modèle laissé vide : ni affiché brut, ni cause de perte de la grille au rechargement.
- « Case trop longue » reste dit ; boîte à moustaches impossible (notation scientifique) : une
  phrase.
- Laissé (hors cas réels) : effectifs de 10²⁰ écrits `≈`.

### Tableau de valeurs de Fonctions — phase 0 (2026-12-05, À VALIDER par David)

Ce qui existe : `.tabuler` au registre (C8c, #3662) rend des lignes rangées (`tabulation` :
abscisse, image ou raison de son absence, `TabulationCell.latex` pour l'exacte, `approximate`
quand l'exacte n'est pas un décimal) ; bornes par défaut −5, 5, pas 1 (ou celles de l'intervalle
fermé de f) ; au plus 200 lignes. La commande `tabuler` tapée dans Calculs marche depuis K8. Le
tableau des termes d'une suite attend K10 (Suites).

**Comportements proposés** :

- **TV-N1** Collège et lycée : dans Fonctions, le tableau de la fonction choisie, avec trois cases
  Début / Fin / Pas, remplies d'office par le registre (−5, 5, 1). Deux colonnes `x | f(x)`.
- **TV-N2** Chaque case écrit l'exacte, et l'approchée en dessous quand l'exacte n'est pas un
  décimal (décision 14) : `f(3) = 1/9`, puis `≈ 0,1111`.
- **TV-N3** Dans une question, toucher une case de f(x) propose exacte / approchée pour la réponse,
  comme l'historique (décision 7).
- **TV-N4** En DEG, `sin x` se tabule en degrés (même chemin que les outils de K8).
- **TV-L1** Pas de valeur (1/x en 0) : la case écrit « — », et la raison du registre en petit
  (« pas de valeur (division par zéro) »).
- **TV-L2** Un pas qui ne tombe pas juste (0 à 1 pas 0,3) : la note du registre sous le tableau.
- **TV-L3** Plus de 200 lignes : le refus du registre, mot pour mot ; le tableau d'avant reste.
- **TV-E1** Case Début / Fin / Pas illisible ou pas nul / négatif : le refus du registre, sous la
  case.
- Pas de colonne f′ (décision 15 ne la prévoit pas ; décision 10 : seulement sur cas réel).

**Questions** :

- **Q-TV-1 — Où ?** (a) deux onglets en haut de Fonctions, « Courbe » et « Tableau » (reco : le
  téléphone n'a pas la place pour les deux, c'est le geste des calculatrices) ; (b) le tableau
  sous la courbe, la page défile.
- **Q-TV-2 — Plusieurs fonctions ?** (a) une colonne par fonction visible (œil ouvert) :
  `x | f(x) | g(x)`, pour comparer f et g aux mêmes x (reco : exercice courant, « pour quelles
  valeurs f(x) > g(x) ? ») ; (b) la fonction choisie seule.

Tests prévus : unités (lecture des lignes rangées, cases vides, refus, DEG, plusieurs colonnes),
composant (onglet, cases, copie), vu à l'écran téléphone et ordinateur. Revue : `code-reviewer`
Sonnet.

### Message de `registre-reference` : chantier CLOS (#3687, D2, 2026-12-05)

- Plus de session `registre-reference` : toute demande au registre passe par David. Le retrait de
  l'arrondi du registre (Q5, promis après K0) devient un futur chantier séparé, noté par David.
- `pnpm math` passe en entier par la conduite de l'Atelier (`runInput`). Sans écran, les commandes
  d'écran (`simuler`…) répondent « .simuler : seulement dans l'Atelier. ».
- Phrases changées partout (sans « dans l'atelier ») : « « z » n'existe pas. », « a vaut déjà 2 :
  efface a avant. », `.tabuler` d'un nom absent « « f » n’existe pas : définis-la d’abord… »,
  couples / ensembles « ne sont pas encore pris en charge. ». Un test qui asserte une ancienne
  phrase casse au prochain merge de `main` dans une branche.
- `unitsWritten` (`atelier/listing.ts`) : `5[km]` → `5 km`, réutilisable.
- Écart V216 inscrit (`.résoudre 2+2` → phrase de lecture trompeuse).

### Tableau de valeurs — validé (David, 2026-12-05, « je te suis ») et écriture (branche `feat/calculatrice-tableau`)

- **Validé** : Q-TV-1 (a) onglets « Courbe » / « Tableau » ; Q-TV-2 (a) une colonne par fonction
  visible. Les 6 écarts de choix de K11a sont gardés tels quels.
- **Logique** `tableau.ts` (`runTable`) : `.tabulate f de A à B pas S` au registre par fonction
  visible, contexte de « Sur la courbe » (`questionContext`, exportée de `fonctions.ts` avec
  `readParameter` et `TRIGONOMETRY_LATEX`). Une borne seule tapée : l'autre vient du registre
  (`.tabulate f` sans bornes). Une case en DEG avec sin / cos passe par `readParameter`, les
  autres vont telles quelles au registre (refus mot pour mot : « « a » n’a pas de valeur. »).
- **Écart trouvé à l'écriture** : le registre laisse une fraction sans approchée (`1/3`, Q-C8c-1 de
  `registre-reference`). Habillage ici, comme K11a : division posée (`fractionDecimal`, exportée
  de `statistiques.ts`) → `= −0,2` si elle tombe juste, sinon `≈ −0,3333` (4 décimales, comme
  les approchées du registre).
- **Écran** `FonctionsApp.svelte` : onglets, cases Début / Fin / Pas (saisie et clavier de la
  calculatrice), tableau à colonnes égales (`table-fixed`), en-tête collant, image touchée →
  barre de copie exacte / approchée dans une question.
- **Tests** : `tableau.test.ts` (18, rouges avant le module), `fonctions.svelte.test.ts` (+4).
- **Vu à l'écran** (sonde Playwright Chromium, iPhone 13 et ordi 1440, serveur du worktree) :
  f = 1/x et g = x², tableau de −5 à 5, pas 1/2, refus « plus de 10 000 lignes ». Seul 404 : le
  son `plonk.wav` de MathLive, sans rapport.

### Tableau de valeurs — revue (2026-12-05, `code-reviewer` : aucun bloquant)

Corrigés, tests ajoutés (22 unités, 12 composant) :

- Une borne tapée revenait impossible à remettre au défaut (`NaturalField` ne valide pas un champ
  vide) : bouton « Par défaut » dans la saisie d'une borne.
- Un refus effaçait le tableau (contraire à TV-L3) : refus écrit au-dessus, dernier tableau sans
  refus gardé, bornes montrées d'après lui.
- Lecteur d'écran : chaque image dit « f de moins 3 : … » (`speakLatexInFrench`), chaque borne sa
  valeur ; `aria-live` réduit à une phrase (« Tableau de f, g : 11 lignes. »). Onglets : boutons
  `aria-pressed` (le motif `tablist` n'était pas tenu).
- `1 pas 2` dans une case écrivait le pas dans la Fin : « Fin : écris un seul nombre. » (test rouge
  sans la garde, vérifié).
- `startBound` laissait « Remplacer f ? » affiché ; l'image choisie était retenue par indices
  (cacher f décalait la copie) : retenue par fonction et abscisse.
- Approchée d'une petite fraction (1/30000) : `3,333 × 10⁻⁵`, jamais `0,0000`.
- Laissé : la revue disait « 10 000 lignes » faux ; c'est bien la phrase du registre pour un pas
  minuscule (0,001), « 1001 lignes » pour 0 à 1000 pas 1.
- **Coût mesuré** (Mac mini, 200 lignes) : 10 à 85 ms par fonction courante (x² − 3x + 1, sin,
  √x + 1/x) ; **e^x cos x : 2,9 s en RAD, 5,5 s en DEG**, tout dans le registre (image exacte de
  chaque ligne). Le tableau par défaut (11 lignes) reste sous 0,2 s. À dire à David : un défaut
  de performance du registre, pas contourné ici.

### Message de `registre-reference` (close) : sonde calculatrice face à l'Atelier (2026-12-05)

À la demande de David, 54 lignes (Lycée, RAD) : 28 pareilles, 11 refus voulus, **15 suspectes**,
dont certaines sûres : `f'(x) = 3x` lu comme comparaison (« faux ») ; `c(x) = k x` refusé puis
`c(2)` → `2c` ; `A = (0;0)` → « Les listes ne sont pas dans cette calculatrice. » ; `(1 ; 2)` →
« Il manque « ) » ». À confirmer avec le vrai champ : `milieu(A, B)`, unités (`3 km`, `2 h 30 min`),
`\ln x` calculé sans parenthèses, `dériver` seul → phrase d'usage en anglais interne. Constat :
la calc appelle le registre sans la conduite de l'Atelier (dérivée définie, points, objets en
attente). **Reco de `registre-reference`, NON tranchée par David** : sortir la conduite de
`atelier/calcul.ts` dans un module commun et brancher la calc dessus, refus de préréglage
par-dessus. Rien engagé. Script : scratchpad de la session `registre-reference` (`sonde-calc.ts`).

### Brancher la calc sur la conduite de l'Atelier — décidé (David, 2026-12-05, « je valide »)

- Reco de `registre-reference` validée : la conduite de `atelier/calcul.ts` (`runInput`) sort dans
  un module commun, la calc passe par elle, avec ses refus de préréglage par-dessus. **Avant K12.**
- e^x cos x lent au registre : pas inscrit (aucun cas réel) ; à inscrire si un élève le rencontre.
- Étapes : (1) confirmer dans le vrai champ les 7 cas « à confirmer » de la sonde (unités, `milieu`,
  `mediane`, `\ln x`, `u_3`, `dériver` seul) ; (2) phase 0 à David (comportements, découpage,
  complément de l'ADR 0049). Rien codé avant.
- Retour envoyé à la session `registre-reference` (close) le 2026-12-05.
- Script de la sonde copié (scratchpad de cette session, peut disparaître) : à verser dans le
  dépôt (`tests/fixtures/` pour `cas.json`) au premier commit du chantier.

### Les 7 cas « à confirmer », tapés dans le vrai champ (2026-12-05, worktree `calculatrice-conduite`)

Sonde Playwright Chromium (ordi 1440, `/nouvelle-calculatrice`, Lycée, Calculs), frappes au clavier
dans `NaturalField`, LaTeX du champ lu avant ↵. Puis le même LaTeX passé par `calcTextOf` et la
conduite (`runLine` de `pnpm math`). **Tous confirmés suspects, la conduite répond juste à tous** :

| Tapé           | LaTeX du champ                                    | Calculatrice aujourd'hui                                               | Conduite de l'Atelier                                                              |
| -------------- | ------------------------------------------------- | ---------------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| `3 km`         | `3\,km`                                           | `3km` (produit 3·k·m)                                                  | `3 km`                                                                             |
| `3 km en m`    | `3\,\mathrm{km}\,en\,m`                           | `3ekm²n`                                                               | `3 km = 3000 m`                                                                    |
| `2 h 30 min`   | `2\,\mathrm{h}\,30\,\min`                         | « Nombre « 30 » écrit après un facteur… `\cdot` »                      | `2 h 30 min`                                                                       |
| `milieu(A, B)` | `milieu\left(A,\,B\right)`                        | « Fonction inconnue : milieu… écris m*i*l*i*e*u*(…) »                  | `(2 ; 1)` (A, B définis)                                                           |
| `mediane(L)`   | `\operatorname{\mathrm{median}}e\left(L\right)`   | `e²iLadmn`                                                             | « MEDIANE est une fonction de la grille… »                                         |
| `ln x`         | `\ln\,x`                                          | `ln(x)`                                                                | `ln(x)` : **pas d'écart** (le refus de l'Atelier ne vaut que pour le texte `ln x`) |
| `u_3`          | `u_3`                                             | `u₃` renvoyé tel quel, sans refus                                      | `7` (u définie)                                                                    |
| `dériver` seul | ↵ prend la proposition, 2ᵉ ↵ : `\text{dériver}\,` | « Rien à dériver… Forme attendue : .diff <expression>[ ; <variable>] » | « Je n’ai pas su lire cette expression… » (pauvre aussi)                           |

**Constat** : la calculatrice partage déjà la mémoire (`NameMemory = ObjectMemory`) et la lecture
du champ (`calcTextOf`) avec l'Atelier. Seule la conduite diffère : `runCalculsLine` appelle
`registry.executeTyped` en direct, sans `measureLine` (grandeurs), ni les gardes de la conduite
(`f'(x) = …`, points, objets en attente). Sur les 54 lignes de la sonde, avec le LaTeX de la
sonde : les écarts sûrs de `registre-reference` se retrouvent (`f'(x) = 3x` → « faux », `c(2)` →
`2c` après le refus de `c(x) = kx`, `A = (0;0)` → « Les listes… », `(1 ; 2)` → « Il manque « ) » »).

Le LaTeX que la conduite rend est déjà celui de la calc (`.factoriser x^2-1` →
`\left( x - 1 \right) \left( x + 1 \right)`, `2/3+1/4` → `\dfrac{11}{12}`). Deux différences :
l'approchée (`≈ 0,9167`, 4 décimales, contre `≈ 0,9166667`, 7 chiffres significatifs, décidé), et
`.limite` qui rend toute l'égalité (`lim… = +∞`) au lieu de `+∞`. Autres applications : Fonctions
(3 appels), Tableau (1), Statistiques (2) appellent aussi `executeTyped` en direct.

Scripts de la sonde : `sonde-calc.ts`, `sonde-branche.ts`, `champ.mjs` (navigateur), `cas.json`,
`vrai.json`, dans le scratchpad de cette session ; versés au premier commit de code (`cas.json` →
`tests/fixtures/calculatrice/`).

### Brancher la calc — phase 0 (2026-12-05, À VALIDER par David)

**Ce qui change pour l'élève** : chaque ligne de Calculs reçoit la réponse de l'Atelier. La calc
garde par-dessus ce qui lui est propre, **avant** la conduite : refus du préréglage (commandes,
écritures du collège), genres qu'elle ne garde pas (points, listes, grandeurs, suites, morceaux,
ensembles « sur »), 30 noms au plus, « Remplacer f ? » (décision 32), rien de gardé si la
définition attend un nom (Q-K7-4), `Ans`. Et **après** : son habillage (`= 0,5`, `≈`, virgule,
7 chiffres significatifs).

**Comportements**

- _Nominal_ — `2/3+1/4` → `11/12 ≈ 0,9166667` (inchangé) ; `3 km en m` → `3 km = 3000 m` (Q-B1) ;
  `f(x) = x² − 3x` puis `f(2)` → `−2` (inchangé) ; `.dériver x^3` → `3x²` (inchangé).
- _Limite_ — `f'(x) = 3x` → « f′ est la dérivée de f : elle se calcule, elle ne se définit pas… »
  (au lieu de « faux ») ; `c(x) = kx` refusé (Q-K7-4, inchangé), puis `c(2)` → « « c » n’est pas
  définie… » (au lieu de `2c`) ; `ln x` tapé au clavier → `ln(x)` (inchangé).
- _Erreur_ — `A = (0;0)` → « Les points ne sont pas dans cette calculatrice. » (au lieu de « Les
  listes… ») ; `milieu(A, B)` → la même phrase (au lieu de la liste des fonctions en anglais) ;
  `mediane(L)` → « La médiane se calcule dans l’application Statistiques. » (Q-B4) ; `u_3` →
  « Les suites ne sont pas encore dans cette calculatrice. » ; `dériver` seul → « Rien à dériver :
  écris une expression après « dériver », comme dériver x^3. », **la même phrase dans l'Atelier et
  `pnpm math`** (une seule réponse par question, ADR 0049).

**Questions**

- **Q-B1 — Les unités dans un calcul.** Aujourd'hui `3 km en m` donne un non-sens. Branchée, la calc
  répondrait `3 km = 3000 m`, et `2 h 30 min + 45 min` → `3 h 15 min`. Les **garder** sous un nom
  (`d = 5 km`) reste refusé (K7). Reco : (a) accepter les unités dans un calcul, collège et lycée ;
  (b) les refuser (« Les grandeurs ne sont pas dans cette calculatrice. »).
- **Q-B2 — Les commandes qui rendent une égalité.** `.limite 1/x en 0+` : la calc écrit `+∞`,
  l'Atelier `lim (x→0+) 1/x = +∞`. Reco : (a) prendre la réponse de l'Atelier telle quelle (une
  seule réponse) ; (b) garder `+∞` seul.
- **Q-B3 — Le « Comment ? » des commandes.** L'Atelier montre les étapes (`.limite` en a 3). Reco :
  (a) pas d'étapes dans la calc pour l'instant (petit écran, rien de demandé) ; (b) un bouton
  « Comment ? » sous la réponse.
- **Q-B4 — Les mots de l'Atelier dans les refus.** « MEDIANE est une fonction de la grille (onglet
  Données)… » parle d'un écran que la calc n'a pas. Reco : (a) la calc refuse avant, avec sa
  phrase (« … dans l’application Statistiques. ») ; (b) phrase de l'Atelier telle quelle.

**Découpage** (une PR = une session) :

0. **Avant B1 — extraction de la conduite** dans un module commun, sans changer aucune réponse :
   chantier `conduite-commune` de la session `registre-reference` (sa phase 0 à David, sa PR).
   Elle dira la forme du module, son nom et ce que la calc devra fournir (l'équivalent de
   `CalcHolder`). B1 attend cette PR ; ce chantier ne fait pas l'extraction.
1. **B1 — Calculs** passe par la conduite (`runInput` sur un `CalcHolder` de la mémoire de la calc,
   comme `pnpm math`), gardes avant, habillage après ; phrase de `dériver` seul corrigée pour tous ;
   test de non-régression : les 54 lignes de la sonde (LaTeX du vrai champ, en fixture), réponse de
   la calc = celle de `runInput` d'un `new Atelier()`, sauf les refus de préréglage listés ;
   complément de l'ADR 0049 (« la calculatrice n'appelle plus le registre en direct : elle passe
   par la conduite, ses refus avant »). Revue : `code-reviewer` Opus (correction des réponses).
2. **B2 — Fonctions, Tableau, Statistiques** : leurs 6 appels au registre passent par la conduite.
3. Puis **K12**.

**Technique, sans question** : la conduite rend l'approchée à 4 décimales ; pour garder les
7 chiffres de la calc, B1 relit l'arbre du résultat (`ast`) au lieu de la chaîne. À vérifier au
code ; si ce n'est pas possible sans toucher la conduite, je reviens avant d'écrire.

### Phase 0 du branchement — validée (David, 2026-12-05, « je suis tes recos »)

- **Q-B1 (a)** : les unités sont acceptées dans un calcul, au collège et au lycée (`3 km en m` →
  `3 km = 3000 m`). Les garder sous un nom (`d = 5 km`) reste refusé (K7).
- **Q-B2 (a)** : la réponse de l'Atelier telle quelle (`.limite` → `lim… = +∞`).
- **Q-B3 (a)** : pas d'étapes « Comment ? » dans la calculatrice pour l'instant.
- **Q-B4 (a)** : la calculatrice refuse avant, avec sa phrase (`mediane(L)` → « La médiane se
  calcule dans l’application Statistiques. »).
- Découpage gardé : extraction (`conduite-commune`, session `registre-reference`), puis B1
  (Calculs), B2 (Fonctions, Tableau, Statistiques), puis K12. La phrase de `dériver` seul est une
  question de la phase 0 de `conduite-commune`.

### Message de `registre-reference` : `conduite-commune` mergée (#3695, 2026-12-05) — B1 peut partir

- `#lib/conduite/line.ts` : `runInput` (ex-`atelier/calcul.ts`), `CalcResult`, `LineSession`.
- `#lib/conduite/bare-holder.ts` : `bareHolderOf(memory)` → session `{ atelier: bareHolderOf(mémoire), engine }`.
- **Besoin 1** → `previewInput(session, ligne)` (fonction à part) : `{kind:'definition', plan}`
  (`plan.existing` = l'objet remplacé, pour « Remplacer f ? ») ; `{kind:'ranger'}` (point, courbe,
  premier terme, loi, `.décimal`… : lancer la ligne pour de vrai) ; `{kind:'reponse', result}`
  (mot pour mot le vrai passage, sans dernière réponse retenue). Rien n'est rangé. Q-K7-4 et un
  refus du rangement ne se lisent qu'au vrai passage : **garder le retour en arrière actuel**.
- **Besoin 2** → `LineSession.fullPrecision: true` : les lignes `calcul` portent `fullDecimal` /
  `fullDecimalExact` (ce que lit `dressed`). Pas encore les commandes : à ajouter en B1 si besoin.
  Ligne « ≈ » (valeur approchée citée) : `fullDecimalExact` = false.
- Phrase de `dériver` seul : écart **V217** au registre, hors B1.
- Doc : `docs/systeme/conduite.md`.

### B1 — écriture (2026-12-05, branche `feat/calculatrice-conduite`)

- `calculs.ts` : `runLine` passe par la conduite. Session `lineSessionOf` = `bareHolderOf(mémoire)`,
  `fullPrecision`, `readContext` (unité d'angle). Refus de la calc **avant** (inchangés, plus
  `elsewhereRefusal` : grille → Statistiques, géométrie → « Les points… », `u_3` → suites) ;
  aperçu (`previewInput`) : `ranger` → « Cette ligne ne se garde pas dans cette calculatrice. » ;
  `reponse` → **relancée par `runInput`** (l'aperçu d'une conversion ne retient pas la dernière
  réponse : écart **L149**). Habillage **après** (`outcomeOf`, `dressed` sur un type étroit
  `Answered`).
- Définitions (`defineLine`) : `keepRefusal` (genres, grandeurs, 30 noms ; point avant liste) →
  aperçu (`plan.existing` → `confirmOf`, décision 32) → `runInput` range → `undoUnready` (Q-K7-4).
  `defineName` retiré ; `restoreNames` garde le geste commun en direct.
- Conduite : `LineSession.readContext` (appliqué dans `calculate`) ; `fullDecimal` en LaTeX avec la
  virgule (`resultWithDecimalComma`), comme la porte du registre.
- `grid-functions.ts` : `gridFunctionNameIn` (extrait de `gridFunctionCalledIn`).
- Tests : `calculs-conduite.test.ts` (33) — phase 0 nominal / limite / erreur, et non-régression des
  lignes de la sonde contre `runInput` d'un `new Atelier()` (liste `DIFFERENCES` des refus voulus) ;
  **rouges sans le branchement (21)**. Q-B2 : test de `limite` mis à jour.
- Vu dans le vrai champ (Chromium, `champ.mjs`) : `2/3+1/4`, `3 km en m` → `3 km = 3000 m`,
  `2 h 30 min`, `f(2)` → −2, `A = (0;0)`, `milieu(A, B)` → points, `u_3` → suites, `1/0`.
  **Écart trouvé** : `f'(x) = 3x` tapé au clavier → « faux », dans l'Atelier aussi : le champ écrit
  `f^{\prime}`, que `calcTextOf` ne lit pas (écart **V218**, au registre ; la calc dit la même chose
  que l'Atelier).
- **Écart avec la phase 0, à reposer à David** : `c(2)` après le refus de `c(x) = kx` répond `2c`,
  pas « « c » n'est pas définie ». La phase 0 le promettait d'après une mémoire où c était « en
  attente » ; sans c, l'Atelier répond `2c` lui aussi (un produit). Pas de règle inventée.

### B1 — revue (2026-12-05, `code-reviewer` Opus : « à corriger », un bloquant)

- **Bloquant corrigé** : en DEG, une commande qui cite un nom (`intégrer f de 0 à 90`, `dériver f`,
  `évaluer`, `simplifier f(60)`, `tabuler f`, `limite g(x)/x`, une valeur `a = sin(30)`) lisait le
  corps en radians : les remplacements de noms de la conduite lisaient le contexte brut. Toutes
  les lectures passent par `sessionContextOf` (`readContext`), `.tabuler` aussi. Tests rouges
  sans le correctif.
- **Corrigé** : une erreur de lecture (`2+`, `\sqrt{}`) montrée en réponse → refus (calcul sans
  LaTeX ni arbre) ; la sonde distingue maintenant réponse et refus. `3 km` montré « 3 km = 3 km »
  → la grandeur seule (`withUnitsWritten`). `v_{max}` pris pour un terme de suite → motif borné
  aux indices numériques et `n±k`. Garde `plan.kind` (valeur ou fonction) avant de ranger.
- **Laissé, sans effet visible** : la relance par `runInput` écrit la dernière réponse de la
  mémoire (un second « Ans » caché que la calc ne lit pas) ; la passer en `quiet` casserait les
  conversions (L149).

### B2 — question avant d'écrire (2026-12-06, worktree `calculatrice-b2`)

Constat au code : des 6 appels, la plupart ne sont pas des lignes tapées mais des **questions
posées par l'application** (`.tangent f(x) en a`, `.integrate`, `.variations`, `.tabulate`, la
ligne des statistiques). Elles lisent des champs rangés du registre (`points`, `tabulation`,
`quantities`, `frequencyRows`, `integral`) que la conduite ne rend pas (`CalcResult`). **L'Atelier
lui-même pose ces questions au registre en direct** (`grapheur/registry-questions.ts`,
`atelier/tabulate.ts`, C10). Ce qui est tapé par l'élève : les cases k, a, b, les bornes du
tableau, les cases de la grille de Statistiques.

**Q-B2-1** posée à David : (a) les valeurs tapées passent par la conduite, les questions de
l'application restent au registre en direct, comme dans l'Atelier (reco) ; (b) tout par la
conduite, en lui faisant rendre les champs rangés (deux chemins pour la même question dans
l'Atelier et la calc). Rien codé.

**Réponses de David (2026-12-06, « je suis tes recos »)** : Q-B2-1 (a) ; `c(2)` après le refus de
`c(x) = kx` → `2c`, comme l'Atelier (a).

### B2 — écriture (2026-12-06, branche `feat/calculatrice-b2`)

- `calculs.ts` : `readValue(text, engine, memory, angleUnit)` → `value` (LaTeX, texte, `fullDecimal`)
  / `refused` (phrase du calcul, sans « Erreur de calcul : ») / `not-a-value` (point, construction,
  terme de suite — `elsewhereRefusal` —, commande, définition, ce qui rangerait). Par
  `previewInput` : rien n'est rangé.
- `fonctions.ts` : `readParameter` (cases k, a, b ; bornes de Tableau par `boundText`) passe par
  `readValue`. `statistiques.ts` : `unreadableCell` aussi. Restent au registre en direct : `.tangent`,
  `.integrate`, `.variations`, `.tabulate`, la ligne des statistiques, `dressCoordinate`.
- Visible : `(1;2)` dans une case → « a doit être un nombre. » (avant : « Il manque « ) » ») ;
  `x=2` → « « x » est réservé… » (avant : « doit être un nombre »). Le reste identique (revue :
  ~100 entrées comparées, rad et deg).
- Tests : `valeurs-conduite.test.ts` (10), **7 rouges sans B2**. Doc : `calculatrice.md`,
  `conduite.md`, complément de l'ADR 0049 (précision du 2026-12-06).
- Revue `code-reviewer` : aucun bloquant, rien à corriger. Observation hors périmètre :
  `runStatistics` laisse remonter `SecurityError` (profondeur > 100), déjà sur `main`.
- Écran : script Playwright (Chromium) pas allé au-delà de l'accueil (bouton « Fonctions » non
  trouvé, 3 essais) ; le chemin d'affichage d'un refus de case n'a pas changé.

### K12 — Probabilités : phase 0 (2026-12-06, worktree `calculatrice-k12`, À VALIDER par David)

**Sonde** (calc et `runInput` d'un `new Atelier()`, mêmes lignes) :

- Déjà juste dans Calculs : `5!` → 120, `3 parmi 10` → 120, `\binom{10}{3}` → 120.
- Au registre, prêt : `.binomiale X 10 0,3` (loi, tableau, bâtons, E, V, σ, seuil), puis
  `P(X ⩽ 4)`, `P(X = 5)`, `P(X ⩾ 3)`, `P(2 ⩽ X ⩽ 5)` ; `.geometrique Y 0,2` de même. Dans la calc
  aujourd'hui : « « binomiale » n'est pas dans cette calculatrice » (pas d'application).
- Le registre écrit les probabilités à **3 décimales** (`P(X ⩽ 4) ≈ 0,850`).
- **Manque au registre** : la variable aléatoire donnée par un tableau (valeurs, probabilités).
  Le calcul existe pour le bloc ```loi (`statistics/random-variable.ts` : E, V, σ, refus si la
  somme ≠ 1), mais aucune commande ne le pose.
- Écart vu : `C(10;3)` → la calc dit « Les points ne sont pas dans cette calculatrice. »,
  l'Atelier dit mieux « … pour une combinaison, écris 3 parmi 10. ».

**Comportements proposés**

- _Nominal_ — Lycée, tuile Probabilités : on choisit Binomiale ou Géométrique, on remplit n et p
  (ou p), et on lit d'office le tableau de la loi, les bâtons, E, V, σ. Une case « Question »
  prend `P(X ⩽ 4)`, `P(X = 5)`, `P(X ⩾ 3)`, `P(2 ⩽ X ⩽ 5)` → `P(X ⩽ 4) ≈ 0,8497317`. Une case
  « Seuil » prend 0,95 → plus petit k tel que P(X ⩽ k) ⩾ 0,95.
- _Nominal_ — Troisième choix « Tableau » : une grille Valeur | Probabilité (comme Statistiques) →
  E(X), V(X), σ(X), exactes quand elles le sont (`E(X) = 21/10 = 2,1`).
- _Limite_ — p = 0 ou 1, n = 0, n très grand : réponse ou refus du registre, mot pour mot. Somme
  des probabilités du tableau ≠ 1 → « La somme des probabilités fait 11/10, pas 1. ».
- _Erreur_ — case vide ou non numérique → la case marquée, « Écris un nombre. » (comme B2).
- Collège : pas de Probabilités (décision 11), inchangé.

**Questions**

- **Q-K12-1 — Combien de chiffres pour une probabilité ?** Le registre écrit `≈ 0,850` ; un
  exercice qui demande « arrondir à 10⁻⁴ » ne se fait pas avec ça. (a) 7 chiffres significatifs,
  comme tout le reste de la calc : `P(X ⩽ 4) ≈ 0,8497317` ; le registre rend la valeur entière
  aux commandes de loi (`fullPrecision`, déjà là pour les calculs) (reco) ; (b) 3 décimales,
  la réponse de l'Atelier telle quelle.
- **Q-K12-2 — Qui écrit la commande du tableau ?** `registre-reference` est close. (a) Ce chantier
  l'écrit (K12b) : une commande `.loi X 1 ; 2 ; 3 : 0,2 ; 0,5 ; 0,3` au registre, même calcul que
  le bloc ```loi, donc la même réponse dans l'Atelier, `pnpm math` et la calc (reco) ; (b) une
  autre session s'en charge, K12b l'attend.
- **Q-K12-3 — Où vont les touches n! et « k parmi n » ?** Le clavier ne montre que les touches de
  l'application ouverte, et un calcul comme `3 parmi 10 × 0,3³ × 0,7⁷` se tape dans Calculs.
  (a) Dans Calculs du lycée, rangées dans « Outils › Probabilités » (reco) ; (b) seulement dans
  l'application Probabilités.

**Découpage** (une PR = une session) :

1. **K12a — Binomiale et géométrique** : tuile Probabilités prête, écran des deux lois,
   questions et seuil par les commandes du registre (questions de l'application en direct,
   comme B2 ; valeurs des cases par `readValue`), touches n! et parmi, phrase de `C(10;3)`.
2. **K12b — Tableau** : commande `.loi` au registre (si Q-K12-2 (a)), puis la grille.

Revue : `code-reviewer` Opus (correction des réponses). Écran : `pnpm voir` + Claude dans Chrome.

**Réponses de David (2026-12-06)** : phase 0 de K12 **validée**. **Q-K12-1 (a)** 7 chiffres
significatifs (`P(X ⩽ 4) ≈ 0,8497317`) ; **Q-K12-2 (a)** ce chantier écrit la commande `.loi` au
registre (K12b) ; **Q-K12-3 (a)** touches n! et parmi dans Calculs du lycée, « Outils ›
Probabilités ».

### K12a — écriture (2026-12-06, branche `feat/calculatrice-k12`)

- **Registre** : `LawScene.indicatorValues` (binomiale, géométrique) : la valeur sans arrondi de
  chaque ligne du dessin (fraction exacte et flottant ; flottant seul au-delà de 400 chiffres :
  réduire G(p) à 14 chiffres, k = 999, coûtait 1 s, test de vitesse de `geometric.test.ts`).
  `lawQuantities(indicators, values)` les met dans `value` et `fraction` ; `lawEvent`,
  `lawMoment`, `lawQueries` les rendent aussi. Le texte du dessin ne change pas (3 décimales).
- **Conduite** : avec `fullPrecision`, une ligne de loi et `P(X ⩽ 3)` portent `quantities`.
- **Calc** : `quantities.ts` (sorti de `statistiques.ts` : `fractionDecimal`, `shownQuantity`,
  `plainDecimal`, plus `dressLawLines`). Calculs : `binomiale` / `géométrique` passent pour de vrai
  (la loi est retenue, pas gardée au rechargement), lignes à 7 chiffres, refus sans loi et usage
  sans point dits par la calc, `C(10;3)` → « écris 3 parmi 10 ». Outils › Probabilités (lycée) :
  n!, k parmi n. Application : `probabilites.ts` + `ProbabilitesApp.svelte` (cases boutons comme
  Début / Fin / Pas, modèles à trous de la question, réponse et k copiables), coquille et panneau
  d'une question, état gardé (Zod, liste blanche).
- Tests : `probabilites.test.ts` (18), `calculs-k12.test.ts` (6), `probabilites.svelte.test.ts`
  (5), clavier, état, registre (`lois-au-registre.test.ts` : 4 neufs, 2 mis à jour). Rouges sur
  `main` : la sonde du début (binomiale refusée, `P(X = 10) ≈ 0,000`, `C(10;3)` → points).
- Écran vu (Playwright Chromium, téléphone 390 et ordi 1440, script du scratchpad) : loi,
  saisie avec modèles, réponse, géométrique ; aucune erreur de console. Trouvé : « Effacer »
  doublait la touche ⌫ du clavier → « Vider la case ».
- Laissé, à dire à David : le tableau de la loi garde les 3 décimales du dessin (les valeurs
  à 7 chiffres sont dans les lignes) ; une loi tapée dans Calculs se perd au rechargement.

### K12a — revue (2026-12-06, `code-reviewer` Opus : « à corriger », aucun bloquant)

- Alignement `indicators` ↔ `indicatorValues` vérifié cas par cas : rien.
- **Corrigé** : la probabilité de l'intervalle restait à 3 décimales dans Calculs (l'étiquette `a`
  déplaçait la recherche de `dressLawLines` : les grandeurs exactes ne la déplacent plus) ; le
  refus « X n'a pas de loi » conseillait `binomiale` dans une question sans Probabilités (il lit
  maintenant les applications de la question) ; la saisie de n restait ouverte après
  « Géométrique » ; seuil et intervalle de la binomiale calculés une fois (`IndicatorLines`) ;
  `switch` exhaustif dans `momentValues`. Tests ajoutés.
- **Inscrit** : L151 (une ligne de loi avec une option à comparaison tapée au champ,
  `binomiale X 10 0,3 ; P(X\le4)`, est refusée — Atelier aussi : écart du registre).
- **Laissé** (observations) : une probabilité sous 10⁻³⁰⁸ (B(1000 ; 0,3), P(X = 1000)) s'écrit 0
  (cas exotique) ; dans la case Question, le refus du registre garde son préfixe
  « probabilités : » et `\mid` (conditionnelle) n'est pas lu (la phase 0 ne la promettait pas).

### K12b — écriture (2026-12-06, branche `feat/calculatrice-k12b`)

- **Registre** : `.distribution` (alias `loi`, `atelier/commands.ts`) dans `law-commands.ts` :
  `X v1 ; v2 : p1 ; p2` → bloc ```loi `X = …`, `P = …`, E, V, σ (même `randomVariable` que les
  fiches) ; valeurs calculées par `valueOf` (`a`, `1-0,4`, `1/3`), refus du bloc mot pour mot
  (somme ≠ 1, valeur en double, 12 valeurs au plus) ; case vide, « ? », minuscule, saut de ligne
  refusés. Tête retenue sur deux lignes ; `E(X)` la relit, `P(X ⩽ a)` refusé (« additionne les
  probabilités des valeurs voulues ») ; V202 dit la loi en français (`lawHeadSentence`).
  `indicatorValues` aussi pour la loi finie (E, V, σ sans arrondi). Refus « sans loi » cite `.loi`.
- **Calc** : `loi` acceptée dans Calculs avec Probabilités ; Probabilités › Tableau : grille
  Valeur | Probabilité (12 lignes), « Calculer » → phrase + E, V, σ copiables (`runTableLaw`),
  case marquée ; grille gardée (`rows`, Zod). `CalculatorGrid.svelte` sortie de StatistiquesApp.
- Corpus : `refus-01` (`.foo`) propose maintenant `.loi` (suggestion la plus proche).
- Écran vu (Playwright Chromium, 390 et 1440) : tableau, calcul, somme ≠ 1 ; Statistiques
  inchangée ; aucune erreur de console.

### K12b — revue (2026-12-06, `code-reviewer` Opus : prête, deux mineurs)

- **Corrigé** : `.loi P …` (bloc lisait deux lignes P) → refus clair ; pourcentages acceptés
  dans la colonne Probabilité de la grille (`25 %`), comme la commande.
- **Vu sans dégât** : injection (commande, `valueOf`, grille), alignement des valeurs, tête sur
  deux lignes (mémoire, annulation), refactor de la grille équivalent.
- **Laissé** (à dire à David) : E = 5/3 copiable seulement en valeur approchée (comme K12a) ; une
  case `\sqrt{2}` n'est pas marquée (la phrase du registre est dite) ; recopier la phrase
  « X prend les valeurs … » ne redéfinit pas la loi.

### K12c — phase 0 (2026-12-06, recos et comportements VALIDÉS par David : « je valide », deux fois)

Deux recos validées : (1) `P(X ⩽ a)` pour une loi donnée par un tableau, calculé par le bloc
```loi lui-même (fiches, Atelier, `pnpm math`, calc : un seul calcul) ; (2) la fraction copiable
quand elle est courte (dénominateur de 6 chiffres au plus), lois binomiale, géométrique, tableau.

**Comportements proposés**

- _Nominal_ — bloc / registre : `.loi X 0 ; 1 ; 2 ; 3 : 0,1 ; 0,4 ; 0,3 ; 0,2` puis
  `P(X ⩾ 2)` → `P(X ⩾ 2) = 1/2 = 0,5` (somme exacte des probabilités des valeurs voulues,
  écrite comme E(X)). Formes : `P(X = a)`, `P(X ⩽ a)`, `P(X < a)`, `P(X ⩾ a)`, `P(X > a)`,
  `P(a ⩽ X ⩽ b)` (et `<` des deux côtés). Dans une fiche : `probabilités: P(X ⩾ 2)` accepté
  pour un bloc `X = … / P = …`.
- _Nominal_ — calc, Probabilités › Tableau : une case « Question » sous la grille (modèles à
  trous P(X = ▢), P(X ⩽ ▢), P(X ⩾ ▢), P(▢ ⩽ X ⩽ ▢)) ; « Calculer » donne aussi la réponse,
  copiable. Calculs : `loi …` puis `P(X ⩾ 2)` répond de même.
- _Nominal_ — copie : E = 5/3 → deux boutons, « exacte » (`\frac{5}{3}`) et « approchée »
  (1,666667) ; une valeur décimale exacte (2,1) garde un seul bouton, comme aujourd'hui.
- _Limite_ — `P(X = 5)` avec 5 hors des valeurs → `P(X = 5) = 0` ; événement qui prend tout →
  `= 1`. Fraction au dénominateur de plus de 6 chiffres (B(10 ; 0,3), P(X = 10)) → seulement
  « approchée ». σ irrationnel → seulement « approchée ».
- _Erreur_ — `P(X > 2 | X > 0)` (conditionnelle) et `P(|X − 1| ⩽ 1)` pour un tableau → refus
  qui dit les formes prises en charge ; case Question mal écrite → marquée, « Écris une
  probabilité, comme P(X ⩽ 4). » (comme K12a).

**Découpage** : une PR, K12c (bloc + registre + calc). Revue `code-reviewer` Opus (correction
des réponses). Écran : Playwright Chromium + Claude dans Chrome.

### K12c — écriture (2026-12-06, branche `feat/calculatrice-k12c`)

- **Bloc** : `probabilités:` accepté pour une loi `X = … / P = …` (`parseTableQuery`, type
  `TableQuery` : bornes telles qu'écrites, strictes ou non) ; la scène additionne en fractions les
  probabilités des valeurs voulues (`tableQueryLines`), ligne écrite comme E(X)
  (`exactWithDecimal`, exporté de `statistics/format.ts`), valeur sans arrondi dans
  `indicatorValues`. Refus : « sachant que », valeur absolue, `P(2X ⩽ 3)` → « pour une loi donnée
  par un tableau, écrire P(X = a), P(X ⩽ a), P(X ⩾ a) ou P(a ⩽ X ⩽ b) » ; probabilité « ? » →
  refus. Catalogue des blocs mis à jour.
- **Registre** : `.loi X … : … ; P(X ⩾ 2) ; P(X = 1)` (les pièces qui commencent par `P(` après
  les probabilités ; une autre pièce après elles → l'usage) ; `P(X ⩽ 2)` tapé ensuite passe par
  le bloc (le refus « additionne… » a disparu ; pour une tête de tableau, le bloc dit lui-même les
  formes). Dans la commande, le refus garde le préfixe « probabilités : » (comme `.binomiale`).
- **Calc** : `runTableLaw(rows, settings, question)` pose la question avec la loi ; refus de la
  question → `field: 'question'` (retrouvé en relançant la loi seule), préfixe ôté (aussi pour la
  binomiale, laissé par la revue de K12a). Écran : case Question sous la réponse ; la toucher
  remplace la grille par la saisie et ses modèles ; une loi déjà calculée suit la question validée
  ou vidée. Copie : fraction courte (dénominateur ⩽ 999 999) → « exacte » `\frac{…}{…}` +
  « approchée » ; décimale exacte → un bouton (lois binomiale, géométrique, tableau).
- Tests : `loi-tableau-probabilites.test.ts` (20, bloc), `loi-tableau-registre.test.ts` (+8),
  `probabilites-tableau.test.ts` (+11), `probabilites.test.ts` (+3), `calculs-k12b.test.ts` (+1,
  1 mis à jour), `probabilites.svelte.test.ts` (+3) ; `binomial.test.ts` mis à jour (`arrondi:`
  au lieu de `probabilités:` pour le refus d'une loi écrite à la main). 41 rouges sur `main`.

### K12c — revue (2026-12-06, `code-reviewer` Opus : « à corriger », sommes justes)

- **Corrigé** : garde de doc (`ubumark.md` mise à jour ; `utilitaires-et-demos.md` : `Doc-inchangée`) ;
  une borne trop longue pour les fractions comptait comme absente (`P(X = 99…9)` → 1) → refusée ;
  une borne en fraction (`P(X ⩽ 1/2)`) → « écrire la borne en décimal » ; `probabilités:` vide
  avec « ? » ne déclenche plus de refus ; la loi de la grille déjà calculée suit une question
  changée depuis une autre loi (question commune aux trois).
- **Vu sans dégât** : sommes (bornes strictes, négatifs, décimaux, `0,50`), alignement
  `indicators` / `indicatorValues` / `lawQuantities` avec E, V, σ, simulation inchangée,
  binomiale inchangée, injections (« ; », saut de ligne, `|`).
- Écran vu (Playwright Chromium, 390 et 1440) : grille, Calculer, case Question → saisie et
  modèles à la place de la grille, ↵ → `P(X ⩾ 2) = 1/2 = 0,5` ; aucune erreur de console.

### K11b — phase 0 : Statistiques à deux variables, V188 compris (2026-12-06, À VALIDER par David)

Worktree `ubumaths-wt-calculatrice-k11b`, branche `feat/calculatrice-k11b`. V188 n'attend plus
personne : `registre-reference` est clos sans l'avoir fait, l'écart est rangé chez nous
(`ecarts-lots.md`).

**Sonde** (`pnpm math`) :

- `.ajustement 1 ; 2 ; 3 ; 4 ; 5 ; 6 : 12 ; 15 ; 19 ; 22 ; 27 ; 30 ; x = 8 ; y = 40` →
  `y = 3,686x + 7,933`, a, b, G(3,5 ; 20,833), r ≈ 0,998, « Pour x = 8 : y ≈ 37,419
  (extrapolation) », « Pour y = 40 : x ≈ 8,700 (extrapolation) ». Rangés (`quantities`) : a, b,
  G, r, avec `fraction` (a = 129/35) ; **pas les prévisions** (V188).
- 2 points acceptés ; abscisses toutes égales refusées (« regression impossible ») ; pente nulle
  et `y = 5` : « tout x convient » ; décimaux et fractions lus. Au plus 100 points, 20 prévisions
  (`STAT_CHART_LIMITS`).
- Changement de variable (`; z = ln(y)`) : rangés sous les mêmes noms qu'en affine
  (« Coefficient directeur a »), rien ne dit que c'est la droite en z (V188).
- Le dessin existe : bloc ```nuage (`ajustement: affine`, `indicateurs: point moyen ; équation ;
r`, `prévoir: x = 7`), qui calcule avec les mêmes fonctions que le registre
  (`ubumark/utils/scatter-lines.ts`).

**Comportements proposés** :

- **K11b-N1** Lycée seulement (décision 11) : en haut de Statistiques, deux boutons « Une
  variable » / « Deux variables », comme « Courbe » / « Tableau » de Fonctions. Collège : rien ne
  change.
- **K11b-N2** Saisie : la même grille que K11a, colonnes « x | y », mêmes touches (décision 27),
  ↵ ouvre le Résumé. La grille fabrique la ligne `.ajustement …` envoyée au registre. Gardée à
  part de la grille à une variable (on passe de l'une à l'autre sans rien perdre), 100 lignes.
- **K11b-N3** Résumé : équation de la droite, a, b, point moyen G (deux lignes : x̄ et ȳ),
  r ; chaque ligne se copie dans la réponse (décision 7). Sous le Résumé : le nuage, la droite et
  G (bloc ```nuage).
- **K11b-N4** Case « Prévoir » sous le Résumé (décision 16 : interpoler, extrapoler) : on tape
  un x, la calculatrice répond `y ≈ 37,41905` et dit « extrapolation » ou « interpolation » ; le
  point se place sur le nuage ; copiable.
- **K11b-N5** `ajustement …` tapé dans Calculs marche déjà au lycée (K11a, écart de choix 4) :
  rien à faire.
- **K11b-L1** Pente nulle : la droite horizontale ; prévoir un y → « tout x convient » ou « aucun
  x », mot pour mot du registre.
- **K11b-E1** Case non numérique → marquée, « Écris un nombre » (comme K11a) ; une ligne avec x
  sans y (ou l'inverse) → marquée ; abscisses toutes égales, moins de 2 points → refus du
  registre mot pour mot.
- **K11b-V188** Au registre (petit ajout, dans cette PR) : chaque prévision rangée comme une
  grandeur (« y pour x = 8 », exacte avec `fraction` en affine, plus « interpolation » ou
  « extrapolation ») ; avec un changement de variable, les noms disent la droite :
  « Coefficient directeur a de z = ax + b ». Pas d'écran pour le changement de variable
  (décision 16 : plus tard, sur modèle réel).

**Questions** :

- **Q-K11b-1 — Prévoir dans les deux sens ?** Exemple : ventes y selon l'année x. (a) x → y
  seulement, comme le dit la décision 16 (« quelles ventes en x = 8 ? ») ; (b) aussi y → x
  (« en quelle année les ventes atteindront 40 ? »), que le registre sait déjà faire (reco : la
  question est aussi courante que l'autre dans les sujets, et les calculatrices du commerce font
  les deux).
- **Q-K11b-2 — Comment écrire a, b et l'équation ?** Exemple : a = 129/35. (a) comme le Résumé
  de K11a : décimale seule, 7 chiffres, `=` si elle tombe juste : `a ≈ 3,685714`,
  `y ≈ 3,685714x + 7,933333` (reco : même règle partout dans Statistiques, Q-K11-1) ; (b)
  arrondies au millième comme le registre : `y = 3,686x + 7,933`, 7 chiffres seulement dans la
  copie.

Tests prévus : registre (prévisions rangées, noms en z, rouges avant), unités (grille → ligne
`.ajustement`, Résumé, prévision, refus), composant (bascule, copie), stockage ; vu à l'écran
téléphone et ordinateur. Revue : `code-reviewer` Sonnet (le registre touché est
`web-repl-engine`, pas mathAST).

**Réponse de David (2026-12-06, « je te suis »)** : phase 0 de K11b **validée** ; **Q-K11b-1 (b)**
prévoir dans les deux sens (x → y et y → x) ; **Q-K11b-2 (a)** a, b et l'équation en décimale
seule, 7 chiffres, `=` si elle tombe juste.

### K11b — écriture (2026-12-06, branche `feat/calculatrice-k11b`)

- **V188 au registre** : `.linreg` range ses prévisions (`predictions`, `AnswerPrediction` :
  `axis`, `given`, `result` en grandeur `predictedY` / `predictedX`, exacte en affine, `null`
  sans valeur, `interpolation`, `sentence`) ; `exactPredictionLines` / `changedPredictionLines`
  rendent leurs `outcomes` ; la porte met la virgule ; avec un changement de variable, les noms
  disent la droite (« Coefficient directeur a de z = ax + b », « … du nuage (x ; z) »).
  Tests rouges avant : `series-avec-valeurs.test.ts` (+6). V188 clos au registre des écarts.
- **Calculatrice** : `deux-variables.ts` (`fitLineOf` → `.linreg …`, nom interne : `.ajustement`
  est refusé par le registre direct ; `runFit`, `equationOf`, `chartOf` = bloc ```nuage avec
  `prévoir:`), `StatistiquesDeuxVariables.svelte`, bascule dans `StatistiquesApp.svelte` (lycée),
  état `deuxVariables` (Zod, lycée seulement, 100 lignes). Prévision : un second appel au
  registre avec `; x = …`, pour qu'une case illisible laisse le Résumé.
- **Tests** : `deux-variables.test.ts` (22), `storage.test.ts` (+3), `statistiques.svelte.test.ts`
  (+6). Les `ResizeObserver loop` de la console viennent des tests de K11a, pas de K11b.
- **Vu à l'écran** (sonde Playwright Chromium, iPhone 13 et ordi 1440, serveur du worktree, sans
  erreur de console) : bascule, grille x | y, Résumé (`y ≈ 3,685714x + 7,933333`, r ≈ 0,9976845),
  x = 8 → `y ≈ 37,41905 (extrapolation)`, y connu = 40 → `x ≈ 8,700258`, pointillés sur le nuage,
  retour à « Une variable » avec sa grille.
- **Écarts de choix (à dire à David)** :
  1. Boutons « x connu » / « y connu » devant la case (une seule case, l'axe choisi à côté).
  2. Une seule prévision à la fois (le registre en accepte 20).
  3. Le dessin du nuage recalcule sa droite (bloc ```nuage, mêmes fonctions que le registre :
     `scatter-lines.ts`), comme le bloc d'une fiche.

### K11b — revue (2026-12-06, `code-reviewer` Sonnet : aucun bloquant, prête)

- Corrigé : une case « Prévoir » abîmée au rechargement (hors liste blanche) se vide seule, la
  grille x | y reste (`given … .catch('')`, test ajouté).
- Laissés (mineurs) : a ou b en notation scientifique s'écrit `2,5 × 10⁻⁷x` (rare, correct) ;
  revenir à « Deux variables » rouvre « Données », la grille gardée (choix, pas un défaut).

### K9 — phase 0 : Résoudre (2026-12-06, worktree `calculatrice-k9`, À VALIDER par David)

**Sonde** (60 lignes `résoudre …` dans `runCalculsLine`, lycée, RAD et DEG, Résoudre marquée
prête le temps du test) :

- **Déjà juste** : 1er et 2nd degré (`x² − 4x + 1 = 3` → `S = {2 − √6 ; 2 + √6}`, V189 clos),
  sans solution (`S = ∅`), `S = ℝ`, inéquations (`x² − 4x + 1 > 0`, `2x − 1 ≤ 5`), quotients
  (`(x+1)/(x−2) ≥ 0` → `]−∞ ; −1] ∪ ]2 ; +∞[`), valeurs absolues (`|x − 3| < 2` → `]1 ; 5[`),
  `ln(x) = 2` → `{e²}`, `ln(x) ≤ 1`, `ln(x − 1) < 0`, `eˣ = 3`, `e²ˣ − 3eˣ + 2 = 0` → `{0 ; ln 2}`,
  bicarrée, `√x = 3`, degré 3 (`S ≈ {−1,8794 ; 0,3473 ; 1,5321}`, V190 clos), trigonométrie
  (`cos(x) = 1/2` → famille en 2kπ ; `dans [0 ; 2π]` → `{π/3 ; 5π/3}`), autre lettre (`t² = 9`),
  noms de la calculatrice (`a = 5` puis `x² = a` → `±√5` ; `g(x) = h(x)`, `g(x) > 0`), `x·eˣ = 1
dans [−10 ; 10]` → `S ≈ {0,5671}`.
- **Faux ou manquant** :
  1. **Systèmes 2 × 2 : rien.** Aucun solveur de systèmes dans mathAST (grep) ; `2x + y = 5 ;
x − y = 1`, `\begin{cases}`, « et » → « Je n'ai pas su lire cette expression ».
  2. **Degrés** : `résoudre cos(x) = 1/2` en DEG répond en radians ; `dans [0 ; 360]` donne
     114 solutions en π/3 (radians sur [0 ; 360]). Par une fonction (`f(x) = cos(x)` puis
     `résoudre f(x) = 1/2`), c'est juste : `−60 + 360k ; 60 + 360k`, `dans [0 ; 360]` → `{60 ; 300}`
     (le contexte relit le corps en degrés). K0-L3 l'avait renvoyé à K9.
  3. **`ln(x) > 2` → « x > e² ≈ 7,39 »**, `eˣ > 2` → « x > ln 2 ≈ 0,69 » : pas la forme du lycée
     (`S = ]e² ; +∞[`, l'exemple même de la décision 20). Défaut du registre, à inscrire.
  4. **V197** (ouvert) : `1/(x³ − 3x + 1) > 0` → bornes à 16 chiffres.
  5. **Sans intervalle, pas de solution exacte** (`x·eˣ = 1`) : refus qui montre l'écriture de
     l'Atelier (« comme .résoudre x* e^{x}=1 dans [-10 ; 10] »).
  6. **« sur » refusé**, « dans » accepté (`cos(x) = 1/2 sur [0 ; 2π]`, l'exemple de la
     décision 20).
  7. **Pas d'approchée à côté de l'exacte** (décision 14) : `S = {2 − √6 ; 2 + √6}` seul. Le
     registre range pourtant les solutions d'une équation (`quantities`, C10a).
  8. **Paramètre** : `x² = a` sans a → `S = {√a ; −√a} si a ≥ 0` (décision 20 : écarté).
  9. Messages : `résoudre x²`, `résoudre 2 + 2` (V216), `x = 1 = 2` → phrases qui ne disent pas
     ce qui manque.

**Questions (recommandation en premier)** :

- **Q-K9-1 Systèmes** : (a) **couper** : K9a = équations et inéquations (cette PR), K9b =
  systèmes 2 × 2 linéaires, avec un solveur neuf au registre (mathAST, revue Opus) ; (b) tout
  dans une PR. Reco (a) : le solveur est un morceau à lui seul.
- **Q-K9-2 Sans intervalle et sans solution exacte** : (a) **chercher entre −10 et 10** et le
  dire (« Valeurs cherchées entre −10 et 10 ; donne un intervalle pour chercher ailleurs. ») ;
  (b) refuser en demandant un intervalle. Reco (a), comme la décision 20 le demande.
- **Q-K9-3 L'intervalle dans l'application** : (a) **deux cases « de … à … », bornes comprises**,
  vides = ℝ (`]0 ; π[` reste possible dans la ligne de Calculs) ; (b) une case où l'on tape
  `[0 ; 2π]` avec ses crochets.
- **Q-K9-4 L'approchée** : (a) **sous une équation à solutions exactes non décimales, une ligne
  `≈ {−0,4494897 ; 4,449490}`** (7 chiffres, décision 14) ; inéquations : l'exacte seule ;
  (b) aussi les bornes des inéquations (le registre ne les range pas : travail au registre).
- **Q-K9-5 Le bloc de 12 touches** : **= < > ≤ ≥ √ x² ln eˣ cos π Outils** (sin, tan, |x|, e,
  ▢^▢ dans Outils ; tout au clavier de l'ordinateur).
- **Q-K9-6 L'écran** : (a) **comme Calculs** : les résolutions s'empilent, la dernière en bas ;
  toucher une ligne propose « copier » (dans une question) et « reprendre » ; (b) une seule
  résolution à la fois.

**Validé par David (2026-12-06)** : « ok pour a » (degrés : refus en DEG, K9-N3) puis « je valide
les autres recos » → Q-K9-1 (a) K9a / K9b, Q-K9-2 (a) [−10 ; 10] dit, Q-K9-3 (a) deux cases
bornes comprises, Q-K9-4 (a) approchée des équations seules, Q-K9-5 le bloc proposé, Q-K9-6 (a)
comme Calculs. Comportements ci-dessous validés.

**Comportements (K9a)** :

- **K9-N1** Lycée seulement (décision 11). Tuile « Résoudre » ; case « Équation ou inéquation »
  (champ de Calculs, son clavier), cases « de » / « à » facultatives, ↵ résout. Réponse du
  registre telle quelle (`S = …`), approchée en dessous (Q-K9-4).
- **K9-N2** La commande `résoudre` est acceptée dans Calculs dès que Résoudre est présente (déjà
  prévu par `APP_COMMANDS`) ; « sur » se lit comme « dans ».
- **K9-N3** Degrés — **tranché par David (2026-12-06, « ok pour a ») : refus en DEG**. Une ligne
  `résoudre` qui contient sin, cos, tan (ou leurs réciproques) en DEG → « Résoudre travaille en
  radians : passe en RAD. » (comme `dériver`, `intégrer`, `limite`) ; `x² = 4`, `ln(x) = 2`
  restent résolues en DEG. Raison : Résoudre est du lycée seul, les équations trigonométriques se
  résolvent en radians (1re spé) ; la vraie correction en degrés n'a pas de cas réel.
- **K9-N4** Décision 32 complétée : `f(x) = 0` sur f existante → « Remplacer f » / « Résoudre » /
  « Annuler » (Résoudre seulement si l'application est là).
- **K9-N5** Noms : `a`, `f`, `g` de la calculatrice servent (`x² = a`, `f(x) = g(x)`).
- **K9-L1** Sans solution exacte, sans intervalle : entre −10 et 10 (Q-K9-2), `S ≈ {…}`, la phrase.
- **K9-L2** Au registre : `ln(x) > 2` → `S = ]e² ; +∞[` (défaut 3) ; V197 corrigé (4 décimales,
  `S ≈`). Tests rouges avant.
- **K9-L3** Trop de solutions dans l'intervalle (plus de 20) : « Trop de solutions dans cet
  intervalle : prends-le plus petit. »
- **K9-E1** Pas de signe (`x²`, `2 + 2`) → « Il manque le signe = (ou <, >, ≤, ≥) : résoudre
  x² = 4. » ; deux signes (`x = 1 = 2`) → « Un seul signe = ou < par ligne. »
- **K9-E2** Deux inconnues (`x + y = 1`) → « Deux inconnues : les systèmes ne sont pas encore dans
  cette calculatrice. » (K9b) ; paramètre sans valeur (`x² = a`, a non défini) → « « a » n'a pas
  de valeur : définis d'abord a (a = 5). »
- **K9-E3** Les refus du registre en français, jamais l'écriture de l'Atelier (`.résoudre`, `*`).
- **K9-E4** Collège : pas de Résoudre ; `résoudre` refusé comme aujourd'hui.
- État gardé dans le navigateur (Zod, 50 résolutions au plus), dans une question : état local.
- **Revue** : `code-reviewer` Opus (registre mathAST + correction de réponses). Vu à l'écran :
  `pnpm voir` / sonde Playwright Chromium, iPhone et ordinateur.

### K9a — écriture (2026-12-06, branche `feat/calculatrice-k9`)

- **Registre** (agent `mathast-expert`, Opus ; tests `web-repl-solve-k9.test.ts`, 17 rouges sur
  25 avant) : `ln(x) > 2` → `S = ]e² ; +∞[`, `eˣ > 2` → `S = ]ln 2 ; +∞[` — la forme seuil
  `… > … ≈ …` (`thresholdOf`, `solve-latex.ts`) ne vaut plus que pour le rang `n` d'une suite
  (`SEQUENCE_RANK`). ⚠️ **Change aussi l'Atelier** : `e^x > 5` y répondait `x > ln(5) ≈ 1,61`
  (décision « seuils » du 2026-10-09, pensée pour les suites) ; 4 cas de
  `seuils-ecriture.test.ts` / `radicaux-lycee.test.ts` passent à l'ensemble. **À dire à David.**
  V197 corrigé (`isComputedFloat` : borne approchée → `S ≈`, 4 décimales) et clos au registre.
  `quantities` aussi avec `dans` (ensemble fini, radians : `intervalSolutionQuantities`).
- **Conduite** : `solutionQuantities` (`line.ts`) passe les solutions rangées de `.résoudre` à la
  calculatrice seule (`fullPrecision`).
- **Calculatrice** : `resoudre.ts` (refus avant le registre : signe, deux signes, deux inconnues,
  paramètre, trigonométrie en DEG ; « sur » → « dans » ; recherche entre −10 et 10 et sa phrase ;
  trop de solutions > 20 ; approchée à 7 chiffres d'après `quantities` ; `solveLineOf` /
  `requestOf`), branché dans `runCalculsLine` (`solveOutcome`). `READY_APPS` + `resoudre`.
  `ResoudreApp.svelte` (historique, cases « de » / « à », saisie et clavier, RAD / DEG, copie dans
  une question), bloc de 12 touches + famille « Résoudre » dans Outils (`keyboard.ts`), état
  `resoudre` (Zod, lycée, 50 lignes, borne forgée vidée), panneau d'une question. Décision 32 :
  bouton « Résoudre » dans « f est déjà définie » (K9-N4).
- **Tests** : `resoudre.test.ts` (24, rouges avant), `resoudre.svelte.test.ts` (8), storage (+3),
  keyboard (+1) ; `calculs.test.ts` / `calculs-conduite.test.ts` suivent (résoudre n'est plus
  refusée au lycée). Défaut trouvé par les tests : l'équation en cours perdue après la borne « à »
  (le champ se vidait derrière le retour) → `submitBound` rend `false`. Course dans
  `calculatrice.svelte.test.ts` (taper avant que le champ ait posé ses écoutes) : `readyField`.
- **Vu à l'écran** (sonde Playwright Chromium, téléphone 390 et ordinateur 1440, serveur du
  worktree, 0 erreur de console) : `x² − 4x + 1 = 3` → `S = {2 − √6 ; 2 + √6} ≈ {−0,4494897 ;
4,449490}`, `ln(x) > 2` → `S = ]e² ; +∞[`, `x·eˣ = 1` → `S ≈ {0,5671}` + phrase, `x + y = 1` →
  refus, `cos(x) = 1/2` sur [0 ; 2π] par les cases → `{π/3 ; 5π/3} ≈ {1,047198 ; 5,235988}`.
- **Doc** : `mathast/README.md` (seuil du rang n, quantities avec `dans`, V197), `atelier.md`
  (seuil). Écarts de choix : bouton « Vider l'intervalle » ; l'approchée suit aussi une réponse
  avec `dans` (le registre la range désormais).

### K9a — revue (2026-12-06, `code-reviewer` Opus : « à corriger », aucun bloquant)

- Corrigés (tests rouges avant, `resoudre.test.ts` +4) : la recherche entre −10 et 10 qui ne
  trouve rien le dit (« Je n'ai trouvé aucune solution entre −10 et 10 ; … », `searchRefusal`) ;
  `cos(x) = 1/2 dans [0 ; 100000]` → « Trop de solutions… » au lieu de « Je ne sais pas encore »
  (`intervalRefusal`) ; `résoudre f(x) = 0` sans f → « « f » n'est pas définie… » (f, g, h, u,
  v, w seulement : `x(x + 1) = 0` reste un produit) ; « reprendre » relit une borne à crochets
  (`\sqrt[3]{2}`, coupe au « ; » de premier niveau) ; la recherche passe l'unité d'angle.
- Inscrit : **V223** (racine près d'un bord du domaine oubliée par la recherche approchée,
  `ln(x) = x − 3` sur [−10 ; 10] ne voit pas 0,0525) — défaut du registre, antérieur, que la
  recherche automatique rend plus visible.

### K9b — phase 0 : systèmes 2 × 2 (2026-12-06, À VALIDER par David)

Ordre pris dans le découpage validé (Q-K9-1 (a) : K9a puis K9b, avant K10). **Cas réels** :
2de, « point d'intersection de deux droites sécantes données par leur équation réduite » (BO,
`2.md`) ; modèles `idees-2de-geometrie-neufs/q2-resoudre-systeme.json` et
`q2-probleme-deux-inconnues.json` (réponse en couple `(x ; y)`) ; Tle (géométrie repérée).
**Dans le code** : aucun solveur de systèmes ; `determinant` et `inverse` exacts existent
(`mathAST/matrix/operations.ts`) ; la calculatrice refuse aujourd'hui (`SYSTEMS`,
`calculator/resoudre.ts`). Le solveur va **au registre** (décidé, Q-K9-1) : l'Atelier aura donc
aussi `.résoudre 2x + y = 5 et x − y = 1`, même réponse, sans étapes.

**Questions (recommandation en premier)** :

- **Q-K9b-1 Écrire un système dans la ligne de Calculs** : (a) **`résoudre 2x + y = 5 et x − y = 1`**,
  « et » comme on le dit, `;` accepté aussi ; (b) `;` seulement.
- **Q-K9b-2 Dans l'application Résoudre** : (a) **un bouton « + une équation »** sous la case :
  deux cases remplies = un système, « − » pour revenir à une seule (les cases « de / à »
  disparaissent alors) ; (b) deux onglets « Équation » / « Système ».
- **Q-K9b-3 Une infinité de solutions** (`x + y = 1 et 2x + 2y = 2`) : (a) **l'écriture du lycée**
  `S = {(x ; 1 − x), x ∈ ℝ}` ; (b) une phrase : « Les deux équations disent la même chose : une
  infinité de solutions, les couples (x ; 1 − x). »
- **Q-K9b-4 Système qui n'est pas du premier degré** (`x + y = 5 et xy = 6`) : (a) **refus** :
  « Je ne résous que les systèmes du premier degré (sans x², ni xy). » ; (b) le résoudre aussi
  (substitution vers le second degré). Reco (a) : Q-K9-1 disait « linéaires », et en 1re ce cas
  se ramène à la main à une équation du second degré, que Résoudre sait déjà faire.

**Comportements (K9b)** :

- **K9b-N1** `2x + y = 5 et x − y = 1` → `S = {(2 ; 1)}`.
- **K9b-N2** Solution non décimale : `S = {(7/3 ; −1/3)}` puis `≈ {(2,333333 ; −0,3333333)}`
  (décision 14, 7 chiffres comme Q-K9-4).
- **K9b-N3** Les inconnues peuvent être des deux côtés, entre parenthèses, avec des fractions,
  décimaux ou racines : `y = 2x − 3 et y = −x + 6` → `S = {(3 ; 3)}` ;
  `2(x + y) = 3 et x = y/2` ; `√2·x + y = 1 et x − y = 0` → valeurs exactes avec √2.
- **K9b-N4** Les inconnues = les deux lettres sans valeur dans la calculatrice (K9-N5 : `a = 5`
  puis `ax + y = 1 et x − y = 2` donne a = 5). Le couple suit l'ordre alphabétique (x puis y) ;
  si les lettres ne sont pas x et y, la réponse dit l'ordre : « Couples (a ; b) : S = {(2 ; 1)} ».
- **K9b-N5** Dans Calculs, `résoudre … et …` dès que Résoudre est là ; « reprendre » remplit les
  deux cases ; « copier » dans une question copie la réponse.
- **K9b-L1** Aucune solution (`x + y = 1 et x + y = 2`) → `S = ∅`.
- **K9b-L2** Une infinité (Q-K9b-3) : y écrit en fonction de x (`S = {(x ; 1 − x), x ∈ ℝ}`) ;
  quand y ne s'écrit pas en fonction de x (`x + 0y = 1 et 2x = 2`, rare) → `S = {(1 ; y), y ∈ ℝ}`.
- **K9b-L3** Une équation à une seule inconnue (`x = 2 et x + y = 5`) → `S = {(2 ; 3)}`.
- **K9b-E1** Pas du premier degré → refus (Q-K9b-4).
- **K9b-E2** Trois équations ou trois inconnues → « Cette calculatrice résout les systèmes de deux
  équations à deux inconnues. » (décision 20).
- **K9b-E3** Une inéquation dans le système (`x + y < 3 et x − y = 1`) → « Les systèmes
  d'inéquations ne sont pas dans cette calculatrice. »
- **K9b-E4** Un intervalle avec un système (`… dans [0 ; 1]`) → « Pas d'intervalle pour un
  système. »
- **K9b-E5** Une seule équation à deux inconnues (`x + y = 1`) : le refus de K9-E2 devient
  « Deux inconnues : ajoute une deuxième équation (… et x − y = 1). »
- **K9b-E6** Deux équations à la même inconnue seule (`x = 2 et 2x = 4`) → « Une seule inconnue :
  écris une seule équation. »
- **Découpage** : une PR, comme K9a — registre (agent `mathast-expert`, Opus, tests rouges
  d'abord), puis calculatrice. **Revue** `code-reviewer` Opus. Vu à l'écran : sonde Playwright
  Chromium, téléphone et ordinateur.

**Validé par David (2026-12-06, « je valide tes recos »)** : Q-K9b-1 (a) « et » et `;`,
Q-K9b-2 (a) bouton « + une équation », Q-K9b-3 (a) `S = {(x ; 1 − x), x ∈ ℝ}`, Q-K9b-4 (a) refus
hors premier degré. Comportements K9b validés. Worktree `calculatrice-k9b`, branche
`feat/calculatrice-k9b`.

### K9b — écriture (2026-12-06, branche `feat/calculatrice-k9b`)

- **Registre** (agent `mathast-expert`, Opus ; 27 rouges sur 28 avant) : `linear-system.ts`
  (a·u + b·v + c = 0 sur la forme développée, Cramer exact ; couple, ∅, infinité, ℝ², pas du
  premier degré), `solve-system.ts` (découpage « et » / « ; », refus `INPUT_REFUSED`, réponse),
  `exactCoordinateQuantity` (`solve-latex.ts`), branchement dans `solve.command.ts` ; la
  conduite ne devine plus la variable d'un système (`line.ts`). Réponses : `S = \left\{ \left( 2
\,;\, 1 \right) \right\}`, `S = \left\{ \left( x \,;\, 1 - x \right),\; x \in \mathbb{R} \right\}`,
  `S = \emptyset`, `S = \mathbb{R}^2`, préfixe `\text{Couples } \left( a \,;\, b \right) :`.
  `quantities` (couple unique) : `solution1`, `solution2`, label = la lettre, `value` pleine
  précision, `exact`, `fraction`. Refus du registre : premier degré, taille (« Je ne résous que
  les systèmes de deux équations à deux inconnues. »), inéquations (« … pas encore pris en
  charge »), intervalle, une seule inconnue. Doc : `mathast/README.md`, `atelier-syntaxe.md`.
- **Calculatrice** : `equationsOf` / `equationRefusal` (`resoudre.ts`), refus avant le registre
  (trois équations, x y z, paramètre, intervalle, « ajoute une deuxième équation ») ; `system`
  (pas de recherche entre −10 et 10) ; `solveLineOf` / `requestOf` avec `second` ;
  `ResoudreApp.svelte` : « + une équation », l'autre équation sur un bouton, « − une équation »,
  système dans l'historique. Doc : `calculatrice.md`.
- **Fin d'écriture** : attentes des tests au format du registre (`\left( 2 \,;\, 1 \right)`,
  `\dfrac`) ; `solutionsApprox` écrit l'approchée du couple, `\left\{ \left( 2{,}2 \,;\, -0{,}6
\right) \right\}`. Doc : `conduite.md` (couple rangé, aucune lettre devinée).
- **Vu à l'écran** (sonde Playwright Chromium, téléphone 390 et ordinateur 1440, serveur du
  worktree sur 5180, 0 erreur de console) : « + une équation », la première sur son bouton ;
  `x + 2y = 1 et 2x − y = 5` → `S = {(11/5 ; −3/5)} = {(2,2 ; −0,6)}` ; `x + y = 2 et x − 2y = 3`
  → `{(7/3 ; −1/3)} ≈ {(2,333333 ; −0,3333333)}` ; `x + y = 1 et x + y = 2` → `S = ∅` ; le
  système reste ouvert après la réponse.

### K9b — revue (2026-12-06, `code-reviewer` Opus : « à corriger », aucun bloquant)

Solveur juste sur une quarantaine de cas (N1–N4, L1–L3, fractions, décimaux, √2, π, refus).
Corrigés, chacun avec un test rouge avant :

1. Régression : `résoudre x^2=4;x` (inconnue nommée après « ; ») était refusé « il manque le
   signe » par la calculatrice → le morceau sans signe reste avec son équation (`equationsOf`).
2. `x + z = 1 et x − z = 0` refusé « trois inconnues » → le refus `z` seulement avec x et y.
3. K9b-E3 : la phrase validée « Les systèmes d'inéquations ne sont pas dans cette calculatrice. »
   (la calculatrice refuse avant le registre).
4. K9b-N2 avec d'autres lettres (`a + b = 3 et a − b = 0`) : l'approchée manquait derrière le
   préfixe « Couples (a ; b) ».

Non retenu : déterminant nul à 1e-10 près (`linear-system.ts`, `0,000001x + …` → ∅) — aucun cas
d'élève, et une comparaison exacte raterait `√2·√2 − 2`. L'historique (flèche haut) ne rappelle
que la première équation d'un système (petit manque, laissé).

### K10 — phase 0 : Suites (2026-12-06, worktree `calculatrice-k10`, À VALIDER par David)

C5 est livré (#3613). **Sonde** (`pnpm math`, la conduite de l'Atelier) :

- **Déjà juste** : `u(n+1) = 0,5u(n) + 3 avec u(0) = 3`, `u_{n+1} = …`, `v(n) = 2n + 1` gardées ;
  `u(5)` → 5,90625 ; termes exacts (`u(n+1) = u(n)/3 + 1 avec u(0) = 1` → `u(4) = 121/81`) ;
  départ u₁ (`avec u(1) = 5`) ; noms (`a = 3`, `t(n+1) = a·t(n)`) ; `u(n+1) = u(n) + n` ;
  `.tabuler u` (0 à 10) et `.tabuler u de 0 à 4`, explicite et récurrente, `√2 ≈ 1,4142` ;
  refus justes : ordre 2, `q(n) = q(n−1) + 2`, départ s(2), lettre x, f déjà fonction, u(30)
  trop grand.
- **Faux ou manquant** :
  1. **Pas de somme** au registre (ni commande, ni `\sum` lu : « Il manque } »).
  2. **Pas de seuil** pour une récurrente (`.résoudre u(n) > 5,99` refusé) ; pour une explicite,
     `.résoudre v(n) > 100` → `n ≥ 50` (l'inéquation, pas « le premier n »).
  3. **Récurrence sans premier terme** (`w(n+1) = w(n)/2`) : w(0) = 0 posé en silence.
  4. `.limite v` → `lim v_n = +∞` (explicite) ; `.limite u` refusé (récurrente).
  5. Terme non exact d'une récurrente (`w(n+1) = √(w(n) + 2)`) : 15 chiffres dans `pnpm math`
     (`≈ 1,96157056080646`) ; à revoir dans la calculatrice (7 chiffres, décision 14).
  6. `u(n) = 3n` après une récurrente u : remplacée sans rien dire (`pnpm math`) ; la
     calculatrice pose la question de la décision 32.

**Questions (recommandation en premier)** :

- **Q-K10-1 Découpage** : (a) **K10a** = l'application Suites (u, v, w par formule ou récurrence,
  premier terme, tableau des termes, nuage) et les suites dans Calculs ; **K10b** = seuil et
  somme, deux commandes neuves au registre (mathAST, revue Opus) ; (b) tout dans une PR.
- **Q-K10-2 Suites tapées dans Calculs** : (a) **oui, comme les fonctions (K7)** : une seule
  mémoire, bande « Mémoire », u tapée dans Calculs apparaît dans Suites et inversement ;
  (b) dans Suites seulement.
- **Q-K10-3 Sans premier terme** : (a) **refus** « Donne le premier terme : u(n+1) = 2u(n) avec
  u(0) = 3. » ; dans Suites, la case est obligatoire ; (b) u(0) = 0 comme l'Atelier.
- **Q-K10-4 Limite d'une suite** : (a) **refus partout** (décision 18 : la limite se conjecture
  avec le tableau) : « La limite d'une suite se conjecture en faisant défiler le tableau des
  termes. » ; `limite` d'une fonction reste ; (b) laisser `limite v` dans Calculs.
- **Q-K10-5 Seuil** (K10b) : (a) **le premier n**, depuis le premier terme, pour lequel la
  condition est vraie, termes calculés un par un (l'algorithme du cours, explicite et
  récurrente) ; écrit `seuil u(n) < 0,01` comme le seuil des lois (K12) ; au-delà de n = 1000 :
  « Pas atteint avant n = 1000. » ; (b) par `résoudre` (explicites seulement, `n ≥ 50`).
- **Q-K10-6 Somme** (K10b) : (a) **`somme u de 0 à 10`**, exacte si les termes le sont
  (`u(0) + … + u(4) = 451/81`), approchée en dessous ; 1000 termes au plus ; ∑ pas lu pour
  l'instant ; (b) aussi ∑ en modèle à trous.
- **Q-K10-7 L'écran** : (a) **comme Fonctions** : suites u, v, w en haut (trois au plus,
  « par formule » / « par récurrence », case premier terme avec u₀ ou u₁), onglets « Tableau »
  et « Nuage » ; tableau à cases Début / Fin (pas 1, défaut : premier rang à premier + 10),
  une colonne par suite ; nuage des points (n ; u(n)) sur la plage du tableau ; en K10b, Seuil et
  Somme sous le tableau ; (b) un écran par suite.
- **Q-K10-8 Le bloc de 12 touches** : **u(n) v(n) w(n) avec √ ▢² ▢^▢ ln eˣ π < Outils** (n est la
  touche de l'application du pavé fixe, décision 27).

**Validé par David (2026-12-06)** : Q-K10-4 → **(b)** après explication (« ok pour b ») : la
limite d'une suite explicite reste dans Calculs (`limite v` = `limite 2x + 1`, refuser ne
servirait à rien) ; pas de limite automatique dans l'application Suites (décision 18) ; une
récurrente : « La limite d'une suite récurrente se conjecture avec le tableau des termes. »
« je valide les autres » → Q-K10-1 (a) K10a / K10b, Q-K10-2 (a), Q-K10-3 (a) refus, Q-K10-5 (a),
Q-K10-6 (a), Q-K10-7 (a), Q-K10-8 le bloc proposé. Comportements ci-dessous validés (K10-E3 :
Q-K10-3 et Q-K10-4 (b)).

**Comportements (K10a)** :

- **K10-N1** Lycée seulement (décision 11). Tuile « Suites ». Une suite : nom (u, v, w), mode
  formule (`u(n) = 2n + 1`) ou récurrence (`u(n+1) = 0,5u(n) + 3`, premier terme u₀ ou u₁).
- **K10-N2** Calculs (Q-K10-2) : `u(n+1) = … avec u(0) = 3`, `u_{n+1} = …`, `u(n) = …` gardées ;
  `u(5)`, `u_5`, `u(2) + v(3)` calculés, exacte et approchée (décision 14) ; `tabuler u`,
  `évaluer` acceptés dès que Suites est là (déjà prévu par `APP_COMMANDS`).
- **K10-N3** Tableau : une ligne par rang, exacte et approchée en dessous si non décimale (comme
  TV-N2) ; 200 lignes au plus ; dans une question, toucher une case copie exacte / approchée.
- **K10-N4** Nuage : grapheur commun (`grapheur/sequence.ts`), « Ajuster » au départ.
- **K10-N5** Décision 32 : `u(n) = …` sur u existante → « Remplacer u » / « Annuler ».
- **K10-L1** Terme trop grand (`u(30)` de `u(n)² + 1`) : la phrase du registre ; la case du
  tableau dit « trop grand », les autres restent.
- **K10-L2** Terme non exact : 7 chiffres, jamais 15 (défaut 5).
- **K10-E1** Ordre 2, `u(n−1)`, départ autre que 0 ou 1, lettre réservée, nom pris : les refus
  du registre, en français, jamais l'écriture de l'Atelier.
- **K10-E2** Collège : pas de Suites, refus actuel inchangé.
- **K10-E3** Q-K10-3 et Q-K10-4.
- État dans le navigateur (Zod), dans une question : état local. **Revue** : `code-reviewer`
  Sonnet (K10a), Opus (K10b, registre). Vu à l'écran : `pnpm voir`, ordinateur et iPhone.

### K10a — écriture (2026-12-06, branche `feat/calculatrice-k10`)

- **Calculs** (`calculs.ts`, `names.ts`) : avec l'application Suites (`hasApp('suites', …)`,
  lycée ou cochée dans une question), les suites se gardent dans la mémoire des noms
  (`KINDS_KEPT`), se relisent du navigateur (`u(n+1) = … avec u(0) = 3`), s'affichent dans la
  bande « Mémoire » ; `u(0) = 5` seul change le premier terme ; décision 32 pour une suite
  (`sequenceChanged`, comparée écrite comme le champ : sinon « Modifier u » sans rien changer
  demandait « Remplacer u ? ») ; Q-K10-3 (`firstTermMissing`) ; Q-K10-4 (b) (`RECURRENCE_LIMIT`) ;
  terme non exact → approchée seule (`approximateOnly`) ; `p(n+2) = …` laissé à la conduite
  (« ordre 1 ») ; `w_3` sans w → `undefinedSequence`. Sans Suites : « Les suites ne sont pas dans
  cette calculatrice. » (lycée), collège inchangé.
- **Registre** : `TabulationCell.approximateOnly` (défaut 5 de la sonde) : `m(1) ≈ 1,4142` au lieu
  de `m(1) = ≈ 1,4142135623731 ≈ 1,4142`. Test dans `tabuler-au-registre.test.ts`.
- **Application** (`suites.ts`, `SuitesApp.svelte`) : comme la phase 0. Début vide = le plus grand
  des premiers rangs que le registre tabule (`v(n) = 1/n` part de 1 : `firstIndex` de la mémoire
  disait 0). Nuage par `overlay` du grapheur, axe nommé `n` (`xName`, ajouté à `GraphSVG` /
  `AxisLines`).
- **Clavier** : bloc Suites et touche `n` (`keyboard.ts`).
- Toutes les applications sont prêtes : tests « Bientôt » de la coquille et du réglage du prof
  mis à jour.
- **Vu à l'écran** (sonde Playwright Chromium, ordi 1440 et iPhone 15, `/nouvelle-calculatrice`) :
  u par récurrence, v par formule, w non exacte, tableau à trois colonnes, nuage, « Modifier u »
  → « Remplacer u ? », puis `u(5)` = 96 et `limite u` refusée dans Calculs. Aucune erreur de
  console. Case vide + ↵ : rien (le champ ne valide pas une case vide).
- Tests : calculatrice 555 (serveur) + 88 (composants), `tabuler-au-registre` ; typecheck 0 ;
  cliquet tenu ; doc : `calculatrice.md` (section Suites), `grapheur.md`, `mathast/README.md`.

### K10a — revue (2026-12-06, `code-reviewer` Sonnet : aucun bloquant)

- **Corrigés** : (1) une récurrence sans premier terme relue du navigateur posait u(0) = 0 →
  `restoreLine` passe par `keepRefusal` (mêmes refus que Calculs) ; `u(n) = u(n) + 1`, lue
  récurrence de premier terme 0 par l'Atelier, refusée aussi dans Calculs (`citesItself`) ;
  (3) la mémoire du collège relue gardait une suite forgée → `restoreNames(lignes, préréglage)` ;
  (4) `u_0 = 3` sur une suite explicite : « u est définie par une formule : u_0 se calcule… » ;
  (5) trois suites au plus aussi dans Calculs (`MAX_SEQUENCES` dans `names.ts`).
- **Laissés** : (2) `u(0) = 5` tapé seul change le premier terme sans « Remplacer u ? » (une
  valeur qu'on pose, comme `a = 7` ; à trancher par David s'il veut la question) ; (6) le nuage se
  recadre à chaque tableau neuf (voulu) ; « Remplacer u ? » avant le refus d'un nom inconnu dans
  la relation (parcours, pas de donnée fausse).
- Test de composant K7-N3 (Calculs) rouge une fois sur deux passages, sans lien avec K10a.

**Tranché (David, 2026-12-06, « je te suis »)** : `u(0) = 5` tapé seul change le premier terme sans
« Remplacer u ? » (geste voulu, comme `a = 7` ; la décision 32 vise une ligne qui écraserait par
accident ; « Premier terme changé. » et la bande « Mémoire » le disent).

### K10b — seuil et somme (2026-12-06, branche `feat/calculatrice-k10b`)

Phase 0 : Q-K10-5 (a) et Q-K10-6 (a), validées le 2026-12-06 (§ « K10 — phase 0 »). Les détails
ci-dessous en découlent ; aucune question neuve.

**Comportements (K10b)** :

- **K10b-N1** `seuil u(n) < 0,01` (commande `.threshold` du registre, en français `seuil`) : le
  premier rang n, depuis le premier terme, où la condition est vraie ; termes calculés un par un,
  en une seule passe (récurrente ou explicite). Réponse `n = 7`, et dessous les deux termes qui
  l'encadrent (« u(6) = 0,015625 et u(7) = 0,0078125. »). Comparateurs `<`, `>`, `⩽`, `⩾`
  (`<=`, `>=`, `≤`, `≥`). La condition cite les termes de rang n (`u(n)`, `u_n`), d'une ou de
  plusieurs suites (`u(n) > v(n)`), et n (`u(n) > 2n`), et des valeurs gardées (`a`).
- **K10b-N2** Comparaison exacte quand les termes et la condition le sont (`u(n) ⩽ 1/8` d'une
  suite de raison 1/2 s'arrête juste sur 1/8), approchée sinon.
- **K10b-N3** `somme u de 0 à 10` (commande `.sum`, en français `somme`) : u(0) + … + u(10),
  exacte si tous les termes le sont (`451/81`), approchée sinon, et répondue comme un calcul
  (exacte et approchée dessous dans la calculatrice). `u(n)`, `u_n` acceptés pour u ; bornes
  valuées comme `tabuler` (`a`).
- **K10b-L1** Seuil non atteint en 1000 termes : « Pas atteint avant n = 1000. » (premier rang 0 ;
  1001 si la suite commence à 1). Un terme trop grand en chemin : « Pas atteint avant n = 30 :
  u(30) est trop grand pour être calculé. »
- **K10b-L2** Somme de plus de 1000 termes : refus qui le dit ; condition vraie dès le premier
  terme : n = ce rang, une seule valeur dessous.
- **K10b-E1** Refus en français : pas de comparateur, plusieurs, `u(n+1)` dans un seuil, nom
  inconnu ou qui n'est pas une suite, expression au lieu d'une suite (`somme 2n+1 de 0 à 10` :
  « définis-la d'abord »), bornes non entières, début avant le premier rang, fin avant le début,
  bornes absentes.
- **K10b-N4** Calculatrice : `seuil` et `somme` acceptés avec Suites (lycée, ou cochée dans une
  question) ; dans l'application Suites, sous le tableau, une case Seuil (la condition) et une
  case Somme (la suite, De, À), chacune avec sa réponse.
- **Revue** : `code-reviewer` en `model: opus` (registre, mathAST). Vu à l'écran : `pnpm voir`.

### K10b — écriture (2026-12-06, branche `feat/calculatrice-k10b`)

- **Registre** : `cli/core/sequence-walk.ts` (termes en une passe : `u(k)` rappelé à chaque rang
  coûtait 5 s pour mille rangs), `cli/core/threshold-sum.ts` (lecture, condition, seuil, somme),
  `exactRecurrenceTerms` (générateur de `recurrence-exact.ts`). Moteur : `executeThreshold`
  (réponse `n = 7`, note des termes qui encadrent), `executeSum` (réponse d'un calcul).
  `recurrenceRefusalIn` laisse passer les deux commandes ; la conduite rend `.seuil` en commande,
  `.somme` en calcul. Aide de l'Atelier : `OFF_REGISTRY`, décor `u(n)` de `stageExampleSetup`.
- **Calculatrice** : `APP_COMMANDS` (Suites), `somme` répondue comme un calcul (Ans), refus sans
  point ; Suites : cases Seuil et Somme sous le tableau (`runThreshold`, `runSum`, `sumDefaults`,
  `sumBoundsShown`).
- **Vu à l'écran** (sonde Playwright Chromium, ordi 1440 et iPhone 15, `/nouvelle-calculatrice`) :
  seuil `u(n) < 0,01` → n = 7 et sa note, somme de u de 0 à 3 → 1,875, de v → 16 ; aucune erreur
  de console.
- Tests : `seuil-somme-au-registre.test.ts`, `calculs-suites`, `suites`, `suites.svelte` ;
  typecheck 0 ; cliquet tenu ; docs : `calculatrice.md`, `mathast/README.md`, `atelier.md`,
  `atelier-syntaxe.md`, `conduite.md`.

### K10b — revue (2026-12-06, `code-reviewer` Opus)

- **Bloquant, corrigé** : la comparaison exacte à chaque rang, sans borne (`.seuil t(n)^n >
10^300` calculait jusqu'à 480 000 chiffres, page figée) → les flottants tranchent quand les
  membres sont nettement séparés ; fractions seulement près de l'égalité ou au-delà d'un
  flottant, et jamais un calcul que `isTooLongToCompute` refuse.
- **Corrigés** : un terme explicite sans valeur (`1/n` en 0) arrêtait tout → le seuil le lit
  comme une condition fausse, la somme le refuse (« r(0) n'a pas de valeur. ») ; la case À
  affichée suit De comme le calcul (`sumBoundsShown`) ; une fraction de la note reçoit son arrondi.
- Vérifié par la revue : générateur équivalent à l'ancienne boucle, rangs de départ de plusieurs
  suites, somme approchée tirée de la fraction exacte.

### Essais avant l'ouverture (2026-12-06, branche `fix/calculatrice-essais`)

Découpage recompté contre les PR mergées : K1 à K12 et les PR intermédiaires toutes mergées, ne
reste que la « Fin ». Essais de David au téléphone, puis de Claude dans Chrome (une soixantaine de
calculs, Fonctions, Suites, Résoudre).

Décisions de David (« je valide tes recos ») :

- **`+7` → 7** (et `+7 − 7` → 0) : `+` en tête est un signe, comme `−` ; révise la décision 21
  pour le plus seulement.
- **A** : `ans`, `ANS` se lisent comme `Ans` (personne n'écrit a·n·s exprès).
- **B** : `×3`, `÷2`, `%` en tête restent refusés, le refus cite l'opération tapée
  (« tape Ans × 3 » ; `%` : « tape Ans % »).

Corrigés :

1. `+7` accepté (`LEADING_OPERATION` sans `+`).
2. `Ans` en toutes casses (`ANS`, drapeau `i`).
3. Le refus citait toujours « Ans + 3 » : il cite l'opération et le nombre tapés.
4. Mot inconnu (`arrondir 3,14`, `17 reste 5`, `bonjour + 1`) : « « arrondir » n'est pas dans cette
   calculatrice. Commandes : … » quand le registre le lirait en produit de lettres ou le
   refuserait (`3 parmi 10` passe : 120). Refus du registre redits sans LaTeX (`\cdot`, `\%`).
5. Fonctions : les étiquettes de x (0) et de f(x) (−3) se chevauchaient quand l'axe des abscisses
   est près du bas du cadre (ni dessus ni dessous ne tenait) : x passe à gauche de son point
   (`label-box.ts`, moteur commun : l'Atelier en profite).
6. Une réponse seule (`8`) était grisée, une exacte (`ans + 7`) en gras : la réponse seule prend le
   style d'une exacte (Calculs et Résoudre).
7. Suites : l'aperçu montrait `0, 5` (virgule tapée au clavier) : `calculatorMarkup` lit une virgule
   entre deux chiffres comme décimale.

Vus, laissés : `15 % de 80` refusé (« « 80 » est écrit après une lettre… », lisible) ; un
exposant tapé au clavier garde la suite (`e^x>2` → `e^{x>2}`, comportement de MathLive).

### Essais — revue (2026-12-06, `code-reviewer` Sonnet : « à corriger », aucun bloquant)

- Corrigé : un mot avec un `i` (`prix + 1`, `fraction`) passait, `i` lu comme le nombre
  imaginaire (`\imaginaryI`) ; `cosinus`, `maximum` pris pour des fonctions (`includes`) : le nom
  entier seulement, une lettre après au plus (`sinx` garde le refus du registre « écris sin(x) ») ;
  `prix = 5` → « faux » : une comparaison qui juge un mot inconnu est refusée aussi.
- Laissés (mineurs) : un produit de quatre lettres distinctes (`abcd`) est refusé comme un mot,
  sans cas réel ; `×\frac{1}{2}` en tête cite « Ans × … » sans le nombre.

### Ouverture (2026-12-06, branche `feat/calculatrice-ouverture-prod`)

- `(public)/nouvelle-calculatrice` → `(public)/calculatrice`, sans le `+page.server.ts` qui
  rendait 404 hors développement ; `SeoHead` (titre, description), plus de `noindex`.
- `(protected)/calculatrice` (simulateur NumWorks en cadre) retirée (Q9) ; Upsilon reste sur
  `/upsilon` ; `static/numworks-simulator.html` laissé.
- `CALCULATOR_IN_QUESTIONS_OPEN` (`question-open.ts`) retiré : case du prof et bouton de l'élève
  toujours là.
- `sitemap-pages.ts` : `/calculatrice` listée, l'exclusion de `/nouvelle-calculatrice` retirée.
- Vu : `/calculatrice` 200 avec son titre, `/nouvelle-calculatrice` 404, `sitemap.xml` la cite.
- **Pas de merge avant le « oui » de David** (Q2).

### Point glissant (2026-12-06, même branche, David : « je valide »)

Question de David sur la démo : « quel est ce point qui apparaît ? Ses étiquettes sont gênantes ».
C'était le point glissant de lecture d'image, posé d'office (écart avec K8-N2 : « toucher la courbe
pose le point glissant ») ; ses deux boîtes de 105 px, sur les axes, loin du point.

- **Décidé** : (1) calculatrice : le point n'apparaît qu'au toucher de la courbe, toucher ailleurs
  le retire (`GraphSVG` `readingOnTouch`) ; l'Atelier le garde d'office. (2) **Partout** (Atelier
  compris) : une seule étiquette collée au point, `f(−6) = 33`, `f(1,41) ≈ 1,99`.
- Fait : `ImageReadings` (une étiquette), `GraphSVG` (`touchReading`, 24 px), le placement des deux
  boîtes retiré (`label-box.ts`, `GraphLabel` `below`) avec ses tests E28. Vu à l'écran : rien
  d'office, toucher en x = −6 → `f(−6) = 33` au point, toucher ailleurs → plus rien.
- **Vu, à proposer à David** : la bulle de survol à la souris (`CurveHover`, `formatGraphValue`)
  écrit `(−6.01, 33.12)` : points décimaux et virgule séparatrice à l'anglaise, aussi dans
  l'Atelier.
- Revue `code-reviewer` (Sonnet), aucun bloquant ; corrigé : courbe cachée qui retrouvait son
  point, toucher d'une 2e courbe qui gardait le 1er point, demi hors restriction, test vague,
  doc des réglages de `GraphSVG`.

## Lien et bulle (2026-12-06)

- David : « oui aux 3 » → #3731 mergée ; lien « Calculatrice » (icône `SquareFunction`, Upsilon
  garde `Calculator`) avant Upsilon dans `public-nav-items.ts`, donc barre et tiroir ;
  `formatGraphValue` à la virgule, point `(x ; y)`, décimale LaTeX `{,}` (`latexDecimal`).
- Vu dans Chrome (tailnet) : lien actif sur `/calculatrice` ; Fonctions : `(−6,08 ; 33,96)`,
  `Min : (0 ; −3)`, `Racine : x = √3`, `Racine : x = 0,3473` (x³−3x+1), `Max : (−1 ; 3)` ; point
  au toucher `f(−6) = 33` intact ; Atelier : `u₃ = 9/2` au survol, `u₃ = 4,5` figé.
- Non vu : tiroir du téléphone (fenêtre non réductible) ; il lit la même liste.
- Remarqué, hors PR : le nuage de Suites n'a pas de bulle (points en surimpression, pas des
  suites du grapheur) ; après « Remplacer f », le diamant de lecture reste sur l'axe à x = −6.
