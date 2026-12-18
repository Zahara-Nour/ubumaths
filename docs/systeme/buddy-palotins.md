---
couvre:
  - 'src/lib/components/buddy/**'
  - src/lib/config/buddy-messages.ts
  - src/lib/config/buddy-quiz.ts
  - src/lib/config/personalities.ts
  - 'src/lib/server/buddy-*.ts'
  - src/lib/server/studentPresenceHandle.ts
  - src/lib/server/validation/buddy.ts
  - src/lib/types/buddy.ts
  - src/lib/utils/buddy-absence.ts
  - src/lib/utils/buddy-constance.ts
  - src/lib/utils/buddy-xp.ts
  - src/lib/utils/student-buddy-fetch.ts
  - 'src/routes/api/student/buddy/**'
verifie: 2026-12-15
---

# Buddy System — Les Palotins

> Le compagnon virtuel des eleves : ce que fait le code. Revérifiée en entier le 2026-12-08 (`verifie:`). Les parties de la specification d'origine qui n'ont jamais ete construites sont listees en fin de document (« Specifie, jamais construit »).

## En clair

### Ce que ça fait

Chaque élève a un **Palotin**, un petit compagnon tiré d'_Ubu Roi_ (les hommes de main du Père
Ubu). Il y en a trois, qui portent chacun une pièce de blason, d'où un lien avec la géométrie :

- **Giron**, « le triangle qui fonce » : fonceur et enthousiaste (« Yes ! Bien joué ! ») ;
- **Pile**, « la pointe qui observe » : calme, rêveur (« Bien vu, on dirait que les nombres t'ont
  murmuré leur secret. ») ;
- **Cotice**, « la diagonale qui relie » : le copain chaleureux (« Nickel ! Comme un tir cadré en
  pleine lucarne ! »).

**Le Palotin grossit avec le travail de l'élève.** Chaque réponse lui fait gagner des **pansées**
(10 pour une bonne réponse, 3 pour une fausse : l'effort compte), et à force de pansées il passe des
**tours de panse** (20 au plus). Les mots « pansées » et « tour de panse » jouent sur panse et
pensée : l'appli n'affiche jamais « XP » ni « niveau ». Rapportent aussi des pansées : le premier
exercice du jour, une branche du programme travaillée pour la première fois, les révisions
espacées (20 pansées une fois par jour, après 10 cartes révisées dans la journée ou un paquet vidé),
et la **Constance Royale** (plus bas). Les pansées ne s'achètent pas avec des gidouilles, ne se
perdent jamais, et sont plafonnées à **100 par jour** (garde contre la triche), sauf les gros bonus
de Constance. Le « jour » change à minuit en temps universel, soit 1 h ou 2 h du matin à Paris.

**La Constance Royale** compte les **semaines** tenues d'affilée : une semaine est tenue quand
l'élève a travaillé **3 jours** dedans. Le 3ᵉ jour rapporte 30 pansées ; aux 4ᵉ, 8ᵉ et 16ᵉ
semaines tenues, un gros bonus à la place (50, 100, 300). Une semaine manquée remet la Constance à zéro **sans que le Palotin le
dise ni que l'élève le voie** : pas de série perdue affichée. Son record, lui, reste affiché.

**Où on le voit** :

- **Dans sa maison** — l'accueil de l'élève et la Chatterie : le Palotin est toujours là, en bas à
  droite. Il salue, lance une réplique de temps en temps (toutes les 45 à 90 secondes) et annonce les
  nouvelles de la Chatterie (« 2 Mathoux font la sieste. », avec le lien « Aller à la Chatterie »).
- **Ailleurs dans l'espace élève** : seulement un petit **écusson** à son blason. Le Palotin entre pour dire une
  phrase et repart : une nouvelle (retour à fêter, nouveautés de la Chatterie) dès qu'il y en a une,
  sinon au plus une fois toutes les 10 minutes (« des Mathoux font la sieste »).
- **Pendant une séance** (Entraînement, révisions) : au plus **une réaction par séance**, après 5
  bonnes réponses d'affilée ou 3 erreurs sur la même notion (un encouragement, jamais un indice),
  jamais sur la dernière question. La question suivante attend qu'il soit reparti.
- **En fin de série** (Entraînement, Course aux nombres, Contrôle blanc, Saisie, révisions) : une
  carte « Cotice a gagné 12 pansées », avec une réplique, « Nouveau tour
  de panse : 12 ! » s'il en a passé un, ou « Sa panse est pleine pour aujourd'hui… » si le plafond du
  jour est atteint.

**Ce qu'il fête** : la première activité de la semaine, 3, 5 ou 10 semaines actives d'affilée, le
retour après une pause de 3 semaines ou plus (« Te revoilà ! Trop bien de bosser de nouveau
ensemble ! »), et une question longtemps ratée enfin réussie (au moins 3 échecs d'affilée, le premier il y a
au moins une semaine). **Ce qu'il ne dit jamais** : une
absence, sa durée, une série perdue, une comparaison avec un camarade. Il ne fête qu'**après** une
activité, et rien ne part hors du site (ni courriel ni notification).

Toutes ses phrases sont **écrites à l'avance** (environ 150 par Palotin) : aucune IA, rien à
payer, réponse immédiate.

**Le prof** voit, pour ses classes actives (pas ses élèves hors classe), le Palotin de chaque élève, son tour de panse, sa Constance et
sa dernière activité. **Ni l'admin ni le parent** n'ont de page sur les Palotins.

### Comment s'en servir

**L'élève** :

1. **À son arrivée, il a déjà un Palotin, tiré au hasard.** Son accueil affiche un bandeau « Ton
   Palotin, c'est Cotice. Choisis celui qui te ressemble ! » avec **« Choisir »** et une croix (le
   bandeau ne revient plus, sur aucun appareil).

<!-- capture: /dashboard compte=eleve zone="div:has(> button[aria-label='Fermer le rappel'])" -->

![Le bandeau de l'accueil élève sur téléphone : le visage de Cotice, « Ton Palotin, c'est Cotice. Choisis celui qui te ressemble ! », le bouton « Choisir » et la croix](images/palotin-bandeau.webp)

2. **« Choisir »** ouvre un petit quiz de 4 questions (« Un exercice te resiste. Tu fais quoi ? »,
   « Les maths pour toi c'est... », sans accents à l'écran), qu'on quitte par « Plus tard ». À la fin : « On te suggere Pile ! »,
   puis les trois Palotins en cartes, le suggéré en premier. L'élève touche celui qu'il veut, puis
   confirme : « Tu pars avec Pile ? » → « Oui, c'est parti ! ». Ce premier choix est **gratuit et ne
   compte pas** comme un changement.
3. **Toucher son Palotin** (ou l'écusson) ouvre sa fiche : « Tour de panse 11 », « 56 / 200
   pansées » avec une barre, « Constance Royale : 3 semaines » (seulement si elle dépasse 0),
   « Cette semaine : 2 jours sur 3 », « Record : 5 semaines », et le bouton **« Changer de
   Palotin »**.
4. **Changer de Palotin** : le premier changement est gratuit, les suivants coûtent **50
   gidouilles**. Les pansées sont toujours gardées.

Rien d'autre à faire : le Palotin gagne ses pansées tout seul quand l'élève travaille.

**Le prof** — menu « Récompenses », onglet **« Palotins »** : une carte par classe active, avec
« 18/24 eleves avec un Palotin », le tour de panse moyen (« Niv. moy. »), la Constance moyenne et combien d'élèves
ont chaque Palotin. Un clic sur la carte déplie la liste des élèves : nom, Palotin, tour de panse
avec sa barre, Constance en semaines, dernière activité. Le prof ne peut rien y changer.

### Les décisions et pourquoi

- **Le Palotin mesure l'effort et la régularité, pas le talent ni l'argent** : une erreur rapporte
  aussi des pansées, elles ne s'achètent pas et ne se perdent jamais. C'est ce qui le distingue des
  gidouilles (qu'on dépense) et des cartes VIP (qu'on collectionne).
- **« Pansées » et « tour de panse »** (David, 2026-10-18) : le Compendium interdit « XP » et
  « niveau » à l'écran.
- **Constance en semaines, pas en jours** (David, 2026-10-18) : 3 jours travaillés par semaine, du
  lundi au dimanche ; l'ancien bonus de série quotidienne a disparu.
- **Aucune série perdue dite ni montrée, aucune absence reprochée** (chantier « régularité »,
  2026-11-12) : le Palotin fête un retour, joyeux, sans dire combien de temps l'élève est parti.
  L'ancienne réplique triste « Tu m'as manqué » a été retirée. Après une erreur, il est **déterminé**
  (sourire en coin), pas triste.
- **Retour = 21 jours d'absence ou plus** (2026-10-21) : 14 jours attraperaient les petites vacances.
- **Le Palotin n'est plus affiché partout** (2026-11-11) : il vit dans sa maison (accueil, Chatterie)
  et ne fait que passer ailleurs, au plus une fois toutes les 10 minutes, pour ne pas encombrer.
- **Jamais pendant une question, une réaction au plus par séance, jamais d'indice** (2026-11-11) :
  il ne doit ni distraire ni aider à répondre.
- **Un Palotin tiré au hasard dès l'inscription** (2026-12-08) : le quiz obligatoire bloquait
  l'élève à son arrivée ; il le fait maintenant quand il veut, ou jamais.
- **Phrases écrites à l'avance plutôt qu'une IA** : instantané et gratuit.
- **Seul le serveur écrit le Palotin** (2026-10-18) : l'élève ne peut pas se donner des pansées.
- **Le jour du dernier passage n'est lisible que par le serveur** (2026-10-21), ni par le prof ni
  par l'admin ; il figure dans l'export des données de l'élève.
- **Accepté** : deux onglets ouverts peuvent fêter deux fois la même semaine ; une panne au mauvais
  moment peut laisser un changement de Palotin non payé (plutôt qu'un élève débité sans changement).
- **Pas de classement des Palotins, pas de pansées données par le prof** : décisions tenues.

### Ce qu'on pourrait améliorer

- **La page de choix du Palotin est à refaire** (David, 2026-12-08, autre chantier) ; ses textes,
  comme le quiz, sont sans accents (« Reponds a 4 questions », « On te suggere »).
- **Changer de Palotin : un seul message d'erreur du serveur**, « Erreur lors du changement de
  Palotin », quelle qu'en soit la raison (solde changé entre-temps, conflit, panne). Le manque de
  gidouilles connu d'avance, lui, est bien dit (« Il te faut 50 gidouilles (tu en as 12). ») (V311).
- **Révision faite quand la panse était déjà pleine : aucune carte**, ni gain ni « Sa panse est
  pleine », contrairement aux autres séances ; et « eleves » sans accent sur la page du prof (V269).
- La page du prof affiche **« Niv. moy. »** (le mot « niveau », banni ailleurs), n'a **pas de titre
  français** dans ses onglets (« Gamification », « Rewards », « Marche ») et s'ouvre toutes classes
  repliées (V310 pour « Niv. moy. »).
- **Écrit mais jamais joué** (M78) : des phrases sur les thèmes, les cartes VIP et les anciennes
  séries de jours, 10 anecdotes par Palotin, et le bonus « exercice corrigé après une erreur » ;
  seule la première réplique de présentation de chaque Palotin sert.
- **Prévu à l'origine, jamais construit** : des tenues (skins) et accessoires, dont la table existe
  sans servir (M63) ; des cartes VIP pour le Palotin (pansées doublées, Constance protégée) ; des
  déblocages par tour de panse (au-delà des répliques de lore dès le tour 5) ; des indices.
- Le Palotin pourrait un jour rappeler les devoirs et les révisions dues (chantier suivant prévu
  le 2026-11-11).
- Pendant la pause du Palotin en séance, **le chrono de la question continue** (limite connue).

## Concept

Chaque eleve choisit un **Palotin** comme compagnon. Les Palotins sont les hommes de main du Pere Ubu dans l'oeuvre d'Alfred Jarry (_Ubu Roi_, 1896). Leurs noms viennent du vocabulaire heraldique (blason).

Le buddy est **toujours la dans sa maison** (accueil eleve, Chatterie) et **passe** ailleurs (voir [Maison et passages](#maison-et-passages-2026-11-11)), reagit aux actions de l'eleve, donne des encouragements, et **evolue avec l'activite de l'eleve** via un systeme d'XP permanent.

_Vérifié le 2026-12-08._

---

## Les 3 Palotins

Les fiches qui suivent sont la **ligne d'ecriture** de la specification d'origine. Les phrases entre guillemets sont des exemples de ton, **pas** les repliques du code (`src/lib/config/buddy-messages.ts` : les repliques reelles ; la plupart de ces exemples n'y figurent pas). Les noms, sous-titres et descriptions du quiz sont dans `PALOTIN_INFO` (`src/lib/config/buddy-quiz.ts`).

### Giron — Le triangle qui fonce

**Archetype** : L'aventurier impatient

- **Energie** : Fonceur, enthousiaste, un peu tete brulee
- **Rapport aux maths** : Les voit comme un defi, un combat. "On attaque !" "Allez, suivant !"
- **Quand l'eleve reussit** : Explose de joie, exagere ("LEGENDAIRE ! Le Pere Ubu lui-meme n'aurait pas fait mieux... bon, lui il aurait pas su, mais quand meme !")
- **Quand l'eleve se trompe** : S'enerve contre l'exercice (pas contre l'eleve). "Pfff, question vicieuse celle-la. On la refait."
- **Style de hint** : Direct, va a l'essentiel. "T'as regarde le denominateur ? Regarde le denominateur."
- **Defaut attachant** : Trop confiant, se trompe lui-meme parfois et l'assume
- **Parle comment** : Phrases courtes, exclamatives, argot leger
- **Attire les eleves** : Competitifs, sportifs, ceux qui aiment aller vite

### Pile — La pointe qui observe

**Archetype** : Le reveur philosophe

- **Energie** : Calme, contemplatif, un peu lunaire
- **Rapport aux maths** : Les voit comme des mysteres a contempler. "Interessant... pourquoi ca marche, a ton avis ?"
- **Quand l'eleve reussit** : Satisfaction tranquille, pousse a reflechir plus loin. "Joli. Et si le nombre etait negatif, ca marcherait encore ?"
- **Quand l'eleve se trompe** : Dedramatise avec philosophie. "Les erreurs, c'est le chemin qui se construit sous tes pieds."
- **Style de hint** : Pose des questions qui guident. "Et si tu retournais le probleme ? Litteralement, la tete en bas." (clin d'oeil a sa forme inversee)
- **Defaut attachant** : Part dans des digressions bizarres, fait des liens improbables ("Tu savais que cette equation ressemble a une recette de soupe ?")
- **Parle comment** : Phrases longues, ton pose, metaphores inattendues
- **Attire les eleves** : Reflechis, introvertis, ceux qui aiment comprendre le "pourquoi"

### Cotice — La diagonale qui relie

**Archetype** : Le pote encourageant

- **Energie** : Chaleureux, sociable, optimiste
- **Rapport aux maths** : Les voit partout dans la vie quotidienne. "Eh, tu sais que ton score forme une suite arithmetique depuis 3 jours ?"
- **Quand l'eleve reussit** : Celebre avec l'eleve, partage la joie. "ON EST LES MEILLEURS. Enfin surtout toi. Moi j'ai rien fait."
- **Quand l'eleve se trompe** : Rassure et relativise. "Bah, hier t'en as reussi 12. Celle-la elle compte pas."
- **Style de hint** : Fait des paralleles avec des choses connues. "C'est comme partager une pizza — sauf que la pizza c'est 7/3 et bon courage."
- **Defaut attachant** : Bavard, fait des blagues pas toujours droles, un peu pot de colle
- **Parle comment** : Ton conversationnel, blagues, references au quotidien
- **Attire les eleves** : Sociables, anxieux face aux maths, ceux qui ont besoin d'etre rassures

_Vérifié le 2026-12-08 (noms et sous-titres) ; le reste est une ligne d'ecriture, non confrontable au code (non vérifié le 2026-12-08)._

---

## ADN commun des 3 Palotins

- **Loyaux** envers l'eleve (comme les Palotins envers Ubu, mais mieux traites)
- Jamais condescendants, jamais moralisateurs
- Respect mele de moquerie pour le Pere Ubu ("Le Patron ? Il est occupe a compter ses gidouilles...")
- Personnalite propre, distincte du Pere Ubu — plus jeunes, plus espiegles, moins pompeux

(Principes d'ecriture, non confrontables au code : non vérifié le 2026-12-08.)

---

## Systeme d'XP et progression

### Philosophie

L'XP buddy est le **reflet de l'investissement de l'eleve dans la duree**. Pas de son talent, pas de son argent (gidouilles), mais de sa **regularite et ses efforts**. C'est la seule metrique du systeme qui ne peut pas etre achetee, echangee, ou perdue.

### Les 3 economies et leurs roles distincts

|                  | Gidouilles            | Cartes VIP                | XP Buddy                |
| ---------------- | --------------------- | ------------------------- | ----------------------- |
| **Nature**       | Monnaie consommable   | Objets collectibles       | Progression permanente  |
| **Se gagne par** | Performance, activite | Achat, tirage, echange    | Effort, regularite      |
| **Se depense**   | Oui (shop, tirages)   | Oui (activation, echange) | Non — ne descend jamais |
| **Fonction**     | Pouvoir d'achat       | Surprise, strategie       | Fil rouge, identite     |
| **Horizon**      | Court terme           | Moyen terme               | Long terme              |

(Colonnes Gidouilles et Cartes VIP : non vérifié le 2026-12-08, voir les docs de ces systemes. Colonne XP Buddy : `student_buddies.xp` n'est jamais diminuee par le code ; `add_buddy_xp` n'ajoute que des valeurs positives.)

### Sources d'XP

| Action                                           | XP  | Pourquoi                                                                                                                                                                  |
| ------------------------------------------------ | --- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Exercice complete (bonne reponse)                | 10  | Recompense de base                                                                                                                                                        |
| Exercice complete (mauvaise reponse)             | 3   | L'effort compte, pas que le resultat                                                                                                                                      |
| Exercice corrige apres erreur                    | 7   | **Prevu, pas construit** : `XP_SOURCES.corrected_retry` et `calculateXpGain` le prevoient, mais aucun appelant ne le declenche (`isCorrectedRetry` vaut toujours `false`) |
| Premier exercice du jour                         | 5   | Juste se connecter et commencer                                                                                                                                           |
| Semaine tenue (3e jour travaille de la semaine)  | 30  | Regularite (dans le cap)                                                                                                                                                  |
| Palier Constance 4 semaines                      | 50  | A la place des 30 (hors cap)                                                                                                                                              |
| Palier Constance 8 semaines                      | 100 | A la place des 30 (hors cap)                                                                                                                                              |
| Palier Constance 16 semaines                     | 300 | A la place des 30 (hors cap)                                                                                                                                              |
| Nouvelle thematique exploree                     | 25  | Curiosite                                                                                                                                                                 |
| Revision espacee du jour (1/jour, voir plus bas) | 20  | L'effort (cartes auto-evaluees)                                                                                                                                           |

Le bonus quotidien de serie (+15) et les paliers 7 / 14 / 30 jours ont disparu le 2026-10-18
(Constance Royale hebdomadaire, voir [Systeme de streak](#systeme-de-streak)). Le « premier exercice
du jour » (+5) reste reserve aux reponses (Entrainement, Course, evaluation, enigme) : il tombe si le
jour n'est pas encore compte dans la Constance (`last_activity_date`), donc plus apres un forfait de
revision le meme jour.

**Thematique** = la branche de l'arbre des notions (`classification_nodes.id`) ou se range le point
que valide la question (`question_template_points` → `curriculum_points.node_id` → notion → branche,
`placeOfNode`), lue par `fetchTemplateThemeIds` (`src/lib/server/buddy-themes.ts`) en deux lectures
par seance (les tags, puis les noeuds et leurs ancetres). Une question sans point n'a pas de
theme ; une evaluation ne transmet aucun theme (pas de bonus) ; une enigme a le theme fixe `enigmes` ;
une question rattachee a plusieurs branches recoit toujours le plus petit identifiant. Une panne de
lecture rend « aucun theme », jamais une erreur. Les themes candidats au bonus (absents de `themes_explored`, bonus non tronque par le
plafond dans le calcul local) sont RESERVES avant le credit (`addExploredThemes`, une ecriture sous
verrou optimiste) : seul un theme reserve par CET envoi porte le bonus, donc de deux seances
simultanees une seule le touche. Credit partiel : le credit couvre les reponses dans l'ordre ; un
theme est paye si l'XP cumulee jusqu'a la reponse qui porte son bonus est creditee en entier. Theme
reserve mais non paye (credit tronque par la base, ou credit en echec) → retire
(`removeExploredThemes`), il restera nouveau. Si un theme candidat a ete reserve par un envoi
simultane, l'XP est recalculee et seuls les themes reserves par CET envoi portent un bonus. Une
reponse isolee (`addBuddyXpFromExercise`, enigmes) suit la meme regle : theme reserve avant le
credit, retire si le bonus n'est pas paye en entier (plafond local, credit tronque, credit en
echec).

**Revision espacee** (decision de David, 2026-10-18) : forfait `XP_SOURCES.review_session`, au plus
une fois par jour, quand l'eleve a revise au moins 10 cartes dans la journee (tous paquets), ou qu'il
vide un paquet (plus aucune carte due) apres au moins 3 cartes. Detail dans [srs.md](srs.md)
(`rewardFinishedReviewSession`). Une seance flash et une carte de cours ne rapportent rien.

**Principe fondamental** : l'XP ne s'achete PAS avec des gidouilles. Elle se merite par le travail.

### Anti-gaming

- **Cap d'XP journalier : 100 XP** (les paliers de Constance 4 / 8 / 16 semaines ne comptent PAS dans le cap ; les +30 de la semaine tenue, si)
- **L'XP ne s'achete pas** avec des gidouilles
- **Pas de perte d'XP** possible : evite la frustration et les hacks defensifs

### Table XP par niveau

| Niveau | XP cumule | XP pour ce niveau | Phase (etiquette de la specification, non lue par le code) |
| ------ | --------- | ----------------- | ---------------------------------------------------------- |
| 1      | 0         | —                 | Depart                                                     |
| 2      | 30        | 30                | Decouverte                                                 |
| 3      | 70        | 40                | Decouverte                                                 |
| 4      | 120       | 50                | Decouverte                                                 |
| 5      | 180       | 60                | Decouverte                                                 |
| 6      | 260       | 80                | Construction                                               |
| 7      | 360       | 100               | Construction                                               |
| 8      | 480       | 120               | Construction                                               |
| 9      | 620       | 140               | Construction                                               |
| 10     | 780       | 160               | Construction                                               |
| 11     | 960       | 180               | Construction                                               |
| 12     | 1160      | 200               | Construction                                               |
| 13     | 1400      | 240               | Construction                                               |
| 14     | 1680      | 280               | Construction                                               |
| 15     | 2000      | 320               | Construction                                               |
| 16     | 2400      | 400               | Prestige                                                   |
| 17     | 2900      | 500               | Prestige                                                   |
| 18     | 3500      | 600               | Prestige                                                   |
| 19     | 4200      | 700               | Prestige                                                   |
| 20     | 5000      | 800               | Prestige                                                   |

Seuils : `XP_TABLE` (`src/lib/utils/buddy-xp.ts`), identiques a ceux de `add_buddy_xp` en base.

### Deblocages par niveau

Le niveau ne debloque presque rien dans le code : le seul palier lu est `idle_lore` (repliques de
lore dans la maison, une fois sur cinq environ, a partir du niveau 5 : `BuddyWidget`). Le niveau
indexe aussi la replique de montee de niveau (`getLevelUpMessage`, une par niveau de 1 a 20). Les
autres deblocages de la specification d'origine (indices, bonus de gidouille quotidien, accessoires,
titre « Palotin Royal »…) n'existent pas.

_Vérifié le 2026-12-08._

---

## Systeme de streak

### Constance Royale hebdomadaire (specification validee par David le 2026-10-18)

Le mot affiche est celui du lore : **Constance Royale** (`lore.learning.streak`). Elle se compte en
**semaines**, pas en jours.

- **Semaine** : du lundi au dimanche, jour UTC (celui du plafond de `add_buddy_xp`).
- **Jour travaille** : un jour ou l'eleve a gagne des pansees par le travail, c'est-a-dire ou un
  credit de pansees > 0 a eu lieu par `addBuddyXpFromTest` (Entrainement, Course aux nombres,
  evaluation), `addBuddyXpFromExercise` (enigme) ou `addBuddyXpFromReviewSession` (forfait de
  revision espacee). Une carte revisee seule ne credite rien (seul le forfait le fait), une seance
  flash non plus : elles ne comptent pas. Un credit nul (plafond du jour deja atteint) ne compte pas
  le jour.
- **Semaine tenue** au 3e jour travaille (`CONSTANCE_DAYS_PER_WEEK`). Ce jour-la : +30 dans le
  plafond, ou, si la Constance atteint 4 / 8 / 16 semaines, le palier +50 / +100 / +300 hors plafond
  a la place (`calculateConstanceBonus`). Les 4e a 7e jours se comptent sans nouvelle recompense.
- **Constance** = semaines tenues d'affilee (`current_streak`, record `longest_streak`). La semaine
  en cours ne casse rien avant sa fin ; une semaine finie sous 3 jours (ou sautee) remet la
  Constance a 0, **en silence** : aucune replique, rien ne la montre a l'eleve (decision R1 du
  chantier `regularite`, David, 2026-11-12 : « aucune serie perdue » ; l'ancienne replique
  `streak_lost` est retiree). Le bonus d'XP reste.
- **Affichage** (`BuddyStatusPanel`) : « Constance Royale : N semaines » **seulement si N > 0**,
  « Cette semaine : x jours sur 3 » (x plafonne a 3) et « Record : N semaines ». Le badge du widget
  montre N, s'il est > 0. La valeur affichee est recalculee pour le jour courant
  (`displayedConstance`) : une Constance perdue mais pas encore remise a zero vaut 0, donc ne
  s'affiche pas. Le tableau de bord prof affiche la meme valeur (`displayedConstance`), en « sem. »,
  0 compris.

### Mecanisme

- Logique pure : `src/lib/utils/buddy-constance.ts` (`weekStartOf`, `applyWorkedDay`,
  `constanceReset`, `displayedConstance`, `displayedDaysThisWeek`), testee dans
  `src/lib/utils/__tests__/buddy-constance.test.ts` (changement d'annee, semaine sautee, semaine en
  cours non finie, dimanche → lundi, 3e jour le meme jour que deux credits).
- Apres un credit > 0, si la ligne lue ne dit pas le jour deja compte, `recordWorkedDay`
  (`buddy-queries.ts`) ecrit en UNE fois `constance_week_start`, `constance_days_this_week`,
  `current_streak`, `longest_streak` et `last_activity_date` (dernier jour compte), sous verrou
  optimiste : de deux credits simultanes, un seul compte le jour et touche la recompense.
- A la lecture de presence (`GET /api/student/buddy/presence`, premiere page d'une zone du Palotin),
  `resetLostConstance` remet la Constance a 0 si la derniere semaine enregistree est finie sans etre
  tenue, sans rien transmettre au client.
- **Ancienne serie en jours** (ligne sans `constance_week_start`, tout Palotin d'avant le
  2026-10-18) : `current_streak` et `longest_streak` comptaient des jours. Ils sont remis a 0 (record
  compris) a la premiere lecture de presence (`resetLostConstance`) ou au premier jour travaille, sans replique ; le
  jour meme est compte meme si l'ancienne serie l'avait deja marque.
- Une panne de la Constance APRES le credit (`recordWorkedDay`, ou credit de la recompense) est
  journalisee et ne remonte jamais : le gain rendu est celui du credit, sans recompense. Sinon le
  forfait de revision relacherait sa seance et deviendrait repayable.
- Gain renvoye aux routes (`buddy_xp`, meme forme qu'avant) : `streakUpdated` = ce credit a compte
  le jour ; `newStreak` = la Constance apres lui ; `streakBonusXp` = la recompense de la semaine
  tenue ; `constanceWeekStart` / `constanceDaysThisWeek` en plus, quand le jour a ete compte, pour
  mettre le widget a jour sans rechargement (`updateBuddyConstanceOptimistic`).
- **Perte** : le Palotin n'en dit rien. Pas de punition mecanique : l'XP acquise reste. Aucune carte VIP ne protege la Constance.
- **La Constance est un bonus d'XP**, pas une condition.

_Vérifié le 2026-12-08._

## Maison et passages (2026-11-11)

Decide par David le 2026-11-11 (chantier `palotins`, journal archive `docs/archive/palotins-progress.md`) :
le Palotin n'est plus affiche en permanence. **Un seul composant**, `PalotinPresence.svelte`, monte
par le layout racine (`src/routes/+layout.svelte`, import dynamique, eleve connecte seulement : ni
le visiteur ni le prof ne telechargent son code). La zone se lit dans l'adresse
(`palotinZone`, `src/lib/components/buddy/palotin-presence.ts`) :

| Zone        | Pages                                                                                             | Ce que voit l'eleve                                    |
| ----------- | ------------------------------------------------------------------------------------------------- | ------------------------------------------------------ |
| **maison**  | accueil eleve `/dashboard`, Chatterie `/dashboard/student/chatterie`                              | `BuddyWidget` : le Palotin toujours la, comme avant    |
| **passage** | reste de `/dashboard/student/*`, `/dashboard/revisions/*` hors seance                             | l'ecusson ; le Palotin entre, dit une replique, repart |
| **seance**  | `/automaths/test`, `/dashboard/revisions/decks/<id>/study`, `/dashboard/revisions/chapitres/<id>` | l'ecusson ; une reaction au plus (voir ci-dessous)     |
| ailleurs    | tout le reste (site public, prof…)                                                                | rien, aucune requete                                   |

- **Lecture apres l'affichage** : a la premiere page d'une zone, `GET /api/student/buddy/presence`
  (`loadBuddyPresence`, `src/lib/server/buddy-presence.ts`) rend le Palotin (Constance perdue deja
  remise a zero par cette lecture) et le retour a feter (`returnAfterPause`), valides par Zod
  (`parseBuddyPresence`). **Relecture apres une activite** : un gain de pansees non nul
  (`receiveBuddyGain` → `notifyBuddyActivity`, `palotin-presence.ts` ; Entrainement, Course aux
  nombres, revision, enigme) marque la presence a relire ; elle est relue en arrivant dans la maison
  ou sur une page de passage (`afterNavigate`), pour feter un retour sans recharger. Un retour fete
  (passage ou maison) ne l'est plus pendant ce chargement, meme si une relecture le rend encore ;
  dans la maison, salutation et annonce de la Chatterie attendent la fin de sa bulle.
  Le Palotin va dans `studentCache` (`hydrateBuddy`). Lecture en echec : pas de passage ; l'ecusson
  reste si le Palotin est deja en cache (layout de l'espace eleve).
- **Maison** : `BuddyWidget` (recree en passant de l'accueil a la Chatterie) : replique du retour
  ou de la semaine qui devient active (au montage, ou plus tard si la presence relue l'apporte ; une
  seule fete par widget), annonce de la
  Chatterie (resume garde 10 minutes par l'onglet, voir
  [mathoux.md](mathoux.md#le-palotin-gardien-de-la-chatterie)) ou salutation, repliques `idle` / `idle_lore` toutes les 45 a 90 s, etat
  au clic. La replique du retour dite, `onWelcomeBackSaid` l'efface : elle ne sera pas redite.
- **Ecusson** (`PalotinBadge.svelte`) : blason immobile a la piece heraldique du Palotin (giron,
  pile, cotice), bouton « Appeler <nom> » de 44 px. Un clic fait entrer le Palotin avec son etat
  (`BuddyStatusPanel`) ; fermer, ou changer de page, le fait repartir.
- **Passages** (pages de passage seulement) : le Palotin entre (glissement, aucun si
  `prefers-reduced-motion`), dit sa replique pendant la duree de la bulle (`buddy-timing.ts`),
  enchaine la suivante s'il y en a, puis repart. Changer de page vers une seance ou la maison
  l'interrompt ; ce qui reste en file attend la page de passage suivante.
  - **importants**, une fois chacun, hors plafond : retour apres une pause (acquitte a
    l'affichage), semaine qui devient active (idem, jamais avec un retour), puis nouveautes de la
    Chatterie (avec le lien) ;
  - **spontanes**, au plus un toutes les **10 minutes** (`PASSAGE_COOLDOWN`), tous onglets
    confondus : Mathoux en sieste (avec le lien). Heure du dernier passage
    dans `localStorage` (`chiphre:palotin:dernier-passage`, `createPassageClock`) ; stockage
    illisible : le plafond tient pour la page ouverte, jamais d'erreur.
- L'annonce de la Chatterie est lue une fois par chargement, a la premiere page de passage
  (`fetchChatterieAnnouncement`, `chatterie-announcement.ts`, partagee avec `BuddyWidget`) ; jamais
  en seance (l'ecran de fin de seance montre deja les nouveautes).
- Hors perimetre, chantier suivant : indices et rappels (devoirs, revisions dues).

_Vérifié le 2026-12-08._

### Reactions en seance (2026-11-11)

Decide par David (journal `palotins`, C1 a C14). Logique pure dans
`src/lib/components/buddy/seance-reactions.ts` :

- **Declencheurs** (`createSeanceTracker`) : **5 reussites d'affilee** (`STREAK_LENGTH`) →
  exclamation, banque `correct` ; **3 erreurs sur la meme notion** (`STRUGGLE_COUNT`), pas
  forcement consecutives → encouragement, banque `incorrect`, jamais d'indice. Notion = celle du
  modele de questions (`classification_node_id`) ; question sans notion, carte personnelle : pas
  comptee pour les erreurs (elle compte pour la serie). **Une reaction au plus par seance**, le
  premier declencheur gagne ; **jamais sur la derniere question** (la fin de seance = `BuddyGainCard`).
- **Jamais pendant une question** : la question suivante attend que le Palotin soit reparti
  (`SEANCE_PASSAGE_DURATION`, 3 s, plus l'entree et la sortie). La seance appelle
  `createSeanceReactions().afterAnswer(...)`, qui rend `null` (rien a jouer, la suite arrive
  aussitot) ou une promesse resolue au depart du Palotin.
- **Qui joue** : `PalotinPresence` s'inscrit au montage (`registerSeanceReactionHandler`) et ne
  joue qu'en zone **seance**, Palotin lu, etat ferme, aucun autre passage en cours ; sinon la
  promesse se resout aussitot. Demonte (changement de page) : la seance n'attend plus. Visiteur,
  prof, Palotin illisible : personne n'est inscrit, rien n'attend.
- **Ou** : Entrainement libre (`TestInteractive`, prop `palotinReactions` passee par
  `/automaths/test` a un eleve connecte hors controle ; notion lue dans `questionTemplatesCache`)
  et revisions (`ReviewSession` : reussite = note >= 3, notion jointe a chaque carte par
  `GET /api/srs/review/due` et `GET /api/srs/chapters/<id>/due`, champ `notionId`). Jamais en
  controle, en flash-cards ni en Saisie de l'Entrainement, en Course aux nombres, ni sur une carte
  de cours.
- Les passages de la partie « passages » (sieste, retour…) restent interdits en seance.
- **Limites connues** (revue de la PR 2, gardees telles quelles) : une reaction qui ne peut pas etre
  jouee (etat ouvert, presence pas encore lue) est perdue pour la seance, conforme a « une au plus » ;
  le chrono de la question repondue continue pendant la pause du Palotin (non vérifié le 2026-12-08).

_Vérifié le 2026-12-08._

### Gain visible en fin de seance (2026-10-18)

`api/tests/save` (fin d'un Contrôle blanc, d'une Course ou d'une Saisie : il ne fait plus que ce calcul, et la question longtemps ratée, voir plus bas) et `api/srs/review/submit` renvoient `buddy_xp` (meme forme, ou `null`).
`parseBuddyGain` (`src/lib/components/buddy/buddy-gain.ts`) le valide avec Zod : absent, `null`,
mal forme ou `xp_gained` = 0 sans plafond atteint → rien n'est affiche. `BuddyGainCard.svelte` montre
l'avatar (`happy`, `excited` si montee de tour ou question longtemps ratee), « Giron a gagne 12
pansees », une replique (`session_gain`, ou `daily_cap` quand le plafond du jour est atteint ; celle
du nouveau tour en cas de montee) et « Nouveau tour de panse : N ! ».

`daily_cap_reached` est vrai des qu'une reponse a ete tronquee par le plafond du jour, que la
troncature vienne du calcul local du service (`calculateXpGain` : la base ne voit alors aucun
depassement, et n'est meme pas appelee si rien ne reste a crediter) ou de `add_buddy_xp`. Un
palier de Constance hors plafond ne l'efface pas. Avec `xp_gained` = 0 et `daily_cap_reached`
vrai, la carte s'affiche quand meme et dit « Sa panse est pleine pour aujourd'hui ». Une seance
qui remplit le plafond au plus juste (rien de tronque) ne l'annonce pas. Ou la carte apparait :

- `/automaths/test` (Entrainement, Course aux nombres) : sous la carte du score de `TestResults` ;
  Saisie : fin de `TypingSeries` ;
- revision espacee : ecran « Session terminee » de `ReviewSession` (dernier gain non nul de la
  seance).

`receiveBuddyGain` met ensuite le widget a jour sans rechargement (`updateBuddyXpOptimistic` si le
Palotin est en cache, sinon relecture de `GET /api/student/buddy`, qui contient deja le gain ;
lecture partagee avec la relecture a l'echeance du cache eleve, `src/lib/utils/student-buddy-fetch.ts`,
ecart L141).

_Vérifié le 2026-12-08._

### Mots affiches

Le Compendium interdit d'afficher « XP » et « niveau ». Mots choisis par David le 2026-10-18
(double sens panse / pensee), dans `src/lib/config/lore.ts` (`buddy`) : **Pansees** pour l'XP
(« 1 pansee » au singulier) et **Tour de panse** pour le niveau. Les identifiants de code restent
`xp` et `level`.

_Vérifié le 2026-12-08._

### Gardien de la Chatterie

Dans la maison, au montage, `BuddyWidget` demande `GET /api/student/mathoux` ; sur les pages de
passage, `PalotinPresence` le demande une fois par chargement (voir [Maison et passages](#maison-et-passages-2026-11-11)) ; toujours après l'affichage, pas dans le
layout (le calcul de la collection alourdirait chaque chargement ; le chiffre « environ 39 requêtes pour un parcours de Tle spé » n'est pas confrontable : non vérifié le 2026-12-08). S'il y a une nouveauté (naissance,
croissance, étoile qu'aucun écran de fin de séance n'a montrée), la bulle l'annonce d'abord, avec
le même lien. Sinon, si au moins un Mathou fait la sieste,
la bulle dit « 2 Mathoux font la sieste. » avec le lien « Aller à la Chatterie »
(`BuddySpeechBubble`, prop `link`), pendant 20 s, dans une zone `aria-live="polite"` ; sinon le
Palotin salue. La salutation attend la réponse, pour ne jamais précéder l'annonce. Sur la Chatterie
elle-même, ni appel ni annonce. Durées : `buddy-timing.ts`. Détail : [mathoux.md](mathoux.md).

_Vérifié le 2026-12-08._

### Regularite : ce que le Palotin dit, et ne dit jamais (2026-11-12, chantier `regularite`)

Besoin P5 valide par David le 2026-11-11, decisions R1-R7 du 2026-11-12. Le Palotin ne parle
**qu'apres une activite**, jamais d'une absence ; **aucune serie perdue** n'est dite ni montree
(Constance a 0 cachee, R1) ; **aucune comparaison** avec d'autres eleves ; **aucune notification**
hors du site ; un retour apres une pause est fete **sans dire sa duree** (R2). Les moments fetes et
ou ils vivent :

- **1re activite de la semaine** et **3 / 5 / 10 semaines actives d'affilee** : § Semaine qui devient
  active (semaine active = au moins un jour actif, meme regle que la grille du prof, R4).
- **Retour apres une pause** : § Retour apres une pause.
- **Question longtemps ratee enfin reussie** : § Question longtemps ratee enfin reussie (carte de
  fin de serie).
- **Notion acquise** : pas de replique neuve, l'annonce du Mathou (croissance, etoile) la couvre.
- **Serie terminee, quel que soit le score** : la carte de gain la couvre (une reponse fausse
  rapporte aussi des pansees) ; flash-cards sans carte, laissees telles.

Cote prof, la meme regularite se lit dans la grille eleve x semaine (`analytique-prof.md`, widget C).
Journal du chantier : `docs/archive/wip/regularite-progress.md`.

_Vérifié le 2026-12-08._

### Retour apres une pause (2026-10-21, revu le 2026-11-12)

Decide par David le 2026-10-21 (presence notee partout : meme jour, apres #1588). Revu le
2026-11-12 (chantier `regularite`, R2) : le Palotin ne parle jamais d'une absence ; il fete le
retour, joyeux, **apres la 1re activite**, sans en dire la duree. « Tu m'as manque » (triste, a
l'arrivee, contexte `long_absence`) est retire.

- **Presence** : l'eleve connecte qui voit une page, **n'importe laquelle** (lien de cours partage,
  Automaths, tableau de bord…), prechargement compris, est present ce jour-la. **Hors `/api/*`** :
  un onglet reste ouvert qui interroge le serveur seul ne compte pas. Eleves au compte approuve
  seulement. Deux requetes simultanees attendent la meme ecriture ; une panne ne bloque jamais la page.
  `studentPresenceHandle` (`src/lib/server/studentPresenceHandle.ts`, dans `hooks.server.ts` apres
  le statut du compte) appelle `recordStudentPresence` (`buddy-queries.ts`, fonction SQL
  `record_student_visit` au client service) au plus une fois par jour et par instance du serveur
  (memoire locale, **sans cookie**).
- **Retour** : la presence arrive **21 jours ou plus** apres la precedente (`LONG_ABSENCE_DAYS`,
  `src/lib/utils/buddy-absence.ts` ; 14 attraperait les petites vacances), jour UTC comme la
  Constance → le serveur note `student_last_visits.welcome_back_on` = aujourd'hui. Le retour est
  souvent detecte loin du Palotin : il reste **a feter pendant 7 jours** (`WELCOME_BACK_DAYS`,
  `isWelcomeBackDue`), puis il est oublie : **efface** au premier passage d'un jour suivant
  (`recordStudentPresence`, `welcome_back_on <= lastExpiredWelcomeBackDay`), sans tache planifiee.
- **Apres la 1re activite** : le retour n'est a feter que si l'eleve a **travaille** depuis
  (`student_buddies.last_activity_date` >= `welcome_back_on`, `isReturnToCelebrate`,
  `buddy-absence.ts`), dans les 7 jours. Travailler = gagner des pansees (Entrainement, Course aux
  nombres, revision, enigme) : une seance de flash-cards seule ne fete rien.
- **Bulle** : `GET /api/student/buddy/presence` (`loadBuddyPresence`) **lit** le retour a feter
  (`isWelcomeBackPending(studentId, lastWorkedDay)`, sans rien ecrire : un prechargement au survol
  ne consomme rien) et ne transmet que `returnAfterPause` (oui/non), jamais un jour ; faux sans
  Palotin (celui choisi ensuite est tout neuf). La presence est relue apres un gain (voir
  [Maison et passages](#maison-et-passages-2026-11-11)). Le Palotin est **joyeux** (`happy`) et
  fete le retour (contexte `return_after_pause`, trois repliques par Palotin, neutres en genre,
  sans duree ni absence), dans la maison (`BuddyWidget`) ou en passage important
  (`PalotinPresence`), puis l'acquitte (`POST /api/student/buddy/welcome-back`,
  `acknowledgeWelcomeBack` : `welcome_back_on` remis a NULL) : **une seule fois**. Acquittement en
  echec : la bulle revient au prochain chargement.
- L'annonce de la Chatterie suit la bulle, sans salutation (`BuddyWidget`).
- Premier passage (aucun jour enregistre) : rien. Presence ou retour non ecrits : rien (journalise,
  la page s'affiche).
- **Ecart accepte** (David, 2026-10-22) : `record_student_visit` puis la note de `welcome_back_on`
  sont deux ecritures. Si la seconde echoue apres la premiere, le jour du passage est deja avance :
  le retour **n'est pas fete** (journalise). Pas de migration pour les reunir.
- **Acces** : `student_last_visits` (jour du dernier passage, retour a feter) n'est lisible que par
  le serveur (RLS sans policy, droits retires a anon et authenticated) ; exportee dans l'export RGPD
  (`dernier_passage`, `retour_a_feter`, `semaine_fetee`), supprimee avec le profil.
- Pourquoi une donnee neuve : `student_buddies.last_activity_date` est le dernier jour
  **travaille** (un eleve qui passe sans travailler ne la change pas) ; `auth.users.last_sign_in_at`
  ne bouge pas tant que la session reste ouverte.

_Vérifié le 2026-12-08._

### Semaine qui devient active (2026-11-12, chantier `regularite`, B2)

Le Palotin fete, **une fois par semaine**, la semaine qui devient active : au palier **3, 5 ou 10
semaines actives d'affilee**, ce palier (`active_weeks_3`, `_5`, `_10`, `excited`) ; sinon la **1re
activite de la semaine** (`week_first_activity`, `happy`). Trois repliques par Palotin et par
moment, neutres en genre, sans nombre de jours ni Constance Royale.

- **Memes regles que la grille du prof** (`stats/class-regularity.ts`) : jour actif = 5 traces
  autonomes le meme jour de Paris (hors controle ; traces sans lieu comptees) ; semaine (lundi →
  dimanche, Paris) active = au moins un jour actif. Une semaine de vacances (ecoles des classes
  actives de l'eleve ; hors classe, aucune) sans activite est **sautee**, avec activite elle compte.
  Le compte part de la rentree (`regularityFirstDay`) : l'ete le remet a zero. Compte coupe =
  remis a zero **en silence**. Rien n'est stocke : le compte est recalcule (`buddy-weeks.ts`).
- **Apres une activite seulement** : `loadWeekMoment` ne rend un moment que si **aujourd'hui**
  est un jour actif et que la semaine n'est pas deja fetee (`student_last_visits.week_celebrated_on`
  < lundi en cours). Le test leger (traces des deux derniers jours) passe d'abord ; la lecture des
  traces (depuis la rentree, 20 semaines au plus : `streakFirstDay`) n'a lieu que tant que la
  semaine n'est pas acquittee.
- **Un moment a la fois** : un retour a feter passe d'abord (`weekMoment` nul) ; le retour
  acquitte (`POST …/welcome-back`) marque aussi la semaine (`markWeekCelebrated`), cote serveur et
  cote client (`markReturnCelebrated` → `markWeekCelebrated`).
- **Bulle** : `GET /api/student/buddy/presence` transmet `weekMoment` (le nom du moment, jamais un
  jour ni le compte) ; `BuddyWidget` (maison) ou `PalotinPresence` (passage important) le dit puis
  l'acquitte (`POST /api/student/buddy/week-celebrated`, `markWeekCelebrated(…, 'celebrated')` :
  semaine d'aujourd'hui s'il est actif, sinon d'hier — bulle dite dimanche soir, acquittee lundi :
  `weekToMark`). Le retour ne marque la semaine en cours que s'il etait vraiment a feter. Sans ligne
  de passage : rien d'ecrit, journalise. Deux onglets ouverts : double fete possible (accepte).
  Acquittement en echec : la bulle revient a la prochaine activite. Lecture en echec : pas de fete.
- Limite connue (comme le retour) : la presence se relit apres un gain ; des flash-cards seules
  rendent la semaine active sans relecture immediate, la fete vient a la page de maison suivante.

_Vérifié le 2026-12-08._

### Question longtemps ratee enfin reussie (2026-11-12, chantier `regularite`, B3)

Sur la carte de fin de serie (Saisie, Controle blanc, Course aux nombres ; ni revision ni
flash-cards : reussite declaree), la replique `long_struggle_won` (`excited`, 3 par Palotin, sans
nombre, sans duree, sans rappeler les echecs) remplace `session_gain`, la replique de montee de tour
et `daily_cap` ; « Nouveau tour de panse » et la panse pleine restent dits a part.

- **Regle** (`src/lib/server/buddy-struggle.ts`, `isLongStruggleWon`) : pour un modele, la 1re
  reussite **posterieure au debut de la serie** suit au moins **3 echecs sans reussite entre eux**,
  le premier au moins **7 jours** avant (dates de Paris). Traces corrigees seulement
  (`source = 'auto'`), controles compris pour les echecs. Cartes de cours exclues.
- **Une seule fois, sans stockage** : une reussite plus tardive casse la regle d'elle-meme ; le
  debut de serie empeche une 2e serie du meme jour de refeter. Le client envoie la **duree** de la
  serie (`seriesElapsedMs`, 0 a 24 h), jamais une heure : le serveur en tire le debut avec sa
  propre horloge. Sans duree (ancien client) : pas de fete.
- **Lecture** : `api/tests/save` relit, avec le client de l'eleve (RLS) et l'`id` de la session, les
  100 dernieres traces de chaque modele **reussi** de la serie (30 modeles au plus), seulement si
  l'eleve a un Palotin (un gain existe). Champ `buddy_xp.longStruggleWon` ; lecture en echec → `false`,
  le gain reste. Cote client, mal forme → ignore (la fete manque, jamais le gain).

_Vérifié le 2026-12-08._

### Images

`BuddyAvatar` charge `/images/buddies/<palotin>-<expression>.svg` (`static/images/buddies/`).
Style « affiche de cabaret » (Steinlen 1896), piece heraldique portee sur le vetement (ecusson
gironne, pile d'or, cotice en echarpe). Generes par `scripts/palotins-svg/` (`node gen.mjs`, puis
copier `final/*.svg`) ; journal : `docs/wip/palotins-svg-progress.md`.

- **7 expressions** : `neutral`, `happy`, `sad`, `thinking`, `excited`, `encouraging`,
  `determined`. Apres une erreur (`incorrect`), le Palotin est **determine** (sourire en coin ;
  Giron leve le poing, Pile rebat ses cartes, Cotice tourne la page), pas triste. Aucun contexte
  n'utilise plus `sad` depuis le 2026-11-12 (le retour apres une pause est `happy`).
- **Animation au repos dans le SVG** : respiration, clignement, chapeau, geste propre a chacun,
  rythmes differents par Palotin.
- **Reaction quand l'expression arrive** (CSS du composant, rejouee par `{#key}`) : bond
  (`happy`), tressaut (`excited`), affaissement puis retour (`determined`).
- **Moins d'animations** : `<picture><source media="(prefers-reduced-motion: reduce)">` →
  version `<palotin>-<expression>-fixe.svg` ; la regle CSS `@media` coupe aussi la reaction. Une
  `<img>` ne transmet pas la preference au SVG (Chromium : le SVG anime continue de bouger), d'ou
  les 21 versions fixes. Choix laisse au navigateur, pas a `prefersReducedMotion` : cote serveur il
  vaut `false`, et Svelte ne corrige pas `src` a l'hydratation.
- Repli en cercle colore si l'image manque.

_Vérifié le 2026-12-08._

---

## Architecture des messages (pre-ecrits)

### Principe

Tous les messages sont **pre-ecrits** (instantanes, zero cout) : aucun appel a une IA. Pioche aleatoire
avec rotation anti-repetition (`buddyMessageEngine.getMessage`, `RECENT_HISTORY_SIZE`).

### Messages pre-ecrits

Banque de messages par Palotin, par contexte (`buddyMessages`). Effectifs **recomptes le 2026-12-08**,
identiques pour les trois Palotins :

| Contexte                                                      | Par Palotin       | Total (x3) |
| ------------------------------------------------------------- | ----------------- | ---------- |
| Bonne reponse (`correct`)                                     | 20                | 60         |
| Mauvaise reponse (`incorrect`)                                | 15                | 45         |
| Idle (`idle`)                                                 | 15                | 45         |
| Idle lore (`idle_lore`)                                       | 15                | 45         |
| Streak (`streak_3` a `streak_30`, 4 paliers)                  | 3 par palier (12) | 36         |
| Level up (une par niveau, de 1 a 20)                          | 20                | 60         |
| Commentaire par theme (8 themes, `theme_*`)                   | 2 par theme (16)  | 48         |
| Reaction carte VIP (4 raretes, `vip_card_*`)                  | 2 par rarete (8)  | 24         |
| Onboarding (`onboarding`)                                     | 3                 | 9          |
| Retour apres une pause                                        | 3                 | 9          |
| Semaine active (`week_first_activity`, `active_weeks_3/5/10`) | 3 par moment (12) | 36         |
| Question longtemps ratee (`long_struggle_won`)                | 3                 | 9          |
| Gain de fin de seance (`session_gain`)                        | 4                 | 12         |
| Plafond du jour (`daily_cap`)                                 | 3                 | 9          |
| **Total**                                                     | **149**           | **447**    |

Contextes joues par le code : `correct`, `incorrect`, `idle`, `idle_lore`, `level_up`,
`return_after_pause`, `week_first_activity`, `active_weeks_3/5/10`, `long_struggle_won`,
`session_gain`, `daily_cap` (voir les sections ci-dessus), et `onboarding`, dont **seule la premiere
replique** de chaque Palotin est lue, directement dans `buddyMessages` par `PalotinResult` (carte du
choix, pas par le moteur). Les banques `theme_*`, `vip_card_*` et `streak_3/7/14/30` existent dans
`src/lib/config/buddy-messages.ts` mais **aucun code ne les joue** aujourd'hui (prevues, pas
branchees). Les 10 anecdotes par Palotin (`buddyAnecdotes`) ne sont lues nulle part.

_Vérifié le 2026-12-08._

---

## Persistance DB

### Table `student_buddies`

```
student_buddies
├── student_id (FK profiles, PK)
├── palotin_type (enum: giron, pile, cotice)
├── xp (integer, never decreases)
├── level (integer, cached from xp)
├── current_streak (integer, Constance Royale en semaines tenues d'affilee)
├── longest_streak (integer, record, en semaines)
├── last_activity_date (date, dernier jour travaille compte)
├── equipped_skin_id (FK buddy_skins, nullable ; jamais ecrit par le code)
├── themes_explored (text[], thematiques deja explorees)
├── xp_earned_today (integer) / last_xp_date (date) : cumul du jour pour le plafond
├── change_count (integer, changements de Palotin deja faits)
├── chosen_at / choice_reminder_dismissed_at (timestamptz, nullables : voir « Choix du Palotin »)
├── constance_week_start (date, nullable : lundi de la derniere semaine comptee, NULL = ancienne serie en jours)
├── constance_days_this_week (smallint, defaut 0, contrainte 0..7 : jours travailles de cette semaine)
├── created_at (timestamptz)
└── updated_at (timestamptz)
```

### Ecritures : serveur seul (2026-10-18)

Toutes les ecritures de `student_buddies` passent par le client service (`src/lib/server/buddy-queries.ts`),
avec l'identifiant de l'eleve tire de la SESSION, jamais du corps de la requete : choix
(`chooseStudentPalotin`), bandeau ferme (`dismissPalotinChoiceReminder`), changement (`changeStudentPalotin`), Constance Royale (`recordWorkedDay`,
`resetLostConstance` depuis `loadBuddyPresence`), themes (`addExploredThemes`,
`removeExploredThemes`), XP (`add_buddy_xp`). Les fonctions d'ecriture ne recoivent pas le client de
l'eleve ; la lecture (`getStudentBuddy`) reste sur son client (sa RLS).

La lecture du prof (tableau Gamification › Palotins) passe par `fetchClassMembersWithBuddies`
(`src/lib/server/buddy-class.ts`), au client du prof : `class_members` → `profiles` →
`student_buddies`, le Palotin embarque A TRAVERS le profil (aucun lien direct entre
`class_members` et `student_buddies`). Preuve contre PostgREST :
`tests/integration/palotins-vue-prof.test.ts` (2026-11-22).

RLS (migration `20261017090100_palotin_constance_et_ecritures_serveur.sql`) : l'eleve n'a plus
AUCUNE policy d'ecriture sur `student_buddies` (« Students can create their own buddy » et
« Students can update their own buddy » retirees ; il n'y a jamais eu de DELETE). Restent les trois
SELECT : l'eleve sa ligne, le prof ses eleves (`is_my_student`), l'admin (`is_teacher_or_admin`).
Une ecriture faite au client de l'eleve rend donc 42501 (INSERT) ou 0 ligne sans erreur (UPDATE) :
toute nouvelle ecriture passe par le client service. Preuve :
`tests/integration/palotin-ecritures-eleve.test.ts`.

Constance Royale hebdomadaire : `constance_week_start` et `constance_days_this_week` (meme
migration), remplies par `recordWorkedDay` (voir [Systeme de streak](#systeme-de-streak)).

Lire-modifier-ecrire sans transaction : verrou optimiste sur `updated_at` (trigger
`student_buddies_updated_at_trigger`). L'ecriture porte `.eq('updated_at', lu)` et `.select()` ;
0 ligne → relecture et nouvel essai, 3 au plus (`MAX_WRITE_ATTEMPTS`), puis abandon journalise
(jamais un succes silencieux). Deux envois simultanes ne perdent donc aucun theme, ne comptent le
jour travaille qu'une fois (une seule recompense de semaine tenue), et la remise a zero d'une
Constance perdue est reevaluee sur la ligne relue (un jour travaille arrive entre-temps n'est pas
efface). Jour « aujourd'hui » : jour UTC,
celui du plafond.

_Vérifié le 2026-12-08._

### Table `student_last_visits` (2026-10-21)

```
student_last_visits
├── student_id (FK profiles, PK, ON DELETE CASCADE)
├── last_visit_date (date, jour UTC de la derniere page vue, hors API)
├── welcome_back_on (date, NULL : jour du retour a feter, 2026-10-22)
└── week_celebrated_on (date, NULL : lundi de la derniere semaine fetee, 2026-11-12)
```

Lisible par le serveur seul : RLS sans aucune policy, droits retires a `anon` et `authenticated`
(ni l'eleve, ni le prof, ni l'admin). `record_student_visit(p_student_id, p_today) → date` (SECURITY
INVOKER, `service_role` seul) enregistre le jour et rend le jour du passage precedent (NULL au
premier) ; atomique, le jour enregistre ne recule jamais. Migration
`20261021210000_palotin_dernier_passage.sql`, preuve `tests/integration/palotin-dernier-passage.test.ts` ;
`welcome_back_on` : migration `20261022100000_palotin_retour_a_feter.sql`, preuve
`tests/integration/palotin-retour-a-feter.test.ts` ; `week_celebrated_on` : migration
`20261112131750_palotin_semaine_fetee.sql`, preuve `tests/integration/palotin-semaine-fetee.test.ts`.
Export RGPD : `gaming.dernier_passage`, `gaming.retour_a_feter` et `gaming.semaine_fetee` (`api/account/export`, lu au client service, filtre sur l'identite de la
session) ; mentionne dans `legal/confidentialite` (§ 3.2 et § 7).

_Vérifié le 2026-12-08._

### Table `buddy_skins`

Table sans code : `student_buddies.equipped_skin_id` y renvoie, mais aucun code ne lit
`buddy_skins` ni n'ecrit `equipped_skin_id` (les skins de la specification n'ont pas ete construits).
Le contenu de la table en base n'est pas verifiable ici (non vérifié le 2026-12-08).

_Vérifié le 2026-12-08._

---

## Contexte litteraire

Les Palotins apparaissent dans _Ubu Roi_ (1896) et _Cesar-Antechrist_ d'Alfred Jarry. Leurs noms sont des termes heraldiques :

- **Giron** : partition triangulaire d'un blason
- **Pile** : pointe triangulaire inversee sur un ecu
- **Cotice** : bande diagonale etroite

Jarry joue sur ces noms (quand Bougrelas coupe Giron en quatre, il devient un "gironne"). L'origine geometrique/heraldique des noms cree un lien naturel avec les mathematiques.

(Section litteraire, hors code : non vérifié le 2026-12-08.)

---

## Choix du Palotin

### Quand

**Depuis le 2026-12-08 (chantier `palotin-par-defaut`)** : l'eleve n'est plus arrete par le quiz a
son arrivee. Un Palotin **tire au hasard** (Giron, Pile, Cotice) lui est attribue des la creation
de son profil, par le trigger `assign_default_palotin` (AFTER INSERT ON `profiles`, role `student`,
migration `20261208091309_palotin_par_defaut`), quel que soit le chemin de creation (inscription,
parent, import, admin). Deux dates sur `student_buddies` :

- `chosen_at` : vide = tire au hasard, pas encore choisi ; rempli au choix (quiz ou changement) ;
- `choice_reminder_dismissed_at` : bandeau ferme.

Lues par l'eleve (sa ligne) et le prof (ses eleves), comme le reste de la fiche ; ecrites par le
serveur seulement. Les Palotins existants au 2026-12-08 ont `chosen_at` = leur date de creation ;
les eleves sans Palotin en ont recu un au hasard (rattrapage de la migration).

**Bandeau** `PalotinChoiceReminder` (accueil eleve, `StudentDashboard`) tant que `chosen_at` et
`choice_reminder_dismissed_at` sont vides : « Ton Palotin, c'est Pile. Choisis celui qui te
ressemble ! » [Choisir] [×]. « Choisir » ouvre le quiz, qu'on quitte par « Plus tard » (prop
`onCancel`) ; × appelle `POST /api/student/buddy/choice-reminder` (404 sans Palotin) : le bandeau
ne revient plus, sur aucun appareil.

**Choisir avant d'avoir choisi est gratuit et ne compte pas** : `POST /api/student/buddy`
(`chooseStudentPalotin`) remplace le Palotin tire (200), ou le cree s'il n'y en a pas (201), et note
`chosen_at` ; deja choisi → 409. `changeStudentPalotin` sur un Palotin tire fait de meme (cout 0,
`change_count` inchange). Ensuite, la regle du changement ci-dessous.

Le quiz plein ecran s'ouvre encore tout seul sur l'accueil (`PalotinPresence`) pour un eleve
**sans** Palotin (tirage manque). La page de choix doit etre refaite (autre chantier, David,
2026-12-08).

⚠️ Ordre de livraison : la migration avant le code (les schemas de reponse
`palotin-presence.ts` et `student-buddy-fetch.ts` exigent les deux dates).

_Vérifié le 2026-12-08._

### Comment — Quiz de personnalite + presentation

**Flow complet :**

1. Ecran titre : "Choisis ton Palotin !" avec les 3 silhouettes
2. 4 questions, une par ecran, reponses en gros boutons
3. Resultat : "On te suggere **[Palotin]** !", puis les 3 Palotins en cartes (le suggere en premier,
   marque « Suggere »), chacune avec son nom, son sous-titre et sa premiere replique d'onboarding
4. Cliquer une carte la choisit (pas de bouton « Choisir » separe)
5. Confirmation : "Tu pars avec [Palotin] ?" → « Oui, c'est parti ! » / « Non, revenir »

**Questions du quiz :**

**Q1 — "Un exercice te resiste. Tu fais quoi ?"**

- A) Je fonce, je teste des trucs jusqu'a ce que ca passe → Giron
- B) Je prends du recul, j'essaie de comprendre pourquoi ca coince → Pile
- C) Je demande un coup de main ou je regarde un exemple → Cotice

**Q2 — "Qu'est-ce qui te donne le plus envie de continuer ?"**

- A) Battre mon record ou aller plus vite que la derniere fois → Giron
- B) Comprendre un truc que je comprenais pas avant → Pile
- C) Voir que je progresse avec les autres → Cotice

**Q3 — "Tes potes diraient que tu es plutot..."**

- A) Celui/celle qui fonce en premier → Giron
- B) Celui/celle qui pose les questions bizarres → Pile
- C) Celui/celle qui met l'ambiance → Cotice

**Q4 — "Les maths pour toi c'est..."**

- A) Un defi a relever → Giron
- B) Un mystere a explorer → Pile
- C) Plus sympa quand on est bien accompagne → Cotice

**Scoring :** +1 par reponse au Palotin correspondant. Score max 4. En cas d'egalite, le premier dans l'ordre giron, pile, cotice est suggere (`scoreQuiz`) ; l'eleve choisit parmi les trois.

_Vérifié le 2026-12-08._

### Changement de Palotin

- **Premier changement gratuit** (droit a l'erreur)
- Ensuite : coute 50 gidouilles (`PALOTIN_CHANGE_COST`)
- **L'XP est toujours conservee** — on ne punit pas la progression

Mise en oeuvre (`changeStudentPalotin`, client service) : le prix est celui de la ligne
effectivement ecrite. Le changement (type + `change_count` + 1, en une ecriture) porte le verrou
optimiste sur `updated_at` : deux changements simultanes ne passent pas tous deux au prix du premier,
gratuit. Le debit vient ensuite, verrou optimiste sur le solde lu (`.eq('gidouilles', lu)`). Si le
debit echoue (solde insuffisant ou modifie a chaque essai, erreur), le changement est annule
(ecriture conditionnee sur le type et le compteur qu'il a poses) : jamais de debit sans changement.
Ce n'est pas une transaction : une coupure entre l'ecriture et le debit, ou une annulation qui
echoue (requete concurrente qui a relu et reecrit la ligne changee), peut laisser UN changement non
paye, journalise. Choix assume : un changement gratuit est moins grave qu'un eleve debite sans
changement. Reponses de `POST /api/student/buddy/change` : 404 sans Palotin, 400
meme Palotin ou solde insuffisant, 409 conflit repete.

_Vérifié le 2026-12-08._

---

## Specifie, jamais construit

La specification d'origine (septembre 2026) prevoyait ce qui suit ; rien n'existe dans le code ni
en base (verifie le 2026-12-08, `git grep` sur `src` et `supabase/migrations`). Ne pas le presenter
comme livre :

- **Indices par IA** : endpoint `/api/buddy-chat` (Groq), indices par session, personnalites IA des
  Palotins. Les Palotins ne donnent aucun indice.
- **Cartes VIP du Palotin** : actions `unlock_buddy_skin`, `buddy_xp_boost` (XP doublee 24 h),
  `streak_shield` (protege la Constance).
- **Skins** : six skins de niveau (niveaux 1, 4, 8, 12, 16, 20), skins VIP, « Palotin Royal »,
  accessoires visuels. La table `buddy_skins` existe, vide de code.
- **Deblocages par niveau** autres que `idle_lore` : bonus quotidien d'une gidouille au niveau 10,
  animations de connexion. Les anecdotes de niveau sont ecrites (`buddyAnecdotes`, 10 par Palotin) mais aucun ecran ne les affiche.
- **Role enseignant** : l'onglet Palotins montre, par classe, nom, Palotin, niveau (avec barre de
  progression), Constance et derniere activite (`teacher/gamification/buddies`), plus des agregats
  de classe (niveau moyen, Constance moyenne, effectif par Palotin) ; **pas** de mode silencieux de
  classe. Pas d'XP bonus enseignant (decision tenue).
- **Interactions sociales** : reactions entre Palotins de camarades connectes, icone du Palotin sur
  la page classe. Pas de classement des Palotins (decision tenue).
- **Animations Rive**, arcs narratifs, messages IA.

_Vérifié le 2026-12-08 (aucune trace de ces points dans `src` ni `supabase/migrations`, hors la table `buddy_skins`, ses types et `equipped_skin_id`)._
