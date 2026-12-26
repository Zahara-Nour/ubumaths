"""Écrit les 28 modèles neufs du chantier series-5e-proportionnalite (5e, « Raisonner sur des parts :
proportionnalité et pourcentages ») dans scripts/questions/5e-series-proportionnalite/.

Phase 0 validée par David le 2026-12-19 : docs/wip/series-5e-proportionnalite-progress.md, section « Lot des
modèles : phase 0 », groupes A à E (C1 à C10, M1 à M8, A1 à A5, P1 à P5).

Formes (comme le lot series-5e-fractions) :
- Cours : cartes à retourner (C1, C3, C5, C7, C9 : `courseCard`, modèles à part, non évaluables) et vrai/faux
  (C2, C4, C6, C8, C10 : `melanger: non`, Vrai = 0, Faux = 1). Intention `course`.
- Méthodes : choix SIMPLE de la démarche (bonne proposition écrite en premier, index 0), ou étapes à ranger
  (M1, M6 : ordre affiché relevé par scripts/questions/ranger-attendus.ts). Intention `method`.
- Applications à saisie (trois erreurs prévues par case). Problèmes : P1, P4 choix nommé ; P2, P3, P5 saisie.
Un coup de pouce par variation, qui ne donne jamais la réponse. Jamais `courseQuestion`.

Une erreur prévue est reconnue PAR SA VALEUR : le contrôle compare des valeurs, sur TOUS les tirages : aucune
erreur égale à la bonne réponse, aucune égale à une autre de sa case.

Rangement : 5-090, 5-141 → « caractérisation » ; 5-089 → « Situations de proportionnalité » ; 5-088 →
« coefficient de proportionnalité » ; 5-085, 5-086, 5-140 → « calculs de pourcentages ».

Usage : python3 docs/wip/questions/series-5e-proportionnalite.py scripts/questions/5e-series-proportionnalite
"""
import json
import math
import os
import re
import sys
from fractions import Fraction

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
N_CA = 'Proportionnalité > Situations de proportionnalité > caractérisation'
N_SP = 'Proportionnalité > Situations de proportionnalité'
N_CO = 'Proportionnalité > Situations de proportionnalité > coefficient de proportionnalité'
N_PC = 'Proportionnalité > Pourcentages > calculs de pourcentages'
SOL = r'\textcolor{{{color:primary.0}}}'


# ---------------------------------------------------------------------------------------------
# Briques (celles du lot series-5e-fractions)
# ---------------------------------------------------------------------------------------------

def spec(desc, vi, answers, status, variables=None, message=None, violations=None):
    s = {'description': desc, 'variationIndex': vi,
         'variables': {k: str(v) for k, v in (variables or {}).items()},
         'answers': answers if isinstance(answers, list) else [answers],
         'expected': {'status': status}}
    if message:
        s['expected']['expectedErrorMessage'] = message
    if violations:
        s['expected']['constraintViolations'] = violations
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


def choix_fixe(enonce, options, reponse, steps, hint, variables=None, conditions=None):
    """Case choix non mélangée (options nommées) : `reponse` = index, éventuellement en {{if}}."""
    bloc = '\n\n```choix\nmelanger: non\n' + ''.join('- ' + o + '\n' for o in options) + '```'
    return tirage({'statement': enonce + bloc, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': reponse}], 'correction': {'steps': steps},
                   'hint': hint}, variables, conditions)


def vrai_faux(affirmation, vrai, steps, hint, variables=None, conditions=None):
    return tirage({'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
                   'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
                   'hint': hint}, variables, conditions)


def ranger(enonce, etapes, steps, hint, variables=None, conditions=None, signe='aucun'):
    bloc = f'\n\n```ranger\nsigne: {signe}\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return tirage({'statement': enonce + bloc, 'variables': [], 'conditions': [],
                   'correction': {'steps': steps}, 'hint': hint}, variables, conditions)


def saisie(enonce, cases, steps, hint, variables=None, conditions=None, decimales=()):
    """`cases` = [(réponse juste, [E(…)])], une par case de l'énoncé ; `decimales` = indices des cases dont la
    réponse peut être décimale (acceptDecimal)."""
    blanks = []
    for k, (j, errs) in enumerate(cases):
        b = {'expectedAnswer': j, 'expectedErrors': errs}
        if k in decimales:
            b['acceptDecimal'] = True
        blanks.append(b)
    return tirage({'statement': enonce, 'variables': [], 'conditions': [], 'blanks': blanks,
                   'correction': {'steps': steps}, 'hint': hint}, variables, conditions)


def E(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai, variables=None):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct', variables),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect', variables)]


def specs_ranger(vi, juste, variables=None, desc_faux='deuxième et troisième étapes échangées'):
    """`juste` = places dans l'ordre affiché (ranger-attendus.ts)."""
    faux_un = list(juste)
    faux_un[1], faux_un[2] = faux_un[2], faux_un[1]
    out = [spec("Dans l'ordre", vi, juste, 'correct', variables),
           spec('Erreur : ' + desc_faux, vi, faux_un, 'incorrect', variables)]
    affiche = [str(k) for k in range(len(juste))]
    if affiche != juste and affiche != faux_un:
        out.append(spec('Erreur : ordre affiché recopié', vi, affiche, 'incorrect', variables))
    return out


# ---------------------------------------------------------------------------------------------
# Évaluer réponses, erreurs et conditions TELLES QU'ÉCRITES dans le modèle
# ---------------------------------------------------------------------------------------------

def _gcd(a, b):
    return math.gcd(int(a), int(b))


GLOBALS = {'mod': lambda a, b: a % b, 'abs': abs, 'min': min, 'max': max,
           'floor': lambda a: math.floor(a), 'gcd': _gcd, '__builtins__': {}}
_CACHE = {}


def _code(texte):
    if texte not in _CACHE:
        s = re.sub(r'\{\{eval:([^{}]*?)(;d)?\}\}', r'(\1)', texte)
        s = re.sub(r'\{\{(\w+)\}\}', r'(\1)', s)
        s = re.sub(r'\\frac\{([^{}]*)\}\{([^{}]*)\}', r'((\1)/(\2))', s)
        s = s.replace('^', '**').replace('&&', ' and ')
        _CACHE[texte] = compile(s, texte, 'eval')
    return _CACHE[texte]


def valeur(texte, env):
    return Fraction(eval(_code(texte), GLOBALS, env))


def condition(texte, env):
    return bool(eval(_code(texte), GLOBALS, env))


def _plage(expr, env):
    if expr.startswith('eval:'):
        return [valeur(expr[5:], env)]
    if '|' in expr:
        return [Fraction(int(x)) for x in expr.split('|')]
    if '..' in expr:
        lo, hi = expr.split('..')
        return range(int(valeur(lo, env)), int(valeur(hi, env)) + 1)
    return [valeur(expr, env)]


def tirages(variation):
    variables = [(d['name'], d['expression']) for d in variation.get('variables', [])]
    conditions = variation.get('conditions', [])

    def suite(k, env):
        if k == len(variables):
            if all(condition(c, env) for c in conditions):
                yield dict(env)
            return
        nom, expr = variables[k]
        for v in _plage(expr, env):
            env[nom] = Fraction(v)
            yield from suite(k + 1, env)
        env.pop(nom, None)
    yield from suite(0, {})


def env_spec(variation, base):
    env = {}
    for d in variation.get('variables', []):
        n, expr = d['name'], d['expression']
        env[n] = Fraction(base[n]) if n in base else Fraction(_plage(expr, env)[0])
    for c in variation.get('conditions', []):
        assert condition(c, env), (c, base)
    return env


def decimal_fini(x):
    d = x.denominator
    for p in (2, 5):
        while d % p == 0:
            d //= p
    return d == 1


def fmt(x):
    """Écriture d'un nombre dans une spec : entier ou décimal (virgule), espaces des milliers dès 4 chiffres."""
    x = Fraction(x)
    assert decimal_fini(x), x
    signe = '-' if x < 0 else ''
    x = abs(x)
    ent = x.numerator // x.denominator
    reste = x - ent
    chiffres = f'{ent:,}'.replace(',', r'\,') if ent >= 1000 else str(ent)
    if reste == 0:
        return signe + chiffres
    dec = ''
    while reste:
        reste *= 10
        dec += str(reste.numerator // reste.denominator)
        reste -= reste.numerator // reste.denominator
    return signe + chiffres + ',' + dec


def resoudre(texte, env):
    def rep_eval(m):
        return fmt(valeur('{{eval:' + m.group(1) + '}}', env))
    texte = re.sub(r'\{\{eval:([^{}]*?)(?:;d)?\}\}', rep_eval, texte)
    texte = re.sub(r'\{\{(\w+)\}\}', lambda m: fmt(env[m.group(1)]), texte)
    return texte


def specs_saisie(vi, variation, base):
    """Réponse juste (toutes les cases), puis chaque erreur prévue dans sa case, les autres justes."""
    env = env_spec(variation, base)
    blanks = variation['blanks']
    justes = [resoudre(b['expectedAnswer'], env) for b in blanks]
    out = [spec('Réponse juste : ' + ' ; '.join(justes), vi, justes, 'correct', base)]
    for k, b in enumerate(blanks):
        for err in b['expectedErrors']:
            reps = list(justes)
            reps[k] = resoudre(err['answer'], env)
            msg = resoudre(err['message'], env) if len(blanks) == 1 else None
            out.append(spec('Erreur prévue : ' + err['label'], vi, reps, 'incorrect', base, msg))
    return out


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


def tableau(entetes, lignes):
    """Tableau markdown : `entetes` = (titre, valeurs) de la 1re ligne, `lignes` = autres lignes."""
    titre, valeurs = entetes
    h = '| ' + titre + ' | ' + ' | '.join(valeurs) + ' |\n|' + '---|' * (len(valeurs) + 1) + '\n'
    for t, vals in lignes:
        h += '| ' + t + ' | ' + ' | '.join(vals) + ' |\n'
    return h.rstrip('\n')


# =============================================================================================
# A. Reconnaître une situation de proportionnalité (5-090, « caractérisation »)
# =============================================================================================

VERSO_C1 = [
    r"Dans chaque colonne, on calcule le **quotient** du nombre du bas par le nombre du haut.",
    r"$5 \div 2 = 2{,}5$ ; $10 \div 4 = 2{,}5$ ; $15 \div 6 = 2{,}5$ : les quotients sont **tous égaux**.",
    r"C'est un tableau de proportionnalité, et ce quotient commun, $2{,}5$, est le **coefficient de"
    r" proportionnalité** : le prix d'un kilo.",
    r"Si un seul quotient est différent, ce n'est **pas** un tableau de proportionnalité. Un taxi à $3~\unit{€}$ de"
    r" prise en charge puis $2~\unit{€}$ par kilomètre : $5 \div 1 = 5$, mais $7 \div 2 = 3{,}5$."]
ajouter('01-C1-cours-carte-quotients', modele(
    'Cours : reconnaître la proportionnalité avec les quotients', '5-090', N_CA,
    [carte_v(r"Comment savoir, avec des quotients, si ce tableau est un tableau de proportionnalité ?" + '\n\n'
             + tableau(('Masse (kg)', ['$2$', '$4$', '$6$']), [('Prix (€)', ['$5$', '$10$', '$15$'])]),
             VERSO_C1, r"Divise chaque prix par la masse du dessus.")],
    [], "Carte de cours : quotients égaux dans chaque colonne → proportionnalité, le quotient est le coefficient ;"
    " un seul différent → non (taxi)", intent='course', carte=True))

C2_V1_TAB = tableau(("Nombre d'entrées", ['$1$', '$2$', '$3$']),
                    [('Prix (€)', ['${{eval:f+u}}$', '${{eval:f+2*u}}$', '${{eval:f+3*u}}$'])])
ajouter('02-C2-vrai-faux-quotients', modele(
    "Cours : vrai ou faux sur les quotients d'un tableau", '5-090', N_CA,
    [vrai_faux(r"Dans un tableau, les quotients prix $\div$ masse valent tous ${{k}}$. Le prix est proportionnel à"
               r" la masse.", True,
               [r"Des quotients tous égaux : on obtient chaque prix en multipliant la masse par le même nombre,"
                r" ${{k}}$. C'est la proportionnalité, de coefficient ${{k}}$."],
               r"Que veut dire « le quotient vaut ${{k}}$ » pour passer de la masse au prix ?", [('k', '2..9')]),
     vrai_faux(r"À la piscine, les prix augmentent toujours de ${{u}}~\unit{€}$ par entrée :" + '\n\n' + C2_V1_TAB
               + '\n\n' + r"C'est un tableau de proportionnalité.", False,
               [r"Les quotients ne sont pas égaux : ${{eval:f+u}} \div 1 = {{eval:f+u}}$, mais ${{eval:f+2*u}} \div 2"
                r" \ne {{eval:f+u}}$.",
                r"Des écarts égaux ne suffisent pas : il y a un prix fixe de ${{f}}~\unit{€}$ (l'abonnement)."],
               r"Calcule prix $\div$ nombre d'entrées dans les deux premières colonnes.",
               [('f', '2..9'), ('u', '2..6')]),
     vrai_faux(r"Dans un tableau, un seul des quotients est différent des autres : ce n'est pas un tableau de"
               r" proportionnalité.", True,
               [r"Pour la proportionnalité, il faut que **tous** les quotients soient égaux : un seul différent"
                r" suffit pour dire non."],
               r"Faut-il que tous les quotients soient égaux, ou seulement la plupart ?")],
    specs_vf(0, True, {'k': 3}) + specs_vf(1, False, {'f': 5, 'u': 3}) + specs_vf(2, True),
    "Vrai ou faux : quotients égaux → proportionnalité ; écarts égaux (prix fixe) → non ; un seul quotient"
    " différent suffit", intent='course'))

M1_TAB = tableau(('Masse (kg)', ['${{a}}$', '${{b}}$', '${{c}}$']),
                 [('Prix (€)', ['${{eval:k*a}}$', '${{eval:k*b}}$', '${{eval:k*c}}$'])])
ajouter('03-M1-methode-etapes-quotients', modele(
    'Méthode : les étapes pour tester un tableau avec les quotients', '5-090', N_CA,
    [ranger(r"Pour savoir si ce tableau est un tableau de proportionnalité, range les étapes dans l'ordre." + '\n\n'
            + M1_TAB,
            [r"Calculer le quotient prix $\div$ masse dans chaque colonne.",
             r"Comparer les quotients obtenus.",
             r"Conclure : proportionnalité si les quotients sont tous égaux."],
            [r"${{eval:k*a}} \div {{a}} = {{k}}$ ; ${{eval:k*b}} \div {{b}} = {{k}}$ ; ${{eval:k*c}} \div {{c}} ="
             r" {{k}}$.",
             r"Les trois quotients sont égaux : c'est un tableau de proportionnalité, de coefficient ${{k}}$."],
            r"Que faut-il avoir calculé avant de pouvoir comparer ?",
            [('k', '2..9'), ('a', '2..4'), ('b', '5..7'), ('c', '8..10')])],
    [], "Étapes à ranger : calculer les quotients, les comparer, conclure", intent='method', delay=45))


# =============================================================================================
# B. Proportionnalité et graphique (C3, C4, M2 : 5-141, « caractérisation » ; A1 : 5-089)
# =============================================================================================

C3_FIG = ('```courbe\nx: -0.5 ; 5\ny: -1 ; 12\ngrille: 1 ; 1\n'
          'f1(x) = 2*x   bleu   nom=d_1\nf2(x) = x + 3   rouge   nom=d_2\ntaille: moyenne\n'
          'description: Deux droites : d1 passe par l\'origine, d2 coupe l\'axe des ordonnées en 3.\n```')
VERSO_C3 = [
    r"Chaque colonne du tableau donne un point : le nombre de la 1re ligne en **abscisse**, celui de la 2e en"
    r" **ordonnée**.",
    r"Une situation de proportionnalité est représentée par des points **alignés avec l'origine** du repère.",
    r"$d_1$ (prix au kilo, $2~\unit{€}$ le kilo) passe par l'origine : proportionnalité.",
    r"$d_2$ (prix fixe de $3~\unit{€}$, puis $1~\unit{€}$ par kilomètre) est une droite, mais elle ne passe pas par"
    r" l'origine : **pas** de proportionnalité. Des points non alignés non plus."]
ajouter('04-C3-cours-carte-graphique', modele(
    'Cours : proportionnalité et graphique', '5-141', N_CA,
    [carte_v(r"Laquelle de ces droites représente une situation de proportionnalité ? Comment le reconnaît-on ?"
             + '\n\n' + C3_FIG, VERSO_C3, r"Regarde où chaque droite coupe l'axe des ordonnées.")],
    [], "Carte de cours : colonne → point ; proportionnalité ↔ points alignés avec l'origine ; droite qui ne passe"
    " pas par l'origine → non", intent='course', carte=True))

ajouter('05-C4-vrai-faux-graphique', modele(
    "Cours : vrai ou faux sur le graphique d'une proportionnalité", '5-141', N_CA,
    [vrai_faux(r"Des points alignés représentent toujours une situation de proportionnalité.", False,
               [r"Il faut aussi que la droite passe par l'**origine** du repère : un taxi avec prise en charge donne"
                r" des points alignés, mais pas avec l'origine."],
               r"Pense au taxi : $3~\unit{€}$ de prise en charge, puis $2~\unit{€}$ par kilomètre."),
     vrai_faux(r"Le prix payé est proportionnel à la masse achetée. Sur son graphique, le point $(0 ; 0)$ est sur la"
               r" droite.", True,
               [r"Pour $0~\unit{kg}$, on paie $0~\unit{€}$ : le point $(0 ; 0)$, l'origine, est sur la droite."],
               r"Combien paie-t-on pour $0~\unit{kg}$ ?"),
     vrai_faux(r"Les points d'une situation de proportionnalité sont sur une droite qui passe par l'origine du"
               r" repère.", True,
               [r"C'est la façon de reconnaître la proportionnalité sur un graphique : des points alignés **avec**"
                r" l'origine."],
               r"Que vaut la 2e grandeur quand la 1re vaut $0$ ?")],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True),
    "Vrai ou faux : alignés ne suffit pas ; l'origine est sur la droite ; alignés avec l'origine",
    intent='course'))

ajouter('06-M2-methode-graphique', modele(
    "Méthode : lire ou placer les points d'une proportionnalité", '5-141', N_CA,
    [choix(r"Pour savoir si un graphique représente une situation de proportionnalité, que vérifies-tu ?",
           r"Les points sont alignés sur une droite qui passe par l'origine du repère.",
           [r"Les points montent de gauche à droite.", r"Les points sont alignés, n'importe où.",
            r"Le premier point est en $(1 ; 1)$."],
           [r"Une situation de proportionnalité est représentée par des points **alignés avec l'origine**.",
            r"Des points qui montent, ou alignés sur une droite qui ne passe pas par l'origine (un prix fixe), ne"
            r" suffisent pas."],
           r"Où est le point qui correspond à $0$ ?"),
     choix(r"Le prix payé est proportionnel à la masse : ${{a}}~\unit{kg}$ coûtent ${{eval:a*k}}~\unit{€}$. Sur le"
           r" graphique (masse en abscisse, prix en ordonnée), quel point places-tu pour cette colonne ?",
           r"$({{a}} ; {{eval:a*k}})$", [r"$({{eval:a*k}} ; {{a}})$", r"$({{a}} ; {{a}})$", r"$(0 ; {{eval:a*k}})$"],
           [r"L'abscisse est la masse, ${{a}}$ ; l'ordonnée est le prix, ${{eval:a*k}}$.",
            r"Le point est $({{a}} ; {{eval:a*k}})$ : on écrit l'abscisse en premier."],
           r"Dans $(x ; y)$, lequel des deux nombres est l'abscisse ?", [('a', '2..5'), ('k', '2..5')])],
    specs_choix(0, 'alignés avec l\'origine', ['les points montent', 'alignés n\'importe où', 'point (1 ; 1)'])
    + specs_choix(1, 'le bon point', ['coordonnées échangées', 'ordonnée oubliée', 'abscisse 0'],
                  {'a': 3, 'k': 4}),
    "Choix : que vérifier sur un graphique (alignés avec l'origine) ; quel point placer pour une colonne",
    intent='method'))


def a1_fig(xmax_y, axes, k):
    return ('```courbe\nx: -0.5 ; 6\ny: -' + '{{k}}' + ' ; {{eval:6*k}}\ngrille: 1 ; {{k}}\naxes: ' + axes
            + '\nf(x) = {{k}}*x   bleu\ntaille: moyenne\ndescription: Une droite qui passe par l\'origine, dans un'
            ' repère gradué.\n```')


def a1_cases():
    return [('{{eval:k*a}}',
             [E('{{a}}', r"Tu as recopié l'abscisse : lis l'**ordonnée** du point de la droite d'abscisse ${{a}}$.",
                'abscisse recopiée'),
              E('{{eval:k*(a+1)}}', r"Tu as lu la graduation d'à côté : place-toi bien au-dessus de ${{a}}$.",
                'graduation voisine'),
              E('{{eval:k+a}}', r"Tu as ajouté : sur la droite, la 2e grandeur est la 1re **multipliée** par le"
                r" même nombre.", 'addition')]),
            ('{{eval:k*b}}',
             [E('{{eval:k+b}}', r"Tu as ajouté le coefficient : il faut **multiplier** ${{b}}$ par ${{k}}$.",
                'addition du coefficient'),
              E('{{eval:k*a+b-a}}', r"Tu as ajouté ${{eval:b-a}}$ à la valeur précédente : dans une situation de"
                r" proportionnalité, on multiplie, on n'ajoute pas l'écart.", "écart ajouté"),
              E('{{b}}', r"Tu as recopié ${{b}}$ : calcule ${{b}} \times {{k}}$, avec le coefficient lu sur la"
                r" droite.", 'recopié')])]


A1_STEPS = [r"Sur la droite, le point d'abscisse $1$ a pour ordonnée ${{k}}$ : le coefficient est ${{k}}$.",
            r"Pour ${{a}}$, on lit ${{a}} \times {{k}} = " + SOL + r"{ {{eval:k*a}} }$.",
            r"${{b}}$ sort du graphique : on calcule ${{b}} \times {{k}} = " + SOL + r"{ {{eval:k*b}} }$."]
A1_COND = ['k*a!=k+a']
ajouter('07-A1-lire-graphique-tableau', modele(
    'Lire un graphique de proportionnalité pour compléter un tableau', '5-089', N_SP,
    [saisie(r"Le prix payé est proportionnel à la masse de pommes achetée. Le graphique le représente." + '\n\n'
            + a1_fig(6, 'x = Masse (kg) ; y = Prix (€)', 'k') + '\n\n' + r"Complète le tableau." + '\n\n'
            + tableau(('Masse (kg)', ['${{a}}$', '${{b}}$']), [('Prix (€)', ['$?$', '$?$'])]),
            a1_cases(), A1_STEPS, r"Lis d'abord le prix de $1~\unit{kg}$ sur la droite.",
            [('k', '2..4'), ('a', '2..5'), ('b', '10|12|15')], A1_COND),
     saisie(r"Un cycliste roule à vitesse constante : la distance parcourue est proportionnelle à la durée. Le"
            r" graphique la représente." + '\n\n' + a1_fig(6, 'x = Durée (h) ; y = Distance (km)', 'k') + '\n\n'
            + r"Complète le tableau." + '\n\n'
            + tableau(('Durée (h)', ['${{a}}$', '${{b}}$']), [('Distance (km)', ['$?$', '$?$'])]),
            a1_cases(), A1_STEPS, r"Lis d'abord la distance parcourue en $1$ h sur la droite.",
            [('k', '10|15|20'), ('a', '2..5'), ('b', '8|10')], A1_COND)],
    [], "Lire une valeur sur la droite d'une proportionnalité puis calculer une valeur hors du graphique ;"
    " erreurs prévues : abscisse recopiée, graduation voisine, addition, écart ajouté"))


# =============================================================================================
# C. Le coefficient de proportionnalité (5-088, « coefficient de proportionnalité »)
# =============================================================================================

VERSO_C5 = [
    r"Le **coefficient de proportionnalité** est le nombre par lequel on multiplie la 1re grandeur pour obtenir la"
    r" 2de.",
    r"**Prix unitaire** : $3~\unit{kg}$ pour $12~\unit{€}$, $12 \div 3 = 4$ : $4~\unit{€}$ le kilo.",
    r"**Vitesse moyenne** : $150~\unit{km}$ en $2~\unit{h}$, $150 \div 2 = 75$ : $75~\unit{km/h}$.",
    r"**Échelle** : $1~\unit{cm}$ sur la carte pour $500~\unit{m} = 50\,000~\unit{cm}$ en vrai : l'échelle est"
    r" $\frac{1}{50\,000}$.",
    r"Pour trouver la 2de grandeur, on **multiplie** par le coefficient ; pour trouver la 1re, on **divise**."]
ajouter('08-C5-cours-carte-coefficient', modele(
    'Cours : le coefficient de proportionnalité', '5-088', N_CO,
    [carte_v(r"Qu'est-ce que le coefficient de proportionnalité ? Donne trois exemples de la vie courante.",
             VERSO_C5, r"Pense au prix d'un kilo, à une vitesse, à une carte.")],
    [], "Carte de cours : coefficient = multiplicateur ; prix unitaire, vitesse moyenne, échelle ; multiplier ou"
    " diviser", intent='course', carte=True))

ajouter('09-C6-vrai-faux-coefficient', modele(
    'Cours : vrai ou faux sur le coefficient de proportionnalité', '5-088', N_CO,
    [vrai_faux(r"Une voiture parcourt ${{eval:v*t}}~\unit{km}$ en ${{t}}~\unit{h}$ : sa vitesse moyenne est de"
               r" ${{v}}~\unit{km/h}$.", True,
               [r"${{eval:v*t}} \div {{t}} = {{v}}$ : elle parcourt en moyenne ${{v}}~\unit{km}$ en une heure."],
               r"Combien de kilomètres en une heure ?", [('w', '8..18'), ('v', 'eval:5*w'), ('t', '2..4')]),
     vrai_faux(r"${{m}}~\unit{kg}$ de pommes coûtent ${{eval:m*p}}~\unit{€}$ : le prix au kilo est de"
               r" ${{eval:m*m*p}}~\unit{€}$.", False,
               [r"On a multiplié au lieu de diviser : le prix d'un kilo est ${{eval:m*p}} \div {{m}} ="
                r" {{p}}~\unit{€}$."],
               r"Un kilo coûte-t-il plus ou moins cher que ${{m}}~\unit{kg}$ ?", [('m', '2..5'), ('p', '2..6')]),
     vrai_faux(r"Sur un plan à l'échelle $\frac{1}{{{eval:100*n}}}$, $1~\unit{cm}$ représente ${{n}}~\unit{m}$ en"
               r" vrai.", True,
               [r"$1~\unit{cm}$ représente ${{eval:100*n}}~\unit{cm}$, c'est-à-dire ${{n}}~\unit{m}$."],
               r"Combien de centimètres dans un mètre ?", [('n', '2..9')])],
    specs_vf(0, True, {'w': 12, 't': 2}) + specs_vf(1, False, {'m': 3, 'p': 4}) + specs_vf(2, True, {'n': 5}),
    "Vrai ou faux : vitesse moyenne = distance ÷ durée ; prix au kilo (piège : multiplier) ; échelle 1/(100n)",
    intent='course'))

ajouter('10-M3-methode-multiplier-diviser', modele(
    'Méthode : multiplier ou diviser par le coefficient', '5-088', N_CO,
    [choix(r"Les pommes coûtent ${{p}}~\unit{€}$ le kilo. Pour trouver la masse de pommes qu'on achète avec"
           r" ${{eval:p*m}}~\unit{€}$, que fais-tu ?",
           r"Je divise ${{eval:p*m}}$ par ${{p}}$.",
           [r"Je multiplie ${{eval:p*m}}$ par ${{p}}$.", r"Je soustrais ${{p}}$ de ${{eval:p*m}}$.",
            r"Je divise ${{p}}$ par ${{eval:p*m}}$."],
           [r"On cherche la masse, la 1re grandeur : on **divise** le prix par le prix d'un kilo.",
            r"${{eval:p*m}} \div {{p}} = {{m}}$ : on achète ${{m}}~\unit{kg}$."],
           r"Avec plus d'argent, achète-t-on plus de kilos que d'euros, ou moins ?",
           [('p', '2..6'), ('m', '3..8')]),
     choix(r"Un car roule à la vitesse moyenne de ${{v}}~\unit{km/h}$. Pour trouver la distance qu'il parcourt en"
           r" ${{t}}~\unit{h}$, que fais-tu ?",
           r"Je multiplie ${{v}}$ par ${{t}}$.",
           [r"Je divise ${{v}}$ par ${{t}}$.", r"J'ajoute ${{v}}$ et ${{t}}$.", r"Je divise ${{t}}$ par ${{v}}$."],
           [r"En une heure, il parcourt ${{v}}~\unit{km}$ ; en ${{t}}~\unit{h}$, ${{t}}$ fois plus : on"
            r" **multiplie**.",
            r"${{v}} \times {{t}} = {{eval:v*t}}~\unit{km}$."],
           r"Que parcourt-il en une heure ? en deux heures ?", [('w', '8..16'), ('v', 'eval:5*w'), ('t', '2..5')])],
    specs_choix(0, 'diviser', ['multiplier', 'soustraire', 'diviser à l\'envers'], {'p': 4, 'm': 5})
    + specs_choix(1, 'multiplier', ['diviser', 'ajouter', 'diviser à l\'envers'], {'w': 12, 't': 3}),
    "Choix : multiplier ou diviser par le coefficient (prix au kilo → masse ; vitesse → distance)",
    intent='method'))

ajouter('11-M4-methode-quotient-coefficient', modele(
    'Méthode : quel quotient donne le coefficient', '5-088', N_CO,
    [choix(r"${{m}}~\unit{kg}$ de tomates coûtent ${{eval:m*p}}~\unit{€}$. Quel calcul donne le prix d'un kilo, le"
           r" coefficient de proportionnalité ?",
           r"${{eval:m*p}} \div {{m}}$",
           [r"${{m}} \div {{eval:m*p}}$", r"${{eval:m*p}} - {{m}}$", r"${{eval:m*p}} \times {{m}}$"],
           [r"Le prix d'un kilo, c'est le prix **divisé par** la masse : ${{eval:m*p}} \div {{m}} = {{p}}$.",
            r"Diviser la masse par le prix donnerait des kilos par euro, pas des euros par kilo."],
           r"Le prix d'un kilo est-il plus petit ou plus grand que ${{eval:m*p}}~\unit{€}$ ?",
           [('m', '2..6'), ('p', '2..7')]),
     choix(r"Un cycliste parcourt ${{eval:v*t}}~\unit{km}$ en ${{t}}~\unit{h}$. Quel calcul donne sa vitesse"
           r" moyenne en $\unit{km/h}$ ?",
           r"${{eval:v*t}} \div {{t}}$",
           [r"${{t}} \div {{eval:v*t}}$", r"${{eval:v*t}} \times {{t}}$", r"${{eval:v*t}} - {{t}}$"],
           [r"Une vitesse en $\unit{km/h}$, ce sont des kilomètres **par** heure : distance $\div$ durée.",
            r"${{eval:v*t}} \div {{t}} = {{v}}~\unit{km/h}$."],
           r"Combien de kilomètres en une heure ?", [('v', '12..25'), ('t', '2..4')])],
    specs_choix(0, 'prix ÷ masse', ['masse ÷ prix', 'différence', 'produit'], {'m': 3, 'p': 4})
    + specs_choix(1, 'distance ÷ durée', ['durée ÷ distance', 'produit', 'différence'], {'v': 15, 't': 3}),
    "Choix : le quotient qui donne le coefficient (prix ÷ masse ; distance ÷ durée)", intent='method'))

A2_STEPS0 = [r"La vitesse moyenne, ce sont les kilomètres parcourus en une heure : distance $\div$ durée.",
             r"${{d}} \div {{t}} = " + SOL + r"{ {{v}} }$ : la vitesse moyenne est de ${{v}}~\unit{km/h}$."]
A2_STEPS1 = [r"En une heure, il y a ${{eval:60/m}}$ fois ${{m}}~\unit{min}$.",
             r"En une heure, il parcourt ${{eval:60/m}}$ fois plus : ${{d}} \times {{eval:60/m}} = " + SOL
             + r"{ {{v}} }$. La vitesse moyenne est de ${{v}}~\unit{km/h}$."]
ajouter('12-A2-vitesse-moyenne', modele(
    'Calculer une vitesse moyenne en km/h', '5-088', N_CO,
    [saisie(r"Une voiture parcourt ${{d}}~\unit{km}$ en ${{t}}~\unit{h}$." + '\n\n'
            + r"Sa vitesse moyenne est de $?~\unit{km/h}$.",
            [('{{v}}', [E('{{eval:d*t}}', r"Tu as multiplié : la vitesse, ce sont les kilomètres parcourus en **une**"
                          r" heure, on divise la distance par la durée.", 'multiplié'),
                        E(r'\frac{{{t}}}{{{d}}}', r"Tu as divisé dans le mauvais sens : c'est la distance qu'on divise"
                          r" par la durée.", 'quotient inversé'),
                        E('{{eval:d-t}}', r"Tu as soustrait la durée : on divise la distance par la durée.",
                          'soustraction')])],
            A2_STEPS0, r"Combien de kilomètres parcourt-elle en une heure ?",
            [('t', '2..5'), ('w', '8..18'), ('v', 'eval:5*w'), ('d', 'eval:v*t')]),
     saisie(r"Un cycliste parcourt ${{d}}~\unit{km}$ en ${{m}}~\unit{min}$." + '\n\n'
            + r"Sa vitesse moyenne est de $?~\unit{km/h}$.",
            [('{{v}}', [E(r'\frac{{{d}}}{{{m}}}', r"Tu as divisé par le nombre de minutes : la vitesse en"
                          r" $\unit{km/h}$ se calcule pour une **heure**, soit $60~\unit{min}$.", 'divisé par les minutes'),
                        E('{{eval:d*m}}', r"Tu as multiplié par le nombre de minutes : en une heure, il y a"
                          r" ${{eval:60/m}}$ fois ${{m}}~\unit{min}$.", 'multiplié par les minutes'),
                        E('{{d}}', r"${{m}}~\unit{min}$, ce n'est pas une heure : en une heure, il parcourt plus que"
                          r" ${{d}}~\unit{km}$.", 'minutes prises pour une heure')])],
            A2_STEPS1, r"Combien de fois ${{m}}~\unit{min}$ dans une heure ?",
            [('m', '15|20|30'), ('v', '12..24'), ('d', 'eval:v*m/60')], ['mod(v*m,60)==0'])],
    [], "Vitesse moyenne en km/h : distance en km et durée en h ; durée en minutes (15, 20, 30) ; erreurs prévues :"
    " produit, quotient inversé, soustraction, minutes"))

A3_TAB0 = tableau(('Masse (kg)', ['${{a}}$', '${{b}}$', '$?$']),
                  [('Prix (€)', ['${{eval:k*a}}$', '$?$', '${{eval:k*c}}$'])])
A3_TAB1 = tableau(('Volume (L)', ['${{a}}$', '${{b}}$', '$?$']),
                  [('Prix (€)', ['${{eval:k10*a/10}}$', '$?$', '${{eval:k10*c/10}}$'])])


def a3_cases(k, y_a, y_c):
    return [('{{eval:' + k + '}}',
             [E(r'\frac{{{a}}}{{{eval:' + y_a[1:-1] + '}}}', r"Tu as divisé la masse par le prix : le coefficient multiplie la 1re"
                r" ligne pour donner la 2e, c'est prix $\div$ masse.", 'quotient inversé'),
              E('{{eval:' + y_a[1:-1] + '-a}}', r"Tu as calculé une différence : on passe d'une ligne à l'autre en"
                r" **multipliant**.", 'différence'),
              E('{{eval:' + y_a[1:-1] + '*a}}', r"Tu as multiplié : le coefficient est le quotient prix $\div$ masse.",
                'produit')]),
            ('{{eval:' + k + '*b}}',
             [E(r'\frac{{{b}}}{{{k}}}', r"Tu as divisé : pour passer de la 1re ligne à la 2e, on"
                r" **multiplie** par le coefficient.", 'divisé au lieu de multiplié') if k == 'k' else
              E('{{eval:k10*b}}', r"Tu as oublié la virgule du coefficient : ${{b}} \times {{eval:k10/10;d}}$.",
                'virgule oubliée'),
              E('{{eval:b+' + k + '}}', r"Tu as ajouté le coefficient : il faut multiplier.", 'coefficient ajouté'),
              E('{{eval:' + y_a[1:-1] + '}}', r"Tu as recopié le prix de la colonne d'à côté : calcule pour la masse"
                r" de cette colonne.", "colonne d'à côté")]),
            ('{{c}}',
             [E('{{eval:' + y_c[1:-1] + '*' + k + '}}', r"Tu as multiplié : pour remonter de la 2e ligne à la 1re, on"
                r" **divise** par le coefficient.", 'multiplié au lieu de divisé'),
              E('{{eval:' + y_c[1:-1] + '-' + k + '}}', r"Tu as soustrait le coefficient : il faut diviser.",
                'coefficient soustrait'),
              E('{{eval:' + y_c[1:-1] + '}}', r"Tu as recopié le prix : on cherche la masse, la 1re ligne.",
                'prix recopié')])]


ajouter('13-A3-tableau-coefficient', modele(
    'Compléter un tableau avec le coefficient de proportionnalité', '5-088', N_CO,
    [saisie(r"Le prix payé est proportionnel à la masse achetée." + '\n\n' + A3_TAB0 + '\n\n'
            + r"Le coefficient de proportionnalité, le prix d'un kilo, est $?~\unit{€}$.",
            a3_cases('k', '{k*a}', '{k*c}'),
            [r"Coefficient : ${{eval:k*a}} \div {{a}} = " + SOL + r"{ {{k}} }$.",
             r"${{b}} \times {{k}} = " + SOL + r"{ {{eval:k*b}} }$ ; ${{eval:k*c}} \div {{k}} = " + SOL + r"{ {{c}} }$."],
            r"Commence par le prix d'un kilo, avec la colonne complète.",
            [('k', '2..9'), ('a', '2..5'), ('b', '6..9'), ('c', '3..12')],
            ['c!=a', 'c!=b', 'a*(k-1)!=k', 'b!=k*k*a', 'b+k!=k*a']),
     saisie(r"Le prix payé est proportionnel au volume de jus acheté." + '\n\n' + A3_TAB1 + '\n\n'
            + r"Le coefficient de proportionnalité, le prix d'un litre, est $?~\unit{€}$.",
            a3_cases('k10/10', '{k10*a/10}', '{k10*c/10}'),
            [r"Coefficient : ${{eval:k10*a/10}} \div {{a}} = " + SOL + r"{ {{eval:k10/10;d}} }$.",
             r"${{b}} \times {{eval:k10/10;d}} = " + SOL + r"{ {{eval:k10*b/10}} }$ ; ${{eval:k10*c/10}} \div"
             r" {{eval:k10/10;d}} = " + SOL + r"{ {{c}} }$."],
            r"Commence par le prix d'un litre, avec la colonne complète.",
            [('k10', '15|25|35'), ('a', '2|4'), ('b', '6|8'), ('c', '10|12')], [], decimales=(0, 1, 2))],
    [], "Coefficient d'un tableau puis une valeur par multiplication et une par division (entier ; décimal) ;"
    " erreurs prévues : quotient inversé, différence, addition, colonne voisine, prix recopié"))

# A3 v1 : la réponse « coefficient » s'écrit en décimal (2,5) ; l'erreur « quotient inversé » est a/(k a) = 1/k.
_A3 = MODELES[-1][1]['variations'][1]['blanks']
_A3[0]['expectedAnswer'] = '{{eval:k10/10;d}}'

def a4(unite, support, n, autre, n_txt, na_txt):
    """`n_txt` : centimètres dans une unité, écrit en texte ; `na_txt` : centimètres dans a unités (espaces des
    milliers écrits à la main : `{{eval:…}}` les omet)."""
    return saisie(r"Sur " + support + r", $1~\unit{cm}$ représente ${{a}}~\unit{" + unite + r"}$ en vrai." + '\n\n'
                  + r"L'échelle est $?$.",
                  [(r'\frac{1}{{{eval:' + n + r'*a}}}',
                    [E(r'\frac{1}{{{a}}}', r"Les deux longueurs doivent être dans la même unité : écris ${{a}}~\unit{"
                       + unite + r"}$ en centimètres.", 'sans conversion'),
                     E(r'\frac{1}{{{eval:' + autre + r'*a}}}', r"La conversion est fausse : dans $1~\unit{" + unite
                       + r"}$, il y a $" + n_txt + r"~\unit{cm}$.", 'conversion fausse'),
                     E('{{eval:' + n + '*a}}', r"L'échelle est la longueur sur le plan divisée par la longueur réelle :"
                       r" $\frac{1}{\ldots}$.", 'inverse')])],
                  [r"On écrit les deux longueurs dans la même unité : ${{a}}~\unit{" + unite + r"} = " + na_txt
                   + r"~\unit{cm}$.",
                   r"$1~\unit{cm}$ sur le plan représente $" + na_txt + r"~\unit{cm}$ en vrai : l'échelle est $" + SOL
                   + r"{\frac{1}{" + na_txt + r"}}$."],
                  r"Combien de centimètres dans ${{a}}~\unit{" + unite + r"}$ ?", [('a', '2..9')])


ajouter('14-A4-echelle', modele(
    "Trouver l'échelle d'un plan ou d'une carte", '5-088', N_CO,
    [a4('m', 'un plan', '100', '10', '100', '{{a}}00'), a4('km', 'une carte', '100000', '10000', r'100\,000', r'{{a}}00\,000')],
    [], "Échelle 1/n : 1 cm pour a m (plan) ; 1 cm pour a km (carte) ; erreurs prévues : sans conversion, conversion"
    " fausse, inverse"))

P1_COND = ['ua!=ub']
ajouter('15-P1-offre-moins-chere', modele(
    'Problème : quelle offre est la moins chère ?', '5-088', N_CO,
    [choix_fixe(r"Le paquet A de ${{ma}}~\unit{kg}$ de riz coûte ${{eval:ma*ua}}~\unit{€}$. Le paquet B de"
                r" ${{mb}}~\unit{kg}$ du même riz coûte ${{eval:mb*ub}}~\unit{€}$. Quel paquet est le moins cher au"
                r" kilo ?",
                ['Le paquet A', 'Le paquet B', 'Les deux ont le même prix au kilo'], '{{if:ua<ub|0|1}}',
                [r"Prix d'un kilo du paquet A : ${{eval:ma*ua}} \div {{ma}} = {{ua}}~\unit{€}$.",
                 r"Prix d'un kilo du paquet B : ${{eval:mb*ub}} \div {{mb}} = {{ub}}~\unit{€}$.",
                 r"C'est le paquet {{if:ua<ub|A|B}} le moins cher au kilo."],
                r"Calcule le prix d'un kilo pour chaque paquet.",
                [('ma', '2|4'), ('mb', '3|5'), ('ua', '2..6'), ('ub', '2..6')], P1_COND),
     choix_fixe(r"La bouteille A de ${{ma}}~\unit{L}$ de jus coûte ${{eval:ma*ua}}~\unit{€}$. La bouteille B de"
                r" ${{mb}}~\unit{L}$ du même jus coûte ${{eval:mb*ub}}~\unit{€}$. Quelle bouteille est la moins chère"
                r" au litre ?",
                ['La bouteille A', 'La bouteille B', 'Les deux ont le même prix au litre'], '{{if:ua<ub|0|1}}',
                [r"Prix d'un litre de la bouteille A : ${{eval:ma*ua}} \div {{ma}} = {{ua}}~\unit{€}$.",
                 r"Prix d'un litre de la bouteille B : ${{eval:mb*ub}} \div {{mb}} = {{ub}}~\unit{€}$.",
                 r"C'est la bouteille {{if:ua<ub|A|B}} la moins chère au litre."],
                r"Calcule le prix d'un litre pour chaque bouteille.",
                [('ma', '2|3'), ('mb', '4|6'), ('ua', '2..5'), ('ub', '2..5')], P1_COND)],
    [spec('Paquet B (4 € contre 3 € le kilo)', 0, '1', 'correct', {'ma': 2, 'mb': 5, 'ua': 4, 'ub': 3}),
     spec('Erreur : paquet A (le moins cher en tout)', 0, '0', 'incorrect', {'ma': 2, 'mb': 5, 'ua': 4, 'ub': 3}),
     spec('Erreur : même prix', 0, '2', 'incorrect', {'ma': 2, 'mb': 5, 'ua': 4, 'ub': 3}),
     spec('Bouteille A (2 € contre 3 € le litre)', 1, '0', 'correct', {'ma': 3, 'mb': 4, 'ua': 2, 'ub': 3}),
     spec('Erreur : bouteille B', 1, '1', 'incorrect', {'ma': 3, 'mb': 4, 'ua': 2, 'ub': 3})],
    "Comparer deux prix unitaires (paquets de riz, bouteilles de jus), options nommées", delay=45))

ajouter('16-P2-vitesse-distance-duree', modele(
    'Problème : vitesse moyenne, distance et durée', '5-088', N_CO,
    [saisie(r"Un cycliste roule à la vitesse moyenne de ${{v}}~\unit{km/h}$ pendant ${{t}}~\unit{h}$." + '\n\n'
            + r"Il parcourt $?~\unit{km}$.",
            [('{{eval:v*t}}', [E(r'\frac{{{v}}}{{{t}}}', r"Tu as divisé : en ${{t}}~\unit{h}$, il parcourt ${{t}}$"
                                 r" fois plus qu'en une heure.", 'divisé'),
                               E('{{eval:v+t}}', r"Tu as ajouté la durée : on multiplie la vitesse par la durée.",
                                 'addition'),
                               E('{{eval:v*(t+1)}}', r"Tu as compté une heure de trop : ${{v}} \times {{t}}$.",
                                 'une heure de trop')])],
            [r"En une heure, il parcourt ${{v}}~\unit{km}$ ; en ${{t}}~\unit{h}$, ${{t}}$ fois plus.",
             r"${{v}} \times {{t}} = " + SOL + r"{ {{eval:v*t}} }$ : il parcourt ${{eval:v*t}}~\unit{km}$."],
            r"Que parcourt-il en une heure ?", [('v', '12..25'), ('t', '2..4')]),
     saisie(r"Un car roule à la vitesse moyenne de ${{v}}~\unit{km/h}$. Il parcourt ${{d}}~\unit{km}$." + '\n\n'
            + r"Le trajet dure $?~\unit{h}$.",
            [('{{t}}', [E('{{eval:d*v}}', r"Tu as multiplié : on cherche combien de fois ${{v}}~\unit{km}$ dans"
                          r" ${{d}}~\unit{km}$, on divise.", 'multiplié'),
                        E(r'\frac{{{v}}}{{{d}}}', r"Tu as divisé dans le mauvais sens : la durée, c'est la distance"
                          r" divisée par la vitesse.", 'quotient inversé'),
                        E('{{eval:d-v}}', r"Tu as soustrait la vitesse : on divise la distance par la vitesse.",
                          'soustraction')])],
            [r"En une heure, il parcourt ${{v}}~\unit{km}$ : on cherche combien de fois ${{v}}~\unit{km}$ dans"
             r" ${{d}}~\unit{km}$.",
             r"${{d}} \div {{v}} = " + SOL + r"{ {{t}} }$ : le trajet dure ${{t}}~\unit{h}$."],
            r"Que parcourt-il en une heure ?",
            [('w', '4..7'), ('v', 'eval:10*w'), ('t', '2..3'), ('d', 'eval:v*t')], ['w*w*t<100'])],
    [], "Vitesse moyenne : distance en t h ; durée pour d km ; erreurs prévues : division ou multiplication à"
    " l'envers, addition, soustraction, une heure de trop"))


# =============================================================================================
# D. Exprimer une proportion en pourcentage (5-086, « calculs de pourcentages »)
# =============================================================================================

VERSO_C7 = [
    r"$a$ sur $b$, c'est la fraction $\frac{a}{b}$.",
    r"Pour l'écrire en pourcentage, on l'écrit avec le dénominateur $100$, au besoin après l'avoir **simplifiée**.",
    r"$12$ sur $48$ : $\frac{12}{48} = \frac{1}{4} = \frac{25}{100}$, c'est $25~\%$.",
    r"Élection : $6$ voix sur $24$, c'est aussi $\frac{1}{4}$, donc $25~\%$ des voix."]
ajouter('17-C7-cours-carte-proportion-pourcentage', modele(
    'Cours : exprimer une proportion quelconque en pourcentage', '5-086', N_PC,
    [carte_v(r"$12$ élèves sur $48$ font du judo. Quel pourcentage des élèves cela représente-t-il ? Comment le"
             r" trouve-t-on ?", VERSO_C7, r"$48$ ne divise pas $100$ : que peux-tu faire d'abord avec $\frac{12}{48}$ ?")],
    [], "Carte de cours : a sur b = a/b ; simplifier puis écrire sur 100 ; 12 sur 48 = 25 % ; élection",
    intent='course', carte=True))

PROP_VARS = [('a', '1..{{eval:b-1}}'), ('k', '3..12'), ('n', 'eval:a*k'), ('t', 'eval:b*k'),
             ('p', 'eval:100*a/b')]
PROP_COND = ['gcd(a,b)==1', 'mod(100,t)!=0']
ajouter('18-C8-vrai-faux-proportion-pourcentage', modele(
    'Cours : vrai ou faux sur une proportion en pourcentage', '5-086', N_PC,
    [vrai_faux(r"${{n}}$ élèves sur ${{t}}$, c'est ${{n}}~\%$ des élèves.", False,
               [r"$\frac{{{n}}}{{{t}}} = \frac{{{a}}}{{{b}}} = \frac{{{p}}}{100}$ : c'est ${{p}}~\%$, pas"
                r" ${{n}}~\%$.",
                r"${{n}}~\%$, ce serait ${{n}}$ sur $100$."],
               r"${{n}}~\%$, c'est ${{n}}$ sur combien ?", [('b', '4|5')] + PROP_VARS, PROP_COND + ['n!=p']),
     vrai_faux(r"${{n}}$ sur ${{t}}$, c'est $\frac{{{a}}}{{{b}}}$, donc ${{p}}~\%$.", True,
               [r"$\frac{{{n}}}{{{t}}} = \frac{{{a}}}{{{b}}}$ (on divise par ${{k}}$), et $\frac{{{a}}}{{{b}}} ="
                r" \frac{{{p}}}{100}$ : c'est ${{p}}~\%$."],
               r"Simplifie $\frac{{{n}}}{{{t}}}$, puis écris la fraction sur $100$.", [('b', '4|5')] + PROP_VARS,
               PROP_COND)],
    specs_vf(0, False, {'b': 4, 'a': 1, 'k': 3}) + specs_vf(1, True, {'b': 4, 'a': 3, 'k': 6}),
    "Vrai ou faux : n sur t n'est pas n % ; simplifier puis écrire sur 100", intent='course'))

M5_STEPS = [r"${{t}}$ ne divise pas $100$ : on simplifie d'abord, $\frac{{{n}}}{{{t}}} = \frac{{{a}}}{{{b}}}$.",
            r"Puis $\frac{{{a}}}{{{b}}} = \frac{{{p}}}{100}$ : c'est ${{p}}~\%$."]
ajouter('19-M5-methode-simplifier-pourcentage', modele(
    "Méthode : simplifier avant d'écrire un pourcentage", '5-086', N_PC,
    [choix(r"Pour écrire ${{n}}$ sur ${{t}}$ en pourcentage, que fais-tu d'abord ?",
           r"Je simplifie $\frac{{{n}}}{{{t}}}$ en $\frac{{{a}}}{{{b}}}$.",
           [r"Je calcule ${{t}} - {{n}}$.", r"J'écris ${{n}}~\%$.", r"Je divise ${{n}}$ par $100$."],
           M5_STEPS, r"Peut-on écrire $\frac{{{n}}}{{{t}}}$ directement sur $100$ ?", [('b', '4')] + PROP_VARS,
           PROP_COND),
     choix(r"Pour écrire ${{n}}$ sur ${{t}}$ en pourcentage, que fais-tu d'abord ?",
           r"Je simplifie $\frac{{{n}}}{{{t}}}$ en $\frac{{{a}}}{{{b}}}$.",
           [r"Je calcule ${{t}} - {{n}}$.", r"J'écris ${{n}}~\%$.", r"Je divise ${{n}}$ par $100$."],
           M5_STEPS, r"Peut-on écrire $\frac{{{n}}}{{{t}}}$ directement sur $100$ ?", [('b', '5')] + PROP_VARS,
           PROP_COND)],
    specs_choix(0, 'simplifier', ['différence', 'n %', 'diviser par 100'], {'a': 1, 'k': 12})
    + specs_choix(1, 'simplifier', ['différence', 'n %', 'diviser par 100'], {'a': 3, 'k': 7}),
    "Choix : simplifier d'abord quand le total ne divise pas 100 (12 sur 48 ; 21 sur 35)", intent='method'))

ajouter('20-M6-methode-etapes-pourcentage', modele(
    'Méthode : les étapes pour écrire une proportion en pourcentage', '5-086', N_PC,
    [ranger(r"Pour écrire ${{n}}$ sur ${{t}}$ en pourcentage, range les étapes dans l'ordre.",
            [r"Écrire la fraction $\frac{{{n}}}{{{t}}}$.", r"La simplifier : $\frac{{{a}}}{{{b}}}$.",
             r"L'écrire avec le dénominateur $100$ : $\frac{{{p}}}{100}$.", r"Lire le pourcentage : ${{p}}~\%$."],
            [r"$\frac{{{n}}}{{{t}}} = \frac{{{a}}}{{{b}}} = \frac{{{p}}}{100}$, c'est ${{p}}~\%$."],
            r"Par quoi commence-t-on : la fraction ou le pourcentage ?", [('b', '4|5')] + PROP_VARS, PROP_COND)],
    [], "Étapes à ranger : fraction, simplifier, dénominateur 100, pourcentage", intent='method', delay=45))


def p3_case(n, T):
    return ('{{eval:100*' + n + '/' + T + ';d}}',
            [E('{{' + n + '}}', r"Tu as recopié le nombre de voix : le pourcentage, c'est la part sur $100$.",
               'voix recopiées'),
             E('{{eval:' + n + '/' + T + ';d}}', r"Tu as calculé la proportion, mais il faut l'écrire sur $100$ :"
               r" multiplie par $100$.", 'sans × 100'),
             E(r'\frac{{{' + T + r'}}}{{{' + n + r'}}}', r"Tu as divisé le total par les voix : c'est voix $\div$"
               r" total.", 'quotient inversé')])


def p3_var(noms, contexte, total, unite, titre):
    # tableau vertical : quatre colonnes de noms débordent d'un petit téléphone
    tab = tableau((titre, [unite, 'Pourcentage']),
                  [(nom, ['${{n' + str(j) + '}}$', '$?~\\%$']) for j, nom in enumerate(noms, 1)])
    return saisie(contexte + '\n\n' + r"Complète le pourcentage de chacun." + '\n\n' + tab,
                  [p3_case('n1', 'T'), p3_case('n2', 'T'), p3_case('n3', 'T'), p3_case('n4', 'T')],
                  [r"Pour chacun : nombre $\div$ total $\times 100$, avec un total de ${{T}}$.",
                   r"${{n1}} \div {{T}} \times 100 = " + SOL + r"{ {{eval:100*n1/T;d}} }$ ; ${{n2}} \div {{T}}"
                   r" \times 100 = " + SOL + r"{ {{eval:100*n2/T;d}} }$.",
                   r"${{n3}} \div {{T}} \times 100 = " + SOL + r"{ {{eval:100*n3/T;d}} }$ ; ${{n4}} \div {{T}}"
                   r" \times 100 = " + SOL + r"{ {{eval:100*n4/T;d}} }$. Le total fait bien $100~\%$."],
                  r"${{T}}$ " + total + r" en tout : quelle fraction pour chacun ?", decimales=(0, 1, 2, 3))


P3_V0 = [('T', '20|25|50'), ('u', 'eval:T/5'), ('n1', '1..{{u}}'), ('n2', '1..{{u}}'), ('n3', '1..{{u}}'),
         ('n4', 'eval:T-n1-n2-n3')]
P3_V1 = [('T', '24'), ('u1', '1..3'), ('u2', '1..3'), ('u3', '1..3'), ('n1', 'eval:3*u1'), ('n2', 'eval:3*u2'),
         ('n3', 'eval:3*u3'), ('n4', 'eval:T-n1-n2-n3')]
P3_COND = ['n4>=1'] + [f'n{j}*n{j}!=T' for j in '1234'] + [f'T!=10*n{j}' for j in '1234']
ajouter('21-P3-pourcentages-election', modele(
    "Problème : les pourcentages d'une élection", '5-086', N_PC,
    [tirage(p3_var(['Alexis', 'Chloé', 'Salma', 'Djibril'],
                   r"Lors de l'élection des délégués, ${{T}}$ élèves ont voté, chacun pour un seul candidat.",
                   'voix', 'Voix', 'Candidat'), P3_V0, P3_COND),
     tirage(p3_var(['Football', 'Natation', 'Danse', 'Judo'],
                   r"On a demandé à ${{T}}$ élèves leur sport préféré. Chacun a donné une seule réponse.",
                   'réponses', 'Élèves', 'Sport'), P3_V1, P3_COND)],
    [], "Pourcentages des voix d'une élection (total 20, 25 ou 50 ; 24 comme dans le BO) ; erreurs prévues : voix"
    " recopiées, sans × 100, quotient inversé", delay=60))

ajouter('22-P4-plus-grande-proportion', modele(
    'Problème : quelle classe a la plus grande proportion ?', '5-086', N_PC,
    [choix_fixe(r"En 5e A, ${{a}}$ élèves sur ${{A}}$ font du sport en club. En 5e B, ${{b}}$ élèves sur ${{B}}$."
                r" Dans quelle classe la proportion d'élèves qui font du sport en club est-elle la plus grande ?",
                ['La 5e A', 'La 5e B', 'Autant dans les deux classes'], '{{if:a*B>b*A|0|1}}',
                [r"5e A : $\frac{{{a}}}{{{A}}} = \frac{{{eval:100*a/A}}}{100}$, soit ${{eval:100*a/A}}~\%$.",
                 r"5e B : $\frac{{{b}}}{{{B}}} = \frac{{{eval:100*b/B}}}{100}$, soit ${{eval:100*b/B}}~\%$.",
                 r"La proportion est la plus grande en 5e {{if:a*B>b*A|A|B}}."],
                r"Écris chaque proportion en pourcentage.",
                [('A', '20|25'), ('B', '25|50'), ('a', '5..{{eval:A-5}}'), ('b', '{{eval:a+1}}..{{eval:B-5}}')],
                ['A!=B', 'a*B!=b*A']),
     choix_fixe(r"Au collège Nord, ${{a}}$ élèves sur ${{A}}$ viennent à pied. Au collège Sud, ${{b}}$ élèves sur"
                r" ${{B}}$. Dans quel collège la proportion d'élèves qui viennent à pied est-elle la plus grande ?",
                ['Le collège Nord', 'Le collège Sud', 'Autant dans les deux collèges'], '{{if:a*B>b*A|0|1}}',
                [r"Nord : $\frac{{{a}}}{{{A}}} = \frac{{{eval:100*a/A}}}{100}$, soit ${{eval:100*a/A}}~\%$.",
                 r"Sud : $\frac{{{b}}}{{{B}}} = \frac{{{eval:100*b/B}}}{100}$, soit ${{eval:100*b/B}}~\%$.",
                 r"La proportion est la plus grande au collège {{if:a*B>b*A|Nord|Sud}}."],
                r"Écris chaque proportion en pourcentage.",
                [('A', '20|25'), ('B', '50'), ('a', '3..{{eval:A-3}}'), ('b', '{{eval:a+1}}..{{eval:B-5}}')],
                ['a*B!=b*A'])],
    [spec('5e A (60 % contre 50 %)', 0, '0', 'correct', {'A': 20, 'B': 50, 'a': 12, 'b': 25}),
     spec('Erreur : 5e B (plus d\'élèves)', 0, '1', 'incorrect', {'A': 20, 'B': 50, 'a': 12, 'b': 25}),
     spec('Erreur : autant', 0, '2', 'incorrect', {'A': 20, 'B': 50, 'a': 12, 'b': 25}),
     spec('Sud (40 % contre 30 %)', 1, '1', 'correct', {'A': 20, 'a': 6, 'b': 20}),
     spec('Erreur : Nord', 1, '0', 'incorrect', {'A': 20, 'a': 6, 'b': 20})],
    "Comparer deux proportions par leurs pourcentages (le plus grand nombre n'est pas toujours la plus grande"
    " proportion), options nommées", delay=45))


# =============================================================================================
# E. Appliquer un pourcentage (5-140 ; M8, P5 : 5-085 ; « calculs de pourcentages »)
# =============================================================================================

VERSO_C9 = [
    r"Prendre $p~\%$ d'une quantité $N$, c'est la multiplier par $\frac{p}{100}$ : $N \times p \div 100$.",
    r"De tête : $1~\%$, c'est $\div 100$ ; $10~\%$, c'est $\div 10$ ; $50~\%$, c'est $\div 2$ ; $25~\%$, c'est"
    r" $\div 4$.",
    r"$7~\%$ de $300$ : $1~\%$ de $300$, c'est $3$, donc $7~\%$, c'est $7 \times 3 = 21$.",
    r"$25~\%$ de $48$, c'est $48 \div 4 = 12$."]
ajouter('23-C9-cours-carte-appliquer-pourcentage', modele(
    'Cours : appliquer un pourcentage quelconque', '5-140', N_PC,
    [carte_v(r"Comment calcule-t-on $7~\%$ de $300$ ? Et $25~\%$ de $48$ ?", VERSO_C9,
             r"Que vaut $1~\%$ de $300$ ?")],
    [], "Carte de cours : p % de N = N × p ÷ 100 ; 1 %, 10 %, 50 %, 25 % de tête ; 7 % de 300 ; 25 % de 48",
    intent='course', carte=True))

ajouter('24-C10-vrai-faux-pourcentage-quantite', modele(
    "Cours : vrai ou faux sur le pourcentage d'une quantité", '5-140', N_PC,
    [vrai_faux(r"$1~\%$ de ${{q}}$, c'est ${{eval:q/100;d}}$.", True,
               [r"$1~\%$, c'est $1$ sur $100$ : ${{q}} \div 100 = {{eval:q/100;d}}$."],
               r"$1~\%$ : par quoi divise-t-on ?", [('c', '11..99'), ('q', 'eval:10*c')], ['mod(c,10)!=0']),
     vrai_faux(r"${{p}}~\%$ de ${{N}}$, c'est ${{N}} \div {{p}}$.", False,
               [r"${{p}}~\%$ de ${{N}}$, c'est ${{N}} \times {{p}} \div 100 = {{eval:N*p/100}}$, alors que ${{N}} \div"
                r" {{p}}$ ne vaut pas ce nombre.",
                r"Diviser par ${{p}}$ ne donne pas ${{p}}~\%$ : $25~\%$, c'est diviser par $4$."],
               r"${{p}}~\%$, c'est quelle fraction ?", [('p', '20|25|50'), ('j', '2..12'),
                                                         ('N', 'eval:j*100/gcd(p,100)')],
               ['N<=200'])],
    specs_vf(0, True, {'c': 35}) + specs_vf(1, False, {'p': 25, 'j': 2}),
    "Vrai ou faux : 1 % de q = q ÷ 100 ; p % de N n'est pas N ÷ p", intent='course'))

M7_STEPS = [r"${{p}}~\%$ de ${{N}}$, c'est ${{N}} \times \frac{{{p}}}{100}$, soit ${{N}} \times {{p}} \div 100 ="
            r" {{eval:N*p/100}}$.",
            r"Diviser par ${{p}}$, soustraire ${{p}}$ ou multiplier sans diviser par $100$ ne donne pas"
            r" ${{p}}~\%$."]
M7_AUTRES = [r"${{N}} \div {{p}}$", r"${{N}} - {{p}}$", r"${{N}} \times {{p}}$"]
ajouter('25-M7-methode-calcul-pourcentage', modele(
    "Méthode : le calcul de p % d'une quantité", '5-140', N_PC,
    [choix(r"Pour calculer ${{p}}~\%$ de ${{N}}$, quel calcul fais-tu ?", r"${{N}} \times {{p}} \div 100$", M7_AUTRES,
           M7_STEPS, r"${{p}}~\%$, c'est ${{p}}$ sur combien ?", [('p', '3..9'), ('c', '2..9'), ('N', 'eval:100*c')]),
     choix(r"Pour calculer ${{p}}~\%$ de ${{N}}$, quel calcul fais-tu ?", r"${{N}} \times {{p}} \div 100$", M7_AUTRES,
           M7_STEPS, r"${{p}}~\%$, c'est ${{p}}$ sur combien ?",
           [('p', '15|35|45|65'), ('c', '3..9'), ('N', 'eval:20*c')])],
    specs_choix(0, 'N × p ÷ 100', ['N ÷ p', 'N − p', 'N × p'], {'p': 7, 'c': 3})
    + specs_choix(1, 'N × p ÷ 100', ['N ÷ p', 'N − p', 'N × p'], {'p': 35, 'c': 3}),
    "Choix : le calcul de p % de N (N × p ÷ 100) ; pièges : N ÷ p, N − p, N × p", intent='method'))

ajouter('26-M8-methode-prix-reduction', modele(
    "Méthode : le calcul d'un prix après une réduction", '5-085', N_PC,
    [choix(r"Un jean coûte ${{N}}~\unit{€}$. Il est soldé de ${{p}}~\%$. Quel calcul donne le prix payé ?",
           r"${{N}} - ({{p}}~\%$ de ${{N}})$",
           [r"${{N}} - {{p}}$", r"${{p}}~\%$ de ${{N}}$", r"${{N}} + ({{p}}~\%$ de ${{N}})$"],
           [r"La réduction est ${{p}}~\%$ du prix : ${{p}}~\%$ de ${{N}}$, c'est ${{eval:N*p/100}}~\unit{€}$.",
            r"On l'enlève au prix : ${{N}} - {{eval:N*p/100}} = {{eval:N-N*p/100}}~\unit{€}$.",
            r"Enlever ${{p}}~\unit{€}$ confond le pourcentage et le montant ; ${{p}}~\%$ de ${{N}}$ seul, c'est la"
            r" réduction, pas le prix payé."],
           r"La réduction, est-ce ${{p}}~\unit{€}$ ?", [('p', '10|20|25|30|40'), ('c', '4..9'), ('N', 'eval:10*c')],
           ['mod(N*p,100)==0'])],
    specs_choix(0, 'N − p % de N', ['N − p', 'p % de N', 'N + p % de N'], {'p': 20, 'c': 6}),
    "Choix : prix après une réduction de p % (N − p % de N) ; pièges : N − p, la réduction seule, une augmentation",
    intent='method'))

A5_ENONCE = r"$${{p}}~\% \text{ de } {{N}} = ?$$"


def a5_cases():
    return [('{{eval:p*N/100}}',
             [E('{{eval:p*N/10}}', r"Tu as divisé par $10$ : ${{p}}~\%$, c'est ${{p}}$ sur $100$, on divise par $100$.",
                'divisé par 10'),
              E(r'\frac{{{N}}}{{{p}}}', r"Tu as divisé par ${{p}}$ : ${{p}}~\%$ de ${{N}}$, c'est ${{N}} \times {{p}}"
                r" \div 100$.", 'divisé par p'),
              E('{{eval:N-p}}', r"Tu as soustrait ${{p}}$ : ${{p}}~\%$ n'est pas ${{p}}$ unités, c'est ${{p}}$ sur"
                r" $100$.", 'soustraction')])]


ajouter('27-A5-appliquer-pourcentage', modele(
    'Appliquer un pourcentage quelconque', '5-140', N_PC,
    [saisie(A5_ENONCE, a5_cases(),
            [r"$1~\%$ de ${{N}}$, c'est ${{N}} \div 100 = {{eval:N/100}}$.",
             r"${{p}}~\%$, c'est ${{p}}$ fois plus : ${{p}} \times {{eval:N/100}} = " + SOL
             + r"{ {{eval:p*N/100}} }$."],
            r"Commence par $1~\%$ de ${{N}}$.", [('p', '2..99'), ('c', '2..9'), ('N', 'eval:100*c')],
            ['mod(p,10)!=0', 'p!=25', 'p!=75']),
     saisie(A5_ENONCE, a5_cases(),
            [r"${{p}}~\% = \frac{{{p}}}{100} = \frac{{{eval:p/gcd(p,100)}}}{{{eval:100/gcd(p,100)}}}$.",
             r"${{N}} \div {{eval:100/gcd(p,100)}} \times {{eval:p/gcd(p,100)}} = " + SOL + r"{ {{eval:p*N/100}} }$."],
            r"${{p}}~\%$, c'est quelle fraction simple ?",
            [('p', '20|25|40|60|75|80'), ('u', 'eval:100/gcd(p,100)'), ('j', '3..24'), ('N', 'eval:u*j')],
            ['N<=99', 'N>p', 'mod(N,10)!=0', '100*(N-p)!=N*p'])],
    [], "p % de N : p quelconque et N multiple de 100 ; p usuel et N qui n'est pas un multiple de 100 (25 % de 48) ;"
    " erreurs prévues : ÷ 10, ÷ p, N − p", instruction='Calcule.'))


def p5_var(enonce, p, vars_, erreurs1):
    return saisie(enonce + '\n\n' + r"L'augmentation est de $?~\unit{€}$, et le nouveau prix est de $?~\unit{€}$.",
                  [('{{eval:N*' + p + '/100}}', erreurs1),
                   ('{{eval:N+N*' + p + '/100}}',
                    [E('{{eval:N+' + p + '}}', r"Tu as ajouté $" + p + r"~\unit{€}$ : il faut ajouter le montant de"
                       r" l'augmentation, $" + p + r"~\%$ du prix.", 'pourcentage ajouté'),
                     E('{{eval:N-N*' + p + '/100}}', r"Tu as enlevé l'augmentation : le prix augmente, on"
                       r" **ajoute**.", 'réduction'),
                     E('{{eval:N*' + p + '/100}}', r"C'est le montant de l'augmentation : le nouveau prix, c'est"
                       r" l'ancien plus l'augmentation.", 'augmentation seule')])],
                  [r"L'augmentation : $" + p + r"~\%$ de ${{N}}$, c'est ${{N}} \times " + p + r" \div 100 = " + SOL
                   + r"{ {{eval:N*" + p + r"/100}} }~\unit{€}$.",
                   r"Le nouveau prix : ${{N}} + {{eval:N*" + p + r"/100}} = " + SOL + r"{ {{eval:N+N*" + p
                   + r"/100}} }~\unit{€}$."],
                  r"Calcule d'abord $" + p + r"~\%$ de ${{N}}$.", vars_)


E_RECOPIE = r"Tu as recopié le pourcentage : l'augmentation est ce pourcentage **du prix**."
ajouter('28-P5-augmentation-pourcentage', modele(
    'Problème : une augmentation en pourcentage', '5-085', N_PC,
    [p5_var(r"Un abonnement coûte ${{N}}~\unit{€}$ par an. Son prix augmente de $10~\%$.", '10',
            [('c', '2..9'), ('N', 'eval:100*c')],
            [E('10', E_RECOPIE, 'pourcentage recopié'),
             E('{{eval:N*10}}', r"Tu as multiplié par $10$ sans diviser par $100$ : $10~\%$ de ${{N}}$, c'est"
               r" ${{N}} \times 10 \div 100$.", 'sans ÷ 100'),
             E('{{eval:N/100}}', r"Tu as calculé $1~\%$ : il en faut $10$ fois plus.", '1 %')]),
     p5_var(r"Un loyer est de ${{N}}~\unit{€}$ par mois. Il augmente de $5~\%$.", '5',
            [('k', '20..45'), ('N', 'eval:20*k')],
            [E('5', E_RECOPIE, 'pourcentage recopié'),
             E('{{eval:N/5}}', r"Tu as divisé par $5$ : $5~\%$, c'est $5$ sur $100$, soit ${{N}} \div 20$.",
               'divisé par 5'),
             E('{{eval:N*5}}', r"Tu as multiplié par $5$ sans diviser par $100$ : $5~\%$ de ${{N}}$, c'est"
               r" ${{N}} \times 5 \div 100$.", 'sans ÷ 100')])],
    [], "Augmentation de 10 % (abonnement) et de 5 % (loyer) : montant puis nouveau prix ; erreurs prévues :"
    " pourcentage recopié, ÷ p, sans ÷ 100, réduction, augmentation seule", delay=60))


# ---------------------------------------------------------------------------------------------
# Specs des modèles à saisie et des étapes à ranger
# ---------------------------------------------------------------------------------------------

SPECS_SAISIES = {
    '07-A1': [{'k': 3, 'a': 4, 'b': 12}, {'k': 15, 'a': 3, 'b': 8}],
    '12-A2': [{'t': 3, 'w': 12}, {'m': 20, 'v': 18}],
    '13-A3': [{'k': 4, 'a': 3, 'b': 7, 'c': 5}, {'k10': 25, 'a': 2, 'b': 6, 'c': 10}],
    '14-A4': [{'a': 5}, {'a': 2}],
    '16-P2': [{'v': 15, 't': 3}, {'w': 5, 't': 2}],
    '21-P3': [{'T': 20, 'n1': 4, 'n2': 6, 'n3': 3}, {'u1': 2, 'u2': 1, 'u3': 3}],
    '27-A5': [{'p': 7, 'c': 3}, {'p': 25, 'j': 12}],
    '28-P5': [{'c': 4}, {'k': 30}],
}

# Ordres affichés (ranger-attendus.ts, sous les variables de la spec) : à relever puis recopier ici.
ORDRES = {'03-M1': {0: (['2', '0', '1'], {'k': 3, 'a': 2, 'b': 5, 'c': 8}, 'deuxième et troisième étapes échangées')},
          '20-M6': {0: (['3', '0', '1', '2'], {'b': 4, 'a': 1, 'k': 12}, 'deuxième et troisième étapes échangées')}}


def poser_specs():
    for nom, m in MODELES:
        cle = nom[:5]
        if cle in SPECS_SAISIES:
            m['testSpecs'] = sum((specs_saisie(vi, m['variations'][vi], base)
                                  for vi, base in enumerate(SPECS_SAISIES[cle])), [])
        if cle in ORDRES:
            m['testSpecs'] = sum((specs_ranger(vi, o, v, d) for vi, (o, v, d) in ORDRES[cle].items()), [])


GRANDS = {'14-A4'}  # échelle 1/(100 000 a) : sondée dans question:specs


def controles():
    total = 0
    for nom, m in MODELES:
        for vi, v in enumerate(m['variations']):
            for d in v.get('variables', []):
                assert d['name'] not in ('e', 'i'), (nom, d['name'])
            n_tirages = 0
            for env in tirages(v):
                n_tirages += 1
                for b in v.get('blanks', []):
                    if 'expectedErrors' not in b:
                        continue
                    juste = valeur(b['expectedAnswer'], env)
                    assert 0 < juste, (nom, vi, env, juste)
                    if '\\frac' not in b['expectedAnswer']:
                        assert decimal_fini(juste) and juste < 10000, (nom, vi, env, juste)
                        if juste.denominator != 1:
                            assert b.get('acceptDecimal'), (nom, vi, 'décimal sans acceptDecimal')
                    erreurs = [valeur(e['answer'], env) for e in b['expectedErrors']]
                    for e, x in zip(b['expectedErrors'], erreurs):
                        assert x > 0, (nom, vi, env, e['label'], x)
                        if '\\frac' not in e['answer']:
                            assert decimal_fini(x) and (x < 10000 or nom[:5] in GRANDS), (nom, vi, env, e['label'], x)
                            if x.denominator != 1:
                                assert b.get('acceptDecimal'), (nom, vi, e['label'], 'erreur décimale')
                    assert all(x != juste for x in erreurs), (nom, vi, env, juste, erreurs)
                    assert len(set(erreurs)) == len(erreurs), (nom, vi, env, erreurs)
                    total += 1
            assert n_tirages > 0, (nom, vi, 'aucun tirage')
            print(f'  {nom} v{vi} : {n_tirages} tirages')
    print('cases à saisie vérifiées (tous les tirages) :', total)


def controles_metier():
    """Vérités mathématiques des tirages."""
    for nom, m in MODELES:
        cle = nom[:5]
        for vi, v in enumerate(m['variations']):
            for env in tirages(v):
                g = {k: x for k, x in env.items()}
                if cle in ('18-C8', '19-M5', '20-M6'):
                    assert Fraction(g['n'], g['t']) == Fraction(g['a'], g['b']) == Fraction(g['p'], 100), env
                    assert g['p'].denominator == 1 and 100 % int(g['t']) != 0, env
                if cle == '21-P3':
                    assert sum(g['n' + s] for s in '1234') == g['T'], env
                    assert all(g['n' + s] >= 1 for s in '1234'), env
                if cle == '22-P4':
                    assert g['a'] * g['B'] != g['b'] * g['A'] and g['b'] > g['a'], env
                    assert (100 * g['a'] / g['A']).denominator == 1 and (100 * g['b'] / g['B']).denominator == 1, env
                if cle == '24-C10' and vi == 1:
                    assert (g['N'] * g['p'] / 100).denominator == 1 and g['N'] / g['p'] != g['N'] * g['p'] / 100, env
                if cle == '26-M8':
                    assert (g['N'] * g['p'] / 100).denominator == 1, env
                if cle == '27-A5':
                    assert (g['N'] * g['p'] / 100).denominator == 1, env
                if cle == '12-A2' and vi == 1:
                    assert g['d'].denominator == 1, env
    print('contrôles métier : OK')


def sans_barre(x):
    if isinstance(x, str):
        return x.replace("\\'", "'").replace('\\n', '\n')
    if isinstance(x, list):
        return [sans_barre(y) for y in x]
    if isinstance(x, dict):
        return {k: sans_barre(v) for k, v in x.items()}
    return x


def ecrire(nom, m):
    os.makedirs(DOSSIER, exist_ok=True)
    chemin = os.path.join(DOSSIER, nom + '.json')
    ancien = json.load(open(chemin, encoding='utf-8')) if os.path.exists(chemin) else {}
    if 'id' in ancien:
        m = {'id': ancien['id'], **m}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


if __name__ == '__main__':
    MODELES[:] = [(n, sans_barre(m)) for n, m in MODELES]
    controles()
    controles_metier()
    poser_specs()
    assert len(MODELES) == 28, len(MODELES)
    for nom, m in MODELES:
        ecrire(nom, m)
    print(len(MODELES), 'modèles écrits dans', DOSSIER)
