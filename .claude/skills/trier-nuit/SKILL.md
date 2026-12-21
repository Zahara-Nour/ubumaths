---
name: trier-nuit
description: Trier les rouges nouveaux de la tâche de nuit (tests à l'écran, preuves d'écarts cassées) — lire le bilan, rejouer chaque rouge seul, le classer (défaut du test, vrai défaut, rouge de charge), corriger les tests, inscrire les vrais défauts au registre, écrire la section de la nuit, ouvrir la PR sans jamais la merger. Utiliser quand la tâche de nuit ouvre la session `trier-nuit-<date>`, quand David tape /trier-nuit, ou dit « trie la nuit », « lis le bilan de la nuit et trie les rouges ».
---

# Trier la nuit

But : les rouges **nouveaux** d'une nuit (`pnpm nuit`) triés avant que David se lève (décision du 2026-12-06). La tâche de nuit ouvre cette session en fin de nuit s'il y a au moins un test rouge ou une preuve cassée nouveaux, quel qu'en soit le nombre (seuil de 15 retiré le 2026-12-10). Doc : [tache-de-nuit.md](../../../docs/pratiques/tache-de-nuit.md) § « Tri du matin ».

Argument : `/trier-nuit <AAAA-MM-JJ>` (la tâche de nuit le donne) ou `/trier-nuit` (la dernière nuit).

## ⛔ Session lancée par une tâche planifiée

Quand la session s'appelle `trier-nuit-<date>` (ouverte par la nuit), David dort :

- **jamais de merge**, même CI 100 % verte ; ni `db:migrate`, ni `deploy:prod`, ni écriture en prod ;
- **jamais WebKit** dans `test:verifs` (projets `iphone`, `ipad`, `ordi-safari`) : WindowServer garde chaque image capturée (Playwright #43066) ; un rouge WebKit seul se lit dans sa trace, la nuit suivante dit si le correctif tient ;
- jamais `pnpm db:neuf`, jamais la déconnexion du prof local, jamais une commande de la liste `ask` ;
- une question de conception (« ce comportement est-il voulu ? ») ne se tranche pas : elle va dans le journal et dans la notification de fin.

## 1. Lire le bilan

```bash
cd /Users/david/Coding/js/ubumaths && git pull --rebase && pnpm nuit
```

Ne trier que « Rouges nouveaux » : `test rouge : <projet> › <fichier> › <titre>` et `preuve cassée : <id>`. Les rouges déjà connus (listés sous « Vérifications à l'écran ») sont dans le journal des nuits d'avant.

Beaucoup de rouges : les regrouper par test d'abord (un test cassé par un changement voulu rougit sur les cinq navigateurs), rejouer un test de chaque groupe sur Chrome, puis les autres. Si les rejeux passent tous au vert (base ou serveur tombés pendant la nuit), le dire en une ligne dans la section de la nuit, sans rien corriger.

Worktree : celui que la nuit a créé, `../ubumaths-wt-trier-nuit-<date>` (branche `test/verifs-nuit-<date>`). Lancée à la main sans lui :

```bash
git worktree add -b test/verifs-nuit-<date> ../ubumaths-wt-trier-nuit-<date> origin/main
cd ../ubumaths-wt-trier-nuit-<date> && cp ../ubumaths/.env ../ubumaths/.env.local . && pnpm install --prefer-offline
```

## 2. Lire chaque rouge

Sorties de la nuit : `~/.local/state/nuit/sorties/` (`verifs`, `verifs-second-essai`, `verifs-webkit`, `verifs-webkit-second-essai`, chacun avec son `.json` et un dossier par test : `test-failed-1.png`, `trace.zip`, `error-context.md`).

```bash
cd ~/.local/state/nuit/sorties && python3 -I - '#1816' <<'E'
import json, re, sys
motif = sys.argv[1]
for fn in ['verifs.json', 'verifs-second-essai.json', 'verifs-webkit.json', 'verifs-webkit-second-essai.json']:
    try: d = json.load(open(fn))
    except FileNotFoundError: continue
    def walk(s):
        for sp in s.get('specs', []):
            if motif not in sp['title']: continue
            for t in sp['tests']:
                for r in t['results']:
                    if r['status'] in ('passed', 'skipped'): continue
                    err = re.sub(r'\x1b\[[0-9;]*m', '', (r.get('error') or {}).get('message', ''))
                    print('==', fn, t['projectName'], sp['file'], sp['line'], r['status'])
                    print(err[:800])
                    for a in r.get('attachments', []):
                        if a.get('path'): print('  ', a['name'], a['path'])
        for c in s.get('suites', []): walk(c)
    for s in d['suites']: walk(s)
E
```

Son histoire, nuit par nuit (un rouge « nouveau » peut être rouge depuis des jours sur un autre navigateur) :

```bash
cd ~/.local/state/nuit && python3 -I - '#1816' <<'E'
import json, glob, sys
for f in sorted(glob.glob('20*.json')):
    d = json.load(open(f))
    try: tests = d['verifs']['data']['tests']
    except (KeyError, TypeError): print(f, 'vérifs en panne'); continue
    print(f, {k.split(' › ')[0]: v for k, v in tests.items() if sys.argv[1] in k})
E
```

La trace sans interface : `unzip` dans le scratchpad, puis la suite des actions de `test.trace` (lignes `"type":"before"`, `startTime` et `title`) dit ce que le test a fait, et quand. Capture : la lire (Read).

## 3. Rejouer seul

Dans le worktree, port libre à partir de 5186 (`lsof -ti tcp:<port>` vide), base locale :

```bash
cd ../ubumaths-wt-trier-nuit-<date> && env -u PUBLIC_SUPABASE_URL -u PUBLIC_SUPABASE_ANON_KEY VERIFS_PORT=5186 \
  pnpm test:verifs <fichier>.spec.ts -g "<début du titre>" --project=ordi-chrome --output=<scratchpad>/<nom>
```

`ordi-chrome`, `ordi-firefox`, `android` seulement. `--repeat-each=6 --workers=1` pour un rouge qui ne revient pas. Lent seulement sous la charge de la nuit : processeur ralenti sous Chrome (dans le test, le temps de l'essai, jamais commité) :

```ts
const cdp = await page.context().newCDPSession(page);
await cdp.send('Emulation.setCPUThrottlingRate', { rate: 8 });
```

## 4. Classer

| Classe | Preuve | Geste |
| --- | --- | --- |
| **Défaut du test** : périmé par un changement voulu | le commit du changement (`git log -S`, `git log --since`) | test remis sur le nouveau comportement, commit cité dans le journal |
| **Défaut du test** : course, attente vide, artefact du navigateur de Playwright | la trace ou la capture le montre | attente corrigée, **attendu inchangé** |
| **Vrai défaut** de l'appli | reproduit (seul, ou ralenti) | inscrit au registre (ci-dessous), test laissé rouge |
| **Rouge de charge** | vert rejoué seul, plusieurs fois, et sous ralenti | noté, rien changé |
| **Question** | le comportement peut être voulu | journal + notification, rien changé |

**Jamais changer l'attendu d'un test seul**, sauf changement voulu prouvé par son commit. « Vert rejoué seul » ne suffit pas à dire « charge » quand le rouge revient chaque nuit, second essai compris : ralentir d'abord (#1816, classé « charge » à tort le 27 novembre, vrai défaut E101).

Preuve d'écart cassée : `pnpm ecarts rejouer <id>` ; le test de preuve se répare dans la PR, ou le journal dit pourquoi pas.

Vrai défaut, depuis le dépôt principal, aussitôt :

```bash
cd /Users/david/Coding/js/ubumaths && git pull --rebase && pnpm ecarts ajouter E --domaine "…" --constat "… ; trouvé par la nuit du <date> (<test>, <navigateurs>), reproduit …" --preuve "à la main"
git commit -m "docs(ecarts): ajout de E<n> (…)" -- docs/ecarts/registre.md && git push && git status -sb
```

(Sujet du commit en minuscule : commitlint refuse une majuscule.)

## 5. Livrer

1. Section en tête de [`docs/wip/trier-nuit-progress.md`](../../../docs/wip/trier-nuit-progress.md) (sous l'en-tête, la plus récente en premier), même forme que les précédentes : commit joué, compteurs, puis un tiret par rouge nouveau (classe, preuve, geste).
2. Tests touchés : `pnpm check:incremental` (0 erreur), rejoués verts (sauf les vrais défauts).
3. **Rien que de la doc** (tout en charge ou en écarts) : commit direct sur `main` depuis le dépôt principal (`git commit -m … -- docs/wip/trier-nuit-progress.md`), pas de PR ; le worktree reste, vide, David le retire.
4. Sinon : un commit sur la branche (`test(verifs): nuit du <date>, …`, ligne `Doc-inchangée: tests et journal seulement`), `git push -u`, `gh pr create`. Suivre la CI (`gh pr checks <n> --watch`) ; rouge → corriger, deux fois au plus. **Pas de merge.**
5. Prévenir David, une fois, à la fin : `pnpm prevenir geste "PR du tri du matin à merger"` (ou `pnpm prevenir question`, sans texte : il est refusé, la question se lit dans le journal). Jamais le contenu dans le message (ntfy est un service extérieur).
6. Dernier message de la session : ce qui est rouge, la classe de chacun, la PR, ce qui attend David. Le merge par `pnpm pr:merger <n>` (depuis une session de David) retire le worktree et la branche.
