# 0051 — Le Grand Prix de Phynances, sixième forme de série

- **Statut** : acceptée, complétée par l'[ADR 0056](0056-bataille-contre-le-czar-septieme-forme-de-serie.md)
  (septième forme) — complète l'[ADR 0037](0037-cinq-formes-de-serie-deux-boutons.md) (cinq
  formes) ; chantier `course-chevaux` (journal :
  [`docs/wip/inspiration-progress.md`](../wip/inspiration-progress.md), proposition 10)
- **Date** : 2026-12-10 · **Décidée par** : David

## Contexte

David veut une course de chevaux en réseau, tirée d'une série, « fun et beau graphiquement », pour
motiver les élèves : chaque bonne réponse fait avancer un cheval, le premier à la ligne gagne. Idée
retenue le 2026-11-18 (chantier `inspiration`). La phase 0 a été tranchée le 2026-12-10, puis une
maquette complète a été validée (lancement, écuries, course, photo-finish, podium) :
https://claude.ai/artifact/XC24FVrjSXRivAUMYJrkCT.

Le nom « Course aux nombres » était déjà pris par une forme de série.

## Décision

1. **Sixième forme de série : le Grand Prix de Phynances** (le Cheval à Phynances est gouverneur de
   la Pifométrie dans le lore). Les cinq formes de l'ADR 0037 restent inchangées.
2. **Lancé par le prof, en classe** : la piste est projetée au tableau ; chaque élève rejoint par un
   code ou un QR et répond sur son appareil.
3. **Chacun à son rythme** : tous ont les mêmes questions dans le même ordre ; chaque bonne réponse
   donne une foulée à son écurie.
4. **Une mauvaise réponse fait trébucher le cavalier** : quelques secondes sans pouvoir répondre,
   la bonne réponse montrée, puis la question suivante.
5. **Course par écuries** (2 à 6, élèves répartis au hasard) : les bonnes réponses des membres font
   avancer le cheval de leur écurie. La ligne d'arrivée est proportionnelle à la taille de l'écurie
   (bonnes réponses par cavalier en moyenne), pour qu'une petite écurie ne soit pas désavantagée.
6. **Jamais un prénom au tableau** : chaque élève reçoit un nom de course tiré au hasard ; son bilan
   personnel (foulées, bonnes réponses) n'est visible que sur son appareil.
7. **Aucune gidouille**, comme le démineur en match.

## Écarté

- **Appariement libre entre élèves, à toute heure** (file d'attente du démineur) : la course se
  lance en classe, par le prof.
- **Même question pour tous en même temps**, le plus rapide avançant le plus : chacun va à son rythme.
- **Un cheval par élève pour toute une classe**, 30 couloirs au tableau : illisible ; écuries à la
  place (la course individuelle, plafonnée à 8, est ajoutée plus bas).
- **Mauvaise réponse sans effet, ou qui fait reculer** : le cavalier trébuche.
- **Prénom ou pseudo de Chiphre au tableau** : nom de course tiré au hasard.
- **Gidouilles pour le podium.**
- **Reprendre le nom « Course aux nombres »** : déjà une forme de série.

## Complément du 2026-12-10 — course individuelle (David)

8. **Deuxième forme de course : individuelle**, le premier cavalier à sa ligne gagne. **8 cavaliers
   au plus** (8 couloirs lisibles au tableau), 2 au moins ; le 9ᵉ qui tape le code est refusé
   (« La course est complète »). Au lancement, si la classe a plus de 8 élèves, l'écran prévient
   que seuls les 8 premiers courront et renvoie aux écuries pour toute la classe.
9. **Lignes en course individuelle : 5, 10, 15 bonnes réponses** (courte, normale, longue) ; en
   écuries : 3, 5, 8 par cavalier en moyenne.
10. **Aucun rang sur l'appareil de l'élève pendant la course** (la course se suit au tableau) ; sa
    place s'ajoute à son bilan de fin.

Règles communes aux deux formes, tranchées en phase 0 de la PR 2 :

- **Arrivée** : gagne la première écurie (ou le premier cavalier) qui atteint sa ligne ; les autres
  places se rangent selon la part de piste parcourue à cet instant.
- **Pas d'entrée après le départ** ; un cavalier déjà inscrit qui recharge sa page continue.
- **Questions épuisées → tour suivant** : mêmes modèles, autres nombres, les mêmes pour tous.
- **« Arrêter la course »** (prof) : arrivée immédiate, gagne la plus grande part de piste
  parcourue ; podium et bilans comme à une arrivée normale.

## Conséquences

- Nouvelle valeur de `TestMode` ; les cartes de cours sont retirées, comme en Contrôle blanc et en
  Course aux nombres (elles ne se corrigent pas).
- Premier jeu en temps réel à plusieurs dizaines d'élèves : le mécanisme (canal, état de la course,
  où se vérifient les réponses) et la question d'accès des nouvelles données restent à trancher
  avant d'écrire du SQL.
- L'école reste la frontière sociale (ADR 0002) : une course ne réunit que des élèves du prof,
  lancée par lui.

## Complément du 2026-12-11 — lancer depuis le panier

David a choisi de lancer aussi un Grand Prix depuis le panier (« Ma série »), **sans enregistrer la
série** (chantier `grand-prix-panier`). La route de lancement reçoit soit une série enregistrée,
soit la composition du panier, jamais les deux ; le panier est borné comme une série enregistrée
(`savedSeriesItemsSchema`) et ses modèles sont relus sous les droits du prof, comme ceux d'une
série. La course n'a alors pas de série liée et s'appelle « Ma série ». Le Grand Prix reste une
forme de série : le panier est une série non enregistrée, comme pour les autres formes.
