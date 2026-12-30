"""Écrit scripts/objectifs/chapitres/2-vecteurs.json depuis la liste et les paquets validés du journal.
Lancer depuis la racine du worktree, une fois les `id` écrits par create-questions (sinon : essai, rien n'est écrit)."""
import glob, json, re, sys

J = open('docs/archive/wip/objectifs-2de-vecteurs-progress.md').read()
liste = J[J.index('## Étape 1'):J.index('### Points du programme')]
paquets = J[J.index('## Étape 2'):]
# Modèles déjà en prod, tous publiés (relevé du 2026-12-30)
PROD = json.load(open('docs/wip/questions/objectifs-2de-vecteurs/modeles-prod.json'))
neufs, manque = {}, []
for f in glob.glob('scripts/questions/2de-objectifs-vecteurs-*/O*.json'):
    d = json.load(open(f)); k = re.match(r'(O\d+[a-z])-', f.split('/')[-1]).group(1)
    assert k not in neufs, k
    if not d.get('id'): manque.append(k)
    neufs[k] = {'templateId': d.get('id', k), 'modele': d['title']}
assert len(neufs) == 67, len(neufs)
SEUL_ENTRAINER = {'O3c', 'O8e', 'O10d'}

objectifs, groupe = [], None
for l in liste.splitlines():
    if m := re.match(r'\*\*(.+)\*\*$', l): groupe = m[1]
    if m := re.match(r'(\d+)\. (.+)$', l): objectifs.append((int(m[1]), m[2], groupe))
assert [n for n, *_ in objectifs] == list(range(1, 31))

def refs(texte):
    # « O3a à O3c » : la suite des lettres
    texte = re.sub(r'O(\d+)([a-z]) à O\1([a-z])', lambda m: ', '.join(f'O{m[1]}{chr(c)}' for c in range(ord(m[2]), ord(m[3]) + 1)), texte)
    return re.findall(r'`([0-9a-f]{8})`|\b(O\d+[a-z])\b', texte)

sortie, utilises = [], set()
blocs = {int(m[1]): m[2] for m in re.finditer(r'^(\d+)\. .+\n((?: +.*\n)+)', paquets, re.M)}
for n, contenu, groupe in objectifs:
    ent = re.search(r"M'entraîner : (.*?)(?=\n +- Me tester)", blocs[n], re.S)[1]
    tes = blocs[n][blocs[n].index('- Me tester'):]
    e = [a or b for a, b in refs(ent)]
    # Les modèles d'essai de l'objectif sont dans les deux paquets, sauf les pas à pas
    t = list(dict.fromkeys(a or b for a, b in refs(tes)))
    t = [x for x in t if x not in SEUL_ENTRAINER]
    siens = sorted(k for k in neufs if re.fullmatch(rf'O{n}[a-z]', k))
    assert [x for x in e if x.startswith('O')] == siens, (n, e, siens)
    assert [x for x in t if x.startswith('O')] == [k for k in siens if k not in SEUL_ENTRAINER], (n, t)
    fiche = lambda x: neufs[x] if x.startswith('O') else {'templateId': PROD[x]['id'], 'modele': PROD[x]['title']}
    utilises |= set(e) | set(t)
    sortie.append({'content': contenu, 'group_name': groupe, 'entrainer': [fiche(x) for x in e], 'tester': [fiche(x) for x in t]})
    print(n, contenu, '\n   E', ' '.join(e), '\n   T', ' '.join(t))
print('neufs inutilisés :', set(neufs) - utilises, '| de prod inutilisés :', set(PROD) - utilises)

# Séries candidates au retrait : leurs modèles sont-ils tous dans un objectif ?
S = json.load(open('scripts/series/chapitres/2-vecteurs.json'))['series']
ids = {m['templateId'] for o in sortie for m in o['entrainer'] + o['tester']}
rempl = []
for s in S:
    if not re.search(r'· (Applications|Problèmes)$', s['title']) or 'Pour aller plus loin' in s['title']: continue
    dans = set(re.findall(r'"templateId": "([0-9a-f-]{36})"', json.dumps(s)))
    print('série', s['title'], ':', len(dans), 'modèles, hors objectifs :', sorted(x[:8] for x in dans - ids))
    rempl.append({'id': s['id'], 'titre': s['title']})
if manque: sys.exit(f'{len(manque)} modèles sans id : rien écrit')
json.dump({'modeleDeChapitre': {'titre': 'Décrire un déplacement : les vecteurs', 'id': '9eb23326-de05-4de3-9adf-12c17027565a'},
  'section': 'Les exercices', 'seriesRemplacees': rempl, 'objectifs': sortie},
  open('scripts/objectifs/chapitres/2-vecteurs.json', 'w'), ensure_ascii=False, indent='\t')
