"""Écrit les 7 modèles neufs de la partie 3 « Probabilités » du chantier series-5e-statistiques
(5e, chapitre « Résumer des données et prévoir le hasard ») dans le dossier donné
(scripts/questions/5e-series-statistiques), préfixes 18 à 24.

Phase 0 validée par David le 2026-12-21 : docs/wip/series-5e-statistiques-progress.md, section
« Lot des modèles : phase 0 » (C10, C11, C12, C13, P4, C14, A2). Détail des variations :
docs/wip/questions/series-5e-statistiques-composition.py.

Formes :
- Cours : cartes à retourner (C10, C12, C14 : `courseCard`, modèles à part, non évaluables) et vrai/faux
  (C11, C13 : `melanger: non`, Vrai = 0, Faux = 1, aucune erreur prévue, le piège dans la correction).
  Intention `course`. Jamais `courseQuestion`.
- P4 : deux cases à saisie (probabilité de chaque situation, fraction attendue, `acceptDecimal`,
  fractions non simplifiées acceptées), puis un choix (la situation la plus favorable, options nommées
  sans recopier leurs données, `melanger: non`, index de la bonne option tiré par `{{if}}`). Tirages :
  les deux probabilités ne sont jamais égales ; dénominateurs différents.
- A2 : une case à saisie par variation ; tableau de 6 faces vertical (une ligne par face).
Cases à saisie : trois erreurs prévues, écrites une seule fois en texte du modèle ; le même texte sert
au contrôle (`controles`) : sur TOUS les tirages, aucune erreur n'égale la bonne réponse ni une autre
erreur de la case, toutes positives et < 10 000.
Un coup de pouce et une correction en étapes par variation. Variables : jamais `e` ni `i`.
Pas de `\\'` : chaînes brutes entre guillemets doubles ; les sauts de ligne en chaînes ordinaires.

Rangement : 5-082 → « Probabilités > Expériences aléatoires > événements » ; 5-083 → « … > équiprobabilité » ;
5-084 → « … > fréquences ».

Usage : python3 docs/wip/questions/series-5e-statistiques-p3.py scripts/questions/5e-series-statistiques
"""
import json
import math
import os
import re
import sys
from fractions import Fraction

DOSSIER = sys.argv[1] if __name__ == '__main__' else None

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
N_EVT = 'Probabilités > Expériences aléatoires > événements'
N_EQUI = 'Probabilités > Expériences aléatoires > équiprobabilité'
N_FREQ = 'Probabilités > Expériences aléatoires > fréquences'
PRIM = r"\textcolor{{{color:primary}}}"
FRACTIONS = {'acceptDecimal': True}


def P(x):
    """Mis en couleur ; espaces aux bords : jamais `}}` dans une branche de `{{if}}`."""
    return PRIM + '{ ' + x + ' }'


def fr(n, d):
    return r"\dfrac{ " + n + ' }{ ' + d + ' }'


# ---------------------------------------------------------------------------------------------
# Évaluation des textes du modèle ({{v}}, {{eval:…;d}}, {{if:cond|oui|non}}, `eval:` d'une variable)
# ---------------------------------------------------------------------------------------------

FONCTIONS = {'gcd': lambda a, b: Fraction(math.gcd(int(a), int(b))),
             'mod': lambda a, b: Fraction(a) % Fraction(b)}


def _valeur(expr, env):
    r = eval(expr.replace('^', '**'), dict(FONCTIONS),
             {k: Fraction(v) for k, v in env.items()})
    return r if isinstance(r, bool) else Fraction(r)


def _texte_nombre(x):
    x = Fraction(x)
    return str(x.numerator) if x.denominator == 1 else str(float(x)).replace('.', ',')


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
                out += _texte_nombre(_valeur(resoudre(corps[5:].split(';')[0], env), env))
            elif corps.startswith('color:') or corps.startswith('solution:'):
                out += texte[i:j]
            else:
                out += _texte_nombre(env[corps])
            i = j
        else:
            out += texte[i]
            i += 1
    return out


def lire(texte):
    """Réponse tapée → nombre exact : `\\dfrac{3}{8}`, `\\frac{3}{8}`, `0,375`, `0{,}375`, `12`."""
    s = texte.replace(' ', '').replace('{,}', ',').replace(',', '.')
    m = re.fullmatch(r'\\d?frac\{(\d+)\}\{(\d+)\}', s)
    if m:
        return Fraction(int(m.group(1)), int(m.group(2)))
    return Fraction(s)


def tape(texte):
    """Réponse du modèle résolue → réponse tapée (`\\dfrac` → `\\frac`, sans espaces)."""
    return texte.replace(' ', '').replace(r"\dfrac", r"\frac")


# ---------------------------------------------------------------------------------------------
# Briques
# ---------------------------------------------------------------------------------------------

def spec(desc, vi, answers, status, variables=None, message=None):
    s = {'description': desc, 'variationIndex': vi,
         'variables': {k: _texte_nombre(v) if not isinstance(v, str) else v
                       for k, v in (variables or {}).items()},
         'answers': answers if isinstance(answers, list) else [answers],
         'expected': {'status': status}}
    if message:
        s['expected']['expectedErrorMessage'] = message
    return s


def modele(title, point, noeud, variations, specs, description, intent=None, carte=False,
           delay=30, options=None):
    opts = dict(options or {})
    if intent:
        opts['intent'] = intent
    if carte:
        opts['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['5'], 'level': 1, 'delay': delay,
         'status': 'draft'}
    if opts:
        m['options'] = opts
    m.update({'shared': {}, 'variations': variations, 'testSpecs': specs})
    return m


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def tirage(v, variables, conditions):
    if variables:
        v['variables'] = [{'name': n, 'expression': x} for n, x in variables]
    if conditions:
        v['conditions'] = list(conditions)
    return v


def vrai_faux(affirmation, vrai, steps, hint):
    return {'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]}, 'hint': hint}


def specs_vf(vi, vrai):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct'),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect')]


def E(answer, message, label):
    """Erreur prévue : `answer` = texte du modèle (`{{eval:c/N;d}}`, `\\dfrac{…}{…}`…)."""
    return {'answer': answer, 'message': message, 'label': label}


def G(cond, sinon, sioui, label=None):
    """Erreur gardée : `sioui` quand `cond` est vraie, `sinon` sinon (imbrications permises) ;
    `label` court (80 caractères au plus)."""
    return {'cond': cond, 'sinon': sinon, 'sioui': sioui, 'label': label}


def _ecrire_erreur(e):
    if 'cond' in e:
        oui, non = _ecrire_erreur(e['sioui']), _ecrire_erreur(e['sinon'])
        return {'answer': '{{if:' + e['cond'] + '|' + oui['answer'] + '|' + non['answer'] + '}}',
                'message': '{{if:' + e['cond'] + '|' + oui['message'] + '|' + non['message'] + '}}',
                'label': e['label'] or (non['label'] + ' ; ' + oui['label'] + ' si ' + e['cond'])}
    return dict(e)


# Variations à saisie gardées pour les contrôles et les specs :
# nom → (domaines, conditions, cases) ; case = (juste, erreurs) ; `None` = case de choix.
SAISIES = {}


def saisies(nom, enonce, cases, steps, hint, domaines, conditions=(), choix=None):
    """Cases à saisie (`cases` = [(juste, [erreurs])]), puis un choix éventuel
    (`choix` = index attendu, texte du modèle)."""
    SAISIES[nom] = (list(domaines), list(conditions), list(cases))
    blanks = [dict({'expectedAnswer': j, 'expectedErrors': [_ecrire_erreur(x) for x in errs]},
                   **reglages) for j, errs, reglages in cases]
    if choix is not None:
        blanks.append({'expectedAnswer': choix})
    return tirage({'statement': enonce, 'variables': [], 'conditions': [], 'blanks': blanks,
                   'correction': {'steps': steps}, 'hint': hint}, list(domaines), list(conditions))


def derives(domaines, env):
    env = dict(env)
    for nom, expr in domaines:
        if nom in env:
            env[nom] = Fraction(env[nom])
            continue
        assert expr.startswith('eval:') or ('..' not in expr and '|' not in resoudre(expr, env)), \
            f'variable tirée {nom} absente de la spec'
        env[nom] = valeur_variable(expr, env)
    return env


def valeur_variable(expr, env):
    if expr.startswith('eval:'):
        return _valeur(resoudre(expr[5:], env), env)
    return Fraction(resoudre(expr, env))


def message_obtenu(message):
    """Message tel que le juge le rend (`question:specs`, « obtenu »)."""
    return message


def specs_cases(nom, vi, variables, choix_juste=None, choix_faux=(), autres_justes=()):
    """Spec juste + une spec par erreur prévue (la case fautive, les autres justes) ; choix éventuel
    en dernière case ; `autres_justes` = [(case, réponse tapée, description)]."""
    domaines, _, cases = SAISIES[nom]
    env = derives(domaines, variables)
    variables = {n: env[n] for n, _ in domaines}
    justes = [tape(resoudre(j, env)) for j, _, _ in cases]
    fin = [choix_juste] if choix_juste is not None else []
    out = [spec('Réponses justes : ' + ' ; '.join(justes + fin), vi, justes + fin, 'correct',
                variables)]
    for k, rep, desc in autres_justes:
        r = list(justes)
        r[k] = rep
        out.append(spec('Réponse juste, ' + desc, vi, r + fin, 'correct', variables))
    for k, (_, errs, _) in enumerate(cases):
        for e in errs:
            w = _ecrire_erreur(e)
            r = list(justes)
            r[k] = tape(resoudre(w['answer'], env))
            out.append(spec(f'Case {k + 1}, erreur prévue : ' + resoudre(w['label'], env), vi,
                            r + fin, 'incorrect', variables,
                            message_obtenu(resoudre(w['message'], env))))
    for c, desc in choix_faux:
        out.append(spec('Erreur de choix : ' + desc, vi, justes + [c], 'incorrect', variables))
    return out


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# =============================================================================================
# Évènements (5-082)
# =============================================================================================

ajouter('18-C10-carte-vocabulaire-du-hasard', modele(
    'Carte : le vocabulaire du hasard', '5-082', N_EVT,
    [carte_v(r"Que veulent dire « expérience aléatoire », « issue » et « évènement » ?",
             [r"Une expérience est **aléatoire** quand on connaît tous les résultats possibles sans"
              r" pouvoir prévoir lequel sortira : lancer un dé, tirer une carte au hasard.",
              r"Chaque résultat possible est une **issue** : en lançant un dé à $6$ faces, les issues"
              r" sont $1$, $2$, $3$, $4$, $5$ et $6$.",
              r"Un **évènement** est une condition que des issues réalisent : « obtenir un nombre"
              r" pair » est réalisé par les issues $2$, $4$ et $6$.",
              r"Un évènement **impossible** n'est réalisé par aucune issue (« obtenir $7$ ») ; un"
              r" évènement **certain** l'est par toutes (« obtenir un nombre plus petit que $10$ »)."],
             r"En lançant un dé, peux-tu dire à l'avance ce que tu vas obtenir ?")],
    [], 'Carte de cours : expérience aléatoire (résultats connus, imprévisibles), issue, évènement'
    ' réalisé par des issues (nombre pair : 2, 4, 6), évènement impossible et certain',
    intent='course', carte=True))

ajouter('19-C11-vrai-faux-experience-issue-evenement', modele(
    'Cours : vrai ou faux sur expérience, issue et évènement', '5-082', N_EVT,
    [vrai_faux(r"Mesurer la longueur de sa table avec une règle est une expérience aléatoire.", False,
               [r"On peut prévoir le résultat : la table a toujours la même longueur.",
                r"Une expérience est aléatoire quand on connaît les résultats possibles sans pouvoir"
                r" prévoir lequel sortira, comme lancer un dé."],
               r"Peux-tu prévoir le résultat avant de mesurer ?"),
     vrai_faux(r"On lance un dé à $6$ faces. L'évènement « obtenir $7$ » est impossible.", True,
               [r"Les issues sont $1$, $2$, $3$, $4$, $5$ et $6$ : aucune ne réalise « obtenir $7$ ».",
                r"Un évènement réalisé par aucune issue est impossible."],
               r"Quelles sont les issues du lancer d'un dé à $6$ faces ?"),
     vrai_faux(r"On lance un dé à $6$ faces. « Obtenir $5$ » est une issue de cette expérience.", True,
               [r"Les issues sont les résultats possibles : $1$, $2$, $3$, $4$, $5$ et $6$.",
                r"$5$ en fait partie : « obtenir $5$ » est une issue (et aussi un évènement, réalisé"
                r" par cette seule issue)."],
               r"Quels résultats peut-on obtenir en lançant le dé ?"),
     vrai_faux(r"On lance un dé à $6$ faces. L'évènement « obtenir un nombre pair » est réalisé par"
               r" une seule issue.", False,
               [r"Les nombres pairs du dé sont $2$, $4$ et $6$ : trois issues réalisent cet évènement.",
                r"Un évènement peut être réalisé par plusieurs issues ; une issue, elle, est un seul"
                r" résultat."],
               r"Quels nombres pairs y a-t-il sur un dé ?")],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True) + specs_vf(3, False),
    'Vrai ou faux : mesurer sa table n’est pas aléatoire (faux) ; obtenir 7 est impossible (vrai) ;'
    ' obtenir 5 est une issue (vrai) ; nombre pair réalisé par une seule issue (faux)',
    intent='course', delay=20))


# =============================================================================================
# Équiprobabilité (5-083)
# =============================================================================================

ajouter('20-C12-carte-calculer-une-probabilite', modele(
    'Carte : calculer une probabilité', '5-083', N_EQUI,
    [carte_v(r"Comment calcule-t-on une probabilité quand les issues ont toutes la même chance ?",
             [r"Les issues ont toutes la même chance de sortir avec un dé équilibré, ou en tirant au"
              r" hasard des objets pareils au toucher : elles sont **équiprobables**.",
              r"La probabilité d'un évènement est alors $\dfrac{\text{nombre d'issues qui le"
              r" réalisent}}{\text{nombre total d'issues}}$.",
              r"« Une chance sur quatre », c'est une probabilité de $\dfrac{1}{4}$, soit $0{,}25$ ou"
              r" $25~\%$.",
              r"Une probabilité va de $0$ (évènement impossible) à $1$ (évènement certain) : pile,"
              r" $\dfrac{1}{2}$ ; une face d'un dé, $\dfrac{1}{6}$ ; gagner au loto, presque $0$."],
             r"Avec un dé équilibré, combien d'issues ? Combien réalisent l'évènement ?")],
    [], 'Carte de cours : issues équiprobables, probabilité = issues favorables ÷ issues ; une chance'
    ' sur quatre = 1/4 = 0,25 = 25 % ; échelle de 0 à 1 (pile 1/2, une face 1/6, loto presque 0)',
    intent='course', carte=True))

ajouter('21-C13-vrai-faux-probabilites', modele(
    'Cours : vrai ou faux sur les probabilités', '5-083', N_EQUI,
    [vrai_faux(r"« Une chance sur quatre », c'est une probabilité de $\dfrac{1}{4}$.", True,
               [r"Une chance sur quatre : une issue favorable sur quatre issues qui ont la même chance.",
                r"La probabilité est $\dfrac{1}{4}$, soit $0{,}25$ ou $25~\%$."],
               r"Combien d'issues favorables, sur combien ?"),
     vrai_faux(r"La probabilité de ne pas trouver la bonne combinaison au loto est proche de $1$.",
               True,
               [r"Il y a des millions de combinaisons et une seule gagne : gagner a une probabilité"
                r" proche de $0$.",
                r"Ne pas gagner est donc presque certain : sa probabilité est proche de $1$."],
               r"Gagner au loto, est-ce presque impossible ou presque certain ?"),
     vrai_faux(r"On lance un dé à $6$ faces dix fois de suite. La probabilité d'obtenir $1$ à chaque"
               r" lancer est $\dfrac{10}{6}$.", False,
               [r"Une probabilité ne dépasse jamais $1$ ; or $\dfrac{10}{6}$ est plus grand que $1$.",
                r"Obtenir $1$ dix fois de suite est très peu probable : la probabilité est proche de"
                r" $0$."],
               r"Une probabilité peut-elle être plus grande que $1$ ?"),
     vrai_faux(r"Un sac contient $3$ boules rouges et $1$ boule verte, pareilles au toucher. On a une"
               r" chance sur deux de tirer la verte, puisqu'il y a deux couleurs.", False,
               [r"Ce sont les boules qui ont la même chance d'être tirées, pas les couleurs : il y a"
                r" $4$ boules, dont $1$ verte.",
                r"La probabilité de tirer la verte est $\dfrac{1}{4}$ : une chance sur quatre."],
               r"Combien de boules y a-t-il dans le sac ?")],
    specs_vf(0, True) + specs_vf(1, True) + specs_vf(2, False) + specs_vf(3, False),
    'Vrai ou faux : une chance sur quatre = 1/4 (vrai) ; ne pas gagner au loto, proche de 1 (vrai) ;'
    ' dix fois 1 de suite, 10/6 (faux) ; 3 rouges et 1 verte, une chance sur deux (faux)',
    intent='course', delay=20))

# P4 — comparer deux probabilités
S_DEF = r"Tu as divisé par le nombre de boules bleues : divise par le nombre **total** de boules du sac."
S_ENV = (r"Ta fraction est à l'envers : une probabilité ne dépasse jamais $1$. C'est le nombre de boules"
         r" rouges divisé par le nombre total de boules.")
S_AUTRE = r"C'est la probabilité de tirer une boule bleue : on cherche celle de tirer une boule rouge."
R_DEF = (r"Tu as divisé par le nombre de secteurs perdants : divise par le nombre **total** de"
         r" secteurs, ${{n}}$.")
R_ENV = (r"Ta fraction est à l'envers : une probabilité ne dépasse jamais $1$. C'est le nombre de"
         r" secteurs gagnants divisé par le nombre total de secteurs.")
D_DEF = r"Tu as divisé par le nombre de faces perdantes : divise par le nombre **total** de faces, $6$."
D_ENV = (r"Ta fraction est à l'envers : une probabilité ne dépasse jamais $1$. C'est le nombre de faces"
         r" gagnantes divisé par le nombre total de faces.")
PERDRE = r"C'est la probabilité de perdre : on cherche celle de gagner."

CHOIX_SACS = '\n\n```choix\nmelanger: non\n- le sac A\n- le sac B\n- les deux sacs, autant\n```'
CHOIX_JEUX = '\n\n```choix\nmelanger: non\n- la roue\n- le dé\n- les deux jeux, autant\n```'


def egal_ou(cond, oui, non):
    return '{{if:' + cond + '|' + oui + '|' + non + '}}'


ajouter('22-P4-probleme-comparer-deux-probabilites', modele(
    'Problème : comparer deux probabilités', '5-083', N_EQUI,
    [saisies('P4-v0',
             r"Le sac A contient ${{r}}$ boules rouges et ${{v}}$ boules bleues. Le sac B contient"
             r" ${{s}}$ boules rouges et ${{w}}$ boules bleues. Toutes les boules sont pareilles au"
             r" toucher. On tire une boule au hasard dans un sac : on gagne si elle est rouge."
             + '\n\n' +
             r"La probabilité de gagner est $?$ avec le sac A et $?$ avec le sac B."
             + '\n\n' + r"Le plus favorable est :" + CHOIX_SACS,
             [(fr('{{r}}', '{{t}}'),
               [E(fr('{{r}}', '{{v}}'), S_DEF, 'rouges ÷ bleues'),
                E(fr('{{t}}', '{{r}}'), S_ENV, 'fraction renversée'),
                E(fr('{{v}}', '{{t}}'), S_AUTRE, 'probabilité de la bleue')], FRACTIONS),
              (fr('{{s}}', '{{u}}'),
               [E(fr('{{s}}', '{{w}}'), S_DEF, 'rouges ÷ bleues'),
                E(fr('{{u}}', '{{s}}'), S_ENV, 'fraction renversée'),
                E(fr('{{w}}', '{{u}}'), S_AUTRE, 'probabilité de la bleue')], FRACTIONS)],
             [r"Les boules sont pareilles au toucher : chacune a la même chance d'être tirée. La"
              r" probabilité de gagner est $\dfrac{\text{nombre de boules rouges}}{\text{nombre total"
              r" de boules}}$.",
              r"Sac A : ${{r}}$ rouges sur ${{t}}$ boules, la probabilité est $"
              + P(fr('{{r}}', '{{t}}')) + r"$. Sac B : ${{s}}$ rouges sur ${{u}}$ boules, la"
              r" probabilité est $" + P(fr('{{s}}', '{{u}}')) + '$.',
              r"Pour comparer, on écrit les deux fractions avec le dénominateur ${{L}}$ : $\dfrac{ {{r}} }"
              r"{ {{t}} } = \dfrac{ {{eval:r*L/t}} }{ {{L}} }$ et "
              + egal_ou('u==L', r"$\dfrac{ {{s}} }{ {{u}} }$ l'a déjà.",
                        r"$\dfrac{ {{s}} }{ {{u}} } = \dfrac{ {{eval:s*L/u}} }{ {{L}} }$."),
              egal_ou('r*u>s*t',
                      r"${{eval:r*L/t}} > {{eval:s*L/u}}$ : le plus favorable est $"
                      + P(r"\text{le sac A}") + '$.',
                      r"${{eval:s*L/u}} > {{eval:r*L/t}}$ : le plus favorable est $"
                      + P(r"\text{le sac B}") + '$.')
              + r" Compter seulement les boules rouges ne suffit pas : il faut les rapporter au nombre"
              r" total de boules du sac. Et les probabilités ne sont pas égales : les deux sacs ne se"
              r" valent pas."],
             r"Pour comparer les deux probabilités, écris-les avec le même dénominateur.",
             [('t', '6|8'), ('u', '10|12'), ('r', '2..{{eval:t-2}}'), ('s', '2..{{eval:u-2}}'),
              ('v', 'eval:t-r'), ('w', 'eval:u-s'), ('L', 'eval:t*u/gcd(t,u)')],
             ['2*r!=t', '2*s!=u', 'r*u!=s*t'], choix='{{if:r*u>s*t|0|1}}'),
     saisies('P4-v1',
             r"Jeu de la roue : une roue est partagée en ${{n}}$ secteurs égaux, dont ${{g}}$ sont"
             r" gagnants ; on la fait tourner. Jeu du dé : on lance un dé équilibré à $6$ faces et on"
             r" gagne si on obtient " + egal_ou('k==1', r"le $6$",
                                               r"un nombre supérieur ou égal à ${{eval:7-k}}$") + '.'
             + '\n\n' +
             r"La probabilité de gagner est $?$ avec la roue et $?$ avec le dé."
             + '\n\n' + r"Le jeu le plus favorable est :" + CHOIX_JEUX,
             [(fr('{{g}}', '{{n}}'),
               [E(fr('{{g}}', '{{eval:n-g}}'), R_DEF, 'gagnants ÷ perdants'),
                E(fr('{{n}}', '{{g}}'), R_ENV, 'fraction renversée'),
                E(fr('{{eval:n-g}}', '{{n}}'), PERDRE, 'probabilité de perdre')], FRACTIONS),
              (fr('{{k}}', '6'),
               [E(fr('{{k}}', '{{eval:6-k}}'), D_DEF, 'gagnantes ÷ perdantes'),
                E(fr('6', '{{k}}'), D_ENV, 'fraction renversée'),
                E(fr('{{eval:6-k}}', '6'), PERDRE, 'probabilité de perdre')], FRACTIONS)],
             [r"Les secteurs sont égaux et le dé est équilibré : les issues sont équiprobables. La"
              r" probabilité de gagner est $\dfrac{\text{nombre d'issues gagnantes}}{\text{nombre"
              r" total d'issues}}$.",
              r"Roue : ${{g}}$ secteurs gagnants sur ${{n}}$, la probabilité est $"
              + P(fr('{{g}}', '{{n}}')) + r"$. Dé : "
              + egal_ou('k==1', r"seul le $6$ gagne",
                        egal_ou('k==2', r"le $5$ et le $6$ gagnent, soit $2$ faces",
                                r"les faces de ${{eval:7-k}}$ à $6$ gagnent, soit ${{k}}$ faces"))
              + r" sur $6$, la probabilité est $" + P(fr('{{k}}', '6')) + '$.',
              r"Pour comparer, on écrit les deux fractions avec le dénominateur ${{L}}$ : "
              + egal_ou('n==L', r"$\dfrac{ {{g}} }{ {{n}} }$ l'a déjà",
                        r"$\dfrac{ {{g}} }{ {{n}} } = \dfrac{ {{eval:g*L/n}} }{ {{L}} }$")
              + r" et $\dfrac{ {{k}} }{6} = \dfrac{ {{eval:k*L/6}} }{ {{L}} }$.",
              egal_ou('6*g>k*n',
                      r"${{eval:g*L/n}} > {{eval:k*L/6}}$ : le plus favorable est $"
                      + P(r"\text{la roue}") + '$.',
                      r"${{eval:k*L/6}} > {{eval:g*L/n}}$ : le plus favorable est $"
                      + P(r"\text{le dé}") + '$.')
              + r" On compare les probabilités, pas les nombres d'issues gagnantes ; elles ne sont pas"
              r" égales : les deux jeux ne se valent pas."],
             r"Pour comparer les deux probabilités, écris-les avec le même dénominateur.",
             [('n', '8|10|12'), ('g', '2..{{eval:n-2}}'), ('k', '1|2|4|5'),
              ('L', 'eval:6*n/gcd(6,n)')],
             ['2*g!=n', '6*g!=k*n'], choix='{{if:6*g>k*n|0|1}}')],
    [], 'Comparer deux probabilités : deux sacs de boules rouges et bleues (dénominateurs 6 ou 8 contre'
    ' 10 ou 12), une roue contre un dé ; probabilité de chaque situation puis la plus'
    ' favorable (erreurs prévues : favorables ÷ défavorables, fraction renversée, probabilité de'
    ' l’autre couleur ou de perdre)', delay=90,
    options={'constraints': {'reducedFractions': 'off'}}))


# =============================================================================================
# Fréquences (5-084)
# =============================================================================================

ajouter('23-C14-carte-repeter-une-experience', modele(
    'Carte : répéter une expérience', '5-084', N_FREQ,
    [carte_v(r"Que se passe-t-il quand on répète une expérience aléatoire ?",
             [r"On note le résultat de chaque essai dans un tableau d'effectifs.",
              r"La **fréquence** d'une issue est $\dfrac{\text{effectif de l'issue}}{\text{nombre"
              r" d'essais}}$ ; on peut l'écrire en nombre décimal ou en pourcentage.",
              r"D'une série d'essais à l'autre, les fréquences changent : c'est le hasard.",
              r"Plus on répète l'expérience, plus la fréquence d'une issue se rapproche de sa"
              r" probabilité : sur $1\,000$ lancers d'une pièce, pile sort environ $500$ fois."],
             r"Que divise-t-on pour obtenir une fréquence ?")],
    [], 'Carte de cours : tableau d’effectifs des essais, fréquence = effectif ÷ nombre d’essais,'
    ' fréquences variables d’une série à l’autre, proches de la probabilité sur beaucoup d’essais',
    intent='course', carte=True))


def tableau_de(lignes):
    """Tableau vertical d'un dé : une ligne par face (6 lignes, lisible sur petit téléphone)."""
    return ('| Face | Effectif |\n|---|---|\n'
            + ''.join(f'| ${k}$ | {c} |\n' for k, c in enumerate(lignes, start=1)))


# Variation 1 : effectif de la sixième face. q = base des tirages, effectifs de q à q + 3.
A_SOMME = (r"C'est la somme des effectifs des cinq premières faces : retire-la du nombre de lancers,"
           r" ${{N}}$.")
A_TOTAL = r"C'est le nombre de lancers : retire-lui les effectifs des cinq premières faces."
A_SIXIEME = (r"Tu as partagé les lancers en six parts égales : les effectifs observés ne sont pas égaux."
             r" Retire du nombre de lancers les effectifs des cinq premières faces.")
A_OUBLI = r"Tu as oublié l'effectif de la face $5$ dans la somme des cinq premières faces."
# Variation 2 : fréquence d'une face en nombre décimal.
F_EFF = r"C'est l'effectif du $6$ : divise-le par le nombre de lancers, ${{N}}$."
F_PCT = (r"C'est la fréquence en pourcentage : on la demande en nombre décimal, sans multiplier par"
         r" $100$.")
F_CENT = (r"Tu as divisé par $100$ : la fréquence, c'est l'effectif divisé par le nombre de lancers,"
          r" ${{N}}$.")
# Variation 3 : fréquence de pile en pourcentage.
T_EFF = (r"C'est l'effectif de pile : divise-le par le nombre de lancers, $20$, puis multiplie par"
         r" $100$ pour l'écrire en pourcentage.")
T_DEC = r"C'est la fréquence en nombre décimal : multiplie-la par $100$ pour l'écrire en pourcentage."
T_FACE = r"C'est la fréquence de face : on demande celle de pile."

TIRAGE_DE = [('d1', '0..3'), ('d2', '0..3'), ('d3', '0..3'), ('d4', '0..3'), ('d5', '0..3')]


def effectifs(q):
    return [(f'x{k}', f'eval:{q}+d{k}') for k in range(1, 6)]


ajouter('24-A2-tableau-effectifs-et-frequences', modele(
    'Remplir un tableau d’effectifs et de fréquences', '5-084', N_FREQ,
    [saisies('A2-v0',
             r"On a lancé un dé à $6$ faces ${{N}}$ fois et noté les résultats." + '\n\n'
             + tableau_de(['${{x1}}$', '${{x2}}$', '${{x3}}$', '${{x4}}$', '${{x5}}$', '$?$']),
             [('{{c}}',
               [E('{{S}}', A_SOMME, 'somme des cinq'),
                E('{{N}}', A_TOTAL, 'nombre de lancers'),
                G('mod(N,6)==0',
                  E('{{eval:c+x5}}', A_OUBLI, 'face 5 oubliée dans la somme'),
                  G('N/6==c',
                    E('{{eval:N/6}}', A_SIXIEME, 'lancers ÷ 6'),
                    E('{{eval:c+x5}}', A_OUBLI, 'face 5 oubliée dans la somme')),
                  'lancers ÷ 6 (si entier et faux), sinon face 5 oubliée dans la somme')], {})],
             [r"La somme des effectifs est égale au nombre de lancers, ${{N}}$.",
              r"Cinq premières faces : ${{x1}} + {{x2}} + {{x3}} + {{x4}} + {{x5}} = {{S}}$.",
              r"Effectif du $6$ : ${{N}} - {{S}} = " + P('{{c}}') + '$.'],
             r"Que vaut la somme de tous les effectifs ?",
             [('N', '40|48|50|60'), ('q', '{{if:N==40|5|{{if:N==48|6|{{if:N==50|7|9}}}}}}')]
             + TIRAGE_DE + effectifs('q')
             + [('S', 'eval:x1+x2+x3+x4+x5'), ('c', 'eval:N-S')],
             ['c>=3', 'c<=15']),
     saisies('A2-v1',
             r"On a lancé un dé à $6$ faces ${{N}}$ fois et noté les résultats." + '\n\n'
             + tableau_de(['${{x1}}$', '${{x2}}$', '${{x3}}$', '${{x4}}$', '${{x5}}$', '${{c}}$'])
             + '\n' + r"La fréquence du $6$, en nombre décimal, est $?$.",
             [('{{eval:c/N;d}}',
               [E('{{c}}', F_EFF, 'effectif'),
                E('{{eval:100*c/N}}', F_PCT, 'pourcentage'),
                E('{{eval:c/100;d}}', F_CENT, 'effectif ÷ 100')], {})],
             [r"La fréquence du $6$ est son effectif divisé par le nombre de lancers.",
              r"$\dfrac{ {{c}} }{ {{N}} } = {{c}} \div {{N}} = " + P('{{eval:c/N;d}}') + '$.'],
             r"Combien de lancers en tout ?",
             [('N', '20|25|50'), ('q', '{{if:N==20|2|{{if:N==25|3|7}}}}')]
             + TIRAGE_DE + effectifs('q')
             + [('c', 'eval:N-x1-x2-x3-x4-x5')],
             ['c>=2', 'c<=12']),
     saisies('A2-v2',
             r"On a lancé une pièce $20$ fois et noté les résultats." + '\n\n'
             + '| Issue | Pile | Face |\n|---|---|---|\n| Effectif | ${{p}}$ | ${{eval:20-p}}$ |\n\n'
             + r"La fréquence de pile est $?~\%$.",
             [('{{eval:5*p}}',
               [E('{{p}}', T_EFF, 'effectif'),
                E('{{eval:p/20;d}}', T_DEC, 'fréquence décimale'),
                E('{{eval:100-5*p}}', T_FACE, 'pourcentage de face')], {})],
             [r"Fréquence de pile : $\dfrac{ {{p}} }{20} = {{eval:p/20;d}}$.",
              r"En pourcentage : ${{eval:p/20;d}} = \dfrac{ {{eval:5*p}} }{100} = "
              + P(r"{{eval:5*p}}~\%") + '$.'],
             r"Divise l'effectif de pile par le nombre de lancers, puis écris le résultat sur $100$.",
             [('p', '3..17')], ['p!=10'])],
    [], 'Tableau d’effectifs et de fréquences : effectif de la sixième face d’un dé (40, 48, 50 ou 60'
    ' lancers), fréquence d’une face en nombre décimal (20, 25 ou 50 lancers), fréquence de pile sur'
    ' 20 lancers en pourcentage (erreurs prévues : somme des cinq, nombre de lancers, lancers ÷ 6 ;'
    ' effectif, pourcentage, effectif ÷ 100 ; effectif, fréquence décimale, pourcentage de face)',
    delay=60))


# =============================================================================================
# Specs des saisies (variables fixes)
# =============================================================================================

SPECS = {
    '22-P4': lambda: (
        specs_cases('P4-v0', 0, {'t': 8, 'u': 12, 'r': 3, 's': 5}, '1',
                    [('0', 'le sac A'), ('2', 'les deux sacs')],
                    [(0, '0,375', 'en décimal'), (1, r"\frac{10}{24}", 'fraction non simplifiée')])
        + specs_cases('P4-v0', 0, {'t': 6, 'u': 10, 'r': 5, 's': 7}, '0',
                      [('1', 'le sac B, plus de boules rouges')], [(1, r"\frac{21}{30}", 'au dénominateur commun')])
        + specs_cases('P4-v1', 1, {'n': 8, 'g': 3, 'k': 2}, '0',
                      [('1', 'le dé'), ('2', 'les deux jeux')],
                      [(1, r"\frac{1}{3}", 'simplifiée'), (0, '0,375', 'en décimal')])
        + specs_cases('P4-v1', 1, {'n': 10, 'g': 3, 'k': 4}, '1', [('0', 'la roue')])),
    '24-A2': lambda: (
        specs_cases('A2-v0', 0, {'N': 48, 'd1': 1, 'd2': 3, 'd3': 0, 'd4': 2, 'd5': 1})
        + specs_cases('A2-v0', 0, {'N': 40, 'd1': 0, 'd2': 1, 'd3': 2, 'd4': 3, 'd5': 0})
        + specs_cases('A2-v1', 1, {'N': 50, 'd1': 1, 'd2': 2, 'd3': 0, 'd4': 3, 'd5': 2})
        + specs_cases('A2-v2', 2, {'p': 7})),
}


# =============================================================================================
# Contrôles par script
# =============================================================================================

def enumerer(domaines, conditions):
    def rec(k, env):
        if k == len(domaines):
            if all(_valeur(resoudre(c, env), env) for c in conditions):
                yield dict(env)
            return
        nom, expr = domaines[k]
        if expr.startswith('eval:'):
            valeurs = [valeur_variable(expr, env)]
        else:
            texte = resoudre(expr, env)
            if '..' in texte:
                lo, hi = texte.split('..')
                valeurs = [Fraction(x) for x in range(int(lo), int(hi) + 1)]
            elif '|' in texte:
                valeurs = [Fraction(x) for x in texte.split('|')]
            else:
                valeurs = [Fraction(texte)]
        for x in valeurs:
            env[nom] = x
            yield from rec(k + 1, env)
        del env[nom]
    return rec(0, {})


def controles():
    total = 0
    for nom, (domaines, conditions, cases) in SAISIES.items():
        n = 0
        for env in enumerer(domaines, conditions):
            for juste, errs, _ in cases:
                j = lire(resoudre(juste, env))
                vals = [lire(resoudre(_ecrire_erreur(x)['answer'], env)) for x in errs]
                assert all(x != j for x in vals), (nom, env, j, vals)
                assert len(set(vals)) == len(vals), (nom, env, j, vals)
                assert 0 < j < 10000 and all(0 < x < 10000 for x in vals), (nom, env, j, vals)
            n += 1
        assert n, nom
        total += n
        print(f'  {nom} : {n} tirage(s)')
    print('tirages vérifiés (saisies) :', total)
    return total


def sans_barre(x):
    """Garde-fou : aucun `\\'` ne doit rester (chaînes brutes à guillemets doubles)."""
    if isinstance(x, str):
        assert "\\'" not in x, x
        return x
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
        if cle in SPECS:
            m['testSpecs'] = SPECS[cle]()
        ecrire(nom, m)
    print(len(MODELES), 'modèles écrits dans', DOSSIER)
