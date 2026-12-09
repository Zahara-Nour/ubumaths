# Accueil : bouton « Infos et confidentialité » flottant

## Reprendre ici

_Mis à jour le 2026-12-09, après #3800 et le tri de la barre latérale._

- **État** : #3800 mergée (icône « ? » flottante sur l'accueil) ; liste de la barre latérale décidée par David (§ Historique, 2026-12-09), pas codée · **Prochaine action** : coder la barre (tri + groupes + libellés d'une ligne + survol sans agrandissement), menu mobile compris ; lien `pnpm lien` à David avant la PR · **En attente de David** : faire la barre maintenant sans l'entrée « Blocs », ou attendre le chantier `blockly-playground` ; lien « Upsilon » depuis la page Calculatrice (proposé, pas tranché) ; ligne sous la topbar ; bouton Connexion rouge · **Pièges en cours** : l'entrée « Blocs » dépend de `docs/wip/blockly-playground-progress.md` · **Worktree / branche** : aucun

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
