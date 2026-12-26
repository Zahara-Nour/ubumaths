"""Écrit les 17 modèles neufs du chantier series-5e-puissances (5e, « Écrire un produit répété :
carrés et cubes ») dans scripts/questions/5e-series-puissances/.

Phase 0 validée par David le 2026-12-20 : docs/wip/series-5e-puissances-progress.md, section
« Lot des modèles : phase 0 », groupes A à C (C1 à C6, M1 à M4, A1 à A3, P1 à P4).

Formes (comme le lot series-5e-priorites) :
- Cours : cartes à retourner (C1, C3, C5 : `courseCard`, modèles à part, non évaluables) et
  vrai/faux (C2, C4, C6 : `melanger: non`, Vrai = 0, Faux = 1). Intention `course`.
- Méthodes : choix SIMPLE de la démarche, sans calcul (bonne proposition écrite en premier, index 0),
  ou étapes à ranger (M4 : ordre affiché relevé par scripts/questions/ranger-attendus.ts).
  Intention `method`.
- Applications et Problèmes à saisie : trois erreurs prévues par case. Chaque erreur est écrite une
  seule fois (expression du modèle, au besoin gardée par un `{{if}}`), et le même texte sert au
  contrôle : sur TOUS les tirages, aucune erreur n'égale la bonne réponse et deux erreurs d'une case
  ne tombent jamais sur le même nombre (`controles`).
- P4 : choix, sans erreur prévue ; le piège de chaque option est dit dans la correction.
Un coup de pouce par variation, qui ne donne jamais la réponse. Jamais `courseQuestion`.

Rangement : 5-028 et 5-031 → « … > Puissances : sens et écritures > définition » ; 5-029 →
« … > Entiers : multiplication > carrés » ; 5-032 → « … > Puissances : calculs ».

Usage : python3 docs/wip/questions/series-5e-puissances.py scripts/questions/5e-series-puissances
"""
import json
import os
import re
import sys
from fractions import Fraction

DOSSIER = sys.argv[1] if __name__ == '__main__' else None

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
N_DEF = 'Nombres et calculs > Puissances : sens et écritures > définition'
N_CAR = 'Nombres et calculs > Entiers : multiplication > carrés'
N_CALC = 'Nombres et calculs > Puissances : calculs'


# ---------------------------------------------------------------------------------------------
# Évaluation des textes du modèle ({{v}}, {{eval:…}}, {{if:cond|oui|non}}), pour les contrôles
# et les messages attendus des specs
# ---------------------------------------------------------------------------------------------

def _py(expr):
    return expr.replace('^', '**')


def _valeur(expr, env):
    r = eval(_py(expr), {'mod': lambda a, b: a % b}, {k: Fraction(v) for k, v in env.items() if not isinstance(v, str)})
    return Fraction(r)


def _texte_nombre(x):
    x = Fraction(x)
    return str(x.numerator) if x.denominator == 1 else str(float(x)).replace('.', ',')


def _fin_accolades(s, i):
    """Indice juste après les `}}` qui ferment le `{{` ouvert en i."""
    prof = 0
    while i < len(s):
        if s.startswith('{{', i):
            prof += 1
            i += 2
        elif s.startswith('}}', i):
            prof -= 1
            i += 2
            if prof == 0:
                return i
        else:
            i += 1
    raise ValueError(s)


def _separer(s):
    """`cond|oui|non` → trois morceaux, en sautant les `|` des `{{…}}` imbriqués."""
    morceaux, prof, debut, i = [], 0, 0, 0
    while i < len(s):
        if s.startswith('{{', i):
            prof += 1
            i += 2
        elif s.startswith('}}', i):
            prof -= 1
            i += 2
        elif s[i] == '|' and prof == 0:
            morceaux.append(s[debut:i])
            i += 1
            debut = i
        else:
            i += 1
    morceaux.append(s[debut:])
    assert len(morceaux) == 3, s
    return morceaux


def resoudre(texte, env):
    out, i = '', 0
    while i < len(texte):
        if texte.startswith('{{', i):
            j = _fin_accolades(texte, i)
            corps = texte[i + 2:j - 2]
            if corps.startswith('if:'):
                cond, oui, non = _separer(corps[3:])
                out += resoudre(oui if _valeur(resoudre(cond, env), env) else non, env)
            elif corps.startswith('eval:'):
                out += _texte_nombre(_valeur(resoudre(corps[5:].split(';')[0], env), env))
            else:
                out += str(env[corps])
            i = j
        else:
            out += texte[i]
            i += 1
    return out


def nombre(texte, env):
    """Valeur d'une réponse du modèle (`{{eval:…}}`, `{{if}}`, nombre écrit)."""
    return Fraction(resoudre(texte, env).replace(',', '.'))


# ---------------------------------------------------------------------------------------------
# Briques
# ---------------------------------------------------------------------------------------------

def spec(desc, vi, answers, status, variables=None, message=None):
    s = {'description': desc, 'variationIndex': vi,
         'variables': {k: str(v) for k, v in (variables or {}).items()},
         'answers': answers if isinstance(answers, list) else [answers],
         'expected': {'status': status}}
    if message:
        s['expected']['expectedErrorMessage'] = message
    return s


def modele(title, point, noeud, variations, specs, description, intent=None, carte=False,
           delay=30, instruction=None):
    options = {}
    if intent:
        options['intent'] = intent
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['5'], 'level': 1, 'delay': delay,
         'status': 'draft'}
    if instruction:
        m['exerciseInstruction'] = instruction
    if options:
        m['options'] = options
    m.update({'shared': {}, 'variations': variations, 'testSpecs': specs})
    return m


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def tirage(v, variables, conditions):
    if variables:
        v['variables'] = [{'name': n, 'expression': e} for n, e in variables]
    if conditions:
        v['conditions'] = conditions
    return v


def choix(enonce, bonne, autres, steps, hint, variables=None, conditions=None):
    """Case choix simple, mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return tirage({'statement': enonce + bloc, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps},
                   'hint': hint}, variables, conditions)


def vrai_faux(affirmation, vrai, steps, hint, variables=None, conditions=None):
    return tirage({'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
                   'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
                   'hint': hint}, variables, conditions)


def ranger(enonce, etapes, steps, hint, variables=None, conditions=None):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return tirage({'statement': enonce + bloc, 'variables': [], 'conditions': [],
                   'correction': {'steps': steps}, 'hint': hint}, variables, conditions)


def E(expr, message, label):
    """Erreur prévue : `expr` en syntaxe de `{{eval:…}}`."""
    return {'expr': expr, 'message': message, 'label': label}


def G(cond, sinon, sioui):
    """Erreur gardée : `sioui` quand `cond` est vraie, `sinon` sinon (deux E)."""
    return {'cond': cond, 'sinon': sinon, 'sioui': sioui}


def _ecrire_erreur(e):
    """E ou G (imbriqués) → {answer, message, label} du modèle."""
    if 'cond' in e:
        oui, non = _ecrire_erreur(e['sioui']), _ecrire_erreur(e['sinon'])
        return {'answer': '{{if:' + e['cond'] + '|' + oui['answer'] + '|' + non['answer'] + '}}',
                'message': '{{if:' + e['cond'] + '|' + oui['message'] + '|' + non['message'] + '}}',
                'label': non['label'] + ' ; ' + oui['label'] + ' si ' + e['cond']}
    return {'answer': '{{eval:' + e['expr'] + '}}', 'message': e['message'], 'label': e['label']}


# Variations à saisie gardées pour les contrôles : (nom, domaines, conditions, juste, erreurs)
SAISIES = []


def saisie(nom, enonce, juste, erreurs, steps, hint, domaines, conditions=(), decimal=False):
    """Une case à saisie ; `juste` en syntaxe `{{eval:…}}` ; `erreurs` = trois E ou G."""
    SAISIES.append((nom, domaines, list(conditions), juste, erreurs))
    b = {'expectedAnswer': '{{eval:' + juste + '}}',
         'expectedErrors': [_ecrire_erreur(e) for e in erreurs]}
    if decimal:
        b['acceptDecimal'] = True
    return tirage({'statement': enonce, 'variables': [], 'conditions': [], 'blanks': [b],
                   'correction': {'steps': steps}, 'hint': hint}, domaines, list(conditions))


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai, variables=None):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct', variables),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect', variables)]


def specs_ranger(vi, juste, variables=None):
    """`juste` = places dans l'ordre affiché (ranger-attendus.ts)."""
    faux_un = list(juste)
    faux_un[1], faux_un[2] = faux_un[2], faux_un[1]
    out = [spec('Étapes dans l\'ordre', vi, juste, 'correct', variables),
           spec('Erreur : deuxième et troisième étapes échangées', vi, faux_un, 'incorrect',
                variables)]
    affiche = [str(k) for k in range(len(juste))]
    if affiche != juste:
        out.append(spec('Erreur : ordre affiché recopié', vi, affiche, 'incorrect', variables))
    return out


def fmt(x):
    """Nombre (Fraction) → réponse tapée : entier ou décimal avec un point."""
    x = Fraction(x)
    if x.denominator == 1:
        return str(x.numerator)
    n = 0
    while (x * 10 ** n).denominator != 1:
        n += 1
        assert n < 8, x
    return f'{float(x):.{n}f}'


def derives(domaines, env):
    """Complète `env` (variables tirées) avec les variables calculées de la variation."""
    env = dict(env)
    for nom, expr in domaines:
        if nom in env:
            continue
        texte = resoudre(expr, env)
        if '..' in texte:
            raise ValueError(f'variable tirée {nom} absente de la spec')
        try:
            env[nom] = Fraction(texte.replace(',', '.'))
        except ValueError:
            env[nom] = texte
    return env


def specs_saisie(nom, vi, variables):
    """Spec juste + une spec par erreur prévue, sous les variables données."""
    _, domaines, _, juste, erreurs = next(s for s in SAISIES if s[0] == nom)
    env = derives(domaines, variables)
    out = [spec('Réponse juste', vi, fmt(nombre('{{eval:' + juste + '}}', env)), 'correct',
                variables)]
    for e in erreurs:
        w = _ecrire_erreur(e)
        message = resoudre(w['message'], env)
        out.append(spec('Erreur prévue : ' + message, vi, fmt(nombre(w['answer'], env)),
                        'incorrect', variables, message))
    return out


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# =============================================================================================
# A. Carré et cube d'un nombre (5-028, 5-031)
# =============================================================================================

VERSO_C1 = [
    r'$a^2 = a \times a$ se lit « $a$ au carré » : c\'est l\'aire d\'un carré de côté $a$.',
    r'$a^3 = a \times a \times a$ se lit « $a$ au cube » : c\'est le volume d\'un cube d\'arête $a$.',
    r'Par exemple $5^2 = 5 \times 5 = 25$ et $10^3 = 10 \times 10 \times 10 = 1\,000$.',
    r'Attention : $3^2 = 3 \times 3 = 9$, ce n\'est pas $3 \times 2$.']
ajouter('01-C1-cours-carte-carre-et-cube', modele(
    'Carte : carré et cube d’un nombre', '5-028', N_DEF,
    [carte_v(r'Que signifient $a^2$ et $a^3$ ?', VERSO_C1,
             r'Combien de facteurs égaux à $a$ multiplie-t-on ?')],
    [], 'Carte de cours : a² = a × a (« a au carré », aire du carré) ; a³ = a × a × a (« a au'
    ' cube », volume du cube) ; 5² = 25, 10³ = 1 000 ; 3² n’est pas 3 × 2', intent='course',
    carte=True))

ajouter('02-C2-vrai-faux-carre-et-cube', modele(
    'Cours : vrai ou faux sur le carré et le cube', '5-028', N_DEF,
    [vrai_faux(r'${{a}}^2 = {{eval:2*a}}$', False,
               [r'${{a}}^2$ est le produit de deux facteurs égaux à ${{a}}$, pas le double de ${{a}}$.',
                r'${{a}}^2 = {{a}} \times {{a}} = {{eval:a*a}}$.'],
               r'Que veut dire l\'exposant $2$ : multiplier par $2$, ou autre chose ?',
               [('a', '3..9')]),
     vrai_faux(r'${{a}}^3 = {{a}} \times {{a}} \times {{a}}$', True,
               [r'Le cube d\'un nombre est le produit de trois facteurs égaux à ce nombre.',
                r'${{a}}^3 = {{a}} \times {{a}} \times {{a}} = {{eval:a^3}}$.'],
               r'Combien de facteurs égaux à ${{a}}$ l\'exposant $3$ indique-t-il ?',
               [('a', '2..9')]),
     vrai_faux(r'$10^3 = 30$', False,
               [r'$10^3$ est le produit de trois facteurs égaux à $10$, pas $10 \times 3$.',
                r'$10^3 = 10 \times 10 \times 10 = 1\,000$.'],
               r'Écris $10^3$ comme un produit.'),
     vrai_faux(r'$1^2 = 2$', False,
               [r'$1^2$ est le produit de deux facteurs égaux à $1$.',
                r'$1^2 = 1 \times 1 = 1$.'],
               r'Écris $1^2$ comme un produit.')],
    specs_vf(0, False, {'a': 5}) + specs_vf(1, True, {'a': 4}) + specs_vf(2, False)
    + specs_vf(3, False),
    'Vrai ou faux : a² = 2 × a (faux) ; a³ = a × a × a (vrai) ; 10³ = 30 (faux) ; 1² = 2 (faux) ;'
    ' la correction écrit le produit', intent='course', delay=20))

ajouter('03-M1-methode-calculer-carre-ou-cube', modele(
    'Méthode : calculer un carré ou un cube', '5-028', N_DEF,
    [choix(r'Pour calculer ${{a}}^3$, que fait-on ?',
           r'On multiplie trois facteurs égaux à ${{a}}$ : ${{a}} \times {{a}} \times {{a}}$.',
           [r'On multiplie ${{a}}$ par $3$ : ${{a}} \times 3$.',
            r'On additionne trois fois ${{a}}$ : ${{a}} + {{a}} + {{a}}$.',
            r'On multiplie ${{a}}$ facteurs égaux à $3$.'],
           [r'L\'exposant $3$ dit combien de facteurs égaux à ${{a}}$ on multiplie.',
            r'${{a}}^3 = {{a}} \times {{a}} \times {{a}}$. Multiplier par $3$ ou additionner'
            r' trois fois donne le triple, pas le cube ; et ${{a}}$ facteurs égaux à $3$, c\'est'
            r' $3^{ {{a}} }$.'],
           r'Que veut dire l\'exposant : un nombre de facteurs, ou un multiplicateur ?',
           [('a', '2..9')], ['a!=3']),
     choix(r'Pour calculer ${{a}}^2$, que fait-on ?',
           r'On multiplie deux facteurs égaux à ${{a}}$ : ${{a}} \times {{a}}$.',
           [r'On multiplie ${{a}}$ par $2$ : ${{a}} \times 2$.',
            r'On additionne deux fois ${{a}}$ : ${{a}} + {{a}}$.',
            r'On multiplie ${{a}}$ facteurs égaux à $2$.'],
           [r'L\'exposant $2$ dit combien de facteurs égaux à ${{a}}$ on multiplie.',
            r'${{a}}^2 = {{a}} \times {{a}}$. Multiplier par $2$ ou additionner deux fois donne'
            r' le double, pas le carré ; et ${{a}}$ facteurs égaux à $2$, c\'est $2^{ {{a}} }$.'],
           r'Que veut dire l\'exposant : un nombre de facteurs, ou un multiplicateur ?',
           [('a', '3..12')], ['a!=4'])],
    specs_choix(0, 'a × a × a', ['a × 3', 'a + a + a', 'a facteurs égaux à 3'], {'a': 5})
    + specs_choix(1, 'a × a', ['a × 2', 'a + a', 'a facteurs égaux à 2'], {'a': 7}),
    'Choix : a³ et a² sont des produits de 3 (2) facteurs égaux à a ; pièges : a × 3, a + a + a,'
    ' a facteurs égaux à 3', intent='method', delay=20))

ajouter('04-M2-methode-ecrire-comme-carre-ou-cube', modele(
    'Méthode : écrire un nombre comme un carré ou un cube', '5-031', N_DEF,
    [choix(r'Pour écrire ${{eval:a^3}}$ comme le cube d\'un nombre, que cherche-t-on ?',
           r'Le nombre qui, multiplié trois fois par lui-même, donne ${{eval:a^3}}$.',
           [r'Le quotient ${{eval:a^3}} \div 3$.',
            r'La différence ${{eval:a^3}} - 3$.',
            r'Le chiffre des unités de ${{eval:a^3}}$.'],
           [r'On cherche le nombre dont le cube est ${{eval:a^3}}$.',
            r'${{a}} \times {{a}} \times {{a}} = {{eval:a^3}}$, donc ${{eval:a^3}} = {{a}}^3$.'],
           r'Que veut dire « le cube d\'un nombre » ?',
           [('a', '2..8')], ['mod(a^3,10)!=a']),
     choix(r'Pour écrire ${{eval:a^2}}$ comme le carré d\'un nombre, que cherche-t-on ?',
           r'Le nombre qui, multiplié par lui-même, donne ${{eval:a^2}}$.',
           [r'Le quotient ${{eval:a^2}} \div 2$.',
            r'La différence ${{eval:a^2}} - 2$.',
            r'Le chiffre des unités de ${{eval:a^2}}$.'],
           [r'On cherche le nombre dont le carré est ${{eval:a^2}}$.',
            r'${{a}} \times {{a}} = {{eval:a^2}}$, donc ${{eval:a^2}} = {{a}}^2$.'],
           r'Que veut dire « le carré d\'un nombre » ?',
           [('a', '3..12')], ['mod(a^2,10)!=a'])],
    specs_choix(0, 'le nombre multiplié trois fois par lui-même', ['n ÷ 3', 'n − 3',
                                                                    'chiffre des unités'], {'a': 3})
    + specs_choix(1, 'le nombre multiplié par lui-même', ['n ÷ 2', 'n − 2', 'chiffre des unités'],
                  {'a': 7}),
    'Choix : pour écrire n comme un cube (un carré), chercher le nombre qui multiplié 3 (2) fois'
    ' par lui-même donne n ; pièges : n ÷ 3, n − 3, chiffre des unités', intent='method', delay=20))

M_A1_TRIPLE = 'Tu as multiplié par 3 : le cube est le produit de trois facteurs égaux au nombre.'
M_A1_PLUS = ('Tu as ajouté le nombre au lieu de le multiplier une troisième fois : le cube est le'
             ' produit de trois facteurs égaux.')
M_A1_CARRE = 'Tu as calculé le carré : le cube a trois facteurs égaux, pas deux.'
M_A1_QUATRE = 'Tu as multiplié quatre facteurs : le cube en a seulement trois.'
M_A1_D_TRIPLE = ('Tu as multiplié par 3 : le cube est le produit de trois facteurs égaux au'
                 ' nombre.')
M_A1_D_VIRG = ('La virgule est mal placée : un produit de trois facteurs ayant chacun un chiffre'
               ' après la virgule en a trois.')
M_A1_D_CARRE = 'Tu as calculé le carré : le cube a trois facteurs égaux, pas deux.'
ajouter('05-A1-calculer-le-cube', modele(
    'Calculer le cube d’un nombre', '5-028', N_DEF,
    [saisie('A1-v0', r'$${{a}}^3 = ?$$', 'a^3',
            [G('a==3', E('3*a', M_A1_TRIPLE, 'triple'), E('a*a+a', M_A1_PLUS, 'a × a + a')),
             E('a^2', M_A1_CARRE, 'carré'), E('a^4', M_A1_QUATRE, 'quatre facteurs')],
            [r'${{a}}^3$ est le produit de trois facteurs égaux à ${{a}}$.',
             r'$${{a}}^3 = {{a}} \times {{a}} \times {{a}} = {{eval:a^2}} \times {{a}} = {{eval:a^3}}$$'],
            r'Écris ${{a}}^3$ comme un produit.', [('a', '2..6')]),
     saisie('A1-v1', r'$${{x}}^3 = ?$$', 'a^3/1000',
            [E('3*a/10', M_A1_D_TRIPLE, 'triple'), E('a^3/10', M_A1_D_VIRG, 'virgule mal placée'),
             E('a^2/100', M_A1_D_CARRE, 'carré')],
            [r'${{x}}^3$ est le produit de trois facteurs égaux à ${{x}}$.',
             r'$${{x}}^3 = {{x}} \times {{x}} \times {{x}} = {{eval:a^3/1000;d}}$$',
             r'Chaque facteur a un chiffre après la virgule : le produit en a trois.'],
            r'Calcule d\'abord ${{a}} \times {{a}} \times {{a}}$, puis place la virgule.',
            [('a', '1..5'), ('x', '{{eval:a/10;d}}')], decimal=True)],
    [], 'Calculer le cube d’un entier de 2 à 6 ou d’un décimal de 0,1 à 0,5 ; erreurs prévues :'
    ' triple, carré, quatre facteurs, virgule mal placée', instruction='Calcule.', delay=30))

M_A2_EXP = 'Tu as écrit l’exposant : on cherche le nombre qui, multiplié trois fois par lui-même, donne {{n}}.'
M_A2_DIV3 = 'Tu as divisé par 3 : on cherche le nombre qui, multiplié trois fois par lui-même, donne {{n}}.'
M_A2_DIV2 = 'Tu as divisé par 2 : on cherche le nombre qui, multiplié trois fois par lui-même, donne {{n}}.'
M_A2_REC = 'Tu as recopié le nombre : on cherche le nombre qui, multiplié trois fois par lui-même, donne {{n}}.'
M_A2_RAC = 'Tu as cherché le carré : {{n}} = 8 × 8, mais on cherche trois facteurs égaux.'
M_A2_TRI = 'Tu as multiplié par 3 : on cherche le nombre qui, multiplié trois fois par lui-même, donne {{n}}.'
M_A2_AUTRE = 'Tu as pris le mauvais exposant : compte les facteurs égaux à {{a}} qu’il faut multiplier.'
M_A2_BASE = 'Tu as écrit la base : on cherche l’exposant, le nombre de facteurs égaux à {{a}}.'
M_A2_REC2 = 'Tu as recopié le nombre : on cherche l’exposant, le nombre de facteurs égaux à {{a}}.'
M_A2_CHIF = 'Tu as compté les chiffres : l’exposant est le nombre de facteurs égaux à 10, c’est-à-dire le nombre de zéros.'
M_A2_DIX = 'Tu as écrit la base : on cherche l’exposant, le nombre de facteurs égaux à 10.'
M_A2_AUTRE10 = 'Tu as pris le mauvais exposant : compte les zéros, chacun vient d’un facteur 10.'
M_A2_MOITIE = 'Tu as divisé par 2 : on cherche l’exposant, le nombre de facteurs égaux à 10.'
ajouter('06-A2-ecrire-comme-carre-ou-cube', modele(
    'Écrire un nombre comme un carré ou un cube', '5-031', N_DEF,
    [saisie('A2-v0', r'$${{n}} = ?^3$$', 'a',
            # a = 2 (8) : 3, 4, 8 ; a = 3 (27) : 9, 27, 81 ; a = 4 (64) : 3, 8, 32 ;
            # a = 5 (125) : 3, 125, 375
            [G('a==3', E('3', M_A2_EXP, 'exposant'), E('n/3', M_A2_DIV3, 'divisé par 3')),
             G('a==4', G('a==2', E('n', M_A2_REC, 'recopié'), E('n/2', M_A2_DIV2, 'moitié')),
               E('8', M_A2_RAC, 'carré')),
             G('a==2', G('a==4', E('3*n', M_A2_TRI, 'triple'), E('n/2', M_A2_DIV2, 'moitié')),
               E('n', M_A2_REC, 'recopié'))],
            [r'On cherche le nombre qui, multiplié trois fois par lui-même, donne ${{n}}$.',
             r'${{a}} \times {{a}} \times {{a}} = {{n}}$, donc ${{n}} = {{a}}^3$.'],
            r'Essaie $2 \times 2 \times 2$, puis $3 \times 3 \times 3$…',
            [('a', '2..5'), ('n', '{{eval:a^3}}')]),
     saisie('A2-v1', r'$${{n}} = {{a}}^?$$', 'p',
            [E('5-p', M_A2_AUTRE, 'autre exposant'), E('a', M_A2_BASE, 'la base'),
             E('n', M_A2_REC2, 'recopié')],
            [r'L\'exposant est le nombre de facteurs égaux à ${{a}}$ qu\'il faut multiplier.',
             r'${{if:p==2|{{a}} \times {{a}}|{{a}} \times {{a}} \times {{a}}}} = {{n}}$, donc'
             r' ${{n}} = {{a}}^{{p}}$.'],
            r'Calcule ${{a}} \times {{a}}$, puis ${{a}} \times {{a}} \times {{a}}$.',
            [('p', '2..3'), ('a', '4..9'), ('n', '{{eval:a^p}}')], ['a<=12-2*p']),
     saisie('A2-v2', r'$${{if:p==2|100|1\,000}} = 10^?$$', 'p',
            [E('p+1', M_A2_CHIF, 'nombre de chiffres'), E('10', M_A2_DIX, 'la base'),
             G('p==3', E('50', M_A2_MOITIE, 'moitié'), E('2', M_A2_AUTRE10, 'autre exposant'))],
            [r'Chaque facteur $10$ ajoute un zéro : on compte les zéros.',
             r'${{if:p==2|10 \times 10 = 100|10 \times 10 \times 10 = 1\,000}}$, donc l\'exposant'
             r' est ${{p}}$.'],
            r'Combien de zéros ce nombre a-t-il ?', [('p', '2..3')])],
    [], 'Compléter n = ?³ (n = 8, 27, 64, 125), n = a^? (carré ou cube de a), 100 ou 1 000 = 10^? ;'
    ' erreurs prévues : exposant recopié, n ÷ 3, carré, autre exposant, base, nombre de chiffres',
    instruction='Complète.', delay=30))

H_CUBE = ('{{if:n==2|2 2 / 2 2|{{if:n==3|3 3 3 / 3 3 3 / 3 3 3|{{if:n==4|4 4 4 4 / 4 4 4 4 /'
          ' 4 4 4 4 / 4 4 4 4|5 5 5 5 5 / 5 5 5 5 5 / 5 5 5 5 5 / 5 5 5 5 5 / 5 5 5 5 5}}}}}}')
M_P1_COUCHE = 'Tu as compté une seule couche : il y a {{n}} couches comme celle-là.'
M_P1_TRIPLE = 'Tu as multiplié par 3 : il faut multiplier {{n}} par lui-même trois fois.'
M_P1_FACES = 'Tu as compté les carrés des 6 faces : on cherche tous les petits cubes, ceux de l’intérieur aussi.'
M_P1_SIX = 'Tu as multiplié par 6 : il faut multiplier {{n}} par lui-même trois fois.'
M_P1_30 = 'Tu as multiplié 10 par 3 : il faut 10 × 10 × 10 cubes.'
M_P1_100 = 'Tu as rempli une seule couche : il y a 10 couches de 100 cubes.'
M_P1_60 = 'Tu as compté les cubes le long des 6 faces : il faut 10 × 10 × 10 cubes.'
ajouter('07-P1-probleme-cube-de-petits-cubes', modele(
    'Problème : un cube de petits cubes', '5-028', N_DEF,
    [saisie('P1-v0', 'On construit un grand cube avec des petits cubes : ${{n}}$ petits cubes sur'
            ' chaque arête.\n\n```cubes\nhauteurs: {{H}}\n```\n\nIl faut $?$ petits cubes.', 'n^3',
            [E('n^2', M_P1_COUCHE, 'une couche'),
             G('n==3', E('3*n', M_P1_TRIPLE, 'triple'), E('6*n^2', M_P1_FACES, 'faces')),
             E('6*n', M_P1_SIX, 'six fois')],
            [r'Une couche compte ${{n}} \times {{n}} = {{eval:n^2}}$ petits cubes.',
             r'Il y a ${{n}}$ couches : ${{n}} \times {{n}} \times {{n}} = {{n}}^3 = {{eval:n^3}}$.'],
            r'Combien de petits cubes dans une couche ? Combien de couches ?',
            [('n', '2..5'), ('H', H_CUBE)]),
     saisie('P1-v1', 'Une boîte en forme de cube a une arête de $10~\\text{cm}$. On la remplit de'
            ' cubes de $1~\\text{cm}$ d\'arête.\n\nLa boîte contient $?$ cubes.', '1000',
            [E('30', M_P1_30, '10 × 3'), E('100', M_P1_100, 'une couche'), E('60', M_P1_60, '6 × 10')],
            [r'Une couche compte $10 \times 10 = 100$ cubes, et il y a $10$ couches.',
             r'$10 \times 10 \times 10 = 10^3 = 1\,000$.'],
            r'Combien de cubes tiennent au fond de la boîte ? Combien de couches ?', [])],
    [], 'Compter les petits cubes d’un grand cube (n de 2 à 5 par arête, figure) et d’une boîte de'
    ' 10 cm ; erreurs prévues : une couche, triple, faces, six fois, 30, 100, 60', delay=45))

# =============================================================================================
# B. Les carrés de 0 à 12 (5-029)
# =============================================================================================

VERSO_C3 = [
    r'$0^2 = 0$, $1^2 = 1$, $2^2 = 4$, $3^2 = 9$, $4^2 = 16$, $5^2 = 25$, $6^2 = 36$.',
    r'$7^2 = 49$, $8^2 = 64$, $9^2 = 81$, $10^2 = 100$, $11^2 = 121$, $12^2 = 144$.',
    r'Un carré de $n$ carreaux de côté compte $n^2$ carreaux.']
ajouter('08-C3-cours-carte-carres-0-a-12', modele(
    'Carte : les carrés de 0 à 12', '5-029', N_CAR,
    [carte_v(r'Quels sont les carrés des nombres de $0$ à $12$ ?', VERSO_C3,
             r'$n^2 = n \times n$ : récite les tables.')],
    [], 'Carte de cours : les carrés de 0 à 12 (0, 1, 4, … 144) ; un carré de n carreaux de côté en'
    ' compte n²', intent='course', carte=True))

ajouter('09-C4-vrai-faux-carres-0-a-12', modele(
    'Cours : vrai ou faux sur les carrés de 0 à 12', '5-029', N_CAR,
    [vrai_faux(r'$7^2 = 49$', True, [r'$7^2 = 7 \times 7 = 49$.'],
               r'Écris $7^2$ comme un produit.'),
     vrai_faux(r'$12^2 = 124$', False,
               [r'$12^2 = 12 \times 12 = 144$.', r'$124$ n\'est pas le carré d\'un entier.'],
               r'Écris $12^2$ comme un produit.'),
     vrai_faux(r'${{a}}^2 = {{eval:2*a}}$', False,
               [r'Le carré n\'est pas le double.',
                r'${{a}}^2 = {{a}} \times {{a}} = {{eval:a*a}}$, et ${{eval:2*a}} = {{a}} \times 2$.'],
               r'Le carré, est-ce multiplier par $2$ ?', [('a', '3..12')]),
     vrai_faux(r'$11^2 = 121$', True, [r'$11^2 = 11 \times 11 = 121$.'],
               r'Écris $11^2$ comme un produit.')],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, False, {'a': 9}) + specs_vf(3, True),
    'Vrai ou faux : 7² = 49 (vrai) ; 12² = 124 (faux) ; a² = 2 × a (faux) ; 11² = 121 (vrai)',
    intent='course', delay=20))

M_P2_TOUR = 'Tu as compté les carreaux du tour : on cherche tous les carreaux du sol.'
M_P2_DOUBLE = 'Tu as multiplié par 2 : le sol a {{n}} rangées de {{n}} carreaux.'
M_P2_BORD = 'Tu as compté les carreaux du bord : on cherche tous les carreaux du sol.'
M_P2_MOITIE = 'Tu as divisé l’aire par 2 : on cherche le nombre qui, multiplié par lui-même, donne {{eval:a^2}}.'
M_P2_QUART = 'Tu as divisé l’aire par 4 : on cherche le nombre qui, multiplié par lui-même, donne {{eval:a^2}}.'
M_P2_AIRE = 'Tu as recopié l’aire : on cherche le côté, le nombre dont le carré est {{eval:a^2}}.'
ajouter('10-P2-probleme-carre-de-carreaux', modele(
    'Problème : un carré de carreaux', '5-029', N_CAR,
    [saisie('P2-v0', 'Le sol carré d\'une pièce est couvert de carreaux carrés : ${{n}}$ carreaux le'
            ' long de chaque côté.\n\nLe sol compte $?$ carreaux.', 'n^2',
            [E('4*n', M_P2_TOUR, 'quatre côtés'), E('2*n', M_P2_DOUBLE, 'double'),
             E('4*n-4', M_P2_BORD, 'bord')],
            [r'Le sol a ${{n}}$ rangées de ${{n}}$ carreaux.',
             r'${{n}} \times {{n}} = {{n}}^2 = {{eval:n^2}}$.'],
            r'Combien de rangées ? Combien de carreaux par rangée ?', [('n', '5..12')]),
     saisie('P2-v1', 'Un potager carré a une aire de ${{eval:a^2}}~\\text{m}^2$.\n\nSon côté mesure'
            ' $?~\\text{m}$.', 'a',
            [E('a^2/2', M_P2_MOITIE, 'moitié'), E('a^2/4', M_P2_QUART, 'quart'),
             E('a^2', M_P2_AIRE, 'aire recopiée')],
            [r'L\'aire d\'un carré de côté $c$ est $c^2$ : on cherche le nombre dont le carré est'
             r' ${{eval:a^2}}$.',
             r'${{a}} \times {{a}} = {{eval:a^2}}$, donc le côté mesure ${{a}}~\text{m}$.'],
            r'Quel nombre, multiplié par lui-même, donne ${{eval:a^2}}$ ?', [('a', '5..12')],
            decimal=True)],
    [], 'Nombre de carreaux d’un sol carré (n de 5 à 12) et côté d’un potager carré d’aire donnée ;'
    ' erreurs prévues : tour, double, bord, aire ÷ 2, aire ÷ 4, aire recopiée', delay=45))

# =============================================================================================
# C. Calculer avec des carrés et des cubes (5-032)
# =============================================================================================

VERSO_C5 = [
    r'On calcule d\'abord les **parenthèses**, puis les **carrés et les cubes**, puis $\times$ et'
    r' $\div$, puis $+$ et $-$.',
    r'$2 \times 3^2 = 2 \times 9 = 18$, mais $(2 \times 3)^2 = 6^2 = 36$.',
    r'$2 + 3^2 = 2 + 9 = 11$.']
ajouter('11-C5-cours-carte-calculer-carres-cubes', modele(
    'Carte : calculer avec des carrés et des cubes', '5-032', N_CALC,
    [carte_v(r'Comment calcule-t-on $2 \times 3^2$ et $(2 \times 3)^2$ ?', VERSO_C5,
             r'Le carré porte-t-il sur $3$ seulement, ou sur $2 \times 3$ ?')],
    [], 'Carte de cours : parenthèses, puis carrés et cubes, puis × et ÷, puis + et − ;'
    ' 2 × 3² = 18, (2 × 3)² = 36, 2 + 3² = 11', intent='course', carte=True))

ajouter('12-C6-vrai-faux-calculs-carres-cubes', modele(
    'Cours : vrai ou faux sur les calculs avec des carrés et des cubes', '5-032', N_CALC,
    [vrai_faux(r'${{k}} \times {{a}}^2 = ({{k}} \times {{a}})^2$', False,
               [r'Sans parenthèses, le carré ne porte que sur ${{a}}$.',
                r'${{k}} \times {{a}}^2 = {{k}} \times {{eval:a^2}} = {{eval:k*a^2}}$, mais'
                r' $({{k}} \times {{a}})^2 = {{eval:k*a}}^2 = {{eval:(k*a)^2}}$.'],
               r'Calcule les deux membres, puis compare.', [('k', '2..5'), ('a', '2..5')]),
     vrai_faux(r'$({{a}} + {{b}})^2 = {{a}}^2 + {{b}}^2$', False,
               [r'On calcule d\'abord la parenthèse.',
                r'$({{a}} + {{b}})^2 = {{eval:a+b}}^2 = {{eval:(a+b)^2}}$, mais ${{a}}^2 + {{b}}^2 ='
                r' {{eval:a^2}} + {{eval:b^2}} = {{eval:a^2+b^2}}$.'],
               r'Calcule les deux membres, puis compare.', [('a', '1..6'), ('b', '1..6')]),
     vrai_faux(r'$3^2 + 4^2 = 5^2$', True,
               [r'$3^2 + 4^2 = 9 + 16 = 25$.', r'$5^2 = 25$ : l\'égalité est vraie.'],
               r'Calcule les deux membres, puis compare.'),
     vrai_faux(r'$10^3 + 1 = 1\,001$', True,
               [r'On calcule d\'abord le cube : $10^3 = 1\,000$.', r'$1\,000 + 1 = 1\,001$.'],
               r'Calcule d\'abord $10^3$.')],
    specs_vf(0, False, {'k': 3, 'a': 4}) + specs_vf(1, False, {'a': 2, 'b': 5})
    + specs_vf(2, True) + specs_vf(3, True),
    'Vrai ou faux : k × a² = (k × a)² (faux) ; (a + b)² = a² + b² (faux) ; 3² + 4² = 5² (vrai) ;'
    ' 10³ + 1 = 1 001 (vrai)', intent='course', delay=20))

ajouter('13-M3-methode-par-ou-commencer', modele(
    'Méthode : par où commencer un calcul avec un carré ou un cube', '5-032', N_CALC,
    [choix('Dans ce calcul, quel calcul fait-on en premier ?\n\n$${{k}} \\times {{a}}^2$$',
           r'${{a}}^2$', [r'${{k}} \times {{a}}$', 'On ne peut pas savoir.'],
           [r'Le carré passe avant la multiplication : il ne porte que sur ${{a}}$.',
            r'On commence donc par ${{a}}^2$. Calculer ${{k}} \times {{a}}$ d\'abord, c\'est aller'
            r' de gauche à droite sans respecter les priorités.'],
           r'Rappelle-toi l\'ordre : parenthèses, puis carrés et cubes, puis $\times$ et $\div$, puis'
           r' $+$ et $-$.', [('k', '2..9'), ('a', '2..9')]),
     choix('Dans ce calcul, quel calcul fait-on en premier ?\n\n$${{a}} + {{b}} \\times {{c}}^2$$',
           r'${{c}}^2$', [r'${{a}} + {{b}}$', r'${{b}} \times {{c}}$'],
           [r'Le carré passe avant la multiplication et l\'addition.',
            r'On commence donc par ${{c}}^2$, puis on multiplie par ${{b}}$, puis on ajoute ${{a}}$.'],
           r'Rappelle-toi l\'ordre : parenthèses, puis carrés et cubes, puis $\times$ et $\div$, puis'
           r' $+$ et $-$.', [('a', '2..9'), ('b', '2..9'), ('c', '2..9')]),
     choix('Dans ce calcul, quel calcul fait-on en premier ?\n\n$$({{a}} + {{b}})^2$$',
           r'${{a}} + {{b}}$', [r'${{a}}^2$', 'On ne peut pas savoir.'],
           [r'Ce qui est entre parenthèses se calcule avant tout le reste.',
            r'On commence donc par ${{a}} + {{b}}$, puis on élève le résultat au carré.'],
           r'Rappelle-toi l\'ordre : parenthèses, puis carrés et cubes, puis $\times$ et $\div$, puis'
           r' $+$ et $-$.', [('a', '2..9'), ('b', '2..9')])],
    specs_choix(0, 'a²', ['k × a', 'on ne peut pas savoir'], {'k': 3, 'a': 5})
    + specs_choix(1, 'c²', ['a + b', 'b × c'], {'a': 4, 'b': 3, 'c': 5})
    + specs_choix(2, 'a + b', ['a²', 'on ne peut pas savoir'], {'a': 3, 'b': 4}),
    'Choix du calcul à faire en premier : k × a² (a²), a + b × c² (c²), (a + b)² (a + b) ; pièges :'
    ' de gauche à droite, la multiplication, l’addition', intent='method', delay=20))

ORDRE_M4 = {0: ['2', '0', '1']}  # relevé par ranger-attendus.ts sous VAR_M4
VAR_M4 = {0: {'a': 7, 'b': 3, 'c': 2}}
_m4 = modele(
    'Méthode : les étapes d’un calcul avec un cube', '5-032', N_CALC,
    [ranger(r'Pour calculer ${{a}} + {{b}} \times {{c}}^3$, range les étapes dans l\'ordre.',
            [r'${{c}}^3 = {{eval:c^3}}$',
             r'${{b}} \times {{eval:c^3}} = {{eval:b*c^3}}$',
             r'${{a}} + {{eval:b*c^3}} = {{eval:a+b*c^3}}$'],
            [r'On calcule d\'abord le cube : ${{c}}^3 = {{eval:c^3}}$.',
             r'Puis la multiplication : ${{b}} \times {{eval:c^3}} = {{eval:b*c^3}}$.',
             r'Enfin l\'addition : ${{a}} + {{eval:b*c^3}} = {{eval:a+b*c^3}}$.'],
            r'Quel calcul passe avant la multiplication et l\'addition ?',
            [('a', '2..20'), ('b', '2..5'), ('c', '2..4')])],
    [], 'Étapes à ranger pour a + b × c³ : le cube, puis le produit, puis la somme',
    intent='method', delay=45)
_m4['testSpecs'] = specs_ranger(0, ORDRE_M4[0], VAR_M4[0])
ajouter('14-M4-methode-etapes-calcul-avec-cube', _m4)

M_A3_SOMME = 'Tu as élevé la somme au carré : ici, chaque nombre est au carré, puis on additionne.'
M_A3_DOUBLE = 'Tu as multiplié par 2 : le carré d’un nombre est ce nombre multiplié par lui-même.'
M_A3_OUBLI = 'Tu as oublié le carré du second nombre.'
M_A3_CARRES = 'Tu as ajouté les carrés : on calcule d’abord la parenthèse, puis on élève au carré.'
M_A3_DOUBLE2 = 'Tu as multiplié la somme par 2 : le carré est la somme multipliée par elle-même.'
M_A3_OUBLI2 = 'Le carré porte sur toute la parenthèse : calcule d’abord la somme, puis son carré.'
M_A3_EXPOS = 'Tu as multiplié par les exposants : le cube et le carré sont des produits de facteurs égaux.'
M_A3_CARRE_CUBE = 'Tu as calculé le carré du premier nombre au lieu de son cube.'
M_A3_DOUBLE3 = 'Tu as multiplié le second nombre par 2 au lieu de calculer son carré.'
ajouter('15-A3-calculer-somme-difference-carres-cubes', modele(
    'Calculer une somme ou une différence de carrés et de cubes', '5-032', N_CALC,
    [saisie('A3-v0', r'$${{a}}^2 + {{b}}^2 = ?$$', 'a^2+b^2',
            [E('(a+b)^2', M_A3_SOMME, '(a + b)²'), E('2*a+2*b', M_A3_DOUBLE, '2a + 2b'),
             E('a^2+b', M_A3_OUBLI, 'a² + b')],
            [r'On calcule d\'abord les carrés, puis on additionne.',
             r'$${{a}}^2 + {{b}}^2 = {{eval:a^2}} + {{eval:b^2}} = {{eval:a^2+b^2}}$$'],
            r'Calcule chaque carré séparément.', [('a', '2..9'), ('b', '2..9')],
            ['a+b>4', 'a^2+b!=2*a+2*b']),
     saisie('A3-v1', r'$$({{a}} + {{b}})^2 = ?$$', '(a+b)^2',
            [E('a^2+b^2', M_A3_CARRES, 'a² + b²'), E('2*(a+b)', M_A3_DOUBLE2, '2 × (a + b)'),
             E('a+b^2', M_A3_OUBLI2, 'a + b²')],
            [r'On calcule d\'abord la parenthèse, puis le carré.',
             r'$$({{a}} + {{b}})^2 = {{eval:a+b}}^2 = {{eval:(a+b)^2}}$$'],
            r'Commence par ce qui est entre parenthèses.', [('a', '2..9'), ('b', '2..9')],
            ['a+b<=12', 'a+b^2!=2*(a+b)', 'a^2+b^2!=2*(a+b)']),
     saisie('A3-v2', r'$${{a}}^3 - {{b}}^2 = ?$$', 'a^3-b^2',
            [E('3*a-2*b', M_A3_EXPOS, '3a − 2b'), E('a^2-b^2', M_A3_CARRE_CUBE, 'a² − b²'),
             E('a^3-2*b', M_A3_DOUBLE3, 'a³ − 2b')],
            [r'On calcule d\'abord le cube et le carré, puis la différence.',
             r'$${{a}}^3 - {{b}}^2 = {{eval:a^3}} - {{eval:b^2}} = {{eval:a^3-b^2}}$$'],
            r'Calcule ${{a}}^3$ et ${{b}}^2$ séparément.', [('a', '3..5'), ('b', '3..9')],
            ['a^3>b^2'])],
    [], 'Calculer a² + b², (a + b)² et a³ − b² ; erreurs prévues : carré de la somme, double,'
    ' carré oublié, exposants multipliés, carré au lieu du cube', instruction='Calcule.', delay=45))

M_P3_DIFF = 'Tu as calculé le carré de la différence des côtés : il faut enlever l’aire du petit carré à celle du grand.'
M_P3_PERI = 'Tu as calculé avec des périmètres : on cherche une aire.'
M_P3_GRAND = 'Tu as oublié d’enlever l’aire du trou.'
M_P3_SOMME = 'Tu as fait un seul grand cube : il y a deux cubes, compte chacun à part.'
M_P3_TRIPLE = 'Tu as multiplié par 3 : un cube de {{a}} petits cubes d’arête en compte {{a}} × {{a}} × {{a}}.'
M_P3_CARRES = 'Tu as compté une seule couche de chaque cube : calcule des cubes, pas des carrés.'
M_P3_TOUT = 'Tu as élevé au carré tout le côté de la terrasse : les 3 dalles sont posées côte à côte, pas en carré.'
M_P3_DOUBLE = 'Tu as multiplié le côté par 2 : l’aire d’une dalle est son côté multiplié par lui-même.'
M_P3_PLUS = 'Tu as ajouté 3 : il faut multiplier l’aire d’une dalle par 3.'
ajouter('16-P3-probleme-carres-cubes-en-situation', modele(
    'Problème : carrés et cubes en situation', '5-032', N_CALC,
    [saisie('P3-v0', 'Dans une plaque carrée de ${{c}}~\\text{cm}$ de côté, on découpe un trou carré'
            ' de ${{d}}~\\text{cm}$ de côté.\n\nLe cadre qui reste a une aire de $?~\\text{cm}^2$.',
            'c^2-d^2',
            [E('(c-d)^2', M_P3_DIFF, '(c − d)²'), E('4*c-4*d', M_P3_PERI, 'périmètres'),
             E('c^2', M_P3_GRAND, 'trou oublié')],
            [r'Aire du cadre = aire de la plaque − aire du trou.',
             r'$${{c}}^2 - {{d}}^2 = {{eval:c^2}} - {{eval:d^2}} = {{eval:c^2-d^2}}$$'],
            r'Calcule l\'aire de la plaque, puis celle du trou.', [('c', '6..12'), ('d', '2..5')],
            ['c-d>=2', 'c-d!=4']),
     saisie('P3-v1', 'On construit deux grands cubes avec des petits cubes : l\'un a ${{a}}$ petits'
            ' cubes sur chaque arête, l\'autre ${{b}}$.\n\nOn utilise en tout $?$ petits cubes.',
            'a^3+b^3',
            [E('(a+b)^3', M_P3_SOMME, '(a + b)³'), E('3*a+3*b', M_P3_TRIPLE, '3a + 3b'),
             E('a^2+b^2', M_P3_CARRES, 'a² + b²')],
            [r'Le premier cube compte ${{a}}^3 = {{eval:a^3}}$ petits cubes, le second'
             r' ${{b}}^3 = {{eval:b^3}}$.',
             r'$${{a}}^3 + {{b}}^3 = {{eval:a^3}} + {{eval:b^3}} = {{eval:a^3+b^3}}$$'],
            r'Compte les petits cubes de chaque grand cube.', [('a', '2..5'), ('b', '2..5')],
            ['a<b']),
     saisie('P3-v2', 'Une terrasse est faite de $3$ dalles carrées de ${{c}}~\\text{dm}$ de côté.'
            '\n\nSon aire est $?~\\text{dm}^2$.', '3*c^2',
            [E('(3*c)^2', M_P3_TOUT, '(3c)²'), E('3*2*c', M_P3_DOUBLE, '3 × 2c'),
             E('c^2+3', M_P3_PLUS, 'c² + 3')],
            [r'Une dalle a une aire de ${{c}}^2 = {{eval:c^2}}~\text{dm}^2$.',
             r'$$3 \times {{c}}^2 = 3 \times {{eval:c^2}} = {{eval:3*c^2}}$$'],
            r'Calcule d\'abord l\'aire d\'une dalle.', [('c', '3..9')])],
    [], 'Aire d’un cadre carré (c² − d²), petits cubes de deux grands cubes (a³ + b³), aire de 3'
    ' dalles carrées (3 × c²) ; erreurs prévues : (c − d)², périmètres, (a + b)³, carrés au lieu des'
    ' cubes, (3c)², double', delay=60))

ajouter('17-P4-probleme-quelle-expression-aire', modele(
    'Problème : quelle expression donne l’aire ?', '5-032', N_CALC,
    [choix('Deux carrés, de ${{a}}~\\text{cm}$ et de ${{b}}~\\text{cm}$ de côté, sont posés côte à'
           ' côte sans se chevaucher.\n\nQuelle expression donne l\'aire totale, en $\\text{cm}^2$ ?',
           r'${{a}}^2 + {{b}}^2$',
           [r'$({{a}} + {{b}})^2$', r'$2 \times {{a}} + 2 \times {{b}}$', r'${{a}} \times {{b}}$'],
           [r'L\'aire totale est la somme des aires des deux carrés : ${{a}}^2 + {{b}}^2$.',
            r'$({{a}} + {{b}})^2$ serait l\'aire d\'un seul carré de ${{eval:a+b}}~\text{cm}$ de côté ;'
            r' $2 \times {{a}} + 2 \times {{b}}$ double les côtés au lieu de les élever au carré ;'
            r' ${{a}} \times {{b}}$ serait l\'aire d\'un rectangle.'],
           r'Calcule l\'aire de chaque carré.', [('a', '2..9'), ('b', '2..9')], ['a<b']),
     choix('On double le côté d\'un carré de ${{c}}~\\text{cm}$ de côté.\n\nQuelle expression donne'
           ' l\'aire du nouveau carré, en $\\text{cm}^2$ ?',
           r'$(2 \times {{c}})^2$',
           [r'$2 \times {{c}}^2$', r'${{c}}^2 + 2$', r'$2 \times {{c}}$'],
           [r'Le nouveau côté mesure $2 \times {{c}}~\text{cm}$ : l\'aire est son carré,'
            r' $(2 \times {{c}})^2$.',
            r'$2 \times {{c}}^2$ est le double de l\'ancienne aire : en doublant le côté, l\'aire est'
            r' multipliée par $4$ ; ${{c}}^2 + 2$ ajoute $2$ ; $2 \times {{c}}$ est une longueur.'],
           r'Quelle est la longueur du nouveau côté ?', [('c', '3..9')])],
    specs_choix(0, 'a² + b²', ['(a + b)²', '2a + 2b', 'a × b'], {'a': 3, 'b': 5})
    + specs_choix(1, '(2c)²', ['2c²', 'c² + 2', '2c'], {'c': 4}),
    'Choix de l’expression d’une aire : deux carrés côte à côte (a² + b²), carré au côté doublé'
    ' ((2c)²) ; pièges : (a + b)², 2a + 2b, a × b, 2c², c² + 2, 2c', delay=45))


# =============================================================================================
# Specs des saisies (variables fixes)
# =============================================================================================

SPECS_SAISIES = {
    '05-A1': [('A1-v0', 0, {'a': 4}), ('A1-v0', 0, {'a': 3}), ('A1-v1', 1, {'a': 3})],
    '06-A2': [('A2-v0', 0, {'a': 2}), ('A2-v0', 0, {'a': 3}), ('A2-v0', 0, {'a': 4}),
              ('A2-v0', 0, {'a': 5}), ('A2-v1', 1, {'p': 3, 'a': 4}), ('A2-v1', 1, {'p': 2, 'a': 7}),
              ('A2-v2', 2, {'p': 2}), ('A2-v2', 2, {'p': 3})],
    '07-P1': [('P1-v0', 0, {'n': 4}), ('P1-v0', 0, {'n': 3}), ('P1-v1', 1, {})],
    '10-P2': [('P2-v0', 0, {'n': 7}), ('P2-v1', 1, {'a': 9})],
    '15-A3': [('A3-v0', 0, {'a': 3, 'b': 5}), ('A3-v1', 1, {'a': 4, 'b': 5}),
              ('A3-v2', 2, {'a': 4, 'b': 5})],
    '16-P3': [('P3-v0', 0, {'c': 9, 'd': 4}), ('P3-v1', 1, {'a': 3, 'b': 4}),
              ('P3-v2', 2, {'c': 5})],
}


# =============================================================================================
# Contrôles par script
# =============================================================================================

def enumerer(domaines, conditions):
    """Tous les tirages d'une liste de domaines `(nom, expression)` et de conditions."""
    def rec(i, env):
        if i == len(domaines):
            if all(_valeur(resoudre(c, env), env) for c in conditions):
                yield dict(env)
            return
        nom, expr = domaines[i]
        texte = resoudre(expr, env)
        if '..' in texte:
            lo, hi = texte.split('..')
            for v in range(int(lo), int(hi) + 1):
                env[nom] = v
                yield from rec(i + 1, env)
            del env[nom]
        else:
            try:
                env[nom] = Fraction(texte.replace(',', '.'))
            except ValueError:
                env[nom] = texte
            yield from rec(i + 1, env)
            del env[nom]
    return rec(0, {})


def controles():
    total = 0
    for nom, domaines, conditions, juste, erreurs in SAISIES:
        n = 0
        for env in enumerer(domaines, conditions):
            j = nombre('{{eval:' + juste + '}}', env)
            errs = [nombre(_ecrire_erreur(e)['answer'], env) for e in erreurs]
            if os.environ.get('DIAG') and (j in errs or len(set(errs)) != len(errs)):
                print('COLLISION', nom, {k: v for k, v in env.items() if not isinstance(v, str)},
                      j, [str(e) for e in errs])
                continue
            assert all(e != j for e in errs), (nom, env, j, errs)
            assert len(set(errs)) == len(errs), (nom, env, j, errs)
            assert j < 10000 and all(abs(e) < 10000 for e in errs), (nom, env, j, errs)
            for x in [j] + errs:
                fmt(x)  # décimal fini, sinon erreur
            n += 1
        assert n, nom
        total += n
    print('tirages vérifiés (saisies) :', total)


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
    # garder l'id d'un fichier déjà créé en prod (create-questions l'écrit)
    if os.path.exists(chemin):
        with open(chemin, encoding='utf-8') as f:
            ancien = json.load(f)
        if 'id' in ancien:
            m = {'id': ancien['id'], **m}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


if __name__ == '__main__':
    controles()
    for nom, m in MODELES:
        cle = nom[:5]
        if cle in SPECS_SAISIES:
            m['testSpecs'] = [s for (n_, vi, var) in SPECS_SAISIES[cle]
                              for s in specs_saisie(n_, vi, var)]
        ecrire(nom, m)
    print(len(MODELES), 'modèles écrits dans', DOSSIER)
