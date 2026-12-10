# 0053 — « Mon travail » : le cahier de texte donne le travail de la classe, publier range

- **Statut** : acceptée
- **Date** : 2026-12-10 · **Décidée par** : David (chantier `mon-travail`, questions Q1 à Q7 du journal)

## Contexte

Le but de David, à la place de l'élève : « réfléchir le moins possible pour savoir quels sont les
prochains devoirs, évaluations, travaux à rendre », et tout retrouver dans « Mon travail » au lieu de
chercher dans le cahier de texte, où « tout est dispersé ».

État au 2026-12-10 :

- « Mon travail » (`getStudentWorkInbox`) n'était rempli que par les affectations (sept sources :
  contrôles, exercices, fiches, Python, Blocs, carnets et fichiers Python).
- Les travaux à faire du cahier de texte (`journal_entry_homework`) n'apparaissaient que sur la page
  du cahier de texte, et seulement si la séance était publiée. Ils ne créaient aucune affectation et
  n'avaient pas de « fait ».
- « Publier » ne voulait pas dire la même chose selon le contenu : une fiche publiée dans un chapitre
  était aussi **distribuée** à la classe (ADR 0005), alors qu'une série, un exercice ou un document
  était seulement rangé dans le chapitre.

## Décision

| Sujet                                    | Décision                                                                                                                                                                                                                                                                                |
| ---------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Publier dans un chapitre (Q1)            | **Ranger**, rien de plus, pour tous les contenus. Faire faire est un second geste.                                                                                                                                                                                                      |
| Travail donné à toute la classe (Q2)     | **Uniquement par un travail à faire du cahier de texte.** La ligne fait foi : la modifier ou l'effacer change « Mon travail ».                                                                                                                                                          |
| Travail donné à certains élèves (Q2)     | Par **« Donner »** (affectation), **sans ligne au cahier de texte** : il ne concerne pas toute la classe.                                                                                                                                                                               |
| Référence de l'élève (Q2)                | **« Mon travail »**, qui réunit les travaux à faire de ses classes et ses affectations.                                                                                                                                                                                                 |
| Ligne qui cite un contenu suivi (Q2)     | Apparaît dans « Mon travail » avec un « fait » donné par le site (résultats, rendu).                                                                                                                                                                                                    |
| Ligne en texte libre (Q3)                | Apparaît aussi, rangée comme les autres ; **l'élève coche lui-même « fait »**. Coche non vérifiée : elle sert à s'organiser, pas à noter.                                                                                                                                               |
| « Donner » à la classe d'avant (Q5)      | Devient **« Ajouter au cahier de texte »** : classe et échéance, la ligne s'écrit seule.                                                                                                                                                                                                |
| Séance de la ligne du raccourci (Q5 bis) | **La séance du jour**, modifiable ; pas cours ce jour → la dernière séance passée ; séance absente → créée. C'est une ligne ordinaire de la séance : le prof la retrouve en remplissant la séance.                                                                                      |
| Visibilité (Q5 bis)                      | **Les travaux à faire sont visibles même si leur séance n'est pas publiée**, dans « Mon travail » et dans le cahier de texte. Le contenu de la séance attend toujours la publication. Le masque des sujets d'évaluation cachés (`journal-assessments.ts`) s'applique toujours.          |
| Accès au contenu cité (Q7)               | **La ligne donne l'accès** : tout élève de la classe (arrivé après compris) ouvre le contenu cité, même non publié ni donné. Ligne effacée → le contenu quitte « Mon travail », l'élève garde son travail et ses résultats. Ni une autre classe ni le lien de consultation n'y gagnent. |
| Travaux déjà donnés (Q6)                 | Les affectations de classe existantes **restent** jusqu'à leur échéance ; les fiches distribuées d'office par la publication **quittent « Mon travail »** et restent dans leur chapitre. Aucune conversion en lignes du cahier.                                                         |
| Quoi faire aujourd'hui (Q4)              | **Hors de cette décision** : « Aujourd'hui » (dû au prochain cours, cartes de révision, automatisme, préparer le contrôle) est un chantier suivant, bâti sur ce socle ; « Mon travail » l'accueillera.                                                                                  |

## Écarté

- **Publier = donner, pour tous les contenus** (Q1 B) ; **cas par cas, comme avant** (Q1 C).
- **Deux chemins sans lien** pour la classe, « Donner » et cahier de texte (Q2 B) : le cahier ne
  serait plus complet.
- **« Donner » à la classe qui copie une ligne au cahier** (Q2 C) : la copie ne ferait pas foi.
- **Ligne en texte libre comme simple rappel sans « fait »** (Q3 B), ou **absente de « Mon travail »**
  (Q3 C) : l'élève retournerait chercher dans le cahier de texte.
- **« Aujourd'hui » dès ce chantier** (Q4 B, C) : il ne conseille juste que si « Mon travail » réunit
  déjà tout.
- **Pas de raccourci depuis la page d'un contenu** (Q5 B).
- **Le raccourci publie la séance** (Q5 bis A) : il dévoile une séance pas prête ; **rien n'est
  visible avant la publication** (Q5 bis B) : un oubli fait découvrir un contrôle trop tard.
- **Conversion des affectations de classe existantes en lignes du cahier** (Q6 B).
- **La ligne ne donne pas l'accès, il faut aussi publier** (Q7 B) : deux gestes, et un lien qui ne
  s'ouvre pas.

## Conséquences

- **Remplace dans l'[ADR 0005](0005-publication-par-element-acces-herite-de-la-classe.md)** :
  « Publier une fiche la distribue », « une fiche publiée cumule deux gardes », et, pour les seuls
  travaux à faire, l'« exception voulue, le cahier de texte » (publication de la séance). Le reste de
  l'ADR 0005 tient, dont l'accès hérité de la classe et résolu à la volée.
- Un exercice Blocs publié dans un chapitre y est seulement rangé (débloque `blockly-suites` (c)).
- Nouvelle donnée d'élève : la coche « fait » d'une ligne en texte libre. Restent à trancher avant
  le code : si le prof voit qui a coché, et combien de temps une ligne non cochée reste « en retard »
  (30 jours pour les affectations).
- Nouvel accès en lecture : les élèves d'une classe lisent un contenu cité dans un travail à faire de
  la classe. Policies et tests d'intégration à écrire (RLS), revue `security-auditor`.
- « Mon travail » lit désormais aussi les travaux à faire du cahier de texte, avec leur échéance
  (`resolveHomeworkItems`).
