"""Écrit les 15 modèles neufs de la partie 2 « Transformer une expression » du chantier
series-5e-calcul-litteral (5e, « Écrire une règle pour tous les nombres : le calcul littéral ») dans
scripts/questions/5e-series-calcul-litteral/ (préfixes 13 à 27 ; 01–12 et 28–33 viennent d'autres
générateurs, dans le même dossier).

Phase 0 validée par David le 2026-12-21 : docs/archive/wip/series-5e-calcul-litteral-progress.md, section
« Lot des modèles : phase 0 » (C7, C8, M3, C9, C10, M4, P4, C11, C12, M5, P5, C13, C14, M6, P6) ;
textes des variations : docs/wip/questions/series-5e-calcul-litteral-composition.py.

Formes :
- Cours : cartes à retourner (C7, C9, C11, C13 : `courseCard`, modèles à part, non évaluables) et
  vrai/faux (C8, C10, C12, C14 : `melanger: non`, Vrai = 0, Faux = 1). Intention `course`.
- Méthodes (M3 à M6) : choix SIMPLE de la démarche, sans calcul (bonne proposition écrite en premier,
  index 0, options mélangées). Intention `method`.
- Problèmes (P4 à P6) : saisie, trois erreurs prévues par case. Chaque réponse (juste ou erreur) est
  écrite une seule fois, dans la syntaxe du modèle (`4x+{{a}}`, `{{eval:10*n}}`, `{{if}}`), et le même
  texte sert au contrôle : on le résout pour chaque tirage, on le lit comme un polynôme en x (valeurs
  en x = 0, 1, 2, 3, 4) ; sur TOUS les tirages, aucune erreur n'égale la bonne réponse et deux erreurs
  d'une case ne sont jamais égales (`controles`).
- P4 : figure (bloc `figure`), réponse réduite exigée : une forme non réduite est `bad_form`.
  P5 : forme développée exigée (la forme factorisée est `bad_form`).
Un coup de pouce par variation, qui ne donne jamais la réponse. Jamais `courseQuestion`. Variables
sans `e` ni `i`.

Rangement : 5-037 → « Algèbre > Calcul littéral » ; 5-039 → « … > réduction » ; 5-107 →
« … > développement » ; 5-038 → « … > factorisation ».

Usage : python3 docs/wip/questions/series-5e-calcul-litteral-p2.py scripts/questions/5e-series-calcul-litteral
"""
import json
import os
import re
import sys
from fractions import Fraction

DOSSIER = sys.argv[1] if __name__ == '__main__' else None

NL = '\n\n'
VRAI_FAUX = NL + '```choix\nmelanger: non\n- Vrai\n- Faux\n```'
N_CL = 'Algèbre > Calcul littéral'
N_RED = 'Algèbre > Calcul littéral > réduction'
N_DEV = 'Algèbre > Calcul littéral > développement'
N_FAC = 'Algèbre > Calcul littéral > factorisation'
VERT = r'\textcolor{{{color:primary}}}'


# ---------------------------------------------------------------------------------------------
# Évaluation des textes du modèle ({{v}}, {{eval:…}}, {{if:cond|oui|non}})
# ---------------------------------------------------------------------------------------------

def _valeur(expr, env):
    nums = {k: Fraction(v) for k, v in env.items() if not isinstance(v, str)}
    return Fraction(eval(expr.replace('^', '**'), {}, nums))


def _texte_nombre(x):
    x = Fraction(x)
    assert x.denominator == 1, x
    return str(x.numerator)


def _fin_accolades(s, i):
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
                out += _texte_nombre(_valeur(resoudre(corps[5:], env), env))
            else:
                out += _texte_nombre(env[corps])
            i = j
        else:
            out += texte[i]
            i += 1
    return out


def valeurs_poly(tape):
    """Réponse tapée (« 3x(x+4) », « 714 ») → ses valeurs en x = 0..4 : deux polynômes de degré ≤ 4
    sont égaux si et seulement si ces valeurs le sont."""
    s = tape.replace(' ', '').replace(r'\times', '*')
    s = re.sub(r'(?<=[0-9x)])(?=[x(])', '*', s)
    s = s.replace('^', '**')
    assert re.fullmatch(r'[0-9x+\-*()]+', s), tape
    return tuple(Fraction(eval(s, {}, {'x': Fraction(v)})) for v in range(5))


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


def spec_forme(desc, vi, answer, variables):
    s = spec(desc, vi, answer, 'bad_form', variables)
    s['expected']['constraintViolations'] = ['form']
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
    bloc = NL + '```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return tirage({'statement': enonce + bloc, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps},
                   'hint': hint}, variables, conditions)


def vrai_faux(affirmation, vrai, steps, hint, variables=None, conditions=None):
    return tirage({'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
                   'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
                   'hint': hint}, variables, conditions)


def E(answer, message, label):
    """Erreur prévue : `answer` dans la syntaxe du modèle (`4x+{{a}}`, `{{eval:…}}`)."""
    return {'answer': answer, 'message': message, 'label': label}


def G(cond, sinon, sioui):
    """Erreur gardée : `sioui` quand `cond` est vraie, `sinon` sinon (deux E). Condition sans `||`."""
    return {'cond': cond, 'sinon': sinon, 'sioui': sioui}


def _ecrire_erreur(e):
    if 'cond' in e:
        oui, non = _ecrire_erreur(e['sioui']), _ecrire_erreur(e['sinon'])
        return {'answer': '{{if:' + e['cond'] + '|' + oui['answer'] + '|' + non['answer'] + '}}',
                'message': '{{if:' + e['cond'] + '|' + oui['message'] + '|' + non['message'] + '}}',
                'label': non['label'] + ' ; ' + oui['label'] + ' si ' + e['cond']}
    return dict(e)


# Variations à saisie gardées pour les contrôles : nom → (domaines, conditions, juste, erreurs)
SAISIES = {}


def saisie(nom, enonce, juste, erreurs, steps, hint, domaines, conditions=()):
    """Une case à saisie ; `juste` et les erreurs dans la syntaxe du modèle ; trois E ou G."""
    SAISIES[nom] = (domaines, list(conditions), juste, erreurs)
    b = {'expectedAnswer': juste, 'expectedErrors': [_ecrire_erreur(e) for e in erreurs]}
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


def derives(domaines, env):
    """Complète `env` (variables tirées) avec les variables calculées de la variation."""
    env = dict(env)
    for nom, expr in domaines:
        if nom in env:
            continue
        texte = resoudre(expr, env)
        if '..' in texte:
            raise ValueError(f'variable tirée {nom} absente de la spec')
        env[nom] = Fraction(texte)
    return env


# Messages réécrits par le juge (recopiés de l'« obtenu » de `question:specs`) : texte résolu → obtenu
REECRITS = {
    r"Il manque un $x$ : compte les $x$ des trois côtés, $x$, $x$ et $2x$.":
        r"Il manque un $x$ : compte les $x$ des trois côtés, $x$, $x$ et $2 x$.",
}


def specs_saisie(nom, vi, variables):
    """Spec juste + une spec par erreur prévue, sous les variables données."""
    domaines, _, juste, erreurs = SAISIES[nom]
    env = derives(domaines, variables)
    out = [spec('Réponse juste', vi, resoudre(juste, env), 'correct', variables)]
    for e in erreurs:
        w = _ecrire_erreur(e)
        message = resoudre(w['message'], env)
        message = REECRITS.get(message, message)
        out.append(spec('Erreur prévue : ' + w['label'], vi, resoudre(w['answer'], env),
                        'incorrect', variables, message))
    return out


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# =============================================================================================
# 1. Somme ou produit (5-037)
# =============================================================================================

ajouter('13-C7-cours-carte-somme-ou-produit', modele(
    'Carte : somme ou produit', '5-037', N_CL,
    [carte_v(r"Comment savoir si une expression est une somme ou un produit ?",
             [r"C'est la **dernière opération** effectuée qui décide.",
              r"$3x + 2$ est une **somme** : on calcule $3x$, puis on ajoute $2$. $3x$ et $2$ sont ses"
              r" **termes**.",
              r"$3(x + 2)$ est un **produit** : on calcule $x + 2$, puis on multiplie par $3$. $3$ et"
              r" $x + 2$ sont ses **facteurs**.",
              r"$4 + 2(x + 1)$ est une **somme** : la dernière opération est l'addition de $4$."],
             r"Quelle opération fait-on en dernier ?")],
    [], "Carte de cours : la dernière opération décide ; 3x + 2 est une somme (termes 3x et 2) ;"
    " 3(x + 2) est un produit (facteurs 3 et x + 2) ; 4 + 2(x + 1) est une somme", intent='course',
    carte=True))

ajouter('14-C8-vrai-faux-somme-ou-produit', modele(
    'Cours : vrai ou faux sur somme ou produit', '5-037', N_CL,
    [vrai_faux(r"${{k}}(x + {{a}})$ est une somme, parce qu'il y a un signe $+$.", False,
               [r"On calcule d'abord $x + {{a}}$, puis on multiplie par ${{k}}$ : la dernière opération"
                r" est une multiplication.",
                r"${{k}}(x + {{a}})$ est donc un **produit**, de facteurs ${{k}}$ et $x + {{a}}$. Le"
                r" signe $+$ est dans la parenthèse : ce n'est pas la dernière opération."],
               r"Quelle opération fait-on en dernier ?", [('k', '2..9'), ('a', '1..9')]),
     vrai_faux(r"${{k}}x + {{a}}$ est une somme.", True,
               [r"On calcule d'abord ${{k}}x = {{k}} \times x$, puis on ajoute ${{a}}$ : la dernière"
                r" opération est une addition.",
                r"${{k}}x + {{a}}$ est donc une **somme**, de termes ${{k}}x$ et ${{a}}$."],
               r"Quelle opération fait-on en dernier ?", [('k', '2..9'), ('a', '1..9')]),
     vrai_faux(r"$(x + {{a}}) \times {{k}}$ est un produit.", True,
               [r"On calcule d'abord la parenthèse $x + {{a}}$, puis on multiplie par ${{k}}$ : la"
                r" dernière opération est une multiplication.",
                r"$(x + {{a}}) \times {{k}}$ est donc un **produit**, de facteurs $x + {{a}}$ et ${{k}}$."],
               r"Quelle opération fait-on en dernier ?", [('k', '2..9'), ('a', '1..9')])],
    specs_vf(0, False, {'k': 5, 'a': 1}) + specs_vf(1, True, {'k': 2, 'a': 7})
    + specs_vf(2, True, {'k': 4, 'a': 3}),
    "Vrai ou faux : k(x + a) est une somme parce qu'il y a un + (faux) ; kx + a est une somme (vrai) ;"
    " (x + a) × k est un produit (vrai)", intent='course', delay=20))

ajouter('15-M3-methode-somme-ou-produit', modele(
    'Méthode : somme ou produit ?', '5-037', N_CL,
    [choix(r"Pour savoir si ${{a}} + {{k}}(x + {{b}})$ est une somme ou un produit, on cherche…",
           r"la dernière opération effectuée",
           [r"la première opération effectuée", r"le premier signe qu'on lit",
            r"s'il y a des parenthèses"],
           [r"C'est la **dernière** opération effectuée qui décide : ici, on calcule $x + {{b}}$, puis"
            r" on multiplie par ${{k}}$, puis on ajoute ${{a}}$. C'est une **somme**.",
            r"La première opération, le premier signe lu ou la présence de parenthèses ne disent pas ce"
            r" qu'est l'expression : ${{k}}(x + {{b}})$ a des parenthèses et est un produit, alors que"
            r" ${{a}} + {{k}}(x + {{b}})$ en a aussi et est une somme."],
           r"Dans quel ordre fait-on les calculs de cette expression ?",
           [('a', '2..9'), ('k', '2..9'), ('b', '1..9')]),
     choix(r"Dans ${{k}}(x + {{b}})$, la dernière opération effectuée est…",
           r"la multiplication par ${{k}}$",
           [r"l'addition de $x$ et ${{b}}$", r"aucune : il n'y a pas de signe d'opération",
            r"l'addition de ${{k}}$ et $x$"],
           [r"On calcule d'abord la parenthèse $x + {{b}}$, puis on la multiplie par ${{k}}$ : la"
            r" dernière opération est la multiplication. ${{k}}(x + {{b}})$ est un **produit**.",
            r"L'addition de $x$ et ${{b}}$ se fait en premier, pas en dernier ; le signe $\times$ est"
            r" sous-entendu devant la parenthèse, il y a donc bien une opération ; ${{k}}$ et $x$ ne"
            r" s'ajoutent pas."],
           r"Quel signe est sous-entendu entre ${{k}}$ et la parenthèse ?",
           [('k', '2..9'), ('b', '1..9')])],
    specs_choix(0, 'Dernière opération', ['première opération', 'premier signe', 'parenthèses'],
                {'a': 4, 'k': 2, 'b': 1})
    + specs_choix(1, 'Multiplication par k', ['addition x + b', 'aucune', 'addition k + x'],
                  {'k': 3, 'b': 2}),
    "Choisir sans calculer : la dernière opération décide ; dans k(x + b), c'est la multiplication"
    " par k ; pièges : première opération, premier signe, parenthèses", intent='method', delay=20))

# =============================================================================================
# 2. Réduire (5-039)
# =============================================================================================

ajouter('16-C9-cours-carte-reduire', modele(
    'Carte : réduire une expression', '5-039', N_RED,
    [carte_v(r"Comment réduit-on une expression comme $3x + 4 + 5x$ ?",
             [r"On regroupe les termes en $x$ d'une part, les nombres d'autre part :"
              r" $3x + 4 + 5x = 8x + 4$.",
              r"$3x + 5x = 8x$ : on additionne les nombres devant $x$.",
              r"$3x + 5$ ne se réduit pas : un terme en $x$ et un nombre ne s'additionnent pas.",
              r"$x = 1x$, donc $4x - x = 3x$.",
              r"Dans un produit : $2 \times 3x = 6x$ et $x \times x = x^2$."],
             r"Peut-on additionner des $x$ et des nombres ?")],
    [], "Carte de cours : regrouper les termes en x et les nombres ; 3x + 5x = 8x ; 3x + 5 ne se"
    " réduit pas ; x = 1x ; 2 × 3x = 6x ; x × x = x²", intent='course', carte=True))

ajouter('17-C10-vrai-faux-reduction', modele(
    'Cours : vrai ou faux sur la réduction', '5-039', N_RED,
    [vrai_faux(r"${{a}}x + {{b}} = {{eval:a+b}}x$", False,
               [r"${{a}}x$ est un terme en $x$ et ${{b}}$ un nombre : ils ne s'additionnent pas.",
                r"${{a}}x + {{b}}$ ne se réduit pas. Pour $x = 2$, par exemple,"
                r" ${{a}} \times 2 + {{b}} = {{eval:2*a+b}}$, mais ${{eval:a+b}} \times 2 = {{eval:2*(a+b)}}$."],
               r"Essaie avec $x = 2$ : les deux membres sont-ils égaux ?",
               [('a', '2..9'), ('b', '2..9')]),
     vrai_faux(r"$x + x = x^2$", False,
               [r"$x + x$ est une somme : deux fois $x$, donc $x + x = 2x$.",
                r"$x^2 = x \times x$ est un produit. Pour $x = 3$, $x + x = 6$ mais $x^2 = 9$."],
               r"$x + x$, est-ce une somme ou un produit ?"),
     vrai_faux(r"${{a}}x - x = {{eval:a-1}}x$", True,
               [r"$x = 1x$, donc ${{a}}x - x = {{a}}x - 1x$.",
                r"On soustrait les nombres devant $x$ : ${{a}} - 1 = {{eval:a-1}}$, donc"
                r" ${{a}}x - x = {{eval:a-1}}x$."],
               r"Combien y a-t-il de $x$ dans $x$ ?", [('a', '3..9')]),
     vrai_faux(r"${{a}}x \times {{b}} = {{eval:a*b}}x$", True,
               [r"Dans un produit, on multiplie les nombres entre eux : ${{a}} \times {{b}} = {{eval:a*b}}$.",
                r"Donc ${{a}}x \times {{b}} = {{eval:a*b}}x$."],
               r"Écris ${{a}}x \times {{b}}$ comme ${{a}} \times x \times {{b}}$.",
               [('a', '2..9'), ('b', '2..9')])],
    specs_vf(0, False, {'a': 3, 'b': 2}) + specs_vf(1, False) + specs_vf(2, True, {'a': 7})
    + specs_vf(3, True, {'a': 2, 'b': 3}),
    "Vrai ou faux : ax + b = (a + b)x (faux) ; x + x = x² (faux, 2x) ; ax − x = (a − 1)x (vrai) ;"
    " ax × b = (ab)x (vrai)", intent='course', delay=20))

ajouter('18-M4-methode-reduire-somme', modele(
    'Méthode : réduire une somme', '5-039', N_RED,
    [choix(r"Pour réduire ${{a}}x + {{b}} + {{c}}x + {{d}}$, on…",
           r"regroupe les termes en $x$ d'une part, les nombres d'autre part",
           [r"additionne tous les nombres : ${{eval:a+b+c+d}}x$",
            r"calcule de gauche à droite : ${{eval:a+b}}x + {{c}}x + {{d}}$",
            r"ne peut pas : il y a des $x$ et des nombres"],
           [r"On regroupe ${{a}}x + {{c}}x = {{eval:a+c}}x$ d'une part, ${{b}} + {{d}} = {{eval:b+d}}$"
            r" d'autre part : on obtient ${{eval:a+c}}x + {{eval:b+d}}$.",
            r"Tout additionner mélange les $x$ et les nombres ; ${{a}}x + {{b}}$ ne donne pas"
            r" ${{eval:a+b}}x$ ; et on peut réduire, à condition de ne pas mélanger les deux sortes de"
            r" termes."],
           r"Quels termes peut-on additionner entre eux ?",
           [('a', '2..6'), ('b', '1..9'), ('c', '2..6'), ('d', '1..9')]),
     choix(r"Pour réduire ${{a}}x - x$, on pense que…",
           r"$x = 1x$",
           [r"$x = 0$", r"on ne peut pas : il n'y a pas de nombre devant $x$", r"$x = x^2$"],
           [r"Devant $x$, le nombre $1$ est sous-entendu : $x = 1x$. Donc"
            r" ${{a}}x - x = {{a}}x - 1x = {{eval:a-1}}x$.",
            r"$x$ n'est pas nul ; l'absence de nombre devant $x$ veut dire $1$, pas « rien » ; et"
            r" $x^2 = x \times x$ n'a rien à voir ici."],
           r"Quel nombre est sous-entendu devant $x$ ?", [('a', '3..9')])],
    specs_choix(0, 'Regrouper', ['tout additionner', 'de gauche à droite', 'impossible'],
                {'a': 3, 'b': 4, 'c': 2, 'd': 1})
    + specs_choix(1, 'x = 1x', ['x = 0', 'impossible', 'x = x²'], {'a': 4}),
    "Choisir sans calculer : regrouper les termes en x et les nombres ; x = 1x ; pièges : tout"
    " additionner, de gauche à droite, on ne peut pas, x = 0", intent='method', delay=20))

FIG_TRIANGLE = (
    '```figure\nfenetre: -1.5 ; 10.5 ; -1.5 ; 5.5\ngrille: non\n'
    'description: Un triangle dont les côtés sont marqués x, x + {{a}} et 2x. La figure n\'est pas en'
    ' vraie grandeur.\n---\n'
    'A = point(0, 0, visible=faux)\nB = point(8, 0, visible=faux)\nC = point(3, 4.5, visible=faux)\n'
    'polygone(A, B, C)\n'
    'texte(4, -0.7, "2x")\ntexte(0.8, 2.6, "x")\ntexte(7, 2.6, "x + {{a}}")\n```')
FIG_RECTANGLE = (
    '```figure\nfenetre: -1 ; 12.5 ; -1.5 ; 4.5\ngrille: non\n'
    'description: Un rectangle dont la longueur est marquée 3x et la largeur x + {{b}}. La figure n\'est'
    ' pas en vraie grandeur.\n---\n'
    'A = point(0, 0, visible=faux)\nB = point(9, 0, visible=faux)\nC = point(9, 3, visible=faux)\n'
    'D = point(0, 3, visible=faux)\npolygone(A, B, C, D)\n'
    'angle(B, A, D, marque="carre")\nangle(C, B, A, marque="carre")\n'
    'angle(D, C, B, marque="carre")\nangle(A, D, C, marque="carre")\n'
    'texte(4.5, -0.7, "3x")\ntexte(10.6, 1.5, "x + {{b}}")\n```')

ajouter('19-P4-probleme-reduire-perimetre', modele(
    'Problème : réduire un périmètre', '5-039', N_RED,
    [saisie('P4-v0', r"Les côtés de ce triangle mesurent $x$, $x + {{a}}$ et $2x$." + NL + FIG_TRIANGLE
            + NL + r"Son périmètre, sous forme réduite, est $P = ?$.", '4x+{{a}}',
            [E('3x+{{a}}', r"Il manque un $x$ : compte les $x$ des trois côtés, $x$, $x$ et $2x$.",
               'un x oublié'),
             E('4x', r"Tu as oublié le nombre ${{a}}$ : il reste dans le périmètre.", 'nombre oublié'),
             E('4x+{{eval:2*a}}', r"Le nombre ${{a}}$ n'est que dans un côté, $x + {{a}}$ : il compte une"
               r" seule fois.", 'nombre compté deux fois')],
            [r"Le périmètre est la somme des longueurs des trois côtés : $P = x + (x + {{a}}) + 2x$.",
             r"On regroupe les termes en $x$ : $x + x + 2x = 4x$ ; le nombre ${{a}}$ reste seul.",
             r"$P = " + VERT + r"{4x + {{a}}}$."],
            r"Additionne les trois côtés, puis regroupe les termes en $x$ et les nombres.",
            [('a', '2..9')]),
     saisie('P4-v1', r"Ce rectangle a pour côtés $3x$ et $x + {{b}}$." + NL + FIG_RECTANGLE + NL
            + r"Son périmètre, sous forme réduite, est $P = ?$.", '8x+{{eval:2*b}}',
            [E('4x+{{b}}', r"Tu as ajouté deux côtés seulement : un rectangle en a quatre, deux de"
               r" chaque longueur.", 'demi-périmètre'),
             E('8x+{{b}}', r"Le nombre ${{b}}$ est dans deux côtés : il compte deux fois.",
               'nombre compté une fois'),
             E('3x(x+{{b}})', r"Tu as multiplié la longueur par la largeur, comme pour l'aire : le"
               r" périmètre est la somme des côtés.", 'aire')],
            [r"Le périmètre est la somme des longueurs des quatre côtés :"
             r" $P = 3x + (x + {{b}}) + 3x + (x + {{b}})$.",
             r"On regroupe les termes en $x$ : $3x + x + 3x + x = 8x$ ; et les nombres :"
             r" ${{b}} + {{b}} = {{eval:2*b}}$.",
             r"$P = " + VERT + r"{8x + {{eval:2*b}}}$."],
            r"Un rectangle a quatre côtés : écris-les tous, puis regroupe.",
            [('b', '2..9')])],
    [], "Périmètre réduit d'un triangle de côtés x, x + a, 2x (4x + a) et d'un rectangle de côtés 3x"
    " et x + b (8x + 2b), figure ; erreurs prévues : un x oublié, nombre oublié ou compté deux fois,"
    " demi-périmètre, aire", delay=60))

# =============================================================================================
# 3. Développer (5-107)
# =============================================================================================

ajouter('20-C11-cours-carte-developper', modele(
    'Carte : développer avec k(a + b)', '5-107', N_DEV,
    [carte_v(r"Comment développe-t-on $k(a + b)$ et $k(a - b)$ ?",
             [r"**Développer**, c'est transformer un **produit** en **somme**.",
              r"$k(a + b) = ka + kb$ et $k(a - b) = ka - kb$ : on multiplie $k$ par **chaque** terme"
              r" de la parenthèse.",
              r"Exemple : $4(x + 3) = 4 \times x + 4 \times 3 = 4x + 12$.",
              r"On réduit ensuite si c'est possible : $2(x + 1) + 3x = 2x + 2 + 3x = 5x + 2$."],
             r"Par quoi faut-il multiplier $k$ ?")],
    [], "Carte de cours : développer = produit → somme ; k(a + b) = ka + kb, k(a − b) = ka − kb ;"
    " 4(x + 3) = 4x + 12 ; réduire ensuite", intent='course', carte=True))

ajouter('21-C12-vrai-faux-developper', modele(
    'Cours : vrai ou faux sur le développement avec k(a + b)', '5-107', N_DEV,
    [vrai_faux(r"${{k}}(x + {{a}}) = {{k}}x + {{a}}$", False,
               [r"On multiplie ${{k}}$ par **chaque** terme de la parenthèse : le nombre ${{a}}$ aussi.",
                r"${{k}}(x + {{a}}) = {{k}} \times x + {{k}} \times {{a}} = {{k}}x + {{eval:k*a}}$."],
               r"Le nombre ${{a}}$ est-il multiplié par ${{k}}$ ?", [('k', '2..9'), ('a', '2..9')]),
     vrai_faux(r"${{k}}(x - {{a}}) = {{k}}x - {{eval:k*a}}$", True,
               [r"On multiplie ${{k}}$ par $x$, puis ${{k}}$ par ${{a}}$, et on garde la soustraction.",
                r"${{k}}(x - {{a}}) = {{k}} \times x - {{k}} \times {{a}} = {{k}}x - {{eval:k*a}}$."],
               r"Multiplie ${{k}}$ par chaque terme de la parenthèse.",
               [('k', '2..9'), ('a', '2..9')]),
     vrai_faux(r"Développer, c'est transformer une somme en produit.", False,
               [r"C'est l'inverse : développer transforme un **produit**, comme $3(x + 2)$, en une"
                r" **somme**, comme $3x + 6$.",
                r"Transformer une somme en produit, c'est **factoriser**."],
               r"Que devient $3(x + 2)$ quand on le développe ?"),
     vrai_faux(r"${{k}}(x + {{a}}) = {{k}}x + {{eval:k+a}}$", False,
               [r"On a ajouté ${{k}}$ et ${{a}}$ : il faut les **multiplier**.",
                r"${{k}}(x + {{a}}) = {{k}}x + {{k}} \times {{a}} = {{k}}x + {{eval:k*a}}$."],
               r"Le second terme est-il ${{k}} + {{a}}$ ou ${{k}} \times {{a}}$ ?",
               [('k', '2..5'), ('a', '3..9')])],
    specs_vf(0, False, {'k': 3, 'a': 4}) + specs_vf(1, True, {'k': 5, 'a': 2}) + specs_vf(2, False)
    + specs_vf(3, False, {'k': 2, 'a': 3}),
    "Vrai ou faux : k(x + a) = kx + a (faux) ; k(x − a) = kx − ka (vrai) ; développer transforme une"
    " somme en produit (faux) ; k(x + a) = kx + (k + a) (faux)", intent='course', delay=20))

ajouter('22-M5-methode-developper', modele(
    'Méthode : développer avec k(a + b)', '5-107', N_DEV,
    [choix(r"Pour développer ${{k}}(x + {{a}})$, on…",
           r"multiplie ${{k}}$ par $x$, puis ${{k}}$ par ${{a}}$, et on ajoute les deux produits",
           [r"multiplie ${{k}}$ par $x$ seulement",
            r"ajoute ${{k}}$, $x$ et ${{a}}$",
            r"calcule ${{k}} \times x \times {{a}}$"],
           [r"$k(a + b) = ka + kb$ : ${{k}}$ multiplie **chaque** terme de la parenthèse, et on ajoute"
            r" les produits : ${{k}}x + {{eval:k*a}}$.",
            r"Multiplier $x$ seulement oublie le second terme ; ajouter ${{k}}$ ne développe pas ; et"
            r" $x$ et ${{a}}$ sont ajoutés dans la parenthèse, pas multipliés."],
           r"Combien de termes la parenthèse contient-elle ?", [('k', '2..9'), ('a', '2..9')]),
     choix(r"Quand on développe ${{k}}(x - {{a}})$, le second terme est…",
           r"$- {{k}} \times {{a}}$, c'est-à-dire $- {{eval:k*a}}$",
           [r"$- {{a}}$", r"$+ {{eval:k*a}}$", r"${{k}} - {{a}}$"],
           [r"On multiplie ${{k}}$ par ${{a}}$ et on garde la soustraction :"
            r" ${{k}}(x - {{a}}) = {{k}}x - {{eval:k*a}}$.",
            r"$- {{a}}$ oublie de multiplier par ${{k}}$ ; $+ {{eval:k*a}}$ change la soustraction en"
            r" addition ; ${{k}} - {{a}}$ soustrait au lieu de multiplier."],
           r"Que devient ${{a}}$ quand on le multiplie par ${{k}}$ ? Et le signe $-$ ?",
           [('k', '2..9'), ('a', '2..9')], ['k!=a'])],
    specs_choix(0, 'Chaque terme', ['x seulement', 'addition', 'k × x × a'], {'k': 4, 'a': 3})
    + specs_choix(1, '− k × a', ['− a', '+ ka', 'k − a'], {'k': 6, 'a': 2}),
    "Choisir sans calculer : multiplier k par chaque terme ; le second terme de k(x − a) est − k × a ;"
    " pièges : x seulement, tout ajouter, − a, + ka", intent='method', delay=20))

ajouter('23-P5-probleme-developper-calculer-vite', modele(
    'Problème : développer pour calculer vite', '5-107', N_DEV,
    [saisie('P5-v0', r"On écrit $102 = 100 + 2$ pour calculer de tête en développant :"
            + NL + r"$${{k}} \times 102 = ?$$", '{{eval:102*k}}',
            [E('{{eval:100*k+2}}', r"Le $2$ aussi est multiplié par ${{k}}$ : on ajoute ${{k}} \times 2$,"
               r" pas $2$.", 'second terme non multiplié'),
             E('{{eval:12*k}}', r"$102 = 100 + 2$ : le premier produit est ${{k}} \times 100$, pas"
               r" ${{k}} \times 10$.", '102 lu comme 12'),
             E('{{eval:100*k}}', r"Tu as calculé ${{k}} \times 100$ : il reste à ajouter"
               r" ${{k}} \times 2$.", 'second produit oublié')],
            [r"${{k}} \times 102 = {{k}} \times (100 + 2) = {{k}} \times 100 + {{k}} \times 2$.",
             r"${{eval:100*k}} + {{eval:2*k}} = " + VERT + r"{ {{eval:102*k}} }$."],
            r"Développe ${{k}} \times (100 + 2)$.", [('k', '3..9')]),
     saisie('P5-v1', r"Un jardin rectangulaire mesure ${{k}}~\text{m}$ de large et"
            r" $x + {{b}}~\text{m}$ de long." + NL
            + r"Son aire, sous forme développée, est $?~\text{m}^2$.", '{{k}}x+{{eval:k*b}}',
            [E('{{k}}x+{{b}}', r"Le nombre ${{b}}$ aussi est multiplié par ${{k}}$ : la seconde partie"
               r" du jardin a pour aire ${{k}} \times {{b}}$.", 'second terme non multiplié'),
             E('{{k}}+x+{{b}}', r"Une aire se calcule en multipliant la largeur par la longueur, pas en"
               r" les ajoutant.", 'tout ajouté'),
             E('x+{{eval:k*b}}', r"Le terme $x$ aussi est multiplié par ${{k}}$ : la première partie du"
               r" jardin a pour aire ${{k}} \times x$.", 'premier terme non multiplié')],
            [r"Aire = largeur × longueur $= {{k}}(x + {{b}})$.",
             r"On développe : ${{k}} \times x + {{k}} \times {{b}} = " + VERT
             + r"{ {{k}}x + {{eval:k*b}} }$."],
            r"Écris l'aire comme un produit, puis multiplie ${{k}}$ par chaque terme.",
            [('k', '2..9'), ('b', '3..9')])],
    [], "Calcul mental k × 102 = k × 100 + k × 2 (k de 3 à 9) ; aire d'un jardin k(x + b) écrite"
    " développée ; erreurs prévues : second terme non multiplié, 102 lu comme 12, second produit"
    " oublié, tout ajouté, premier terme non multiplié", delay=45))

# =============================================================================================
# 4. Factoriser (5-038)
# =============================================================================================

ajouter('24-C13-cours-carte-factoriser', modele(
    'Carte : factoriser avec k(a + b)', '5-038', N_FAC,
    [carte_v(r"Comment factorise-t-on $ka + kb$ et $ka - kb$ ?",
             [r"**Factoriser**, c'est transformer une **somme** en **produit**.",
              r"$ka + kb = k(a + b)$ et $ka - kb = k(a - b)$ : on repère le **facteur commun** $k$.",
              r"Exemple : $5x + 15 = 5 \times x + 5 \times 3 = 5(x + 3)$.",
              r"On vérifie en développant : $5(x + 3) = 5x + 15$."],
             r"Quel nombre se trouve dans les deux termes de $5x + 15$ ?")],
    [], "Carte de cours : factoriser = somme → produit ; ka + kb = k(a + b), ka − kb = k(a − b) ;"
    " facteur commun ; 5x + 15 = 5(x + 3) ; vérifier en développant", intent='course', carte=True))

ajouter('25-C14-vrai-faux-factoriser', modele(
    'Cours : vrai ou faux sur la factorisation avec k(a + b)', '5-038', N_FAC,
    [vrai_faux(r"Factoriser, c'est transformer une somme en produit.", True,
               [r"Factoriser transforme une **somme**, comme $3x + 6$, en un **produit**, comme"
                r" $3(x + 2)$.",
                r"L'inverse, d'un produit vers une somme, c'est **développer**."],
               r"Que devient $3x + 6$ quand on le factorise ?"),
     vrai_faux(r"${{k}}x + {{k}} \times {{a}} = {{k}}(x + {{a}})$", True,
               [r"${{k}}$ est un facteur commun aux deux termes : ${{k}} \times x$ et ${{k}} \times {{a}}$.",
                r"Donc ${{k}}x + {{k}} \times {{a}} = {{k}}(x + {{a}})$ ; en développant, on retrouve bien"
                r" ${{k}}x + {{eval:k*a}}$."],
               r"Développe ${{k}}(x + {{a}})$ et compare.", [('k', '2..9'), ('a', '2..9')]),
     vrai_faux(r"${{k}}x + {{k}} = {{k}}x$", False,
               [r"${{k}} = {{k}} \times 1$ : ${{k}}x + {{k}} = {{k}} \times x + {{k}} \times 1"
                r" = {{k}}(x + 1)$.",
                r"Le terme ${{k}}$ ne disparaît pas : ${{k}}x$ ne vaut pas ${{k}}x + {{k}}$."],
               r"Écris ${{k}}$ comme ${{k}} \times 1$.", [('k', '2..9')])],
    specs_vf(0, True) + specs_vf(1, True, {'k': 4, 'a': 7}) + specs_vf(2, False, {'k': 3}),
    "Vrai ou faux : factoriser transforme une somme en produit (vrai) ; kx + k × a = k(x + a) (vrai) ;"
    " kx + k = kx (faux, k(x + 1))", intent='course', delay=20))

ajouter('26-M6-methode-factoriser', modele(
    'Méthode : factoriser avec k(a + b)', '5-038', N_FAC,
    [choix(r"Pour factoriser ${{k}}x + {{k}} \times {{a}}$, on cherche d'abord…",
           r"le facteur commun aux deux termes",
           [r"le plus grand nombre de l'expression",
            r"la somme de ${{k}}x$ et ${{eval:k*a}}$",
            r"le développement de l'expression"],
           [r"Factoriser, c'est écrire $ka + kb = k(a + b)$ : on repère d'abord le facteur commun, ici"
            r" ${{k}}$, puis ${{k}}x + {{k}} \times {{a}} = {{k}}(x + {{a}})$.",
            r"Le plus grand nombre n'est pas forcément commun aux deux termes ; ${{k}}x$ et"
            r" ${{eval:k*a}}$ ne s'additionnent pas ; développer, c'est l'opération inverse."],
           r"Quel nombre se trouve dans les deux termes ?", [('k', '2..9'), ('a', '2..9')]),
     choix(r"Pour vérifier une factorisation, on…",
           r"développe le résultat et on le compare à l'expression de départ",
           [r"remplace $x$ par $0$ seulement", r"refait la factorisation de la même façon",
            r"vérifie que le résultat contient une parenthèse"],
           [r"Développer défait la factorisation : si on retrouve l'expression de départ, elle est juste.",
            r"Remplacer $x$ par $0$ ne teste qu'une valeur ; refaire le même calcul refait souvent la même"
            r" erreur ; une parenthèse ne prouve rien."],
           r"Quelle opération défait une factorisation ?")],
    specs_choix(0, 'Facteur commun', ['plus grand nombre', 'somme', 'développement'],
                {'k': 6, 'a': 4})
    + specs_choix(1, 'Développer', ['x = 0', 'refaire', 'parenthèse']),
    "Choisir sans calculer : chercher le facteur commun ; vérifier en développant ; pièges : plus"
    " grand nombre, additionner, développer, x = 0, refaire", intent='method', delay=20))

ajouter('27-P6-probleme-factoriser-calculer-vite', modele(
    'Problème : factoriser pour calculer vite', '5-038', N_FAC,
    [saisie('P6-v0', r"En factorisant, ce calcul se fait de tête :"
            + NL + r"$${{n}} \times {{a}} + {{n}} \times {{eval:10-a}} = ?$$", '{{eval:10*n}}',
            [E('{{eval:n*a+10-a}}', r"Le nombre ${{eval:10-a}}$ est lui aussi multiplié par ${{n}}$ : ne"
               r" l'ajoute pas seul.", 'second produit oublié'),
             E('{{eval:n+10}}', r"${{n}}$ multiplie la somme : ${{n}} \times ({{a}} + {{eval:10-a}})$, pas"
               r" ${{n}} + 10$.", 'facteur ajouté'),
             E('{{eval:n*a*(10-a)}}', r"Avec le facteur commun ${{n}}$, on ajoute ${{a}}$ et"
               r" ${{eval:10-a}}$, on ne les multiplie pas.", 'facteurs multipliés')],
            [r"${{n}}$ est un facteur commun aux deux produits :"
             r" ${{n}} \times {{a}} + {{n}} \times {{eval:10-a}} = {{n}} \times ({{a}} + {{eval:10-a}})$.",
             r"${{n}} \times 10 = " + VERT + r"{ {{eval:10*n}} }$."],
            r"Quel nombre se trouve dans les deux produits ?", [('n', '12..98'), ('a', '2..8')]),
     saisie('P6-v1', r"Une classe commande ${{k}}$ classeurs à ${{a}}$ € et ${{k}}$ trousses à ${{b}}$ €."
            + NL + r"Le prix total est $?$ €.", '{{eval:k*(a+b)}}',
            [E('{{eval:k*a+b}}', r"Les ${{k}}$ trousses coûtent ${{k}} \times {{b}}$ €, pas ${{b}}$ €.",
               'second produit oublié'),
             E('{{eval:a+b}}', r"Tu as le prix d'un classeur et d'une trousse : il y en a ${{k}}$ de"
               r" chaque.", "nombre d'objets oublié"),
             E('{{eval:k+a+b}}', r"${{k}}$ est un nombre d'objets : on multiplie le prix d'un objet par"
               r" ${{k}}$.", 'tout ajouté')],
            [r"Prix total : ${{k}} \times {{a}} + {{k}} \times {{b}}$.",
             r"${{k}}$ est un facteur commun : ${{k}} \times ({{a}} + {{b}}) = {{k}} \times 10 = "
             + VERT + r"{ {{eval:10*k}} }$ €."],
            r"Combien coûtent un classeur et une trousse ensemble ?",
            [('k', '2..9'), ('a', '3..7'), ('b', '{{eval:10-a}}')])],
    [], "Calcul mental n × a + n × (10 − a) = 10n ; prix de k classeurs à a € et k trousses à b €"
    " (a + b = 10) ; erreurs prévues : second produit oublié, facteur ajouté, facteurs multipliés,"
    " nombre d'objets oublié, tout ajouté", delay=45))


# =============================================================================================
# Specs des saisies (variables fixes) et des formes refusées
# =============================================================================================

SPECS_SAISIES = {
    '19-P4': [('P4-v0', 0, {'a': 3}), ('P4-v1', 1, {'b': 4})],
    '23-P5': [('P5-v0', 0, {'k': 7}), ('P5-v1', 1, {'k': 4, 'b': 5})],
    '27-P6': [('P6-v0', 0, {'n': 37, 'a': 8}), ('P6-v1', 1, {'k': 3, 'a': 4})],
}
SPECS_FORMES = {
    '19-P4': [spec_forme('Forme non réduite refusée', 0, 'x+x+3+2x', {'a': 3}),
              spec_forme('Forme non réduite refusée', 1, '3x+x+4+3x+x+4', {'b': 4})],
    '23-P5': [spec_forme('Forme factorisée refusée', 1, '4(x+5)', {'k': 4, 'b': 5})],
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
            env[nom] = Fraction(texte)
            yield from rec(i + 1, env)
            del env[nom]
    return rec(0, {})


def controles():
    total = 0
    for nom, (domaines, conditions, juste, erreurs) in SAISIES.items():
        assert len(erreurs) == 3, nom
        n = 0
        for env in enumerer(domaines, conditions):
            j = valeurs_poly(resoudre(juste, env))
            errs = [valeurs_poly(resoudre(_ecrire_erreur(e)['answer'], env)) for e in erreurs]
            assert all(e != j for e in errs), (nom, env, j, errs)
            assert len(set(errs)) == len(errs), (nom, env, errs)
            assert abs(j[0]) < 10000 and all(abs(e[0]) < 10000 for e in errs), (nom, env)
            for e in erreurs:
                m = resoudre(_ecrire_erreur(e)['message'], env)
                assert '{{' not in m, (nom, m)
            n += 1
        assert n, nom
        print(f'  {nom} : {n} tirages')
        total += n
    # aucune variable `e` ni `i`
    for nom, m in MODELES:
        for v in m['variations']:
            for var in v.get('variables', []):
                assert var['name'] not in ('e', 'i'), (nom, var)
            for s in v['correction']['steps']:
                assert not re.match(r'\s*\d+\.', s), (nom, s)
            assert v.get('hint'), nom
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
                              for s in specs_saisie(n_, vi, var)] + SPECS_FORMES.get(cle, [])
        ecrire(nom, m)
    print(len(MODELES), 'modèles écrits dans', DOSSIER)
