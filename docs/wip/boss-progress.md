# Chantier `boss` — toute la classe contre un monstre

## Reprendre ici

_Mis à jour le 2026-12-13, après #3982._

- **État** : phase 0, maquette, architecture et accès tranchés (ADR 0056). PR 1 (extraction du code commun du Grand Prix dans `src/lib/server/class-game/`) mergée : #3982.
- **Prochaine action** : PR 2 (base). Créer le worktree `../ubumaths-wt-boss-base` (branche `feat/boss-base`), puis écrire la phase 0 de la PR 2 en français (nominal / limite / erreur : lancer, rejoindre, départ, répondre, arrêter, abandonner, signaler) et la faire valider par David avant tout SQL.
- **En attente de David** : rien.
- **Pièges en cours** : `recordGameAnswer` prend `ServerTraceColumns['place']` (`'evaluation' | 'grand_prix'`) : le lieu de la bataille élargit ce type ET le CHECK de `skill_attempts` ; vérifier chaque branche sur `place` (union élargie). `drawGameQuestions` prend `maxRounds` explicite.
- **Worktree / branche** : aucun (celui de la PR 1 est retiré).

## L'idée (proposée à David le 2026-12-10, retenue le 2026-12-13)

Une grosse créature du Royaume est projetée au tableau avec sa barre de vie. Toute la classe répond sur ses appareils : chaque bonne réponse lui retire des points de vie, chaque erreur lui en rend un peu, et un sablier tourne. Exemple : « Le Grand Palotin a 120 PV, il reste 4 minutes. » La classe gagne ou perd **ensemble**.

Pourquoi : c'est l'inverse émotionnel du Grand Prix. Le jeu est coopératif, personne ne perd seul, et les élèves faibles contribuent sans être exposés. Il pourrait préparer les combats prévus pour les Mathoux.

## À reprendre du Grand Prix (à vérifier dans le code, pas à croire)

- Lancement par le prof en classe, piste projetée, élèves qui rejoignent par code ou QR (ADR 0051).
- Correction côté serveur et course éphémère (ADR 0052) : `src/lib/server/grand-prix/`, `src/lib/grand-prix/`, `src/routes/(protected)/grand-prix/`, migrations `*_grand_prix_*`.
- Jamais un prénom au tableau, aucune gidouille, bilan personnel seulement sur l'appareil de l'élève (ADR 0051, points 6 et 7).
- Retour sur les questions les moins réussies à la fin (idée de David pour le Grand Prix).

## Phase 0 — tranchée par David le 2026-12-13

Questions posées avec un exemple et une recommandation ; David : « je valide tes recos ».

1. **Forme** : 7ᵉ forme de série, « Le Boss », carte dans « Lancer » à côté du Grand Prix. Tout le lancement du Grand Prix est repris (code, QR, une seule partie ouverte par classe, lancement aussi depuis le panier) ; seuls le tableau et les règles changent.
2. **Le monstre** : le **Czar Alexis** seul pour commencer (Compendium : « Boss des défis majeurs », un grand sablier à la main, « sévère et juste, jamais monstrueux » ; juron « Par Saint Georges ! », appelle les Galopins « Galopinski »). Pas un Palotin : dans le Compendium ce sont les amis du Galopin (l'exemple « Grand Palotin » de l'idée est écarté).
3. **Points de vie** : nombre d'élèves présents au départ × longueur choisie par le prof (courte 3, normale 5, longue 8 bonnes réponses par élève en moyenne), figés au départ. Ex. : 26 élèves, normale → 130 PV.
4. **Une erreur** : ne rend **aucun PV** au Czar (sinon l'élève faible « fait perdre » la classe) ; l'élève attend 3 s avec la correction, comme le cavalier qui trébuche.
5. **Fin** : sablier seul, réglé par le prof (5, 8 ou 12 min). Victoire si 0 PV avant la fin. Défaite : le tableau montre ce qui manquait (« Il ne restait que 14 PV ! »), jamais un écran d'échec. Ensuite, retour sur les questions les moins réussies, comme au Grand Prix.
6. **Rythme** : chacun à son rythme (mêmes questions, même ordre, comme au Grand Prix).
7. **Tableau** : coups visibles (sans nom), barre de vie, phase « furieux » sous 25 % de PV (couleur, phrase) ; **aucune attaque du Czar contre les élèves** ; jamais un prénom ni un classement.
8. **Téléphone de l'élève** : comme au Grand Prix : question, « juste, −1 PV au Czar ! », pas de barre de vie ; bilan personnel visible de lui seul (« Tu as porté 7 coups ») ; **aucun classement des coups portés**, même en privé.

## Maquette (publiée le 2026-12-13, à valider)

https://claude.ai/artifact/QGryksAira2eyRSpf5nABS : lancement, attente, bataille (furieux sous 25 %), victoire, défaite, questions difficiles, téléphone de l'élève. Vérifiée à l'écran dans Chrome (partie simulée jusqu'au bout, aucune erreur de console).

Choix de la maquette à faire valider :

- **Attente sans noms de course** : au tableau, un bouclier par élève qui rejoint et un compteur, sans nom tiré au hasard (pas d'écuries, donc rien à nommer ; moins de données).
- **Ouvert 1, nom du jeu** : « Bataille contre le Czar » (provisoire), au lieu de « Le Boss ».
- **Ouvert 2, adresse** : `chiph.re/czar` (provisoire), comme `chiph.re/grand-prix`.
- **Ouvert 3, fin forcée** : la maquette n'a qu'« Abandonner » (partie effacée). Faut-il un « Arrêter la bataille » (comme au Grand Prix), et alors, est-ce une défaite ?

**Validé par David le 2026-12-13** (« je suis tes recos ») : maquette, attente sans noms de course (un bouclier par élève), nom provisoire « Bataille contre le Czar », adresse `chiph.re/czar`. Le point 3 (fin forcée) n'avait pas de recommandation : reposé avec les questions d'architecture.

## Architecture et accès — tranchés par David le 2026-12-13

Recommandations suivies (« Je suis tes recos »), consignées dans l'[ADR 0056](../adr/0056-bataille-contre-le-czar-septieme-forme-de-serie.md) (commit direct sur `main`) :

1. **« Arrêter la bataille »** : comme un sablier vide (défaite si PV > 0), questions difficiles et bilans ; « Abandonner » efface sans bilan.
2. **Tables à part** (option A) ; le code commun (tirage, correction) est extrait du Grand Prix, qui ne change pas.
3. **Question d'accès** : élève = sa bataille (PV, temps) + son bilan, jamais les autres ; prof = qui a rejoint + réussite par question sans nom, pas les coups par élève ; personne d'autre. Effacement nocturne.
4. **« Signaler cette question »** comme au Grand Prix : question sautée, ni coup ni erreur.

## Découpage (validé par David le 2026-12-13)

1. **Extraction** : tirage et correction des questions sortis de `src/lib/server/grand-prix/` vers un module commun ; Grand Prix inchangé, ses tests (unitaires + intégration) verts sans retouche.
2. **Base** : tables de la bataille, droits (question d'accès ci-dessus), canal privé, fonctions serveur sous verrou (rejoindre, départ, répondre, arrêter, signaler).
3. **Serveur** : routes lancer, rejoindre, répondre, arrêter, abandonner, signaler ; annonces sur le canal.
4. **Écrans** : carte dans « Lancer » (série et panier), tableau projeté, page `/czar` de l'élève.
5. **Effacement nocturne, doc système, vérifications à l'écran.**

## PR 1 — extraction du code commun

- `src/lib/class-game/rules.ts` : code d'accès (alphabet, longueur, motif), réexporté par `#lib/grand-prix/rules.ts`.
- `src/lib/server/class-game/questions.ts` : `cryptoRandomInt`, `joinCode`, `readComposition` (série ou panier), `loadPublishedTemplates`, `drawGameQuestions` (bornes `min`/`max` par jeu), `storedInstanceWithoutSeed`, `gradeGameAnswer`, `recordGameAnswer` (lieu de trace par jeu), `missedGameQuestion`. Erreurs par `GameErrors` : chaque jeu lève sa classe (`GrandPrixError`).
- `race.ts` garde ses noms exportés (`drawRaceQuestions`, `CART_RACE_TITLE`, `MissedQuestion`) : routes et tests inchangés.
- Preuves : 64 tests d'intégration `grand-prix-*` verts sans retouche, 36 unitaires grand-prix, 7 unitaires neufs (`class-game`). Doc : `docs/systeme/grand-prix.md` § Le serveur.
- Non fait : `evaluation-attempts.ts` garde sa propre copie de `cryptoRandomInt` (hors périmètre).
