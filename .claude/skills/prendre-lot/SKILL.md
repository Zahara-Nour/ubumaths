---
name: prendre-lot
description: Traiter les écarts du registre (tous les types, V L M C D T et E des vérifications à l'écran) — ranger les écarts neufs dans docs/wip/ecarts-lots.md, puis choisir, réserver et ouvrir un lot. Utiliser quand David tape /prendre-lot, « prends un lot », « prends le lot X », « traite les écarts », « choisis un lot d'écarts » ou lance une session de plus sur les écarts.
---

# Prendre un lot d'écarts

But : **une seule porte d'entrée pour tous les écarts** (décision de David du 2026-12-04). Le fichier [`docs/wip/ecarts-lots.md`](../../../docs/wip/ecarts-lots.md) fait foi : chaque écart ouvert du registre y est à une seule place (lot, porté par un chantier, attend David, suspendu, à ranger). Le lire **en entier** avant tout.

Argument : `/prendre-lot` (la skill choisit) ou `/prendre-lot <nom>` (David choisit). Un argument qui est une **question** n'est pas un nom de lot : y répondre, sans rien réserver.

**Sessions lancées par `pnpm ecarts lancer`** (plusieurs lots en parallèle, David ne fait rien ; décision du 2026-12-05) :

- `/prendre-lot --ranger` : étapes 1 et 2 seulement (lire, ranger, commiter, pousser), puis une ligne « Rangement poussé. » et s'arrêter. Rien d'autre : ni lot pris, ni worktree. La commande attend ce push, puis ferme la fenêtre.
- `/prendre-lot <nom>` dont « Pris par » vaut déjà `ecarts-<nom> (date)` **et** dont le worktree `../ubumaths-wt-ecarts-<nom>` existe sans journal `docs/wip/ecarts-<nom>-progress.md` : la commande a rangé, réservé et créé le worktree (branche `fix/ecarts-<nom>`). Faire l'étape 1, sauter les étapes 2 à 4 (**ne pas ranger** : une autre session le fait), puis l'étape 5 dans ce worktree.

## 1. Lire l'état

Toujours depuis le dépôt principal, à jour :

```bash
cd /Users/david/Coding/js/ubumaths && git pull --rebase && git status -sb | head -3
```

Pull refusé → s'arrêter et le dire à David, ne rien réserver.

Puis chercher les écarts **à ranger** (ouverts au registre, absents de `ecarts-lots.md`) :

```bash
python3 -I -c "
import re
r=open('docs/ecarts/registre.md',encoding='utf-8').read()
l=open('docs/wip/ecarts-lots.md',encoding='utf-8').read()
ids=[m.group(1) for m in re.finditer(r'^- ([A-Z]\d+(?: bis)?) · ',r,re.M)]
seen=lambda i: re.search(r'(?<![A-Za-z0-9])'+re.escape(i)+r'(?![0-9])',l)
print('À ranger :',' '.join(i for i in ids if not seen(i)) or 'rien')
"
```

## 2. Ranger, s'il y a lieu

Pour chaque écart à ranger, lire sa ligne au registre (`grep -E "^- (V198|E100) · " docs/ecarts/registre.md`), puis le mettre à **une** place :

- **un lot existant non commencé** de la même zone de code (colonne « Écarts ») ;
- sinon **un lot neuf**, placé dans l'ordre (un lot mathAST dans le tableau mathAST) ; s'il doit attendre quelque chose, ses « Notes » commencent par « attend … » (c'est ce que lit `pnpm ecarts lancer`) ;
- **« Portés par un chantier »** si un chantier en cours le dit à lui (greper son numéro dans `docs/wip/*-progress.md`) ;
- **« Attend David »** si rien ne se code avant un geste de lui ;
- **« Suspendus ou reportés »** si son état au registre le dit.

Jamais dans un lot **en cours** (une autre session y travaille) : lot neuf à côté. Chaque identifiant écrit en entier. Relancer la commande : « À ranger : rien ». Commiter ce fichier seul, comme à l'étape 4. Ranger ne demande rien à David.

## 3. Choisir

Compter les lots **en cours**. Puis, dans l'ordre :

1. **Six lots en cours ou plus → ne rien prendre.** Le dire à David (liste des lots en cours) et s'arrêter.
2. **David a nommé un lot** : le prendre s'il est libre. En cours ou fini → le dire et s'arrêter (sauf session lancée par `pnpm ecarts lancer`, voir plus haut). S'il enfreint une règle ci-dessous, le dire et attendre sa réponse.
3. **Sinon, le premier lot libre de haut en bas** (tableau « Lots », puis tableau mathAST), en sautant :
   - un lot **mathAST** si un autre lot mathAST est en cours ;
   - **`formatdate`** tant qu'un autre lot est en cours ou libre ;
   - un lot dont les « Notes » **commencent** par « attend » (« attend David : … »).
4. Aucun lot prenable → le dire à David (ce qui reste, pourquoi c'est bloqué) et s'arrêter.

Ne pas demander confirmation du choix : la réservation est un commit de doc, David peut la défaire d'un mot.

## 4. Réserver, avant tout travail

Écrire `ecarts-<lot> (AAAA-MM-JJ)` dans « Pris par » ; mettre à jour la ligne `status:` (lots en cours). Puis :

```bash
pnpm format docs/wip/ecarts-lots.md
git commit -m "docs(wip): ecarts-lots, lot <lot> pris" -- docs/wip/ecarts-lots.md
git push
```

**Push refusé = une autre session a réservé en même temps.** `git pull --rebase`, relire : lot pris par une autre → retirer sa réservation et reprendre à l'étape 3. Conflit → garder la réservation de l'autre.

La réservation n'existe que **poussée** : ne rien commencer avant.

## 5. Ouvrir le chantier

- Sujet `ecarts-<lot>` · worktree `../ubumaths-wt-ecarts-<lot>` · branche `fix/ecarts-<lot>` (`chore/…` pour du code mort ou des commentaires ; déjà créés, `fix/…`, quand `pnpm ecarts lancer` a ouvert la session) · journal `docs/wip/ecarts-<lot>-progress.md` avec son bloc « Reprendre ici », commité au premier commit.
- Lire au registre les lignes du lot, et elles seules : `grep -E "^- (V187|V191) · " docs/ecarts/registre.md`.
- Lire [registre-des-ecarts.md](../../../docs/pratiques/registre-des-ecarts.md) si la session ne l'a pas encore lu ; et le « Reprendre ici » du chantier que les « Notes » du lot citent.

Premier message à David, en cinq lignes : écarts rangés (s'il y en avait) · lot pris et ses écarts · worktree et branche · par quoi la session commence · « Pour nommer la session : `/rename ecarts-<lot>` ».

## 6. Travailler le lot

Les règles de `ecarts-lots.md` s'appliquent ; celles qui s'oublient :

- **Vérifier chaque écart avant de le corriger** : périmé, déjà corrigé ou faux → le clore au registre en le disant, sans code.
- **Lot « sans décision »** : aucune question. **Autres lots** : chaque bug visible commence par sa phase 0 (mots simples, un exemple ; attendre la réponse).
- **Pas de chasse aux cas voisins.** Un cas voisin n'entre au registre que s'il vient d'un cas réel d'élève ou de prof (David, 2026-11-27).
- Écart qui touche les fichiers d'un autre lot **en cours** : l'écrire dans les « Notes » et le laisser pour la fin.

## 7. Clore le lot

Tous ses écarts corrigés, clos, ou déplacés (dans la bonne section de `ecarts-lots.md`, avec la raison) :

1. barrer les lignes au registre (ou laisser la tâche de nuit barrer les preuves vertes) ;
2. `fait (#PR, AAAA-MM-JJ)` dans « Pris par » ;
3. archiver le journal dans `docs/archive/wip/` ;
4. commit de doc direct sur `main`, `-- <ses fichiers>`, poussé ;
5. dire à David : « Lot `<lot>` fini. Bon moment pour `/clear`, puis `/prendre-lot` pour le suivant. »

Une session qui s'arrête **avant** la fin du lot garde la réservation : journal à jour, le lot se reprend par `/reprendre ecarts-<lot>`. Lot abandonné → vider « Pris par » et écrire dans « Notes » ce qui a été fait.
