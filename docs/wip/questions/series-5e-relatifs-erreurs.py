"""Ajoute les erreurs prévues (et leurs specs) aux 8 modèles publiés repris dans les séries du chapitre
« Aller sous zéro : les nombres relatifs » de 5e, qui n'en avaient pas. Chantier series-5e-relatifs,
section « Erreurs prévues des modèles publiés : phase 0 » du journal ; validée par David le 2026-12-18.

Source : l'instantané de prod `scripts/questions/5e-series-relatifs-publies/` (export du 2026-12-18) ;
sortie : `scripts/questions/5e-series-relatifs-erreurs/`, lot `relatifs-erreurs-5` de
`scripts/update-published-questions.ts`.

Seuls changent : `expectedErrors` des cases qui n'en avaient pas et les `testSpecs` (une spec `incorrect`
par erreur prévue, avec son message). Ni énoncés, ni variables, ni conditions, ni réponses, ni corrections,
ni specs existantes.

Une erreur est (réponse écrite, message, étiquette, valeur en Python, réponse tapée en Python). Une erreur
qui peut égaler la bonne réponse sur un tirage est gardée par `{{if}}` : elle reprend alors la valeur et le
message d'une autre erreur de la case (« doublon inerte »). `verifier()` parcourt TOUS les tirages de
chaque variation : aucune erreur effective n'égale la bonne réponse ; deux erreurs de même valeur ont le
même message.

Usage : python3 docs/wip/questions/series-5e-relatifs-erreurs.py
"""
import copy
import json
import os
from fractions import Fraction as Fr
from itertools import product

SOURCE = 'scripts/questions/5e-series-relatifs-publies'
SORTIE = 'scripts/questions/5e-series-relatifs-erreurs'


def R(a, b):
    return range(a, b + 1)


def pm(a, b):
    return [s * k for k in R(a, b) for s in (1, -1)]


def tape(x):
    """Ce que l'élève tape pour la valeur x : entier, décimal à virgule `{,}` ou fraction."""
    x = Fr(x)
    if x.denominator == 1:
        return str(x.numerator)
    d = x.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    if d != 1:
        s = '-' if x < 0 else ''
        return s + '\\frac{%d}{%d}' % (abs(x.numerator), x.denominator)
    n = 0
    while (x * 10 ** n).denominator != 1:
        n += 1
    texte = f'{float(abs(x)):.{n}f}'.replace('.', '{,}')
    return ('-' if x < 0 else '') + texte


def E(rep, msg, label, val):
    return {'rep': rep, 'msg': msg, 'label': label, 'val': val}


# ---------------------------------------------------------------------------------------------
# Messages
# ---------------------------------------------------------------------------------------------

M_OPP_RECOPIE = 'Tu as recopié le nombre : son opposé a la même distance à zéro, mais le signe contraire.'
M_OPP_ZERO = 'L\'opposé n\'est pas zéro : c\'est le nombre de même distance à zéro, de l\'autre côté de zéro.'
M_OPP_INVERSE = ('Tu as pris l\'inverse du nombre (un divisé par le nombre) : l\'opposé ne change que le'
                 ' signe.')
M_SIGNE_DROITE = ('Attention au signe : à gauche de zéro, les abscisses sont négatives ; à droite, elles sont'
                  ' positives.')
M_TRAIT_PLUS = 'Tu as compté un trait de trop : compte les intervalles depuis zéro, pas les traits.'
M_TRAIT_MOINS = 'Tu as compté un intervalle de moins : compte tous les intervalles entre zéro et le point.'
M_GRAD_UNITE = ('Tu as compté les graduations comme des unités : regarde d\'abord ce que vaut une graduation'
                ' entre zéro et un.')
M_GRAD_DIXIEME = ('Une graduation ne vaut pas un dixième ici : regarde en combien de parts l\'unité est'
                  ' partagée.')
M_TIERS_RENVERSE = ('Tu as renversé la fraction : le dénominateur est le nombre de parts de l\'unité, le'
                    ' numérateur le nombre de parts comptées.')
M_DIST_SIGNE = 'Une distance à zéro n\'est jamais négative : c\'est le nombre sans son signe.'
M_DIST_ZERO = 'La distance à zéro n\'est pas zéro : c\'est le nombre d\'unités entre ce nombre et zéro.'
M_SOUS_RENVERSE = ('Tu as renversé la soustraction : le nombre négatif est ce qu\'on obtient en retirant le'
                   ' nombre à zéro.')
M_CENTIEME = 'Une graduation vaut un dixième, pas un centième : l\'unité est partagée en dix.'
M_DIX_DROITE = ('Tu as compté les dixièmes vers la droite : à gauche de zéro, on s\'éloigne de zéro en allant'
                ' vers la gauche.')
M_DIX_DEPUIS = ('Tu as compté les dixièmes depuis l\'entier de gauche : compte-les depuis l\'entier le plus'
                ' proche de zéro, vers la gauche.')
M_SIGNE_SITUATION = 'Attention au signe : au-dessous (ou avant) le repère zéro, le nombre est négatif.'
M_SIGNE_ALTITUDE = ('Attention au signe : sous le niveau de la mer, l\'altitude est négative ; au-dessus,'
                    ' elle est positive.')
M_RDC = ('Le rez-de-chaussée est l\'étage zéro : le premier étage au-dessous est donc l\'étage moins un.')
M_COORD_INV = ('Tu as inversé : on écrit d\'abord l\'abscisse (axe horizontal), puis l\'ordonnée (axe'
               ' vertical).')
M_COORD_SIGNE_X = ('Attention au signe : à gauche de l\'origine, l\'abscisse est négative ; à droite, elle'
                   ' est positive.')
M_COORD_SIGNE_Y = ('Attention au signe : au-dessous de l\'origine, l\'ordonnée est négative ; au-dessus,'
                   ' elle est positive.')
M_ZERO_MOINS = ('Tu as enlevé le plus petit nombre du plus grand : ici on retire le nombre à zéro, le'
                ' résultat est négatif.')
M_ZERO_RIEN = ('Le résultat n\'est pas zéro : retirer un nombre à zéro donne un nombre négatif.')

# ---------------------------------------------------------------------------------------------
# Cases : (id8, variation, n° de case) → tirages, bonne réponse (Python), erreurs
# Une erreur gardée a `garde` (condition en Python et en syntaxe {{if}}) et `repli` (indice d'une erreur).
# ---------------------------------------------------------------------------------------------

CASES = []


def case(id8, vi, bi, tirages, juste, erreurs):
    CASES.append(dict(id8=id8, vi=vi, bi=bi, tirages=tirages, juste=juste, erreurs=erreurs))


def G(err, cond_py, cond_tpl, repli):
    err = dict(err)
    err['garde'] = (cond_py, cond_tpl)
    err['repli'] = repli
    return err


T_a20 = [dict(a=a) for a in R(1, 20)]
case('0f182533', 0, 0, T_a20, lambda t: -t['a'], [
    E('{{a}}', M_OPP_RECOPIE, 'nombre recopié', lambda t: t['a']),
    E('0', M_OPP_ZERO, 'zéro', lambda t: 0),
    G(E('\\frac{1}{ {{a}} }', M_OPP_INVERSE, 'inverse', lambda t: Fr(1, t['a'])),
      lambda t: t['a'] != 1, 'a!=1', 0)])
case('0f182533', 1, 0, T_a20, lambda t: t['a'], [
    E('-{{a}}', M_OPP_RECOPIE, 'nombre recopié', lambda t: -t['a']),
    E('0', M_OPP_ZERO, 'zéro', lambda t: 0),
    G(E('-\\frac{1}{ {{a}} }', M_OPP_INVERSE, 'inverse', lambda t: -Fr(1, t['a'])),
      lambda t: t['a'] != 1, 'a!=1', 0)])

case('2f1302fe', 0, 0, [dict(k=k) for k in pm(2, 5)], lambda t: t['k'], [
    E('{{eval:-k}}', M_SIGNE_DROITE, 'signe', lambda t: -t['k']),
    E('{{eval:k+k/abs(k)}}', M_TRAIT_PLUS, 'un trait de trop', lambda t: t['k'] + (1 if t['k'] > 0 else -1)),
    E('{{eval:k-k/abs(k)}}', M_TRAIT_MOINS, 'un intervalle de moins',
      lambda t: t['k'] - (1 if t['k'] > 0 else -1))])
case('2f1302fe', 1, 0, [dict(k=k) for k in pm(1, 7) if k % 2], lambda t: Fr(t['k'], 2), [
    E('{{eval:-k/2;d}}', M_SIGNE_DROITE, 'signe', lambda t: -Fr(t['k'], 2)),
    E('{{k}}', M_GRAD_UNITE, 'graduations comptées comme des unités', lambda t: t['k']),
    E('{{eval:k/10;d}}', M_GRAD_DIXIEME, 'graduation prise pour un dixième', lambda t: Fr(t['k'], 10))])
case('2f1302fe', 2, 0, [dict(k=k) for k in pm(1, 11) if k % 2], lambda t: Fr(t['k'], 4), [
    E('{{eval:-k/4;d}}', M_SIGNE_DROITE, 'signe', lambda t: -Fr(t['k'], 4)),
    E('{{k}}', M_GRAD_UNITE, 'graduations comptées comme des unités', lambda t: t['k']),
    E('{{eval:k/10;d}}', M_GRAD_DIXIEME, 'graduation prise pour un dixième', lambda t: Fr(t['k'], 10))])
case('2f1302fe', 3, 0, [dict(a=a, s=s) for a in R(1, 8) for s in (1, -1) if a % 3],
     lambda t: Fr(t['s'] * t['a'], 3), [
    E('{{if:s<0||-}}\\frac{ {{a}} }{3}', M_SIGNE_DROITE, 'signe', lambda t: -Fr(t['s'] * t['a'], 3)),
    E('{{eval:s*a}}', M_GRAD_UNITE, 'graduations comptées comme des unités', lambda t: t['s'] * t['a']),
    E('{{if:s<0|-}}\\frac{3}{ {{a}} }', M_TIERS_RENVERSE, 'fraction renversée',
      lambda t: Fr(3 * t['s'], t['a']))])

case('3b9d3ec2', 0, 0, T_a50 := [dict(a=a) for a in R(1, 50)], lambda t: t['a'], [
    E('-{{a}}', M_DIST_SIGNE, 'signe gardé', lambda t: -t['a']),
    E('0', M_DIST_ZERO, 'zéro', lambda t: 0)])
case('3b9d3ec2', 1, 0, T_a50, lambda t: t['a'], [
    E('-{{a}}', M_DIST_SIGNE, 'signe ajouté', lambda t: -t['a']),
    E('0', M_DIST_ZERO, 'zéro', lambda t: 0)])
case('3b9d3ec2', 2, 0, [dict(X=X) for X in R(11, 99) if X % 10], lambda t: Fr(t['X'], 10), [
    E('-{{x}}', M_DIST_SIGNE, 'signe gardé', lambda t: -Fr(t['X'], 10)),
    E('0', M_DIST_ZERO, 'zéro', lambda t: 0)])

case('756bdbb7', 0, 0, [dict(a=a) for a in R(2, 20)], lambda t: -t['a'], [
    E('{{a}}-0', M_SOUS_RENVERSE, 'soustraction renversée', lambda t: t['a'])])

case('a5418354', 0, 0, [dict(k=k) for k in pm(1, 14) if k * k != 100], lambda t: Fr(t['k'], 10), [
    E('{{eval:-k/10;d}}', M_SIGNE_DROITE, 'signe', lambda t: -Fr(t['k'], 10)),
    E('{{k}}', M_GRAD_UNITE, 'graduations comptées comme des unités', lambda t: t['k']),
    E('{{eval:k/100;d}}', M_CENTIEME, 'centièmes', lambda t: Fr(t['k'], 100))])
case('a5418354', 1, 0, [dict(n=n, k=k) for n in R(2, 5) for k in R(1, 9)],
     lambda t: -Fr(10 * t['n'] + t['k'], 10), [
    E('{{eval:(k-10*n)/10;d}}', M_DIX_DROITE, 'dixièmes vers la droite', lambda t: Fr(t['k'] - 10 * t['n'], 10)),
    G(E('{{eval:(k-10*n-10)/10;d}}', M_DIX_DEPUIS, 'dixièmes depuis l\'entier de gauche',
        lambda t: Fr(t['k'] - 10 * t['n'] - 10, 10)), lambda t: t['k'] != 5, 'k!=5', 2),
    E('{{eval:(10*n+k)/10;d}}', M_SIGNE_DROITE, 'signe', lambda t: Fr(10 * t['n'] + t['k'], 10))])

case('c52836ad', 0, 0, T_a20, lambda t: -t['a'], [
    E('{{a}}', M_SIGNE_SITUATION, 'signe oublié', lambda t: t['a'])])
case('c52836ad', 1, 0, [dict(s=s, a=a) for s in (0, 1) for a in R(2, 900) if s == 1 or a <= 60],
     lambda t: (2 * t['s'] - 1) * t['a'], [
    E('{{eval:-alt}}', M_SIGNE_ALTITUDE, 'signe inversé', lambda t: -(2 * t['s'] - 1) * t['a'])])
case('c52836ad', 2, 0, [dict(a=a) for a in R(20, 800)], lambda t: -t['a'], [
    E('{{a}}', M_SIGNE_SITUATION, 'signe oublié', lambda t: t['a'])])
case('c52836ad', 3, 0, [dict(a=a) for a in R(1, 3)], lambda t: -t['a'], [
    E('{{a}}', M_SIGNE_SITUATION, 'signe oublié', lambda t: t['a']),
    E('{{eval:-a-1}}', M_RDC, 'rez-de-chaussée compté comme un niveau', lambda t: -t['a'] - 1)])

T_x = [dict(x=x) for x in pm(1, 4)]
T_y = [dict(y=y) for y in pm(1, 4)]
case('d4f38d30', 1, 0, T_x, lambda t: t['x'], [
    E('0', M_COORD_INV, 'coordonnées inversées', lambda t: 0),
    E('{{eval:-(x)}}', M_COORD_SIGNE_X, 'signe de l\'abscisse', lambda t: -t['x'])])
case('d4f38d30', 1, 1, T_x, lambda t: 0, [
    E('{{x}}', M_COORD_INV, 'coordonnées inversées', lambda t: t['x'])])
case('d4f38d30', 2, 0, T_y, lambda t: 0, [
    E('{{y}}', M_COORD_INV, 'coordonnées inversées', lambda t: t['y'])])
case('d4f38d30', 2, 1, T_y, lambda t: t['y'], [
    E('0', M_COORD_INV, 'coordonnées inversées', lambda t: 0),
    E('{{eval:-(y)}}', M_COORD_SIGNE_Y, 'signe de l\'ordonnée', lambda t: -t['y'])])

case('f7f22023', 0, 0, [dict(a=a) for a in R(2, 20)], lambda t: -t['a'], [
    E('{{a}}', M_ZERO_MOINS, 'plus petit retiré du plus grand', lambda t: t['a']),
    E('0', M_ZERO_RIEN, 'zéro', lambda t: 0)])


# ---------------------------------------------------------------------------------------------
# Vérification et écriture
# ---------------------------------------------------------------------------------------------

def effectif(cs, i, t):
    """L'erreur i effective sous le tirage t (après sa garde) : (valeur, message)."""
    e = cs['erreurs'][i]
    if 'garde' in e and not e['garde'][0](t):
        return effectif(cs, e['repli'], t)
    return Fr(e['val'](t)), e['msg']


def verifier():
    n = 0
    for cs in CASES:
        assert cs['tirages'], cs['id8']
        for t in cs['tirages']:
            juste = Fr(cs['juste'](t))
            vus = {}
            for i in range(len(cs['erreurs'])):
                v, m = effectif(cs, i, t)
                assert v != juste, (cs['id8'], cs['vi'], t, i, v)
                assert vus.get(v, m) == m, (cs['id8'], cs['vi'], t, i, v)
                vus[v] = m
            n += 1
    print('tirages vérifiés :', n)


def gabarit(cs, i, champ):
    e = cs['erreurs'][i]
    texte = e['rep'] if champ == 'rep' else e['msg']
    if 'garde' in e:
        return '{{if:' + e['garde'][1] + '|' + texte + '|' + gabarit(cs, e['repli'], champ) + '}}'
    return texte


def tirage_de_spec(cs, i):
    """Un tirage où l'erreur i n'est pas repliée (le premier)."""
    e = cs['erreurs'][i]
    for t in cs['tirages']:
        if 'garde' not in e or e['garde'][0](t):
            return t
    raise AssertionError((cs['id8'], cs['vi'], i))


def main():
    verifier()
    os.makedirs(SORTIE, exist_ok=True)
    par_modele = {}
    for cs in CASES:
        par_modele.setdefault(cs['id8'], []).append(cs)
    for id8, css in par_modele.items():
        with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
            m = copy.deepcopy(json.load(f))
        nerr = nspecs = 0
        for cs in css:
            v = m['variations'][cs['vi']]
            blank = v['blanks'][cs['bi']]
            assert 'expectedErrors' not in blank, (id8, cs['vi'], cs['bi'])
            blank['expectedErrors'] = [
                {'answer': gabarit(cs, i, 'rep'), 'message': gabarit(cs, i, 'msg'),
                 'label': cs['erreurs'][i]['label']} for i in range(len(cs['erreurs']))]
            nerr += len(cs['erreurs'])
            nb = len(v['blanks'])
            for i, e in enumerate(cs['erreurs']):
                t = tirage_de_spec(cs, i)
                # réponses des autres cases : justes (case unique sauf d4f38d30)
                autres = [cs2 for cs2 in CASES if cs2['id8'] == id8 and cs2['vi'] == cs['vi']]
                reponses = []
                for b in range(nb):
                    if b == cs['bi']:
                        reponses.append(tape(e['val'](t)))
                    else:
                        cs2 = next(c for c in autres if c['bi'] == b)
                        reponses.append(tape(cs2['juste'](t)))
                m.setdefault('testSpecs', []).append({
                    'description': 'Erreur prévue (%s) : %s' % (e['label'], reponses[cs['bi']]),
                    'variationIndex': cs['vi'],
                    'variables': {k: str(x) for k, x in t.items()},
                    'answers': reponses,
                    'expected': {'status': 'incorrect', 'expectedErrorMessage': e['msg']}})
                nspecs += 1
        with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
            json.dump(m, f, ensure_ascii=False, indent='\t')
            f.write('\n')
        print(id8, nerr, 'erreurs,', nspecs, 'specs')
    print(len(par_modele), 'modèles écrits dans', SORTIE)


main()
