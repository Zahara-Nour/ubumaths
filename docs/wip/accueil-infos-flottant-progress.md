# Accueil : bouton « Infos et confidentialité » flottant

## Reprendre ici

_Mis à jour le 2026-12-09, PR de la barre latérale ouverte._

- **État** : #3800 mergée (icône « ? ») ; barre latérale triée et en groupes sur `feat/barre-laterale-tri` (PR ouverte) · **Prochaine action** : merge à la CI verte ; puis chantier `constructions-publiques` (constructions publiées lisibles sans compte, entrée « Constructions » dans les outils) · **En attente de David** : ligne sous la topbar ; bouton Connexion rouge ; lien « Upsilon » depuis la page Calculatrice (proposé) · **Pièges en cours** : aucun · **Worktree / branche** : `../ubumaths-wt-barre-laterale` / `feat/barre-laterale-tri`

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
