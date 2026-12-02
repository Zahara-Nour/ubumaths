# Chantier `courriel-cours-particulier`

## Reprendre ici

_Mis à jour le 2026-12-02, après #3609._

- **État** : tout est mergé (#3609) : phrase d'accueil, habillage B des deux courriels, logo transparent, objet du courriel final « Chiphre : l'espace de <prénom> est prêt », orange cuivré `#b85309`, cadre de 600 px pour Outlook de bureau · **Prochaine action** : rien côté code ; clore le chantier (versement : la doc `comptes-classes-ecoles.md` est déjà à jour, archiver ce journal) quand David le dit · **En attente de David** : `deploy:prod` quand il le voudra (le logo n'apparaît dans les vrais courriels qu'après) · **Pièges en cours** : aucun · **Worktree / branche** : aucun (retirés)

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
