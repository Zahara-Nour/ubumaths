"""Ajoute les erreurs prévues (et leurs specs) aux 3 modèles publiés repris dans les séries du chapitre
« Écrire un produit répété : carrés et cubes » de 5e, qui n'en avaient pas sur leurs cases retenues.
Chantier series-5e-puissances, section « Lot des modèles : phase 0 » du journal ; validée par David le
2026-12-20.

Source : l'instantané de prod `scripts/questions/5e-series-puissances-publies/` (export du 2026-12-20) ;
sortie : `scripts/questions/5e-series-puissances-erreurs/`, lot `puissances-erreurs-5` de
`scripts/update-published-questions.ts`.

Seuls changent : `expectedErrors` des cases retenues, et les `testSpecs` (une spec `incorrect` par
erreur prévue, avec son message). Les tirages sont ceux du modèle publié (variables et conditions lues
dans le fichier) ; chaque erreur est vérifiée sur TOUS les tirages : jamais la bonne réponse, jamais
deux erreurs d'une case sur le même nombre. Une erreur qui tomberait sur l'une ou l'autre est gardée
par un `{{if}}` vers une autre vraie erreur.

Les briques (E, G, resoudre, enumerer) viennent du générateur des modèles neufs.

Usage : python3 docs/wip/questions/series-5e-puissances-erreurs.py
"""
import copy
import importlib.util
import json
import os

_ici = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('gen', os.path.join(_ici, 'series-5e-puissances.py'))
gen = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gen)
E, G = gen.E, gen.G

SOURCE = 'scripts/questions/5e-series-puissances-publies'
SORTIE = 'scripts/questions/5e-series-puissances-erreurs'

# ---------------------------------------------------------------------------------------------
# Messages
# ---------------------------------------------------------------------------------------------

M_10_30 = 'Tu as multiplié 10 par 3 : le cube de 10 est 10 × 10 × 10.'
M_10_100 = 'Tu as calculé le carré : le cube de 10 a trois facteurs égaux à 10, pas deux.'
M_10_10000 = 'Tu as multiplié quatre facteurs égaux à 10 : le cube en a seulement trois.'

M_RC_MOITIE = 'Tu as divisé par 2 : on cherche le nombre qui, multiplié par lui-même, donne {{eval:a^2}}.'
M_RC_DOUBLE = 'Tu as multiplié par 2 : on cherche le nombre qui, multiplié par lui-même, donne {{eval:a^2}}.'
M_RC_REC = 'Tu as recopié le nombre : on cherche le nombre dont le carré est {{eval:a^2}}.'
M_RC_QUART = 'Tu as divisé par 4 : on cherche le nombre qui, multiplié par lui-même, donne {{eval:a^2}}.'

M_9_PROD = 'Sans parenthèses, le carré ne porte que sur {{b}} : calcule d’abord {{b}} au carré, puis multiplie.'
M_9_DOUBLE = 'Tu as multiplié par 2 : le carré de {{b}} est {{b}} × {{b}}.'
M_9_OUBLI = 'Tu as oublié le carré de {{b}}.'
M_9_SIGNE = 'Tu as ajouté {{c}} au lieu de le soustraire.'
M_9_PLUS = 'Tu as additionné {{a}} au lieu de le multiplier par le carré de {{b}}.'
M_9_SOMME_CARRES = 'Tu as additionné les carrés de {{a}} et de {{b}} : il faut multiplier {{a}} par {{b}}, puis élever au carré.'
M_9_PRODUIT = 'Tu as multiplié au lieu d’additionner : calcule les deux puissances, puis ajoute-les.'
M_9_PLUS2 = 'Tu as additionné {{b}} au lieu de le multiplier par le carré de {{c}}.'
M_9_SANS_PAR = 'Le carré porte sur toute la parenthèse : calcule d’abord {{a}} × {{b}}, puis son carré.'
M_9_DOUBLE2 = 'Tu as multiplié par 2 : le carré de {{a}} × {{b}} est ce produit multiplié par lui-même.'
M_9_UN_SEUL = 'Le carré porte sur les deux facteurs de la parenthèse, pas sur {{a}} seulement.'
M_9_OUBLI2 = 'Tu as oublié le carré de la parenthèse.'
M_9_EXPOS = 'Tu as multiplié par les exposants : le carré et le cube sont des produits de facteurs égaux.'
M_9_CARRES = 'Tu as calculé le carré de {{b}} au lieu de son cube.'
M_9_INVERSE = 'Tu as inversé les exposants : c’est {{a}} qui est au carré et {{b}} au cube.'
M_9_TRIPLE = 'Tu as multiplié {{b}} par 3 au lieu de calculer son cube.'
M_9_GAUCHE = 'Tu as additionné d’abord : le carré, puis la multiplication passent avant l’addition.'
M_9_DOUBLE3 = 'Tu as multiplié {{c}} par 2 au lieu de calculer son carré.'
M_9_CARRE_PROD = 'Le carré ne porte que sur {{c}} : calcule {{c}} au carré, puis multiplie par {{b}}.'
M_9_TOUT = 'Le carré ne porte que sur {{c}} : on ne met pas tout le calcul au carré.'

# Cases : (id8, variation, case, erreurs)
CASES = [
    ('7b08589b', 0, 0, [E('30', M_10_30, '10 × 3'), E('100', M_10_100, 'carré'),
                        E('10000', M_10_10000, 'quatre facteurs')]),
    # a de 1 à 12, n = a² : n ÷ 2 = a pour a = 2, n = a pour a = 1, n ÷ 4 = a pour a = 4 → n × 2
    ('5edc1514', 0, 0, [G('a==2', E('a^2/2', M_RC_MOITIE, 'n ÷ 2'), E('2*a^2', M_RC_DOUBLE, 'n × 2')),
                        G('a==1', E('a^2', M_RC_REC, 'n recopié'), E('2*a^2', M_RC_DOUBLE, 'n × 2')),
                        G('a==4', E('a^2/4', M_RC_QUART, 'n ÷ 4'), E('2*a^2', M_RC_DOUBLE, 'n × 2'))]),
    # v0 a × b² − c : a × b × 2 = a × b² pour b = 2 → carré oublié
    ('9d9b2301', 0, 0, [E('(a*b)^2-c', M_9_PROD, '(a × b)² − c'),
                        G('b==2', E('a*b*2-c', M_9_DOUBLE, 'a × b × 2 − c'), E('a*b-c', M_9_OUBLI, 'a × b − c')),
                        # (a × b)² − c = a × b² + c quand a × b² × (a − 1) = 2c → a + b² − c
                        G('a*b*b*(a-1)==2*c', E('a*b^2+c', M_9_SIGNE, 'a × b² + c'),
                          E('a+b^2-c', M_9_PLUS, 'a + b² − c'))]),
    # v1 (a × b)² − c
    ('9d9b2301', 1, 0, [G('a==b', E('a*b^2-c', M_9_SANS_PAR, 'a × b² − c'),
                          E('(a*b)^2+c', M_9_SIGNE, '(a × b)² + c')),
                        G('b==2', E('2*a*b-c', M_9_DOUBLE2, '2 × a × b − c'), E('a*b-c', M_9_OUBLI2, 'a × b − c')),
                        # a = 2 : a² × b = 2 × a × b ; a = b = 2 : a × b − c est déjà pris → a² + b² − c
                        G('a==2', E('a^2*b-c', M_9_UN_SEUL, 'a² × b − c'),
                          G('b==2', E('a*b-c', M_9_OUBLI2, 'a × b − c'),
                            E('a^2+b^2-c', M_9_SOMME_CARRES, 'a² + b² − c')))]),
    # v2 a² + b³
    # a = b : a³ + b² est juste ; 2a + 3b = a² + b² pour a = 2, b = 3 → a² × b³
    ('9d9b2301', 2, 0, [G('2*a+3*b==a*a+b*b', E('2*a+3*b', M_9_EXPOS, '2a + 3b'),
                          E('a^2*b^3', M_9_PRODUIT, 'a² × b³')),
                        E('a^2+b^2', M_9_CARRES, 'a² + b²'),
                        G('a==b', E('a^3+b^2', M_9_INVERSE, 'a³ + b²'), E('a^2*b^3', M_9_PRODUIT, 'a² × b³'))]),
    # v3 a + b × c²
    ('9d9b2301', 3, 0, [E('(a+b)*c^2', M_9_GAUCHE, '(a + b) × c²'),
                        # c = 2 : a + b × 2c est juste → a + (bc)², sauf s'il égale (a + b) × c² → a + b + c²
                        G('c==2', E('a+b*2*c', M_9_DOUBLE3, 'a + b × 2c'),
                          G('a+(b*c)^2==(a+b)*c^2', E('a+(b*c)^2', M_9_CARRE_PROD, 'a + (bc)²'),
                            E('a+b+c^2', M_9_PLUS2, 'a + b + c²'))),
                        E('(a+b*c)^2', M_9_TOUT, '(a + b × c)²')]),
]


def tirages(variation):
    doms = [(v['name'], v['expression']) for v in variation.get('variables', [])]
    return list(gen.enumerer(doms, variation.get('conditions', []))), doms


def juste(blank, env):
    return gen.nombre(blank['expectedAnswer'], env)


def verifier(m, vi, bi, erreurs):
    v = m['variations'][vi]
    tirs, _ = tirages(v)
    if not tirs:
        tirs = [{}]
    pb = 0
    for env in tirs:
        j = juste(v['blanks'][bi], env)
        errs = [gen.nombre(gen._ecrire_erreur(e)['answer'], env) for e in erreurs]
        if j in errs or len(set(errs)) != len(errs):
            print('COLLISION', m['id'][:8], vi, {k: str(x) for k, x in env.items() if not isinstance(x, str)}, j,
                  [str(e) for e in errs])
            pb += 1
    assert not pb, 'collisions'
    return len(tirs)


def specs(m, vi, bi, erreurs):
    """Une spec par erreur prévue, sur un tirage où sa branche principale vaut (sinon un autre)."""
    v = m['variations'][vi]
    tirs, doms = tirages(v)
    tirs = tirs or [{}]
    tirees = {nom for nom, expr in doms if '..' in expr}
    out = []
    for e in erreurs:
        w = gen._ecrire_erreur(e)
        # tirages : un tirage hors garde (le premier du tiers), et un sous chaque garde
        choisis = [tirs[len(tirs) // 3]]
        if 'cond' in e:
            sous = [t for t in tirs if gen._valeur(gen.resoudre(e['cond'], t), t)]
            if sous:
                choisis.append(sous[0])
        for env in choisis:
            message = gen.resoudre(w['message'], env)
            rep = gen.fmt(gen.nombre(w['answer'], env))
            out.append({'description': 'Erreur prévue (%s) : %s' % (w['label'], rep),
                        'variationIndex': vi,
                        'variables': {k: gen._texte_nombre(x).replace(',', '.') for k, x in env.items() if k in tirees},
                        'answers': [rep],
                        'expected': {'status': 'incorrect', 'expectedErrorMessage': message}})
    return out


def main():
    os.makedirs(SORTIE, exist_ok=True)
    modeles = {}
    n = 0
    for id8, vi, bi, erreurs in CASES:
        if id8 not in modeles:
            with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
                modeles[id8] = copy.deepcopy(json.load(f))
        m = modeles[id8]
        n += verifier(m, vi, bi, erreurs)
        blank = m['variations'][vi]['blanks'][bi]
        assert 'expectedErrors' not in blank, (id8, vi, bi)
        blank['expectedErrors'] = [gen._ecrire_erreur(e) for e in erreurs]
        m.setdefault('testSpecs', []).extend(specs(m, vi, bi, erreurs))
    print('tirages vérifiés :', n)
    for id8, m in modeles.items():
        with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
            json.dump(m, f, ensure_ascii=False, indent='\t')
            f.write('\n')
    print(len(modeles), 'modèles écrits dans', SORTIE)


main()
