# 0050 — Versions d'une fiche (historique) et déclinaisons (travail différencié)

- **Statut** : acceptée — phase 0 du chantier `versions-fiches` (journal
  [`docs/archive/wip/versions-fiches-progress.md`](../archive/wip/versions-fiches-progress.md))
- **Date** : 2026-12-03 · **Décidée par** : David (« je valide », puis réponses aux questions)
- **Complète l'[ADR 0044](0044-versions-d-un-exercice.md)** (versions d'un exercice) et **corrige
  son « Écarté »** : les versions côte à côte avaient été écartées sur une demande mal cadrée ;
  elles reviennent ici, au niveau de la **fiche** et sur sa **composition**, pas sur l'exercice.

## Contexte

L'ADR 0044 versionne les exercices : la fiche choisit la version de chacun. Mais tout le reste de
la fiche (exercices présents, ordre, sections, consignes, points) est modifié **en direct** pour
toutes ses affectations. David distribue une fiche sur papier, puis veut la retoucher pour la
prochaine classe sans que la version en ligne de la première classe change. Il veut aussi
différencier la **composition** d'une fiche selon les élèves (plus d'exercices pour les élèves
autonomes, moins pour une évaluation aménagée) ; l'intérieur d'un exercice est déjà différencié
par le niveau de guidage choisi à l'affectation (ADR 0023).

## Décision

### Historique

1. Une fiche a des **versions** successives (v1, v2…) avec une note facultative. « Nouvelle
   version » recopie la dernière : sections, exercices et leur ordre, version de chaque exercice,
   points, consignes, déclinaisons.
2. Une version est **en préparation** jusqu'à ce que le prof la marque **prête**.
3. Une **affectation pointe vers une version**. Une nouvelle affectation prend la dernière version
   prête par défaut ; un menu en choisit une autre.
4. Une coquille se corrige **sur place** dans la version, affectations en cours comprises (même
   règle que l'ADR 0044 point 3) ; seule une vraie retouche passe par « Nouvelle version ».
5. Une affectation en cours **peut passer** à une autre version, avec confirmation. Un exercice
   absent de la nouvelle version disparaît pour l'élève ; le prof garde ce qui s'y rattachait
   (signalements).
6. Une version utilisée par une affectation, ou la seule d'une fiche, ne se supprime pas.
7. **Reprise** : chaque fiche devient sa v1, chaque affectation pointe vers la v1 ; rien ne change
   à l'écran. Une fiche à une seule version n'affiche ni menu ni numéro.

### Déclinaisons

8. Une fiche peut avoir des **déclinaisons** nommées par le prof (« Autonomes », « Évaluation
   aménagée »…). Une seule fiche, pas des fiches sœurs : un tronc commun, un historique commun.
9. Chaque exercice est dans toutes les déclinaisons par défaut ; le prof peut le réserver à
   certaines. Les déclinaisons appartiennent à la fiche ; leur contenu, à chaque version.
10. **Numérotation** (David, 2026-12-03). La fiche a une **déclinaison principale** (celle de
    B1, sans nom). Ses exercices sont numérotés 1, 2, 3… et gardent ce numéro dans toutes les
    déclinaisons ; une déclinaison qui en retire a des **trous** (1, 2, 4), accepté (les élèves
    d'une évaluation aménagée le savent). Un exercice **en plus** (absent de la déclinaison
    principale) se place **où le prof veut** et prend le numéro de l'exercice principal qui le
    précède suivi de « + » : **3+**, puis **3++**, **3+++** s'il y en a plusieurs à la suite. La
    déclinaison principale n'a donc jamais de trou ni de « + ». Un exercice en plus ne peut pas
    précéder le premier exercice principal. L'ordre des exercices est le même pour toutes les
    déclinaisons.
11. Une affectation choisit **version puis déclinaison**, pour une classe ou des élèves nommés
    (groupes d'élèves : autre chantier).
12. Le nom d'une déclinaison n'est **jamais visible par l'élève** (écran, PDF, adresse, réponse
    d'API), et l'élève ne reçoit **que** les exercices de sa déclinaison.
13. Total de points imprimé : celui des exercices de la déclinaison, sauf total fixé à la main.

## Conséquences

- **Accès** (David, 2026-12-03) : personne ne gagne de lecture ; l'élève **perd** la lecture des
  exercices des autres déclinaisons de sa fiche.
- Tout ce qui cite une ligne de fiche (`worksheet_assignment_exercise_settings`,
  `worksheet_error_reports`) doit survivre au passage d'une affectation à une autre version.
- La copie de l'élève (valeurs tirées, ordre mélangé) reste la même pour un exercice présent dans
  les deux versions.
- Vocabulaire : « Version » (de fiche) et « Déclinaison » dans CONTEXT.md. `worksheets.version`
  (toujours 1, jamais lue) n'est pas ce mécanisme.

## Écarté

- **Déclinaisons en fiches sœurs** reliées entre elles : toute retouche du tronc commun serait à
  refaire dans chaque fiche.
- **Renumérotation continue par déclinaison** : inutile, les élèves concernés savent qu'ils ont une
  fiche aménagée, et des numéros communs simplifient la correction collective.
- **Section « Pour aller plus loin » imposée en fin de fiche** : David veut placer un exercice en
  plus où il veut.
- **Un seul numéro par exercice pour toute la fiche** (trous chez le groupe principal), **« bis »**,
  **un mot** (« Défi 1 ») : David préfère « 3+ ».
- **Toute modification crée une version** : chaque coquille en créerait une, et la référence en
  ligne d'une classe ne serait jamais corrigée.
- **Groupes d'élèves dans la classe** : chantier à part.
