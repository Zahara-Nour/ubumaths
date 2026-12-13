# 0056 — La Bataille contre le Czar, septième forme de série

- **Statut** : acceptée — complète l'[ADR 0051](0051-grand-prix-sixieme-forme-de-serie.md) (sixième
  forme) et étend l'[ADR 0052](0052-grand-prix-correction-serveur-course-ephemere.md) (correction
  serveur, partie effacée) ; chantier `boss` (journal : `docs/wip/boss-progress.md`, sur la branche
  `feat/boss` tant que le chantier est ouvert)
- **Date** : 2026-12-13 · **Décidée par** : David

## Contexte

Idée retenue le 2026-12-13 (chantier `inspiration`, proposition 11) : toute la classe affronte
ensemble un grand personnage projeté au tableau. C'est l'inverse du Grand Prix : la classe gagne ou
perd ensemble, et un élève faible apporte sa part sans être exposé. Maquette validée par David le
2026-12-13 : https://claude.ai/artifact/QGryksAira2eyRSpf5nABS.

## Décision

1. **Septième forme de série : la Bataille contre le Czar** (nom provisoire). Elle se lance comme le
   Grand Prix : par le prof, en classe, depuis une série ou le panier. Une seule partie ouverte par
   classe. Les élèves rejoignent par un code ou un QR (`chiph.re/czar`).
2. **L'adversaire est le Czar Alexis**, que le Compendium présente comme le « Boss des défis
   majeurs », sablier à la main. Les Palotins, amis du Galopin, ne sont jamais l'adversaire.
3. **Points de vie = élèves présents au départ × longueur**. La longueur est courte, normale ou
   longue : 3, 5 ou 8 coups par élève en moyenne. Les points de vie sont fixés au départ.
4. **Une bonne réponse retire 1 point de vie. Une erreur n'en rend aucun** : l'élève voit la
   correction et attend 3 s.
5. **Sablier de 5, 8 ou 12 minutes**. La classe gagne si le Czar tombe à 0 avant la fin. Sinon, le
   tableau montre ce qui manquait (« Il ne restait que 14 PV »). Ensuite, retour sur les questions
   les moins réussies.
6. **« Arrêter la bataille »** (prof) fait comme si le sablier était vide : défaite si le Czar a
   encore des points de vie, puis questions difficiles et bilans. **« Abandonner »** efface la
   partie, sans bilan.
7. **Chacun à son rythme** : mêmes questions, dans le même ordre pour tous.
8. **Au tableau** : coups visibles sans nom, barre de vie, Czar « furieux » sous 25 % de points de
   vie. Il n'attaque jamais les élèves. Ni prénom, ni nom de course, ni classement : pendant
   l'attente, chaque élève qui rejoint apparaît comme un bouclier.
9. **Sur le téléphone de l'élève** : la question, juste ou faux, aucune barre de vie. À la fin, un
   bilan qu'il est seul à voir (coups portés, réponses). **Aucun classement des coups**, même en
   privé. Aucune gidouille.
10. **« Signaler cette question »**, avec les règles du Grand Prix : la question est sautée, elle ne
    compte ni comme un coup ni comme une erreur, et le rapport ne nomme aucun élève.
11. **Réponses corrigées par le serveur, partie effacée la nuit**, comme le Grand Prix (ADR 0052).
    Les réponses comptent dans le suivi de l'élève.
12. **Tables à part** : une bataille n'est pas un Grand Prix d'une seule écurie. Le code commun
    (tirer les questions, corriger) est partagé entre les deux jeux, sans toucher aux tables du
    Grand Prix.

## Question d'accès (tranchée par David le 2026-12-13)

- **L'élève** voit la bataille de sa classe (points de vie, temps restant) et son propre bilan. Il ne
  voit jamais qui d'autre joue, ni les coups ou les réponses d'un autre élève.
- **Le prof de la bataille** voit qui a rejoint. Il ne voit pas les coups de chaque élève. Il voit,
  par question, le nombre de réponses justes et fausses, sans nom.
- **Personne d'autre** (autres profs, admin, anon) : rien.

## Écarté

- **Une erreur qui rend des points de vie au Czar** : l'élève faible « ferait perdre » la classe.
- **Un Palotin comme adversaire** : dans le Compendium, ce sont les amis du Galopin.
- **Plusieurs adversaires selon la province de la série** : le Czar seul pour commencer.
- **Même question pour tous en même temps** : chacun va à son rythme.
- **Attaques du Czar contre les élèves** et **classement des coups portés**.
- **Noms de course au tableau** : sans écuries, il n'y a rien à nommer ; moins de données.
- **Le prof voit les coups de chaque élève** : inutile pendant le jeu, et les réponses sont déjà dans
  le suivi.
- **La bataille dans les tables du Grand Prix** : le Grand Prix est en prod, il ne doit pas changer
  pour un autre jeu.

## Conséquences

- Nouvelle valeur de `TestMode`. Les cartes de cours sont retirées, comme au Grand Prix.
- Nouvelles tables, nouveau canal privé, nouvelle étape de l'effacement nocturne : la question
  d'accès ci-dessus fait foi pour les migrations, avec une revue de sécurité.
- Le code de tirage et de correction du Grand Prix (`src/lib/server/grand-prix/`) est d'abord
  extrait pour être partagé ; le Grand Prix doit rester inchangé (ses tests le prouvent).
