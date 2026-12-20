---
rubrique: claude
couvre:
  - 'scripts/prevenir/**'
verifie: 2026-12-08
---

# Comment Claude prévient David

David travaille presque toujours à distance. Une session qui s'arrête pour l'attendre lui envoie
une notification sur l'iPhone ; sinon il ne le sait qu'en revenant voir.

## En clair

### Ce que ça fait

David lance souvent plusieurs sessions de Claude en même temps, puis s'éloigne du Mac mini. Quand
une session s'arrête parce qu'elle a besoin de lui, elle le lui fait savoir par une
**notification sur l'iPhone**, titrée « Claude a besoin de toi ». Le message tient en une ligne :
le nom de la session, puis ce qu'elle attend.

| Ce qu'attend la session               | Ce que lit David                                            |
| ------------------------------------- | ----------------------------------------------------------- |
| qu'il essaie une page en cours        | « Session « series-4e » : un lien est prêt à essayer. »     |
| qu'il réponde à une question          | « Session « series-4e » : une question attend ta réponse. » |
| autre chose, dit en une courte phrase | « Session « series-4e » : page à cocher prête. »            |

Le message ne contient **ni le lien, ni la question** : David les lit en ouvrant la session. La
notification passe par un service extérieur (ntfy.sh), qui ne doit rien apprendre du travail en
cours.

Si la notification ne part pas (réseau coupé, canal absent), la session continue quand même, et
le dit dans son message.

### Comment s'en servir

**Claude** : juste avant son dernier message, quand la suite dépend d'un geste de David, une
seule commande : `pnpm prevenir lien`, `pnpm prevenir question` (sans texte), ou
`pnpm prevenir geste "…"` avec une courte phrase. Le nom de la session est trouvé tout seul.

**David** : rien à régler. La notification arrive sur l'iPhone ; il ouvre la session nommée et y
trouve le lien, la question ou le geste demandé.

### Les décisions et pourquoi

Mis en place le 2026-11-25, avec les autres outils pour travailler à distance (`pnpm voir`,
`pnpm lien`, le bouton « Signaler ») :

- **Seulement quand la session attend David**, jamais pour dire que tout va bien (CI verte, PR
  mergée, fin du travail) : la session merge seule, et une notification qui ne demande rien
  apprend à ne plus les lire.
- **Pas de doublon avec les demandes d'autorisation**, qui ont déjà leur propre notification.
- **Rien du contenu ne sort** : ni lien, ni question, ni chemin de fichier, ni adresse, ni prénom.
  Une phrase de `geste` qui en contient un est refusée avant l'envoi.
- **Le même message n'est pas renvoyé avant 10 minutes** : une session qui répète la commande ne
  fait pas sonner l'iPhone deux fois.
- **Une notification ne bloque jamais le travail** : si elle échoue, la session le dit et
  continue.

### Ce qu'on pourrait améliorer

- **La session doit penser à l'appeler** : une session qui s'arrête sans la commande (oubli,
  plantage) ne prévient personne.
- **Deux questions de suite, un seul message** : une nouvelle question de la même session dans les
  10 minutes donne le même texte, qui n'est pas renvoyé.
- **Une date comme « 28/11 » est refusée** dans la phrase de `geste` (la barre oblique passe pour
  un chemin) : écrire « 28 nov. ». Ce piège a fait taire la notification d'une nuit de tests
  morte, en novembre 2026.
- **Une session sans nom** (ni `/rename`, ni worktree : par exemple dans le dépôt principal)
  s'annonce « sans nom » : David doit chercher laquelle l'appelle.

## Utilisation

```bash
pnpm prevenir lien                        # « Session « <sujet> » : un lien est prêt à essayer. »
pnpm prevenir question                    # « Session « <sujet> » : une question attend ta réponse. »
pnpm prevenir geste "page à cocher prête" # « Session « <sujet> » : page à cocher prête. »
pnpm prevenir question --essai            # montre le message, n'envoie rien
pnpm prevenir geste "bilan de la nuit à lire" --session tache-de-nuit   # nom imposé
```

## Quand s'en servir

**Seulement quand la session s'arrête et attend un geste de David**, juste avant son message
final :

| Mot        | Quand                                                                                                    |
| ---------- | -------------------------------------------------------------------------------------------------------- |
| `lien`     | un lien de `pnpm lien` est prêt, et la suite attend son essai                                            |
| `question` | une question lui est posée (phase 0, décision, question d'accès d'une migration) et rien n'avance        |
| `geste`    | autre chose à faire par lui : page à cocher à relire, commande à lancer (`db:migrate`, écriture en prod) |

**Jamais** pour dire que quelque chose va bien ou est fini : CI verte, PR ouverte ou mergée, fin
d'une phase, fin de session, « bon moment pour `/clear` ». La session merge seule ; une
notification qui ne demande rien apprend à ne plus les lire.

Les demandes d'autorisation ont déjà leur notification (« Claude attend ton accord », réglage du
poste de David, hors dépôt) : ne pas la doubler.

## Ce que dit le message, et ce qu'il ne dit pas

- Le canal est ntfy.sh, un **service extérieur** : le message porte le nom de la session et une
  formule fixe. **Ni le lien, ni le texte de la question** : David les lit dans la session.
- La phrase de `geste` : une ligne, 80 caractères au plus, **sans chemin ni adresse** (`/`, `@`,
  nom à point comme un fichier ou un domaine, adresse IP, `localhost`, port : refusés). Pas de
  prénom, pas de donnée d'élève.
- Nom de la session : `--session`, sinon son `/rename`, sinon le sujet du worktree
  (`ubumaths-wt-<sujet>`). Un `/rename` qui porte un chemin, une adresse ou le nom du projet est
  ignoré (le sujet du worktree le remplace). Hors d'un worktree et sans `/rename` : « sans nom »,
  jamais le nom d'un dossier.

## Comportements

- **Doublon** : le même message de la même session n'est pas renvoyé avant 10 minutes (« déjà
  envoyé »). État : `~/.local/state/prevenir/envois.json`.
- **Jamais bloquant** : pas de canal (`~/.config/surveillance-machine/ntfy-topic`, créé par
  `pnpm surveillance:installer`), réseau coupé ou envoi refusé → une ligne « ⚠️ notification pas
  partie », code de sortie 0. La session continue, et le dit à David dans son message.
- **Commande mal écrite** (mot inconnu, texte après `lien` ou `question`, phrase refusée) : code 1,
  rien d'envoyé.

## Tests

`scripts/__tests__/prevenir.test.ts` : la logique, et la commande lancée contre un faux serveur
ntfy local (aucun envoi réel).

Revérifiée en entier le 2026-12-08 (`verifie:`).
