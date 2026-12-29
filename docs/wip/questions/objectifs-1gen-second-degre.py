"""Écrit les 34 modèles neufs des objectifs du second degré de 1re générale.

Paquets validés par David le 2026-12-29 : docs/archive/wip/objectifs-1gen-second-degre-progress.md, étape 2.

- Hors programme ici, donc jamais dans un énoncé ni une correction : discriminant, −b/2a, forme canonique, dérivée.
  L'axe d'une forme développée se trouve en résolvant f(x) = f(0).
- « Me tester » : titres « cas 1 », « cas 2 »… et même énoncé, pour ne pas dire la forme ni la méthode.
- Objectif 1 en « coche les fonctions… » : haut ou bas laisserait une chance sur deux.
- Une spec juste et une spec par erreur prévue sont calculées depuis le tirage `essai` de chaque variation.

Usage : python3 docs/wip/questions/objectifs-1gen-second-degre.py   (depuis la racine du dépôt)
"""
import re

from objectifs_second_degre_commun import X, case, dossier, err, spec, var, variation

PARABOLE, SIGNE = 'Fonctions > Second degré > parabole', 'Fonctions > Second degré > signe'
BASE = 'scripts/questions/1gen-objectifs-second-degre-'
G = ('1_GEN',)
PAR = dossier(BASE + 'parabole', PARABOLE, G)
VARI = dossier(BASE + 'variations', PARABOLE, G)
SIG = dossier(BASE + 'signe', SIGNE, G)
PB = dossier(BASE + 'problemes', PARABOLE, G)


def resoudre(gabarit, t):
    """Petit résolveur des gabarits de réponse : {{nom}}, {{eval:…}}, {{if:cond|oui|non}}."""
    def un(m):
        c = m.group(1)
        if c.startswith('eval:'):
            n = eval(c[5:].replace('^', '**'), {'max': max, 'min': min}, dict(t))
            return str(int(n) if n == int(n) else n)
        if c.startswith('if:'):
            cond, oui, non = c[3:].split('|')
            return oui if eval(cond, {}, dict(t)) else non
        return str(t[c])
    while '{{' in gabarit:
        gabarit, n = re.subn(r'\{\{([^{}]*)\}\}', un, gabarit)
        assert n, gabarit
    return gabarit


def modele(ecrire, nom, titre, description, point, morceaux, **options):
    """`morceaux` : liste de (variation, essai, réponses justes ou None)."""
    specs = []
    for i, (v, essai, justes) in enumerate(morceaux):
        t = dict(essai)
        for d in v['variables']:
            if d['expression'].startswith('eval:'):
                t[d['name']] = int(resoudre('{{' + d['expression'] + '}}', t))
        for c in v['conditions']:
            assert eval(c.replace('^', '**'), {}, dict(t)), (nom, c, t)
        bonnes = justes or [resoudre(b['expectedAnswer'], t) for b in v['blanks']]
        specs.append(spec('juste', i, bonnes, 'correct', t))
        for k, b in enumerate(v['blanks']):
            for e in b.get('expectedErrors', []):
                fausse = resoudre(e['answer'], t)
                assert fausse != bonnes[k], (nom, e, t)
                specs.append(spec(e['label'], i, bonnes[:k] + [fausse] + bonnes[k + 1:], 'incorrect', t,
                                  resoudre(e['message'], t) if '{{' in e['message'] else e['message']))
    ecrire(nom, titre, description, point, [m[0] for m in morceaux], specs, **options)


def intervalles(attendu, erreurs):
    return {**case(attendu, erreurs), 'answerKind': 'intervalles'}


def dec(attendu, erreurs=None):
    return {**case(attendu, erreurs), 'acceptDecimal': True}


def coef(n):
    return '{{if:%s==1||{{if:%s==-1|-|{{%s}}}}}}' % (n, n, n)


def fois(n):
    return '{{if:%s==1||{{if:%s==-1|-|{{%s}}\\times}}}}' % (n, n, n)


# --- Les trois formes : variables, expression, étapes -------------------------------------------
AX2C = coef('a') + 'x^2{{eval:c;+}}'
FACT = coef('a') + '(x{{eval:-r;+}})(x{{eval:-s;+}})'
DEV = '{{eval:a*x^2+b*x+c}}'

V_AX2C = [var('a', '1..4;±'), var('c', '1..9;±')]
C_AX2C = ['a != c', 'a != -c', 'a + 2*c != 0']
T_AX2C = {'a': -2, 'c': 5}

V_FACT = [var('a', '1..3;±'), var('h', '1..4;±'), var('d', '1..4'), var('r', 'eval:h-d'), var('s', 'eval:h+d'),
          var('k', 'eval:-a*d^2')]
C_FACT = ['r != 0', 's != 0', 'h != k', 'd != 2*h']
T_FACT = {'a': 2, 'h': 1, 'd': 3}

V_DEV = [X, var('a', '1..2;±'), var('h', '1..4;±'), var('c', '1..9;±'), var('b', 'eval:-2*a*h'),
         var('k', 'eval:c-a*h^2')]
C_DEV = ['k != 0', 'h != k', 'c != h', 'c != -h', 'c != 2*h', 'c != -k']
T_DEV = {'a': 2, 'h': 3, 'c': 5}

SYM_AX2C = "Il n'y a pas de terme en $x$ : $f(-x)=f(x)$, la parabole est symétrique par rapport à l'axe des ordonnées, $x=0$."
SYM_FACT = ("$f(x)=0$ pour $x={{r}}$ ou $x={{s}}$. L'axe passe par le milieu des racines : "
            "$x=\\dfrac{ {{r}}{{eval:s;+}} }{2}={{h}}$.")
SYM_DEV = [("$f(0)={{c}}$. On résout $f(x)={{c}}$ : ${{eval:a*x^2+b*x}}=0$, soit $x({{eval:a*x+b}})=0$, "
            "donc $x=0$ ou $x={{eval:2*h}}$."),
           ("Les points d'abscisses $0$ et ${{eval:2*h}}$ ont la même ordonnée : l'axe passe par leur milieu, $x={{h}}$.")]
IMAGE_FACT = '$f({{h}})=' + fois('a') + '{{eval:h-r}}\\times{{eval:h-s;()}}={{k}}$'
IMAGE_DEV = '$f({{h}})={{eval:a*h^2}}{{eval:b*h;+}}{{eval:c;+}}={{k}}$'

E_SIGNE = "Attention au signe : relis les racines dans les parenthèses."
E_MILIEU_FACT = "Tu as additionné les racines sans diviser par $2$ : l'axe passe par leur milieu."
E_ECART = "Tu as pris la moitié de l'écart entre les racines : l'axe passe par leur milieu."
E_MILIEU_DEV = "C'est l'autre nombre qui a la même image que $0$ : l'axe passe par le milieu de $0$ et de ce nombre."
E_SIGNE_DEV = "Attention au signe en résolvant l'équation du premier degré."
E_IMAGE0 = "Tu as donné l'image de $0$ : il faut l'image de l'abscisse du sommet."

ABS_AX2C = [err('{{c}}', 'Terme constant', "C'est l'image de $0$ : on demande la valeur de $x$."),
            err('{{a}}', 'Coefficient de x²', "Le coefficient de $x^2$ ne donne pas l'axe : cherche deux points symétriques.")]
ABS_FACT = [err('{{eval:-h}}', 'Signe', E_SIGNE), err('{{eval:2*h}}', 'Division par 2 oubliée', E_MILIEU_FACT),
            err('{{if:(d-h)*(d+h)!=0|{{d}}|{{eval:2*h}}}}', 'Demi-écart', E_ECART)]
ABS_DEV = [err('{{eval:2*h}}', 'Milieu oublié', E_MILIEU_DEV), err('{{eval:-h}}', 'Signe', E_SIGNE_DEV),
           err('{{c}}', 'Terme constant', "C'est l'image de $0$ : on demande la valeur de $x$.")]
ORD_AX2C = [err('0', 'Valeur de x', "C'est la valeur de $x$ : on demande son image."),
            err('{{eval:-c}}', 'Signe', "Attention au signe du terme constant."),
            err('{{eval:a+c}}', 'Image de 1', "Tu as calculé l'image de $1$ : le sommet est ailleurs.")]
ORD_FACT = [err('{{eval:-k}}', 'Signe', "Attention au signe : calcule le produit facteur par facteur."),
            err('{{if:(a-1)*(a+1)!=0|{{eval:-d^2}}|{{eval:-k}}}}', 'Coefficient oublié',
                "Vérifie le produit : les signes, et le nombre placé devant les parenthèses."),
            err('{{eval:a*r*s}}', 'Image de 0', E_IMAGE0)]
ORD_DEV = [err('{{c}}', 'Image de 0', E_IMAGE0),
           err('{{eval:c+a*h^2}}', 'Terme en x oublié', "Calcule l'image avec les trois termes : tu as oublié celui en $x$."),
           err('{{eval:-k}}', 'Signe', "Attention au signe en calculant l'image.")]
# Demi-coefficient : pour a = ±1, le message commun « Vérifie le produit » vaut pour les deux erreurs.
ORD_FACT[0]['message'] = ORD_FACT[1]['message']
ABS_FACT[1]['message'] = E_MILIEU_FACT
H_AXE = "Cherche deux points de la parabole qui ont la même ordonnée."

FORMES = {
    'ax2c': (AX2C, V_AX2C, C_AX2C, T_AX2C, [SYM_AX2C], '$f(0)={{c}}$', '0', '{{c}}', ABS_AX2C, ORD_AX2C),
    'fact': (FACT, V_FACT, C_FACT + ['r*s != d^2', 'r*s != -d^2'], T_FACT, [SYM_FACT], IMAGE_FACT, '{{h}}', '{{k}}', ABS_FACT, ORD_FACT),
    'dev': (DEV, V_DEV, C_DEV, T_DEV, SYM_DEV, IMAGE_DEV, '{{h}}', '{{k}}', ABS_DEV, ORD_DEV),
}

# =============================== LA PARABOLE ====================================================
COCHE = "Coche les fonctions dont la parabole est tournée vers le haut.\n\n```choix\nplusieurs: oui\n- %s\n- %s\n- %s\n- %s\n```"
v = variation(COCHE % ('$f(x)={{c}}-{{b}}x+{{a}}x^2$', '$g(x)={{m}}x-{{n}}x^2+{{p}}$', '$h(x)=-{{q}}+{{m}}x+{{n}}x^2$',
                       '$k(x)={{p}}+{{b}}x-{{a}}x^2$'),
              [var('a', '2..5'), var('n', '2..5'), var('b', '2..9'), var('m', '2..9'), var('c', '1..9'), var('p', '1..9'),
               var('q', '1..9')],
              [case('0;2', [err('1', 'Premier terme regardé', "Pour $g$, repère le terme en $x^2$, où qu'il soit : son coefficient est négatif."),
                            err('3', 'Premier terme regardé', "Pour $k$, repère le terme en $x^2$, où qu'il soit : son coefficient est négatif.")])],
              ["Le sens dépend seulement du coefficient de $x^2$, quelle que soit sa place dans l'expression.",
               "Pour $f$ il vaut ${{a}}$ et pour $h$ il vaut ${{n}}$ : positif, la parabole est tournée vers le haut.",
               "Pour $g$ il vaut $-{{n}}$ et pour $k$ il vaut $-{{a}}$ : négatif, la parabole est tournée vers le bas."],
              "Dans chaque expression, repère d'abord le terme en $x^2$.")
modele(PAR, 'O1a-sens-termes-en-desordre', 'Sens de la parabole : cas 1', 'Forme développée, termes dans le désordre.',
       '1GEN-022', [(v, dict(a=2, n=3, b=5, m=4, c=1, p=7, q=6), None)], delay=60)
v = variation(COCHE % ('$f(x)={{a}}({{u}}-x)(x+{{v}})$', '$g(x)=-{{b}}({{v}}-x)(x-{{w}})$', '$h(x)=-{{a}}(x-{{u}})(x+{{w}})$',
                       '$k(x)={{b}}(x+{{u}})(x-{{v}})$'),
              [var('a', '2..5'), var('b', '2..5'), var('u', '1..9'), var('v', '1..9'), var('w', '1..9')],
              [case('1;3', [err('0', 'Signe écrit devant', "Pour $f$, développe le terme en $x^2$ : le $-x$ de la première parenthèse change le signe."),
                            err('2', 'Signe devant oublié', "Pour $h$, n'oublie pas le signe placé devant les parenthèses.")])],
              ["On cherche le coefficient de $x^2$ dans chaque produit développé.",
               "$f$ : ${{a}}\\times(-x)\\times x=-{{a}}x^2$, vers le bas.", "$g$ : $-{{b}}\\times(-x)\\times x={{b}}x^2$, vers le haut.",
               "$h$ : $-{{a}}\\times x\\times x=-{{a}}x^2$, vers le bas.", "$k$ : ${{b}}\\times x\\times x={{b}}x^2$, vers le haut."],
              "Quel serait le terme en $x^2$ si tu développais ?", ['u != v', 'v != w', 'u != w'])
modele(PAR, 'O1b-sens-facteur-u-moins-x', 'Sens de la parabole : cas 2', 'Forme factorisée, avec un facteur u − x.',
       '1GEN-022', [(v, dict(a=2, b=3, u=4, v=1, w=5), None)], level=2, delay=75)


def courbe(f, description):
    return ('- ```courbe\n  x: -6 ; 6\n  y: -6 ; 6\n  grille: 1 ; 1\n  f(x) = %s   bleu\n  taille: petite\n'
            '  description: %s\n  ```' % (f, description))


HAUT, BAS = '{{if:a>0|le haut|le bas}}', '{{if:a<0|le haut|le bas}}'
CHOISIR = 'La courbe qui représente la fonction $f(x)=%s$ est :\n\n````choix\n%s\n````'
E_SENS = err('1', 'Sens', "Regarde le sens de la parabole : le signe du coefficient de $x^2$ le donne.")
v = variation(CHOISIR % (coef('a') + 'x^2', '\n'.join([
    courbe('{{a}}*x^2', 'Parabole tournée vers ' + HAUT + ', passant par le point (1 ; {{a}}).'),
    courbe('-({{a}})*x^2', 'Parabole tournée vers ' + BAS + ', passant par le point (1 ; {{eval:-a}}).'),
    courbe('{{m}}*x^2', 'Parabole tournée vers ' + HAUT + ', passant par le point (1 ; {{m}}).'),
    courbe('-({{m}})*x^2', 'Parabole tournée vers ' + BAS + ', passant par le point (1 ; {{eval:-m}}).')])),
    [var('g', '1|-1'), var('t', '1..3'), var('l', '1..3'), var('a', 'eval:g*t'), var('m', 'eval:g*l')],
    [case('0', [E_SENS, err('2', 'Ouverture', "Calcule l'image de $1$ pour départager les courbes de même sens."),
                err('3', 'Sens et ouverture', "Le sens et l'ouverture de la parabole sont à revoir.")])],
    ["Le coefficient de $x^2$ est ${{a}}$ : la parabole est tournée vers " + HAUT + '.',
     "$f(1)={{a}}$ : elle passe par le point $(1\\,;{{a}})$."],
    "Regarde le sens, puis l'image de $1$.", ['t != l', 't*l != 6'])
modele(PAR, 'O2a-courbe-ax2', 'Choisir la parabole qui représente une fonction : cas 1', 'ax² : le sens et l\'ouverture.', '1GEN-024',
       [(v, dict(g=1, t=1, l=2), None)], delay=45)
v = variation(CHOISIR % (AX2C, '\n'.join([
    courbe('{{a}}*x^2+({{c}})', 'Parabole tournée vers ' + HAUT + ', de sommet (0 ; {{c}}).'),
    courbe('-({{a}})*x^2+({{c}})', 'Parabole tournée vers ' + BAS + ', de sommet (0 ; {{c}}).'),
    courbe('{{a}}*x^2-({{c}})', 'Parabole tournée vers ' + HAUT + ', de sommet (0 ; {{eval:-c}}).'),
    courbe('-({{a}})*x^2-({{c}})', 'Parabole tournée vers ' + BAS + ', de sommet (0 ; {{eval:-c}}).')])),
    [var('a', '1..2;±'), var('c', '1..4;±')],
    [case('0', [E_SENS, err('2', 'Terme constant', "Le terme constant est l'image de $0$ : lis-la sur l'axe des ordonnées."),
                err('3', 'Sens et terme constant', "Le sens de la parabole et l'image de $0$ sont à revoir.")])],
    ["Le coefficient de $x^2$ est ${{a}}$ : la parabole est tournée vers " + HAUT + '.',
     "$f(0)={{c}}$ : son sommet est le point $(0\\,;{{c}})$."],
    "Regarde le sens, puis l'image de $0$.")
modele(PAR, 'O2b-courbe-ax2-plus-c', 'Choisir la parabole qui représente une fonction : cas 2', 'ax² + c : le sens et le sommet.', '1GEN-024',
       [(v, dict(a=-1, c=3), None)], delay=45)

DEMARCHE = ("Pour trouver l'axe de symétrie de la parabole qui représente $f(x)=%s$, la démarche la plus rapide est de :\n\n"
            "```choix\n- dire que c'est l'axe des ordonnées\n- lire les deux racines dans l'expression, puis prendre leur milieu\n"
            "- résoudre $f(x)=f(0)$, puis prendre le milieu des deux solutions\n"
            "- calculer $f(0)$ : c'est l'abscisse du sommet\n```")
D_ORD = err('0', "Axe des ordonnées", "L'axe des ordonnées ne convient que si deux nombres opposés ont toujours la même image.")
D_RAC = err('1', 'Racines', "Ici, les racines ne se lisent pas dans l'expression : elle n'est pas factorisée.")
D_RES = err('2', 'Résoudre f(x) = f(0)', "Cette démarche n'est pas la plus rapide ici : regarde la forme de l'expression.")
D_IMG = err('3', 'Image de 0', "L'image de $0$ est une ordonnée : elle ne donne pas l'axe de symétrie.")
H_DEM = "Regarde la forme de l'expression : que peux-tu y lire sans calcul ?"
for i, (forme, juste, fausses, texte, desc) in enumerate([
        ('ax2c', '0', [D_RAC, D_RES, D_IMG], [SYM_AX2C], 'ax² + c.'),
        ('fact', '1', [D_ORD, D_RES, D_IMG], ["L'expression est factorisée : on lit les racines, ${{r}}$ et ${{s}}$. L'axe passe par leur milieu."],
         'Forme factorisée.'),
        ('dev', '2', [D_ORD, D_RAC, D_IMG],
         ["Il y a un terme en $x$, et l'expression n'est pas factorisée.",
          "$f(x)=f(0)$ s'écrit ${{eval:a*x^2+b*x+c}}={{c}}$, soit ${{eval:a*x^2+b*x}}=0$ : on met $x$ en facteur, et l'axe passe par le milieu des deux solutions."],
         'Forme développée.')], 1):
    f, vs, cs, t = FORMES[forme][:4]
    modele(PAR, 'O3%s-demarche-%d' % ('abc'[i - 1], i), "Choisir une démarche pour l'axe de symétrie : cas %d" % i, desc, '1GEN-052',
           [(variation(DEMARCHE % f, vs, [case(juste, fausses)], texte, H_DEM, cs), t, None)], delay=45)

v = variation("Les points $A({{p}}\\,;{{y}})$ et $B({{q}}\\,;{{y}})$ sont sur la parabole qui représente une fonction du second degré.\n\n"
              "Son axe de symétrie a pour équation $x=?$.",
              [var('m', '-5..5'), var('d', '1..5'), var('p', 'eval:m-d'), var('q', 'eval:m+d'), var('y', '-9..9')],
              [dec('{{m}}', [err('{{eval:2*m}}', 'Division par 2 oubliée', "Tu as additionné les abscisses sans diviser par $2$ : l'axe passe par leur milieu."),
                             err('{{y}}', 'Ordonnée', "C'est l'ordonnée des deux points : l'axe est vertical, regarde leurs abscisses."),
                             err('{{d}}', 'Demi-écart', "Tu as pris la moitié de l'écart entre les abscisses : l'axe passe par leur milieu.")])],
              ["$A$ et $B$ ont la même ordonnée : ils sont symétriques par rapport à l'axe de la parabole.",
               "L'axe passe par le milieu de leurs abscisses : $x=\\dfrac{ {{p}}{{eval:q;+}} }{2}={{m}}$."],
              "Deux points de même ordonnée sont symétriques par rapport à l'axe.",
              ['m != 0', 'd != m', 'd != 2*m', 'y != m', 'y != 2*m', 'y != d', 'q != 0'])
modele(PAR, 'O4a-axe-deux-points', "Trouver l'axe de symétrie avec deux points de même ordonnée", 'Milieu des abscisses.', '1GEN-052',
       [(v, dict(m=2, d=3, y=7), None)], delay=45)

for i, forme in enumerate(['ax2c', 'fact', 'dev'], 1):
    f, vs, cs, t, sym, image, ax, ordo, e_abs, e_ord = FORMES[forme]
    desc = {'ax2c': 'ax² + c.', 'fact': 'Forme factorisée.', 'dev': 'Forme développée.'}[forme]
    # Objectif 4
    modele(PAR, 'O4%s-axe-%d' % ('bcd'[i - 1], i), "Trouver l'axe de symétrie d'une parabole : cas %d" % i, desc, '1GEN-052',
           [(variation("La parabole qui représente la fonction $f(x)=%s$ a pour axe de symétrie la droite d'équation $x=?$." % f,
                       vs, [dec(ax, e_abs)], sym, H_AXE, cs), t, None)], level=1 if i == 1 else 2, delay=45 if i == 1 else 75)
    # Objectif 5
    if forme != 'fact':
        n = 1 if forme == 'ax2c' else 2
        modele(PAR, 'O5%s-sommet-%d' % ('ab'[n - 1], n), "Calculer les coordonnées du sommet : cas %d" % n, desc, '1GEN-053',
               [(variation("La parabole qui représente la fonction $f(x)=%s$ a pour sommet $S(?\\,;?)$." % f,
                           vs, [dec(ax, e_abs), dec(ordo, e_ord)], sym + ["Le sommet est sur l'axe : " + image + '. Donc $S(' + ax + '\\,;' + ordo + ')$.'],
                           "Trouve d'abord l'axe de symétrie : le sommet est dessus.", cs), t, None)], level=n, delay=60 * n)
    # Objectif 7, « Me tester »
    nature = case('{{if:a>0|0|1}}', [err('{{if:a>0|1|0}}', 'Nature inversée', "Regarde le signe du coefficient de $x^2$ : la parabole est-elle tournée vers le haut ou vers le bas ?")])
    fin = ("Le coefficient de $x^2$ est {{if:a>0|positif : la parabole est tournée vers le haut, $f$ a un minimum"
           "|négatif : la parabole est tournée vers le bas, $f$ a un maximum}}.")
    modele(VARI, 'O7%s-extremum-%d' % ('bcd'[i - 1], i), "Calculer le maximum ou le minimum d'une fonction du second degré : cas %d" % i, desc, '1GEN-025',
           [(variation("La fonction $f(x)=%s$ admet :\n\n```choix\nmelanger: non\n- un minimum\n- un maximum\n```\n\n"
                       "Il est égal à $?$ et il est atteint en $x=?$." % f, vs, [nature, dec(ordo, e_ord), dec(ax, e_abs)],
                       [fin] + sym + ["Au sommet : " + image + '.'],
                       "Le maximum ou le minimum est l'ordonnée du sommet de la parabole.", cs), t, None)], level=1 if i == 1 else 2, delay=60 if i == 1 else 120)
    # Objectif 8
    if forme != 'ax2c':
        table = ("```variation\nvariable: x\ndomain: -inf, ?{{h}}, +inf\n\nvariation: f(x)\n  {{h}}: ?{{k}}, {{if:a>0|bottom|top}}\n"
                 "  -inf,{{h}}: ?flèche\n  {{h}},+inf: ?flèche\n```")
        corr = sym + [image[:-1] + '$. Le coefficient de $x^2$ est {{if:a>0|positif : $f$ est décroissante puis croissante|négatif : $f$ est croissante puis décroissante}}.',
                      "```variation\nvariable: x\ndomain: -inf, {{h}}, +inf\n\nvariation: f(x)\n  {{h}}: {{k}}, {{if:a>0|bottom|top}}\n```"]
        cases = [dec('', e_abs), case(''), dec('', e_ord), case('')]
        justes = [str(t['h']), '↘', '-18' if forme == 'fact' else '-13', '↗']
        n = 1 if forme == 'fact' else 2
        modele(VARI, 'O8%s-variations-%d' % ('bc'[n - 1], n), 'Dresser le tableau de variations : cas %d' % n, desc, '1GEN-054',
               [(variation('Complète le tableau de variations de la fonction $f(x)=%s$.\n\n' % f + table, vs, cases, corr,
                           'Trouve le sommet, puis le sens de la parabole.', cs), t, justes)], level=2, delay=120)
        if forme == 'dev':
            seconde = dec('{{eval:2*h}}', [err('{{eval:-2*h}}', 'Signe', "Attention au signe en résolvant l'équation du premier degré."),
                                          err('{{h}}', 'Axe', "C'est l'axe de symétrie : on demande d'abord la seconde solution.")])
            modele(VARI, 'O8a-variations-pas-a-pas', 'Dresser un tableau de variations pas à pas', 'Résoudre f(x) = f(0), puis le tableau.', '1GEN-054',
                   [(variation("Soit $f$ la fonction définie sur $\\mathbb{R}$ par $f(x)=%s$.\n\nLes solutions de l'équation $f(x)={{c}}$ sont $0$ et $?$.\n\n"
                               "Complète le tableau de variations de $f$.\n\n" % f + table, vs, [seconde] + cases, corr,
                               "Dans l'équation $f(x)={{c}}$, le terme constant disparaît : mets $x$ en facteur.", cs), t, ['6'] + justes)],
                   level=2, delay=150)

# =============================== VARIATIONS, MAXIMUM ET MINIMUM =================================
v = variation("```courbe\nx: -6 ; 6\ny: -7 ; 7\ngrille: 1 ; 1\nf(x) = {{a}}*(x-({{h}}))^2+({{k}})   bleu\ntaille: moyenne\n"
              "description: Parabole tournée vers {{if:a>0|le haut|le bas}}, dont le sommet a des coordonnées entières.\n```\n\n"
              "La fonction $f$ représentée par cette parabole admet :\n\n```choix\nmelanger: non\n- un minimum\n- un maximum\n```\n\n"
              "Il est égal à $?$ et il est atteint en $x=?$.",
              [var('a', '1|-1'), var('h', '-4..4'), var('k', '-5..5')],
              [case('{{if:a>0|0|1}}', [err('{{if:a>0|1|0}}', 'Nature inversée', "Le sommet est-il le point le plus haut ou le plus bas de la courbe ?")]),
               case('{{k}}', [err('{{h}}', 'Coordonnées échangées', "C'est une abscisse : la valeur de $f$ se lit sur l'axe des ordonnées.")]),
               case('{{h}}', [err('{{k}}', 'Coordonnées échangées', "C'est une ordonnée : la valeur de $x$ se lit sur l'axe des abscisses.")])],
              ["Le sommet $({{h}}\\,;{{k}})$ est le point le plus {{if:a>0|bas|haut}} de la courbe.",
               "$f$ a donc un {{if:a>0|minimum|maximum}}, égal à ${{k}}$, atteint en $x={{h}}$."],
              "Regarde le sommet de la parabole.", ['h != k', 'a*k <= 3'])
modele(VARI, 'O6a-extremum-lu', 'Lire le maximum ou le minimum sur une parabole', 'Nature, valeur, et où il est atteint.', '1GEN-025',
       [(v, dict(a=-1, h=2, k=4), None)], delay=45)

v = variation("Soit $f$ la fonction définie sur $\\mathbb{R}$ par $f(x)=" + FACT + "$.\n\nSa plus petite racine est $?$ et la plus grande est $?$.\n\n"
              "L'axe de symétrie de sa parabole a pour équation $x=?$.\n\nLe sommet a pour ordonnée $?$. C'est pour $f$ :\n\n"
              "```choix\nmelanger: non\n- un minimum\n- un maximum\n```", V_FACT,
              [dec('{{r}}', [err('{{s}}', 'Ordre', "C'est la plus grande des deux racines."),
                             err('{{eval:-r}}', 'Signe', "Attention au signe : cherche la valeur de $x$ qui annule la parenthèse.")]),
               dec('{{s}}', [err('{{r}}', 'Ordre', "C'est la plus petite des deux racines."),
                             err('{{eval:-s}}', 'Signe', "Attention au signe : cherche la valeur de $x$ qui annule la parenthèse.")]),
               dec('{{h}}', ABS_FACT), dec('{{k}}', ORD_FACT),
               case('{{if:a>0|0|1}}', [err('{{if:a>0|1|0}}', 'Nature inversée', "Regarde le signe du coefficient de $x^2$ : la parabole est-elle tournée vers le haut ou vers le bas ?")])],
              [SYM_FACT, 'Au sommet : ' + IMAGE_FACT + '.',
               "Le coefficient de $x^2$ est {{if:a>0|positif : la parabole est tournée vers le haut, c'est un minimum|négatif : la parabole est tournée vers le bas, c'est un maximum}}."],
              "Une racine annule l'une des parenthèses. Le sommet est sur l'axe, au milieu des racines.", C_FACT + ['r*s != d^2', 'r*s != -d^2'])
modele(VARI, 'O7a-extremum-pas-a-pas', 'Trouver le maximum ou le minimum pas à pas', 'Forme factorisée : racines, milieu, image, nature.', '1GEN-025',
       [(v, dict(a=2, h=1, d=3), None)], level=2, delay=150)

# Objectif 9 : `pr` = bout le plus proche de l'axe, `lo` = bout le plus éloigné ; o = 1 ou −1 dit de quel côté.
BOUTS = [var('m', 'eval:min(pr,lo)'), var('n', 'eval:max(pr,lo)'), var('vp', 'eval:k+a*b^2'), var('vl', 'eval:k+a*g^2')]
E_BORNES = "Compare toutes les valeurs possibles : celle du sommet et celles des deux bornes de l'intervalle."
E_ECHANGE = "Tu as échangé le maximum et le minimum."


def cases_extremes(maxi, mini, trois):
    """`maxi`, `mini` : (valeur, abscisse) pour a > 0, échangés pour a < 0 ; `trois` : l'autre candidat."""
    def si(x, y):
        return '{{if:a>0|{{%s}}|{{%s}}}}' % (x, y)
    val = [si(maxi[0], mini[0]), si(mini[0], maxi[0])]
    absc = [si(maxi[1], mini[1]), si(mini[1], maxi[1])]
    sortie = []
    for i in (0, 1):
        for liste, autre in ((val, trois[0]), (absc, trois[1])):
            sortie.append(dec(liste[i], [err(liste[1 - i], 'Maximum et minimum échangés', E_ECHANGE),
                                         err('{{%s}}' % autre, trois[2], trois[3])]))
    return sortie


PHRASE = ("Son maximum est $?$, atteint en $x=?$.\n\nSon minimum est $?$, atteint en $x=?$.")
DANS = [var('a', '1..2;±'), var('h', '-3..3'), var('o', '1|-1'), var('b', '1..2'), var('j', '1..2'), var('g', 'eval:b+j')]
v = variation("Voici le tableau de variations d'une fonction $f$ du second degré, définie sur $\\left[{{m}}\\,;{{n}}\\right]$.\n\n"
              "```variation\nvariable: x\ndomain: {{m}}, {{h}}, {{n}}\n\nvariation: f(x)\n  {{m}}: {{vm}}, {{if:a>0|top|bottom}}\n"
              "  {{h}}: {{k}}, {{if:a>0|bottom|top}}\n  {{n}}: {{vn}}, {{if:a>0|top|bottom}}\n```\n\n" + PHRASE,
              DANS + [var('k', '-6..6'), var('pr', 'eval:h-o*b'), var('lo', 'eval:h+o*g')] + BOUTS
              + [var('vm', 'eval:k+a*(m-h)^2'), var('vn', 'eval:k+a*(n-h)^2')],
              cases_extremes(('vl', 'lo'), ('k', 'h'), ('vp', 'pr', 'Mauvaise borne', E_BORNES)),
              ["Le sommet donne le {{if:a>0|minimum|maximum}} : ${{k}}$, atteint en $x={{h}}$.",
               "L'autre est à une borne : on compare $f({{m}})={{vm}}$ et $f({{n}})={{vn}}$. Le {{if:a>0|maximum|minimum}} est ${{vl}}$, atteint en $x={{lo}}$."],
              "Lis les trois valeurs de $f$ du tableau : la plus grande et la plus petite.")
modele(VARI, 'O9a-intervalle-tableau-donne', 'Maximum et minimum sur un intervalle, tableau donné', 'Lire les valeurs du tableau de variations.', '1GEN-054',
       [(v, dict(a=2, h=1, o=1, b=1, j=1, k=-3), None)], delay=75)

SUR = "La fonction $f$ est définie sur $\\left[{{m}}\\,;{{n}}\\right]$ par $f(x)=" + FACT + "$.\n\n" + PHRASE
FA = [var('d', '1..3'), var('r', 'eval:h-d'), var('s', 'eval:h+d'), var('k', 'eval:-a*d^2')]
VAL = '$f({{m}})={{eval:a*(m-r)*(m-s)}}$ et $f({{n}})={{eval:a*(n-r)*(n-s)}}$'
H9 = "Où est le sommet : dans l'intervalle, ou en dehors ?"
v = variation(SUR, DANS + FA + [var('pr', 'eval:h-o*b'), var('lo', 'eval:h+o*g')] + BOUTS,
              cases_extremes(('vl', 'lo'), ('k', 'h'), ('vp', 'pr', 'Mauvaise borne', E_BORNES)),
              ["Les racines sont ${{r}}$ et ${{s}}$ : le sommet a pour abscisse ${{h}}$, dans l'intervalle, et " + IMAGE_FACT + '.',
               "La parabole est tournée vers {{if:a>0|le haut : le minimum est au sommet|le bas : le maximum est au sommet}}, ${{k}}$ en $x={{h}}$.",
               "On compare les bornes : " + VAL + ". Le {{if:a>0|maximum|minimum}} est ${{vl}}$, atteint en $x={{lo}}$."],
              H9, ['r != 0', 's != 0'])
modele(VARI, 'O9b-intervalle-1', "Calculer le maximum et le minimum sur un intervalle : cas 1", "Sommet dans l'intervalle.", '1GEN-054',
       [(v, dict(a=2, h=1, o=1, b=1, j=1, d=2), None)], level=3, delay=180)
E_HORS = "Le sommet n'est pas dans l'intervalle : sa valeur n'est pas atteinte."
v = variation(SUR, DANS + FA + [var('pr', 'eval:h+o*b'), var('lo', 'eval:h+o*g')] + BOUTS,
              cases_extremes(('vl', 'lo'), ('vp', 'pr'), ('k', 'h', 'Sommet hors de l\'intervalle', E_HORS)),
              ["Les racines sont ${{r}}$ et ${{s}}$ : le sommet a pour abscisse ${{h}}$, hors de l'intervalle.",
               "Sur $\\left[{{m}}\\,;{{n}}\\right]$, $f$ est donc toujours {{if:a*o>0|croissante|décroissante}} : le maximum et le minimum sont aux bornes.",
               VAL + "."],
              H9, ['r != 0', 's != 0'])
modele(VARI, 'O9c-intervalle-2', "Calculer le maximum et le minimum sur un intervalle : cas 2", "Sommet hors de l'intervalle.", '1GEN-054',
       [(v, dict(a=2, h=1, o=1, b=1, j=1, d=2), None)], level=3, delay=180)

# =============================== RACINES ET SIGNE ===============================================
V_RS = [var('a', '1..3;±'), var('r', '-6..5'), var('s', '-5..6')]
C_RS = ['r < s', 'r != 0', 's != 0', 'r != -s']
TAB = ("```variation\nvariable: x\ndomain: -inf, %s{{%s}}, %s{{%s}}, +inf\n\nsign: P(x)\n  -inf,{{%s}}: %s{{if:%s>0|+|-}}\n  {{%s}}: %sz\n"
       "  {{%s}},{{%s}}: %s{{if:%s>0|-|+}}\n  {{%s}}: %sz\n  {{%s}},+inf: %s{{if:%s>0|+|-}}\n```")


def tab(q, r='r', s='s', a='a'):
    return TAB % (q, r, q, s, r, q, a, r, q, r, s, q, a, s, q, s, q, a)


ENTRE_O, ENTRE_F = ']{{r}};{{s}}[', '[{{r}};{{s}}]'
HORS_O, HORS_F = ']-\\infty;{{r}}[\\cup]{{s}};+\\infty[', ']-\\infty;{{r}}]\\cup[{{s}};+\\infty['
E_REGION = "L'expression est du signe du coefficient de $x^2$ à l'extérieur des racines, du signe contraire entre elles."
E_STRICT, E_LARGE = "L'inégalité est stricte : les racines ne sont pas solutions.", "L'inégalité est large : les racines sont solutions."
E_RAC = "Attention au signe des racines : cherche ce qui annule chaque parenthèse."
REGLE = ("Les racines sont ${{r}}$ et ${{s}}$. Le coefficient de $x^2$ est {{if:a>0|positif|négatif}} : $P(x)$ est {{if:a>0|positif|négatif}} "
         "à l'extérieur des racines, {{if:a>0|négatif|positif}} entre elles.")
S_ENTRE_F, S_HORS_O = '$S=\\left[{{r}}\\,;{{s}}\\right]$', '$S=\\left]-\\infty\\,;{{r}}\\right[\\cup\\left]{{s}}\\,;+\\infty\\right[$'
v = variation("On veut résoudre l'inéquation $P(x)<0$, avec $P(x)=" + FACT + "$.\n\nComplète le tableau de signes de $P(x)$.\n\n" + tab('?')
              + "\n\nL'ensemble des solutions est $S=?$.", V_RS,
              [dec('', [err('{{s}}', 'Ordre des racines', "Les valeurs de $x$ se rangent dans l'ordre croissant : la plus petite racine d'abord."),
                        err('{{eval:-r}}', 'Signe', E_RAC)]),
               dec('', [err('{{r}}', 'Ordre des racines', "Les valeurs de $x$ se rangent dans l'ordre croissant : la plus petite racine d'abord."),
                        err('{{eval:-s}}', 'Signe', E_RAC)])] + [case('') for _ in range(5)]
              + [intervalles('{{if:a>0|%s|%s}}' % (ENTRE_O, HORS_O),
                             [err('{{if:a>0|%s|%s}}' % (HORS_O, ENTRE_O), 'Mauvaise zone', "Lis le tableau : on garde les valeurs de $x$ où il y a un signe moins."),
                              err('{{if:a>0|%s|%s}}' % (ENTRE_F, HORS_F), 'Racines incluses', E_STRICT)])],
              [REGLE, tab(''), "On garde les intervalles où il y a un signe $-$, sans les racines car l'inégalité est stricte.",
               '{{if:a>0|$S=\\left]{{r}}\\,;{{s}}\\right[$|' + S_HORS_O + '}}'],
              "Cherche les racines, puis le signe du coefficient de $x^2$. La réponse se lit dans la dernière ligne du tableau.", C_RS)
modele(SIG, 'O15a-inequation-pas-a-pas', 'Résoudre une inéquation du second degré pas à pas', 'Racines, tableau de signes, solutions.', '1GEN-055',
       [(v, dict(a=2, r=-1, s=3), ['-1', '3', '+', 'z', '-', 'z', '+', ']-1;3['])], level=2, delay=180)

H15 = "Cherche les racines, puis dresse le tableau de signes."


def ineq(nom, titre, desc, morceaux):
    modele(SIG, nom, titre, desc, '1GEN-055', morceaux, consigne='Résous.', level=2, delay=120)


def deux_sens(op_pos, op_neg, juste, region, crochets, message, conclusion):
    """Même zone de solutions pour a > 0 (`op_pos`) et a < 0 (`op_neg`)."""
    opp = juste.replace('{{r}}', '@').replace('{{s}}', '{{eval:-r}}').replace('@', '{{eval:-s}}')
    sortie = []
    for op, signe, essai in ((op_pos, '1..3', dict(a=2, r=-1, s=3)), (op_neg, '-3..-1', dict(a=-2, r=-4, s=1))):
        sortie.append((variation('$' + FACT + op + '0$\n\n$S=?$', [var('a', signe)] + V_RS[1:],
                                 [intervalles(juste, [err(region, 'Mauvaise zone', E_REGION), err(crochets, 'Crochets', message),
                                                      err(opp, 'Signe des racines', E_RAC)])],
                                 ['On note $P(x)$ le membre de gauche. ' + REGLE, tab(''), message + ' ' + conclusion], H15, C_RS), essai, None))
    return sortie


ineq('O15b-inequation-1', "Résoudre une inéquation sous forme factorisée : cas 1", "Solutions à l'extérieur, inégalité stricte.",
     deux_sens('>', '<', HORS_O, ENTRE_O, HORS_F, E_STRICT, S_HORS_O + '.'))
ineq('O15c-inequation-2', "Résoudre une inéquation sous forme factorisée : cas 2", "Solutions entre les racines, inégalité large.",
     deux_sens('\\leqslant', '\\geqslant', ENTRE_F, HORS_F, ENTRE_O, E_LARGE, S_ENTRE_F + '.'))
UX = coef('k') + '({{u}}-x)(x{{eval:v;+}})'
V_UX = [var('k', '1..3;±'), var('u', '1..6'), var('v', '1..6'), var('r', 'eval:-v'), var('s', 'eval:u'), var('a', 'eval:-k')]
E_UX = "Développe le terme en $x^2$ : le $-x$ de la première parenthèse change le signe."
JOLI = {ENTRE_O: '$S=\\left]{{r}}\\,;{{s}}\\right[$', ENTRE_F: S_ENTRE_F, HORS_O: S_HORS_O,
        HORS_F: '$S=\\left]-\\infty\\,;{{r}}\\right]\\cup\\left[{{s}}\\,;+\\infty\\right[$'}
morceaux = []
for op, bons, faux, croc, mess in (('>', (ENTRE_O, HORS_O), (HORS_O, ENTRE_O), (ENTRE_F, HORS_F), E_STRICT),
                                   ('\\leqslant', (HORS_F, ENTRE_F), (ENTRE_F, HORS_F), (HORS_O, ENTRE_O), E_LARGE)):
    si = '{{if:k>0|%s|%s}}'
    morceaux.append((variation('$' + UX + op + '0$\n\n$S=?$', V_UX,
                               [intervalles(si % bons, [err(si % faux, 'Signe du coefficient', E_UX), err(si % croc, 'Crochets', mess)])],
                               ["On note $P(x)$ le membre de gauche. En développant, le terme en $x^2$ est ${{a}}x^2$. ".replace('{{a}}', coef('a')) + REGLE, tab(''),
                                mess + ' On lit les solutions dans le tableau : ' + si % tuple(JOLI[z] for z in bons) + '.'],
                               H15, ['u != v']), dict(k=2, u=3, v=1), None))
ineq('O15d-inequation-3', "Résoudre une inéquation sous forme factorisée : cas 3", 'Facteur u − x.', morceaux)

# =============================== PROBLÈMES ======================================================
v1 = variation("Un musée est ouvert de ${{u}}$ h à ${{w}}$ h. Le nombre de visiteurs présents à l'heure $t$ est modélisé par $N(t)=-{{a}}(t-{{u}})(t-{{w}})$, "
               "pour $t\\in\\left[{{u}}\\,;{{w}}\\right]$.\n\nIl y a le plus de visiteurs à $?$ h ; ils sont alors $?$.",
               [var('a', '3..8'), var('u', '8..10'), var('l', '3..5'), var('w', 'eval:u+2*l'), var('h', 'eval:u+l')],
               [dec('{{h}}', [err('{{l}}', 'Demi-durée', "C'est la moitié de la durée d'ouverture : ajoute l'heure d'ouverture."),
                              err('{{w}}', 'Racine', "À cette heure, le musée ferme : il n'y a plus de visiteurs."),
                              err('{{eval:u+w}}', 'Division par 2 oubliée', "Tu as additionné les racines sans diviser par $2$.")]),
                dec('{{eval:a*l^2}}', [err('{{eval:l^2}}', 'Coefficient oublié', "Tu as oublié le nombre placé devant les parenthèses."),
                                       err('{{eval:-a*l^2}}', 'Signe', "Un nombre de visiteurs est positif : vérifie les signes du produit.")])],
               ["$N(t)=0$ pour $t={{u}}$ ou $t={{w}}$. La parabole est tournée vers le bas : le maximum est atteint au milieu, $t=\\dfrac{ {{u}}+{{w}} }{2}={{h}}$.",
                "$N({{h}})=-{{a}}\\times{{l}}\\times(-{{l}})={{eval:a*l^2}}$ visiteurs."],
               "Quand n'y a-t-il aucun visiteur ? Le maximum est au milieu de ces deux heures.")
v2 = variation("Avec ${{eval:4*c}}$ m de clôture, on entoure un terrain rectangulaire. Si un côté mesure $x$ mètres, l'aire du terrain, en $\\unit{m^2}$, est "
               "$A(x)=x({{eval:2*c}}-x)$, pour $x\\in\\left[0\\,;{{eval:2*c}}\\right]$.\n\nL'aire est maximale pour $x=?$ ; elle vaut alors $?~\\unit{m^2}$.",
               [var('c', '5..15')],
               [dec('{{c}}', [err('{{eval:2*c}}', 'Racine', "Pour cette valeur, l'aire est nulle : le maximum est au milieu des racines."),
                              err('0', 'Racine nulle', "Pour cette valeur, l'aire est nulle : le maximum est au milieu des racines.")]),
                dec('{{eval:c^2}}', [err('{{eval:2*c^2}}', 'Parenthèse mal calculée', "Remplace aussi $x$ dans la parenthèse."),
                                     err('0', 'Aire nulle', "Une aire maximale n'est pas nulle : calcule l'image du milieu des racines.")])],
               ["$A(x)=0$ pour $x=0$ ou $x={{eval:2*c}}$. La parabole est tournée vers le bas : le maximum est atteint au milieu, $x={{c}}$.",
                "$A({{c}})={{c}}\\times({{eval:2*c}}-{{c}})={{eval:c^2}}$ : l'aire maximale est ${{eval:c^2}}~\\unit{m^2}$, le terrain est alors un carré."],
               "Pour quelles valeurs de $x$ l'aire est-elle nulle ? Le maximum est au milieu.")
modele(PB, 'O17a-maximum-1', "Trouver le maximum d'une grandeur : cas 1", 'Expression factorisée.', '1GEN-053',
       [(v1, dict(a=4, u=9, l=5), None), (v2, dict(c=7), None)], level=2, delay=120)
v1 = variation("Une fusée à eau est lancée vers le haut depuis une plateforme. Sa hauteur, en mètres, au bout de $t$ secondes est $h(t)=-5t^2+{{eval:10*m}}t+{{c}}$, "
               "tant qu'elle n'a pas touché le sol.\n\nLa fusée est au plus haut au bout de $?$ s, à une hauteur de $?$ m.",
               [var('m', '1..4'), var('c', '1..9')],
               [dec('{{m}}', [err('{{eval:2*m}}', 'Milieu oublié', "À cet instant, la fusée est revenue à sa hauteur de départ : elle est au plus haut à mi-chemin."),
                              err('{{eval:10*m}}', 'Coefficient de t', "C'est le coefficient de $t$ : cherche deux instants où la hauteur est la même.")]),
                dec('{{eval:5*m^2+c}}', [err('{{c}}', 'Hauteur de départ', "C'est la hauteur de départ : calcule la hauteur à l'instant trouvé."),
                                         err('{{eval:5*m^2}}', 'Terme constant oublié', "Tu as oublié la hauteur de la plateforme."),
                                         err('{{eval:15*m^2+c}}', 'Signe de t²', "Le terme en $t^2$ est négatif : vérifie ton calcul.")])],
               ["$h(0)={{c}}$. On résout $h(t)={{c}}$ : $-5t^2+{{eval:10*m}}t=0$, soit $-5t(t-{{eval:2*m}})=0$, donc $t=0$ ou $t={{eval:2*m}}$.",
                "La hauteur est la même à ces deux instants, et la parabole est tournée vers le bas : la fusée est au plus haut au milieu, $t={{m}}$.",
                "$h({{m}})=-{{eval:5*m^2}}+{{eval:10*m^2}}+{{c}}={{eval:5*m^2+c}}$ m."],
               "À quel autre instant la fusée est-elle à la même hauteur qu'au départ ?", ['m != c'])
v2 = variation("Un artisan fabrique et vend $x$ objets par jour. Son bénéfice, en euros, est $B(x)=-{{a}}x^2+{{eval:2*a*m}}x-{{c}}$.\n\n"
               "Le bénéfice est maximal pour $x=?$ ; il vaut alors $?$ euros.",
               [var('a', '2..5'), var('m', '5..12'), var('j', '1..4'), var('c', 'eval:10*j')],
               [dec('{{m}}', [err('{{eval:2*m}}', 'Milieu oublié', "C'est l'autre nombre qui a la même image que $0$ : le maximum est au milieu de $0$ et de ce nombre."),
                              err('{{eval:2*a*m}}', 'Coefficient de x', "C'est le coefficient de $x$ : cherche deux valeurs de $x$ qui ont la même image.")]),
                dec('{{eval:a*m^2-c}}', [err('{{eval:a*m^2}}', 'Terme constant oublié', "Tu as oublié de retrancher le terme constant."),
                                         err('{{eval:a*m^2+c}}', 'Signe du terme constant', "Attention au signe du terme constant."),
                                         err('{{eval:-c}}', 'Image de 0', "C'est le bénéfice sans aucun objet : calcule l'image de la valeur trouvée.")])],
               ["$B(0)=-{{c}}$. On résout $B(x)=-{{c}}$ : $-{{a}}x^2+{{eval:2*a*m}}x=0$, soit $-{{a}}x(x-{{eval:2*m}})=0$, donc $x=0$ ou $x={{eval:2*m}}$.",
                "La parabole est tournée vers le bas : le maximum est atteint au milieu, $x={{m}}$.",
                "$B({{m}})=-{{eval:a*m^2}}+{{eval:2*a*m^2}}-{{c}}={{eval:a*m^2-c}}$ euros."],
               "Résous $B(x)=B(0)$ : le maximum est au milieu des deux solutions.")
modele(PB, 'O17b-maximum-2', "Trouver le maximum d'une grandeur : cas 2", 'Expression développée.', '1GEN-053',
       [(v1, dict(m=2, c=5), None), (v2, dict(a=2, m=10, j=3), None)], level=3, delay=180)

E_ETUDE = "Garde seulement les valeurs de l'intervalle d'étude."
v1 = variation("Une association vend ses billets de spectacle $x$ euros, avec $x\\in\\left[0\\,;20\\right]$. Son gain, en euros, est $G(x)=-{{k}}(x-{{u}})(x-{{w}})$.\n\n"
               "L'association gagne de l'argent, $G(x)>0$, pour $x$ dans l'ensemble $S=?$.",
               [var('k', '2..9'), var('u', '2..7'), var('w', '10..18')],
               [intervalles(']{{u}};{{w}}[', [err('[0;{{u}}[\\cup]{{w}};20]', 'Mauvaise zone', "Le coefficient de $x^2$ est négatif : le gain est positif entre les racines."),
                                              err('[{{u}};{{w}}]', 'Racines incluses', E_STRICT),
                                              err(']{{u}};20]', 'Seconde racine oubliée', "Le gain s'annule une seconde fois : cherche les deux racines.")])],
               ["$G(x)=0$ pour $x={{u}}$ ou $x={{w}}$. Le coefficient de $x^2$ est négatif : $G(x)$ est positif entre les racines.",
                "Les deux racines sont dans $\\left[0\\,;20\\right]$ : $S=\\left]{{u}}\\,;{{w}}\\right[$."],
               "Cherche les racines, puis le signe du coefficient de $x^2$.")
v2 = variation("Une nuit d'hiver, la température en degrés, $t$ heures après minuit, est modélisée par $T(t)=(t-{{u}})(t-{{w}})$, pour $t\\in\\left[0\\,;8\\right]$.\n\n"
               "La température est positive, $T(t)>0$, pour $t$ dans l'ensemble $S=?$.",
               [var('u', '1..3'), var('w', '5..7')],
               [intervalles('[0;{{u}}[\\cup]{{w}};8]', [err(']{{u}};{{w}}[', 'Mauvaise zone', "Le coefficient de $t^2$ est positif : la température est négative entre les racines."),
                                                       err(']-\\infty;{{u}}[\\cup]{{w}};+\\infty[', "Hors de l'intervalle d'étude", E_ETUDE),
                                                       err('[0;{{u}}]\\cup[{{w}};8]', 'Racines incluses', E_STRICT)])],
               ["$T(t)=0$ pour $t={{u}}$ ou $t={{w}}$. Le coefficient de $t^2$ est positif : $T(t)$ est positif à l'extérieur des racines.",
                "Dans l'intervalle $\\left[0\\,;8\\right]$ : $S=\\left[0\\,;{{u}}\\right[\\cup\\left]{{w}}\\,;8\\right]$."],
               "Cherche les racines, puis le signe du coefficient de $t^2$. Reste dans l'intervalle d'étude.")
modele(PB, 'O18a-positive-1', 'Trouver quand une grandeur est positive : cas 1', "Deux racines dans l'intervalle d'étude.", '1GEN-027',
       [(v1, dict(k=3, u=4, w=12), None), (v2, dict(u=2, w=6), None)], level=2, delay=120, noeud=SIGNE)


def une_racine(enonce, f, phrase, x, coefs, raison):
    return variation(enonce + " $" + f + "$, pour $%s\\in\\left[0\\,;10\\right]$.\n\n" % x + phrase + " $S=?$.",
                     coefs + [var('u', '1..4'), var('w', '5..9')],
                     [intervalles('[0;{{w}}[', [err(']-{{u}};{{w}}[', "Hors de l'intervalle d'étude", E_ETUDE),
                                                err(']{{w}};10]', 'Mauvaise zone', "Le coefficient de $%s^2$ est négatif : l'expression est positive entre les racines." % x),
                                                err(']0;{{w}}[', '0 exclu', "En $0$, la grandeur n'est pas nulle : $0$ est une solution."),
                                                err('[0;{{w}}]', 'Racine incluse', "L'inégalité est stricte : la racine n'est pas une solution.")])],
                     ["L'expression s'annule pour $%s=-{{u}}$ ou $%s={{w}}$. Le coefficient de $%s^2$ est négatif : elle est positive entre ces racines." % (x, x, x),
                      "$-{{u}}$ n'est pas dans $\\left[0\\,;10\\right]$ : on part de zéro. Donc $S=\\left[0\\,;{{w}}\\right[$. " + raison],
                     "Cherche les racines, puis garde seulement ce qui est dans l'intervalle d'étude.")


v1 = une_racine("On vide un bassin. Le volume d'eau, en $\\unit{m^3}$, au bout de $t$ heures est modélisé par", 'V(t)=-{{k}}(t+{{u}})(t-{{w}})',
                "Il reste de l'eau dans le bassin, $V(t)>0$, pour $t$ dans l'ensemble", 't', [var('k', '2..6')], 'Le bassin est vide au bout de ${{w}}$ h.')
v2 = une_racine("Un objet est lancé vers le haut depuis le bord d'une falaise. Sa hauteur au-dessus de la mer, en mètres, au bout de $t$ secondes est modélisée par",
                'h(t)=-5(t+{{u}})(t-{{w}})', "L'objet est au-dessus de la mer, $h(t)>0$, pour $t$ dans l'ensemble", 't', [], "L'objet touche l'eau au bout de ${{w}}$ s.")
modele(PB, 'O18b-positive-2', 'Trouver quand une grandeur est positive : cas 2', "Une racine négative, hors de l'intervalle d'étude.", '1GEN-027',
       [(v1, dict(k=3, u=2, w=7), None), (v2, dict(u=1, w=6), None)], level=2, delay=120, noeud=SIGNE)

v = variation("La voûte d'un tunnel est modélisée, en mètres, par la parabole de $f(x)=-\\dfrac{1}{ {{q}} }(x+{{u}})(x-{{w}})$. L'axe des abscisses représente le sol.\n\n"
              "Au sol, le tunnel mesure $?$ m de large. Sa hauteur maximale est de $?$ m.",
              [var('q', '2|4'), var('l', '4|6|8'), var('m', '1..3;±'), var('u', 'eval:l-m'), var('w', 'eval:l+m')],
              [dec('{{eval:2*l}}', [err('{{eval:w-u}}', 'Signe de la racine', "La première parenthèse s'annule pour une valeur négative de $x$ : la largeur est l'écart entre les racines."),
                                    err('{{w}}', 'Une seule racine', "Le tunnel commence avant $0$ : la largeur est l'écart entre les deux racines."),
                                    err('{{l}}', 'Demi-largeur', "C'est la moitié de la largeur : prends l'écart entre les deux racines.")]),
               dec('{{eval:l^2/q}}', [err('{{eval:l^2}}', 'Coefficient oublié', "Tu as oublié la fraction placée devant les parenthèses."),
                                      err('{{eval:u*w/q}}', 'Hauteur en 0', "C'est la hauteur en $0$ : le sommet est au milieu des racines.")])],
              ["$f(x)=0$ pour $x=-{{u}}$ ou $x={{w}}$. Largeur : ${{w}}-(-{{u}})={{eval:2*l}}$ m.",
               "Le sommet est au milieu, $x={{m}}$. $f({{m}})=-\\dfrac{1}{ {{q}} }\\times{{l}}\\times(-{{l}})={{eval:l^2/q}}$ m."],
              "Au sol, la hauteur est nulle. Le point le plus haut est au milieu.", ['l^2 <= 18*q', 'w - u != l'])
modele(PB, 'O19a-largeur-hauteur-1', "Calculer sur une arche ou un pont : cas 1", 'Forme factorisée : largeur et hauteur.', '1GEN-024',
       [(v, dict(q=2, l=4, m=1), None)], level=2, delay=120)
v = variation("Le câble d'un pont suspendu est modélisé, en mètres, par la parabole de $f(x)=\\dfrac{x^2}{100}+{{c}}$, où $f(x)$ est la hauteur du câble au-dessus de la route. "
              "Le milieu du pont est en $x=0$, et ses deux pylônes, placés de façon symétrique, sont à ${{eval:20*q}}$ m l'un de l'autre.\n\n"
              "Au milieu du pont, le câble est à $?$ m de la route. En haut d'un pylône, il est à $?$ m de la route.",
              [var('q', '3..6'), var('c', '3..15')],
              [dec('{{c}}', [err('0', 'Sommet en 0', "Au milieu du pont, il reste le terme constant."),
                             err('100', 'Dénominateur', "C'est le dénominateur de la fraction : calcule plutôt l'image de $0$.")]),
               dec('{{eval:q^2+c}}', [err('{{eval:4*q^2+c}}', 'Distance non partagée', "C'est la distance entre les deux pylônes : chacun est deux fois plus près du milieu."),
                                        err('{{eval:q^2}}', 'Terme constant oublié', "Tu as oublié d'ajouter le terme constant."),
                                        err('{{eval:20*q+c}}', 'Double au lieu du carré', "La distance est élevée au carré, pas multipliée par $2$.")])],
              ["$f(0)={{c}}$ : au milieu, le câble est à ${{c}}$ m de la route.",
               "Chaque pylône est à ${{eval:20*q}}\\div2={{eval:10*q}}$ m du milieu.",
               "$f({{eval:10*q}})=\\dfrac{ {{eval:10*q}}^2}{100}+{{c}}={{eval:q^2}}+{{c}}={{eval:q^2+c}}$ m."],
              "Quelle est l'abscisse d'un pylône, si le milieu du pont est en $0$ ?")
modele(PB, 'O19b-largeur-hauteur-2', "Calculer sur une arche ou un pont : cas 2", 'ax² + c : hauteurs au milieu et à une distance donnée.', '1GEN-024',
       [(v, dict(q=4, c=5), None)], level=2, delay=120)
