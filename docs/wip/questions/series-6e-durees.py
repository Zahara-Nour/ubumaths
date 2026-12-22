"""Écrit les 21 modèles neufs du chantier series-6e-durees (6e, « Organiser son temps : horaires et
durées ») dans scripts/questions/6e-series-durees/.

Phase 0 validée par David le 2026-12-15 : docs/wip/series-6e-durees-progress.md, section
« Lot des modèles : phase 0 », groupes A à F.

Formes (comme le lot series-6e-triangles) :
- Cours : cartes à retourner (C1, C3, C5, C7 : `courseCard`, modèles à part, non évaluables) et
  vrai/faux (C2, C4, C6, C8 : `melanger: non`, Vrai = 0, Faux = 1), marqueur `courseQuestion`.
- Méthodes : choix simple de la démarche, sans calcul (bonne proposition écrite en premier, index 0),
  ou étapes à ranger (M8 : ordre affiché relevé par scripts/questions/ranger-attendus.ts).
- Application A1 et Problèmes P1 à P4 : cases à saisie (heures, minutes), erreurs prévues par case,
  vérifiées sur tous les tirages (verifier_plages).
Un coup de pouce par variation, qui ne donne jamais la réponse.

Rangement : A à C sous « Grandeurs et mesures > Durées > conversions » (6-156, 6-159) ; D à F sous
« … > calcul de durées » (6-157, 6-158, 6-206).

Usage : python3 docs/wip/questions/series-6e-durees.py scripts/questions/6e-series-durees
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
N_CONV = 'Grandeurs et mesures > Durées > conversions'
N_CALC = 'Grandeurs et mesures > Durées > calcul de durées'


# ---------------------------------------------------------------------------------------------
# Briques (celles du lot series-6e-triangles ; `modele` prend le nœud et la consigne d'exercice)
# ---------------------------------------------------------------------------------------------

def spec(desc, vi, answers, status, variables=None, message=None):
    s = {'description': desc, 'variationIndex': vi,
         'variables': {k: str(v) for k, v in (variables or {}).items()},
         'answers': answers if isinstance(answers, list) else [answers],
         'expected': {'status': status}}
    if message:
        s['expected']['expectedErrorMessage'] = message
    return s


def modele(title, point, noeud, variations, specs, description, cours=False, carte=False,
           delay=30, consigne=None):
    options = {}
    if cours:
        options['courseQuestion'] = True
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['6'], 'level': 1, 'delay': delay,
         'status': 'draft'}
    if consigne:
        m['exerciseInstruction'] = consigne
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
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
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


def saisies(enonce, cases, steps, hint, variables=None, conditions=None):
    """Cases à saisie : `cases` = [(réponse attendue, [erreurs prévues])]."""
    return tirage({'statement': enonce, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': a, 'expectedErrors': errs} for a, errs in cases],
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


def specs_cases(vi, variables, justes, erreurs_par_case):
    """Une spec `incorrect` par erreur prévue : la case fautive, les autres justes."""
    out = [spec('Réponses justes : ' + ', '.join(str(j) for j in justes), vi,
                [str(j) for j in justes], 'correct', variables)]
    for i, erreurs in enumerate(erreurs_par_case):
        for valeur, message in erreurs:
            reponses = [str(j) for j in justes]
            reponses[i] = str(valeur)
            out.append(spec(f'Case {i + 1}, erreur prévue : ' + message, vi, reponses,
                            'incorrect', variables, message))
    return out



MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


PRIM = r'\textcolor{{{color:primary.0}}}'


def P(x):
    """Mise en valeur dans une formule : P('35') → \\textcolor{…}{35}."""
    return PRIM + '{' + x + '}'


def mn(v):
    """Minutes d'un horaire sur deux chiffres : 9 h 05."""
    return '{{if:' + v + '<10|0{{' + v + '}}|{{' + v + '}}}}'


def hor(h, m):
    """Horaire « 9 h 05 », dans une formule."""
    return '{{' + h + r'}}~\unit{h}~' + mn(m)


def dur(h, m):
    """Durée « 1 h 35 min », dans une formule."""
    return '{{' + h + r'}}~\unit{h}~{{' + m + r'}}~\unit{min}'


CASES_HM = r'$?~\unit{h}~?~\unit{min}$'

# Ordre affiché des étapes à ranger (ranger-attendus.ts, specs à variables fixées).
ORDRE_M8 = ['3', '0', '1', '2']


# =============================================================================================
# A. Unités de durée · Cours (C1 : 6-159 ; C2 : 6-156)
# =============================================================================================

VERSO_C1 = [
    r'$1~\unit{min} = 60~\unit{s}$ ; $1~\unit{h} = 60~\unit{min}$ ; $1~\text{jour} = 24~\unit{h}$ ;'
    r' $1~\text{semaine} = 7~\text{jours}$.',
    r'Une année compte $365$ jours ; une année **bissextile**, qui revient tous les $4$ ans, en compte'
    r' $366$.',
    r'$1~\text{siècle} = 100~\text{ans}$ ; $1~\text{millénaire} = 1\,000~\text{ans}$.',
    r'Un quart d\'heure, c\'est $15~\unit{min}$ ; une demi-heure, $30~\unit{min}$ ; trois quarts'
    r' d\'heure, $45~\unit{min}$.',
    r'Les heures, les minutes et les secondes se comptent **par $60$**, jamais par $100$.']
ajouter('A-C1-cours-carte-unites-de-duree', modele(
    'Cours : les unités de durée', '6-159', N_CONV,
    [carte_v('Combien de secondes dans une minute ? De minutes dans une heure ? D\'heures dans un'
             ' jour ? De jours dans une année ? D\'années dans un siècle ?', VERSO_C1,
             'Pense à une horloge, puis à un calendrier.')],
    [], 'Carte de cours : min, h, jour, semaine, année (bissextile), siècle, millénaire ; quart, demie'
    ' et trois quarts d\'heure ; on compte par 60', cours=True, carte=True))

ajouter('A-C2-vrai-faux-unites-de-duree', modele(
    'Vrai ou faux : les unités de durée', '6-156', N_CONV,
    [vrai_faux('Une année compte toujours $365$ jours.', False,
               [r'Une année **bissextile** compte $366$ jours : elle revient tous les $4$ ans.',
                r'Les autres années comptent $365$ jours.'],
               'Pense au 29 février.'),
     vrai_faux('Un siècle dure $100$ ans.', True,
               [r'$1~\text{siècle} = 100~\text{ans}$, et $1~\text{millénaire} = 1\,000~\text{ans}$.'],
               'Le XXIe siècle a commencé en 2001.'),
     vrai_faux('Une heure dure $100$ minutes.', False,
               [r'Une heure dure $60$ minutes.',
                r'Les durées se comptent par $60$, pas par $100$ comme les nombres décimaux.'],
               'Regarde le cadran d\'une horloge : combien de graduations pour un tour ?'),
     vrai_faux('Trois quarts d\'heure, c\'est $45$ minutes.', True,
               [r'Un quart d\'heure, c\'est $60 \div 4 = 15~\unit{min}$.',
                r'Trois quarts d\'heure : $3 \times 15 = 45~\unit{min}$.'],
               'Partage une heure en quatre.')],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, False) + specs_vf(3, True),
    'Vrai ou faux : année bissextile, siècle, une heure ≠ 100 min, trois quarts d\'heure', cours=True))


# =============================================================================================
# B. Heures, minutes et secondes · Méthodes (6-159)
# =============================================================================================

ajouter('B-M1-methode-changer-d-unite-de-duree', modele(
    'Méthode : changer d\'unité de durée', '6-159', N_CONV,
    [choix('Pour convertir ${{a}}~\\unit{h}$ en minutes, quel calcul fait-on ?',
           '${{a}} \\times 60$', ['${{a}} \\times 100$', '${{a}} \\div 60$', '${{a}} \\times 10$'],
           [r'Une heure, c\'est $60~\unit{min}$ : ${{a}}~\unit{h}$, c\'est ${{a}}$ fois'
            r' $60~\unit{min}$.',
            r'On passe à une unité plus petite : le nombre devient plus grand, on **multiplie**'
            r' par $60$, pas par $100$.'],
           'Combien de minutes dans une heure ?', [('a', '2..9')]),
     choix('Pour convertir ${{a}}~\\unit{min}$ en secondes, quel calcul fait-on ?',
           '${{a}} \\times 60$', ['${{a}} \\times 100$', '${{a}} \\div 60$', '${{a}} + 60$'],
           [r'Une minute, c\'est $60~\unit{s}$ : ${{a}}~\unit{min}$, c\'est ${{a}}$ fois'
            r' $60~\unit{s}$.',
            r'On passe à une unité plus petite : on **multiplie** par $60$.'],
           'Combien de secondes dans une minute ?', [('a', '2..9')]),
     choix('Pour convertir ${{eval:60*k}}~\\unit{min}$ en heures, quel calcul fait-on ?',
           '${{eval:60*k}} \\div 60$',
           ['${{eval:60*k}} \\div 100$', '${{eval:60*k}} \\times 60$', '${{eval:60*k}} - 60$'],
           [r'Chaque heure contient $60~\unit{min}$ : on cherche combien de fois $60$ dans'
            r' ${{eval:60*k}}$.',
            r'On passe à une unité plus grande : le nombre devient plus petit, on **divise**'
            r' par $60$.'],
           'Combien de minutes faut-il pour faire une heure ?', [('k', '2..6')])],
    specs_choix(0, '× 60', ['× 100', '÷ 60', '× 10'], {'a': 5})
    + specs_choix(1, '× 60', ['× 100', '÷ 60', '+ 60'], {'a': 5})
    + specs_choix(2, '÷ 60', ['÷ 100', '× 60', '− 60'], {'k': 3}),
    'Choix du calcul : h → min (× 60), min → s (× 60), min → h (÷ 60) ; pièges : 100, sens'
    ' inverse', delay=30))

ajouter('B-M2-methode-minutes-en-heures-et-minutes', modele(
    'Méthode : convertir des minutes en heures et minutes', '6-159', N_CONV,
    [choix('Pour écrire ${{n}}~\\unit{min}$ en heures et minutes, que fait-on ?',
           'On cherche combien de fois $60$ dans ${{n}}$ : le quotient donne les heures, le reste'
           ' les minutes.',
           ['On divise ${{n}}$ par $100$ : les centaines donnent les heures, le reste les minutes.',
            'On calcule ${{n}} \\div 60$ et on lit les chiffres après la virgule comme des minutes.',
            'On retire $60$ une fois : $1~\\unit{h}$ et ${{eval:n-60}}~\\unit{min}$.'],
           [r'Une heure, c\'est $60~\unit{min}$ : on fait la division euclidienne de ${{n}}$ par'
            r' $60$.',
            r'${{n}} = ' + P('{{q}}') + r' \times 60 + {{r}}$, donc ${{n}}~\unit{min} = {{q}}~\unit{h}'
            r'~{{r}}~\unit{min}$.',
            r'Retirer $60$ une seule fois laisse plus de $60~\unit{min}$ : il reste des heures'
            r' entières dedans.'],
           'Combien d\'heures entières tiennent dans ces minutes ?',
           [('q', '2..4'), ('r', '5..55'), ('n', 'eval:60*q+r')])],
    specs_choix(0, 'division euclidienne par 60', ['÷ 100', 'chiffres après la virgule',
                                                   '60 retiré une fois'], {'q': 2, 'r': 25}),
    'Choix de la démarche : n min → h et min par la division euclidienne par 60 (pièges : ÷ 100,'
    ' chiffres après la virgule, 60 retiré une seule fois)', delay=45))


# =============================================================================================
# C. Heures décimales · Cours et Méthodes (6-159)
# =============================================================================================

VERSO_C3 = [
    r'$0{,}5~\unit{h} = 30~\unit{min}$ ; $0{,}25~\unit{h} = 15~\unit{min}$ ;'
    r' $0{,}75~\unit{h} = 45~\unit{min}$ ; $0{,}1~\unit{h} = 6~\unit{min}$.',
    r'$1{,}5~\unit{h} = 1~\unit{h}~30~\unit{min}$, **pas** $1~\unit{h}~50~\unit{min}$ : les'
    r' chiffres après la virgule ne sont pas des minutes.',
    r'Heures décimales → minutes : on multiplie la partie décimale par $60$'
    r' ($0{,}4~\unit{h} = 0{,}4 \times 60~\unit{min} = 24~\unit{min}$).',
    r'Minutes → heures décimales : on divise par $60$'
    r' ($1~\unit{h}~45~\unit{min} = 1 + 45 \div 60 = 1{,}75~\unit{h}$).']
ajouter('C-C3-cours-carte-durees-et-nombres-decimaux', modele(
    'Cours : durées et nombres décimaux', '6-159', N_CONV,
    [carte_v('Combien de minutes dans $0{,}5~\\unit{h}$ ? Dans $1{,}5~\\unit{h}$ ? Comment écrire'
             ' $1~\\unit{h}~45~\\unit{min}$ en heures, avec un nombre décimal ?', VERSO_C3,
             'Une heure, c\'est $60~\\unit{min}$ : $0{,}5~\\unit{h}$, c\'est la moitié d\'une heure.')],
    [], 'Carte de cours : 0,5 h, 0,25 h, 0,75 h, 0,1 h ; 1,5 h ≠ 1 h 50 min ; conversions dans les'
    ' deux sens', cours=True, carte=True))

ajouter('C-C4-vrai-faux-durees-et-nombres-decimaux', modele(
    'Vrai ou faux : durées et nombres décimaux', '6-159', N_CONV,
    [vrai_faux('$1{,}5~\\unit{h} = 1~\\unit{h}~50~\\unit{min}$', False,
               [r'$0{,}5~\unit{h}$, c\'est une demi-heure : $30~\unit{min}$.',
                r'$1{,}5~\unit{h} = 1~\unit{h}~30~\unit{min}$ : les chiffres après la virgule ne sont'
                r' pas des minutes.'],
               'Que vaut $0{,}5~\\unit{h}$ en minutes ?'),
     vrai_faux('$0{,}5~\\unit{h} = 30~\\unit{min}$', True,
               [r'$0{,}5~\unit{h}$, c\'est la moitié d\'une heure : $60 \div 2 = 30~\unit{min}$.'],
               'Que vaut la moitié d\'une heure ?'),
     vrai_faux('$2~\\unit{h}~30~\\unit{min} = 2{,}30~\\unit{h}$', False,
               [r'$30~\unit{min}$, c\'est une demi-heure : $0{,}5~\unit{h}$.',
                r'$2~\unit{h}~30~\unit{min} = 2{,}5~\unit{h}$, pas $2{,}30~\unit{h}$.'],
               'Quelle fraction d\'heure font $30~\\unit{min}$ ?'),
     vrai_faux('$0{,}1~\\unit{h} = 6~\\unit{min}$', True,
               [r'$0{,}1~\unit{h}$, c\'est un dixième d\'heure : $60 \div 10 = 6~\unit{min}$.'],
               'Partage une heure en dix.')],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, False) + specs_vf(3, True),
    'Vrai ou faux : 1,5 h ≠ 1 h 50 min, 0,5 h = 30 min, 2 h 30 min ≠ 2,30 h, 0,1 h = 6 min',
    cours=True))

ajouter('C-M3-methode-heures-decimales-en-heures-et-minutes', modele(
    'Méthode : convertir des heures décimales en heures et minutes', '6-159', N_CONV,
    [choix('Pour écrire ${{a}}{,}{{d}}~\\unit{h}$ en heures et minutes, que fait-on ?',
           'On garde ${{a}}~\\unit{h}$, puis on calcule $0{,}{{d}} \\times 60$ pour les minutes.',
           ['On écrit ${{a}}~\\unit{h}~{{d}}~\\unit{min}$.',
            'On écrit ${{a}}~\\unit{h}~{{d}}0~\\unit{min}$.',
            'On garde ${{a}}~\\unit{h}$, puis on calcule $0{,}{{d}} \\times 100$ pour les minutes.'],
           [r'Les chiffres après la virgule ne sont pas des minutes : $0{,}{{d}}~\unit{h}$, c\'est'
            r' $0{,}{{d}}$ fois une heure, donc $0{,}{{d}} \times 60~\unit{min}$.',
            r'${{a}}{,}{{d}}~\unit{h} = {{a}}~\unit{h}~' + P('{{eval:6*d}}') + r'~\unit{min}$.'],
           'Une heure, c\'est $60~\\unit{min}$ : que vaut $0{,}{{d}}$ heure ?',
           [('a', '1..5'), ('d', '1..9')])],
    specs_choix(0, 'partie décimale × 60', ['chiffre recopié', 'chiffre × 10', 'partie décimale × 100'],
                {'a': 2, 'd': 4}),
    'Choix de la démarche : a,d h → a h et 0,d × 60 min (pièges : chiffres recopiés, × 100)',
    delay=45))

ajouter('C-M4-methode-ecrire-en-heures-decimales', modele(
    'Méthode : écrire une durée en heures décimales', '6-159', N_CONV,
    [choix('Pour écrire ${{a}}~\\unit{h}~{{m}}~\\unit{min}$ en heures, avec un nombre décimal, quel'
           ' calcul fait-on ?',
           '${{a}} + {{m}} \\div 60$',
           ['On écrit ${{a}}{,}{{m}}$', '${{a}} + {{m}} \\div 100$', '${{a}} + 60 \\div {{m}}$'],
           [r'${{m}}~\unit{min}$, c\'est ${{m}}$ soixantièmes d\'heure : ${{m}} \div 60$.',
            r'${{a}}~\unit{h}~{{m}}~\unit{min} = {{a}} + {{m}} \div 60 = ' + P('{{eval:a+m/60;d}}')
            + r'~\unit{h}$.'],
           'Quelle part d\'une heure font ${{m}}~\\unit{min}$ ?',
           [('a', '1..4'), ('m', '6|12|15|18|24|36|42|45|48|54')])],
    specs_choix(0, 'a + m ÷ 60', ['a,m', 'a + m ÷ 100', 'a + 60 ÷ m'], {'a': 1, 'm': 45}),
    'Choix du calcul : a h m min → a + m ÷ 60 (pièges : a,m ; ÷ 100 ; 60 ÷ m)', delay=45))


# =============================================================================================
# D. Ajouter et soustraire des durées · Cours, Méthodes, Application (6-206)
# =============================================================================================

VERSO_C5 = [
    r'On ajoute les heures aux heures, les minutes aux minutes.',
    r'$60~\unit{min}$ ou plus : on les échange contre $1~\unit{h}$ de plus.'
    r' $$\begin{align} 1~\unit{h}~40~\unit{min} + 2~\unit{h}~35~\unit{min} &= 3~\unit{h}~75~\unit{min}'
    r' \\ &= 4~\unit{h}~15~\unit{min} \end{align}$$',
    r'Pour soustraire, si les minutes ne suffisent pas, on échange $1~\unit{h}$ contre $60~\unit{min}$.'
    r' $$\begin{align} 5~\unit{h}~10~\unit{min} - 2~\unit{h}~40~\unit{min} &= 4~\unit{h}~70~\unit{min}'
    r' - 2~\unit{h}~40~\unit{min} \\ &= 2~\unit{h}~30~\unit{min} \end{align}$$',
    r'Une heure vaut $60~\unit{min}$, jamais $100$.']
ajouter('D-C5-cours-carte-ajouter-soustraire-durees', modele(
    'Cours : ajouter et soustraire des durées', '6-206', N_CALC,
    [carte_v('Comment calcule-t-on $1~\\unit{h}~40~\\unit{min} + 2~\\unit{h}~35~\\unit{min}$ ? Et'
             ' $5~\\unit{h}~10~\\unit{min} - 2~\\unit{h}~40~\\unit{min}$ ?', VERSO_C5,
             'Les heures avec les heures, les minutes avec les minutes ; et une heure, combien de'
             ' minutes ?')],
    [], 'Carte de cours : additionner, retenue de 60 min, soustraire en échangeant 1 h contre 60 min',
    cours=True, carte=True))

ajouter('D-C6-vrai-faux-calculer-avec-des-durees', modele(
    'Vrai ou faux : calculer avec des durées', '6-206', N_CALC,
    [vrai_faux('$' + dur('a', 'b') + ' + {{c}}~\\unit{min} = {{a}}~\\unit{h}~{{eval:b+c}}~\\unit{min}$,'
               ' et le calcul est fini.', False,
               [r'${{eval:b+c}}~\unit{min}$, c\'est plus d\'une heure : on échange $60~\unit{min}$'
                r' contre $1~\unit{h}$.',
                r'$' + dur('a', 'b') + r' + {{c}}~\unit{min} = ' + P(r'{{eval:a+1}}~\unit{h}~'
                r'{{eval:b+c-60}}~\unit{min}') + '$.'],
               'Peut-on garder plus de $60~\\unit{min}$ dans un résultat ?',
               [('a', '1..5'), ('b', '40..55'), ('c', '15..35')], ['b+c>60']),
     vrai_faux('$1~\\unit{h}~45~\\unit{min} + 1~\\unit{h}~45~\\unit{min} = 3~\\unit{h}~30~\\unit{min}$',
               True,
               [r'$1 + 1 = 2~\unit{h}$ et $45 + 45 = 90~\unit{min}$, soit $1~\unit{h}~30~\unit{min}$.',
                r'En tout : $2~\unit{h} + 1~\unit{h}~30~\unit{min} = 3~\unit{h}~30~\unit{min}$.'],
               'Ajoute les minutes : en as-tu plus de $60$ ?'),
     vrai_faux('$3~\\unit{h} - 1~\\unit{h}~20~\\unit{min} = 1~\\unit{h}~40~\\unit{min}$', True,
               [r'On échange $1~\unit{h}$ contre $60~\unit{min}$ :'
                r' $3~\unit{h} = 2~\unit{h}~60~\unit{min}$.',
                r'$2~\unit{h}~60~\unit{min} - 1~\unit{h}~20~\unit{min} = 1~\unit{h}~40~\unit{min}$.'],
               'Écris $3~\\unit{h}$ avec des minutes pour pouvoir retirer $20~\\unit{min}$.'),
     vrai_faux('$' + dur('a', 'b') + ' - ' + dur('c', 'd') + ' = {{eval:a-c-1}}~\\unit{h}~'
               '{{eval:b+100-d}}~\\unit{min}$', False,
               [r'En échangeant $1~\unit{h}$, on obtient $60~\unit{min}$, pas $100$ :'
                r' $' + dur('a', 'b') + r' = {{eval:a-1}}~\unit{h}~{{eval:b+60}}~\unit{min}$.',
                r'$' + dur('a', 'b') + ' - ' + dur('c', 'd') + ' = '
                + P(r'{{eval:a-c-1}}~\unit{h}~{{eval:b+60-d}}~\unit{min}') + '$.'],
               'Une heure échangée donne combien de minutes ?',
               [('a', '4..6'), ('b', '5..25'), ('c', '1..2'), ('d', '30..55')])],
    specs_vf(0, False, {'a': 2, 'b': 50, 'c': 20}) + specs_vf(1, True) + specs_vf(2, True)
    + specs_vf(3, False, {'a': 4, 'b': 10, 'c': 1, 'd': 30}),
    'Vrai ou faux : plus de 60 min laissées (tirées), 1 h 45 + 1 h 45, 3 h − 1 h 20, échange de'
    ' 100 min (tiré)', cours=True))

ajouter('D-M5-methode-plus-de-60-minutes', modele(
    'Méthode : plus de 60 minutes dans un résultat', '6-206', N_CALC,
    [choix('En ajoutant deux durées, on trouve ${{a}}~\\unit{h}~{{m}}~\\unit{min}$. Que fait-on ?',
           'On retire $60~\\unit{min}$ et on ajoute $1~\\unit{h}$.',
           ['Rien : le calcul est fini.',
            'On retire $100~\\unit{min}$ et on ajoute $1~\\unit{h}$.',
            'On retire $60~\\unit{min}$, sans changer les heures.'],
           [r'${{m}}~\unit{min}$, c\'est plus d\'une heure : $60~\unit{min}$ font $1~\unit{h}$.',
            r'${{a}}~\unit{h}~{{m}}~\unit{min} = ' + P(r'{{eval:a+1}}~\unit{h}~{{eval:m-60}}~\unit{min}')
            + '$.'],
           'Combien de minutes font une heure ?', [('a', '1..5'), ('m', '61..95')])],
    specs_choix(0, 'retirer 60 min, ajouter 1 h', ['rien', 'retirer 100 min',
                                                    'retirer 60 min sans ajouter d\'heure'],
                {'a': 2, 'm': 75}),
    'Choix de la démarche : a h m min (m > 60) → retirer 60 min, ajouter 1 h (pièges : rien, 100,'
    ' l\'heure oubliée)', delay=30))

ajouter('D-M6-methode-soustraire-echanger-une-heure', modele(
    'Méthode : soustraire quand les minutes ne suffisent pas', '6-206', N_CALC,
    [choix('Pour calculer $' + dur('a', 'b') + ' - ' + dur('c', 'd') + '$, on ne peut pas retirer'
           ' ${{d}}~\\unit{min}$ de ${{b}}~\\unit{min}$. Que fait-on ?',
           'On échange $1~\\unit{h}$ contre $60~\\unit{min}$ :'
           ' ${{eval:a-1}}~\\unit{h}~{{eval:b+60}}~\\unit{min} - ' + dur('c', 'd') + '$.',
           ['On calcule ${{d}} - {{b}}$ pour les minutes.',
            'On échange $1~\\unit{h}$ contre $100~\\unit{min}$ :'
            ' ${{eval:a-1}}~\\unit{h}~{{eval:b+100}}~\\unit{min} - ' + dur('c', 'd') + '$.',
            'On écrit des minutes négatives : ${{eval:b-d}}~\\unit{min}$.'],
           [r'Comme en soustraction posée, on **échange** : une heure de ${{a}}~\unit{h}$ devient'
            r' $60~\unit{min}$.',
            r'$' + dur('a', 'b') + r' = {{eval:a-1}}~\unit{h}~' + P(r'{{eval:b+60}}') + r'~\unit{min}$ ;'
            r' on peut alors retirer ${{d}}~\unit{min}$.'],
           'Que vaut une heure en minutes ?',
           [('a', '4..7'), ('b', '5..25'), ('c', '1..3'), ('d', '30..55')])],
    specs_choix(0, 'échanger 1 h contre 60 min', ['d − b', '100 min', 'minutes négatives'],
                {'a': 5, 'b': 10, 'c': 2, 'd': 40}),
    'Choix de la démarche : échanger 1 h contre 60 min (pièges : d − b, 100 min, minutes'
    ' négatives)', delay=45))

# A1 — soustraire deux durées : une heure toujours à échanger.
A_H = 'Tu as échangé $1$ h contre $60$ min : retire-la aussi des heures.'
A_ENVERS = ('Tu as soustrait les minutes à l\'envers. Les minutes ne suffisent pas : échange'
            ' d\'abord $1$ h contre $60$ min.')
A_100 = 'Une heure fait $60$ min, pas $100$ : en l\'échangeant, ajoute $60$ min.'
A_RECOPIE = ('Tu as recopié les minutes. Échange $1$ h contre $60$ min, puis retire les minutes de'
             ' ces $60$ min.')
ajouter('D-A1-soustraire-deux-durees', modele(
    'Soustraire deux durées', '6-206', N_CALC,
    [saisies('$$' + dur('a', 'b') + ' - {{c}}~\\unit{min} = ?~\\unit{h}~?~\\unit{min}$$',
             [('{{eval:a-1}}', [E('{{a}}', A_H, 'heure échangée non retirée')]),
              ('{{eval:b+60-c}}', [E('{{eval:c-b}}', A_ENVERS, 'minutes à l\'envers'),
                                   E('{{eval:b+100-c}}', A_100, 'échange de 100')])],
             [r'On ne peut pas retirer ${{c}}~\unit{min}$ de ${{b}}~\unit{min}$ : on échange'
              r' $1~\unit{h}$ contre $60~\unit{min}$.',
              r'$$\begin{align} ' + dur('a', 'b') + r' - {{c}}~\unit{min} &= {{eval:a-1}}~\unit{h}~'
              r'{{eval:b+60}}~\unit{min} - {{c}}~\unit{min} \\ &= {{eval:a-1}}~\unit{h}~'
              r'{{eval:b+60-c}}~\unit{min} \end{align}$$'],
             'Les minutes suffisent-elles ? Sinon, échange une heure.',
             [('a', '2..6'), ('b', '5..35'), ('c', '40..59')], ['c!=b+30', 'c!=b+50']),
     saisies('$$' + dur('a', 'b') + ' - ' + dur('c', 'd') + ' = ?~\\unit{h}~?~\\unit{min}$$',
             [('{{eval:a-c-1}}', [E('{{eval:a-c}}', A_H, 'heure échangée non retirée')]),
              ('{{eval:b+60-d}}', [E('{{eval:d-b}}', A_ENVERS, 'minutes à l\'envers'),
                                   E('{{eval:b+100-d}}', A_100, 'échange de 100')])],
             [r'On ne peut pas retirer ${{d}}~\unit{min}$ de ${{b}}~\unit{min}$ : on échange'
              r' $1~\unit{h}$ contre $60~\unit{min}$.',
              r'$$\begin{align} ' + dur('a', 'b') + ' - ' + dur('c', 'd') + r' &= {{eval:a-1}}~'
              r'\unit{h}~{{eval:b+60}}~\unit{min} - ' + dur('c', 'd') + r' \\ &= {{eval:a-c-1}}~'
              r'\unit{h}~{{eval:b+60-d}}~\unit{min} \end{align}$$'],
             'Les minutes suffisent-elles ? Sinon, échange une heure.',
             [('a', '3..7'), ('c', '1..3'), ('b', '5..35'), ('d', '40..59')],
             ['a-c>=2', 'd!=b+30', 'd!=b+50']),
     saisies('$${{a}}~\\unit{h} - ' + dur('c', 'd') + ' = ?~\\unit{h}~?~\\unit{min}$$',
             [('{{eval:a-c-1}}', [E('{{eval:a-c}}', A_H, 'heure échangée non retirée')]),
              ('{{eval:60-d}}', [E('{{d}}', A_RECOPIE, 'minutes recopiées'),
                                 E('{{eval:100-d}}', A_100, 'échange de 100')])],
             [r'Il n\'y a pas de minutes dans ${{a}}~\unit{h}$ : on échange $1~\unit{h}$ contre'
              r' $60~\unit{min}$.',
              r'$$\begin{align} {{a}}~\unit{h} - ' + dur('c', 'd') + r' &= {{eval:a-1}}~\unit{h}~'
              r'60~\unit{min} - ' + dur('c', 'd') + r' \\ &= {{eval:a-c-1}}~\unit{h}~{{eval:60-d}}~'
              r'\unit{min} \end{align}$$'],
             'Écris d\'abord ${{a}}~\\unit{h}$ avec des minutes.',
             [('a', '3..8'), ('c', '1..3'), ('d', '5..55')], ['a-c>=2', 'd!=30', 'd!=50'])],
    specs_cases(0, {'a': 3, 'b': 15, 'c': 40}, [2, 35], [[(3, A_H)], [(25, A_ENVERS), (75, A_100)]])
    + specs_cases(1, {'a': 5, 'c': 2, 'b': 10, 'd': 45}, [2, 25],
                  [[(3, A_H)], [(35, A_ENVERS), (65, A_100)]])
    + specs_cases(2, {'a': 4, 'c': 1, 'd': 20}, [2, 40], [[(3, A_H)], [(20, A_RECOPIE), (80, A_100)]]),
    'Soustraire deux durées en échangeant une heure : h min − min, h min − h min, h − h min'
    ' (erreurs prévues : heure non retirée, minutes à l\'envers ou recopiées, échange de 100)',
    delay=60, consigne='Calcule.'))


# =============================================================================================
# E. Horaires et durées · Cours et Méthodes (6-157)
# =============================================================================================

VERSO_C7 = [
    r'Un **horaire** dit *quand* : le train part à $9~\unit{h}~40$. Une **durée** dit *combien de'
    r' temps* : le trajet dure $1~\unit{h}~35~\unit{min}$.',
    r'$$\begin{align} \text{fin} &= \text{début} + \text{durée} \\ \text{durée} &= \text{fin} -'
    r' \text{début} \\ \text{début} &= \text{fin} - \text{durée} \end{align}$$',
    r'Pour une durée, on peut compter **par bonds** jusqu\'à l\'heure pile : de $9~\unit{h}~40$ à'
    r' $10~\unit{h}$, $20~\unit{min}$ ; de $10~\unit{h}$ à $11~\unit{h}$, $1~\unit{h}$ ; de'
    r' $11~\unit{h}$ à $11~\unit{h}~15$, $15~\unit{min}$ : en tout $1~\unit{h}~35~\unit{min}$.',
    r'Après minuit, on repart de $0~\unit{h}$ : de $23~\unit{h}$ à $1~\unit{h}$, il s\'écoule'
    r' $2~\unit{h}$.']
ajouter('E-C7-cours-carte-horaire-et-duree', modele(
    'Cours : horaire et durée', '6-157', N_CALC,
    [carte_v('Quelle différence entre un horaire et une durée ? Un train part à $9~\\unit{h}~40$ et'
             ' arrive à $11~\\unit{h}~15$ : comment trouver la durée du trajet ?', VERSO_C7,
             'Un horaire se lit sur une horloge ; une durée se mesure avec un chronomètre.')],
    [], 'Carte de cours : horaire et durée ; fin = début + durée, durée = fin − début, début = fin −'
    ' durée ; compter par bonds ; après minuit', cours=True, carte=True))

ajouter('E-C8-vrai-faux-horaires-et-durees', modele(
    'Vrai ou faux : horaires et durées', '6-157', N_CALC,
    [vrai_faux('De $9~\\unit{h}~40$ à $11~\\unit{h}~15$, il s\'écoule $1~\\unit{h}~35~\\unit{min}$.',
               True,
               [r'Par bonds : de $9~\unit{h}~40$ à $10~\unit{h}$, $20~\unit{min}$ ; de $10~\unit{h}$ à'
                r' $11~\unit{h}$, $1~\unit{h}$ ; de $11~\unit{h}$ à $11~\unit{h}~15$, $15~\unit{min}$.',
                r'En tout : $1~\unit{h}~35~\unit{min}$.'],
               'Compte d\'abord jusqu\'à l\'heure pile.'),
     vrai_faux('Dans la phrase « le train part à $14~\\unit{h}~30$ », $14~\\unit{h}~30$ est une'
               ' durée.', False,
               [r'$14~\unit{h}~30$ dit **quand** le train part : c\'est un **horaire**.',
                r'Une durée dit combien de temps dure quelque chose, comme le trajet.'],
               'Ce nombre dit-il « quand » ou « combien de temps » ?'),
     vrai_faux('De $23~\\unit{h}$ à $1~\\unit{h}$ du matin, il s\'écoule $22$ heures.', False,
               [r'De $23~\unit{h}$ à minuit, $1~\unit{h}$ ; de minuit à $1~\unit{h}$, $1~\unit{h}$.',
                r'Il s\'écoule $2~\unit{h}$. $23 - 1 = 22$ compte à l\'envers, de $1~\unit{h}$ à'
                r' $23~\unit{h}$.'],
               'Passe par minuit.'),
     vrai_faux('Un film de $1~\\unit{h}~50~\\unit{min}$ commence à $20~\\unit{h}~30$ : il se termine'
               ' à $22~\\unit{h}~20$.', True,
               [r'$20~\unit{h}~30 + 1~\unit{h} = 21~\unit{h}~30$, puis $21~\unit{h}~30 + 50~\unit{min}'
                r' = 22~\unit{h}~20$ ($30 + 50 = 80~\unit{min}$, soit $1~\unit{h}~20~\unit{min}$).'],
               'Ajoute d\'abord l\'heure, puis les minutes.')],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, False) + specs_vf(3, True),
    'Vrai ou faux : durée par bonds, horaire ou durée, passage de minuit, horaire de fin',
    cours=True))

ajouter('E-M7-methode-horaire-ou-duree-que-calculer', modele(
    'Méthode : horaire ou durée, que calculer ?', '6-157', N_CALC,
    [choix('Un train part à $' + hor('h', 'm') + '$. Le trajet dure $' + dur('a', 'b') + '$. Pour'
           ' trouver l\'heure d\'arrivée, que calcule-t-on ?',
           'L\'heure de départ plus la durée',
           ['L\'heure de départ moins la durée', 'La durée moins l\'heure de départ'],
           [r'On connaît le **début** et la **durée** : $\text{fin} = \text{début} + \text{durée}$.'],
           'Le train arrive-t-il avant ou après son départ ?',
           [('h', '7..16'), ('m', '5..55'), ('a', '1..3'), ('b', '10..50')]),
     choix('Un film commence à $' + hor('h', 'm') + '$ et se termine à $' + hor('g', 'n') + '$. Pour'
           ' trouver sa durée, que calcule-t-on ?',
           'L\'heure de fin moins l\'heure de début',
           ['L\'heure de début moins l\'heure de fin', 'L\'heure de début plus l\'heure de fin'],
           [r'On connaît le **début** et la **fin** : $\text{durée} = \text{fin} - \text{début}$.',
            r'Ajouter deux horaires n\'a pas de sens : $' + hor('h', 'm') + '$ plus $' + hor('g', 'n')
            + r'$ ne donne pas une durée.'],
           'Que se passe-t-il entre le début et la fin ?',
           [('h', '14..18'), ('m', '5..55'), ('d', '2..3'), ('g', 'eval:h+d'), ('n', '0..55')]),
     choix('Un match dure $' + dur('a', 'b') + '$ et se termine à $' + hor('g', 'n') + '$. Pour'
           ' trouver l\'heure du coup d\'envoi, que calcule-t-on ?',
           'L\'heure de fin moins la durée',
           ['L\'heure de fin plus la durée', 'La durée moins l\'heure de fin'],
           [r'On connaît la **fin** et la **durée** : $\text{début} = \text{fin} - \text{durée}$.',
            r'Le coup d\'envoi a lieu **avant** la fin : on recule dans le temps.'],
           'Le match commence-t-il avant ou après $' + hor('g', 'n') + '$ ?',
           [('a', '1..2'), ('b', '10..50'), ('g', '16..21'), ('n', '0..55')])],
    specs_choix(0, 'départ + durée', ['départ − durée', 'durée − départ'],
                {'h': 9, 'm': 40, 'a': 1, 'b': 35})
    + specs_choix(1, 'fin − début', ['début − fin', 'début + fin'],
                  {'h': 15, 'm': 20, 'd': 2, 'n': 5})
    + specs_choix(2, 'fin − durée', ['fin + durée', 'durée − fin'], {'a': 1, 'b': 45, 'g': 17, 'n': 30}),
    'Choix du calcul : début + durée, fin − début, fin − durée (pièges : les autres calculs)',
    delay=30))

ajouter('E-M8-methode-duree-par-bonds', modele(
    'Méthode : calculer une durée par bonds', '6-157', N_CALC,
    [ranger('On veut calculer la durée de $' + hor('h', 'p') + '$ à $' + hor('g', 'q') + '$ en'
            ' comptant par bonds. Range les étapes dans l\'ordre.',
            ['De $' + hor('h', 'p') + '$ à ${{eval:h+1}}~\\unit{h}$ : ${{eval:60-p}}~\\unit{min}$',
             'De ${{eval:h+1}}~\\unit{h}$ à ${{g}}~\\unit{h}$ : ${{eval:k-1}}~\\unit{h}$',
             'De ${{g}}~\\unit{h}$ à $' + hor('g', 'q') + '$ : ${{q}}~\\unit{min}$',
             'On ajoute les bonds : ${{eval:k-1}}~\\unit{h}~{{eval:60-p+q}}~\\unit{min}$'],
            [r'On compte d\'abord jusqu\'à l\'**heure pile** qui suit le début, puis d\'heure en'
             r' heure, puis les minutes de la fin.',
             r'$' + P('{{eval:60-p}}') + r'~\unit{min} + {{eval:k-1}}~\unit{h} + ' + P('{{q}}')
             + r'~\unit{min} = {{eval:k-1}}~\unit{h}~{{eval:60-p+q}}~\unit{min}$.'],
            'Commence par aller jusqu\'à l\'heure pile.',
            [('h', '8..16'), ('k', '2..3'), ('g', 'eval:h+k'), ('p', '20..55'), ('q', '5..50')],
            ['q<p'])],
    specs_ranger(0, ORDRE_M8, {'h': 9, 'k': 2, 'p': 40, 'q': 15}),
    'Étapes à ranger : jusqu\'à l\'heure pile, d\'heure en heure, les minutes de la fin, ajouter'
    ' (horaires tirés)', delay=45))


# =============================================================================================
# F. Problèmes d'horaires et de durées (6-158) : 2 cases (h, min)
# =============================================================================================

# P1 — correspondance : départ h h m ; trajet a h b min ; attente w ; second trajet c min.
# m + b + c < 60 < T = m + b + w + c : une retenue, que l'attente oubliée fait disparaître.
T_RETENUE = 'Plus de $60$ min : n\'oublie pas l\'heure de retenue.'
T_NON_CONV = 'Plus de $60$ min : $60$ min font $1$ h, garde le reste en minutes.'
T_ATTENTE = 'Tu as oublié l\'attente de la correspondance : elle compte dans le voyage.'
ajouter('F-P1-probleme-train-et-correspondance', modele(
    'Problème : le train et sa correspondance', '6-158', N_CALC,
    [saisies('Léo prend un train à $' + hor('h', 'm') + '$. Le trajet dure $' + dur('a', 'b') + '$.'
             ' Il attend sa correspondance ${{w}}~\\unit{min}$, puis le second train roule'
             ' ${{c}}~\\unit{min}$.\n\nLéo arrive à $?~\\unit{h}~?~\\unit{min}$.',
             [('{{eval:h+a+1}}', [E('{{eval:h+a}}', T_RETENUE, 'retenue oubliée')]),
              ('{{eval:m+b+w+c-60}}', [E('{{eval:m+b+w+c}}', T_NON_CONV, 'minutes non converties'),
                                       E('{{eval:m+b+c}}', T_ATTENTE, 'attente oubliée')])],
             [r'**Les minutes.** ${{m}} + {{b}} + {{w}} + {{c}} = {{eval:m+b+w+c}}~\unit{min}$, soit'
              r' $1~\unit{h}~{{eval:m+b+w+c-60}}~\unit{min}$.',
              r'**Les heures.** ${{h}} + {{a}} + 1 = {{eval:h+a+1}}~\unit{h}$.',
              r'Léo arrive à $' + P(r'{{eval:h+a+1}}~\unit{h}~{{eval:m+b+w+c-60}}') + '$.'],
             'Ajoute toutes les durées du voyage à l\'heure de départ, sans oublier l\'attente.',
             [('h', '7..15'), ('m', '5..30'), ('a', '1..2'), ('b', '10..30'), ('w', '10..25'),
              ('c', '15..40')], ['m+b+c<60', 'm+b+w+c>60'])],
    specs_cases(0, {'h': 8, 'm': 15, 'a': 1, 'b': 20, 'w': 20, 'c': 15}, [10, 10],
                [[(9, T_RETENUE)], [(70, T_NON_CONV), (50, T_ATTENTE)]]),
    'Problème : départ, trajet, attente, second trajet ; heure d\'arrivée (erreurs prévues : retenue'
    ' oubliée, attente oubliée, minutes non converties)', delay=120))

# P2 — la nuit : couché h1 h m1, levé h2 h m2 (m2 < m1) ; durée (23 − h1 + h2) h (60 − m1 + m2) min.
N_ENVERS = ('Tu as calculé l\'heure du coucher moins celle du lever. La nuit va du coucher au lever,'
            ' en passant par minuit.')
N_HEURE = ('Tu as compté une heure de trop : le premier bond, jusqu\'à l\'heure pile, ne fait que'
           ' des minutes.')
N_MIN_ENVERS = ('Tu as soustrait les minutes à l\'envers. Compte jusqu\'à l\'heure pile, puis ajoute'
                ' les minutes du lever.')
N_100 = 'Une heure fait $60$ min, pas $100$.'
N_BOND = 'Tu t\'es arrêté à l\'heure pile : ajoute aussi les minutes du lever.'
ajouter('F-P2-probleme-nuit-de-sommeil', modele(
    'Problème : la nuit de sommeil', '6-158', N_CALC,
    [saisies('Sami se couche à $' + hor('h', 'm') + '$ et se lève le lendemain à $' + hor('g', 'n')
             + '$.\n\nSa nuit dure $?~\\unit{h}~?~\\unit{min}$.',
             [('{{eval:23-h+g}}', [E('{{eval:h-g}}', N_ENVERS, 'coucher − lever'),
                                   E('{{eval:24-h+g}}', N_HEURE, 'une heure de trop')]),
              ('{{eval:60-m+n}}', [E('{{eval:m-n}}', N_MIN_ENVERS, 'minutes à l\'envers'),
                                   E('{{eval:n+100-m}}', N_100, 'échange de 100'),
                                   E('{{eval:60-m}}', N_BOND, 'dernier bond oublié')])],
             [r'De $' + hor('h', 'm') + r'$ à ${{eval:h+1}}~\unit{h}$ : ${{eval:60-m}}~\unit{min}$.',
              r'De ${{eval:h+1}}~\unit{h}$ à minuit : ${{eval:23-h}}~\unit{h}$ ; de minuit à'
              r' ${{g}}~\unit{h}$ : ${{g}}~\unit{h}$ ; de ${{g}}~\unit{h}$ à $' + hor('g', 'n') + r'$ :'
              r' ${{n}}~\unit{min}$.',
              r'En tout : ${{eval:23-h+g}}~\unit{h}$ et ${{eval:60-m}} + {{n}} = {{eval:60-m+n}}~'
              r'\unit{min}$, soit $' + P(r'{{eval:23-h+g}}~\unit{h}~{{eval:60-m+n}}~\unit{min}') + '$.'],
             'Compte par bonds : jusqu\'à l\'heure pile, puis jusqu\'à minuit, puis jusqu\'au lever.',
             [('h', '20..22'), ('u', '3..11'), ('m', 'eval:5*u'), ('g', '6..7'), ('j', '1..10'),
              ('n', 'eval:5*j')],
             ['n<m', 'm-n!=30', 'm-n!=50', '2*m-n!=60'])],
    specs_cases(0, {'h': 21, 'u': 9, 'g': 7, 'j': 2}, [9, 25],
                [[(14, N_ENVERS), (10, N_HEURE)], [(35, N_MIN_ENVERS), (65, N_100), (15, N_BOND)]]),
    'Problème : durée d\'une nuit, du coucher (20 h 15 à 22 h 55) au lever (6 h 05 à 7 h 50) ;'
    ' erreurs prévues : coucher − lever, heure de trop, minutes à l\'envers, 100, dernier bond'
    ' oublié', delay=120))

# P3 — la matinée : début h h m ; n cours de 55 min et une récréation de 15 min.
M_H = 'Plus de $60$ min : convertis-les en heures avant d\'écrire l\'heure de fin.'
M_RECRE = 'Tu as oublié la récréation : elle fait partie de la matinée.'
M_HEURE = 'Un cours dure $55$ min, pas une heure : il manque $5$ min à chaque cours.'
ajouter('F-P3-probleme-matinee-de-cours', modele(
    'Problème : la matinée de cours', '6-158', N_CALC,
    [saisies('Les cours commencent à $' + hor('h', 'm') + '$. La matinée compte ${{n}}$ cours de'
             ' $55~\\unit{min}$ et une récréation de $15~\\unit{min}$.\n\nLa matinée se termine à'
             ' $?~\\unit{h}~?~\\unit{min}$.',
             [('{{eval:floor((60*h+m+55*n+15)/60)}}', [E('{{h}}', M_H, 'minutes non converties')]),
              ('{{eval:mod((60*h+m+55*n+15),60)}}',
               [E('{{eval:m+55*n+15}}', T_NON_CONV, 'minutes non converties'),
                E('{{eval:mod((60*h+m+55*n),60)}}', M_RECRE, 'récréation oubliée'),
                E('{{eval:mod((m+15),60)}}', M_HEURE, 'cours d\'une heure')])],
             [r'Durée de la matinée : ${{n}} \times 55 + 15 = {{eval:55*n+15}}~\unit{min}$, soit'
              r' ${{eval:floor((55*n+15)/60)}}~\unit{h}~{{eval:mod((55*n+15),60)}}~\unit{min}$.',
              r'$' + hor('h', 'm') + r' + {{eval:floor((55*n+15)/60)}}~\unit{h}~'
              r'{{eval:mod((55*n+15),60)}}~\unit{min} = ' + P(r'{{eval:floor((60*h+m+55*n+15)/60)}}~'
              r'\unit{h}~{{eval:mod((60*h+m+55*n+15),60)}}') + '$.'],
             'Calcule d\'abord la durée de toute la matinée, en heures et minutes.',
             [('h', '7..8'), ('j', '0..11'), ('m', 'eval:5*j'), ('n', '3..4')])],
    specs_cases(0, {'h': 8, 'j': 0, 'n': 4}, [11, 55],
                [[(8, M_H)], [(235, T_NON_CONV), (40, M_RECRE), (15, M_HEURE)]]),
    'Problème : n cours de 55 min et une récréation ; heure de fin (erreurs prévues : minutes non'
    ' converties, récréation oubliée, cours d\'une heure)', delay=120))

# P4 — le gâteau : prêt à H h M ; préparation p, cuisson c ; une heure à échanger (0 < p + c − M < 60).
G_ADD = ('Le gâteau est prêt **à la fin** : pour trouver l\'heure du début, retire les durées au lieu'
         ' de les ajouter.')
G_CUISSON = 'Tu n\'as retiré que la cuisson : la préparation vient avant, retire-la aussi.'
G_100 = 'Une heure fait $60$ min, pas $100$ : en échangeant $1$ h, ajoute $60$ min.'
ajouter('F-P4-probleme-gateau-pour-le-gouter', modele(
    'Problème : le gâteau pour le goûter', '6-158', N_CALC,
    [saisies('Le gâteau doit être prêt à $' + hor('g', 'n') + '$. Il faut ${{p}}~\\unit{min}$ de'
             ' préparation, puis ${{c}}~\\unit{min}$ de cuisson.\n\nIl faut commencer la préparation à'
             ' $?~\\unit{h}~?~\\unit{min}$.',
             [('{{eval:g-1}}', [E('{{eval:floor((60*g+n+p+c)/60)}}', G_ADD, 'durées ajoutées')]),
              ('{{eval:60+n-p-c}}', [E('{{eval:mod((n+p+c),60)}}', G_ADD, 'durées ajoutées'),
                                     E('{{eval:mod((n-c+60),60)}}', G_CUISSON, 'cuisson seule'),
                                     E('{{eval:100+n-p-c}}', G_100, 'échange de 100')])],
             [r'On recule dans le temps : $\text{début} = \text{fin} - \text{durée}$.',
              r'Durée : ${{p}} + {{c}} = {{eval:p+c}}~\unit{min}$.',
              r'$' + hor('g', 'n') + r' = {{eval:g-1}}~\unit{h}~{{eval:n+60}}$, et'
              r' ${{eval:n+60}} - {{eval:p+c}} = {{eval:60+n-p-c}}$ : il faut commencer à'
              r' $' + P(r'{{eval:g-1}}~\unit{h}~{{eval:60+n-p-c}}') + '$.'],
             'Le gâteau est prêt à la fin : faut-il avancer ou reculer dans le temps ?',
             [('g', '15..17'), ('u', '0..11'), ('n', 'eval:5*u'), ('k', '3..8'), ('p', 'eval:5*k'),
              ('l', '6..11'), ('c', 'eval:5*l')],
             ['p+c>n', 'p+c-n<60', 'p+c!=60', 'p+c!=90', 'mod((p+2*c),60)!=0',
              'mod((n+p+c),60)!=100+n-p-c', 'mod((n-c+60),60)!=100+n-p-c'])],
    specs_cases(0, {'g': 16, 'u': 0, 'k': 4, 'l': 7}, [15, 5],
                [[(16, G_ADD)], [(55, G_ADD), (25, G_CUISSON), (45, G_100)]]),
    'Problème : heure de début d\'après l\'heure de fin et deux durées (erreurs prévues : durées'
    ' ajoutées, cuisson seule retirée, échange de 100)', delay=120))


# ---------------------------------------------------------------------------------------------
# Vérification des plages, sur tous les tirages : par case, réponse et erreurs distinctes et
# positives (les conditions des modèles sont recopiées ici).
# ---------------------------------------------------------------------------------------------


def controle(nom, cases, n):
    for i, cs in enumerate(cases):
        assert len(set(cs)) == len(cs), (nom, i, cs)
        assert min(cs) >= 0, (nom, 'négatif', i, cs)
    return n + 1


def verifier_plages():
    n = 0
    R = range
    # A1 v1
    for a in R(2, 7):
        for b in R(5, 36):
            for c in R(40, 60):
                if c > b and c != b + 30 and c != b + 50:
                    n = controle('A1v1', [[a - 1, a], [b + 60 - c, c - b, b + 100 - c]], n)
    # A1 v2
    for a in R(3, 8):
        for c in R(1, 4):
            for b in R(5, 36):
                for d in R(40, 60):
                    if a - c >= 2 and d != b + 30 and d != b + 50:
                        n = controle('A1v2', [[a - c - 1, a - c], [b + 60 - d, d - b, b + 100 - d]], n)
    # A1 v3
    for a in R(3, 9):
        for c in R(1, 4):
            for d in R(5, 56):
                if a - c >= 2 and d not in (30, 50):
                    n = controle('A1v3', [[a - c - 1, a - c], [60 - d, d, 100 - d]], n)
    # P1
    for h in R(7, 16):
        for m in R(5, 31):
            for a in R(1, 3):
                for b in R(10, 31):
                    for w in R(10, 26):
                        for c in R(15, 41):
                            t = m + b + w + c
                            if m + b + c < 60 < t:
                                assert t < 120
                                n = controle('P1', [[h + a + 1, h + a], [t - 60, t, m + b + c]], n)
    # P2
    for h in R(20, 23):
        for m in R(15, 60, 5):
            for g in R(6, 8):
                for q in R(5, 55, 5):
                    if q < m and m - q not in (30, 50) and 2 * m - q != 60:
                        n = controle('P2', [[23 - h + g, h - g, 24 - h + g],
                                            [60 - m + q, m - q, q + 100 - m, 60 - m]], n)
    # P3
    for h in R(7, 9):
        for m in R(0, 60, 5):
            for k in R(3, 5):
                t = 60 * h + m + 55 * k + 15
                assert t // 60 <= 12
                n = controle('P3', [[t // 60, h], [t % 60, m + 55 * k + 15, (t - 15) % 60,
                                                    (m + 15) % 60]], n)
    # P4
    for g in R(15, 18):
        for q in R(0, 60, 5):
            for p in R(15, 45, 5):
                for c in R(30, 60, 5):
                    s = q - p - c + 100
                    if not (p + c > q and p + c - q < 60 and p + c not in (60, 90)
                            and (p + 2 * c) % 60 != 0 and (q + p + c) % 60 != s
                            and (q - c + 60) % 60 != s):
                        continue
                    n = controle('P4', [[g - 1, (60 * g + q + p + c) // 60],
                                        [60 + q - p - c, (q + p + c) % 60, (q - c + 60) % 60, s]], n)
    print('plages vérifiées :', n, 'tirages')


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


verifier_plages()
for nom, m in MODELES:
    ecrire(nom, m)
print(len(MODELES), 'modèles écrits dans', DOSSIER)
