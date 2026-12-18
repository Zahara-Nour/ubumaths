# Accueil : bouton « Infos et confidentialité » flottant

## Reprendre ici

_Mis à jour le 2026-12-18, PR des trois retouches ouverte._

- **État** : #3800 et #3806 mergées ; PR `fix/accueil-topbar-connexion` ouverte (ombre de la barre du haut retirée, bouton Connexion à contour orange, lien Upsilon sous la Calculatrice) · **Prochaine action** : merger quand la CI est verte, puis le chantier est clos (versement du journal) · **En attente de David** : rien · **Pièges en cours** : aucun · **Worktree / branche** : `ubumaths-wt-accueil-infos-flottant` / `fix/accueil-topbar-connexion`

## Historique

- 2026-12-09 — David veut alléger l'accueil sur ordinateur. Décision : le bouton « Infos et
  confidentialité » devient une icône « ? » flottante (pas dans la topbar : il reste sur l'accueil
  seulement). Le footer disparaît. Sur iPhone SE, la dépêche du Shtam touchait l'icône : marge
  `mx-11` de chaque côté. Vu par `pnpm voir` (ordi, iPhone, iPhone SE).
- Remarque : la barre latérale qui ne défilait pas sur une fenêtre basse est déjà corrigée (V228).
- 2026-12-09 — Barre latérale, liste gardée par David (un trait entre chaque groupe) : Accueil |
  Automaths, Jeux | Python, Blockly/Scratch | Calculatrice (la nôtre), Atelier, Whiteboard (prof) |
  Shtam, Zygomatics. Sortent : Upsilon, Chiffrement (pages gardées ; Chiffrement reste atteint par
  le Tour du Royaume et le sitemap). La Tortue et Programmes de calcul sortent aussi en tant
  qu'entrées : ce sont des cas particuliers faits pour les modèles. L'entrée « Blockly/Scratch »
  (nom proposé : « Blocs », pas « Scratch ») attend l'environnement général → chantier
  `blockly-playground` ouvert le même jour, poursuivi dans une autre session.
- 2026-12-09 — Suite du tri (David) : Chiffrement gardé, dans les outils ; Glossaire ajouté (outils) ;
  Constructions ouvertes à tous (réponse de David à la question d'accès « tout le monde, même sans
  compte, pourra lire les constructions publiées ? » : oui) → chantier à part, la RLS ne laisse
  lire qu'aux comptes connectés (policy `Authenticated users can read public constructions`).
  Barre codée : `section` obligatoire sur chaque lien, `groupNavItems`, trait entre groupes dans
  la barre et le tiroir, libellés d'une ligne (« Shtam »), survol sans agrandissement. Vu par
  `pnpm voir` (visiteur, prof) et Playwright (tiroir iPhone).
- 2026-12-18 — David suit les trois recommandations : (1) la barre du haut garde son trait fin, l'ombre
  part ; (2) Connexion n'est plus rouge (rouge = erreurs, suppressions) : contour dans la couleur
  d'accent, texte en couleur normale (l'orange en texte manque de contraste sur fond clair) ; (3) sous la
  Calculatrice, une ligne « Une autre calculatrice : le simulateur Upsilon », masquée sur écran bas.
  La calculatrice passe dans un conteneur `flex-1 min-h-0` : sinon, avec `h-full`, la ligne la ferait
  déborder. Vu par `pnpm voir` (accueil et calculatrice, ordi et iPhone SE) et par Playwright après le
  choix « Lycée » (aucun défilement : hauteur de page = hauteur de fenêtre).
