# 0054 — Groupes d'élèves d'une classe ; une distribution vise une classe et se règle par groupe

- **Statut** : acceptée — chantier `groupes-eleves` (journal
  [`docs/archive/wip/groupes-eleves-progress.md`](../archive/wip/groupes-eleves-progress.md), § 2, 4, 5)
- **Date** : 2026-12-11 · **Décidée par** : David (réponses aux questions Q1 à Q7 et choix de la
  voie B)
- **Complète l'[ADR 0050](0050-versions-et-declinaisons-d-une-fiche.md)** : son point 11 renvoyait
  les groupes d'élèves à « un autre chantier » ; le voici. Préalable à la PR 2 du chantier
  `mon-travail` (le lien d'une fiche citée pointe vers une distribution : il n'est juste pour tous
  les élèves que si la distribution porte les groupes).

## Contexte

Une distribution de fiche porte un seul réglage pour tous ses élèves : une version, une
déclinaison, un niveau de guidage. Différencier une fiche dans une classe (« Autonomes » d'un côté,
« Besoin d'aide » de l'autre) demande aujourd'hui plusieurs distributions, donc plusieurs pages
« Progression ». David veut **une seule distribution pour une fiche différenciée**.

Une distribution de fiche peut aujourd'hui viser plusieurs classes et des élèves nommés en plus.
En prod (2026-12-11), les 12 distributions de fiches visent chacune une seule classe, sans élève
nommé ; les sept autres sortes de distribution (exercice, contrôle, Python, Blocs…) ont une classe
ou un élève par ligne.

## Décision

### Groupes de référence

1. Une classe a des **groupes** nommés par le prof (« Autonomes », « Besoin d'aide »), créés,
   renommés, modifiés à volonté. Plus tard, des groupes créés automatiquement d'après les
   résultats (séries, contrôles…) rempliront ces mêmes groupes.
2. Un élève est dans **un groupe au plus** de sa classe (Q2).
3. Le nom d'un groupe n'est **jamais visible par un élève** : ni écran, ni PDF, ni adresse, ni
   réponse d'API (même règle que le nom d'une déclinaison, ADR 0050 point 12).

### Ce que vise une distribution

4. Une distribution vise **une classe**, **ou** des **élèves choisis** (un élève hors classe, deux
   élèves de la 4eA pour du soutien…), **jamais les deux** (Q7). « Une classe plus des élèves » n'a
   pas de sens : des élèves de la classe y sont déjà, ceux d'une autre classe n'ont rien à y faire.
5. Le formulaire garde le choix de plusieurs classes : il crée **une distribution par classe
   cochée**, avec les mêmes réglages au départ ; ensuite chacune vit sa vie (voie B, § 5).

### Réglage par groupe

6. **Par défaut, une distribution n'a pas de groupe** : un seul réglage pour toute la classe. Les
   groupes de la classe sont des **références** : le prof les **recopie** dans une distribution
   quand il veut la différencier (au formulaire ou plus tard), puis les ajuste dans cette
   distribution. Modifier un groupe de la classe ensuite ne change pas les distributions qui l'ont
   recopié. (Précisé par David le 2026-12-11, le jour même : « par défaut, il n'y a pas de groupe
   dans une distribution » ; la première rédaction recopiait les groupes à la création.)
7. Une distribution qui a des groupes se règle **groupe par groupe** : déclinaison et niveau de guidage. Les élèves sans groupe
   forment **le reste de la classe**, avec les réglages par défaut de la distribution. Un élève
   arrivé dans la classe après la création tombe dans le reste de la classe.
8. Un élève est dans **un seul** groupe par distribution. Le prof peut le **déplacer** d'un groupe à
   l'autre **dans cette distribution seulement**. S'il a commencé, sa fiche change : un exercice
   absent de sa nouvelle déclinaison disparaît pour lui, comme au passage à une autre version (ADR
   0050 point 5), après confirmation (Q4).
9. Une distribution à des élèves choisis n'a **pas de groupes** : un seul réglage pour tous.
10. Le réglage par groupe vaut pour les **fiches seulement** (seules à avoir déclinaisons et
    guidage). Pour les autres contenus, « donner à un groupe » se fera, plus tard, en cochant ses
    élèves (Q1).

### Suivi, impression

11. **Une distribution, une page « Progression »** : un seul tableau, colonnes = les exercices de
    toutes les déclinaisons utilisées ; une case grisée quand l'exercice n'est pas dans la fiche de
    l'élève ; un filtre par groupe (Q5).
12. Impression de la fiche et du corrigé : **un groupe ou tous**, au choix du prof (Q6).

## Conséquences

- La version, la déclinaison et le guidage que lit l'élève dépendent de **lui**, plus seulement de
  la distribution : `student_assignment_view(s)` (base) et les routes de l'élève qui lisent
  `guidance_level` directement changent.
- Contrainte nouvelle : une classe au plus par distribution, et pas d'élèves choisis à côté d'une
  classe. Aucune donnée de prod à reprendre (2026-12-11).
- Ligne « Distribuer / affectation » de CONTEXT.md complétée ; sa réécriture d'ensemble revient à
  la réécriture de l'ADR 0053 (chantier `mon-travail`).

## Écarté

- **Plusieurs classes par distribution** (voie A) : les groupes de deux classes mêlés, « le reste
  de la classe » ambigu, et le lien du cahier de texte de la 4eA mènerait à une distribution
  partagée avec la 4eB, dont un réglage changé pour la 4eB changerait ce que voit la 4eA.
- **Plusieurs classes, groupes seulement à une classe** (voie C) : deux règles à expliquer pour un
  cas jamais utilisé.
- **Une distribution par groupe** (ce qu'il faut faire aujourd'hui) : autant de pages « Progression »
  et de liens que de groupes ; c'est ce que David veut quitter.
- **Groupes de référence vivants dans les distributions** (un groupe modifié change les
  distributions passées) : David veut que la distribution recopie (point 6).
- **Groupes recopiés d'office dans toute distribution** : David ne veut pas de groupes partout ;
  la recopie se demande (point 6).
- **Un élève dans plusieurs groupes d'une classe** : il faudrait une règle pour choisir son groupe
  dans chaque distribution.
