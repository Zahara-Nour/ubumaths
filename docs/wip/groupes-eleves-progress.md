# Chantier « groupes-eleves » : groupes d'élèves et distribution différenciée

## Reprendre ici

_Mis à jour le 2026-12-11, ouverture du chantier._

- **État** : chantier ouvert depuis `mon-travail` (préalable à sa PR 2). Rien de codé.
- **Prochaine action** : état des lieux dans le code (`worksheet_assignments`, `worksheet_assignment_students`, déclinaisons `worksheet_tracks`, guidage, page « Progression »), puis ADR (groupes + modulation par distribution), puis phase 0 (comportements en français, question d'accès) AVANT tout code.
- **En attente de David** : rien.
- **Pièges en cours** : nom de groupe jamais visible d'un élève (mineurs) ; ne pas décider seul ; décisions D3 de `versions-fiches` (archive) et ADR 0050.
- **Worktree / branche** : aucun.

## 1. Origine

Le 2026-12-11, chantier `mon-travail` (journal `docs/wip/mon-travail-progress.md`, § 5 « Remise à plat ») : David veut **une seule distribution pour une fiche différenciée**. Aujourd'hui une distribution = une version + une déclinaison, pour des classes ou des élèves nommés ; plusieurs distributions sont donc nécessaires (et autant de pages « Progression »). Les groupes d'élèves étaient renvoyés à « un autre chantier » (D3, `docs/archive/wip/versions-fiches-progress.md`, 2026-12-03).

Avec l'option A de `mon-travail` (le lien d'une fiche citée pointe vers une distribution), le lien n'est juste pour tous que si la distribution porte les groupes.

## 2. Décisions de David (2026-12-11)

1. **Groupes de référence** rattachés à une classe (« Autonomes », « Besoin d'aide »), créés, renommés, modifiés à volonté. Plus tard, des groupes créés **automatiquement** d'après les résultats (séries, contrôles…) rempliront les mêmes groupes.
2. **Une distribution se règle groupe par groupe** : déclinaison et guidage par groupe ; les élèves hors groupe = « le reste de la classe », réglages par défaut ; un élève peut être déplacé d'un groupe à l'autre **dans cette distribution seulement**. Une distribution, une page « Progression ».
3. **La distribution recopie les groupes à sa création** : modifier un groupe de référence ne change pas les distributions passées.
4. Un élève n'est que dans **un** groupe par distribution ; un élève arrivé ensuite tombe dans « le reste de la classe » ; **le nom d'un groupe n'est jamais visible par un élève** (ni écran, ni PDF, ni adresse, ni réponse d'API).
5. Chantier à part, **avant la PR 2 de `mon-travail`**. Groupes automatiques : plus tard, sur ce socle.
