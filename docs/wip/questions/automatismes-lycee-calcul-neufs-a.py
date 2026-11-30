"""Écrit N1 (4 variations de plus), N2, N3 et H1 du chantier automatismes-lycee-calcul dans
scripts/questions/automatismes-lycee-calcul-neufs/ (N4 à N6, H2, H3 : un autre script).

Fiches validées par David le 2026-11-30 (docs/wip/automatismes-lycee-calcul-fiches.md). Tous en
Seconde (grades ["2"]), niveau 1 pour l'instant (relevé en prod par David). Ni theme, ni domain, ni
subdomain, ni id (sauf N1 = brouillon 23751c95, dont l'id est gardé).

Règles suivies (couvrir-un-niveau.md § 5) : trois erreurs prévues par case d'écriture ordinaire,
chacune avec sa spec `incorrect` qui nomme son message (écrit sans mathématiques, sous sa forme
réécrite) ; un coup de pouce par variation, qui ne donne jamais la réponse ; une case choix n'a pas
d'erreurs prévues (les mauvais choix sont les erreurs, specs `incorrect` simples).

Décisions et pièges :
- N1 : relit 23751c95.json, tronque à 4 variations / 20 specs puis ajoute : relancer ne double rien.
  Les 4 premières variations ne sont pas touchées. Décimaux par `{{eval:…;d}}` (virgule française).
  v6 : fraction irréductible exigée par la forme par défaut (275/100 = `bad_form`, spec écrite).
  v7 : deux sous-cas (s = 1 : a + b/10 + c/1000 ; s = 2 : n − p/4), tirés par `s`.
- N2 : les tirages évitent les cas ambigus. v2 : produit des mantisses normalisé entre 1,1 et 2,9
  (A·B entre 110 et 290, ou entre 1 100 et 2 900), donc la puissance de 10 la plus proche ne se
  discute pas. v4 : rapport des mantisses entre 0,4 et 3. v1 : les quatre valeurs sont la juste,
  ×10, ÷10 et ×100 (« p % lu comme p/10 % » donne ÷10 : même valeur, une seule entrée).
- N3 v1 : A·B jamais terminé par un zéro (l'affichage sans virgule garde tous ses chiffres).
  v2 : trois cases choix dans une variation (un `{{if}}` autour d'un bloc choix est refusé).
  v3 : quatre énoncés, un seul faux selon `s` ; le choix quatre est toujours juste.
- H1 : v1 k multiple de 3 et impair (les erreurs k/3, k − 3, k − 1 restent des entiers). v2 : choix
  à quatre entrées (pas de Oui / Non à 50 %). v3 : b·c ≠ 4 (sinon b·c − 1 = bonne réponse).

Usage : python3 docs/wip/questions/automatismes-lycee-calcul-neufs-a.py scripts/questions/automatismes-lycee-calcul-neufs
"""
import json
import os
import re
import sys
from fractions import Fraction as F

DOSSIER = sys.argv[1]

P0 = '\\textcolor{{{color:primary.0}}}'
P1 = '\\textcolor{{{color:primary.1}}}'


# =============================================================================================
# Outils
# =============================================================================================

def spec(desc, vi, variables_, status, answers, message=None, violations=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = message
    if violations is not None:
        expected['constraintViolations'] = violations
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables_.items()},
            'expected': expected, 'answers': answers}


def modele(title, description, delay, variations, specs):
    return {'title': title, 'description': description, 'grades': ['2'], 'level': 1,
            'delay': delay, 'status': 'draft', 'variations': variations, 'testSpecs': specs}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None, extra=None):
    c = {'expectedAnswer': attendue}
    if extra:
        c.update(extra)
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def variation(statement, variables, blanks, steps, hint, conditions=None):
    return {'statement': statement, 'variables': variables, 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def si(condition, alors, sinon):
    return '{{if:' + condition + '|' + alors + '|' + sinon + '}}'


def couleur(contenu, c=P0):
    return c + '{' + contenu + '}'


def dec(x):
    """Décimal LaTeX à virgule française (entiers de 4 chiffres et plus : espaces fines)."""
    x = F(x)
    neg = x < 0
    x = abs(x)
    k = 0
    while (x * 10 ** k).denominator != 1:
        k += 1
    n = int(x * 10 ** k)
    s = str(n)
    if k > 0:
        s = s.rjust(k + 1, '0')
        s = s[:-k] + '{,}' + s[-k:]
    elif len(s) >= 4:
        s = re.sub(r'(?<=\d)(?=(\d{3})+$)', '\\\\,', s)
    return ('-' if neg else '') + s


def frac(x):
    x = F(x)
    if x.denominator == 1:
        return str(x.numerator)
    return '\\frac{%d}{%d}' % (x.numerator, x.denominator)


def specs_erreurs(vi, v, erreurs, desc):
    """Une spec `incorrect` par erreur prévue : (réponse LaTeX, message résolu, nom)."""
    return [spec(desc + ' : ' + nom, vi, v, 'incorrect', [rep], msg) for rep, msg, nom in erreurs]


def ecrire(nom, m):
    os.makedirs(DOSSIER, exist_ok=True)
    chemin = os.path.join(DOSSIER, nom + '.json')
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
    print(f'{nom} : {len(m["variations"])} variations, {len(m["testSpecs"])} specs')


def bloc_choix(*items, plusieurs=False):
    lignes = ['```choix']
    if plusieurs:
        lignes.append('plusieurs: oui')
    lignes += ['- ' + i for i in items]
    lignes.append('```')
    return '\n'.join(lignes)


# =============================================================================================
# N1 — 23751c95 « Écrire une proportion sous une autre forme » : 4 variations de plus
# =============================================================================================

def n1():
    court = '23751c95'
    chemin = os.path.join(DOSSIER, court + '.json')
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    for cle in ('theme', 'domain', 'subdomain'):
        m.pop(cle, None)
    nv, ns = 4, 20
    m['variations'] = m['variations'][:nv]
    m['testSpecs'] = m['testSpecs'][:ns]
    vs, specs = [], []

    # ---- v4 : proportion de moins de 1 % -> pourcentage
    msgs = {
        'trop': "Tu as décalé la virgule d'un rang de trop : pour passer en pourcentage, on multiplie "
                "par cent, donc la virgule avance de deux rangs.",
        'un': "Tu as décalé la virgule d'un seul rang : pour passer en pourcentage, on multiplie par "
              "cent, donc la virgule avance de deux rangs.",
        'copie': "Tu as recopié le nombre : pour passer en pourcentage, il faut le multiplier par cent.",
    }
    vs.append(variation(
        'Écris la proportion $ {{eval:m/10000;d}} $ sous forme de pourcentage.\n\n'
        '$ {{eval:m/10000;d}}=?\\,\\% $',
        [var('m', '1..95')],
        [case('{{eval:m/100;d}}', [
            erreur('{{eval:m/10;d}}', msgs['trop'], 'Virgule décalée de trois rangs'),
            erreur('{{eval:m/1000;d}}', msgs['un'], 'Virgule décalée d\'un seul rang'),
            erreur('{{eval:m/10000;d}}', msgs['copie'], 'Nombre recopié'),
        ])],
        ['Un pourcentage est une proportion écrite sur $100$ : le nombre de pour cent est la proportion '
         'multipliée par $100$.',
         '$$ {{eval:m/10000;d}}=\\dfrac{ {{eval:m/100;d}} }{100}=' + couleur('{{eval:m/100;d}}\\,\\%') + ' $$'],
        'Passer à un pourcentage, c\'est multiplier par $100$ : la virgule avance de deux rangs.'))
    v = {'m': 35}
    specs += [
        spec('0,0035 → 0,35 %', 0, v, 'correct', ['0{,}35']),
        *specs_erreurs(0, v, [('3{,}5', msgs['trop'], 'virgule décalée de trois rangs'),
                              ('0{,}035', msgs['un'], 'virgule décalée d\'un rang'),
                              ('0{,}0035', msgs['copie'], 'nombre recopié')], 'Erreur : 0,0035'),
        spec('0,0007 → 0,07 %', 0, {'m': 7}, 'correct', ['0{,}07']),
    ]

    # ---- v5 : pourcentage de moins de 1 % -> décimal
    msgs = {
        'un': "Tu n'as décalé la virgule que d'un rang vers la gauche : « pour cent » veut dire divisé "
              "par cent, donc deux rangs.",
        'copie': "Tu as recopié le nombre du pourcentage sans le diviser par cent.",
        'trois': "Tu as décalé la virgule de trois rangs : diviser par cent, c'est deux rangs seulement.",
    }
    vs.append(variation(
        'Écris la proportion $ {{eval:m/100;d}}\\,\\% $ sous forme décimale.\n\n'
        '$ {{eval:m/100;d}}\\,\\%=? $',
        [var('m', '1..95')],
        [case('{{eval:m/10000;d}}', [
            erreur('{{eval:m/1000;d}}', msgs['un'], 'Virgule décalée d\'un rang seulement'),
            erreur('{{eval:m/100;d}}', msgs['copie'], 'Nombre recopié'),
            erreur('{{eval:m/100000;d}}', msgs['trois'], 'Virgule décalée de trois rangs'),
        ])],
        ['$p\\,\\%$ signifie $\\dfrac{p}{100}$ : on divise par $100$.',
         '$$ {{eval:m/100;d}}\\,\\%=\\dfrac{ {{eval:m/100;d}} }{100}=' + couleur('{{eval:m/10000;d}}') + ' $$'],
        '« Pour cent » veut dire divisé par $100$ : la virgule recule de deux rangs.'))
    v = {'m': 40}
    specs += [
        spec('0,4 % → 0,004', 1, v, 'correct', ['0{,}004']),
        *specs_erreurs(1, v, [('0{,}04', msgs['un'], 'virgule d\'un rang seulement'),
                              ('0{,}4', msgs['copie'], 'nombre recopié'),
                              ('0{,}0004', msgs['trois'], 'virgule décalée de trois rangs')],
                       'Erreur : 0,4 %'),
        spec('0,05 % → 0,0005', 1, {'m': 5}, 'correct', ['0{,}0005']),
        spec('0,4 % → 2/500 : pas l\'écriture décimale demandée (forme)', 1, v, 'bad_form',
             ['\\frac{1}{250}'], violations=['form']),
    ]

    # ---- v6 : décimal supérieur à 1 -> fraction irréductible
    msgs = {
        'entiere': "Tu as oublié la partie entière : le nombre est plus grand que $1$, sa fraction aussi.",
        'moins': "Ton dénominateur a un zéro de moins qu'il ne faut : il porte autant de zéros que le "
                 "nombre a de chiffres après la virgule.",
        'plus': "Ton dénominateur a un zéro de trop : il porte autant de zéros que le nombre a de "
                "chiffres après la virgule.",
    }
    vs.append(variation(
        'Écris le nombre $ {{eval:p/q;d}} $ sous la forme d\'une fraction irréductible.\n\n'
        '$ {{eval:p/q;d}}=? $',
        [var('q', '2|4|5|8|20|25'), var('p', '3..74')],
        [case('{{eval:p/q}}', [
            erreur('{{eval:(p)/(q)-floor((p)/(q))}}', msgs['entiere'], 'Partie entière oubliée'),
            erreur('{{eval:10*(p)/(q)}}', msgs['moins'], 'Un zéro de moins au dénominateur'),
            erreur('{{eval:(p)/(10*(q))}}', msgs['plus'], 'Un zéro de trop au dénominateur'),
        ])],
        ['On écrit le nombre sur $1\\,000$ (trois chiffres après la virgule suffisent), puis on simplifie.',
         '$$ {{eval:p/q;d}}=\\dfrac{ {{eval:p/q*1000}} }{1\\,000}=' + couleur('{{eval:p/q}}') + ' $$'],
        'Écris le nombre sur $10$, $100$ ou $1\\,000$, puis simplifie la fraction jusqu\'à ce qu\'elle '
        'soit irréductible.',
        conditions=['p > q', 'p < 3*q', 'gcd(p,q) = 1']))
    for (p, q, nom) in ((11, 4, '2,75'), (8, 5, '1,6')):
        v = {'p': p, 'q': q}
        x = F(p, q)
        specs.append(spec(f'{nom} → {frac(x)}', 2, v, 'correct', [frac(x)]))
    v = {'p': 11, 'q': 4}
    specs += [
        *specs_erreurs(2, v, [(frac(F(3, 4)), msgs['entiere'], 'partie entière oubliée'),
                              (frac(F(55, 2)), msgs['moins'], 'zéro de moins'),
                              (frac(F(11, 40)), msgs['plus'], 'zéro de trop')], 'Erreur : 2,75'),
        spec('2,75 → 275/100 : non simplifiée (forme)', 2, v, 'unoptimal_form', ['\\frac{275}{100}'],
             violations=['reducedFractions']),
    ]

    # ---- v7 : en écriture décimale (s = 1 : a + b/10 + c/1000 ; s = 2 : n − p/4)
    m1 = {
        'accole': "Tu as écrit les chiffres à la suite : le dernier terme est des millièmes, il se place "
                  "au troisième rang après la virgule.",
        'dixieme': "Les dixièmes se placent juste après la virgule : relis le dénominateur du premier terme.",
        'somme': "Chaque fraction a son propre dénominateur : un millième n'est pas un dixième.",
    }
    m2 = {
        'avant': "Tu as soustrait avant de diviser : seul le deuxième terme est divisé par quatre.",
        'quart': "Un quart ne vaut pas quatre dixièmes : divise le numérateur par quatre.",
        'un': "Tu as retranché un seul quart : relis le numérateur de la fraction.",
    }
    vs.append(variation(
        'Écris ce nombre en écriture décimale.\n\n$ ' +
        si('s==1', '{{a}}+\\dfrac{ {{b}} }{10}+\\dfrac{ {{c}} }{1\\,000}', '{{n}}-\\dfrac{ {{p}} }{4}') +
        '=? $',
        [var('s', '1..2'), var('a', '1..9'), var('b', '1..9'), var('c', '1..9'),
         var('n', '3..9'), var('p', '1|3|5|7')],
        [case(si('s==1', '{{eval:a+b/10+c/1000;d}}', '{{eval:n-p/4;d}}'), [
            erreur(si('s==1', '{{eval:a+b/10+c/100;d}}', '{{eval:(n-p)/4;d}}'),
                   si('s==1', m1['accole'], m2['avant']),
                   si('s==1', 'Chiffres accolés', 'Soustraction avant la division')),
            erreur(si('s==1', '{{eval:a+b/100+c/1000;d}}', '{{eval:n-4*p/10;d}}'),
                   si('s==1', m1['dixieme'], m2['quart']),
                   si('s==1', 'Dixièmes mal placés', '1/4 pris pour 0,4')),
            erreur(si('s==1', '{{eval:a+(b+c)/10;d}}', '{{eval:n-1/4;d}}'),
                   si('s==1', m1['somme'], m2['un']),
                   si('s==1', 'Millièmes pris pour des dixièmes', 'Un seul quart retranché')),
        ])],
        [si('s==1', 'Chaque fraction décimale se place dans sa colonne : dixièmes, centièmes, millièmes.',
            'On écrit la fraction $\\dfrac{ {{p}} }{4}$ en écriture décimale, puis on la retranche de l\'entier.'),
         '$$' + si('s==1',
                   '{{a}}+\\dfrac{ {{b}} }{10}+\\dfrac{ {{c}} }{1\\,000}={{a}}+{{eval:b/10;d}}+{{eval:c/1000;d}}',
                   '{{n}}-\\dfrac{ {{p}} }{4}={{n}}-{{eval:p/4;d}}') +
         '=' + couleur(si('s==1', '{{eval:a+b/10+c/1000;d}}', '{{eval:n-p/4;d}}')) + '$$'],
        si('s==1', 'Chaque fraction décimale se place dans sa colonne : dixièmes, centièmes, millièmes.',
           'Commence par écrire la fraction en écriture décimale, puis retire-la de l\'entier.'),
        conditions=['n > p']))
    v1 = {'s': 1, 'a': 3, 'b': 4, 'c': 7, 'n': 5, 'p': 3}
    v2 = {'s': 2, 'a': 3, 'b': 4, 'c': 7, 'n': 8, 'p': 3}
    specs += [
        spec('3 + 4/10 + 7/1000 = 3,407', 3, v1, 'correct', ['3{,}407']),
        *specs_erreurs(3, v1, [('3{,}47', m1['accole'], 'chiffres accolés'),
                               ('3{,}047', m1['dixieme'], 'dixièmes mal placés'),
                               (dec(F(3) + F(11, 10)), m1['somme'], 'millièmes pris pour des dixièmes')],
                       'Erreur : 3 + 4/10 + 7/1000'),
        spec('8 − 3/4 = 7,25', 3, v2, 'correct', ['7{,}25']),
        *specs_erreurs(3, v2, [(dec(F(5, 4)), m2['avant'], 'soustraction avant la division'),
                               (dec(8 - F(12, 10)), m2['quart'], '1/4 pris pour 0,4'),
                               (dec(F(31, 4)), m2['un'], 'un seul quart')],
                       'Erreur : 8 − 3/4'),
    ]

    for sp in specs:
        sp['variationIndex'] += nv
    m['variations'] += vs
    m['testSpecs'] += specs
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
    print(f'{court} : {nv} + {len(vs)} variations, {ns} + {len(specs)} specs')


# =============================================================================================
# N2 — Estimer un ordre de grandeur (2-502)
# =============================================================================================

def n2():
    vs, specs = [], []

    # ---- v1 : p % de N, quatre valeurs (la juste, ×10, ÷10, ×100)
    vs.append(variation(
        'Sans calculatrice, quelle est la valeur la plus proche de $ {{p}}\\,\\% $ de $ {{eval:n*1000;d}} $ ?\n\n' +
        bloc_choix('$ {{eval:p*n*10;d}} $', '$ {{eval:p*n*100;d}} $', '$ {{eval:p*n;d}} $',
                   '$ {{eval:p*n*1000;d}} $'),
        [var('p', '19..79'), var('n', '1..99')],
        [case('0')],
        ['Prendre $p\\,\\%$ d\'un nombre, c\'est le multiplier par $\\dfrac{p}{100}$.',
         '$$ {{p}}\\,\\%\\text{ de } {{eval:n*1000;d}}=\\dfrac{ {{p}} }{100}\\times{{eval:n*1000;d}}='
         + couleur('{{eval:p*n*10;d}}') + ' $$'],
        'Remplace le pourcentage par un pourcentage rond voisin, puis compte en milliers : '
        '$10\\,\\%$ d\'un nombre est dix fois plus petit que lui.'))
    v = {'p': 39, 'n': 62}
    specs += [
        spec('39 % de 62 000 = 24 180', 0, v, 'correct', ['0']),
        spec('Erreur : ×10', 0, v, 'incorrect', ['1']),
        spec('Erreur : ÷10 (39 % lu 3,9 %)', 0, v, 'incorrect', ['2']),
        spec('Erreur : ×100', 0, v, 'incorrect', ['3']),
    ]

    # ---- v2 : a × b en écriture décimale, puissance de 10 la plus proche
    msgs = {
        'mult': "Pour un produit, les exposants s'additionnent : ils ne se multiplient pas.",
        'soustr': "Pour un produit de puissances de dix, les exposants s'additionnent, ils ne se soustraient pas.",
        'rang': "Il y a un décalage d'un rang : écris chaque nombre sous la forme d'un nombre entre un et "
                "dix fois une puissance de dix, puis regarde si le produit des deux premiers nombres atteint dix.",
    }
    vs.append(variation(
        'Donne la puissance de $10$ la plus proche du produit, sans calculatrice.\n\n'
        '$$ {{eval:A*10^(ea-1);d}}\\times{{eval:B*10^(eb-1);d}}\\approx10^{?} $$',
        [var('A', '11..99!m(10)'), var('B', '11..99!m(10)'), var('ea', '4..8'), var('eb', '-4..-1'),
         var('j', 'eval:min(max(A*B-999,0),1)'), var('k', 'eval:(ea)+(eb)+(j)')],
        [case('{{k}}', [
            erreur('{{eval:(ea)*(eb)}}', msgs['mult'], 'Exposants multipliés'),
            erreur('{{eval:(ea)-(eb)}}', msgs['soustr'], 'Exposants soustraits'),
            erreur('{{eval:2*((ea)+(eb))+1-(k)}}', msgs['rang'], 'Décalage d\'un rang'),
        ])],
        ['On écrit chaque nombre sous la forme $m\\times10^{n}$ avec $m$ entre $1$ et $10$ : '
         '${{eval:A*10^(ea-1);d}}={{eval:A/10;d}}\\times10^{ {{ea}} }$ et '
         '${{eval:B*10^(eb-1);d}}={{eval:B/10;d}}\\times10^{ {{eb}} }$.',
         'Le produit des deux premiers nombres vaut environ ${{eval:A*B/100;d}}$, '
         + si('j==1', 'proche de $10$ : il compte pour une puissance de $10$ de plus.', 'proche de $1$.'),
         '$$ {{eval:A*10^(ea-1);d}}\\times{{eval:B*10^(eb-1);d}}\\approx' + couleur('10^{ {{k}} }') + ' $$'],
        'Écris chaque nombre sous la forme (nombre entre $1$ et $10$) $\\times$ (puissance de $10$), '
        'additionne les exposants, et regarde si le produit des deux premiers nombres dépasse $10$.',
        conditions=['A*B >= 110', 'A*B <= 2900', 'A*B < 300 or A*B >= 1100', 'k >= 1']))
    for (A, B, ea, eb) in ((48, 31, 6, -3), (12, 15, 5, -2)):
        j = 1 if A * B >= 1000 else 0
        k = ea + eb + j
        v = {'A': A, 'B': B, 'ea': ea, 'eb': eb, 'j': j, 'k': k}
        specs.append(spec(f'{A * 10 ** (ea - 1)} × {B}e{eb - 1} ≈ 10^{k}', 1, v, 'correct', [str(k)]))
    v = {'A': 48, 'B': 31, 'ea': 6, 'eb': -3, 'j': 1, 'k': 4}
    specs += specs_erreurs(1, v, [(str(6 * -3), msgs['mult'], 'exposants multipliés'),
                                  (str(6 + 3), msgs['soustr'], 'exposants soustraits'),
                                  (str(2 * 3 + 1 - 4), msgs['rang'], 'décalage d\'un rang')],
                           'Erreur : 4 800 000 × 0,0031')

    # ---- v3 : 10^m + 10^n, environ égal à
    vs.append(variation(
        'Sans calculatrice, $10^{ {{m}} }+10^{ {{n}} }$ est environ égal à :\n\n' +
        bloc_choix('$10^{ {{m}} }$', '$10^{ {{eval:m+n}} }$', '$2\\times10^{ {{m}} }$', '$10^{ {{n}} }$'),
        [var('m', '12..30'), var('n', '2..20')],
        [case('0')],
        ['$10^{ {{n}} }$ est beaucoup plus petit que $10^{ {{m}} }$ : il pèse $1$ unité sur '
         '$10^{ {{eval:m-n}} }$ ; ajouter une si petite quantité ne change presque rien.',
         '$$10^{ {{m}} }+10^{ {{n}} }\\approx' + couleur('10^{ {{m}} }') + ' $$'],
        'Il n\'y a pas de règle pour une somme de puissances : compare la taille des deux termes. '
        'Que devient le plus grand quand on lui ajoute un terme bien plus petit ?',
        conditions=['m - n >= 10']))
    v = {'m': 15, 'n': 3}
    specs += [
        spec('10^15 + 10^3 ≈ 10^15', 2, v, 'correct', ['0']),
        spec('Erreur : 10^(m+n)', 2, v, 'incorrect', ['1']),
        spec('Erreur : 2 × 10^m', 2, v, 'incorrect', ['2']),
        spec('Erreur : 10^n', 2, v, 'incorrect', ['3']),
    ]

    # ---- v4 : deux quantités en écriture scientifique, environ 10^? fois plus
    msgs = {
        'somme': "Pour comparer deux puissances de dix par un quotient, on soustrait les exposants : "
                 "on ne les additionne pas.",
        'sens': "Tu as divisé dans l'autre sens : le premier réseau est le plus grand, donc l'exposant "
                "est positif.",
        'rang': "Il y a un décalage d'un rang : la différence des deux exposants suffit quand les premiers "
                "nombres sont proches ; vérifie combien de fois l'un contient l'autre.",
    }
    vs.append(variation(
        'Le réseau A compte $ {{eval:M1/10;d}}\\times10^{ {{e1}} } $ abonnés et le réseau B en compte '
        '$ {{eval:M2/10;d}}\\times10^{ {{e2}} } $.\n\n'
        'Le réseau A a environ $10^{?}$ fois plus d\'abonnés que le réseau B.',
        [var('M1', '11..99!m(10)'), var('M2', '11..99!m(10)'), var('e1', '4..14'), var('e2', '1..12'),
         var('k', 'eval:(e1)-(e2)')],
        [case('{{k}}', [
            erreur('{{eval:(e1)+(e2)}}', msgs['somme'], 'Exposants additionnés'),
            erreur('{{eval:(e2)-(e1)}}', msgs['sens'], 'Quotient à l\'envers'),
            erreur('{{eval:(e1)-(e2)+1}}', msgs['rang'], 'Un rang de trop'),
        ])],
        ['Les deux premiers nombres ${{eval:M1/10;d}}$ et ${{eval:M2/10;d}}$ sont proches (leur rapport est '
         'entre $1$ et $3$) : ils ne changent pas la puissance de $10$ la plus proche.',
         'Pour comparer, on divise : $\\dfrac{10^{ {{e1}} }}{10^{ {{e2}} }}=10^{ {{e1}}-{{e2}} }$.',
         '$$\\dfrac{ {{eval:M1/10;d}}\\times10^{ {{e1}} } }{ {{eval:M2/10;d}}\\times10^{ {{e2}} } }\\approx'
         + couleur('10^{ {{k}} }') + ' $$'],
        'Pour savoir « combien de fois plus », on divise : regarde surtout les puissances de $10$, '
        'les premiers nombres sont proches.',
        conditions=['e1 - e2 >= 2', 'M1 >= M2', 'M1 <= 3*M2']))
    v = {'M1': 48, 'M2': 31, 'e1': 8, 'e2': 5, 'k': 3}
    specs += [
        spec('4,8e8 contre 3,1e5 : 10^3 fois plus', 3, v, 'correct', ['3']),
        *specs_erreurs(3, v, [('13', msgs['somme'], 'exposants additionnés'),
                              ('-3', msgs['sens'], 'quotient à l\'envers'),
                              ('4', msgs['rang'], 'un rang de trop')], 'Erreur : 4,8e8 contre 3,1e5'),
    ]

    ecrire('n2-ordre-de-grandeur', modele(
        'Estimer un ordre de grandeur',
        "Estimer un ordre de grandeur sans calculatrice : pourcentage d'un grand nombre, produit de "
        "décimaux (puissance de 10 la plus proche), somme de deux puissances de 10, rapport de deux "
        "quantités en écriture scientifique.", 45, vs, specs))


# =============================================================================================
# N3 — S'assurer de la vraisemblance d'un résultat (2-503)
# =============================================================================================

def n3():
    vs, specs = [], []

    # ---- v1 : l'affichage sans virgule, écris le bon résultat
    msgs = {
        'x10': "Ta virgule est un rang trop à droite : estime d'abord le produit avec des nombres entiers voisins.",
        'd10': "Ta virgule est un rang trop à gauche : estime d'abord le produit avec des nombres entiers voisins.",
        'affiche': "Tu as recopié l'affichage tel quel : les facteurs ont des décimales, le produit en a aussi.",
    }
    vs.append(variation(
        'Pour calculer $ {{eval:A/10^p;d}}\\times{{eval:B/10^q;d}} $, Inès lit $ {{eval:A*B}} $ sur sa '
        'calculatrice, mais la virgule n\'est pas affichée.\n\n'
        'Écris le résultat du produit.\n\n$ {{eval:A/10^p;d}}\\times{{eval:B/10^q;d}}=? $',
        [var('A', '11..99'), var('B', '11..99'), var('p', '1..2'), var('q', '1..2'),
         var('z', 'eval:A*B-10*floor(A*B/10)')],
        [case('{{eval:A*B/10^(p+q);d}}', [
            erreur('{{eval:A*B/10^(p+q-1);d}}', msgs['x10'], 'Virgule un rang trop à droite'),
            erreur('{{eval:A*B/10^(p+q+1);d}}', msgs['d10'], 'Virgule un rang trop à gauche'),
            erreur('{{eval:A*B}}', msgs['affiche'], 'Affichage recopié'),
        ])],
        ['Les chiffres sont justes, seule la virgule manque : on la place avec un ordre de grandeur. '
         'On remplace chaque facteur par un nombre plus simple : ${{eval:A/10^p;d}}\\approx{{eval:A/10^p;p1}}$ '
         'et ${{eval:B/10^q;d}}\\approx{{eval:B/10^q;p1}}$.',
         'Le produit des nombres simples, ${{eval:A/10^p;p1}}\\times{{eval:B/10^q;p1}}$, donne l\'ordre de '
         'grandeur : on place la virgule pour s\'en approcher.',
         '$$ {{eval:A/10^p;d}}\\times{{eval:B/10^q;d}}=' + couleur('{{eval:A*B/10^(p+q);d}}') + ' $$'],
        'Remplace chaque facteur par un nombre plus simple (un seul chiffre qui compte) et estime le '
        'produit : où faut-il mettre la virgule des chiffres affichés pour s\'en approcher ?',
        conditions=['z != 0']))
    v = {'A': 32, 'B': 45, 'p': 1, 'q': 2, 'z': 0}
    v = {'A': 32, 'B': 47, 'p': 1, 'q': 2, 'z': 4}
    specs += [
        spec('3,2 × 0,47 = 1,504', 0, v, 'correct', ['1{,}504']),
        *specs_erreurs(0, v, [('15{,}04', msgs['x10'], 'x10'), ('0{,}1504', msgs['d10'], '÷10'),
                              ('1\\,504', msgs['affiche'], 'affichage recopié')],
                       'Erreur : 3,2 × 0,47'),
        spec('1,3 × 2,7 = 3,51', 0, {'A': 13, 'B': 27, 'p': 1, 'q': 1, 'z': 1}, 'correct', ['3{,}51']),
    ]

    # ---- v2 : trois grandeurs tirées parmi quatre objets chacune, l'unité vraisemblable
    def sel(nom, textes):
        return ''.join(si(f'{nom}=={i + 1}', t, '') for i, t in enumerate(textes))

    objv = ["d'un cycliste", "d'un sprinteur", "d'un escargot", 'de la Station spatiale']
    valv = ['{{eval:15+2*uv}}', '{{eval:8+uv/3;d}}', '{{eval:1+uv/5;d}}', '{{eval:(70+uv)/10;d}}']
    unv = ['km/h', 'm/s', 'mm/s', 'km/s']
    objm = ["d'une fourmi", "d'une pomme", "d'un élève de $4^e$", "d'une voiture"]
    valm = ['{{eval:2+um}}', '{{eval:120+10*um}}', '{{eval:40+um}}', '{{eval:(10+um)/10;d}}']
    unm = ['mg', 'g', 'kg', 't']
    obja = ["d'une tête d'épingle", "d'un timbre", "d'un terrain de football", 'de la France']
    vala = ['{{eval:1+ua/5;d}}', '{{eval:3+ua}}', '{{eval:6000+100*ua}}', '{{eval:540000+5000*ua}}']
    una = ['mm²', 'cm²', 'm²', 'km²']
    vs.append(variation(
        'Pour chaque grandeur, choisis l\'unité vraisemblable.\n\n'
        'Vitesse ' + sel('sv', objv) + ' : $ ' + sel('sv', valv) + ' $ …\n\n' +
        bloc_choix(*unv) +
        '\n\nMasse ' + sel('sm', objm) + ' : $ ' + sel('sm', valm) + ' $ …\n\n' +
        bloc_choix(*unm) +
        '\n\nAire ' + sel('sa', obja) + ' : $ ' + sel('sa', vala) + ' $ …\n\n' +
        bloc_choix(*una),
        [var('sv', '1..4'), var('uv', '0..9'), var('sm', '1..4'), var('um', '0..9'),
         var('sa', '1..4'), var('ua', '0..9')],
        [case('{{eval:sv-1}}'), case('{{eval:sm-1}}'), case('{{eval:sa-1}}')],
        ['**Pour juger une unité**, on compare avec ce qu\'on connaît : une voiture roule à environ '
         '$50~\\unit{km/h}$ en ville, un terrain de football fait environ $100$ mètres sur $70$.',
         'La vitesse ' + sel('sv', objv) + ' s\'écrit en ' + sel('sv', unv) + ', la masse ' + sel('sm', objm) + ' en ' + sel('sm', unm) +
         ' et l\'aire ' + sel('sa', obja) + ' en ' + sel('sa', una) + '.'],
        'Compare avec ce que tu connais : demande-toi si la valeur serait raisonnable dans une unité '
        'voisine, dix ou mille fois plus grande ou plus petite.'))
    for t in (1, 2, 3, 4):
        v = {'sv': t, 'uv': 3, 'sm': t, 'um': 3, 'sa': t, 'ua': 3}
        b = str(t - 1)
        specs.append(spec(f'Les trois unités justes (scénario {t})', 1, v, 'correct', [b, b, b]))
    v = {'sv': 1, 'uv': 3, 'sm': 2, 'um': 3, 'sa': 3, 'ua': 3}
    specs += [
        spec('Erreur : m/s pour le cycliste', 1, v, 'incorrect', ['1', '1', '2']),
        spec('Erreur : kg pour la pomme', 1, v, 'incorrect', ['0', '2', '2']),
        spec('Erreur : cm² pour le terrain', 1, v, 'incorrect', ['0', '1', '1']),
    ]

    # ---- v3 : lequel de ces résultats est forcément faux ?
    vs.append(variation(
        'Quatre élèves donnent un résultat. Un seul est forcément faux. Lequel ?\n\n' +
        bloc_choix(
            'Les notes de Léo vont de $ {{x}} $ à $ {{y}} $ ; sa moyenne est $ ' +
            si('s==1', '{{eval:y+j}}', '{{eval:(x+y)/2;d}}') + ' $.',
            'La probabilité d\'un événement est $ ' +
            si('s==2', '{{eval:P/10;d}}', '{{eval:Q/100;d}}') + ' $.',
            'Après une remise de $ {{r}}\\,\\% $ sur un article à $ {{pr}}~\\unit{€} $, on paie $ ' +
            si('s==3', '{{eval:pr*(100+r)/100;d}}', '{{eval:pr*(100-r)/100;d}}') + '~\\unit{€} $.',
            'Dans une classe de $ {{n}} $ élèves, $ {{k}} $ élèves sont demi-pensionnaires, soit $ {{eval:100*k/n}}\\,\\% $ de la classe.'),
        [var('s', '1..3'), var('x', '4..8'), var('y', '14..18'), var('j', '1..3'), var('P', '11..19'),
         var('Q', '5..95'), var('r', '10|20|25|30|50'), var('pr', '20|40|60|80|100|120|160|200'),
         var('n', '20|25|50'), var('k', '3..19')],
        [case('{{eval:s-1}}')],
        ['**Un résultat est faux dès qu\'il est impossible** : une moyenne reste entre la plus petite et '
         'la plus grande des notes, une probabilité entre $0$ et $1$, et une remise fait baisser le prix.',
         'Ici, le résultat impossible est '
         + si('s==1', 'la moyenne, plus grande que la meilleure note.',
              si('s==2', 'la probabilité, plus grande que $1$.', 'le prix à payer, plus grand que le prix de départ.'))],
        'Pour chaque résultat, demande-toi s\'il est possible : une moyenne, une probabilité et un prix '
        'après remise ont chacun des limites qu\'ils ne peuvent pas dépasser.',
        conditions=['k < n']))
    for s in (1, 2, 3):
        v = {'s': s, 'x': 6, 'y': 16, 'j': 2, 'P': 12, 'Q': 35, 'r': 20, 'pr': 60, 'n': 25, 'k': 10}
        specs.append(spec(f'Le résultat faux est le n° {s}', 2, v, 'correct', [str(s - 1)]))
    v = {'s': 1, 'x': 6, 'y': 16, 'j': 2, 'P': 12, 'Q': 35, 'r': 20, 'pr': 60, 'n': 25, 'k': 10}
    specs += [
        spec('Erreur : la probabilité juste désignée comme fausse', 2, v, 'incorrect', ['1']),
        spec('Erreur : le prix juste désigné comme faux', 2, v, 'incorrect', ['2']),
        spec('Erreur : le pourcentage juste désigné comme faux', 2, v, 'incorrect', ['3']),
    ]

    ecrire('n3-vraisemblance', modele(
        "S'assurer de la vraisemblance d'un résultat",
        "Repérer un résultat invraisemblable : virgule mal placée par la calculatrice, unité "
        "vraisemblable d'une grandeur, résultat forcément faux (moyenne, probabilité, prix après remise).",
        45, vs, specs))


# =============================================================================================
# H1 — Énigmes de puissances (hors programme)
# =============================================================================================

def h1():
    vs, specs = [], []

    # ---- v1 : 4^n + 4^n = 2^k (k impair)
    msgs = {
        'huit': "Tu as additionné $4^n + 4^n$ en $8^n$ : on n'additionne pas les bases, "
                "deux termes égaux font deux fois le terme.",
        'deux': "Tu as écrit $4^n = 2^{n + 2}$ : la base quatre est $2^2$, donc $4^n = 2^{2 n}$.",
        'un': "Tu as pris $4^n$ pour $2^n$ : la base quatre est $2^2$, donc $4^n = 2^{2 n}$.",
    }
    vs.append(variation(
        'On sait que $4^{n}+4^{n}=2^{ {{k}} }$, où $n$ est un entier.\n\n$n=?$',
        [var('k', '9|15|21|27')],
        [case('{{eval:((k)-1)/2}}', [
            erreur('{{eval:(k)/3}}', msgs['huit'], '4ⁿ + 4ⁿ = 8ⁿ'),
            erreur('{{eval:(k)-3}}', msgs['deux'], '4ⁿ = 2ⁿ⁺²'),
            erreur('{{eval:(k)-1}}', msgs['un'], '4ⁿ pris pour 2ⁿ'),
        ])],
        ['On écrit $4=2^2$, donc $4^{n}=2^{2n}$.',
         'Deux termes égaux font le double : $4^{n}+4^{n}=2\\times2^{2n}=2^{2n+1}$.',
         '$2n+1={{k}}$, donc $n=' + couleur('{{eval:((k)-1)/2}}') + '$.'],
        'Écris $4$ comme une puissance de $2$, puis additionne les deux termes égaux : '
        'deux fois la même quantité, c\'est $2\\times$ cette quantité.'))
    v = {'k': 9}
    specs += [
        spec('4^n + 4^n = 2^9 → n = 4', 0, v, 'correct', ['4']),
        spec('4^n + 4^n = 2^21 → n = 10', 0, {'k': 21}, 'correct', ['10']),
        *specs_erreurs(0, v, [('3', msgs['huit'], '8^n'), ('6', msgs['deux'], '2^(n+2)'),
                              ('8', msgs['un'], '4^n pris pour 2^n')], 'Erreur : 2^9'),
    ]

    # ---- v2 : (−1)^(n+p), n pair ou impair
    vs.append(variation(
        'On sait que $n$ est un entier {{if:s==1|pair|impair}}. Quelle est la valeur de $(-1)^{n+ {{p}} }$ ?\n\n' +
        bloc_choix('$1$', '$-1$', '$0$', 'on ne peut pas savoir'),
        [var('s', '1..2'), var('p', '1..9'), var('q', 'eval:((s)+(p)-1)-2*floor((((s)+(p)-1))/2)')],
        [case('{{q}}')],
        ['$(-1)^{m}$ vaut $1$ si $m$ est pair et $-1$ si $m$ est impair.',
         'Ici $n+{{p}}$ est {{if:q==0|pair|impair}}, donc $(-1)^{n+ {{p}} }='
         + couleur('{{if:q==0|1|-1}}') + '$.'],
        'Regarde la parité de l\'exposant $n+{{p}}$ en entier : pair + pair, pair + impair, impair + impair.'))
    # s = 1 : n pair ; s = 2 : n impair ; q = parité de l'exposant n + p
    for (s, p) in ((1, 3), (2, 3), (1, 4)):
        q = (s - 1 + p) % 2
        v = {'s': s, 'p': p, 'q': q}
        specs.append(spec(f's = {s}, p = {p} : réponse {"1" if q == 0 else "-1"}', 1, v, 'correct', [str(q)]))
    v = {'s': 1, 'p': 3, 'q': 1}
    specs += [
        spec('Erreur : valeur de signe contraire', 1, v, 'incorrect', ['0']),
        spec('Erreur : zéro', 1, v, 'incorrect', ['2']),
        spec('Erreur : « on ne peut pas savoir »', 1, v, 'incorrect', ['3']),
    ]

    # ---- v3 : b^(n+c) − b^n = ? × b^n
    msgs = {
        'puiss': "Tu as oublié de retirer $1$ : $b^{n}\\times b^{c}-b^{n}=b^{n}\\times(b^{c}-1)$.",
        'expo': "Tu as lu l'exposant de l'écart : $b^{n+c}$ n'est pas $c$ fois $b^{n}$, c'est $b^{c}$ fois $b^{n}$.",
        'prod': "Tu as pris $b^{c}$ pour $b\\times c$ : $b^{c}$ est un produit de $c$ facteurs égaux à $b$.",
    }
    vs.append(variation(
        'Pour tout entier $n$ : $ {{b}}^{n+ {{c}} }-{{b}}^{n}=?\\times{{b}}^{n}$.',
        [var('b', '2|3|4|5'), var('c', '2|3'), var('k', 'eval:(b)^(c)-1')],
        [case('{{k}}', [
            erreur('{{eval:(b)^(c)}}', "Tu as oublié de retirer un $b^n$ : après avoir mis en facteur, il reste "
                   "une différence.", 'Le « − 1 » oublié'),
            erreur('{{c}}', "Tu as lu l'exposant de l'écart comme un coefficient : la puissance n'est pas "
                   "multipliée par cet écart, c'est son exposant qui augmente.",
                   'Exposant lu comme coefficient'),
            erreur('{{eval:(b)*(c)-1}}', "Tu as pris une puissance pour un produit : $b^c$ est un produit de "
                   "$c$ facteurs égaux à $b$.", 'Puissance prise pour un produit'),
        ])],
        ['On met $ {{b}}^{n} $ en facteur : $ {{b}}^{n+ {{c}} }={{b}}^{n}\\times{{b}}^{ {{c}} }$.',
         '$$ {{b}}^{n+ {{c}} }-{{b}}^{n}={{b}}^{n}\\times({{b}}^{ {{c}} }-1)={{b}}^{n}\\times'
         + couleur('{{k}}') + ' $$'],
        'Mets $b^{n}$ en facteur : $b^{n+c}=b^{n}\\times b^{c}$.',
        conditions=['b*c != 4']))
    msgs3 = ("Tu as oublié de retirer un $b^n$ : après avoir mis en facteur, il reste une différence.",
             "Tu as lu l'exposant de l'écart comme un coefficient : la puissance n'est pas "
             "multipliée par cet écart, c'est son exposant qui augmente.",
             "Tu as pris une puissance pour un produit : $b^c$ est un produit de $c$ facteurs égaux à $b$.")
    v = {'b': 3, 'c': 2, 'k': 8}
    specs += [
        spec('3^(n+2) − 3^n = 8 × 3^n', 2, v, 'correct', ['8']),
        spec('2^(n+3) − 2^n = 7 × 2^n', 2, {'b': 2, 'c': 3, 'k': 7}, 'correct', ['7']),
        *specs_erreurs(2, v, [('9', msgs3[0], '− 1 oublié'), ('2', msgs3[1], 'exposant lu comme coefficient'),
                              ('5', msgs3[2], 'puissance prise pour un produit')], 'Erreur : 3^(n+2) − 3^n'),
    ]

    ecrire('h1-enigmes-puissances', modele(
        'Énigmes de puissances',
        "Énigmes sur les puissances : exposant d'une somme de deux puissances égales, signe de (−1) "
        "puissance n + p selon la parité de n, mise en facteur dans b^(n+c) − b^n.", 45, vs, specs))


n1()
n2()
n3()
h1()
