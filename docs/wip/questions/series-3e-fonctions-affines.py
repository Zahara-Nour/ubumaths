"""Écrit les 11 modèles neufs du chantier series-3e-fonctions-affines (3e, « Lire une droite : les
fonctions affines ») dans scripts/questions/3-series-fonctions-affines/.

Phase 0 validée par David le 2026-12-15 : docs/wip/series-3e-fonctions-affines-progress.md, section
« Lot des modèles : phase 0 », groupes A à C.

Formes (comme le lot series-3e-fonctions-lineaires) :
- Cours : marqueur « question de cours » (`options.courseQuestion`) ; vrai/faux en `melanger: non`
  (Vrai = 0, Faux = 1). Les cartes à retourner sont des modèles à part (`courseCard`).
- Méthodes : choix simple de la démarche (bonne proposition écrite en premier, index 0), sans calcul ;
  le piège de chaque option est expliqué dans la correction.
- Cases : nombre, trois erreurs prévues par case, vérifiées sur TOUS les tirages par `verifier` (refus
  d'écrire si une erreur vaut la bonne réponse sur un tirage).
Un coup de pouce par variation, qui ne donne jamais la réponse.

Rangement (arbre en prod, 2026-12-15) : 3-044, 3-066 (points sur la notion « Fonctions affines ») →
« expression et droite » ; 3-045, 3-067 → « coefficient directeur et ordonnée à l'origine ».

Usage : python3 docs/wip/questions/series-3e-fonctions-affines.py scripts/questions/3-series-fonctions-affines
"""
import itertools
import json
import os
import sys
from fractions import Fraction as F

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
PRIM = r'\textcolor{{{color:primary.0}}}'

N_EXPR = 'Fonctions > Fonctions affines > expression et droite'
N_COEF = 'Fonctions > Fonctions affines > coefficient directeur et ordonnée à l\'origine'


def c(contenu):
    return PRIM + '{' + contenu + '}'


def tex(x):
    """Réponse d'une spec : entier, décimal à virgule ou fraction."""
    x = F(x)
    if x.denominator == 1:
        return str(x.numerator)
    if (10 ** 6 * x).denominator == 1:
        s = format(float(x), '.6f').rstrip('0')
        return s.replace('.', '{,}')
    signe = '-' if x < 0 else ''
    return signe + '\\frac{' + str(abs(x.numerator)) + '}{' + str(x.denominator) + '}'


def spec(desc, vi, answers, status, variables=None, message=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def modele(title, noeud, point, level, variations, specs, description, cours=False,
           carte=False, delay=30):
    options = {}
    if cours:
        options['courseQuestion'] = True
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['3'], 'level': level, 'delay': delay,
         'status': 'draft'}
    if options:
        m['options'] = options
    m.update({'shared': {}, 'variations': variations, 'testSpecs': specs})
    return m


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def choix(enonce, bonne, autres, steps, hint):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps}, 'hint': hint}


def vrai_faux(affirmation, vrai, steps, hint):
    return {'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
            'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None):
    cs = {'expectedAnswer': attendue}
    if erreurs:
        cs['expectedErrors'] = erreurs
    return cs


def var(enonce, blanks, steps, hint, variables, conditions=None):
    """Variation à variables tirées : [(nom, expression)]."""
    return {'statement': enonce,
            'variables': [{'name': n, 'expression': e} for n, e in variables],
            'conditions': conditions or [], 'blanks': blanks,
            'correction': {'steps': steps}, 'hint': hint}


def specs_choix(vi, juste, erreurs):
    out = [spec(juste, vi, '0', 'correct')]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect'))
    return out


def specs_vf(vi, vrai):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct'),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect')]


def verifier(nom, tirages, juste, erreurs):
    """tirages : liste de dicts ; juste(t) ; erreurs : [(label, f(t))]. Refuse toute coïncidence avec
    la bonne réponse ; rend le nombre de doublons entre erreurs."""
    doublons = 0
    for t in tirages:
        valeurs = []
        for label, f in erreurs:
            v = F(f(t))
            if v == F(juste(t)):
                sys.exit(f'⛔ {nom} : « {label} » vaut la bonne réponse sur {t}')
            if v in valeurs:
                doublons += 1
            valeurs.append(v)
    print(f'  {nom} : {len(tirages)} tirages, {doublons} doublon(s) entre erreurs')


def produit(**plages):
    noms = list(plages)
    return [dict(zip(noms, vals)) for vals in itertools.product(*plages.values())]


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# =============================================================================================
# A. Expression d'une fonction affine (3-044, 3-066)
# =============================================================================================

ajouter('C1-cours-carte-fonction-affine', modele(
    'Cours : la fonction affine', N_EXPR, '3-044', 1,
    [carte_v('Qu\'est-ce qu\'une **fonction affine** ? Comment se représente-t-elle ?',
             [r'Une fonction **affine** est une fonction $f$ définie par $f(x)=ax+b$, où $a$ et $b$'
              r' sont deux nombres fixés. $a$ est le **coefficient directeur**, $b$ l\'**ordonnée à'
              r' l\'origine**.',
              r'Si $b=0$, $f(x)=ax$ : $f$ est **linéaire**. Si $a=0$, $f(x)=b$ : $f$ est'
              r' **constante**.',
              r'Pour calculer l\'image d\'un nombre, on le **multiplie par $a$**, puis on **ajoute'
              r' $b$**. Exemple avec $f(x)=3x-2$ : $f(4)=3\times 4-2=10$ et $f(0)=-2$.',
              r'Sa représentation graphique est une **droite**. Elle coupe l\'axe des ordonnées au'
              r' point $(0\,;\,b)$, car $f(0)=b$.'],
             'Affine : on multiplie par $a$, puis on ajoute $b$.')],
    [], 'Carte de cours : f(x) = ax + b, coefficient directeur et ordonnée à l\'origine, cas'
    ' linéaire et constant, image (exemple 3x − 2), droite qui coupe l\'axe des ordonnées en (0 ; b)',
    cours=True, carte=True))

H_C2 = ('Une fonction est affine quand on peut écrire $f(x)=ax+b$ : $x$ multiplié par un nombre fixé,'
        ' plus un nombre fixé.')
ajouter('C2-cours-vrai-faux-fonction-affine', modele(
    'Cours : vrai ou faux sur les fonctions affines', N_EXPR, '3-044', 1,
    [vrai_faux(r'La fonction $f$ définie par $f(x)=5-2x$ est affine.', True,
               [r'$5-2x=-2x+5$ : c\'est la forme $ax+b$ avec $a=-2$ et $b=5$.',
                r'L\'ordre d\'écriture ne compte pas : $f$ est affine.'], H_C2),
     vrai_faux(r'La fonction $g$ définie par $g(x)=x^2+1$ est affine.', False,
               [r'$x^2=x\times x$ : on ne multiplie pas $x$ par un nombre fixé.',
                r'$g$ n\'est pas affine (sa courbe n\'est pas une droite).'], H_C2),
     vrai_faux('Une fonction linéaire est une fonction affine.', True,
               [r'Une fonction linéaire s\'écrit $f(x)=ax$, c\'est-à-dire $f(x)=ax+0$.',
                r'C\'est une fonction affine, avec $b=0$.'], H_C2),
     vrai_faux(r'La fonction $h$ définie par $h(x)=\dfrac{3}{x}$ est affine.', False,
               [r'Dans $\dfrac{3}{x}$, on **divise** par $x$ : ce n\'est pas $x$ multiplié par un'
                r' nombre fixé.',
                r'$h$ n\'est pas affine.'], H_C2)],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, True) + specs_vf(3, False),
    'Vrai ou faux : 5 − 2x affine (vrai), x² + 1 (faux), linéaire est affine (vrai), 3/x (faux)',
    cours=True))

H_M1 = 'Une fonction affine s\'écrit $f(x)=ax+b$ : pense à ce que veulent dire $a$, $b$ et $f(x)$.'
ajouter('M1-methode-expression-fonction-affine', modele(
    'Méthode : expression d\'une fonction affine, que faire ?', N_EXPR, '3-044', 1,
    [choix(r'Pour savoir si la fonction $f$ définie par $f(x)=(x+3)^2-x^2$ est affine, que faut-il'
           r' faire ?',
           r'Développer et réduire $f(x)$, puis regarder si on obtient la forme $ax+b$',
           [r'Rien : elle n\'est pas affine, à cause du carré',
            r'Rien : elle est affine, car il y a des $x$',
            r'Regarder seulement s\'il y a un nombre seul'],
           [r'L\'écriture de départ peut tromper : il faut **développer et réduire**. Ici'
            r' $(x+3)^2-x^2=x^2+6x+9-x^2=6x+9$ : $f$ est affine.',
            r'Le carré disparaît en réduisant : on ne peut pas conclure sans calcul. Avoir des $x$ ou'
            r' un nombre seul ne suffit pas non plus.'], H_M1),
     choix(r'La fonction $f$ est définie par $f(x)=3x+1$. Pour savoir si le point $A(2\,;\,7)$ est'
           r' sur sa droite, que faut-il faire ?',
           r'Calculer $f(2)$ et comparer le résultat à $7$',
           [r'Calculer $f(7)$ et comparer le résultat à $2$',
            r'Résoudre l\'équation $3x+1=2$',
            r'Regarder si $2$ et $7$ apparaissent dans l\'expression'],
           [r'Le point $A(2\,;\,7)$ est sur la droite si l\'image de son **abscisse** $2$ est son'
            r' **ordonnée** $7$.',
            r'On calcule donc $f(2)$ : ici $f(2)=7$, le point est sur la droite. Calculer $f(7)$,'
            r' c\'est inverser abscisse et ordonnée.'], H_M1),
     choix(r'La fonction $f$ est définie par $f(x)=5-2x$. Quel est son coefficient directeur ?',
           r'$-2$, le nombre qui multiplie $x$, avec son signe',
           [r'$5$, le premier nombre écrit', r'$2$', r'$-5$'],
           [r'On écrit $f(x)=-2x+5$ : le coefficient directeur est le nombre qui **multiplie** $x$,'
            r' avec son signe : $a=-2$.',
            r'$5$ est l\'ordonnée à l\'origine $b$ : l\'ordre d\'écriture ne compte pas.'], H_M1)],
    specs_choix(0, 'développer et réduire', ['non à cause du carré', 'oui car des x', 'nombre seul'])
    + specs_choix(1, 'f(2) comparé à 7', ['f(7)', '3x + 1 = 2', 'nombres dans l\'expression'])
    + specs_choix(2, '−2', ['5', '2', '−5']),
    'Choisir la démarche sans calculer : (x + 3)² − x² affine ? → développer ; A(2 ; 7) sur la droite'
    ' ? → f(2) ; coefficient directeur de 5 − 2x → −2'))

# --- P1 : un tarif affine -------------------------------------------------------------------
H_P1 = ('Prix = partie fixe + prix d\'une unité × nombre d\'unités. Pour retrouver le nombre d\'unités,'
        ' enlève d\'abord la partie fixe.')
M_P1_ECH = ('Tu as échangé les deux nombres : c\'est le prix d\'une unité qu\'on multiplie par le'
            ' nombre d\'unités.')
M_P1_RESTE = 'Tu as trouvé le prix des unités seules : divise-le par le prix d\'une unité.'


def p1(enonce, fixe, a, msgs, variables, conditions, steps):
    """a : expression de a dans eval ; msgs : les quatre messages propres au contexte (partie fixe
    oubliée, comptée à chaque unité, oubliée avant de diviser, ajoutée)."""
    p = '(b+(' + a + ')*k)'
    blanks = [
        case('{{eval:b+(' + a + ')*n;d}}',
             [erreur('{{eval:(' + a + ')*n;d}}', msgs[0], fixe + ' oubliée'),
              erreur('{{eval:((' + a + ')+b)*n;d}}', msgs[1], fixe + ' à chaque unité'),
              erreur('{{eval:(' + a + ')+b*n;d}}', M_P1_ECH, 'a et b échangés')]),
        case('{{k}}',
             [erreur('{{eval:' + p + '/(' + a + ')}}', msgs[2], 'p ÷ a'),
              erreur('{{eval:(' + p + '+b)/(' + a + ')}}', msgs[3], '(p + b) ÷ a'),
              erreur('{{eval:(' + a + ')*k;d}}', M_P1_RESTE, 'p − b')])]
    return var(enonce, blanks, steps, H_P1, variables, conditions)


M_AB_0 = 'Tu as oublié l\'abonnement : on l\'ajoute au prix des séances.'
M_FOIS_0 = 'Tu as compté l\'abonnement pour chaque séance : il se paie une seule fois.'
M_AB_1 = 'Tu as oublié la prise en charge : on l\'ajoute au prix des kilomètres.'
M_FOIS_1 = 'Tu as compté la prise en charge pour chaque kilomètre : elle se paie une seule fois.'
M_DIV_0 = 'Tu as oublié d\'enlever l\'abonnement avant de diviser.'
M_AJ_0 = 'Tu as ajouté l\'abonnement : il faut l\'enlever du prix payé, puis diviser.'
M_DIV_1 = 'Tu as oublié d\'enlever la prise en charge avant de diviser.'
M_AJ_1 = 'Tu as ajouté la prise en charge : il faut l\'enlever du prix payé, puis diviser.'

E_P1_0 = (r'Une salle de sport fait payer un abonnement de ${{b}}$ € par mois, puis ${{a}}$ € par'
          r' séance. Le prix payé dans le mois, en euros, est la fonction affine $P$ du nombre $x$ de'
          r' séances : $P(x)={{a}}x+{{b}}$.' + '\n\n'
          r'Combien paie-t-on dans un mois avec ${{n}}$ séances ?' + '\n\n$?$ €\n\n'
          r'Un mois, on a payé ${{eval:b+a*k}}$ €. Combien de séances a-t-on faites ?'
          + '\n\n$?$ séances')
V_P1_0 = p1(E_P1_0, 'partie fixe', 'a', [M_AB_0, M_FOIS_0, M_DIV_0, M_AJ_0],
            [('a', '3..8'), ('b', '20|25|30|35|40'), ('n', '4..12'), ('k', '5..15')], ['k != n'],
            [r'$P({{n}})={{a}}\times {{n}}+{{b}}=' + c('{{eval:b+a*n}}') + r'$ € pour ${{n}}$'
             r' séances.',
             r'On cherche $x$ tel que ${{a}}x+{{b}}={{eval:b+a*k}}$. On enlève l\'abonnement :'
             r' ${{a}}x={{eval:b+a*k}}-{{b}}={{eval:a*k}}$.',
             r'Puis on divise par le prix d\'une séance : $x={{eval:a*k}}\div {{a}}=' + c('{{k}}')
             + r'$ séances.'])
E_P1_1 = (r'Un taxi fait payer une prise en charge de ${{b}}$ €, puis ${{eval:t/10;d}}$ € par'
          r' kilomètre. Le prix de la course, en euros, est la fonction affine $P$ de la distance $x$,'
          r' en km : $P(x)={{eval:t/10;d}}x+{{b}}$.' + '\n\n'
          r'Combien coûte une course de ${{n}}$ km ?' + '\n\n$?$ €\n\n'
          r'Une course a coûté ${{eval:b+t*k/10;d}}$ €. Quelle distance a-t-on parcourue ?'
          + '\n\n$?$ km')
V_P1_1 = p1(E_P1_1, 'partie fixe', 't/10', [M_AB_1, M_FOIS_1, M_DIV_1, M_AJ_1],
            [('t', '12..18'), ('b', '3..6'), ('n', '5..15'), ('k', '6..20')], ['k != n'],
            [r'$P({{n}})={{eval:t/10;d}}\times {{n}}+{{b}}=' + c('{{eval:b+t*n/10;d}}')
             + r'$ € pour ${{n}}$ km.',
             r'On cherche $x$ tel que ${{eval:t/10;d}}x+{{b}}={{eval:b+t*k/10;d}}$. On enlève la'
             r' prise en charge : ${{eval:t/10;d}}x={{eval:b+t*k/10;d}}-{{b}}={{eval:t*k/10;d}}$.',
             r'Puis on divise par le prix d\'un kilomètre : $x={{eval:t*k/10;d}}\div'
             r' {{eval:t/10;d}}=' + c('{{k}}') + r'$ km.'])


def p1_verif(nom, tir, a):
    verifier(nom + ' case 1', tir, lambda t: t['b'] + a(t) * t['n'],
             [('a n', lambda t: a(t) * t['n']), ('(a + b) n', lambda t: (a(t) + t['b']) * t['n']),
              ('a + b n', lambda t: a(t) + t['b'] * t['n'])])
    p = lambda t: t['b'] + a(t) * t['k']
    verifier(nom + ' case 2', tir, lambda t: t['k'],
             [('p ÷ a', lambda t: p(t) / a(t)), ('(p + b) ÷ a', lambda t: (p(t) + t['b']) / a(t)),
              ('p − b', lambda t: p(t) - t['b'])])


p1_verif('P1 v0', [t for t in produit(a=range(3, 9), b=[20, 25, 30, 35, 40], n=range(4, 13),
                                      k=range(5, 16)) if t['k'] != t['n']], lambda t: F(t['a']))
p1_verif('P1 v1', [t for t in produit(t=range(12, 19), b=range(3, 7), n=range(5, 16),
                                      k=range(6, 21)) if t['k'] != t['n']], lambda t: F(t['t'], 10))


V0 = {'a': 5, 'b': 30, 'n': 8, 'k': 10}
V1 = {'t': 15, 'b': 4, 'n': 10, 'k': 12}
S_P1 = [spec('v0 : juste', 0, ['70', '10'], 'correct', V0),
        spec('v0 : abonnement oublié', 0, ['40', '10'], 'incorrect', V0, M_AB_0),
        spec('v0 : abonnement à chaque séance', 0, ['280', '10'], 'incorrect', V0, M_FOIS_0),
        spec('v0 : a et b échangés', 0, ['245', '10'], 'incorrect', V0, M_P1_ECH),
        spec('v0 : p ÷ a', 0, ['70', '16'], 'incorrect', V0, M_DIV_0),
        spec('v0 : (p + b) ÷ a', 0, ['70', '22'], 'incorrect', V0, M_AJ_0),
        spec('v0 : p − b', 0, ['70', '50'], 'incorrect', V0, M_P1_RESTE),
        spec('v1 : juste', 1, ['19', '12'], 'correct', V1),
        spec('v1 : prise en charge oubliée', 1, ['15', '12'], 'incorrect', V1, M_AB_1),
        spec('v1 : prise en charge à chaque km', 1, ['55', '12'], 'incorrect', V1, M_FOIS_1),
        spec('v1 : a et b échangés', 1, ['41{,}5', '12'], 'incorrect', V1, M_P1_ECH),
        spec('v1 : p ÷ a', 1, ['19', tex(F(22) / F(3, 2))], 'incorrect', V1, M_DIV_1),
        spec('v1 : (p + b) ÷ a', 1, ['19', tex(F(26) / F(3, 2))], 'incorrect', V1, M_AJ_1),
        spec('v1 : p − b', 1, ['19', '18'], 'incorrect', V1, M_P1_RESTE)]
ajouter('P1-probleme-tarif-affine', modele(
    'Problème : un tarif affine, image et antécédent', N_EXPR, '3-066', 2, [V_P1_0, V_P1_1], S_P1,
    'Salle de sport (abonnement + prix par séance) ou taxi (prise en charge + prix au km) : un prix,'
    ' puis le nombre d\'unités pour un prix donné (erreurs : partie fixe oubliée ou comptée à chaque'
    ' unité, nombres échangés ; p ÷ a, (p + b) ÷ a, p − b)', delay=90))

# --- P2 : comparer deux tarifs --------------------------------------------------------------
H_P2 = 'Calcule le prix avec chaque tarif pour le même nombre d\'unités, puis compare.'


def p2(lieu, unite, unites, fixe, m_oubli, m_fois, m_somme, variables, conditions):
    enonce = (lieu + '\n\n'
              r'Combien paie-t-on avec le tarif B pour ${{n}}$ ' + unites + ' ?' + '\n\n$?$ €\n\n'
              r'Pour ${{n}}$ ' + unites + ', quel est le tarif le moins cher ?'
              + '\n\n```choix\nmelanger: non\n- Le tarif A\n- Le tarif B\n```')
    blanks = [case('{{eval:b+c*n}}',
                   [erreur('{{eval:c*n}}', m_oubli, fixe + ' oublié'),
                    erreur('{{eval:(b+c)*n}}', m_fois, fixe + ' à chaque unité'),
                    erreur('{{eval:b+c}}', m_somme, 'b + c')]),
              {'expectedAnswer': '{{if:a*n<b+c*n|0|1}}'}]
    steps = [r'Tarif B : ${{b}}+{{c}}\times {{n}}=' + c('{{eval:b+c*n}}') + r'$ €.',
             r'Tarif A : ${{a}}\times {{n}}={{eval:a*n}}$ €.',
             r'{{if:a*n<b+c*n|$' + '{{eval:a*n}}<{{eval:b+c*n}}' + r'$ : le tarif A est le moins'
             r' cher pour ${{n}}$ ' + unites + '.|$' + '{{eval:b+c*n}}<{{eval:a*n}}'
             + r'$ : le tarif B est le moins cher pour ${{n}}$ ' + unites + '.}}']
    return var(enonce, blanks, steps, H_P2, variables, conditions)


M_P2_OUBLI_0 = 'Tu as oublié l\'abonnement : on l\'ajoute au prix des entrées.'
M_P2_FOIS_0 = 'Tu as compté l\'abonnement pour chaque entrée : il se paie une seule fois.'
M_P2_SOMME_0 = 'Tu as compté une seule entrée : multiplie son prix par le nombre d\'entrées.'
M_P2_OUBLI_1 = 'Tu as oublié le forfait : on l\'ajoute au prix des heures.'
M_P2_FOIS_1 = 'Tu as compté le forfait pour chaque heure : il se paie une seule fois.'
M_P2_SOMME_1 = 'Tu as compté une seule heure : multiplie son prix par le nombre d\'heures.'
V_P2_0 = p2(r'Une piscine propose deux tarifs. Tarif A : ${{a}}$ € l\'entrée. Tarif B : un'
            r' abonnement de ${{b}}$ €, puis ${{c}}$ € l\'entrée.', 'entrée', 'entrées',
            'abonnement', M_P2_OUBLI_0, M_P2_FOIS_0, M_P2_SOMME_0,
            [('a', '5..8'), ('b', '20|25|30|40'), ('c', '2..4'), ('n', '3..15')], ['a*n != b+c*n'])
V_P2_1 = p2(r'Un loueur de vélos propose deux tarifs. Tarif A : ${{a}}$ € l\'heure. Tarif B : un'
            r' forfait de ${{b}}$ €, puis ${{c}}$ € l\'heure.', 'heure', 'heures',
            'forfait', M_P2_OUBLI_1, M_P2_FOIS_1, M_P2_SOMME_1,
            [('a', '4..6'), ('b', '10|12|15'), ('c', '1..2'), ('n', '2..10')], ['a*n != b+c*n'])
for nom, tir in [('P2 v0', produit(a=range(5, 9), b=[20, 25, 30, 40], c=range(2, 5), n=range(3, 16))),
                 ('P2 v1', produit(a=range(4, 7), b=[10, 12, 15], c=range(1, 3), n=range(2, 11)))]:
    tir = [t for t in tir if t['a'] * t['n'] != t['b'] + t['c'] * t['n']]
    verifier(nom, tir, lambda t: t['b'] + t['c'] * t['n'],
             [('c n', lambda t: t['c'] * t['n']), ('(b + c) n', lambda t: (t['b'] + t['c']) * t['n']),
              ('b + c', lambda t: t['b'] + t['c'])])
    gagnants = {t['a'] * t['n'] < t['b'] + t['c'] * t['n'] for t in tir}
    assert gagnants == {True, False}, nom + ' : un seul tarif gagne sur tous les tirages'
W0 = {'a': 6, 'b': 30, 'c': 3, 'n': 8}
W0b = {'a': 6, 'b': 30, 'c': 3, 'n': 12}
W1 = {'a': 5, 'b': 12, 'c': 2, 'n': 3}
W1b = {'a': 5, 'b': 12, 'c': 2, 'n': 6}
S_P2 = [spec('v0 : n = 8, A moins cher', 0, ['54', '0'], 'correct', W0),
        spec('v0 : n = 8, B choisi', 0, ['54', '1'], 'incorrect', W0),
        spec('v0 : n = 12, B moins cher', 0, ['66', '1'], 'correct', W0b),
        spec('v0 : abonnement oublié', 0, ['24', '0'], 'incorrect', W0, M_P2_OUBLI_0),
        spec('v0 : abonnement à chaque entrée', 0, ['264', '0'], 'incorrect', W0, M_P2_FOIS_0),
        spec('v0 : une seule entrée', 0, ['33', '0'], 'incorrect', W0, M_P2_SOMME_0),
        spec('v1 : n = 3, A moins cher', 1, ['18', '0'], 'correct', W1),
        spec('v1 : n = 6, B moins cher', 1, ['24', '1'], 'correct', W1b),
        spec('v1 : n = 6, A choisi', 1, ['24', '0'], 'incorrect', W1b),
        spec('v1 : forfait oublié', 1, ['6', '0'], 'incorrect', W1, M_P2_OUBLI_1),
        spec('v1 : forfait à chaque heure', 1, ['42', '0'], 'incorrect', W1, M_P2_FOIS_1),
        spec('v1 : une seule heure', 1, ['14', '0'], 'incorrect', W1, M_P2_SOMME_1)]
ajouter('P2-probleme-comparer-deux-tarifs', modele(
    'Problème : comparer deux tarifs', N_EXPR, '3-066', 2, [V_P2_0, V_P2_1], S_P2,
    'Piscine ou location de vélos : prix avec le tarif affine B, puis le tarif le moins cher (choix)'
    ' face au tarif linéaire A (erreurs : partie fixe oubliée ou comptée à chaque unité, une seule'
    ' unité)', delay=90))


# =============================================================================================
# B. Droite d'une fonction affine (3-044)
# =============================================================================================

H_C3 = ('La droite d\'une fonction affine $f(x)=ax+b$ passe par le point $(0\\,;\\,b)$ ; quand $x$'
        ' augmente de $1$, $f(x)$ change de $a$.')
ajouter('C3-cours-vrai-faux-droite-fonction-affine', modele(
    'Cours : vrai ou faux sur la droite d\'une fonction affine', N_EXPR, '3-044', 1,
    [vrai_faux('La représentation graphique d\'une fonction affine est une droite.', True,
               [r'Pour $f(x)=ax+b$, les points $(x\,;\,ax+b)$ sont tous alignés.',
                r'La représentation graphique est une droite.'], H_C3),
     vrai_faux('Toute droite du repère représente une fonction affine.', False,
               [r'Une droite parallèle à l\'axe des ordonnées (verticale) ne représente pas une'
                r' fonction : un même $x$ y a plusieurs points.',
                r'Les autres droites, oui : elles représentent chacune une fonction affine.'], H_C3),
     vrai_faux(r'La droite qui représente la fonction $f(x)=4$ est parallèle à l\'axe des'
               r' abscisses.', True,
               [r'Tous les points ont pour ordonnée $4$ : la droite est horizontale.',
                r'C\'est une fonction affine avec $a=0$ : une fonction constante.'], H_C3),
     vrai_faux(r'La droite qui représente la fonction $f(x)=2x+3$ passe par l\'origine du repère.',
               False,
               [r'$f(0)=2\times 0+3=3$ : la droite passe par $(0\,;\,3)$, pas par $(0\,;\,0)$.',
                r'Seules les droites des fonctions linéaires ($b=0$) passent par l\'origine.'],
               H_C3)],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, True) + specs_vf(3, False),
    'Vrai ou faux : la représentation est une droite (vrai), toute droite est celle d\'une fonction'
    ' affine (faux, verticale), f(x) = 4 horizontale (vrai), 2x + 3 passe par l\'origine (faux)',
    cours=True))

H_M2 = 'Calcule l\'image de nombres bien choisis : le point $(x\\,;\\,f(x))$ est sur la droite.'


def pts(p1_, p2_):
    return r'$(' + p1_[0] + r'\,;\,' + p1_[1] + r')$ et $(' + p2_[0] + r'\,;\,' + p2_[1] + ')$'


ajouter('M2-methode-points-pour-tracer-fonction-affine', modele(
    'Méthode : quels points pour tracer la droite d\'une fonction affine ?', N_EXPR, '3-044', 1,
    [choix(r'Pour tracer la droite qui représente la fonction $f(x)=2x-1$, quels points placer ?',
           pts(('0', '-1'), ('1', '1')),
           [pts(('0', '2'), ('1', '1')), pts(('-1', '0'), ('2', '0')), pts(('0', '-1'), ('1', '2'))],
           [r'$f(0)=-1$ : le point $(0\,;\,-1)$ est sur l\'axe des ordonnées. $f(1)=2-1=1$ : le'
            r' point $(1\,;\,1)$. Deux points suffisent.',
            r'Pièges : $(0\,;\,2)$ prend $a$ pour l\'ordonnée à l\'origine ; $(1\,;\,2)$ oublie le'
            r' $-1$ ; $(-1\,;\,0)$ et $(2\,;\,0)$ ne sont pas sur la droite.'], H_M2),
     choix(r'Pour tracer la droite qui représente la fonction $f(x)=-\dfrac{x}{2}+3$, quels points'
           r' placer ?', pts(('0', '3'), ('2', '2')),
           [pts(('0', r'-\dfrac{1}{2}'), ('2', '3')), pts(('3', '0'), ('0', '2')),
            pts(('0', '3'), ('2', '4'))],
           [r'$f(0)=3$ : le point $(0\,;\,3)$. On choisit $x=2$ pour une image entière :'
            r' $f(2)=-1+3=2$, d\'où le point $(2\,;\,2)$.',
            r'Pièges : $\left(0\,;\,-\dfrac{1}{2}\right)$ prend $a$ pour l\'ordonnée à l\'origine ;'
            r' $(2\,;\,4)$ oublie le signe de $a$.'], H_M2)],
    specs_choix(0, '(0 ; −1) et (1 ; 1)', ['(0 ; 2)', '(−1 ; 0) et (2 ; 0)', '(1 ; 2)'])
    + specs_choix(1, '(0 ; 3) et (2 ; 2)', ['(0 ; −1/2)', '(3 ; 0) et (0 ; 2)', '(2 ; 4)']),
    'Choisir deux points de la droite de 2x − 1, de −x/2 + 3 sans tracer (pièges : a pris pour b,'
    ' b oublié, signe de a)'))


# =============================================================================================
# C. Coefficients lus sur la droite (3-045, 3-067)
# =============================================================================================

ajouter('C4-cours-carte-lire-a-et-b', modele(
    'Cours : lire a et b sur la droite d\'une fonction affine', N_COEF, '3-067', 1,
    [carte_v('Comment lire le **coefficient directeur** $a$ et l\'**ordonnée à l\'origine** $b$ sur'
             ' la droite d\'une fonction affine $f(x)=ax+b$ ?',
             [r'$b$ est l\'**ordonnée** du point où la droite coupe l\'**axe des ordonnées**, car'
              r' $f(0)=b$.',
              r'$a$ : quand $x$ augmente de $1$, $f(x)$ augmente de $a$. Entre deux points de la'
              r' droite, $a=\dfrac{\text{déplacement vertical}}{\text{déplacement horizontal}}$.',
              r'Si $a>0$, la droite **monte** ; si $a<0$, elle **descend** ; si $a=0$, elle est'
              r' horizontale.',
              '```courbe\nx: -3 ; 3\ny: -4 ; 4\ngrille: 1 ; 1\nf(x) = 2*x-1   bleu   nom=\\mathcal{D}'
              '\npoints: A(0 ; -1), B(1 ; 1)\ntaille: moyenne\ndescription: Droite D qui coupe l\'axe'
              ' des ordonnées en A(0 ; −1) et passe par B(1 ; 1).\n```',
              r'Exemple : la droite coupe l\'axe des ordonnées en $A(0\,;\,-1)$, donc $b=-1$. De $A$ à'
              r' $B$, on avance de $1$ et on monte de $2$ : $a=2$. C\'est $f(x)=2x-1$.'],
             'b : où la droite coupe l\'axe vertical. a : de combien on monte quand on avance de 1.')],
    [], 'Carte de cours : b = ordonnée du point sur l\'axe des ordonnées, a = déplacement vertical ÷'
    ' déplacement horizontal, signe de a et sens de la droite, exemple f(x) = 2x − 1 tracé',
    cours=True, carte=True))

H_C5 = ('$b$ se lit sur l\'axe des ordonnées ; $a$ : on avance de $1$ vers la droite et on compte de'
        ' combien on monte ou descend.')
ajouter('C5-cours-vrai-faux-lire-a-et-b', modele(
    'Cours : vrai ou faux, lire a et b sur une droite', N_COEF, '3-067', 1,
    [vrai_faux(r'Sur la droite de $f(x)=ax+b$, on lit $b$ là où la droite coupe l\'axe des'
               r' ordonnées.', True,
               [r'Le point de la droite sur l\'axe des ordonnées a pour abscisse $0$, et $f(0)=b$.',
                r'Son ordonnée est donc $b$.'], H_C5),
     vrai_faux(r'Sur la droite de $f(x)=ax+b$, on lit $b$ là où la droite coupe l\'axe des'
               r' abscisses.', False,
               [r'Là où la droite coupe l\'axe des abscisses, c\'est l\'ordonnée qui vaut $0$ : on y'
                r' lit la solution de $f(x)=0$.',
                r'$b$ se lit sur l\'axe des **ordonnées**.'], H_C5),
     vrai_faux(r'Si la droite de $f(x)=ax+b$ descend de gauche à droite, alors $a$ est négatif.',
               True,
               [r'Quand $x$ augmente de $1$, $f(x)$ change de $a$.',
                r'Si la droite descend, $f(x)$ diminue : $a$ est négatif.'], H_C5),
     vrai_faux(r'Pour lire $a$ sur la droite, on avance de $1$ vers le haut et on compte de combien'
               r' on va vers la droite.', False,
               [r'C\'est l\'inverse : on avance de $1$ **vers la droite** (x augmente de $1$) et on'
                r' compte de combien on **monte ou descend**.',
                r'Sinon, on obtiendrait $\dfrac{1}{a}$ au lieu de $a$.'], H_C5)],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, True) + specs_vf(3, False),
    'Vrai ou faux : b sur l\'axe des ordonnées (vrai), sur l\'axe des abscisses (faux), droite qui'
    ' descend → a négatif (vrai), avancer de 1 vers le haut pour lire a (faux)', cours=True))

H_M3 = ('$b=f(0)$ ; $a$ est la variation de $f(x)$ quand $x$ augmente de $1$, ou le déplacement'
        ' vertical divisé par le déplacement horizontal.')
ajouter('M3-methode-lire-a-et-b', modele(
    'Méthode : lire a et b sur la droite d\'une fonction affine', N_COEF, '3-067', 1,
    [choix(r'Pour lire le coefficient directeur $a$ sur la droite d\'une fonction affine, que'
           r' faut-il faire ?',
           r'Partir d\'un point de la droite, avancer de $1$ vers la droite, et compter de combien'
           r' on monte ou on descend',
           [r'Lire l\'ordonnée du point où la droite coupe l\'axe des ordonnées',
            r'Partir d\'un point, avancer de $1$ vers le haut, et compter de combien on va vers la'
            r' droite',
            r'Lire l\'abscisse du point où la droite coupe l\'axe des abscisses'],
           [r'Quand $x$ augmente de $1$, $f(x)$ change de $a$ : on avance de $1$ vers la droite et'
            r' on compte le déplacement vertical (positif si on monte, négatif si on descend).',
            r'Le point sur l\'axe des ordonnées donne $b$, pas $a$ ; avancer vers le haut donnerait'
            r' $\dfrac{1}{a}$.'], H_M3),
     choix(r'Pour lire l\'ordonnée à l\'origine $b$ sur la droite d\'une fonction affine, que'
           r' faut-il faire ?',
           r'Lire l\'ordonnée du point où la droite coupe l\'axe des ordonnées',
           [r'Lire l\'abscisse du point où la droite coupe l\'axe des abscisses',
            r'Lire l\'ordonnée du point d\'abscisse $1$',
            r'Calculer $f(1)-f(0)$'],
           [r'$f(0)=b$ : le point d\'abscisse $0$, sur l\'axe des ordonnées, a pour ordonnée $b$.',
            r'L\'ordonnée du point d\'abscisse $1$ est $a+b$, et $f(1)-f(0)$ donne $a$.'], H_M3),
     choix(r'Sur la droite d\'une fonction affine, on part d\'un point, on avance de $3$ vers la'
           r' droite, et on monte de $2$ pour retrouver la droite. Que vaut le coefficient directeur'
           r' $a$ ?', r'$\dfrac{2}{3}$', [r'$\dfrac{3}{2}$', r'$2$', r'$5$'],
           [r'$a=\dfrac{\text{déplacement vertical}}{\text{déplacement horizontal}}=\dfrac{2}{3}$.',
            r'$\dfrac{3}{2}$ renverse le rapport ; $2$ oublie de diviser par $3$ ; $5$ additionne'
            r' les déplacements.'], H_M3)],
    specs_choix(0, 'avancer de 1 vers la droite', ['axe des ordonnées', 'vers le haut',
                                                   'axe des abscisses'])
    + specs_choix(1, 'axe des ordonnées', ['axe des abscisses', 'abscisse 1', 'f(1) − f(0)'])
    + specs_choix(2, '2/3', ['3/2', '2', '5']),
    'Choisir la démarche de lecture : a (avancer de 1 vers la droite), b (axe des ordonnées), a ='
    ' 2/3 pour « on avance de 3, on monte de 2 » (pièges : a et b confondus, rapport renversé)'))

# --- P3 : lire a et b en contexte -----------------------------------------------------------
H_P3_0 = ('Le forfait se paie même pour $0$ km. Pour le prix d\'un km, regarde de combien le coût'
          ' augmente sur une distance lue sur la grille.')
M_F_100 = ('Tu as lu le coût pour $100$ km : le forfait se lit pour $0$ km, là où la droite coupe'
           ' l\'axe des ordonnées.')
M_F_DIST = 'Tu as lu une distance : le forfait est un coût, il se lit sur l\'axe des ordonnées.'
M_F_AUG = 'C\'est l\'augmentation du coût sur $100$ km : le forfait se lit pour $0$ km.'
M_K_100 = 'C\'est l\'augmentation du coût sur $100$ km : divise-la par $100$ pour un seul kilomètre.'
M_K_TOT = 'Tu as lu le coût total pour $100$ km : enlève le forfait, puis divise par $100$.'
M_K_INV = 'Tu as renversé le rapport : c\'est l\'augmentation du coût divisée par la distance.'
COURBE_P3_0 = ('```courbe\nx: 0 ; 300\ny: 0 ; {{eval:b+60*k}}\ngrille: 50 ; 20\naxes: x = Distance (km) ; y = Coût'
               ' (€)\nf(x) = ({{b}})+({{k}})/5*x sur [0 ; 300]   bleu   nom=\\mathcal{D}\n{pts}'
               'taille: moyenne\ndescription: Droite D du coût de location en fonction de la'
               ' distance, graduée de 50 en 50 km et de 20 en 20 €.\n```')
V_P3_0 = var(r'Le coût d\'une location de voiture, en euros, est une fonction affine $C$ de la'
             r' distance parcourue $x$, en km : $C(x)=ax+b$. Sa droite $\mathcal{D}$ est tracée'
             r' ci-dessous.' + '\n\n' + COURBE_P3_0.replace('{pts}', '') + '\n\n'
             r'Le coût comprend un forfait, payé même sans rouler. Quel est son montant ?'
             + '\n\n$b=?$ €\n\n'
             r'Quel est le prix d\'un kilomètre ?' + '\n\n$a=?$ €',
             [case('{{b}}', [erreur('{{eval:b+20*k}}', M_F_100, 'Coût pour 100 km'),
                             erreur('100', M_F_DIST, 'Distance lue'),
                             erreur('{{eval:20*k}}', M_F_AUG, 'Augmentation sur 100 km')]),
              case('{{eval:k/5;d}}', [erreur('{{eval:20*k}}', M_K_100, 'Pas divisé par 100'),
                                      erreur('{{eval:b+20*k}}', M_K_TOT, 'Coût total lu'),
                                      erreur('{{eval:5/k}}', M_K_INV, 'Rapport renversé')])],
             [r'La droite coupe l\'axe des ordonnées en $A(0\,;\,{{b}})$ : pour $0$ km, on paie'
              r' déjà le forfait, $b=' + c('{{b}}') + r'$ €.',
              COURBE_P3_0.replace('{pts}', 'points: A(0 ; {{b}}), B(100 ; {{eval:b+20*k}})\n'),
              r'De $A$ à $B(100\,;\,{{eval:b+20*k}})$, le coût augmente de'
              r' ${{eval:b+20*k}}-{{b}}={{eval:20*k}}$ € pour $100$ km.',
              r'Pour un kilomètre : $a={{eval:20*k}}\div 100=' + c('{{eval:k/5;d}}') + r'$ €.'],
             H_P3_0, [('b', '20|40|60|80'), ('k', '1..3')], ['b != 20*k', 'b+20*k != 100'])
H_P3_1 = ('Au départ, c\'est à $0$ minute. Pour la baisse par minute, regarde de combien le volume'
          ' diminue sur une durée lue sur la grille.')
M_V_VIDE = ('Tu as lu l\'instant où le réservoir est vide, sur l\'axe des abscisses : le volume au'
            ' départ se lit à $0$ minute, sur l\'axe des ordonnées.')
M_V_1 = 'Tu as lu le volume après $1$ minute : au départ, c\'est à $0$ minute.'
M_V_5 = 'Tu as lu le volume après $5$ minutes : au départ, c\'est à $0$ minute.'
M_R_SIGNE = ('La question demande de combien le volume diminue : la réponse est positive (le'
             ' coefficient directeur, lui, est négatif).')
M_R_VIDE = 'C\'est la durée pour vider le réservoir : cherche de combien le volume baisse en $1$ minute.'
M_R_5 = 'C\'est la baisse en $5$ minutes : divise-la par $5$ pour une minute.'
COURBE_P3_1 = ('```courbe\nx: 0 ; 40\ny: 0 ; {{eval:v+10}}\ngrille: 5 ; 10\naxes: x = Temps (min) ; y = Volume'
               ' (L)\nf(x) = ({{v}})-({{r}})*x sur [0 ; {{eval:v/r}}]   bleu   nom=\\mathcal{D}\n{pts}'
               'taille: moyenne\ndescription: Droite D du volume du réservoir en fonction du temps,'
               ' graduée de 5 en 5 minutes et de 10 en 10 litres.\n```')
V_P3_1 = var(r'Un réservoir se vide. Le volume d\'eau qu\'il contient, en litres, est une fonction'
             r' affine $V$ du temps $x$, en minutes : $V(x)=ax+b$. Sa droite $\mathcal{D}$ est tracée'
             r' ci-dessous.' + '\n\n' + COURBE_P3_1.replace('{pts}', '') + '\n\n'
             r'Quel volume d\'eau le réservoir contient-il au départ ?' + '\n\n$?$ L\n\n'
             r'De combien de litres le volume diminue-t-il chaque minute ?' + '\n\n$?$ L',
             [case('{{v}}', [erreur('{{eval:v/r}}', M_V_VIDE, 'Instant où il est vide'),
                             erreur('{{eval:v-r}}', M_V_1, 'Volume à 1 min'),
                             erreur('{{eval:v-5*r}}', M_V_5, 'Volume à 5 min')]),
              case('{{r}}', [erreur('{{eval:-r}}', M_R_SIGNE, 'Signe'),
                             erreur('{{eval:v/r}}', M_R_VIDE, 'Durée pour vider'),
                             erreur('{{eval:5*r}}', M_R_5, 'Baisse en 5 min')])],
             [r'La droite coupe l\'axe des ordonnées en $A(0\,;\,{{v}})$ : au départ, le réservoir'
              r' contient $' + c('{{v}}') + r'$ L.',
              COURBE_P3_1.replace('{pts}', 'points: A(0 ; {{v}}), B(10 ; {{eval:v-10*r}})\n'),
              r'De $A$ à $B(10\,;\,{{eval:v-10*r}})$, le volume baisse de'
              r' ${{v}}-{{eval:v-10*r}}={{eval:10*r}}$ L en $10$ minutes.',
              r'En une minute : ${{eval:10*r}}\div 10=' + c('{{r}}') + r'$ L. Le coefficient'
              r' directeur est $a=-{{r}}$ : la droite descend.'],
             H_P3_1, [('v', '40|60|80'), ('r', '2|4|5')], ['v != 5*r*r', 'v >= 10*r'])
verifier('P3 v0 forfait', [t for t in produit(b=[20, 40, 60, 80], k=[1, 2, 3])
                           if t['b'] != 20 * t['k'] and t['b'] + 20 * t['k'] != 100],
         lambda t: t['b'], [('100 km', lambda t: t['b'] + 20 * t['k']), ('distance', lambda t: 100),
                            ('augmentation', lambda t: 20 * t['k'])])
verifier('P3 v0 km', [t for t in produit(b=[20, 40, 60, 80], k=[1, 2, 3])
                      if t['b'] != 20 * t['k'] and t['b'] + 20 * t['k'] != 100],
         lambda t: F(t['k'], 5), [('100a', lambda t: 20 * t['k']),
                                  ('total', lambda t: t['b'] + 20 * t['k']),
                                  ('1/a', lambda t: F(5, t['k']))])
T31 = [t for t in produit(v=[40, 60, 80], r=[2, 4, 5]) if t['v'] != 5 * t['r'] ** 2 and t['v'] >= 10 * t['r']]
verifier('P3 v1 volume', T31, lambda t: t['v'],
         [('vide', lambda t: F(t['v'], t['r'])), ('1 min', lambda t: t['v'] - t['r']),
          ('5 min', lambda t: t['v'] - 5 * t['r'])])
verifier('P3 v1 baisse', T31, lambda t: t['r'],
         [('signe', lambda t: -t['r']), ('vide', lambda t: F(t['v'], t['r'])),
          ('5 min', lambda t: 5 * t['r'])])
for t in T31:
    assert t['v'] - 10 * t['r'] >= 0 and F(t['v'], t['r']) <= 40, t
X0 = {'b': 40, 'k': 1}
X1 = {'v': 60, 'r': 4}
S_P3 = [spec('v0 : juste', 0, ['40', '0{,}2'], 'correct', X0),
        spec('v0 : forfait, coût pour 100 km', 0, ['60', '0{,}2'], 'incorrect', X0, M_F_100),
        spec('v0 : forfait, distance lue', 0, ['100', '0{,}2'], 'incorrect', X0, M_F_DIST),
        spec('v0 : forfait, augmentation', 0, ['20', '0{,}2'], 'incorrect', X0, M_F_AUG),
        spec('v0 : km, pas divisé par 100', 0, ['40', '20'], 'incorrect', X0, M_K_100),
        spec('v0 : km, coût total', 0, ['40', '60'], 'incorrect', X0, M_K_TOT),
        spec('v0 : km, renversé', 0, ['40', '5'], 'incorrect', X0, M_K_INV),
        spec('v1 : juste', 1, ['60', '4'], 'correct', X1),
        spec('v1 : volume, instant vide', 1, ['15', '4'], 'incorrect', X1, M_V_VIDE),
        spec('v1 : volume à 1 min', 1, ['56', '4'], 'incorrect', X1, M_V_1),
        spec('v1 : volume à 5 min', 1, ['40', '4'], 'incorrect', X1, M_V_5),
        spec('v1 : baisse, signe', 1, ['60', '-4'], 'incorrect', X1, M_R_SIGNE),
        spec('v1 : baisse, durée pour vider', 1, ['60', '15'], 'incorrect', X1, M_R_VIDE),
        spec('v1 : baisse en 5 min', 1, ['60', '20'], 'incorrect', X1, M_R_5)]
ajouter('P3-probleme-lire-a-et-b-en-contexte', modele(
    'Problème : lire a et b sur une droite en contexte', N_COEF, '3-067', 2, [V_P3_0, V_P3_1], S_P3,
    'Location de voiture (forfait et prix d\'un km) ou réservoir qui se vide (volume au départ et'
    ' baisse par minute), lus sur la droite (erreurs : lecture à 100 km ou à 1, 5 min, distance ou'
    ' durée lue, rapport renversé, signe)', delay=90))


def sans_barre(x):
    """`\\'` des chaînes brutes → apostrophe simple."""
    if isinstance(x, str):
        return x.replace("\\'", "'")
    if isinstance(x, list):
        return [sans_barre(y) for y in x]
    if isinstance(x, dict):
        return {k: sans_barre(v) for k, v in x.items()}
    return x


def ecrire(nom, m):
    m = sans_barre(m)
    os.makedirs(DOSSIER, exist_ok=True)
    chemin = os.path.join(DOSSIER, nom + '.json')
    # Garder l'id écrit en tête par create-questions --publier, s'il existe
    if os.path.exists(chemin):
        with open(chemin, encoding='utf-8') as f:
            ancien = json.load(f)
        if 'id' in ancien:
            m = {'id': ancien['id'], **m}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


for nom, m in MODELES:
    ecrire(nom, m)
print(len(MODELES), 'modèles écrits dans', DOSSIER)
