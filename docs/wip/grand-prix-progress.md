# Chantier `grand-prix` — déconnexions en pleine course, signalement d'une question

## Reprendre ici

_Mis à jour le 2026-12-11, ouverture du chantier._

- **État** : diagnostic fait, phase 0 écrite (ci-dessous), aucun code.
- **Prochaine action** : réponse de David à la phase 0, puis tests rouges de la PR 1 (hook).
- **En attente de David** : validation des comportements A et B, et des questions B1 à B3.
- **Pièges en cours** : la course du 2026-12-11 à 16 h 50 ne dit rien des questions « qui plantent » (élèves déconnectés à 16 h 52, pas bloqués par la question).
- **Worktree / branche** : `../ubumaths-wt-grand-prix` · `fix/grand-prix-deconnexion`.

## Diagnostic (2026-12-11, course `ad7417aa…`, 10 élèves)

- 16 h 52 : la base a mis plus de 10 s à répondre ; `/answer` a pris 25 à 54 s
  (table `error_logs`, « Slow request »), et « Profile fetch timeout » apparaît pour au moins 8 comptes (journaux Vercel).
- `getUserProfile` (`src/lib/server/auth.ts`) rend `null` sur un délai dépassé comme sur un
  profil absent ; le hook (`src/hooks.server.ts`, `userProfileHandle`) prend ce `null` pour
  « profil inexistant » : `signOut()` puis redirection vers la connexion.
- Ensuite : 401 sur toutes les requêtes de ces comptes (dont 3 × `/stop` du prof).
- La page prof affiche « Le Grand Prix est indisponible » parce qu'elle ne lit pas le corps d'un 401 de SvelteKit (`message`, pas `error`).
- Cause du ralentissement de la base : pas trouvée (aucun déploiement à ce moment). À regarder.

## Phase 0 — comportements

### A. Une lenteur de la base ne déconnecte plus personne (PR 1)

- **Nominal** : profil lu → rien ne change.
- **Limite** : lecture du profil trop lente ou en erreur (délai, réseau, 500) → la requête
  échoue avec un **503 « Service momentanément lent, réessaie »**, **sans déconnexion** ; la
  requête suivante, si la base répond, passe normalement.
- **Erreur** : profil réellement absent (la base répond « aucune ligne ») → comportement actuel :
  déconnexion et page de connexion.
- Grand Prix : un 401 affiche « Tu as été déconnecté : reconnecte-toi » ; un 503 affiche
  « Le serveur est lent, réessaie dans un instant » (au lieu de « indisponible » pour tout).

### B. Signaler une question qui bloque (PR 2)

- **Nominal** : sous la question, un petit bouton « Signaler cette question ». Un clic envoie un
  rapport de bug **sans texte à écrire** ; un toast confirme « Question signalée, merci ».
- Le **serveur** compose le rapport à partir de la course et du rang de la question (le client n'envoie que ces deux valeurs) : modèle (id + titre),
  graine, variation, variables tirées, énoncé, réponse attendue, réponse de l'élève si elle existe, course,
  rang. La graine ne part jamais vers le navigateur (règle D18 du Grand Prix) : c'est pour ça
  que le serveur, et non la page, remplit le rapport.
- Le rapport arrive dans la page admin des rapports de bug existante (`bug_reports`,
  catégorie « Erreur de contenu »), avec un lien pour ouvrir le modèle et rejouer la graine.
- **Limite** : plusieurs élèves signalent la même question → un seul rapport par
  (course, rang), avec le nombre d'élèves qui l'ont signalée.
- **Erreur** : un élève qui n'est pas dans la course, ou un rang qu'il n'a pas atteint → refus (403/400).

Questions :

- **B1** : après le signalement, l'élève **passe à la question suivante** sans perdre de foulée ?
  (Sinon il reste bloqué, ce qui est le problème de départ.) Recommandation : oui, la question est
  sautée, ni juste ni fausse.
- **B2** : le prof voit-il les signalements pendant la course (petit compteur sur l'écran de la
  course) ? Recommandation : oui, un compteur discret, et le détail dans la page des rapports.
- **B3** : « bloqués », c'est quoi exactement : la question **ne s'affiche pas**, le **clavier ne
  répond plus**, ou la réponse est **refusée alors qu'elle est juste** ? (Le rapport capte les trois
  cas, mais la cause ne sera pas la même.)
