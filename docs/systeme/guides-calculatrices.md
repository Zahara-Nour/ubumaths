---
rubrique: site-public
couvre:
  - 'src/lib/calculatrices/**'
  - 'src/lib/components/calculatrices/**'
  - 'src/routes/(public)/calculatrices/**'
verifie: 2026-12-08
---

# Les guides calculatrices

> Revérifiée en entier le 2026-12-08 (`verifie:`). Le chantier (décisions, sources, simulateur) est dans
> [guides-calculatrices-progress.md](../wip/guides-calculatrices-progress.md) — cette doc ne le
> recopie pas.

## En clair

### Ce que ça fait

Les élèves n'ont pas tous la même calculatrice. Les **guides calculatrices** sont des pages
publiques, sans compte. Pour une calculatrice et un niveau, le guide dit **où trouver chaque outil
du programme, touche par touche**, et quels pièges éviter.

On choisit d'abord sa calculatrice, rangée sous « Collège » ou « Lycée », puis son niveau, de la 6e à
la terminale (spécialité, maths expertes, maths complémentaires, voies technologiques). Le guide
d'un niveau montre :

- **« Nouveau en Seconde »** (ou au niveau choisi) : une carte par outil du programme, avec
  l'application de la calculatrice à ouvrir, puis les étapes numérotées. Les touches sont
  dessinées comme sur la machine ;
- **« Rappels des années précédentes »** : les outils des niveaux d'avant, repliés, un niveau par
  bloc. Le guide de Seconde rappelle ceux de la 3e, de la 4e, etc. ;
- **« Les pièges »** : ce qui trompe souvent, comme −2² qui donne −4, les degrés et les radians, ou
  l'écart type de l'échantillon ;
- un bouton **« Télécharger la fiche PDF »**, qui reprend le guide dans le même ordre, pour
  l'imprimer.

<!-- capture: /calculatrices/numworks/seconde format=telephone zone="article[aria-labelledby='tache-graph-analysis']" -->

![Une carte du guide NumWorks de Seconde sur téléphone, « Sur la courbe : image, zéro, intersection, maximum, minimum » : l'application Grapheur, puis les étapes avec les touches dessinées. En local, la carte porte « Non relu sur la machine »](images/guides-calculatrices-carte.webp)

Certaines cartes portent un bandeau bleu : **« Pour contrôler ton résultat, pas pour le
remplacer »**. C'est le cas quand le programme attend que l'élève sache le faire à la main, par
exemple les racines d'un trinôme, une intégrale ou le nombre dérivé. Quand la calculatrice n'a pas
la fonction, la carte ne disparaît pas : elle dit « Pas de fonction dédiée » et montre comment faire
autrement. Une fonction apparue avec une mise à jour pourra le dire aussi (« À partir de la version
N du système ») : c'est prévu, mais aucune carte de la NumWorks ne s'en sert encore.

Pour les niveaux sans guide, la page explique pourquoi au lieu de rester vide : pas de calculatrice
au CP, au CE1 et au CE2 (le programme l'exclut), pas encore de guide au CM, pas de maths dans le
tronc commun de terminale générale.

**Où on en est.** Seule la **NumWorks** est écrite : 84 cartes et 13 pièges, pour tous les
niveaux. Les six autres calculatrices (Casio fx-92+, TI-Collège Plus, Casio Graph 35+E II et
90+E, TI-83 Premium CE, TI-82 Advanced) sont annoncées « Bientôt ». ⚠️ **En production, tout est
encore « Bientôt », NumWorks comprise** : une carte n'est montrée au public qu'une fois relue sur une
vraie calculatrice, et aucune ne l'est encore. Sur l'ordinateur de travail, les cartes non relues
s'affichent avec l'étiquette orange « Non relu sur la machine ».

### Comment s'en servir

1. **Élève ou parent** : ouvrir « Guides calculatrices », choisir sa calculatrice, puis son niveau.
   Ouvrir les « Rappels » si on a oublié un outil d'une année d'avant.
2. **Prof** : donner l'adresse du guide aux élèves, ou télécharger la fiche PDF et la distribuer en
   début d'année.
3. **David, pour publier la NumWorks** : relire chaque carte et chaque piège sur sa calculatrice,
   avec la page à cocher (« ok » ou « à revoir », avec un commentaire). Une PR marque ensuite les
   cartes relues comme publiables et ouvre les guides à Google.

Rien dans l'appli ne mène encore à ces pages : ni la barre de gauche, ni le tableau de bord, ni la
page « Pour les élèves ». On y arrive par leur adresse.

### Les décisions et pourquoi

Toutes tranchées par David le 2026-10-12 :

- **Une page et une fiche PDF**, faites depuis le même contenu : la page pour chercher, la fiche
  pour imprimer, sans risque qu'elles se contredisent.
- **Pages publiques**, pour les élèves, les parents et Google : elles ne contiennent aucune donnée
  personnelle.
- **Une carte non relue sur la vraie machine n'est jamais montrée au public** : une séquence de
  touches fausse serait recopiée par les élèves. Chaque étape vient du mode d'emploi officiel du
  fabricant ; pour la NumWorks, presque toutes ont aussi été rejouées sur son simulateur. Mais le
  simulateur ne montre pas ce qui est imprimé sur les touches : il ne remplace pas la relecture.
- **La NumWorks d'abord**, de bout en bout, avant les autres modèles.
- **Des touches dessinées**, pas des photos d'écran.
- **Guides à partir de la 6e** ; **chaque guide reprend les niveaux d'avant** en rappels, dans
  l'ordre des niveaux de Chiphre. Les maths complémentaires suivent la 1re spécialité ; les maths
  expertes reprennent la terminale spécialité, suivie en même temps.
- **Les solveurs, la dérivée et l'intégrale de la calculatrice sont rangés en « contrôler »**,
  jamais en « résoudre » : le programme attend la méthode à la main.
- **Statistiques au collège en « contrôler »** aussi : le programme du collège parle de tableur.
- **Le mode examen a sa carte**, à part : c'est une règle d'examen, pas un point du programme.
- **La loi normale n'est pas traitée** : elle n'est pas au programme de terminale spécialité.
- **« Conjecturer une limite au tableau de valeurs » est gardé** : David a refusé qu'on le retire.
- **Le contenu vit dans le code**, pas en base : on passera en base si les corrections deviennent
  fréquentes.
- **Les guides sont cachés à Google** tant que rien n'est relu, pour ne pas lui montrer des pages
  « Bientôt » : ils sont absents du plan du site, et une page qui n'a rien à montrer demande à ne
  pas être indexée.

### Ce qu'on pourrait améliorer

- **La relecture de la NumWorks sur la vraie machine** n'est pas faite : sans elle, rien n'est
  visible en production.
- **Les six autres calculatrices** sont à écrire.
- **Le guide du CM** est reporté.
- **Des captures d'écran de la NumWorks** aideraient sur certaines cartes. Elles ne sont pas
  publiées : la licence du simulateur reste à vérifier.

## À quoi ça sert

Pour chaque calculatrice courante et chaque niveau, un guide public dit où trouver chaque outil du
programme, touche par touche, et les pièges à éviter : `/calculatrices` (choix du modèle),
`/calculatrices/<modele>` (choix du niveau), `/calculatrices/<modele>/<niveau>` (le guide, avec un
bouton « Télécharger la fiche PDF »).

## Comment c'est rangé

| Fichier (`src/lib/calculatrices/`) | Rôle                                                                                                                          |
| ---------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| `tasks.ts`                         | Les tâches, communes à tous les modèles : niveau d'apparition, statut, codes du programme. Un `id` ne change jamais.          |
| `models/<modele>.ts`               | Pour un modèle : ses touches (`keys`), une séquence par tâche, ses pièges, chacun sourcé.                                     |
| `levels.ts`                        | Niveaux à guide (6e → Tle), adresse lisible (`seconde`, `maths-complementaires`), filiation.                                  |
| `guide.ts`                         | `buildGuide` : les tâches du niveau, puis les « Rappels » des niveaux hérités ; `parseStep` : texte et touches.               |
| `routing.ts`                       | Ce que donne une adresse : guide, niveau sans guide (avec la raison), niveau hors du modèle, ou 404.                          |
| `page-data.ts`                     | Les données des trois pages, calculées sur le SERVEUR (`+page.server.ts`) : le contenu non relu ne part jamais au navigateur. |
| `typst.ts`                         | La fiche PDF, depuis le même guide que la page (mêmes tâches, même ordre), compilée dans le navigateur.                       |

## Les règles à connaître

- **Statut d'une tâche** : `programme` (le programme la demande), `verifier` (le programme attend
  une méthode à la main : la page affiche « Pour contrôler ton résultat, pas pour le remplacer »),
  `pratique` (usage de la machine, mode examen).
- **Filiation** : copie de la table `grade_predecessors`, arrêtée à la 6e (pas de guide avant) ;
  seul ajout, les maths expertes reprennent la Tle spécialité, suivie en même temps. Les maths
  complémentaires héritent de la 1re spécialité.
- **Une touche s'écrit `[[id]]`** dans une étape, `id` déclaré dans `keys` du modèle ; les crochets
  simples restent du texte (intervalles, listes Python).
- ⚠️ **Une séquence non relue sur la vraie machine (`verifiedOnDevice: false`) est invisible en
  production**, visible en local (`dev`). Un modèle sans séquence visible est « Bientôt ». Les
  `load` sont des `+page.server.ts` et aucun fichier client n'importe `models/` : le texte non
  relu n'est même pas dans le JavaScript du navigateur (test `page-data.test.ts`).
  `checkedInSimulator` dit qu'elle a été rejouée au simulateur officiel : utile, mais ne remplace
  pas la relecture sur machine (libellés imprimés des touches).
- **Tâche sans fonction dédiée** : jamais omise, `noDedicatedFunction` + le contournement.
  **Fonction récente** : `sinceVersion` (« à partir de la version 26 »).
- **Niveaux sans guide** : CP-CE2 (le programme du cycle 2 exclut la calculatrice), CM (pas de calculatrice personnelle, guide pas encore écrit),
  Tle générale (pas de maths) — l'adresse affiche la raison au lieu d'une page vide.

- **Fiche PDF** : tout texte y est écrit en chaîne Typst `#"…"`, affichée telle quelle (ni liste,
  ni titre, ni guillemets typographiques ; test `typst.test.ts`). Compilée avec typst.ts 0.6.1-rc5
  (`package.json`).

- ⚠️ **Sitemap** : `/calculatrices/**` est exclu (`src/lib/seo/sitemap-pages.ts`) tant que rien
  n'est relu, pour ne pas montrer à Google des pages « Bientôt ». La PR qui publie les premières
  séquences relues doit les y lister.

## Ajouter un modèle

Remplir `models/<modele>.ts` (il est déjà annoncé « Bientôt » dans `models/index.ts`). Le test
`integrite.test.ts` refuse une tâche inconnue, une étape vide, une séquence sans source https, une
touche non déclarée, et exige toutes les tâches non facultatives des niveaux du modèle.
