# Calculatrice de Chiphre — journal de chantier

> Session `calc`, ouverte le 2026-12-01. Pas de worktree : rien n'est codé, le code viendra après
> l'étape D du chantier [`registre-reference`](registre-reference-progress.md).

## Reprendre ici

_Mis à jour le 2026-12-02, après la décision 32 et « pas d'autres choix » de David._

- **État** : choix de conception en cours, **pas de phase 0** (demande de David : « il y a d'abord
  plein de choses à choisir ensemble »). Trente-deux choix tranchés (§ Décisions) ; les six applications sont décrites.
- **Prochaine action** : **écrire la phase 0** (David, 2026-12-02 : « pas d'autres choix ») :
  comportements en français (nominal / limite / erreur) par application et par écran, découpage en
  PR, ordre face à `registre-reference`, puis ATTENDRE sa validation. Lu pour l'ordre : son journal,
  § « Étape C — découpage fin » (C2 à C9 à venir ; C8 = statistiques, lois, `.tabuler` ; après C7,
  l'essentiel de l'étape D est fait). À poser à David : attendre la fin de D, ou commencer tout de
  suite ce qui n'en dépend pas (écrans, clavier, Hasard, Calculs de base, améliorations du tracé
  de la décision 26). Existent déjà : `src/lib/object-memory/object-memory.ts` (mémoire seule),
  `NaturalField.svelte`, `GraphSVG.svelte`, simulations dans `atelier/calcul.ts` (`SIMULATIONS`).
  Maquettes : https://claude.ai/artifact/A5pUNBMqnBKY7GfvZuNYjF (clavier : rangées « Clavier
  virtuel » et « Ordinateur »).
- **En attente de David** : rien.
- **Pièges en cours** : chaque choix qui touche le registre ou la mémoire des objets se transmet à
  la session `registre-reference` (elle le note dans son journal, § « Message de la session
  « calc » »). Décisions 15 à 20 vérifiées dans son journal le 2026-12-02 (messages 1 à 8). Décisions 22 et 32 notées par elle le 2026-12-02 (neuvième message) ; le besoin de la décision 32 (savoir avant de ranger qu'une ligne redéfinit un nom) est inscrit pour sa PR C2. Son étape C compte neuf PR (C1 mergée, #3600) ; statistiques, lois et `.tabuler` = C8.
- **Worktree / branche** : aucun.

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
