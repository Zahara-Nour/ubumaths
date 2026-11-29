# Chantier « questions-2de-programmes » — les programmes Python à écrire de la seconde, en modèles de questions

> Suite des chantiers `questions-2de` et `questions-2de-demonstrations` (clos le 2026-11-29, journaux dans
> `docs/archive/wip/`). Démarche : [couvrir-un-niveau.md](../pratiques/couvrir-un-niveau.md) (skill `couvrir-niveau`).
> Outil : case « programme Python » (bloc ` ```python-a-ecrire `, outil 49, #3318, en prod depuis la v0.118.0) —
> [ubumark.md](../systeme/ubumark.md) § « Programme Python exécuté ».
> Bornes : `docs/systeme/programmes/bornes/lycee/2de.json` ; BO : `src/lib/server/programmes/transcriptions/2.md`.

## Reprendre ici

_Mis à jour le 2026-11-29, après #3403 et son `db:migrate`._

- **État** : lot 1 publié (414, 225, 226, 227, 231). Lot 2 (230, 234, 392) en prod, rangé sur
  Statistiques › Échantillonnage › simulation et tagué (#3403, migration jouée par David), encore en brouillon.
- **Prochaine action** : relecture par David dans `/dev/modeles?statut=draft&titre=Python` ; puis
  `publier-lot.ts --dir scripts/questions/2de-programmes-2 --publier` par David (simulation : 3/3 passent) ;
  relire `published` en base ; puis clore le chantier (versement, archive du journal).
- **En attente de David** : la relecture des 3 modèles du lot 2.
- **Pièges en cours** : un départ `while ...:` boucle sans fin ; aucun Python côté serveur ; cases Python hors
  des corpus de garde (#3348) ; écritures en prod → David avec `!` ; graine 0 refixée avant chaque essai.
- **Worktree / branche** : aucun (retiré par `pr:merger`).

## 1. Point de départ (relevé prod MCP, 2026-11-29)

En octobre (`questions-2de`, Q3), David avait tranché : « lire un programme » en questions, « écrire » aux
exercices Python. Mais **aucun exercice Python ne couvre ces points** : 36 exercices en prod (`python_exercises`,
presque tous des seuils de suites de terminale), et la table n'a aucun lien vers les points du programme. Depuis
#3318, la case « programme Python » permet des modèles de questions : David a choisi le 2026-11-29 des
**modèles de questions** (pas des exercices Python), dans ce chantier à part, lancé dans une nouvelle session.

| Point | Libellé (BO)                                                                 | Nœud du point (prod)                                 | Modèles publiés sur le nœud |
| ----- | ---------------------------------------------------------------------------- | ---------------------------------------------------- | --------------------------- |
| 414   | Concevoir et écrire une séquence d'instructions                              | **notion** Algorithmique › Variables et instructions | 14                          |
| 225   | Écrire une formule permettant un calcul combinant des variables              | Variables et instructions › variables et affectation | 9                           |
| 226   | Programmer, dans des cas simples, une boucle bornée                          | Boucles › boucle bornée                              | 3                           |
| 227   | Programmer, dans des cas simples, une boucle non bornée                      | Boucles › boucle non bornée                          | 4                           |
| 231   | Écrire des fonctions simples                                                 | **notion** Algorithmique › Fonctions Python          | 0                           |
| 230   | Fonction renvoyant un nombre aléatoire ; série statistique par répétition    | Échantillonnage › simulation                         | 6                           |
| 234   | Fonctions renvoyant le résultat d'une expérience aléatoire, d'une répétition | Échantillonnage › simulation                         | 6                           |
| 392   | Observer par simulation (Python ou tableur) la loi des grands nombres        | Échantillonnage › simulation                         | 6                           |

Bornes (`2de.json`) : 226, 227 « dans des cas simples » ; 231 « fonctions simples » ; 392 « simulation sur Python
ou tableur » ; les autres héritent des bornes générales. 392 est un savoir-faire de probabilités, les 7 autres
des points d'algorithmique ; il est listé ici parce qu'il passe aussi par une simulation Python.

Voisins déjà publiés (à ne pas refaire) : les 13 points « lire un programme » (`questions-2de`, A de son § 3.2),
224 et 415 « compléter une ligne » (affectation, condition), les 10 exemples d'algorithmes
(`questions-2de-demonstrations`, lots 4-6). Modèles de terminale avec la case : TSA1-35, TSPE-392, 393 (sessions
« questions »).

## 2. Phase 0 — brouillon des questions (avant vérifications)

- **Q1 — Périmètre.** Les 7 points d'algorithmique (414, 225, 226, 227, 231, 230, 234), et 392 en plus ?
- **Q2 — Forme.** Un modèle par point, 2-3 variations : énoncé en mots (« Écris une fonction `prix_ttc(ht)` qui
  renvoie le prix avec 20 % de TVA »), départ fourni ou éditeur vide, valeurs tirées, `exiger: boucle` pour 226 et
  227 ? Exemple à montrer pour chaque forme.
- **Q3 — L'aléatoire (230, 234, 392).** La case compare les résultats de l'élève et de la solution : avec
  `random`, ils diffèrent. Pistes à présenter avec un exemple : fixer la graine (`random.seed`) dans les essais ;
  ne juger que des propriétés (valeur dans les bornes, fréquence proche) — demanderait un outil neuf ; ou faire
  écrire la partie déterministe (compter les succès d'une liste donnée) ; ou laisser ces points sans modèle.
- **Q4 — Rangement.** Sur la sous-notion du point ; 414 et 231 (points sur une notion) : sur une sous-notion
  existante de leur notion (231 : la notion Fonctions Python n'a aucun modèle, à regarder) ; aucun nœud neuf ?
- **Q5 — Accès** : « qui pourra lire quoi, qu'il ne pouvait pas lire avant ? » (brouillons, migration de nœud et
  de tags seulement ; à la publication, les élèves de seconde voient les modèles).
- **Q6 — Évaluation.** La case n'entre jamais en évaluation notée ni en combat (verdict du navigateur) : ces
  modèles restent en entraînement et en séries. À dire à David, pas à trancher.

## 3. Phase 0 posée à David (2026-11-29)

Vérifications faites avant de la poser :

- **Case essayée** dans l'aperçu admin (`VERIFS_PORT=5178 … pnpm test:verifs case-python --project=ordi-chrome`) :
  3/3 verts (juste, cas du bord raté, erreur de syntaxe), captures vues.
- **Marque « algorithme »** : elle est sur le POINT du programme (`curriculum_points.kind`, migration
  `20261007230000`), affichée par la carte du programme ; un modèle l'hérite en étant rattaché à son point. Les 7
  points d'algorithmique sont `algorithme` en prod ; 392 est `savoir_faire` (conforme au BO). Rien à ajouter.
  Aucun modèle de questions ne porte de tag transversal (`resource_tags`, kind `question` : 0 ligne).
- **Aléatoire** : `runOneGeneratorRefCase` (`src/lib/shared/python/validation-core/runners.ts`) fixe la graine
  AVANT la solution, pas avant le programme de l'élève → avec `random`, les deux tirent des nombres différents.
  Même en refixant la graine, `randint(1, 6)` et `int(random() * 6) + 1` ne tirent pas la même suite : un élève
  juste serait déclaré faux.
- **Relevé prod (MCP)** : aucun modèle rattaché aux 8 points. Nœuds : 414 sur la notion Variables et instructions
  (14 modèles publiés directement dessus) ; 231 sur la notion Fonctions Python (aucun modèle dessus ; sous-notion
  « définir une fonction » : 4 modèles de 2de).

Questions posées (mots simples, un exemple chacune) : Q1 périmètre (7 points + 392) ; Q2 forme (énoncé en mots,
début de fonction fourni, 2-3 variations, boucle exigée pour 226-227) ; Q3 hasard (faire écrire la partie sans
hasard, ex. compter les 6 d'une liste de lancers) ; Q4 rangement (sur le nœud du point ; 231 → « définir une
fonction ») ; Q5 accès (personne de plus) ; info : pas d'évaluation notée ni de combat.

**D1 (David, 2026-11-29, « je te suis »)** : toutes les recos du § 3. Q1 les 8 points ; Q2 énoncé en mots, début
de fonction fourni, un modèle par point, 2-3 variations, boucle exigée pour 226-227 ; Q3 la partie sans hasard ;
Q4 sur le nœud du point, 231 → Fonctions Python › définir une fonction ; Q5 personne de plus avant la publication.

**Q3 à reposer (2026-11-29)** : l'exemple de la reco (« compter les 6 d'une liste de lancers ») sort des bornes :
`2de.json`, « Aucune connaissance sur les listes n'est exigée ». Sans liste, la partie sans hasard est mince
(230, 392 : presque rien à écrire). Nouvelle piste : la ligne qui tire au hasard est DONNÉE dans le départ, et la
case donne la même graine à l'élève et à la solution (retouche de l'outil 49 : `runOneGeneratorRefCase` refixe
la graine avant l'appel de l'élève). Reposée à David avant d'écrire 230, 234, 392.

**D2 (David, 2026-11-29, « je te suis »)** : (1) écrire d'abord les 5 modèles sans hasard (414, 225, 226, 227, 231) ; (2) hasard : retouche de la case (même graine pour l'élève et la solution, ligne du hasard donnée dans le
départ), petit chantier à part après les 5 modèles, puis les 3 modèles 230, 234, 392.

## 4. Lot 1 : programmes sans hasard (2026-11-29)

Script `docs/wip/questions/lot-2de-programmes-1.py` → `scripts/questions/2de-programmes-1/` (5 modèles, 3
variations chacun, niveau 4, `rangement` posé dans chaque fichier) :

| Modèle                                    | Point | Nœud                                                 | Variations                                                              |
| ----------------------------------------- | ----- | ---------------------------------------------------- | ----------------------------------------------------------------------- |
| Écrire une suite d'instructions en Python | 414   | Algorithmique › Variables et instructions (notion)   | programme de calcul ; avec un carré ; remise + frais                    |
| Écrire une formule en Python              | 225   | Variables et instructions › variables et affectation | prix TTC ; aire du trapèze ; moyenne pondérée                           |
| Écrire une boucle bornée en Python        | 226   | Boucles › boucle bornée                              | somme 1..n ; capital ; puissance (`exiger: boucle`)                     |
| Écrire une boucle non bornée en Python    | 227   | Boucles › boucle non bornée                          | années pour dépasser S ; rang où 1+…+n > S ; rebonds (`exiger: boucle`) |
| Écrire une fonction simple en Python      | 231   | Fonctions Python › définir une fonction              | f(x) = ax² − bx + c ; plus grand ; tarif selon l'âge                    |

Vérifications :

- **Vrai Python** (`verifier` du script) : sur TOUS les tirages, la solution répond à chaque essai ; le départ et
  3 erreurs typiques par variation ratent au moins un essai. Deux trous trouvés et bouchés : remise de 50 % (le
  prix remisé égale la remise) retirée ; coefficients égaux de la moyenne (la moyenne simple est juste) exclus.
- **`create-questions` en simulation** : 5/5 importables.
- **Base locale + aperçu admin** (Playwright, ordi Chrome, clair et sombre) : les 15 variations, une réponse
  juste → « Juste », une erreur typique → « Faux » avec l'essai raté cité : 30/30. Captures regardées (énoncé,
  case, verdict).

**CI rouge sur #3348 (2026-11-29)** : premiers modèles Python du dépôt → deux tests de corpus mesuraient le
programme de la solution comme une réponse d'élève (`answer-complexity-corpus` : marge de longueur ;
`student-answer-safety.render` : liste blanche LaTeX). Cases Python exclues des deux corpus, comme tortue / calcul /
robot (jugées avant la garde ; code jamais rendu en LaTeX). `code-reviewer` (Sonnet) : exclusions justes en prod,
rien de bloquant.

## 5. Lot 1 en prod : brouillons et rangement (2026-11-29)

Brouillons créés par David (`create-questions --publier`) : 9d41aaa0 (414), c84a1b13 (225), 333c2268 (226),
5a0a2ea8 (227), 6afa0305 (231) ; vérifiés en prod (draft, niveau 4, sans nœud ni tag). Migration générée
`20261129083232_questions_2de_programmes_1_rangement_tags` + fixture ; `migrations-rangement-tags` vert en local ;
`security-auditor` : rien de bloquant (aucune règle d'accès touchée, gardes tout-ou-rien, `updated_at` préservé,
gardes mesurées en prod). Accès : personne de plus (brouillons).

`db:migrate` lancé par David (refusé au mode auto) ; vérifié en prod : les 5 brouillons sur leur nœud, chacun avec
son seul point, `updated_at` inchangé. Relecture : `/dev/modeles?statut=draft&titre=Python`.

Relecture : David « j'ai relu je valide » (2026-11-29, aucun verdict enregistré en base). `publier-lot.ts` en
simulation (5/5), publié par David ; vérifié : les 5 `published`.

## 6. Lot 2 : programmes avec hasard (2026-11-29)

Script `docs/wip/questions/lot-2de-programmes-2.py` → `scripts/questions/2de-programmes-2/` (3 modèles, 3
variations chacun, niveau 4 : le nœud porte 6 modèles publiés de niveaux 1 à 3 ; `rangement` posé). Les trois
sur Statistiques › Échantillonnage › simulation (nœud des trois points en prod). Ligne `randint` donnée dans le
départ (D2) ; consigne « Garde telle quelle la ligne qui tire au hasard ».

| Modèle                                                         | Point | Variations                                                          |
| -------------------------------------------------------------- | ----- | ------------------------------------------------------------------- |
| Répéter en Python une fonction qui renvoie un nombre aléatoire | 230   | moyenne de n lancers ; effectif d'une somme de deux dés ; maximum   |
| Programmer en Python une expérience aléatoire                  | 234   | points avec deux dés (seuil s) ; gain total sur n parties ; attente |
| Observer la loi des grands nombres en Python                   | 392   | fréquence d'une face ; fréquence de la somme 7 ; écart à 0,5        |

Sans liste (bornes). Graine : la case refixe la graine 0 avant chaque appel (`judge-python-case.ts`), donc tous
les essais tirent la même suite : un essai sans argument ne passerait que par une branche. Les essais font varier
le nombre de répétitions, le seuil ou la valeur cherchée.

Vérifications :

- **Vrai Python** (`verifier`, graine 0 refixée avant chaque appel comme la case) : sur tous les tirages, la
  solution répond ; le départ et les 3 erreurs typiques ratent au moins un essai. Pour information, graines 1 à
  29 : « points(s) » est fragile (un seul lancer, 24 passages d'une erreur), sans effet avec la graine 0.
- **`create-questions` en simulation** : 3/3 importables.
- **Base locale + aperçu admin** (Playwright, vrai Pyodide, ordi Chrome, clair et sombre ; essai temporaire non
  commité) : les 9 solutions → « Juste », 26 erreurs typiques → « Faux » avec l'essai raté cité (35/35 ; l'erreur
  « dé jamais relancé » d'`attente` boucle sans fin, non jouée). Captures regardées.

## 7. Lot 2 en prod : brouillons et rangement (2026-11-29)

`deploy:prod` → v0.120.0 (livre #3390, la case avec la même graine). Brouillons créés par David
(`create-questions --publier`) : 82607a3c (230), 92efdd46 (234), 1ade63d6 (392) ; vérifiés en prod (draft,
niveau 4, sans nœud ni tag). Migration générée `20261129173012_questions_2de_programmes_2_rangement_tags` +
fixture ; `migrations-rangement-tags` vert en local (281 tests). Accès : personne de plus (brouillons, même
réponse que le lot 1).
`security-auditor` : rien de bloquant (SQL identique au lot 1 hors données, aucune règle d'accès, gardes
tout-ou-rien, `updated_at` préservé, état de la prod relevé).

`db:migrate` lancé par David ; vérifié en prod : les 3 brouillons sur « simulation », chacun avec son seul
point, `updated_at` inchangé (heure de création). `garde-niveaux-tags` : aucun niveau manquant.
`publier-lot.ts` en simulation : 3/3 passent le contrôle. Aucun verdict de relecture en base.
