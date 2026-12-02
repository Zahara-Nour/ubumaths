"""Génère scripts/series/chapitres/T_SPE-continuite.json depuis la composition validée (journal)."""
import glob, json, os, sys
W = sys.argv[1]
neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/tspe-series-continuite-*/*.json')):
    d = json.load(open(f)); neufs[os.path.basename(f).split('-')[0]] = (d['title'], d['id'])
EX = {  # publiés retenus (prod, 2026-12-02)
 '7ea93a82': ('Dérivable implique continue', '7ea93a82-d1d2-4dd3-8089-5f58cc1fe08f'),
 '10393ff9': ('Continuité lue sur une courbe : saut ou point anguleux', '10393ff9-b797-4557-a841-6e0b4e18c52b'),
 'a94acfec': ('Fonction définie par morceaux : continuité en a', 'a94acfec-cfbf-4fd3-b203-6eaefc078279'),
 'ec4fa70f': ('Prolongement par continuité en un point', 'ec4fa70f-817c-4619-afc7-34c96792b78d'),
 '3603141b': ('Limite de f(uₙ) quand uₙ converge et f est continue', '3603141b-ee2d-4786-9597-575e1a1a4a9d'),
 '667a3618': ("uₙ₊₁ = f(uₙ) : conjecturer la limite sur l'escalier", '667a3618-fa5a-42bb-8541-046cf0e4ff03'),
 '57063ada': ('uₙ₊₁ = f(uₙ) convergente : calculer la limite avec f(ℓ) = ℓ', '57063ada-a70d-442d-a8c0-5081c8402f27'),
 'c10096eb': ('Théorème des valeurs intermédiaires', 'c10096eb-7403-4986-863e-e497ea477f44'),
 'fe7f5218': ('Théorème des valeurs intermédiaires : cas strictement monotone', 'fe7f5218-5a09-4ef4-844b-e0d1202dda83'),
 'bb7dc033': ('Théorème des valeurs intermédiaires sur une équation donnée', 'bb7dc033-259d-4568-8dbe-bb762ea83f99'),
 '2491dd75': ('Théorème des valeurs intermédiaires : nombre de solutions de f(x) = k', '2491dd75-f888-4b86-aff6-e969c375cb5c'),
 'd3ae0f61': ("Encadrer la solution de f(x) = k à l'aide d'un tableau de valeurs", 'd3ae0f61-3377-4d00-896e-291aaaf6ba5d'),
 '641e5a83': ('Méthode de dichotomie en Python', '641e5a83-8e88-41ba-80d1-b8c170686839'),
 'a48f550e': ('Programmer la méthode de dichotomie en Python', 'a48f550e-a30a-40ea-9318-e2bb6966dc1c'),
}
def m(k):
    t, i = EX[k] if k in EX else neufs[k]
    return {'modele': t, 'templateId': i, 'quantity': 1, 'delay': 0}
N_POINT = ('continuité en un point', '27cfa383-c6aa-4119-924f-da51d50bb236')
N_SUITES = ('Suites récurrentes', '7112e074-dccc-47b4-bcbc-0d3c217d24a1')
N_VI = ('valeurs intermédiaires', '5e07bbe6-5657-4873-a2a1-225d3124682b')
N_ENC = ("encadrement d'une solution", '93e24669-703f-4080-a994-7ff79cb0fe42')
N_CONT = ('Continuité', '923c4069-8aaf-4b21-addf-74599b601bdc')
TYPES = {'course': ('Cours', 'flash'), 'methods': ('Méthodes', 'typing'), 'applications': ('Applications', 'typing'),
         'problems': ('Problèmes', 'typing'), 'algorithms': ('Algorithmes', 'typing'), 'review': ('Bilan', 'interactive')}
def serie(groupe, typ, noeud, partie, cles, nom_groupe=True):
    lib, forme = TYPES[typ]
    s = {'title': f'Term Spé · {groupe} · {lib}', 'series_type': typ}
    if noeud: s['notion'], s['notion_node_id'] = noeud
    else: s['notion_node_id'] = None
    s['group_name'] = groupe if nom_groupe else None
    s['part_name'] = partie
    s['form'] = forme
    s['items'] = [m(k) for k in cles]
    return s
P1, P2 = 'Continuité', 'Valeurs intermédiaires'
G1, G2, G3, G4 = 'Continuité en un point', 'Suites et fonctions continues', 'Théorème des valeurs intermédiaires', 'Encadrer une solution'
series = [
 serie(G1, 'course', N_POINT, P1, ['7ea93a82', 'A1', 'A2', 'A3', 'A4', 'A5']),
 serie(G1, 'methods', N_POINT, P1, ['B1', 'B2', 'B3', 'B4', 'B5']),
 serie(G1, 'applications', N_POINT, P1, ['10393ff9', 'a94acfec', 'ec4fa70f', 'C1']),
 serie(G2, 'course', N_SUITES, P1, ['D1', 'D2', 'D3', 'D4']),
 serie(G2, 'applications', N_SUITES, P1, ['3603141b', '667a3618', '57063ada', 'E1']),
 serie(P1, 'review', None, P1, ['A1', 'A4', 'B2', '10393ff9', 'a94acfec', 'C1', 'ec4fa70f', 'D2', '3603141b', '57063ada'], nom_groupe=False),
 serie(G3, 'course', N_VI, P2, ['c10096eb', 'fe7f5218', 'F1', 'F2', 'F3']),
 serie(G3, 'methods', N_VI, P2, ['G1', 'G2', 'G3', 'G4', 'G5']),
 serie(G3, 'applications', N_VI, P2, ['bb7dc033', '2491dd75', 'H1', 'H2']),
 serie(G3, 'problems', N_VI, P2, ['I1', 'I2', 'I3', 'I4']),
 serie(G4, 'applications', N_ENC, P2, ['d3ae0f61', 'J1', 'J2', 'J3']),
 serie(G4, 'algorithms', N_ENC, P2, ['641e5a83', 'a48f550e', 'K1']),
 serie(P2, 'review', N_CONT, P2, ['F1', 'G2', 'G3', 'bb7dc033', '2491dd75', 'H2', 'I1', 'J1', 'd3ae0f61', 'K1'], nom_groupe=False),
]
doc = {'modeleDeChapitre': {'titre': 'Continuité', 'id': '361aad6a-afa7-4ac7-bfa1-23daad057502'},
       'grade': 'T_SPE', 'niveauxAcceptes': [], 'series': series}
out = W + '/scripts/series/chapitres/T_SPE-continuite.json'
json.dump(doc, open(out, 'w'), ensure_ascii=False, indent='\t'); open(out, 'a').write('\n')
print(len(series), 'séries,', sum(len(s['items']) for s in series), 'items ->', out)
