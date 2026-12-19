# 0053 — « Mon travail » : le cahier de texte donne le travail de la classe, publier ouvre

- **Statut** : acceptée, **révisée le 2026-12-11** (remise à plat des fiches : Q1 et Q7 remplacées,
  flux 1, lien vers la distribution)
- **Date** : 2026-12-10, révision 2026-12-11 · **Décidée par** : David (chantier `mon-travail`,
  questions Q1 à Q7 et « Remise à plat des fiches » du journal
  [`docs/archive/wip/mon-travail-progress.md`](../archive/wip/mon-travail-progress.md))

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
  était aussi **distribuée** à la classe (ADR 0005) et arrivait dans « Mon travail », alors qu'une
  série, un exercice ou un document était seulement rangé dans le chapitre.

Première rédaction (2026-12-10) : « publier = ranger » et « la ligne du cahier donne l'accès ». En
préparant la PR 2, la remise à plat des fiches (2026-12-10/11) a montré qu'une fiche s'ouvre à
l'élève **par une distribution**, qui porte sa version, sa déclinaison et, depuis l'ADR 0054, ses
groupes. David a alors séparé deux gestes : **ouvrir** un contenu, et le **mettre dans « Mon
travail »**.

## Décision

### Deux gestes séparés

| Geste                           | Ce qu'il fait                                                                             | Par quoi                                                                                         |
| ------------------------------- | ----------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| **Ouvrir**                      | L'élève **peut** ouvrir le contenu. Rien n'arrive dans « Mon travail ».                   | Publier dans un chapitre ; pour une fiche, la distribution que crée la publication (ADR 0005)    |
| **Mettre dans « Mon travail »** | Le contenu devient **un travail à faire**, avec son échéance, rangé dans « Mon travail ». | Pour la classe : un **travail à faire** du cahier de texte. Pour des élèves choisis : « Donner » |

« Donner » à des élèves choisis fait **les deux** : il ouvre et met dans « Mon travail ».

### Le détail

| Sujet                                    | Décision                                                                                                                                                                                                                                                                              |
| ---------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Publier dans un chapitre (révisé)        | **Ouvrir**, jamais mettre dans « Mon travail ». Une fiche publiée est distribuée à la classe (ADR 0005), mais cette distribution **ne la met pas** dans « Mon travail ». Les autres types de contenu sont revus **un par un** (phase 0 chacun), sur ce principe.                      |
| Travail donné à toute la classe (Q2)     | **Uniquement par un travail à faire du cahier de texte.** La ligne fait foi : la modifier ou l'effacer change « Mon travail ».                                                                                                                                                        |
| Travail donné à certains élèves (Q2)     | Par **« Donner »** (affectation), **sans ligne au cahier de texte** : il ne concerne pas toute la classe.                                                                                                                                                                             |
| Référence de l'élève (Q2)                | **« Mon travail »**, qui réunit les travaux à faire de ses classes et ce qu'on lui a donné.                                                                                                                                                                                           |
| Ligne qui cite un contenu (Q2)           | Met le contenu dans « Mon travail » avec l'échéance de la ligne, et un « fait » donné par le site (résultats, rendu) ; le « fait » de chaque type se tranche avec ce type.                                                                                                            |
| La citation n'ouvre pas (flux 1, révisé) | **Citer ne crée jamais de distribution ni d'accès.** L'éditeur du cahier signale les élèves de la classe qui n'ont pas accès au contenu cité et propose **« l'ouvrir à la classe »**, en un clic. Même chose pour le raccourci « Ajouter au cahier de texte ».                        |
| Lien d'une fiche citée (révisé)          | Il mène à la **distribution** de la fiche pour la classe, pas à la fiche : chaque élève y trouve sa version, sa déclinaison et son guidage, réglés par groupe (ADR 0054).                                                                                                             |
| Échéance d'une fiche                     | Elle **range** « Mon travail ». Elle ne ferme pas l'accès et n'ouvre pas le corrigé.                                                                                                                                                                                                  |
| Ligne en texte libre (Q3)                | Apparaît aussi, rangée comme les autres ; **l'élève coche lui-même « fait »**. Coche non vérifiée : elle sert à s'organiser, pas à noter. Non cochée : « en retard » 7 jours (30 pour les affectations) ; sans échéance, elle part 14 jours après sa séance.                          |
| Coches vues par le prof                  | Le **nombre** d'élèves qui ont coché une ligne (« 18 / 27 »), **pas les noms**, pour commencer.                                                                                                                                                                                       |
| « Donner » à la classe d'avant (Q5)      | Devient **« Ajouter au cahier de texte »** : classe et échéance, la ligne s'écrit seule.                                                                                                                                                                                              |
| Séance de la ligne du raccourci (Q5 bis) | **La séance du jour**, modifiable ; pas cours ce jour → la dernière séance passée ; séance absente → créée. C'est une ligne ordinaire de la séance : le prof la retrouve en remplissant la séance.                                                                                    |
| Visibilité (Q5 bis)                      | **Les travaux à faire sont visibles même si leur séance n'est pas publiée**, dans « Mon travail » et dans le cahier de texte, à partir de la date de la séance. Le contenu de la séance attend toujours la publication. Le masque des sujets d'évaluation cachés s'applique toujours. |
| Travaux déjà donnés (Q6)                 | Les affectations de classe existantes **restent** jusqu'à leur échéance ; les fiches distribuées d'office par la publication **quittent « Mon travail »** et restent ouvertes dans leur chapitre. Aucune conversion en lignes du cahier.                                              |
| Quoi faire aujourd'hui (Q4)              | **Hors de cette décision** : « Aujourd'hui » (dû au prochain cours, cartes de révision, automatisme, préparer le contrôle) est un chantier suivant, bâti sur ce socle ; « Mon travail » l'accueillera.                                                                                |

### Fiche citée (tranché le 2026-12-11)

| Sujet                                   | Décision                                                                                                                                                                                                         |
| --------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| « L'ouvrir à la classe »                | Crée **la distribution seule**, avec les réglages de la publication (dernière version prête, déclinaison principale, sans groupe) ; **ne publie pas** dans un chapitre, qui reste un geste de rangement du prof. |
| Plusieurs distributions de la fiche     | **La ligne retient sa distribution** : prise d'office s'il n'y en a qu'une, sinon le prof choisit (la plus récente proposée). Redistribuer plus tard ne change pas le lien.                                      |
| « Fait » d'une ligne qui cite seulement | **Automatique** : tous les exercices de la fiche **de l'élève** (sa déclinaison) positionnés, comme pour une fiche dans « Mon travail ».                                                                         |
| « Fait » d'une ligne mixte              | **L'élève coche** ; la carte montre en plus l'avancement de la fiche (« 4 / 7 exercices »).                                                                                                                      |
| Élève sans accès au contenu cité        | La carte apparaît quand même (texte, échéance), **sans lien**, avec « Pas encore ouverte par ton professeur ».                                                                                                   |
| Autres types de contenu                 | « Publier = ouvrir » vaut comme principe ; chaque type est confirmé à son tour en phase 0 (Blocs à regarder de près).                                                                                            |

## Écarté

- **Publier = ranger, rien de plus** (Q1 A, choisie le 2026-12-10, remplacée le 2026-12-11) : une
  fiche ne s'ouvre que par une distribution ; David veut que la publication l'ouvre, sans la mettre
  dans « Mon travail ».
- **La ligne donne l'accès au contenu cité** (Q7 A, choisie le 2026-12-10, remplacée par le flux 1
  le 2026-12-11) : la fiche s'ouvre par une distribution, qui porte version, déclinaison et groupes ;
  une distribution créée en silence par une citation ne serait réglée par personne.
- **Le lien d'une fiche citée mène à la fiche** (option B du 2026-12-11) : il ne dirait pas quelle
  version, quelle déclinaison, quel groupe.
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

## Conséquences

- **[ADR 0005](0005-publication-par-element-acces-herite-de-la-classe.md)** : « Publier une fiche la
  distribue » et « deux gardes » **tiennent** (la première rédaction de cet ADR les remplaçait) ; la
  distribution née de la publication ouvre la fiche sans la mettre dans « Mon travail ». Reste
  remplacée, pour les seuls travaux à faire, l'« exception voulue, le cahier de texte » (publication
  de la séance). Le reste de l'ADR 0005 tient, dont l'accès hérité de la classe et résolu à la volée.
- « Mon travail » ne lit plus toutes les distributions : celles à des élèves choisis et les anciennes
  affectations de classe (Q6) y restent, celles nées d'une publication n'y sont plus. La distinction
  est à porter en base (PR 2).
- Un exercice Blocs publié dans un chapitre y est ouvert, pas mis dans « Mon travail » (débloque
  `blockly-suites` (c), à revoir avec ces deux gestes).
- Nouvelle donnée d'élève : la coche « fait » d'une ligne (PR 1, #3847, migration
  `20261210150845_mon_travail_coches_cahier.sql`).
- Aucun accès nouveau par la citation : les policies d'ouverture des contenus ne changent pas pour
  le cahier de texte.
- « Mon travail » lit aussi les travaux à faire du cahier de texte, avec leur échéance
  (`resolveHomeworkItems`).
