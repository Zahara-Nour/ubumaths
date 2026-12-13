# Chantier `inspiration` — idées reprises d'une autre plateforme

## Reprendre ici

_Mis à jour le 2026-12-10 : la multivue (2) est livrée (#3846), chantier `multivue` clos._

- **État** : les 5 idées retenues sont livrées (4, 5, 3, 10, 2) ; la 11 (Boss) est retenue le 2026-12-13 → chantier `boss`. 3 gardées pour plus tard (7, 8, 9), 2 mises de côté (1, 6).
- **Prochaine action** : aucune retenue en attente ; à David de dire s'il reprend une des idées gardées (7, 8, 9) ou s'il clôt le chantier. Multivue : `docs/archive/multivue-progress.md` (#3846, en prod depuis v0.143.0 le 2026-12-10).
- **En attente de David** : suite du chantier (idée gardée ou clôture).
- **Pièges en cours** : le bouton « Export PDF » de `/automaths/panier` n'est qu'une alerte « Fonctionnalité à venir » (`handleExportPDF`)
- **Worktree / branche** : aucun.

## Décisions de David (2026-11-18)

### Retenues

**2. Diaporama « multivue » (forme En classe, `ClassroomSeries`).** L'écran se coupe en cases ; chaque case montre la même question avec d'autres nombres, une par rangée d'élèves.

- 2 ou 3 vues au plus (au-delà, illisible au vidéoprojecteur).
- Chaque case porte une lettre A / B / C bien visible (pas de couleur seule : vidéoprojecteur, daltonisme).
- Une question identique dans toutes les cases (carte de cours, question sans tirage) est montrée une seule fois, pleine largeur.
- Grilles de fin (questions, corrections) en 2 ou 3 colonnes.

**Phase 0 validée par David le 2026-12-10** (trois cases côte à côte ; réglage nommé « Multivue : 1 / 2 / 3 ») → chantier `multivue`, livré par #3846 (journal `docs/archive/multivue-progress.md`) :

- **Réglage** « Multivue : 1 / 2 / 3 » dans le panneau de réglages (page d'attente et ⚙), **1 par défaut** (rien ne change), retenu dans le navigateur comme les autres réglages.
- **Nominal** (exemple, 3 versions) : la diapositive montre trois cases côte à côte, **A** 3 × 7, **B** 4 × 8, **C** 6 × 9 ; grande lettre en tête de chaque case. Rangée 1 → A, rangée 2 → B… (au prof de le dire).
- Les versions B et C : même modèle, autres nombres, tirées au lancement ; jamais identiques à A (même refus des doublons que dans une série).
- **Limite** : carte de cours, question sans tirage, ou modèle qui ne peut pas donner des nombres différents → question montrée **une seule fois, pleine largeur, sans lettre** (= pour tout le monde).
- Correction après chaque question : la correction est coupée de la même façon (A, B, C).
- Minuteur, ±5 s, pause, son : inchangés (un seul minuteur pour toutes les cases).
- **Fin** : grille des questions et grille des corrections = une ligne par question, ses versions A / B / C côte à côte.
- « Mêmes nombres pour tous » (graine) : B et C aussi toujours les mêmes ; « Recommencer » : nouveaux tirages pour toutes les versions.
- Changer le réglage pendant la série (⚙) : on reste sur la même question, les cases B/C apparaissent ou disparaissent.
- Seulement la forme « En classe ».

**3. Réglages du diaporama En classe**, tous en option, éteints par défaut :

- a) correction juste après chaque question (question 1 → correction 1 → question 2…), durée réglable ; s'appuie sur la correction concise ;
- b) pause automatique à la fin du chrono de chaque question (la pause existe déjà, Espace) ;
- c) un son discret entre deux questions. **Pas de carton** (vérifier que le numéro de question est déjà affiché).
- Les derniers réglages sont retenus dans le navigateur (rien en base).

**4. « Lecture facilitée ».** → chantier `lecture-facilitee` ouvert le 2026-11-19.

- D'abord à l'écran, réglage de l'élève à côté de la taille du texte, gardé dans le navigateur : texte en **Luciole** + espacement des lettres et des lignes.
- Les maths gardent la police KaTeX de Chiphre (rien renommé ni retiré).
- **Pas d'OpenDyslexic** : pas d'effet prouvé ; à ajouter seulement sur demande.
- Le PDF (option du prof sur une fiche) vient après.
- Avant de coder : page d'essai Luciole + police des maths.

**5. Lien de série : « Mêmes nombres pour tous ».** → livrée le 2026-11-19 (chantier `memes-nombres`, #2922). Case dans `SeriesLinkShare`, éteinte par défaut : le lien porte une graine, tous les élèves ont les mêmes questions (correction collective d'un devoir). Le lien court et le QR la conservent.

- Pas de réglage « correction seulement si faux » ; le reste des réglages de son lien élève est déjà couvert par les formes de série ou hors sujet.
- Phase 0 : vérifier qu'une même graine rend bien les mêmes nombres pour tous les modèles, et le comportement des lignes répétées.

**10. Course de chevaux en réseau.** Souvenir de David, site oublié : plusieurs joueurs en même temps, chacun a un cheval ; chaque bonne réponse le fait avancer ; le premier arrivé gagne. Retenue par David le 2026-11-18 ; détails à trancher en phase 0.

- Chiphre a déjà du multijoueur en temps réel : le démineur en match (`src/lib/stores/multiplayer.svelte.ts`, un canal Supabase par match ; `docs/systeme/jeux-et-economie.md`, `docs/systeme/realtime.md`). Base possible.
- Les questions viendraient d'une série (mêmes questions pour tous, cf. proposition 5).
- Qui joue avec qui : jamais au-delà de l'école (frontière sociale, CLAUDE.md) ; en classe, lancée par le prof ?

**Phase 0 validée par David le 2026-12-10** (session `course-chevaux`) :

- **Lancée par le prof, en classe** : piste projetée au tableau, chaque élève répond sur son appareil (code ou QR).
- **Chacun à son rythme** dans la série ; chaque bonne réponse = une foulée.
- **Mauvaise réponse : le cavalier trébuche**, bloqué 2 à 3 s, puis question suivante.
- **Course par équipes** (4 à 6 chevaux) : les bonnes réponses d'un membre font avancer le cheval de son écurie.
- **Nom de course tiré au hasard** pour chaque élève, jamais son prénom au tableau.
- **Aucune gidouille** (comme le démineur en match).
- ⚠️ Nom à trouver : « Course aux nombres » est déjà une forme de série. Proposé : « Grand Prix de Phynances ». Sixième forme de série = complément de l'ADR 0037, à acter.
- Avant tout code : **maquette complète** (tous les écrans, jouable, sans réseau), demandée par David.
- Maquette publiée le 2026-12-10 : https://claude.ai/artifact/XC24FVrjSXRivAUMYJrkCT (lancement, écuries, course, photo-finish, podium ; téléphone d'un élève jouable). Source : un seul fichier HTML, hors dépôt.

**11. Le Boss : toute la classe contre un monstre.** Proposée le 2026-12-10, après la livraison du Grand Prix ; retenue par David le 2026-12-13 → chantier `boss`, clos le 2026-12-13 ([boss-progress.md](../archive/boss-progress.md)).

### Gardées pour plus tard, sans priorité

**7. PDF « à la carte ».** Une seule impression pour plusieurs fiches, triée par élève. Déjà possible fiche par fiche (affectation à certains élèves + « Imprimer une copie par élève », ADR 0030) ; David différencie rarement sur papier.

**8. Sujets du brevet et du bac.** Version officielle d'abord, rangée en exercices avec une source « Brevet » / « Bac » (CONTEXT.md, ADR 0019) ; version aux nombres tirés au hasard exercice par exercice, là où c'est simple. Surtout du contenu à écrire. **Droit de reprise des sujets à vérifier** avant toute publication.

**9. QCM Cam (sondage par cartes imprimées et caméra, façon Plickers).** Gros chantier. Si un jour : version où l'image reste dans le téléphone et **rien n'est enregistré**.

### Mises de côté

**1. « J'ai… qui a… ? »** (cartes en chaîne imprimées depuis une série).

**6. Poids des types de question dans un modèle.** Inutile : les modèles de Chiphre sont petits, le mélange se fait en mettant plusieurs modèles dans la série.

### Écartées d'emblée

Exports Moodle, AMC, ÉLÉA, Capytale (mono-professeur, ADR 0002) ; raccourcisseur externe edurl.fr (Chiphre a `/l/<code>`) ; Anki (Chiphre a ses révisions espacées).

## Historique

### 2026-11-18 — étude d'une autre plateforme

Parcouru dans Chrome : un exercice et ses paramètres, menu, lien élève, diaporama, autres exports (PDF LaTeX, parcours, Moodle, à la carte, flash-cards et « J'ai… qui a… ? », diaporama PDF, QCM Cam, AMC, Anki). Nouveautés 2026 lues sur le site d'une académie : passage à Typst, flash-cards, affichage vidéoprojecteur repensé, cahiers d'automatismes 2de/1re, sujets DNB/bac officiels et aléatoires.

Déjà dans Chiphre, donc rien à reprendre : graine et série dans l'adresse, Course aux nombres, flash-cards à l'écran, QR et liens courts, PDF Typst, révisions espacées, Blockly, signalement d'erreur.
