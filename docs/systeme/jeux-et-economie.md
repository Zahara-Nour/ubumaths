---
rubrique: jeux
couvre:
  - 'src/lib/games/**'
  - 'src/lib/server/achievements/**'
  - 'src/lib/server/games/**'
  - 'src/lib/server/polonais-masque/**'
  - 'src/lib/server/marketplace/**'
  - src/lib/server/trade-partner-names.ts
  - src/lib/server/reward-journal-balance.ts
  - 'src/lib/server/riddle-*.ts'
  - 'src/lib/server/vip-card-*.ts'
  - 'src/lib/server/validation/{achievements,choose-cards,draw-vip-cards,exchange-cards,games,marketplace-rpc,minesweeper,minesweeper-multiplayer,minesweeper-rpc,minesweeper-tournament,navadra,reward-journal,rewards,riddles,vip-card-admin,vip-card-rpc,vip-cards,polonais-masque}.ts'
  - 'src/lib/stores/game/**'
  - 'src/lib/stores/{marketplace,minesweeper,multiplayer,rewardJournal,vipCardTemplates,holo-card,achievements}.svelte.ts'
  - 'src/lib/utils/{riddle-validator,riddle-badges,vip-cards,vip-card-modals,bonus-modals,holo-math}.ts'
  - 'src/lib/utils/game/**'
  - src/lib/client/validation/multiplayer-responses.ts
  - 'src/lib/components/teacher/{BonusReasonModal,VipCardUseDialog}.svelte'
  - 'src/lib/data/game/**'
  - 'src/lib/validation/{shop,marketplace}.ts'
  - src/lib/constants/vip-card-ui.ts
  - 'src/lib/types/{vip-card,vip-card-admin,marketplace,minesweeper,riddle,reward-journal,achievements,game}.ts'
  - 'src/lib/components/{vip-cards,marketplace,minesweeper,riddles,game,rewards,achievements}/**'
  - 'src/lib/components/{VipCard*,Gidouille*,BonusHistoryModal,StudentVipCardsModal,RewardsBlock}.svelte'
  - 'src/routes/(protected)/dashboard/navadra/**'
  - 'src/routes/(protected)/dashboard/student/{inventory,marketplace,minesweeper,riddles,vip-cards}/**'
  - 'src/routes/(protected)/dashboard/teacher/{gamification,minesweeper}/**'
  - 'src/routes/(protected)/dashboard/teacher/contenu/enigmes/**'
  - 'src/routes/(protected)/dashboard/admin/vip-cards/**'
  - 'src/routes/(protected)/games/**'
  - 'src/routes/(public)/games/**'
  - 'src/routes/(protected)/dev/cartes/**'
  - 'src/routes/api/{vip-cards,games,marketplace,riddles,rewards,achievements}/**'
  - 'src/routes/api/cron/riddle-of-the-day/**'
  - 'src/routes/api/teacher/rewards/**'
  - 'src/routes/api/admin/vip-cards/**'
  - 'src/routes/api/student/{bonus-history,gidouilles-activity,rewards}/**'
  - 'src/routes/api/students/*/vip-cards/**'
  - 'src/routes/api/classes/*/gidouilles/**'
  - 'src/lib/avatars/**'
  - 'src/lib/server/avatars/**'
  - 'src/lib/components/avatars/**'
  - 'src/routes/api/student/avatars/**'
verifie: 2026-12-08
---

# Les gidouilles, les cartes et les classements

> Remplace `vips/economy.md` (mars 2026), qui décrivait l'économie sans le code des jeux et citait
> huit migrations antérieures au baseline `20260616220000`. Les catalogues de prix, les estimations
> de revenu et la simulation Monte-Carlo de cette version sont **jetés** : les prix vivent en base
> (`vip_card_templates`, modifiés en prod), pas dans le code.
> Revérifiée en entier le 2026-12-08 (`verifie:`).

## En clair

### Ce que ça fait

Chiphre motive les élèves par le jeu sans sortir des mathématiques. Tout tourne autour d'une
monnaie, la **gidouille** :

- on en **gagne** en jouant (démineur, 2048, Mathémo, énigmes), en travaillant (étapes de la
  Chatterie, révision du jour terminée, victoires dans la Descente de la Vistule), en gagnant un
  tournoi de démineur, et quand le prof en donne ;
- on en **dépense** en **cartes VIP** (des privilèges que le prof accorde en classe : « Help ! »,
  « Trou de mémoire », « Batman & Robin »…), en pouvoirs de jeu (un indice au démineur ; annuler un
  coup, une bombe ou voir la tuile suivante à 2048 ; une lettre ou les voyelles à Mathémo), en
  avatars et en décorations pour ses Mathoux.

Chaque gidouille gagnée ou dépensée laisse une ligne au **journal**, avec sa raison : l'élève le
relit depuis la tuile « Gidouilles » de son accueil (« Journal des Gidouilles »), le prof depuis la
fiche de l'élève.

**Les jeux.** Le menu public « Jeux » mène au catalogue : Trio (trouver a × b ± c), Mathémo (un mot
de maths à deviner), Démineur, 2048, Cache-cache, les Comptes de Mère Ubu, les Épures d'Achras,
les Péages d'Empoche-les-Bains, et le Grand Prix
(la course lancée par le prof en classe, qui ne rapporte pas de gidouilles et a sa propre doc). Tous
les autres se jouent **sans compte** ; il faut être connecté pour gagner des gidouilles, entrer au classement et garder
ses statistiques.

**Cache-cache** (ex-« Polonais masqué », renommé le 2026-12-20) : une carte cachée se trouve parmi 24 cartes. L'élève choisit
d'abord son pack : **les entiers de 2 à 99** (questions « pair ? », « multiple de 3 ? », « chiffre
des unités 7 ? »…) ou **les fractions** (dénominateur de 2 à 10, valeur jusqu'à 3, affichées avec
une barre ; questions « plus grande que 1 ? », « égale à un entier ? », « dénominateur 4 ? »,
« peut-on la simplifier ? »…) ou **les figures** (triangles, quadrilatères, polygones jusqu'à 12
côtés, dessinés et codés : petit carré sur chaque angle droit, traits sur les côtés de même
longueur ; questions « 4 côtés ? », « un angle droit ? », « un axe de symétrie ? », « est-ce un
losange ? »…) ou **les courbes** (2de : droites, carré, inverse, racine, cube et valeur absolue,
déplacés ; tracées seules dans un quadrillage, pour x et y de −4 à 4, phrase dite une fois sous la
grille ; questions « affine ? », « croissante ? », « décroissante puis croissante ? »,
« s'annule-t-elle ? », « symétrique par rapport à l'axe des ordonnées ? »…). Une figure ou une
courbe se désigne par sa lettre dans la grille, de A à X (« Est-ce la figure K ? », « la courbe
K ») : son nom, ou sa formule (« y = x² − 4 »), n'apparaît qu'aux corrections et en fin de partie,
pour ne pas souffler les réponses. Une grille n'a jamais deux cartes qu'aucune question ne départage, ni deux fractions de
même valeur. Les quatre packs se jouent contre l'ordinateur et contre un camarade. L'élève cherche la carte cachée de l'ordinateur en posant des questions de
la liste du pack, et passe lui-même à la trappe les nombres éliminés. L'ordinateur cherche le sien de la même façon, et l'élève doit lui répondre
juste : une réponse fausse est corrigée, et l'ordinateur rejoue. Deux adversaires : le Galopin
(questions au hasard) et le Czar (questions qui coupent la grille au plus juste). En fin de
partie, un bilan montre les nombres passés à la trappe trop tôt et pourquoi. Rien n'est enregistré
en base ni récompensé ; la partie en cours est gardée dans le navigateur.
Un élève connecté peut aussi **défier un camarade de son école** : « Défier un camarade » donne un
lien à lui envoyer, valable une heure. Le défi se joue avec le pack choisi au-dessus (« Cartes : Les
fractions » sur l'invitation), figures et courbes comprises : en duel aussi, une figure ou une
courbe se désigne par sa lettre et n'est nommée (ou sa formule dite) qu'en fin de partie. Un élève qui a déjà une invitation ouverte la retrouve,
avec son pack. Le camarade l'ouvre et accepte, et la partie se joue en
direct, chacun sur son écran. Chaque élève voit sa carte cachée, sa trappe, les questions et les
réponses, jamais celle de l'autre avant la fin. Un joueur qui ne joue pas pendant
5 minutes perd ; la dernière minute est décomptée chez les deux. « Tes défis en cours » (3 parties
au plus, plus l'invitation ouverte) permet de reprendre une partie. Sans consentement parental, le
bouton est grisé. Les parties finies sont effacées au bout de 30 jours.
**Les Comptes de Mère Ubu** : une grille de nombres, le total de chaque ligne à sa droite et de
chaque colonne en dessous ; l'élève raye les nombres en trop jusqu'à ce que tout tombe juste
(« Vérifier » : les totaux faux passent en rouge, rien n'est perdu). Pour un élève connecté (avec consentement), chaque
grille vérifiée, juste ou fausse, compte comme une réponse à la question de même sorte : révisions
et points du programme. La **campagne** compte 15
registres, les mêmes pour tous, du plus simple (3 × 3, nombres de 1 à 9) au plus dur (5 × 5 de
relatifs), en passant par les décimaux ; un registre réussi ouvre le suivant, puis vient un
registre libre, une grille neuve à chaque partie. L'avancement est gardé sur l'appareil : sur un
autre, on repart du registre 1. Le **Compte du jour**, pour les élèves connectés, est la même
grille pour tous, une nouvelle chaque jour ; le classement de l'école compte les Comptes du jour
réussis dans le mois (prénom seul, jamais de temps) ; sans consentement parental, il n'est même pas
envoyé au navigateur. Une grille réussie rapporte comme les autres
jeux ; le serveur refait la grille et revérifie les cases rayées avant de payer. Le Compte de la
veille rendu après minuit est refusé : « Ce Compte était celui d'hier : voici celui du jour ».

**Les Épures d'Achras** : 20 constructions à la règle et au compas, les mêmes figures pour tous (médiatrice, milieu,
triangle équilatéral, bissectrice, perpendiculaire, hauteur, parallèle), chacune avec un **nombre de gestes** à ne pas
dépasser. Un geste est un trait encore là à la fin ; un trait effacé ou un point ne compte pas. L'épure est gagnée si
elle est juste et tient dans ce nombre. Juste mais plus longue (« Juste, mais en 5 gestes : on peut en 3. »), elle ne
rapporte rien mais ouvre la suivante, et compte comme une bonne réponse. Ni indice ni corrigé. Tout se joue sans
compte ; pour un élève connecté (avec consentement), chaque construction vérifiée compte comme une réponse, et la
première épure gagnée du jour rapporte une gidouille, une fois la construction rejugée par le serveur. L'avancement
est gardé sur l'appareil. L'**épure du jour**, pour les élèves connectés, est la même figure pour tous, une nouvelle
chaque jour : les 14 constructions se suivent (celles de la campagne, le centre d'un cercle, deux tangentes, et quatre figures
longues : hexagone, triangle et carrés), et la même revient deux semaines plus tard avec une autre figure. Le
classement de l'école compte les épures du jour gagnées dans le mois (prénom seul) ; juste mais trop longue, elle n'y
compte pas, mais on peut recommencer toute la journée. Celle de la veille rendue après minuit est refusée : « Cette
épure était celle d'hier : voici celle du jour » ; la réponse compte quand même.

**Les Péages d'Empoche-les-Bains** : un nombre entre dans une grille par la case en haut à gauche et sort en bas à
droite. Chaque case le change (« + 5 », « × (−2) ») ou le contrôle (« passe si > 3 ») ; l'élève trouve le chemin qui
donne la valeur demandée. Deux campagnes, ouvertes toutes les deux dès le départ : **Les Péages** (12 grilles, relatifs,
5e et 4e) et **Les Écluses de Turingrad** (9 grilles, « passe si |x − 2| < 5 », 2de). Réussir une grille ouvre la
suivante ; après la dernière, une grille libre, nouvelle à chaque partie. L'élève calcule seul : son nombre ne s'affiche
que dans les deux premières grilles de chaque campagne, qui ne comptent ni comme réponse ni pour les gidouilles. À la
sortie, « Vérifier » dit où le chemin casse ; le jeu ne montre jamais le corrigé. Chaque jour, un **Péage du jour**
(collège) et une **Écluse du jour** (lycée), les mêmes pour tous et jouables sans compte : réussir l'une, l'autre ou les
deux compte pour un jour au classement de l'école. Pour un élève connecté (avec consentement), chaque grille vérifiée
compte comme une réponse, et la première réussie du jour rapporte une gidouille, une fois le calcul refait par le serveur.

Trio ne rapporte rien. Le démineur a en plus des **tournois** (créés par le prof pour ses classes,
avec un podium payé en gidouilles), des statistiques et des succès.

<!-- capture: /games format=ordi -->

![Le catalogue des jeux, sans compte](images/jeux-catalogue.webp)

**Combien on gagne.** Jouer ne doit pas rapporter plus que travailler :

- la **première victoire du jour** à chaque jeu (énigmes comprises) rapporte **1 gidouille** ;
  les suivantes, rien ;
- chaque partie gagnée a une « valeur » (plus haute pour une partie difficile, rapide, sans aide,
  un long mot trouvé du premier coup, un gros score ; pour une énigme, sa difficulté × 3 au
  premier essai, × 2 au deuxième, × 1 ensuite) ; en fin de semaine, l'élève reçoit, pour chaque
  jeu joué, **la valeur de sa meilleure partie** (jusqu'à 8 gidouilles par jeu, 9 pour les
  énigmes) ;
- une réponse d'énigme que le prof valide à la main suit la même règle : 1 gidouille si c'est la
  première énigme gagnée **le jour où l'élève a répondu** (pas celui de la validation), inscrite
  au journal de l'élève ; sa valeur compte pour le record de la semaine de la réponse (depuis le
  2026-12-19, L203). Une validation faite après le versement du bonus de cette semaine ne le
  recalcule pas ;
- en fin de semaine aussi, **1 gidouille** à chaque élève qui n'a eu, dans la semaine, ni
  avertissement, ni retrait de gidouilles ou de carte pour avertissement ;
- quelques succès (premier 2048, 50 parties de Mathémo…) rapportent une fois quelques gidouilles.

**Les cartes VIP.** Chaque carte a une rareté (Commune, Rare, Épique, Légendaire), un prix
d'achat, un prix de revente, et parfois plusieurs charges. L'élève les **achète** dans la boutique
du Marché, ou les reçoit du prof (une carte choisie, ou une carte au hasard pour 3 gidouilles prises
sur son solde). Ses cartes sont dans la « Trappe à Trésors ». Pour se servir d'une carte en classe,
il **demande son activation** ; le prof approuve ou refuse. Certaines cartes s'activent seules.

<!-- capture: /dashboard/student/marketplace compte=eleve -->

![La boutique du Marché sur le téléphone d'un élève](images/jeux-boutique.webp)

<!-- capture: /dashboard/student/inventory compte=eleve -->

![La « Trappe à Trésors » (page « Mon Inventaire ») sur le téléphone d'un élève : la collection des cartes VIP, celles qu'il n'a pas encore sous cadenas](images/jeux-inventaire.webp)

**Le Marché.** Dans les classes où le prof l'active, le « Marché Polonais » a quatre onglets
(sur téléphone, des icônes seules) :
« Boutique » (les cartes VIP à vendre), « Avatars » (des images de profil achetées une fois pour
toutes), « Annonces » (les élèves mettent leurs cartes en vente ou en échange entre eux) et
« Activité ». Les échanges n'ont lieu qu'entre élèves de **la même école**, et une carte engagée
dans un échange est bloquée tant qu'il n'est pas fini. Les avatars s'achètent aussi depuis
« Mon profil », pour les élèves dont la classe n'a pas de Marché.

**Les énigmes.** Chaque jour, une « Énigme du jour » : celle que le prof a programmée, sinon une
énigme publiée tirée au sort (pas déjà sortie dans les 30 derniers jours, difficultés en
alternance). L'élève répond autant de fois qu'il veut ; la réponse est jugée tout de suite, ou
envoyée au prof quand l'énigme est à validation manuelle (« Réponse envoyée au professeur pour
validation »). Un classement de l'école montre qui en
a résolu le plus (prénom seulement).

**Les classements.** La page « Classements » (2048, Mathémo, Démineur) compare l'élève à sa
classe, à son niveau et à son école, jamais au-delà. Elle s'ouvre depuis le bouton
« Classement(s) » des pages du démineur, de 2048 et de Mathémo.

### Comment s'en servir

**L'élève** :

1. Jouer depuis « Jeux » ; la première victoire du jour à chaque jeu rapporte sa gidouille.
   Comptes de Mère Ubu : « Campagne » ou « Compte du jour », toucher un nombre pour le rayer,
   « Vérifier ». Épures d'Achras : « Campagne » ou « Épure du jour ». Péages d'Empoche-les-Bains :
   « Les Péages », « Les Écluses », « Péage du jour » ou « Écluse du jour », toucher les cases l'une après l'autre,
   « Vérifier ».
2. « Énigmes » (tuile de l'accueil) : « Énigme du jour », « Archives », « Classement », « Mon
   historique » (avec les badges). « Tenter l'énigme », puis « Réessayer » si c'est faux ou en
   attente du prof.
3. « Marché Polonais » (si la classe l'a) : « Boutique » → « Acheter » ; « Annonces » →
   « Nouvelle annonce » pour vendre ou échanger ; « Avatars » pour acheter et porter un avatar.
4. « Trappe à Trésors » : voir ses cartes, « Demander l'activation » (la carte passe « En attente
   d'approbation », puis « Activer » une fois approuvée), ou revendre une carte contre des
   gidouilles.
5. Page du démineur : « Tournois », « Voir mes statistiques », « Mes succès », « Classements ».

Sans le consentement parental (passée la période de grâce), l'élève est **en lecture seule** : il
ne lance pas de partie de démineur, ses scores de 2048 et de Mathémo ne comptent pas, il ne répond
pas aux énigmes, n'achète, ne tire, ne demande ni n'utilise aucune carte, aucun pouvoir, aucun
avatar, et le Marché lui est fermé (boutons grisés, « Consentement parental requis pour cette
action »). Il ne reçoit pas non plus les bonus de fin de semaine ; le prof peut toujours lui
donner des gidouilles à la main.

**Le prof** — entrée « Récompenses » du menu (pastille : demandes d'activation en attente) :

1. « Gidouilles » : un onglet par classe ; par élève, « − » / « + » avec une quantité, « Carte VIP
   (3 gidouilles) » pour une carte au hasard, « Voir Cartes » pour ses cartes (retirer, approuver,
   utiliser) ; en mode « Ajouter », offrir une carte choisie ; « − » / « + » pour toute la classe.
   Aucune raison n'est demandée pour des gidouilles ; seul le bonus (étoile) en demande une.
2. « Demandes d'activation VIP » : approuver ou rejeter les demandes d'activation, une à une ou en lot.
3. Onglet du Marché → « Paramètres » : « Activer le marché d'échange » pour la classe, nombre
   d'annonces par élève, nombre d'échanges par jour ; vues de l'activité, des échanges et des
   annonces.
4. Sur l'accueil, les boutons « Help ! », « Trou de mémoire », « Batman & Robin », « Mathémagie »,
   « Jeu », « Roue de la fortune » : la liste des élèves qui ont cette carte, pour la leur faire
   utiliser en classe (ou tirer un élève au sort).
5. « Mes contenus » → « Énigmes » : « Nouvelle énigme » (énoncé, correction, difficulté, mode de
   réponse), « Énigme du jour » (programmer une date), « Validations » (juger les réponses libres :
   « Valider (+N gidouilles) » ou « Refuser la réponse », avec un commentaire), « Statistiques ».
6. Page du démineur → « Gerer les tournois » → « Nouveau tournoi » : nom, description, classes,
   dates, difficulté, nombre de meilleures parties comptées (le classement se fait sur leur
   moyenne), places du podium et gidouilles par place.

**L'admin** — « VIP Cards » : crée et règle les modèles de cartes (nom, rareté, image, prix,
achetable ou non, nombre maximum par élève, charges) et les probabilités de tirage par rareté (60 /
25 / 12 / 3 % proposés). Les cartes et les prix se changent là, pas dans le code.

**Le parent** : il n'a aucune page de gidouilles, de cartes ou de Marché ; les jeux publics lui
sont ouverts comme à tous.

### Les décisions et pourquoi

- **Une gidouille par jour et par jeu** : jouer ne doit pas rapporter plus que travailler. Le
  plafond était d'abord commun à tous les jeux ; il est devenu « par jeu » à l'arrivée de 2048 et
  de Mathémo.
- **Le gros des gains vient de la meilleure partie de la semaine** : jouer beaucoup ne sert à
  rien, jouer bien, si.
- **Le travail de maths rapporte aussi** (2026-10-24, puis 2026-11-18) : étapes de la Chatterie (20
  au plus par 24 heures), révision du jour terminée (+2), victoires dans la Descente (4 au plus par
  24 heures). Les plafonds rendent la triche lente et visible.
- **Tout gain s'écrit au journal**, avec sa raison, pour que l'élève et le prof sachent d'où vient
  chaque gidouille.
- **Les gains et les scores sont décidés par le serveur** (octobre 2026) : un élève pouvait
  s'attribuer des gidouilles, se déclarer juste à une énigme, voler des cartes dans un échange ou
  modifier ses cartes en s'adressant directement à la base. Depuis, seul le serveur écrit.
- **L'école est la frontière** (ADR 0002) : Marché, échanges, classements, tournois, adversaire du
  démineur à deux, jamais un élève d'une autre école. Les parties et scores de chacun sont privés
  (2026-10-10) ; les classements ne montrent que le prénom.
- **Le démineur à deux ne rapporte rien** (2026-10-10) : rien ne vérifie la grille, deux complices
  pouvaient gagner sans fin. À rouvrir avec un anti-triche.
- **Les avatars aussi dans « Mon profil »** (2026-11-11) : le Marché n'est ouvert que dans les
  classes où le prof l'active (37 élèves sur 81 l'avaient alors).
- **Navadra et Evoland en pause** (2026-10-13) : deux jeux gardés dans le code, hors catalogue, sans
  travaux.
- **Les cartes se règlent dans l'appli** : la prod fait foi, pas le code.
- **Les Comptes de Mère Ubu** (2026-12-19, chantier `comptes-mere-ubu`) : premier défi passé par
  toute la chaîne. La grille est la même que dans les séries de questions ; depuis le 2026-12-23
  elle compte aussi comme une réponse en récréation ([ADR 0060](../adr/0060-reponses-comptees-partout-acquis-sur-deux-jours.md)). Campagne gardée sur l'appareil plutôt qu'en base (plus simple,
  sans donnée de plus) ; classement du Compte du jour au nombre de réussites du mois, jamais au
  temps (pas de chronomètre déguisé). Les défis restent hors des jeux de classe et de la Descente :
  trop longs pour leur rythme.
- **Les Épures d'Achras** (2026-12-23, chantier `epures-achras`) : deuxième défi passé par toute la chaîne. Une
  épure juste mais trop longue ouvre la suivante, pour ne bloquer personne. Épure du jour et classement ajoutés le
  2026-12-24 : toutes les constructions y tombent, même celles d'un niveau plus haut, pour que l'école joue la même ;
  seule une épure dans le nombre de gestes compte au classement, puisque chercher le chemin court est le jeu.
- **Les Péages d'Empoche-les-Bains** (2026-12-27, chantier `peages`) : troisième défi, premier pour le lycée. Deux
  campagnes pour que chacun commence à son niveau ; deux grilles du jour mais un seul classement, bien rempli, où faire
  les deux ne rapporte pas plus. Le nombre reste caché : affiché, il laisserait gagner en essayant au hasard, et fausserait
  la maîtrise, puisque chaque grille compte comme une réponse. La base garde le jour réussi, pas laquelle des deux grilles.

### Ce qu'on pourrait améliorer

- Libellés : la page du Marché s'appelle « Marketplace » alors que le menu dit « Marché Polonais »,
  l'onglet du prof « Marché » et la page « Marché d'échange » ; onglet « Rewards » au-dessus de « Gestion
  des Récompenses », admin en anglais (« VIP
  Cards »).
- Le catalogue des jeux n'a aucune présentation sous Trio, Mathémo, Démineur et 2048.
- Les classements ne s'ouvrent que depuis les pages des jeux, et les tournois que depuis celle
  du démineur : aucun n'est dans le menu.
- Les quatre cartes VIP de Mathémo s'affichent sans image (fichiers absents).
- En prod, aucune énigme du jour : une seule énigme en base, en brouillon (contenu à publier).
- L'échange direct de cartes ne vérifie pas le consentement côté serveur, alors que la vente et
  l'usage le font (à vérifier).
- Le démineur à deux n'a aucun lien dans l'interface, et ne rapportera rien tant qu'il n'a pas
  d'anti-triche.
- Navadra crédite encore ses gidouilles sans ligne au journal (à reprendre avec le jeu).

## À quoi ça sert

Motiver les élèves par le jeu sans sortir des mathématiques : des **jeux** (démineur, 2048,
Mathémo, Trio, énigmes) rapportent des **gidouilles** (monnaie virtuelle, `profiles.gidouilles`),
dépensées en **cartes VIP** (privilèges et pouvoirs accordés en classe par le prof) ou en
pouvoirs de jeu. Les cartes s'échangent sur le **marché** entre élèves d'une même école. Le
prof distribue aussi gidouilles et cartes à la main.

Le compagnon virtuel (Palotins) a sa propre doc : [buddy-palotins.md](buddy-palotins.md). Le
tableau des Palotins du prof (`teacher/gamification/buddies`) affiche la Constance Royale en
semaines tenues d'affilée, telle que l'élève la voit (`displayedConstance`). Il lit chaque classe
par `fetchClassMembersWithBuddies` (`src/lib/server/buddy-class.ts`) : le Palotin s'embarque à
travers le profil de l'élève (embarqué directement depuis `class_members`, PostgREST le résolvait
vers `profiles` et la page restait vide) ; preuve contre PostgREST : `tests/integration/palotins-vue-prof.test.ts`. L'onglet voisin
« Mathoux » (`teacher/gamification/mathoux`) montre les Mathoux des élèves par classe : voir
[mathoux.md § Vue du professeur](mathoux.md#vue-du-professeur).
Les tables, une par une : [base-de-donnees-tables.md](base-de-donnees-tables.md) (sections
« Jeux, défis et récompenses » et « Marché »).

_Vérifié le 2026-12-08._

## Carte du code

### Les jeux branchés

Catalogue : `src/routes/(public)/games/+page.svelte` (Trio, Mathémo, Démineur, 2048, Cache-cache
masqué ; Navadra commenté). Il mène aussi au Grand Prix (`/grand-prix?depuis=jeux`, connexion requise), course
lancée par le prof en classe, sans gidouilles (cf. [grand-prix.md](grand-prix.md)).

| Jeu                            | Page                                                            | API / logique                                                                                                                                                                                                                                                  | Gidouilles                                      |
| ------------------------------ | --------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------- |
| **Démineur**                   | `src/routes/(public)/games/minesweeper/+page.svelte`            | `src/routes/api/games/minesweeper/` (start, `[id]/complete`, hint, detect, undo, loss) ; store `src/lib/stores/minesweeper.svelte.ts`                                                                                                                          | oui, par `complete_minesweeper_game`            |
| **2048**                       | `src/routes/(public)/games/2048/+page.svelte`                   | logique pure `src/routes/(public)/games/2048/game-logic.ts` ; `src/routes/api/games/2048/scores/+server.ts`                                                                                                                                                    | oui, `src/lib/server/games/reward-2048.ts`      |
| **Mathémo** (mot)              | `src/routes/(public)/games/mathemo/+page.svelte`                | `src/routes/(public)/games/mathemo/game.svelte.ts` ; `src/routes/api/games/mathemo/scores/+server.ts`                                                                                                                                                          | oui, `src/lib/server/games/reward-mathemo.ts`   |
| **Cache-cache**                | `src/routes/(public)/games/cache-cache/+page.svelte`            | logique pure `src/lib/games/polonais-masque/` ; composants `src/lib/components/game/polonais-masque/` ; duel : `src/routes/api/games/polonais-masque/duel/`                                                                                                    | oui, `src/lib/server/polonais-masque/reward.ts` |
| **Comptes de Mère Ubu**        | `src/routes/(public)/games/comptes/+page.svelte`                | grilles `src/lib/games/comptes/comptes.ts`, avancement `progression.ts` ; partie `src/lib/components/game/comptes/ComptesPartie.svelte` ; `src/routes/api/games/comptes/+server.ts` → `src/lib/server/games/comptes.ts` (grille retirée et rejugée)            | oui, `record_game_reward` type `comptes`        |
| **Épures d'Achras**            | `src/routes/(public)/games/epures/+page.svelte`                 | épures `src/lib/server/games/epures-modeles.ts`, juge `src/lib/games/epures/epures.ts`, avancement `progression.ts` ; partie `src/lib/components/game/epures/EpurePartie.svelte` ; `src/routes/api/games/epures/+server.ts` → `src/lib/server/games/epures.ts` | oui, `record_game_reward` type `epures`         |
| **Péages d'Empoche-les-Bains** | `src/routes/(public)/games/peages/+page.svelte`                 | grilles `src/lib/games/peages/peages.ts`, avancement `progression.ts` ; partie `src/lib/components/game/peages/PeagesPartie.svelte` ; `src/routes/api/games/peages/+server.ts` → `src/lib/server/games/peages.ts` (grille retirée, calcul refait)              | oui, `record_game_reward` type `peages`         |
| **Trio** (a × b ± c)           | `src/routes/(public)/games/trio/+page.svelte`                   | tout dans `src/routes/(public)/games/trio/Trio.svelte`                                                                                                                                                                                                         | non                                             |
| **Énigmes**                    | `src/routes/(protected)/dashboard/student/riddles/+page.svelte` | `src/routes/api/riddles/[id]/submit/+server.ts` ; validation `src/lib/utils/riddle-validator.ts`                                                                                                                                                               | oui, par `submit_riddle_attempt`                |

Côté prof, les énigmes se gèrent sous `src/routes/(protected)/dashboard/teacher/contenu/enigmes/`
(création, énigme du jour, validation des réponses libres, stats). L'énigme du jour, quand le prof n'en
a pas programmé, est choisie par `src/lib/server/riddle-auto-select.ts` (énigme publiée, absente
des 30 derniers jours, difficulté 1 → 2 → 3 tournante, repli sur toute difficulté sinon) via `src/routes/api/cron/riddle-of-the-day/+server.ts` :
cron Vercel chaque jour à 00:05 UTC, ou bouton admin. Elle écrit avec le client service (la
policy d'INSERT de `riddle_of_the_day` exige `selected_by = auth.uid()`) et ne remplace jamais
une énigme choisie à la main. `api/riddles/auto-select-daily` ne garde que le GET de statut.

Énoncé (`riddles.statement`) et correction (`riddle_solutions.correction`) sont écrits en
**ubumark** par `RiddleForm.svelte` (lu dans chaque éditeur à l'envoi, `getMarkdown()`) et rendus
par `MarkdownRenderer` (carte élève, énigme du jour, pages du prof).

_Vérifié le 2026-12-19._

### Démineur : tournois et multijoueur

- **Tournois** — créés par le prof (`src/routes/(protected)/dashboard/teacher/minesweeper/tournaments/`),
  joués par l'élève (`src/routes/(protected)/dashboard/student/minesweeper/tournaments/`), API sous
  `src/routes/api/games/minesweeper/tournaments/`. Validation : `src/lib/server/validation/minesweeper-tournament.ts`
  (`podium_rewards` : 0 à 100 gidouilles par place). Ciblés par classe
  (`minesweeper_tournament_classes`, `can_participate_in_tournament`) ; score par
  `calculate_tournament_score` ; podium versé par `finalize_tournament`.
- **Multijoueur** — `src/routes/(protected)/games/minesweeper/multiplayer/+page.svelte`, store
  `src/lib/stores/multiplayer.svelte.ts`, API sous `src/routes/api/games/minesweeper/multiplayer/`,
  file d'attente `join_multiplayer_queue` (même difficulté, ±200 de classement, saison = mois).
  Réparé par `supabase/migrations/20261003211000_rpc_lot4_multijoueur_vues.sql` : il n'avait
  jamais pu démarrer. **Aucun lien de l'interface ne mène à cette page** (URL directe seulement).
- **Succès** du démineur : `minesweeper_achievements`, pages `stats/` et `achievements/` sous
  `src/routes/(protected)/dashboard/student/minesweeper/`.
- **Temps de référence** par cycle : `minesweeper_reference_times`, lus par
  `get_minesweeper_reference_time`, recalculés par `run_recalculate_minesweeper_ref_times`.

_Vérifié le 2026-12-08._

### Jeux présents mais pas au catalogue

Navadra et Evoland sont **en pause de développement** (décision de David, 2026-10-13) : gardés
dans le code, hors catalogue, sans travaux tant qu'ils ne reprennent pas.

- **Navadra** (combats de monstres, sorts) : routes `src/routes/(protected)/dashboard/navadra/`
  (hub, `combat/`, `spells/`), tables `game_players`, `game_spells`, `game_combats`,
  `game_monsters`…, stores `src/lib/stores/game/`. Retiré du catalogue (entrée commentée). Le hub
  ne mène qu'à `combat/` et `spells/` : ses quatre liens vers des routes inexistantes
  (`achievements`, `leaderboard`, `profile`, `tutorial`) ont été retirés le 2026-10-13.
  Le trigger `trigger_award_gidouilles_on_combat_victory` (fonction `award_gidouilles_on_victory`,
  `xp_gained / 10 + 5`) crédite sans écrire `gidouilles_activity`. Les défis du combat
  (`game_challenges`, écrits par le prof seul) passent par `src/lib/utils/game/challenge-variables.ts` :
  une expression n'y est évaluée que si elle est purement arithmétique (T5, 2026-10-13), sinon
  `NaN`.
- **Evoland** (moteur d'aventure, `src/lib/games/evoland/`) : page `src/routes/(public)/games/evoland/+page.svelte`,
  aucun lien vers elle ; exclue du plan du site (`src/lib/seo/sitemap-pages.ts`).

_Vérifié le 2026-12-19._

### Cache-cache

Devinette par élimination, chantier clos `docs/archive/wip/qui-est-ce-progress.md`. Ex-« Polonais masqué » :
le code, la base et l'API gardent `polonais` ; seules les pages ont changé d'adresse
(`/games/cache-cache`, `src/lib/games/polonais-masque/paths.ts`), et les anciennes
(`/games/polonais-masque/**`) redirigent en 301 vers les nouvelles. Partie solo contre
l'ordinateur, sans compte ni table. Duel par lien entre élèves d'une même école (lots 3b et 3c).
Gidouilles (lot 6) : une victoire d'élève, en solo ou en duel, rapporte la gidouille du jour
(type `cache_cache`) ; `src/lib/server/polonais-masque/reward.ts` la verse, la fin de partie dit
« +1 gidouille », « déjà gagnée », ou invite le visiteur à se connecter (calcul de la valeur :
§ Invariants).

- `src/lib/games/polonais-masque/` — logique pure, sans écran : packs (`pack-id.ts` : `PACK_IDS`,
  et `DUEL_PACK_IDS`, les packs du duel, tous depuis le lot 7c (un pack neuf en duel = sa valeur
  dans `polonais_duels_pack_check` et dans `DB_PACKS` de `duel.ts`) ; `packs.ts` : titre, `note`
  dite au-dessus de la grille en solo comme en duel, `PACK_WORDS` pour accorder « nombre » / « figure » / « courbe »,
  `cardLetter` (figures et courbes), `cardName` « la figure K » pendant la partie, `cardReveal`
  avec le nom ou la formule en fin de partie), fractions (`fractions.ts`), figures (`figures.ts` :
  catalogue et questions ; `figure-geometry.ts` : propriétés et marques calculées depuis les
  sommets ; `figure-drawing.ts` : le dessin codé, des mêmes calculs que les réponses), courbes
  (`curves.ts` : catalogue par famille et coefficients, réponses calculées exactement ;
  `curve-drawing.ts` : tracé échantillonné depuis `evaluateCurve`, coupé aux trous, et
  quadrillage), questions du pack 2-99
  (`questions.ts`, avec `questionFact` pour les phrases de correction et `questionKey`), tirage
  (`grid.ts`), arbitre en fonctions pures (`referee.ts` : un coup rend un nouvel état ou un refus,
  jamais d'exception ; `wrongTraps` pour le bilan), ordinateur (`computer.ts`, niveaux `galopin`
  et `czar`), enchaînement de la partie solo (`solo.ts` : l'élève est le joueur 0 et commence) et
  sauvegarde (`storage.ts`).
- **Ajouter un pack** : sa valeur dans `PACK_IDS` (et `DUEL_PACK_IDS`, `DB_PACKS`, la contrainte
  `polonais_duels_pack_check` par migration pour le duel), sa ligne dans `PACK_BONUS`
  (`src/lib/games/polonais-masque/reward.ts`), sa `note` éventuelle (dite en solo et en duel), et
  `LETTERED_PACKS` si ses cartes portent une lettre (`CardFace` et `EndReport` ont alors besoin de
  `grid`). Le tirage veut assez de **profils** distincts pour 24 cartes (figures : 28, courbes : 30) :
  une carte retouchée qui en fusionne deux peut faire échouer le tirage, les tests le disent.
- `src/lib/components/game/polonais-masque/` — `PolonaisMasque.svelte` (choix de l'adversaire,
  panneau du tour, minuterie de l'ordinateur), `CardGrid.svelte` (grille, boutons bascule de la
  trappe), `CardFace.svelte` (une carte : entier, fraction à barre, figure ou courbe en SVG avec sa lettre),
  `EndReport.svelte` (bilan).
- Sauvegarde : `localStorage`, clé `polonais-masque:solo`. Elle est relue par Zod puis vérifiée
  (cartes cachées dans la grille et distinctes, questions de la liste seulement, phase cohérente) ; une
  sauvegarde illisible est ignorée et l'élève revient au choix de l'adversaire.
- L'arbitre fait confiance à son appelant : l'API du duel borne les entrées par Zod
  (`src/lib/server/validation/polonais-masque.ts` : une question est une **clé** de la liste d'un
  pack du duel ; une carte va de 0 à 161 ; le pack d'un défi est `{ pack }`, les entiers par
  défaut ; le
  joueur n'est jamais reçu, il se déduit de la session ; trappe de 24 cartes au plus).
- **Duel, le serveur** — `src/lib/server/polonais-masque/duel.ts` : créer (une invitation d'une
  heure ; l'élève qui en a déjà une la retrouve), lire, rejoindre, jouer, trappe, « Tes défis en
  cours ». Élève d'une école seulement ; consentement parental exigé pour tout ce qui écrit.
  - Packs (lot 4c) : le pack est écrit à la création seulement (`integers_2_99` ou `fractions` en
    base, `DB_PACKS`) ; grille, questions, trappe et devinette sont relues et vérifiées avec le
    pack de la partie, jamais avec celui que le client envoie. La vue, l'invitation et « Tes défis
    en cours » portent `pack` ; la page montre les fractions par `CardFace`.
  - Tout passe par le client service_role après vérification de l'identité ; la base n'accepte
    aucune écriture client. La garde de la base (école, invitation ouverte, une invitation, 3
    parties) reste la référence : le module traduit ses refus.
  - Un coup n'est écrit que si la partie n'a pas bougé (`version` lue par la page) et si les 5
    minutes ne sont pas écoulées ; sinon 409 `stale`. Chaque lecture et chaque coup constatent
    d'abord le délai (`polonais_duels_settle`). La trappe n'est pas un coup : ni version, ni
    annonce, ni délai ; la page envoie l'ensemble de ses cartes, l'arbitre date les nouvelles.
  - Ce qui n'est jamais rendu : la carte cachée de l'autre avant la fin (la vue n'a pas la clé
    `opponentSecret`), sa trappe, et quoi que ce soit (prénom compris) à un élève d'une autre
    école, qui reçoit le même 404 qu'une partie inconnue.
  - Annonces : `src/lib/server/polonais-masque/announce.ts`, canal privé `polonais:<id>`,
    événement `moved`, `{ version }` seulement.
- Routes `src/routes/api/games/polonais-masque/duel/` : `GET` (mes défis) et `POST` (créer) ;
  `[id]` `GET` ; `[id]/join` `POST` ; `[id]/move` `POST` ; `[id]/trap` `PUT`. Tests :
  `tests/integration/polonais-duel-serveur.test.ts`, `src/lib/server/validation/__tests__/polonais-masque.test.ts`.
- **Duel, l'écran** — page `src/routes/(public)/games/cache-cache/duel/[id]/` : son `load`
  envoie un visiteur à la connexion (`redirectTo`), dit « Seuls les élèves jouent en duel. » à un
  autre rôle, et sinon rend ce que rend `readDuel` (partie, ou invitation d'un camarade de l'école),
  ou le refus du serveur.
  - `DuelBoard.svelte` : invitation (« Accepter »), attente du créateur (lien, « Copier », et
    « Partager » sur écran tactile), partie, fin (raison écrite, « Nouveau défi »). Il reprend
    `CardGrid` et `EndReport`. Une vue plus ancienne que celle affichée est ignorée ; un 409 est
    relu sans alerte ; la trappe s'affiche tout de suite et la réponse du serveur fait foi.
  - Relecture de la partie : à l'annonce `moved` (canal `duel-channel.ts`, ouvert seulement une fois
    l'élève joueur, la policy refusant les autres), toutes les 30 s, au retour au premier plan, et
    quand le délai de 5 minutes est passé (la fin n'est constatée qu'à la lecture).
  - Textes en fonctions pures : `src/lib/games/polonais-masque/duel-display.ts` (qui doit jouer,
    compte à rebours de la dernière minute, texte de fin, corrections, ligne de la liste).
  - Page du jeu : `DuelList.svelte` (« Tes défis en cours ») au-dessus, `DuelChallenge.svelte` sous
    le choix de l'adversaire (snippet `challenge` de `PolonaisMasque`).

_Vérifié le 2026-12-19._

### Économie

| Rôle                                  | Où                                                                                                                                                                                                                                                                                                                           |
| ------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Récompense de partie (cap journalier) | `record_game_reward` (SQL)                                                                                                                                                                                                                                                                                                   |
| Bonus hebdomadaires                   | `run_weekly_best_bonuses` → `award_weekly_best_bonuses` ; `run_weekly_rewards` (pg_cron, hors dépôt)                                                                                                                                                                                                                         |
| Gestes du prof                        | `src/routes/api/teacher/rewards/` (`update-student`, `update-student-bonus`, `update-class`, `grant-specific-vip-card`, `use-vip-card`) ; écran `src/routes/(protected)/dashboard/teacher/gamification/rewards/GidouillesTab.svelte`                                                                                         |
| Journal des gains                     | `gidouilles_activity` → trigger `trigger_log_gidouilles_to_events` → `reward_events` ; `src/routes/api/rewards/journal/+server.ts`, `src/lib/server/reward-journal-balance.ts` ; lu par `rewardJournalStore` (fenêtre `StudentJournalModal` de l'accueil élève, page prof `/dashboard/teacher/students/[studentId]/journal`) |
| Succès (achievements)                 | `src/lib/server/achievements/service.ts`, `process_achievement_event` ; versement `src/lib/server/achievements/credit-gidouilles.ts` ; toast « Succès débloqué » en direct : [realtime.md](realtime.md)                                                                                                                      |
| Cartes VIP : boutique, vente          | `src/routes/api/vip-cards/shop/+server.ts`, `purchase/`, `sell/` → `purchase_vip_card`, `sell_vip_card`                                                                                                                                                                                                                      |
| Cartes VIP : tirages                  | `src/routes/api/rewards/draw-vip-cards/+server.ts` → `draw_multiple_vip_cards` ; prix `VIP_CARD_COST` dans `src/lib/utils/vip-cards.ts`                                                                                                                                                                                      |
| Cartes VIP : activation par le prof   | `request_vip_card_activation`, `approve_vip_card`, `reject_vip_card`, `use_vip_card` ; onglet `ActivationRequestsTab.svelte`                                                                                                                                                                                                 |
| Cartes VIP : admin                    | `src/routes/(protected)/dashboard/admin/vip-cards/+page.svelte`, `src/routes/api/admin/vip-cards/` ; Zod `src/lib/server/validation/vip-card-admin.ts`                                                                                                                                                                       |
| Inventaire élève                      | `src/routes/(protected)/dashboard/student/inventory/+page.svelte` (`vip-cards/collection` y redirige)                                                                                                                                                                                                                        |
| Marché                                | `src/routes/(protected)/dashboard/student/marketplace/`, `src/routes/api/marketplace/`, `src/lib/server/marketplace/`, `src/lib/stores/marketplace.svelte.ts`                                                                                                                                                                |
| Marché (prof)                         | `src/routes/(protected)/dashboard/teacher/gamification/marketplace/+page.svelte`                                                                                                                                                                                                                                             |
| Boutique d'avatars                    | `src/routes/api/student/avatars/` (`GET` catalogue, `buy/`, `wear/`) → `buy_avatar`, `set_worn_avatar` ; `src/lib/server/avatars/shop.ts` ; écran `src/lib/components/avatars/AvatarShopSection.svelte` (Marché et « Mon profil »)                                                                                           |

Les cartes possédées vivent dans `profiles.vip_cards` (jsonb), le catalogue dans
`vip_card_templates`, les probabilités de tirage dans `vip_card_config`, le journal dans
`vip_cards_activity`.

_Vérifié le 2026-12-08._

### Classements

| Classement                                        | Où                                                                                                                                                              | Bornage                                                               |
| ------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------- |
| **Classements unifiés** (2048, Mathémo, Démineur) | `src/routes/(protected)/games/leaderboards/+page.server.ts` → `game_leaderboard`, `minesweeper_scoped_leaderboard` ; constantes `src/lib/games/leaderboards.ts` | portée `class` / `grade` / `school`, toutes bornées par `my_school()` |
| Tournoi                                           | `src/routes/api/games/minesweeper/tournaments/[id]/standings/+server.ts`                                                                                        | classes du tournoi                                                    |
| Comptes du jour                                   | `src/routes/(public)/games/comptes/+page.server.ts` (`comptes_school_leaderboard`)                                                                              | école (`my_school()`), mois de Paris                                  |
| Épures du jour                                    | `src/routes/(public)/games/epures/+page.server.ts` (`epures_school_leaderboard`)                                                                                | école (`my_school()`), mois de Paris                                  |
| Jours réussis aux Péages                          | `src/routes/(public)/games/peages/+page.server.ts` (`peages_school_leaderboard`)                                                                                | école (`my_school()`), mois de Paris                                  |
| Énigmes                                           | `src/routes/(protected)/dashboard/student/riddles/leaderboard/+page.server.ts` (`riddle_school_leaderboard`)                                                    | voir Doutes                                                           |

Les succès n'ont pas de classement : la fonction `get_achievement_leaderboard` existe encore en base, fermée à
tout compte connecté (migration `20261227102509`), et aucun code ne l'appelle.

Les classements des Comptes, des Épures, des Péages, des énigmes, de 2048, de Mathémo et du Démineur refusent
aussi en base un élève sans consentement parental valide (`has_full_access`, migrations `20261227095315`,
`20261227102045` et `20261227105214`) : aucune ligne. La page des énigmes, la page « Classements » et les statistiques
du démineur affichent alors « Consentement parental requis pour voir le classement ».

Le classement d'un **tournoi** suit la même règle (migration `20261228060220`) : sans consentement valide, l'élève voit
le tournoi et ses parties, mais ni le classement, ni les parties, ni la fiche des co-participants. Les autres élèves
y lisent le prénom seul ; la vue `minesweeper_tournament_standings` ne donne le nom qu'au prof et à l'admin.
Le prénom vient de `tournament_player_name`. ⚠️ La vue garde aussi sa jointure directe sur `profiles` :
`finalize_tournament` la lit sans élève connecté ; sans elle, aucune récompense ne serait distribuée.

Les scores qui nourrissent ces classements s'écrivent **par le serveur** : `upsert_2048_score`
(lot 3, Q141) et `upsert_mathemo_score` (client service depuis `20261016100400` ; garde : client
service seul : EXECUTE retiré à `authenticated` par `20261016100700` — la fonction
ajoute `p_score` au total sans borne, seule la route le calcule et le borne). Le score reste
déclaré par le navigateur, puisque le jeu tourne côté client.

Les RPC de classement unifié sont dans `supabase/migrations/20260616230000_fix_leaderboard_union_order_by.sql`.

_Vérifié le 2026-12-19._

## Invariants

### Gidouilles : sources et plafonds

1. **Une gidouille par jour et par type de jeu.** Depuis `20261219210445`, un verrou consultatif par élève, jeu et jour
   (`pg_advisory_xact_lock`) sérialise les appels : avant, des appels simultanés lisaient tous
   « pas encore de victoire aujourd'hui » et versaient chacun leur gidouille (audit du
   2026-12-19 : 12 appels, 12 gidouilles ; preuve `tests/integration/comptes-mere-ubu.test.ts`).
   Côté prof, `validate_riddle_attempt` verrouille la tentative qu'il lit (`FOR UPDATE`,
   `20261221111400`, L216) : deux validations simultanées de la même réponse (double clic, deux
   onglets), la seconde attend, puis échoue sur « Attempt not found or already validated » au lieu
   d'écraser le verdict (preuve `tests/integration/enigme-validee-a-la-main.test.ts`).
   `record_game_reward` (baseline) n'accepte que
   `minesweeper`, `riddle`, `2048`, `mathemo` (et `comptes` depuis `20261219210445`, `cache_cache` depuis `20261220112436`, `epures` depuis `20261223215719`, `peages` depuis `20261227083736`), et verse `1` à la première victoire du jour **de ce
   type de jeu** (`daily_game_rewards.is_first_win_of_day`), `0` ensuite. ⚠️ L'ancienne doc disait
   le cap « partagé entre jeux » : c'est faux depuis l'ajout de 2048 et Mathémo (commentaire de la
   fonction : « 1 gidouille/day PER GAME TYPE »). Elle n'accepte que le **serveur** (client
   service : routes 2048 et Mathémo ; appels imbriqués par `complete_minesweeper_game` et
   `submit_riddle_attempt`, SECURITY DEFINER), refuse l'appel sans identité (`20261016100200`), exige le rôle `student` et une
   récompense théorique entre 0 et 1000. L'EXECUTE est retiré à `authenticated`
   (`20261016100700`) : un élève ne s'attribue plus la gidouille du jour de chaque type sans
   jouer. Depuis `20261218233308` (L203), son corps vit dans `credit_daily_game_reward`, fonction
   interne qu'aucun rôle d'API n'exécute (pas même le client service) : `record_game_reward` garde
   la garde de l'appelant et l'appelle, `validate_riddle_attempt` (le prof valide une énigme à la
   main) l'appelle aussi, pour la première victoire de l'élève sur cette énigme, avec le moment
   de la réponse (`p_played_at`) : le jour compté est celui de la réponse. La
   date et la semaine sont celles du fuseau et de la `week_config` de l'école
   (`calculate_week_boundaries`).
2. **La récompense théorique ne sert qu'au bonus hebdomadaire.** Chaque partie gagnée met à jour
   `weekly_best_rewards` (meilleure récompense théorique de la semaine, **par type de jeu**).
   Calcul par jeu :
   - **Démineur** (`complete_minesweeper_game`, baseline) : base 1 / 3 / 6 (débutant /
     intermédiaire / expert) × `GREATEST(0.7, 1.3 − 0.3 × temps / temps_de_référence)` ×
     (1 − pénalité d'indices), bornée à [0,30 ; 8,00]. Pénalités cumulées : `0,10 / 0,22 / 0,35`
     (indices payés en gidouilles) et `0,05 / 0,11 / 0,17` (indices par carte VIP), plafond 0,50.
     Temps de référence par défaut 180 / 600 / 1200 s si la table n'a rien.
   - **Énigmes** : `calculate_riddle_gidouilles` = difficulté × 3 / 2 / 1 (1ᵉʳ, 2ᵉ, 3ᵉ+ essai).
   - **2048** : `calculate2048TheoreticalReward`, interpolation linéaire entre cinq points
     (`[1000, 0,5]` … `[50000, 8]`, plafond 8) ; rien sous `REWARD_2048_MIN_SCORE` (1000).
   - **Comptes de Mère Ubu** : `valeurDe` (`src/lib/games/comptes/comptes.ts`), fixe par
     partie : registres 1 à 3 → 1, 4 à 6 → 2, 7 à 9 → 4, 10 à 12 → 5, 13 à 15 et libre → 6,
     Compte du jour → 4. Chaque grille vérifiée, juste ou fausse, est d'abord enregistrée comme réponse
     (`recordStudentAttempt`, lieu `recreation`) au modèle de même sorte et de même taille
     (`src/lib/server/games/comptes-modele.ts`) : registres 1 à 3 → entiers, petite grille ; 4 à 9 et
     Compte du jour → entiers, grande ; 10 à 12 → décimaux, grande ; 13 à 15 et libre → relatifs,
     grande. Les modèles d'entiers n'ont pas de point du programme : révisions seulement. Un échec de
     cet enregistrement se journalise sans toucher à la gidouille ; « Réessayer » la gidouille (`renvoi`)
     ne recompte pas la réponse. Le Compte d'hier rendu après minuit (409) compte comme réponse, sans
     gidouille. Versée seulement si la grille, retirée de sa graine par le serveur, est
     juste avec les cases envoyées. Route bornée à 20 grilles par minute et par élève
     (`rateLimit`). Limite connue : l'avancement de la campagne vit dans le navigateur, le
     serveur ne sait donc pas si l'élève a ouvert un registre ; la solution d'un registre se
     calcule depuis le code de la page. Le gain reste borné par les plafonds (1 par jour, 6 au
     bonus de la semaine).
   - **Épures d'Achras** : `valeurEpure` (`src/lib/games/epures/campagne.ts`), fixe par épure : 1 à 6 → 2, 7 à 12 → 3,
     13 et 14 → 4, 15 à 20 → 5. Une épure = une variation d'un modèle publié et une graine fixe
     (`src/lib/server/games/epures-modeles.ts`, lu au client anonyme) : corriger le modèle corrige l'épure ;
     modèle dépublié → épure « indisponible », qui ne bloque pas la suivante. La page et le serveur jugent avec le
     même `jugerEpure` (`src/lib/games/epures/epures.ts`, juge du bloc) : `gagnee`, `trop_longue`, `fausse`.
     `rendreEpure` (`src/lib/server/games/epures.ts`) enregistre chaque construction comme réponse au modèle (lieu
     `recreation`, jamais le tracé ; trop longue = réponse juste), puis verse la gidouille si elle est gagnée ;
     `renvoi` et limite de 20 par minute comme les Comptes. Avancement : `src/lib/games/epures/progression.ts`
     (épures gagnées, épures justes). Limites connues : le texte du bloc, solution de l'auteur comprise, est dans la
     page (comme dans une série libre) ; le serveur ne sait pas quelles épures l'élève a ouvertes. Gain borné par les plafonds.
     **Épure du jour** (valeur 4) : `lireEpureDuJour` prend, parmi les modèles **publiés** de `MODELES_DU_JOUR`, celui
     du rang du jour (jours depuis 1970, date de Paris), une autre variation à chaque tour et une graine tirée de la
     date ; publier ou dépublier un modèle change donc l'épure du jour en cours. Les figures
     longues (lot 3 : hexagone, triangle et carrés) y sont à trois jours au moins l'une de l'autre. Un modèle créé s'ajoute à cette liste
     à la main (un test le rappelle dès que son fichier a un `id`). Gagnée, elle s'écrit dans `epures_daily_wins`
     **avant** la réponse et la gidouille : si l'écriture échoue (500), l'élève renvoie tout. Celle d'hier (409
     `epure_perimee`) compte comme réponse, sans gidouille ni classement ; une date future ou impossible rend 400. La page renvoie l'`empreinte` de la
     figure : changée entre-temps, 404 et rien n'est compté.
   - **Péages d'Empoche-les-Bains** : `valeurDe` (`src/lib/games/peages/peages.ts`), fixe par grille. Péages : 1 et 2 → 0
     (apprentissage), 3 → 1, 4 à 6 → 2, 7 à 9 → 3, 10 à 12 et libre → 4. Écluses : 1 et 2 → 0, 3 à 5 → 4, 6 à 9 et
     libre → 6. Grilles du jour → 4. Une partie = une campagne et un numéro (graine fixe), une graine ou une date ;
     `grilleDe` la retire à l'identique des deux côtés avec le moteur du bloc (`tirerTraverser`) : ⚠️ changer ce tirage
     change toutes les grilles du jeu. `rendrePeage` (`src/lib/server/games/peages.ts`) refuse une grille d'apprentissage
     et un chemin que l'écran ne permet pas (400), rejuge, garde le jour réussi (`peages_daily_wins`, **avant** la
     réponse : si l'écriture échoue, l'élève renvoie tout), enregistre la réponse au modèle de même sorte
     (`src/lib/server/games/peages-modele.ts`, lieu `recreation`), puis verse. Un modèle dépublié : la réponse n'est pas
     enregistrée, le jeu continue. `renvoi`, limite de 20 par minute, grille d'hier (409 `grille_perimee`) et
     avancement dans le navigateur : comme les Comptes.
   - **Cache-cache** : `soloRewardValue` / `duelRewardValue` (`src/lib/games/polonais-masque/reward.ts`) :
     solo contre le Galopin 1, contre le Czar 3, duel gagné 4 ; +1 pour les fractions, les figures et
     les courbes (au plus 5). Solo : la partie vit dans le navigateur, qui déclare la victoire
     (`POST /api/games/polonais-masque/solo/win`, 5 par minute) ; seul le plafond borne la triche.
     Duel : versé par `playMove` au coup qui finit la partie, au gagnant, seulement pour une carte
     trouvée ou une devinette fausse de l'autre (ni abandon ni délai dépassé : un camarade
     offrirait la gidouille) ; le gagnant relit son résultat dans `daily_game_rewards`
     (`game_id` = la partie).
   - **Mathémo** : `calculateMathemoTheoreticalReward`, base selon la longueur du mot
     (0,5 jusqu'à 4 lettres … 6 au-delà de 12) × efficacité (1,5 au 1ᵉʳ essai → 0,8 au dernier), bornée par `REWARD_MATHEMO_MIN` / `REWARD_MATHEMO_MAX`
     (0,3 / 8).
3. **Bonus hebdomadaire « meilleur jeu »** : `award_weekly_best_bonuses` verse, pour chaque type
   de jeu joué, la meilleure récompense théorique de la semaine (`weekly_best_game_bonus:<jeu>`
   dans `gidouilles_activity`). `run_weekly_best_bonuses` le déclenche école par école le
   6ᵉ jour de la semaine scolaire, après 12 h (fuseau de l'école), pour les élèves en accès complet
   (`has_full_access`).
   Appel direct : admin ou tâche planifiée (aucun utilisateur) seulement ; tout autre compte connecté
   est refusé, y compris un compte sans profil.
4. **Bonus hebdomadaire « sans avertissement »** : `run_weekly_rewards` verse **1** gidouille
   (`weekly_no_warning`, ligne dans `weekly_rewards`) à chaque membre actif d'une classe sans
   avertissement, retrait de gidouilles ou retrait de carte pour avertissement dans la semaine
   (accès complet seulement, `has_full_access`).
   Serveur seul depuis `supabase/migrations/20261003150000_vip_cartes_verrou.sql`. L'écran admin
   `src/routes/(protected)/dashboard/admin/cron/+page.svelte` peut le relancer. Les crons
   eux-mêmes (pg_cron) ne sont dans aucune migration.
5. **Gestes du prof** : ±1000 par geste (`src/lib/server/validation/rewards.ts`), via
   `update_student_gidouilles` et `update_class_gidouilles`. Podium de tournoi : 0 à 100 par place.
6. **Succès** : les gidouilles d'un succès-jalon (2048, Mathémo) passent par
   `update_student_gidouilles` à 5 arguments (`credit-gidouilles.ts`) — le bug « jamais crédités »
   de l'ancienne doc est corrigé (test `tests/integration/succes-gidouilles.test.ts`).
7. **Le travail mathématique** (décisions de David du 2026-10-24) : jusque-là, il ne rapportait
   aucune gidouille (seulement l'XP du Palotin). Deux sources :
   - **étapes de la Chatterie** : naissance +3, matou +5, grand matou +10, étoile +5, une fois
     chacune, **20 au plus sur 24 heures glissantes** (les réussites peuvent être forgées par
     l'élève : le plafond rend l'abus lent et visible), libellés « Chatterie : … », par
     `pay_mathou_milestones` (voir [mathoux.md § Mémoire](mathoux.md)) ;
   - **révision du jour** : +2 quand la séance de révision du jour est terminée (règle du forfait :
     10 cartes du jour, ou paquet vidé après 3), au plus une fois par jour, **avec ou sans
     Palotin**, plafond d'XP atteint ou non (`rewardFinishedReviewSession`,
     `src/lib/server/srs/review-session-reward.ts`) ; élèves seulement ; `creditStudentGidouilles`
     (`credit-gidouilles.ts`), libellé « Révision du jour terminée », rendues par
     `POST /api/srs/review/submit` sous `review_gidouilles`. La séance réclamée n'est relâchée que
     si rien n'a été donné (ni XP ni gidouilles).
   - **victoire dans la Descente de la Vistule** (décision de David du 2026-11-18) : 1 par Bête
     ordinaire, 3 par grosse Bête, 0 pour le tutoriel, **4 au plus sur 24 heures glissantes**,
     coupé au plafond ; la victoire compte toujours comme travail au-delà. Libellés « Descente :
     victoire contre … », par `record_beast_victory` (`service_role` seul ; voir
     [base-de-donnees.md](base-de-donnees.md)). Appelée par `payVictory` (`src/lib/server/descente/combat.ts`) ; voir [descente.md](descente.md).
8. **Toute écriture de gidouilles passe par `gidouilles_activity`**, d'où le journal
   (`reward_events`) — sauf Navadra (voir plus haut).

_Vérifié le 2026-12-19._

### Dépenses

- **Achat** (`purchase_vip_card`) : refuse si `is_purchasable = false`, si le solde est inférieur
  à `base_price`, ou si l'élève a déjà `max_owned_per_student` exemplaires (défaut 5, borné 1 à
  100 par contrainte).
- **Tirage** (`draw_multiple_vip_cards`) : par gidouilles ou par carte de tirage. Un élève paie
  `count × VIP_CARD_COST` (3), calculé **côté serveur** par la route ; la fonction garde un
  plancher de 1 par carte et réserve `p_force_rarity` / `p_min_rarity` au prof
  (`supabase/migrations/20260902096000_security_draw_vip_internal_guard.sql`). Le tirage **ne
  consulte pas** `max_owned_per_student`.
- **Probabilités** : la ligne active de `vip_card_config` (somme = 100 par contrainte ;
  60 / 25 / 12 / 3 proposés par défaut dans `src/lib/components/vip-cards/VipCardConfigEditor.svelte`).
- **Vente** (`sell_vip_card`) : au `sell_price` du modèle (proratisé pour un consommable
  entamé) ; refusée si la carte est utilisée, en demande d'activation, en délai, ou engagée sur
  le marché.
- **Pouvoirs de jeu** : indice démineur 5 (`use_hint`), détecteur 10 (`use_detector`) — une
  carte VIP adaptée est consommée d'abord ; `use_minesweeper_undo` exige une carte (pas de
  repli en gidouilles). 2048 (`use_2048_power`) : 3 à 40 selon le pouvoir ; Mathémo
  (`use_mathemo_power`) : 5 à 15.
- **Décorations de panse des Mathoux** (lot B des accessoires, 2026-10-24) : six, de 10 à 40,
  achetées une fois dans la Chatterie par `buy_mathou_decoration` (solde vérifié, débit, ligne
  « Chatterie : cocarde achetée » au journal, sous verrou) ; consentement exigé comme pour la
  boutique VIP. L'onglet Boutique du Marché les montre (`MathouDecorationsShowcase`) sans les
  vendre. Voir [mathoux.md § Décorations de panse](mathoux.md#décorations-de-panse).
- **Colliers des Mathoux** (lot C, 2026-10-25) : quatre, de 10 à 40, achetés de la même façon
  (même fonction, même journal : « Chatterie : collier de cuir acheté ») et montrés dans la même
  vitrine. Voir [mathoux.md § Colliers](mathoux.md#colliers).
- **Lunettes et chapeaux des Mathoux** (lot D, 2026-10-26) : cinq lunettes et cinq chapeaux, de 10
  à 40, achetés de la même façon (« Chatterie : monocle acheté ») et montrés dans la même vitrine.
  Voir [mathoux.md § Lunettes et chapeaux](mathoux.md#lunettes-et-chapeaux).
- **Boutique d'avatars** (chantier `boutique-avatars`, phase 0 validée le 2026-11-06) : avatars
  achetés une fois pour toutes, à prix fixe (en base, `avatar_catalog.price`), par
  `POST /api/student/avatars/buy` → `buy_avatar` (solde vérifié, débit, ligne « Avatar : <nom>
  acheté » au journal, sous verrou ; l'achat n'équipe pas). Consentement exigé comme pour la
  boutique VIP. Porter ou retirer (`POST /api/student/avatars/wear`, `avatar: null` pour
  retirer) est gratuit, sans consentement, et passe par `set_worn_avatar`, qui recopie l'image
  dans `profiles.avatar_url` (au retrait, l'adresse de la photo Google revient en base, mais l'écran montre l'avatar du Galopin). Les deux routes prennent
  l'élève de la **session** (les fonctions font confiance à `p_student_id`) et partagent la
  limite `avatar_shop:<id>` (30 par minute). Le catalogue vu par l'élève
  (`GET /api/student/avatars`, `readAvatarShop`) montre les avatars **en vente** (actifs, dans
  leur fenêtre) et ceux qu'il **possède** (même retirés ou hors fenêtre : toujours portables).
  L'écran est dans l'onglet « Avatars » du Marché **et** dans « Mon profil », parce que le Marché
  n'est ouvert qu'aux classes où le prof l'active (décision de David du 2026-11-11 : 37 élèves
  sur 81 l'avaient ; chiffre de prod, non vérifié le 2026-12-08). Réservée aux élèves : prof et admin gardent leur emblème. Après un port,
  la page est rechargée (`refreshAll`) et l'en-tête montre le nouvel avatar. Base, gardes
  et tests : [base-de-donnees.md](base-de-donnees.md) (`tests/integration/boutique-avatars.test.ts`) ;
  routes : `src/routes/api/student/avatars/__tests__/avatars-routes.test.ts`.
- **Cartes réservées au serveur** : personne ne modifie directement `profiles.vip_cards` (garde
  `guard_profile_reserved_fields`, migration `20261003150000_vip_cartes_verrou.sql`) ; seules les
  fonctions SECURITY DEFINER le font.

_Vérifié le 2026-12-08._

### Marché

- Config par école ou par classe (`marketplace_config`) : `max_listings_per_student` 5,
  `max_trades_per_day` 10, `listing_duration_days` 7 par défaut (repli
  `DEFAULT_MAX_TRADES_PER_DAY` dans `src/lib/server/marketplace/helpers.ts`, garde SQL
  `check_daily_trade_limit`).
- Annonces → propositions (`marketplace_proposals`) → `accept_proposal_atomic` ; échange direct
  entre amis → `marketplace_trades` → confirmation → `execute_trade`. Cartes engagées verrouillées
  (`marketplace_locked_cards`, `lock_cards` / `unlock_cards`, serveur seul).
- **D'un partenaire, l'élève ne reçoit que les cartes mises dans l'offre**, jamais la collection
  (David, 2026-12-31) : le store les lit par `get_trade_offered_cards` à chaque offre nouvelle ; « mes
  propositions » traduit les cartes par `resolveCardInstances`. Les noms viennent de la fiche
  d'affichage (`fillPeerProfiles`), sinon du nom pseudonymisé du marché.
- **`execute_trade` exige les quatre drapeaux** (validation et confirmation des deux côtés) ;
  chaque élève n'écrit que **sa** moitié de l'offre. Faille du 2026-10-04 (vol de cartes et de
  gidouilles) fermée par `supabase/migrations/20261004190000_echanges_garde_base.sql`.
- **Le nom du partenaire n'est jamais recopié** (RGPD, David, 2026-12-26,
  `supabase/migrations/20261226115638_echanges_sans_copie_du_nom.sql`) : `gidouilles_activity`,
  `vip_cards_activity` et `reward_events` disent « un élève », et `counterpart_id` (journal et
  gidouilles) désigne le compte. Les routes du journal et de l'historique mettent le nom à
  l'affichage (`withTradePartnerNames`, `src/lib/server/trade-partner-names.ts`) ; compte supprimé →
  clé vidée → « Élève supprimé ». L'export RGPD garde « un élève ». Un texte d'échange neuf se
  déclare aussi dans `TRADE_TEXT` de ce fichier. Les lignes d'avant sont réécrites à la même forme
  par `20261226125645_echanges_anciens_noms_retires.sql`. Tests :
  `tests/integration/suppression-traces-echanges.test.ts`, `echanges-anciens-noms.test.ts`.
- **Validation dans le navigateur** : le store (`src/lib/stores/marketplace.svelte.ts`) et
  `MarketplaceSettings.svelte` valident avec `src/lib/validation/marketplace.ts` et affichent
  `issues[0].message` dans une notification. Zod y parle anglais (`src/lib/zod-locale.ts` ne
  règle que le serveur) : chaque schéma porte ses messages, **messages de type compris** (champ
  vidé → `NaN`). Garde : `src/lib/validation/__tests__/marketplace-messages.test.ts`.

_Vérifié le 2026-12-08._

### L'école est la frontière sociale ([ADR 0002](../adr/0002-mono-professeur-ecole-frontiere-sociale.md))

Tout ce qui met deux élèves en relation est borné par `my_school()` / `same_school()` :

- **marché** : annonces filtrées par `school_id` (`src/routes/api/marketplace/listings/+server.ts`) ;
  échange direct seulement entre **amis de la même école** (garde en base, migration
  `20261004190000`) ; participants résolus par `src/lib/server/marketplace/participants.ts` ;
- **classements unifiés** : les trois portées passent par `my_school()` ;
- **tournois** : bornés aux classes ciblées ; prénom seul pour les élèves, consentement parental requis.
- **parties de démineur** : privées depuis le 2026-10-10 (D16) — chacun ne lit que les siennes ; le
  rang et le tableau de la page de stats viennent de `minesweeper_scoped_leaderboard('school')` (borné à l'école, prénom seul).
  Auparavant, `anon` et tout compte lisaient toutes les parties terminées.

- **scores 2048** : privés depuis le 2026-10-10 (D18) — chacun ne lit que le sien ; le classement
  passe par `game_leaderboard` ; la route `/api/games/2048/leaderboard` (top global, sans appelant)
  est supprimée ;
- **démineur multijoueur** : `join_multiplayer_queue` n'apparie que deux élèves de la même école
  (`same_school`, D18).

⚠️ Classement des énigmes (`riddle_progress`, vue invoker) : pas de fuite — un élève ne voit que les
profils de ses camarades/amis et ses propres tentatives —, mais le classement est **faux** (les
autres à 0). Correction décidée par David (2026-10-11) : `riddle_school_leaderboard(p_limit)`,
SECURITY DEFINER bornée à `my_school()`, hors comptes de test, ne rend que prénom, gidouilles
des énigmes, énigmes réussies, rang, `is_me` et son identifiant (migration `20261015090800`, test
`tests/integration/classement-enigmes-ecole.test.ts`). La page du classement la lit ; seuls les
élèves qui ont tenté une énigme apparaissent, sans nom ni photo. La vue `riddle_progress` n'a
plus de lecteur : fermée à anon et `authenticated` (migration `20261016090200`), pas supprimée.

⚠️ **Tentatives d'énigme écrites par le serveur seulement** (audit de #1077, décision de David du
2026-10-11) : la justesse est calculée par `api/riddles/[id]/submit` (`validateRiddleAnswer`), qui
appelle `submit_riddle_attempt` par le client service — la RPC prend `p_is_correct` de son
appelant, un élève qui l'appelait lui-même pouvait se déclarer juste. La policy d'insertion
directe de l'élève est supprimée (`20261016090200`) ; EXECUTE est retiré à `authenticated`
(`20261016100700`, après le `deploy:prod` de v0.25.0). Test :
`tests/integration/enigmes-tentatives-par-le-serveur.test.ts`.

⚠️ **La page élève ne reçoit ni la réponse attendue ni la correction** (constat du 2026-10-12) :
les pages `dashboard/student/riddles/**` passent l'énigme par `toStudentRiddle`
(`src/lib/types/riddle.ts`), qui ne garde de `answer` que le type de saisie et, pour un QCM, les
choix. `RiddleCard` ne corrige donc plus dans le navigateur : le verdict vient de la route de
soumission. Si l'envoi échoue, `onSubmit` rend `false` et la carte revient à la saisie. Le gain du Palotin rendu
par la soumission (`buddy_xp`) passe par `receiveBuddyGain` (cache du Palotin à jour, retour après
une pause à fêter, [buddy-palotins.md](buddy-palotins.md)). Test : `src/routes/(protected)/dashboard/student/riddles/__tests__/`.

⚠️ **Réponse attendue et correction : `riddle_solutions`, plus `riddles`** (étape B, 2026-10-12).
`riddles.answer` / `riddles.correction` n'existent plus (étape C, `20261016100800`) : les requêtes sur
`riddles` nomment leurs colonnes (`RIDDLE_COLUMNS`, `src/lib/types/riddle.ts` ; jamais `*` ni
`riddles(*)`), et `toDbRiddle(ligne, solution)` assemble l'énigme. Le module
`src/lib/server/riddle-solutions.ts` lit les solutions d'une liste d'énigmes
(`fetchRiddleSolutions`) et en écrit une (`saveRiddleSolution`, upsert tenu pour échoué si
`.select()` ne rend aucune ligne). Côté prof, le client de la session suffit (RLS : auteur et
admin) ; la création insère l'énigme puis sa solution, et **supprime l'énigme** si la solution
n'est pas écrite ; l'édition vérifie les lignes rendues des deux écritures. Côté élève, qui ne lit
pas `riddle_solutions`, les pages `dashboard/student/riddles/+page.server.ts` et `[id]/` et la
route de soumission lisent l'énigme avec le client de l'élève (sa RLS décide de l'accès), puis la
solution de **ces seules énigmes** par le client service (`ALLOWED_SERVICE_ROLE_PATHS`) : la
soumission juge avec elle, les pages n'en gardent que ce que `toStudentRiddle` laisse. Tests :
`src/routes/(protected)/dashboard/teacher/contenu/enigmes/__tests__/solutions-ecriture.test.ts`,
`src/routes/api/riddles/__tests__/api-routes.test.ts`.

**Réponse attendue validée avant toute écriture** (2026-10-12). Création et édition passent par
`riddleFormSchema` puis `parseRiddleAnswerField` (`src/lib/server/validation/riddles.ts`) : nombre
fini, texte ou expression non vides, QCM d'au moins deux choix dont la bonne réponse est l'un
des indices. Une réponse refusée rend `fail(400, { message })` et rien n'est écrit. C'est la
valeur **validée** qui est enregistrée : clés inconnues retirées, indices de QCM en nombres
(l'éditeur ne relit que des nombres). Les pages envoient le formulaire par
`src/lib/components/riddles/submit-riddle-form.ts`, qui le construit (`answer` à `null` pour une
validation à la main, jamais la chaîne `"undefined"`) et lit la réponse de l'action avec
`deserialize` (format SvelteKit `{ type, data }` : lu brut, un enregistrement réussi
s'affichait en erreur).

_Vérifié le 2026-12-08 (section « L'école est la frontière sociale » entière)._

## Comment étendre

- **Nouveau jeu qui rapporte** : ajouter son type à la liste blanche de `credit_daily_game_reward`
  (migration), calculer la récompense théorique côté serveur (modèle :
  `src/lib/server/games/reward-2048.ts` + son test), appeler `record_game_reward` depuis la route
  de score **avec le client service**, l'ajouter au libellé de `award_weekly_best_bonuses`. Pour le classement : la liste
  blanche de `game_leaderboard` **et** `GAME_LEADERBOARD_GAMES` (`src/lib/games/leaderboards.ts`).
- **Nouvelle carte** : par l'admin (`vip_card_templates`), pas par migration — la prod fait foi.
- **Tout ce qui relie deux élèves** : borner par `same_school()`, avec un test d'intégration
  qui prouve qu'un élève d'une autre école est refusé.
- Toute écriture de gidouilles : `.select()` et vérifier les lignes (la RLS échoue en silence),
  et écrire `gidouilles_activity`.

_Vérifié le 2026-12-08._

## Tests

- Unitaires : `src/lib/server/games/__tests__/reward-2048.test.ts`,
  `src/lib/server/games/__tests__/reward-mathemo.test.ts`,
  `src/routes/(public)/games/2048/__tests__/game-logic.test.ts`,
  `src/routes/(public)/games/mathemo/__tests__/dictionary-words.test.ts`,
  `src/lib/stores/__tests__/minesweeper.svelte.test.ts`,
  `src/routes/api/games/minesweeper/__tests__/minesweeper-authorization.test.ts`,
  `src/lib/server/__tests__/vip-card-purchase.test.ts`,
  `src/lib/server/validation/__tests__/draw-vip-cards.test.ts`,
  `src/lib/server/marketplace/__tests__/security.test.ts`,
  `src/lib/utils/__tests__/riddle-validator.test.ts`, `src/lib/games/evoland/logic/__tests__/`.
- Intégration (Supabase local) : `tests/integration/game-leaderboards.test.ts`,
  `tests/integration/minesweeper-rpc.test.ts`, `tests/integration/rpc-lot4-hygiene.test.ts`,
  `tests/integration/succes-gidouilles.test.ts`, `tests/integration/vip-cartes-verrou.test.ts`,
  `tests/integration/vip-card-rarity-distribution.test.ts`,
  `tests/integration/draw-vip-cards-race-conditions.test.ts`,
  `tests/integration/marketplace-trades-garde.test.ts`, `tests/integration/marche-verrou.test.ts`,
  `tests/integration/participants-du-marche.test.ts`.

_Vérifié le 2026-12-08._

## Décisions

- [ADR 0002](../adr/0002-mono-professeur-ecole-frontiere-sociale.md) — école = frontière sociale.
- Q131 à Q134 (2026-10-03) : cartes, verrous et bonus hebdomadaire réservés au serveur
  (en-tête de `20261003150000_vip_cartes_verrou.sql`).
- 2026-10-04 : garde des échanges en base (en-tête de `20261004190000_echanges_garde_base.sql`).
- Q160 : réparer le multijoueur (`20261003211000_rpc_lot4_multijoueur_vues.sql`).

_Vérifié le 2026-12-08._

## Doutes (constatés le 2026-10-10, non corrigés)

- **Images de 4 cartes Mathémo absentes** (constaté le 2026-11-22, chantier `seed-complet`) : 4 modèles
  de cartes VIP en prod citent `/images/vip-cards/mathemo-*.webp`, qui n'existe pas dans `static/` →
  404, en prod comme en local (rien à voir avec le stockage Supabase). Le dossier
  `static/images/vip-cards/` n'existe pas ; les modèles en prod ne sont pas relus ici.
- ✅ **`gidouilles_history` (corrigé le 2026-10-10, migration `20261014120000_gidouilles_history_e19`)** :
  `finalize_tournament`, `redistribute_tournament_rewards`, `complete_multiplayer_match` et
  `abandon_multiplayer_match` ne plantent plus (tournois : journal dans `gidouilles_activity` ;
  matchs : `ROW(1500)` perdait le champ `rank`, l'abandon en compte à rebours violait
  `started_must_have_timestamp`). **Le multijoueur ne rapporte AUCUNE gidouille** (décision de
  David, 2026-10-10) : sans anti-triche (grille non comparée à la graine, pas de plafond), deux
  complices farmaient sans limite. À rouvrir avec un anti-triche. Mesuré en prod : aucun tournoi
  finalisé depuis le renommage, aucun match joué — personne lésé. Test :
  `tests/integration/gidouilles-tournois-multijoueur.test.ts`.
- **Lecture seule** (2026-10-10) : `run_weekly_rewards` et `award_weekly_best_bonuses` sautent les
  élèves sans consentement (`has_full_access`) ; le prof peut toujours en donner à la main.
- ✅ File multijoueur et scores 2048 : bornés / privés le 2026-10-10 (D18, voir « L'école est la
  frontière sociale »).
- **Classement des énigmes** : vue `riddle_progress` lue avec les droits de l'élève — pas de fuite,
  mais classement faux (les autres à 0) ; remplacée par `riddle_school_leaderboard` (voir plus haut).
- ✅ **Fonctions sans appelant supprimées** : `process_weekly_rewards`, `purchase_shop_item` et
  `get_2048_user_rank` le 2026-10-11 (migration `20261015090700`) ; `award_weekly_reward` et
  `calculate_daily_challenge_gidouilles` (défis quotidiens supprimés) le 2026-10-13 (migration
  `20261016101100`, M13). Les bonus hebdomadaires passent par `run_weekly_rewards` et
  `run_weekly_best_bonuses`.
- ✅ **Page sans entrée supprimée** (2026-10-12, décision de David) : `/dashboard/student/journal`,
  qu'aucun lien n'a jamais atteint, doublait la fenêtre `StudentJournalModal` de l'accueil élève
  (même `rewardJournalStore`, mêmes `RewardEventCard`). Ses filtres par type
  (`RewardJournalFilters`) restent sur la page prof du journal d'un élève.
- **Données de jeu privées** (2026-10-11, migration `20261015090600`) : `mathemo_scores`,
  `minesweeper_student_achievements`, `minesweeper_player_stats`, `marketplace_listing_views` —
  chacun ne lit que les siennes (avant : `using (true)` pour tout compte, toutes écoles).
- **Navadra** (en pause) : routes vivantes mais hors catalogue, gains de combat hors journal
  (à reprendre avec la réécriture). ✅ Les quatre liens morts du hub sont retirés (2026-10-13).
  **Evoland** (en pause) : page sans lien, hors plan du site.

_Vérifié le 2026-12-08 (sauf les chiffres et modèles de prod signalés)._
