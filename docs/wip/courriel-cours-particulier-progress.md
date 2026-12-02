# Chantier `courriel-cours-particulier`

## Reprendre ici

_Mis à jour le 2026-12-02, PR #3609 ouverte (orange B et cadre Outlook ajoutés)._

- **État** : phrase d'accueil + habillage B des deux courriels, logo transparent, objet du courriel final « Chiphre : l'espace de <prénom> est prêt » (invitation inchangée : « Créez l'espace de <prénom> sur Chiphre »), orange cuivré `#b85309` (maquette B, David), cadre de 600 px pour Outlook de bureau, tests verts, doc `comptes-classes-ecoles.md` à jour · **Prochaine action** : CI de #3609 puis merge (`pnpm pr:merger 3609`) ; revue faite, rien de bloquant · **En attente de David** : rien · **Pièges en cours** : le logo est servi par le site, il n'apparaît dans les vrais courriels qu'après un `deploy:prod` (pas demandé) · **Worktree / branche** : `ubumaths-wt-courriel-cours-particulier` / `feat/courriel-cours-particulier`

## Demande de David (2026-12-02)

- Phrase d'accueil : « Pour les cours particuliers de <prénom>, voici le lien qui crée son espace sur
  Chiphre, la plateforme éducative personnelle de M. Le Jolly pour l'enseignement des
  Mathématiques. » (plus de « (Akadada) »).
- Look plus professionnel : 3 maquettes (A personnage, B spirale sobre, C image de partage) ;
  **B choisie**, sans « Cours particuliers de M. Le Jolly » dans le bandeau. Même habillage pour le
  courriel final (identifiant). Signature « M. Le Jolly, Professeur de mathématiques · chiph.re ».

## Historique

- 2026-12-02 : `private-lesson-layout.ts` (habillage commun), logo spirale transparent
  `static/images/email/logo-chiphre.png` (108 px, tiré de `static/logo.svg`), tests des deux
  courriels ; rendu vérifié (Playwright, largeur bureau et iPhone) et envoyé à David.
