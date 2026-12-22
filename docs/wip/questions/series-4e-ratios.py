"""Écrit les 19 modèles neufs du chantier series-4e-ratios (4e, « Comparer par un rapport : ratios et grandeurs
quotients ») dans scripts/questions/4e-series-ratios/.

Phase 0 validée par David le 2026-12-21 : docs/wip/series-4e-ratios-progress.md, section
« Lot des modèles : phase 0 ».

Formes (comme le lot series-4e-milieux) :
- Cours : cartes à retourner (C1, C3, C5 : `courseCard`, modèles à part, non évaluables) et vrai/faux
  (`melanger: non`, Vrai = 0, Faux = 1). Intention `course`.
- Méthodes : choix SIMPLE, sans calcul (bonne proposition écrite en premier, index 0, options mélangées), ou
  étapes à ranger. Intention `method`.
- Applications et problèmes : cases numériques, trois erreurs prévues par case, vérifiées sur tous les tirages
  par `verifier()` (ni la bonne réponse, ni deux erreurs égales, nombres courts) ; choix à réponse tirée
  (`melanger: non`, réponse `{{k}}`) pour P1 v0 et v3.
Un coup de pouce par variation, qui ne donne jamais la réponse. Variables sans `e` ni `i`.

Rangement = nœud du point (lu en base) : 4-052 « Vitesse » ; 4-053, 4-054, 4-059 « ratio » ; 4-055 « quatrième
proportionnelle ».

Usage : python3 docs/wip/questions/series-4e-ratios.py scripts/questions/4e-series-ratios
        python3 docs/wip/questions/series-4e-ratios.py --verifier
"""
import json
import os
import sys
from fractions import Fraction as Fr
from math import gcd

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
N_VI = 'Proportionnalité > Vitesse'
N_RA = 'Proportionnalité > Situations de proportionnalité > ratio'
N_QP = 'Proportionnalité > Situations de proportionnalité > quatrième proportionnelle'
COUL = r'\textcolor{{{color:primary}}}'


def spec(desc, vi, answers, status, variables=None, message=None):
    expected = {'status': status}
    if message:
        expected['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def modele(title, noeud, point, variations, specs, description, intent=None, carte=False, delay=20,
           instruction=None):
    options = {}
    if intent:
        options['intent'] = intent
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title, 'description': description,
         'grades': ['4'], 'level': 1, 'delay': delay, 'status': 'draft'}
    if instruction:
        m['exerciseInstruction'] = instruction
    m.update({'options': options, 'shared': {}, 'variations': variations, 'testSpecs': specs})
    return m


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def tirage(v, variables, conditions):
    if variables:
        v['variables'] = [{'name': n, 'expression': x} for n, x in variables]
    if conditions:
        v['conditions'] = conditions
    return v


def choix(enonce, bonne, autres, steps, hint, variables=None, conditions=None):
    """Case choix simple, mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return tirage({'statement': enonce + bloc, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps},
                   'hint': hint}, variables, conditions)


def choix_tire(enonce, options, steps, hint, variables, conditions=None):
    """Case choix dans un ordre fixe, réponse tirée : variable `k`."""
    bloc = '\n\n```choix\nmelanger: non\n' + ''.join('- ' + l + '\n' for l in options) + '```'
    return tirage({'statement': enonce + bloc, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '{{k}}'}], 'correction': {'steps': steps},
                   'hint': hint}, variables, conditions)


def vrai_faux(affirmation, vrai, steps, hint, variables=None, conditions=None):
    return tirage({'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
                   'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
                   'hint': hint}, variables, conditions)


def ranger(enonce, etapes, steps, hint, variables=None, conditions=None):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + x + '\n' for x in etapes) + '```'
    return tirage({'statement': enonce + bloc, 'variables': [], 'conditions': [],
                   'correction': {'steps': steps}, 'hint': hint}, variables, conditions)


def specs_choix(vi, juste, erreurs, variables=None, bonne='0'):
    out = [spec(juste, vi, bonne, 'correct', variables)]
    autres = [str(k) for k in range(len(erreurs) + 1) if str(k) != bonne]
    for k, x in zip(autres, erreurs):
        out.append(spec('Erreur : ' + x, vi, k, 'incorrect', variables))
    return out


def specs_vf(vi, vrai, variables=None):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct', variables),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect', variables)]


def specs_ranger(vi, juste, variables=None):
    """`juste` = places dans l'ordre affiché (ranger-attendus.ts)."""
    faux_un = list(juste)
    faux_un[1], faux_un[2] = faux_un[2], faux_un[1]
    out = [spec("Étapes dans l'ordre", vi, juste, 'correct', variables),
           spec('Erreur : deuxième et troisième étapes échangées', vi, faux_un, 'incorrect', variables)]
    affiche = [str(k) for k in range(len(juste))]
    if affiche != juste:
        out.append(spec('Erreur : ordre affiché recopié', vi, affiche, 'incorrect', variables))
    return out


def tape(x, frac=False):
    """Nombre tel que l'élève le tape (virgule décimale, ou fraction)."""
    x = Fr(x)
    if x.denominator == 1:
        return str(x.numerator)
    if frac:
        return r'\frac{%d}{%d}' % (x.numerator, x.denominator)
    return ('%.4f' % float(x)).rstrip('0').rstrip('.').replace('.', '{,}')


MODELES = []
NUM = {}  # (nom, vi) -> dict(dom, cond, spec, cases=[dict(juste, errs, labels, msgs, frac)])


def ajouter(nom, m):
    MODELES.append((nom, m))


def tirages(dom, cond=lambda t: True):
    out = [{}]
    for k, vals in dom.items():
        out = [{**t, k: v} for t in out for v in vals]
    return [t for t in out if cond(t)]


def case(juste_tpl, juste, errs, frac=False, accept_decimal=False):
    """Une case numérique. errs = [(label, gabarit, message, valeur(t))]."""
    b = {'expectedAnswer': juste_tpl,
         'expectedErrors': [{'label': l, 'answer': a, 'message': m} for l, a, m, _ in errs]}
    if accept_decimal:
        b['acceptDecimal'] = True
    return b, dict(juste=juste, errs=[x[3] for x in errs], labels=[x[0] for x in errs],
                   msgs=[x[2] for x in errs], frac=frac)


def num_v(nom, vi, enonce, cases, steps, hint, variables, conditions, dom, cond, spec_t):
    NUM[(nom, vi)] = dict(dom=dom, cond=cond, spec=spec_t, cases=[c[1] for c in cases])
    return tirage({'statement': enonce, 'variables': [], 'conditions': [],
                   'blanks': [c[0] for c in cases], 'correction': {'steps': steps}, 'hint': hint},
                  variables, conditions)


def resoudre(msg, t):
    for k, v in t.items():
        msg = msg.replace('{{' + k + '}}', str(v))
    assert '{{' not in msg, msg
    return msg


def specs_num(nom):
    out = []
    for (n, vi), d in sorted(NUM.items(), key=lambda x: x[0][1]):
        if n != nom:
            continue
        t = d['spec']
        justes = [tape(c['juste'](t), c['frac']) for c in d['cases']]
        out.append(spec('Juste : ' + ' ; '.join(justes), vi, justes, 'correct', t))
        for ci, c in enumerate(d['cases']):
            for l, f, m in zip(c['labels'], c['errs'], c['msgs']):
                a = list(justes)
                a[ci] = tape(f(t), c['frac'])
                pref = f'Erreur prévue (case {ci + 1}) : ' if len(d['cases']) > 1 else 'Erreur prévue : '
                out.append(spec(pref + l[0].lower() + l[1:], vi, a, 'incorrect', t, resoudre(m, t)))
    return out


R = lambda a, b: list(range(a, b + 1))

# =============================================================================================
# Partie 1 : grandeurs quotients (4-052)
# =============================================================================================

ajouter('01-C1-carte-grandeurs-quotients', modele(
    'Cours : les grandeurs quotients', N_VI, '4-052',
    [carte_v(r"Qu'est-ce qu'une grandeur quotient ? Comment calcule-t-on une vitesse, une distance, une durée ?",
             [r"Une **grandeur quotient** est le quotient de deux grandeurs : vitesse = distance ÷ durée, débit ="
              r" volume ÷ durée, masse volumique = masse ÷ volume, prix au kilo = prix ÷ masse, densité de"
              r" population = habitants ÷ aire.",
              r"Son unité se lit « par » : $\unit{km/h}$ (on écrit aussi $\unit{km.h^{-1}}$) se lit « kilomètres"
              r" par heure » : $80~\unit{km/h}$, ce sont $80~\unit{km}$ parcourus en une heure.",
              r"Pour une vitesse $v$, une distance $d$ et une durée $t$ :"
              r" $$v = \dfrac{d}{t} \qquad d = v \times t \qquad t = \dfrac{d}{v}$$",
              r"La durée doit être dans l'unité de la vitesse : $1~\unit{h}~30~\unit{min} = 1{,}5~\unit{h}$, car"
              r" $30~\unit{min}$ est la moitié d'une heure (et non $1{,}30~\unit{h}$)."],
             r"Que veut dire le mot « par » dans « kilomètres par heure » ?")],
    [], "Carte de cours : grandeur quotient, unité lue « par », les trois formules de la vitesse, heures et minutes"
    " en heures décimales", 'course', carte=True, delay=30))

ajouter('02-C2-vrai-faux-grandeurs-quotients', modele(
    'Cours : vrai ou faux sur les grandeurs quotients', N_VI, '4-052',
    [vrai_faux(r"Une voiture qui roule à ${{v}}~\unit{km/h}$ parcourt ${{v}}~\unit{km}$ en une heure.", True,
               [r"$\unit{km/h}$ se lit « kilomètres **par** heure » : ${{v}}~\unit{km}$ en $1~\unit{h}$.",
                r"Une vitesse dit la distance parcourue en une unité de temps."],
               r"Que veut dire « par heure » ?", [('v', '50|80|90|110')]),
     vrai_faux(r"$1~\unit{h}~30~\unit{min} = 1{,}30~\unit{h}$.", False,
               [r"Une heure compte $60$ minutes, pas $100$ : $30~\unit{min}$ est la moitié d'une heure.",
                r"$1~\unit{h}~30~\unit{min} = 1{,}5~\unit{h}$."],
               r"Combien de minutes dans une heure ? Quelle fraction d'heure font $30$ minutes ?"),
     vrai_faux(r"Pour trouver la durée d'un trajet, on multiplie la distance par la vitesse.", False,
               [r"On **divise** la distance par la vitesse : $t = \dfrac{d}{v}$.",
                r"Par exemple, $120~\unit{km}$ à $60~\unit{km/h}$ prennent $120 \div 60 = 2~\unit{h}$."],
               r"Essaie avec $120~\unit{km}$ parcourus à $60~\unit{km/h}$ : combien de temps faut-il ?"),
     vrai_faux(r"$1~\unit{m/s} = 3{,}6~\unit{km/h}$.", True,
               [r"En une heure ($3\,600~\unit{s}$), on parcourt $3\,600~\unit{m}$, soit $3{,}6~\unit{km}$.",
                r"Pour passer des $\unit{m/s}$ aux $\unit{km/h}$, on multiplie par $3{,}6$."],
               r"Combien de mètres parcourt-on en une heure à $1~\unit{m}$ par seconde ?")],
    specs_vf(0, True, {'v': 80}) + specs_vf(1, False) + specs_vf(2, False) + specs_vf(3, True),
    "Vrai ou faux : le sens de km/h, 1 h 30 min n'est pas 1,30 h, la durée se divise, 1 m/s = 3,6 km/h", 'course'))

ajouter('03-M1-methode-vitesse-distance-duree', modele(
    'Méthode : vitesse, distance ou durée, quel calcul ?', N_VI, '4-052',
    [choix(r"On connaît la distance d'un trajet et la vitesse moyenne. Pour trouver la durée, on…",
           r"divise la distance par la vitesse",
           [r"multiplie la distance par la vitesse", r"divise la vitesse par la distance",
            r"soustrait la vitesse de la distance"],
           [r"$t = \dfrac{d}{v}$ : on cherche combien de fois la distance parcourue en une heure tient dans la"
            r" distance totale.",
            r"Multiplier donne un nombre trop grand ; la vitesse divisée par la distance n'est pas une durée ; une"
            r" soustraction mélange des kilomètres et des kilomètres par heure."],
           r"Essaie avec $100~\unit{km}$ à $50~\unit{km/h}$."),
     choix(r"On connaît la vitesse moyenne et la durée d'un trajet. Pour trouver la distance, on…",
           r"multiplie la vitesse par la durée",
           [r"divise la vitesse par la durée", r"additionne la vitesse et la durée",
            r"divise la durée par la vitesse"],
           [r"$d = v \times t$ : en une heure on parcourt $v$ kilomètres, donc en $t$ heures on en parcourt"
            r" $t$ fois plus.",
            r"Diviser ou additionner ne donne pas une distance."],
           r"À $50~\unit{km/h}$, quelle distance parcourt-on en $2~\unit{h}$ ?"),
     choix(r"Un trajet dure $45~\unit{min}$ et on cherche une vitesse en $\unit{km/h}$. Avant de diviser, on…",
           r"écrit la durée en heures : $0{,}75~\unit{h}$",
           [r"écrit la durée en heures : $0{,}45~\unit{h}$", r"divise la distance par $100$",
            r"ne convertit rien"],
           [r"Une vitesse en $\unit{km/h}$ demande une durée en **heures** : $45~\unit{min} ="
            r" \dfrac{45}{60}~\unit{h} = 0{,}75~\unit{h}$.",
            r"$0{,}45~\unit{h}$ lit les minutes comme des centièmes d'heure : une heure compte $60$ minutes, pas"
            r" $100$."],
           r"Quelle fraction d'heure font $45$ minutes ?"),
     choix(r"Pour passer d'une vitesse en $\unit{m/s}$ à une vitesse en $\unit{km/h}$, on…",
           r"multiplie par $3{,}6$",
           [r"divise par $3{,}6$", r"multiplie par $1\,000$", r"divise par $60$"],
           [r"En une heure ($3\,600~\unit{s}$) on parcourt $3\,600$ fois plus de mètres, soit $3{,}6$ fois plus de"
            r" kilomètres ($3\,600 \div 1\,000 = 3{,}6$).",
            r"Diviser par $3{,}6$ fait le chemin inverse ; multiplier par $1\,000$ oublie les secondes ; diviser"
            r" par $60$ oublie les mètres et ne convertit qu'en minutes."],
           r"Une vitesse en $\unit{km/h}$ est-elle un plus grand ou un plus petit nombre que la même en"
           r" $\unit{m/s}$ ?")],
    specs_choix(0, 'Diviser d par v', ['multiplier', 'v ÷ d', 'soustraire'])
    + specs_choix(1, 'Multiplier v par t', ['diviser', 'additionner', 't ÷ v'])
    + specs_choix(2, '0,75 h', ['0,45 h', 'diviser par 100', 'rien'])
    + specs_choix(3, '× 3,6', ['÷ 3,6', '× 1 000', '÷ 60']),
    "Choisir sans calculer : la formule selon ce qu'on cherche (durée, distance), convertir les minutes en heures,"
    " passer des m/s aux km/h", 'method'))

M2_V = [
    ranger(r"On veut convertir ${{v}}~\unit{km/h}$ en $\unit{m/s}$. Range les étapes dans l'ordre.",
           [r"En $1~\unit{h}$, on parcourt ${{v}}~\unit{km}$.",
            r"En $1~\unit{h}$, on parcourt ${{v}}\,000~\unit{m}$.",
            r"$1~\unit{h} = 3\,600~\unit{s}$ : en $3\,600~\unit{s}$, on parcourt ${{v}}\,000~\unit{m}$.",
            r"En $1~\unit{s}$, on parcourt ${{v}}\,000 \div 3\,600 = {{eval:v/3.6}}~\unit{m}$ :"
            r" ${{v}}~\unit{km/h} = {{eval:v/3.6}}~\unit{m/s}$."],
           [r"On change une unité à la fois : d'abord les kilomètres en mètres, puis les heures en secondes.",
            r"On termine en divisant par le nombre de secondes, pour trouver la distance parcourue en **une**"
            r" seconde."],
           r"Que dit ${{v}}~\unit{km/h}$, en une phrase ? Quelle unité change en premier ?",
           [('v', '18|36|54|72|90|108')]),
]
ORDRES_M2 = {0: ({'v': 54}, ['3', '0', '1', '2'])}

ajouter('04-M2-methode-convertir-km-h', modele(
    'Méthode : les étapes pour convertir des km/h en m/s', N_VI, '4-052', M2_V, [],
    "Ranger les étapes d'une conversion de km/h en m/s : kilomètres en mètres, heures en secondes, distance en"
    " une seconde", 'method'))

# --- A1 : distance ou durée avec des heures et des minutes ----------------------------------------------

A1 = '05-A1-distance-duree-heures-minutes'
A1_DOM0 = dict(v=[40, 48, 72, 80, 120], h=R(1, 3), m=[15, 30, 45])
A1_DOM1 = dict(v=R(3, 6), t=[30, 45, 60, 75, 90, 105, 120, 135, 150])
A1_V = [
    num_v(A1, 0,
          r"Une voiture roule à la vitesse moyenne de ${{v}}~\unit{km/h}$ pendant ${{h}}~\unit{h}~{{m}}~\unit{min}$."
          r"\n\nElle parcourt $?~\unit{km}$.",
          [case('{{eval:v*(60*h+m)/60;d}}', lambda t: Fr(t['v'] * (60 * t['h'] + t['m']), 60), [
              ('Minutes lues comme des centièmes', '{{eval:v*(h+m/100);d}}',
               "Une heure compte $60$ minutes, pas $100$ : ${{m}}~\\unit{min}$ ne font pas $0{,}{{m}}~\\unit{h}$."
               " Écris d'abord la durée en heures.",
               lambda t: t['v'] * (t['h'] + Fr(t['m'], 100))),
              ('Minutes oubliées', '{{eval:v*h}}',
               "Tu as compté les heures, mais pas les ${{m}}$ minutes : elles font aussi rouler la voiture.",
               lambda t: t['v'] * t['h']),
              ('Minutes ajoutées comme des kilomètres', '{{eval:v*h+m}}',
               "Des minutes ne s'ajoutent pas à des kilomètres : écris toute la durée en heures, puis multiplie par"
               " la vitesse.",
               lambda t: t['v'] * t['h'] + t['m'])])],
          [r"La durée doit être en heures : ${{m}}~\unit{min} = \dfrac{ {{m}} }{60}~\unit{h} ="
           r" {{eval:m/60;d}}~\unit{h}$, donc la durée est ${{eval:h+m/60;d}}~\unit{h}$.",
           r"$d = v \times t = {{v}} \times {{eval:h+m/60;d}} = " + COUL
           + r"{ {{eval:v*(60*h+m)/60;d}} }~\unit{km}$."],
          r"Quelle fraction d'heure font ${{m}}$ minutes ?",
          [('v', '40|48|72|80|120'), ('h', '1..3'), ('m', '15|30|45')], [],
          A1_DOM0, lambda t: True, dict(v=80, h=1, m=45)),
    num_v(A1, 1,
          r"Une randonneuse marche à la vitesse moyenne de ${{v}}~\unit{km/h}$ sur un sentier de"
          r" ${{eval:v*t/60;d}}~\unit{km}$.\n\nLa randonnée dure $?~\unit{min}$.",
          [case('{{t}}', lambda t: t['t'], [
              ('Durée en heures, non convertie', '{{eval:t/60;d}}',
               "Ce nombre est la durée en **heures**. La question demande des minutes : une heure vaut $60$"
               " minutes.",
               lambda t: Fr(t['t'], 60)),
              ('Heures lues comme des centaines de minutes', '{{eval:t*100/60;d}}',
               "Une heure vaut $60$ minutes, pas $100$ : multiplie la durée en heures par $60$.",
               lambda t: Fr(t['t'] * 100, 60)),
              ('Distance multipliée par la vitesse', '{{eval:v*v*t/60;d}}',
               "Pour une durée, on **divise** la distance par la vitesse : on ne les multiplie pas.",
               lambda t: Fr(t['v'] * t['v'] * t['t'], 60))])],
          [r"$t = \dfrac{d}{v} = \dfrac{ {{eval:v*t/60;d}} }{ {{v}} } = {{eval:t/60;d}}~\unit{h}$.",
           r"Une heure vaut $60$ minutes : ${{eval:t/60;d}} \times 60 = " + COUL + r"{ {{t}} }~\unit{min}$."],
          r"Combien d'heures dure la randonnée ? Combien de minutes cela fait-il ?",
          [('v', '3..6'), ('t', '30|45|60|75|90|105|120|135|150')], [],
          A1_DOM1, lambda t: True, dict(v=4, t=105)),
]
ajouter(A1, modele('Distance ou durée avec des heures et des minutes', N_VI, '4-052', A1_V, specs_num(A1),
                   "Distance parcourue pendant une durée en heures et minutes ; durée d'un trajet, en minutes",
                   delay=40))

# --- A2 : km/h et m/s -------------------------------------------------------------------------------------

A2 = '06-A2-km-h-et-m-s'
A2_V = [
    num_v(A2, 0, r"$${{v}}~\unit{km/h} = ?~\unit{m/s}$$",
          [case('{{eval:v/3.6}}', lambda t: Fr(t['v'] * 10, 36), [
              ('Multiplié par 3,6', '{{eval:v*3.6;d}}',
               "Une vitesse en $\\unit{m/s}$ est un plus **petit** nombre que la même en $\\unit{km/h}$ : on divise"
               " par $3{,}6$.",
               lambda t: t['v'] * Fr(36, 10)),
              ('Divisé par 60 au lieu de 3 600', '{{eval:v*1000/60}}',
               "Une heure compte $3\\,600$ secondes, pas $60$ : tu as trouvé des mètres par **minute**.",
               lambda t: Fr(t['v'] * 1000, 60)),
              ('Mètres oubliés', '{{eval:v/60;d}}',
               "Tu as divisé par $60$ sans écrire les kilomètres en mètres : $1~\\unit{km} = 1\\,000~\\unit{m}$ et"
               " $1~\\unit{h} = 3\\,600~\\unit{s}$.",
               lambda t: Fr(t['v'], 60))])],
          [r"${{v}}~\unit{km/h}$, ce sont ${{v}}\,000~\unit{m}$ en $3\,600~\unit{s}$.",
           r"En une seconde : ${{v}}\,000 \div 3\,600 = " + COUL + r"{ {{eval:v/3.6}} }~\unit{m/s}$ (diviser par"
           r" $3{,}6$ revient au même)."],
          r"Combien de mètres en une heure ? Combien de secondes dans une heure ?",
          [('v', '18|36|54|72|90|108')], [], dict(v=[18, 36, 54, 72, 90, 108]), lambda t: True, dict(v=54)),
    num_v(A2, 1, r"$${{w}}~\unit{m/s} = ?~\unit{km/h}$$",
          [case('{{eval:w*3.6;d}}', lambda t: t['w'] * Fr(36, 10), [
              ('Divisé par 3,6', '{{eval:w/3.6;d}}',
               "Une vitesse en $\\unit{km/h}$ est un plus **grand** nombre que la même en $\\unit{m/s}$ : on"
               " multiplie par $3{,}6$.",
               lambda t: Fr(t['w'] * 10, 36)),
              ('Multiplié par 60', '{{eval:w*60}}',
               "Tu as trouvé des mètres par **minute**. Une heure compte $3\\,600$ secondes, et il faut ensuite des"
               " kilomètres.",
               lambda t: t['w'] * 60),
              ('Virgule oubliée', '{{eval:w*36}}',
               "On multiplie par $3{,}6$, pas par $36$ : en une heure on parcourt $3\\,600~\\unit{m}$ par mètre par"
               " seconde, soit $3{,}6~\\unit{km}$.",
               lambda t: t['w'] * 36)])],
          [r"En une heure ($3\,600~\unit{s}$), on parcourt ${{w}} \times 3\,600~\unit{m}$, soit"
           r" ${{w}} \times 3{,}6 = {{eval:w*3.6;d}}~\unit{km}$.",
           r"${{w}}~\unit{m/s} = " + COUL + r"{ {{eval:w*3.6;d}} }~\unit{km/h}$."],
          r"Combien de mètres parcourt-on en une heure ? Combien de kilomètres cela fait-il ?",
          [('w', '9|18|27|36|45')], [], dict(w=[9, 18, 27, 36, 45]), lambda t: True, dict(w=18)),
]
ajouter(A2, modele('Convertir des km/h en m/s et des m/s en km/h', N_VI, '4-052', A2_V, specs_num(A2),
                   "Convertir une vitesse de km/h en m/s (divisible par 3,6) et de m/s en km/h", delay=30,
                   instruction='Convertis.'))

# --- P1 : grandeurs quotients de la vie courante ---------------------------------------------------------

P1 = '07-P1-probleme-grandeurs-quotients'
P1_V = [
    choix_tire(r"Le village A compte ${{eval:dA*sA}}$ habitants sur ${{sA}}~\unit{km^2}$. Le village B compte"
               r" ${{eval:dB*sB}}$ habitants sur ${{sB}}~\unit{km^2}$.\n\nLe village le plus densément peuplé"
               r" (le plus d'habitants par $\unit{km^2}$) est…",
               ['le village A', 'le village B', 'aucun : ils ont la même densité'],
               [r"La densité de population est le nombre d'habitants **par** $\unit{km^2}$ : on divise les habitants"
                r" par l'aire.",
                r"Village A : ${{eval:dA*sA}} \div {{sA}} = {{dA}}$ habitants par $\unit{km^2}$. Village B :"
                r" ${{eval:dB*sB}} \div {{sB}} = {{dB}}$ habitants par $\unit{km^2}$.",
                r"{{if:k==0|Le village A est le plus densément peuplé, même s'il compte moins d'habitants en"
                r" tout.|Le village B est le plus densément peuplé, même s'il compte moins d'habitants en tout.}}"],
               r"Combien d'habitants vivent sur un $\unit{km^2}$ dans chaque village ?",
               [('k', '0..1'), ('d1', '80|90|120|150'), ('d2', '30|40|50|60'), ('sA', '2..9'),
                ('sB', '2..9'), ('dA', 'eval:(1-k)*d1+k*d2'), ('dB', 'eval:k*d1+(1-k)*d2')],
               ['(dA-dB)*(dA*sA-dB*sB) < 0', 'dA*sA<1000', 'dB*sB<1000']),
    num_v(P1, 1,
          r"Une voiture consomme ${{c}}~\unit{L}$ de carburant aux $100~\unit{km}$.\n\nPour un trajet de"
          r" ${{d}}~\unit{km}$, elle consomme $?~\unit{L}$.",
          [case('{{eval:c*d/100;d}}', lambda t: Fr(t['c'] * t['d'], 100), [
              ('Distance multipliée sans diviser par 100', '{{eval:c*d}}',
               "${{c}}~\\unit{L}$, c'est pour $100~\\unit{km}$, pas pour un seul : divise aussi par $100$.",
               lambda t: t['c'] * t['d']),
              ('Divisé par 10 au lieu de 100', '{{eval:c*d/10;d}}',
               "La consommation est donnée pour $100~\\unit{km}$ : on divise par $100$, pas par $10$.",
               lambda t: Fr(t['c'] * t['d'], 10)),
              ('Consommation ajoutée', '{{eval:c+d/100;d}}',
               "On n'ajoute pas : un trajet plus long que $100~\\unit{km}$ consomme plus, dans la même proportion"
               " que la distance.",
               lambda t: t['c'] + Fr(t['d'], 100))])],
          [r"${{c}}~\unit{L}$ pour $100~\unit{km}$, c'est ${{c}} \div 100 = {{eval:c/100;d}}~\unit{L}$ par"
           r" kilomètre.",
           r"Pour ${{d}}~\unit{km}$ : ${{eval:c/100;d}} \times {{d}} = " + COUL + r"{ {{eval:c*d/100;d}} }~\unit{L}$."],
          r"Combien de fois $100~\unit{km}$ le trajet fait-il ?",
          [('c', '4..9'), ('d', '150|250|300|350|400|450')], [],
          dict(c=R(4, 9), d=[150, 250, 300, 350, 400, 450]), lambda t: True, dict(c=6, d=250)),
    num_v(P1, 2,
          r"Une piscine de ${{eval:q*t}}~\unit{m^3}$ se remplit avec un débit de ${{q}}~\unit{m^3/h}$.\n\nElle est"
          r" pleine au bout de $?~\unit{h}$.",
          [case('{{t}}', lambda t: t['t'], [
              ('Volume multiplié par le débit', '{{eval:q*q*t}}',
               "Pour une durée, on **divise** le volume par le débit : on ne les multiplie pas.",
               lambda t: t['q'] * t['q'] * t['t']),
              ('Durée en minutes', '{{eval:60*t}}',
               "Ce nombre est la durée en **minutes**. Le débit est en $\\unit{m^3}$ par **heure** : la question"
               " demande des heures.",
               lambda t: 60 * t['t']),
              ('Débit soustrait', '{{eval:q*t-q}}',
               "On ne soustrait pas : on cherche combien de fois ${{q}}~\\unit{m^3}$ tiennent dans le volume.",
               lambda t: t['q'] * t['t'] - t['q'])])],
          [r"Chaque heure, il entre ${{q}}~\unit{m^3}$ d'eau : on cherche combien de fois ${{q}}$ tient dans"
           r" ${{eval:q*t}}$.",
           r"$t = \dfrac{V}{q} = \dfrac{ {{eval:q*t}} }{ {{q}} } = " + COUL + r"{ {{t}} }~\unit{h}$."],
          r"Combien de mètres cubes entrent en une heure ?",
          [('q', '4|5|6|8|10|12'), ('t', '5..12')], [],
          dict(q=[4, 5, 6, 8, 10, 12], t=R(5, 12)), lambda t: True, dict(q=8, t=9)),
    choix_tire(r"Un guépard court à ${{g}}~\unit{m/s}$. Une voiture roule à ${{v}}~\unit{km/h}$.\n\nLe plus rapide"
               r" est…",
               ['le guépard', 'la voiture', 'aucun : ils vont aussi vite'],
               [r"On compare dans la **même** unité : ${{g}}~\unit{m/s} = {{g}} \times 3{,}6 ="
                r" {{eval:18*g/5}}~\unit{km/h}$.",
                r"{{if:k==0|$ {{eval:18*g/5}}~\unit{km/h} > {{v}}~\unit{km/h}$ : le guépard est le plus rapide.|"
                r"{{if:k==1|$ {{eval:18*g/5}}~\unit{km/h} < {{v}}~\unit{km/h}$ : la voiture est la plus rapide.|"
                r"$ {{eval:18*g/5}}~\unit{km/h} = {{v}}~\unit{km/h}$ : ils vont aussi vite.}}}}",
                r"Comparer ${{g}}$ et ${{v}}$ sans convertir ne veut rien dire : ce ne sont pas les mêmes unités."],
               r"Écris la vitesse du guépard en $\unit{km/h}$.",
               [('k', '0..2'), ('g', '20|25|30|35'), ('d', '10|20'),
                ('v', 'eval:18*g/5-d*(1-k)*(2-k)/2+d*k*(2-k)')]),
]
P1_SPECS = (specs_choix(0, 'Village A', ['village B (le plus peuplé)', 'même densité'],
                        {'k': 0, 'd1': 150, 'd2': 60, 'sA': 2, 'sB': 8, 'dA': 150, 'dB': 60})
            + specs_num(P1)
            + specs_choix(3, 'La voiture', ['le guépard', 'aussi vite'], {'k': 1, 'g': 30, 'd': 10, 'v': 118},
                          bonne='1'))
ajouter(P1, modele('Problème : des grandeurs quotients de la vie courante', N_VI, '4-052', P1_V, P1_SPECS,
                   "Problèmes de grandeurs quotients : densité de population, consommation aux 100 km, durée de"
                   " remplissage d'une piscine, comparer des vitesses en m/s et en km/h", delay=60))

# =============================================================================================
# Partie 2 : rapport et ratio (4-053)
# =============================================================================================

ajouter('08-C3-carte-rapport-ratio', modele(
    'Cours : rapport et ratio', N_RA, '4-053',
    [carte_v(r"Qu'est-ce que le rapport de deux nombres ? Qu'est-ce qu'un ratio ?",
             [r"Le **rapport** de $a$ à $b$ est le quotient $\dfrac{a}{b}$ : il dit combien de fois $a$ contient"
              r" $b$. Le rapport de $12$ à $4$ est $3$ : $12$ est $3$ fois plus grand que $4$.",
              r"Un **ratio** $a : b$ compare deux quantités : « $2 : 3$ » veut dire « $2$ parts pour $3$ parts ».",
              r"L'**ordre** compte : $2 : 3$ n'est pas $3 : 2$.",
              r"Un ratio se **simplifie** comme une fraction, en divisant les deux nombres par le même nombre :"
              r" $12 : 18 = 2 : 3$.",
              r"Dans le ratio $2 : 3$, il y a $2 + 3 = 5$ parts : la première quantité est les $\dfrac{2}{5}$ du"
              r" total (et non les $\dfrac{2}{3}$).",
              r"Un ratio peut comparer trois quantités : $1 : 2 : 3$."],
             r"Que veut dire « $2$ parts pour $3$ parts » ?")],
    [], "Carte de cours : rapport de deux nombres, ratio, ordre, simplification, part du total, ratio de trois"
    " nombres", 'course', carte=True, delay=30))

ajouter('09-C4-vrai-faux-ratios', modele(
    'Cours : vrai ou faux sur les ratios', N_RA, '4-053',
    [vrai_faux(r"Le rapport de ${{eval:a*b}}$ à ${{b}}$ est ${{a}}$.", True,
               [r"$\dfrac{ {{eval:a*b}} }{ {{b}} } = {{a}}$ : ${{eval:a*b}}$ est ${{a}}$ fois plus grand que ${{b}}$.",
                r"Le rapport de $a$ à $b$ est le quotient $\dfrac{a}{b}$."],
               r"Le rapport de $a$ à $b$ est-il une différence ou un quotient ?",
               [('a', '2..6'), ('b', '3..9')], ['a!=b']),
     vrai_faux(r"Les ratios ${{a}} : {{b}}$ et ${{b}} : {{a}}$ disent la même chose.", False,
               [r"L'**ordre** compte : ${{a}} : {{b}}$, c'est ${{a}}$ parts de la première quantité pour ${{b}}$ de la"
                r" seconde ; ${{b}} : {{a}}$ dit l'inverse.",
                r"Un sirop à ${{a}} : {{b}}$ (sirop : eau) n'a pas le même goût qu'à ${{b}} : {{a}}$."],
               r"Dans un sirop, « $1$ part de sirop pour $4$ parts d'eau » et « $4$ parts de sirop pour $1$ part d'eau »"
               r" ont-ils le même goût ?",
               [('a', '2..5'), ('b', '6..9')]),
     vrai_faux(r"${{eval:a*m}} : {{eval:b*m}} = {{a}} : {{b}}$.", True,
               [r"On a divisé les deux nombres par ${{m}}$ : ${{eval:a*m}} \div {{m}} = {{a}}$ et"
                r" ${{eval:b*m}} \div {{m}} = {{b}}$.",
                r"Un ratio se simplifie comme une fraction."],
               r"Par quel nombre peut-on diviser les deux nombres du ratio ?",
               [('a', '2..5'), ('b', '3..7'), ('m', '2..6')], ['a<b', 'gcd(a,b)==1']),
     vrai_faux(r"Dans une classe, filles et garçons sont dans le ratio ${{a}} : {{b}}$. Les filles sont donc les"
               r" $\dfrac{ {{a}} }{ {{b}} }$ de la classe.", False,
               [r"Il y a ${{a}} + {{b}} = {{eval:a+b}}$ parts en tout : les filles sont les"
                r" $\dfrac{ {{a}} }{ {{eval:a+b}} }$ de la classe.",
                r"$\dfrac{ {{a}} }{ {{b}} }$ est le rapport du nombre de filles au nombre de **garçons**, pas à toute la"
                r" classe."],
               r"Combien de parts y a-t-il en tout dans la classe ?",
               [('a', '2..4'), ('b', '3..7')], ['a<b', 'gcd(a,b)==1'])],
    specs_vf(0, True, {'a': 3, 'b': 4}) + specs_vf(1, False, {'a': 2, 'b': 7})
    + specs_vf(2, True, {'a': 2, 'b': 3, 'm': 4}) + specs_vf(3, False, {'a': 2, 'b': 3}),
    "Vrai ou faux : le rapport est un quotient, l'ordre d'un ratio compte, un ratio se simplifie, 2 : 3 ne fait pas"
    " les 2/3 du total", 'course'))

ajouter('10-M3-methode-ratio', modele(
    'Méthode : comparer, simplifier ou lire un ratio', N_RA, '4-053',
    [choix(r"On compare deux sirops : le sirop A est dans le ratio sirop : eau $1 : {{a}}$, le sirop B dans le ratio"
           r" $2 : {{b}}$. Pour savoir lequel est le plus sucré, on…",
           r"ramène les deux à la même quantité de sirop, puis on compare l'eau",
           [r"compare les différences ${{a}} - 1$ et ${{b}} - 2$", r"compare ${{a}}$ et ${{b}}$",
            r"compare les sommes $1 + {{a}}$ et $2 + {{b}}$"],
           [r"Un ratio se compare comme un rapport : pour $1$ part de sirop, le sirop B a"
            r" ${{b}} \div 2$ parts d'eau, qu'on compare à ${{a}}$.",
            r"Les différences ou les sommes ne tiennent pas compte de la quantité de sirop ; comparer ${{a}}$ et"
            r" ${{b}}$ oublie que B a deux parts de sirop."],
           r"Combien de parts d'eau le sirop B a-t-il pour **une** part de sirop ?",
           [('a', '3..5'), ('b', '7..11')]),
     choix(r"Pour simplifier le ratio ${{eval:a*m}} : {{eval:b*m}}$, on…",
           r"divise les deux nombres par le même nombre",
           [r"soustrait le même nombre aux deux", r"divise seulement le premier nombre",
            r"ne peut rien faire : un ratio ne se simplifie pas"],
           [r"Un ratio se simplifie comme une fraction : ${{eval:a*m}} : {{eval:b*m}} = {{a}} : {{b}}$ (on divise par"
            r" ${{m}}$).",
            r"Soustraire change le rapport ; diviser un seul nombre aussi."],
           r"Comment simplifie-t-on la fraction $\dfrac{ {{eval:a*m}} }{ {{eval:b*m}} }$ ?",
           [('a', '2..5'), ('b', '3..7'), ('m', '2..6')], ['a<b', 'gcd(a,b)==1']),
     choix(r"Deux quantités sont dans le ratio $a : b$. La part de la première dans le total est…",
           r"$\dfrac{a}{a + b}$",
           [r"$\dfrac{a}{b}$", r"$\dfrac{b}{a}$", r"$\dfrac{a}{a \times b}$"],
           [r"Il y a $a + b$ parts en tout, dont $a$ pour la première quantité : $\dfrac{a}{a + b}$.",
            r"$\dfrac{a}{b}$ compare la première quantité à la seconde, pas au total."],
           r"Combien de parts y a-t-il en tout ?")],
    specs_choix(0, 'Même quantité de sirop', ['différences', 'comparer a et b', 'sommes'], {'a': 4, 'b': 9})
    + specs_choix(1, 'Diviser les deux', ['soustraire', 'un seul', 'impossible'], {'a': 2, 'b': 3, 'm': 6})
    + specs_choix(2, 'a / (a + b)', ['a / b', 'b / a', 'a / (a × b)']),
    "Choisir sans calculer : comparer deux ratios, simplifier un ratio, la part du total", 'method'))

# --- A3 : écrire et simplifier un ratio -----------------------------------------------------------------

A3 = '11-A3-ecrire-simplifier-ratio'
A3_DOM0 = dict(p=R(2, 7), q=R(2, 7), m=[20, 30, 40, 50])
A3_C0 = lambda t: t['p'] < t['q'] and gcd(t['p'], t['q']) == 1
A3_DOM1 = dict(p=R(2, 9), q=R(2, 9), r=R(2, 9), m=[4, 6, 8])
A3_C1 = lambda t: (t['p'] < t['q'] < t['r'] and gcd(gcd(t['p'], t['q']), t['r']) == 1
                   and 2 * t['q'] != t['p'] * t['m'] and 2 * t['r'] != t['q'] * t['m'] and t['q'] != t['p'] * t['m'])
A3_DOM2 = dict(a=R(2, 7), b=R(2, 7))
A3_C2 = lambda t: t['a'] != t['b'] and gcd(t['a'], t['b']) == 1


def a3_case(nom, autre, juste_key, autre_key):
    return case('{{%s}}' % juste_key, lambda t: t[juste_key], [
        ('Ordre inversé', '{{%s}}' % autre_key,
         "L'ordre compte : le ratio beurre : farine commence par le **beurre**.", lambda t: t[autre_key]),
        ('Non simplifié', '{{eval:%s*m}}' % juste_key,
         "Ce sont les masses données : divise les deux nombres par le même nombre pour simplifier.",
         lambda t: t[juste_key] * t['m']),
        ('Simplifié à moitié', '{{eval:%s*m/10}}' % juste_key,
         "Tu as commencé à simplifier, mais les deux nombres ont encore un diviseur commun : continue.",
         lambda t: Fr(t[juste_key] * t['m'], 10))])


def a3_case3(juste_key, autre_key):
    return case('{{%s}}' % juste_key, lambda t: t[juste_key], [
        ('Non simplifié', '{{eval:%s*m}}' % juste_key,
         "C'est le nombre de départ : divise les trois nombres par le même nombre.",
         lambda t: t[juste_key] * t['m']),
        ('Simplifié à moitié', '{{eval:%s*m/2}}' % juste_key,
         "Les trois nombres ont encore un diviseur commun : simplifie jusqu'au bout.",
         lambda t: Fr(t[juste_key] * t['m'], 2)),
        ("Nombre d'une autre case", '{{%s}}' % autre_key,
         "L'ordre compte : chaque nombre simplifié reste à sa place dans le ratio.",
         lambda t: t[autre_key])])


A3_V = [
    num_v(A3, 0,
          r"Une pâte demande ${{eval:p*m}}~\unit{g}$ de beurre pour ${{eval:q*m}}~\unit{g}$ de farine.\n\nLe ratio"
          r" beurre : farine, simplifié, est $? : ?$.",
          [a3_case(A3, None, 'p', 'q'), a3_case(A3, None, 'q', 'p')],
          [r"Le ratio beurre : farine est ${{eval:p*m}} : {{eval:q*m}}$.",
           r"On divise les deux nombres par ${{m}}$ : $" + COUL + r"{ {{p}} : {{q}} }$."],
          r"Quel est le plus grand nombre qui divise les deux masses ?",
          [('p', '2..7'), ('q', '2..7'), ('m', '20|30|40|50')], ['p<q', 'gcd(p,q)==1'],
          A3_DOM0, A3_C0, dict(p=3, q=5, m=50)),
    num_v(A3, 1,
          r"Le ratio ${{eval:p*m}} : {{eval:q*m}} : {{eval:r*m}}$, simplifié, s'écrit $? : ? : ?$.",
          [a3_case3('p', 'q'), a3_case3('q', 'r'), a3_case3('r', 'p')],
          [r"Les trois nombres sont des multiples de ${{m}}$.",
           r"On les divise par ${{m}}$ : $" + COUL + r"{ {{p}} : {{q}} : {{r}} }$."],
          r"Quel est le plus grand nombre qui divise les trois nombres ?",
          [('p', '2..9'), ('q', '2..9'), ('r', '2..9'), ('m', '4|6|8')], ['p<q', 'q<r', 'gcd(gcd(p,q),r)==1', '2*q!=p*m', '2*r!=q*m', 'q!=p*m'],
          A3_DOM1, A3_C1, dict(p=2, q=3, r=5, m=6)),
    num_v(A3, 2,
          r"Dans une classe, filles et garçons sont dans le ratio ${{a}} : {{b}}$.\n\nLa fraction des élèves qui"
          r" sont des filles est $?$.",
          [case(r'\frac{{{a}}}{{{eval:a+b}}}', lambda t: Fr(t['a'], t['a'] + t['b']), [
              ('Rapport filles sur garçons', r'\frac{{{a}}}{{{b}}}',
               "C'est le rapport du nombre de filles au nombre de **garçons**. On cherche la part des filles dans"
               " toute la classe.", lambda t: Fr(t['a'], t['b'])),
              ('Part des garçons', r'\frac{{{b}}}{{{eval:a+b}}}',
               "C'est la fraction des **garçons** : le premier nombre du ratio est celui des filles.",
               lambda t: Fr(t['b'], t['a'] + t['b'])),
              ('Rapport garçons sur filles', r'\frac{{{b}}}{{{a}}}',
               "C'est le rapport du nombre de garçons au nombre de filles. Compte toutes les parts de la classe.",
               lambda t: Fr(t['b'], t['a']))], frac=True, accept_decimal=True)],
          [r"Il y a ${{a}} + {{b}} = {{eval:a+b}}$ parts en tout, dont ${{a}}$ pour les filles.",
           r"Les filles sont les $" + COUL + r"{ \dfrac{ {{a}} }{ {{eval:a+b}} } }$ de la classe."],
          r"Combien de parts y a-t-il dans toute la classe ?",
          [('a', '2..7'), ('b', '2..7')], ['a!=b', 'gcd(a,b)==1'], A3_DOM2, A3_C2, dict(a=3, b=5)),
]
ajouter(A3, modele('Écrire et simplifier un ratio', N_RA, '4-053', A3_V, specs_num(A3),
                   "Écrire le ratio simplifié d'une situation, simplifier un ratio de trois nombres, passer du ratio"
                   " à la fraction du total", delay=40))

# --- P3 : un ratio dans une recette ou une maquette ----------------------------------------------------

P3 = '12-P3-probleme-ratio'
P3_V = [
    num_v(P3, 0,
          r"Dans une pâte à crêpes, la farine et le lait sont dans le ratio ${{a}} : {{b}}$ (en masse).\n\nAvec"
          r" ${{eval:a*u}}~\unit{g}$ de farine, il faut $?~\unit{g}$ de lait.",
          [case('{{eval:b*u}}', lambda t: t['b'] * t['u'], [
              ('Ratio inversé', '{{eval:a*a*u/b;d}}',
               "Le ratio farine : lait est ${{a}} : {{b}}$ : il y a **plus** de lait que de farine.",
               lambda t: Fr(t['a'] * t['a'] * t['u'], t['b'])),
              ('Écart ajouté', '{{eval:a*u+b-a}}',
               "On n'ajoute pas l'écart entre ${{a}}$ et ${{b}}$ : une part vaut ${{u}}~\\unit{g}$, et le lait en"
               " compte ${{b}}$.", lambda t: t['a'] * t['u'] + t['b'] - t['a']),
              ('Multiplié sans diviser', '{{eval:a*u*b}}',
               "Tu as multiplié la masse de farine par ${{b}}$ : divise-la d'abord par ${{a}}$ pour trouver une"
               " part.", lambda t: t['a'] * t['u'] * t['b'])])],
          [r"La farine compte ${{a}}$ parts : une part vaut ${{eval:a*u}} \div {{a}} = {{u}}~\unit{g}$.",
           r"Le lait compte ${{b}}$ parts : ${{b}} \times {{u}} = " + COUL + r"{ {{eval:b*u}} }~\unit{g}$."],
          r"Combien de grammes vaut une part ?",
          [('a', '2..3'), ('b', '3..5'), ('u', '60|120')], ['a<b', 'gcd(a,b)==1'],
          dict(a=[2, 3], b=[3, 4, 5], u=[60, 120]), lambda t: t['a'] < t['b'] and gcd(t['a'], t['b']) == 1,
          dict(a=2, b=5, u=60)),
    num_v(P3, 1,
          r"Une maquette de bateau est au ratio $1 : {{n}}$ : $1~\unit{cm}$ sur la maquette représente"
          r" ${{n}}~\unit{cm}$ en vrai.\n\nLe bateau mesure ${{l}}~\unit{cm}$ sur la maquette, soit"
          r" $?~\unit{m}$ en vrai.",
          [case('{{eval:l*n/100;d}}', lambda t: Fr(t['l'] * t['n'], 100), [
              ('Longueur en centimètres', '{{eval:l*n}}',
               "C'est la longueur en **centimètres** : la question demande des mètres ($1~\\unit{m} ="
               " 100~\\unit{cm}$).", lambda t: t['l'] * t['n']),
              ('Divisé par le ratio', '{{eval:l/n;d}}',
               "Le vrai bateau est plus **grand** que la maquette : on multiplie par ${{n}}$.",
               lambda t: Fr(t['l'], t['n'])),
              ('Divisé par 10 au lieu de 100', '{{eval:l*n/10;d}}',
               "$1~\\unit{m} = 100~\\unit{cm}$ : pour passer des centimètres aux mètres, on divise par $100$.",
               lambda t: Fr(t['l'] * t['n'], 10))])],
          [r"$1~\unit{cm}$ sur la maquette représente ${{n}}~\unit{cm}$, soit ${{eval:n/100;d}}~\unit{m}$ en vrai.",
           r"${{l}} \times {{eval:n/100;d}} = " + COUL + r"{ {{eval:l*n/100;d}} }~\unit{m}$."],
          r"Combien de centimètres en vrai pour un centimètre de maquette ?",
          [('n', '20|50|100|200'), ('l', '10..40')], [], dict(n=[20, 50, 100, 200], l=R(10, 40)),
          lambda t: True, dict(n=50, l=24)),
]
ajouter(P3, modele('Problème : un ratio dans une recette ou une maquette', N_RA, '4-053', P3_V, specs_num(P3),
                   "Problèmes de ratio : la quantité de lait d'une pâte à crêpes, la longueur réelle d'un bateau"
                   " d'après sa maquette", delay=60))

# =============================================================================================
# Partie 2 : égalités de rapports et quatrième proportionnelle (4-054, 4-055)
# =============================================================================================

ajouter('13-C5-carte-egalites-rapports', modele(
    'Cours : égalités de rapports et produit en croix', N_RA, '4-054',
    [carte_v(r"Comment dit-on que deux suites de nombres sont proportionnelles avec des rapports ? Comment calcule-t-on"
             r" une quatrième proportionnelle ?",
             [r"Deux suites de nombres $x_1, x_2, x_3$ et $y_1, y_2, y_3$ sont **proportionnelles** quand les"
              r" rapports sont égaux : $\dfrac{x_1}{y_1} = \dfrac{x_2}{y_2} = \dfrac{x_3}{y_3}$. On dit aussi qu'elles"
              r" sont dans le même ratio.",
              r"**Produits en croix** : si $\dfrac{a}{b} = \dfrac{c}{d}$, alors $a \times d = b \times c$.",
              r"**Quatrième proportionnelle** : si $\dfrac{a}{b} = \dfrac{c}{x}$, alors $a \times x = b \times c$,"
              r" donc $x = \dfrac{b \times c}{a}$.",
              r"Exemple : $\dfrac{4}{10} = \dfrac{6}{x}$ donne $x = \dfrac{10 \times 6}{4} = 15$."],
             r"Que vaut $\dfrac{2}{4}$ ? Et $\dfrac{3}{6}$ ?")],
    [], "Carte de cours : proportionnalité dite par des rapports égaux, produits en croix, quatrième proportionnelle",
    'course', carte=True, delay=30))

ajouter('14-C6-vrai-faux-egalites-rapports', modele(
    'Cours : vrai ou faux sur les égalités de rapports', N_RA, '4-054',
    [vrai_faux(r"Si $\dfrac{a}{b} = \dfrac{c}{d}$ (avec $b$ et $d$ non nuls), alors $a \times d = b \times c$.", True,
               [r"C'est l'égalité des produits en croix.",
                r"Par exemple $\dfrac{2}{3} = \dfrac{4}{6}$ et $2 \times 6 = 3 \times 4 = 12$."],
               r"Essaie avec $\dfrac{2}{3} = \dfrac{4}{6}$."),
     vrai_faux(r"Les nombres ${{p}}$, ${{q}}$, ${{r}}$ et ${{eval:p*k}}$, ${{eval:q*k}}$, ${{eval:r*k}}$ sont"
               r" proportionnels.", True,
               [r"$\dfrac{ {{eval:p*k}} }{ {{p}} } = \dfrac{ {{eval:q*k}} }{ {{q}} } = \dfrac{ {{eval:r*k}} }{ {{r}} }"
                r" = {{k}}$ : les rapports sont égaux.",
                r"Les deux suites sont proportionnelles (dans le ratio ${{p}} : {{q}} : {{r}}$)."],
               r"Calcule les trois rapports.",
               [('p', '2..4'), ('q', '5..7'), ('r', '8..11'), ('k', '2..5')]),
     vrai_faux(r"Si on ajoute le même nombre à $a$ et à $b$, le rapport $\dfrac{a}{b}$ ne change pas.", False,
               [r"Ajouter ne conserve pas un rapport : $\dfrac{1}{2} = 0{,}5$ mais $\dfrac{1 + 2}{2 + 2} ="
                r" \dfrac{3}{4} = 0{,}75$.",
                r"C'est **multiplier** (ou diviser) les deux par le même nombre qui garde le rapport."],
               r"Essaie avec $\dfrac{1}{2}$ en ajoutant $2$ en haut et en bas."),
     vrai_faux(r"Si $\dfrac{ {{a}} }{ {{b}} } = \dfrac{ {{c}} }{x}$, alors $x = \dfrac{ {{a}} \times {{c}} }{ {{b}} }$.",
               False,
               [r"Les produits en croix donnent ${{a}} \times x = {{b}} \times {{c}}$.",
                r"Donc $x = \dfrac{ {{b}} \times {{c}} }{ {{a}} }$ : on multiplie ${{b}}$ et ${{c}}$, placés en"
                r" diagonale, puis on divise par ${{a}}$, le nombre en diagonale de $x$."],
               r"Écris l'égalité des produits en croix.",
               [('a', '2..5'), ('b', '6..9'), ('c', '3..8')], ['a!=c'])],
    specs_vf(0, True) + specs_vf(1, True, {'p': 2, 'q': 5, 'r': 8, 'k': 3}) + specs_vf(2, False)
    + specs_vf(3, False, {'a': 4, 'b': 6, 'c': 5}),
    "Vrai ou faux : produits en croix, suites proportionnelles, ajouter ne garde pas le rapport, la bonne"
    " diagonale", 'course'))

M4_V = [
    ranger(r"On cherche $x$ tel que $\dfrac{ {{a}} }{ {{b}} } = \dfrac{ {{c}} }{x}$. Range les étapes dans"
           r" l'ordre.",
           [r"On écrit l'égalité des rapports : $\dfrac{ {{a}} }{ {{b}} } = \dfrac{ {{c}} }{x}$.",
            r"On égale les produits en croix : ${{a}} \times x = {{b}} \times {{c}}$.",
            r"On isole $x$ : $x = \dfrac{ {{b}} \times {{c}} }{ {{a}} }$.",
            r"On calcule : $x = {{eval:b*c/a;d}}$."],
           [r"Le produit en croix part de l'égalité des rapports, la transforme en égalité de produits, puis isole"
            r" l'inconnue.",
            r"Le calcul vient en dernier."],
           r"Quelle étape fait disparaître les fractions ?",
           [('a', '2|4|5'), ('b', '3..9'), ('c', '3..9')], ['a!=b']),
    choix(r"Ce tableau est un tableau de proportionnalité.\n\n| ${{a}}$ | ${{b}}$ |\n|---|---|\n|"
          r" ${{c}}$ | $x$ |\n\nLe nombre manquant $x$ est…",
          r"$\dfrac{ {{b}} \times {{c}} }{ {{a}} }$",
          [r"$\dfrac{ {{a}} \times {{c}} }{ {{b}} }$", r"${{a}} \times {{b}} \times {{c}}$",
           r"${{b}} + {{c}} - {{a}}$"],
          [r"Produits en croix : ${{a}} \times x = {{b}} \times {{c}}$ : on multiplie les deux nombres placés en"
           r" diagonale, ${{b}}$ et ${{c}}$, puis on divise par ${{a}}$, le nombre en diagonale de $x$.",
           r"Additionner ne respecte pas la proportionnalité ; multiplier les trois donne un nombre bien trop grand."],
          r"Quel nombre est en diagonale de $x$ ?",
          [('a', '3..7'), ('b', '8..13'), ('c', '4..9')], ['a!=c']),
    choix(r"${{n}}$ cahiers coûtent ${{eval:n*p/100;d}}~€$. Pour trouver le prix de ${{s}}$ cahiers, le plus sûr"
          r" est…",
          r"le produit en croix (ou le prix d'un cahier) : aucun coefficient simple ne relie ${{n}}$ et ${{s}}$",
          [r"d'ajouter ${{eval:s-n}}~€$ au prix", r"de multiplier le prix par ${{s}}$",
           r"rien : il manque une donnée"],
          [r"${{s}}$ n'est pas un multiple simple de ${{n}}$ : le produit en croix donne directement"
           r" $\dfrac{ {{eval:n*p/100;d}} \times {{s}} }{ {{n}} }$.",
           r"Ajouter l'écart ne respecte pas la proportionnalité ; multiplier par ${{s}}$ donne le prix de"
           r" ${{eval:s*n}}$ cahiers."],
          r"Le nombre de cahiers est-il multiplié par un nombre entier ?",
          [('n', '3|4|6|7'), ('s', '5|10|11'), ('p', '125|150|175|250')], ['gcd(n,s)==1'])]
ORDRES_M4 = {0: ({'a': 4, 'b': 6, 'c': 5}, ['3', '0', '1', '2'])}

ajouter('15-M4-methode-produit-en-croix', modele(
    'Méthode : calculer une quatrième proportionnelle par le produit en croix', N_QP, '4-055', M4_V,
    specs_choix(1, 'b × c ÷ a', ['a × c ÷ b', 'a × b × c', 'b + c − a'], {'a': 4, 'b': 10, 'c': 6})
    + specs_choix(2, 'Produit en croix', ['ajouter', 'multiplier', 'il manque'], {'n': 3, 's': 5, 'p': 150}),
    "Ranger les étapes du produit en croix, choisir la bonne diagonale, savoir quand le produit en croix sert",
    'method'))

# --- P4 : quatrième proportionnelle en situation --------------------------------------------------------

P4 = '16-P4-probleme-quatrieme-proportionnelle'
P4_DOM0 = dict(p=[2, 4, 5], s=[4, 5, 8], h=[16, 20])
P4_C0 = lambda t: t['p'] < t['s'] and t['s'] % t['p'] != 0
P4_V = [
    num_v(P4, 0,
          r"Une voiture consomme ${{eval:h*p/10;d}}~\unit{L}$ de carburant pour ${{eval:20*p}}~\unit{km}$.\n\nÀ la même"
          r" consommation, pour ${{eval:20*s}}~\unit{km}$, elle consomme $?~\unit{L}$.",
          [case('{{eval:h*s/10;d}}', lambda t: Fr(t['h'] * t['s'], 10), [
              ('Mauvaise diagonale', '{{eval:4000*s/h;d}}',
               "Produit en croix mal posé : on multiplie les deux nombres placés en diagonale, puis on divise par le"
               " troisième.", lambda t: Fr(4000 * t['s'], t['h'])),
              ('Écart ajouté', '{{eval:h*p/10+20*(s-p);d}}',
               "On n'ajoute pas l'écart des distances aux litres : la consommation est **proportionnelle** à la"
               " distance.", lambda t: Fr(t['h'] * t['p'], 10) + 20 * (t['s'] - t['p'])),
              ('Rapport à l\'envers', '{{eval:h*p*p/(10*s);d}}',
               "Le trajet est plus **long** : la voiture consomme plus, pas moins.",
               lambda t: Fr(t['h'] * t['p'] * t['p'], 10 * t['s']))])],
          [r"La consommation est proportionnelle à la distance :"
           r" $\dfrac{ {{eval:h*p/10;d}} }{ {{eval:20*p}} } = \dfrac{x}{ {{eval:20*s}} }$.",
           r"$x = \dfrac{ {{eval:h*p/10;d}} \times {{eval:20*s}} }{ {{eval:20*p}} } = " + COUL
           + r"{ {{eval:h*s/10;d}} }~\unit{L}$."],
          r"Écris l'égalité des rapports litres ÷ kilomètres.",
          [('p', '2|4|5'), ('s', '4|5|8'), ('h', '16|20')], ['p<s', 'mod(s,p)!=0'],
          P4_DOM0, P4_C0, dict(p=2, s=5, h=16)),
    num_v(P4, 1,
          r"Au bureau de change, $1~€$ vaut ${{eval:t/100;d}}$ dollars.\n\nPour ${{s}}$ dollars, on obtient"
          r" $?~€$.",
          [case('{{eval:100*s/t;d}}', lambda t: Fr(100 * t['s'], t['t']), [
              ('Multiplié par le taux', '{{eval:s*t/100;d}}',
               "Un euro vaut **plus** d'un dollar : on obtient moins d'euros que de dollars. On divise par le taux.",
               lambda t: Fr(t['s'] * t['t'], 100)),
              ('Non converti', '{{s}}',
               "C'est la somme en dollars : il faut la convertir en euros.", lambda t: t['s']),
              ('Taux retiré comme un pourcentage', '{{eval:s*(200-t)/100;d}}',
               "Le taux de change n'est pas un pourcentage à retirer : on divise par le nombre de dollars que vaut un"
               " euro.", lambda t: Fr(t['s'] * (200 - t['t']), 100))])],
          [r"Les euros sont proportionnels aux dollars : $\dfrac{1}{ {{eval:t/100;d}} } = \dfrac{x}{ {{s}} }$.",
           r"$x = \dfrac{1 \times {{s}} }{ {{eval:t/100;d}} } = " + COUL + r"{ {{eval:100*s/t;d}} }~€$."],
          r"Un euro vaut plus ou moins d'un dollar ? Obtient-on plus ou moins d'euros que de dollars ?",
          [('t', '125|160'), ('s', '20|50|80|100|150|200')], [],
          dict(t=[125, 160], s=[20, 50, 80, 100, 150, 200]), lambda t: True, dict(t=125, s=150)),
]
ajouter(P4, modele('Problème : une quatrième proportionnelle en situation', N_QP, '4-055', P4_V, specs_num(P4),
                   "Quatrième proportionnelle sans coefficient simple : la consommation d'une voiture, un change de"
                   " dollars en euros", delay=60))

# =============================================================================================
# Partie 2 : partage proportionnel (4-059)
# =============================================================================================

M5_V = [
    ranger(r"On partage ${{N}}~€$ entre Inès et Tom dans le ratio ${{a}} : {{b}}$. Range les étapes dans l'ordre.",
           [r"On compte les parts : ${{a}} + {{b}} = {{eval:a+b}}$ parts.",
            r"On calcule une part : ${{N}} \div {{eval:a+b}} = {{eval:N/(a+b)}}~€$.",
            r"Inès reçoit ${{a}}$ parts : ${{a}} \times {{eval:N/(a+b)}} = {{eval:a*N/(a+b)}}~€$.",
            r"Tom reçoit ${{b}}$ parts : ${{b}} \times {{eval:N/(a+b)}} = {{eval:b*N/(a+b)}}~€$."],
           [r"Partager dans le ratio ${{a}} : {{b}}$, c'est faire ${{eval:a+b}}$ parts égales.",
            r"On calcule la valeur d'une part avant la part de chacun."],
           r"Que faut-il connaître avant de calculer la part d'Inès ?",
           [('a', '2..5'), ('b', '2..5'), ('u', '5..20'), ('N', 'eval:(a+b)*u')], ['a!=b']),
    choix(r"On partage ${{eval:5*u}}~€$ dans le ratio $2 : 3$. La première part vaut…",
          r"les $\dfrac{2}{5}$ de ${{eval:5*u}}~€$",
          [r"les $\dfrac{2}{3}$ de ${{eval:5*u}}~€$", r"${{eval:5*u}} \div 2$", r"${{eval:5*u}} - 3$"],
          [r"Il y a $2 + 3 = 5$ parts : la première en reçoit $2$, soit les $\dfrac{2}{5}$ du total.",
           r"$\dfrac{2}{3}$ compare les deux parts entre elles, pas une part au total ; diviser par $2$ partage en deux"
           r" parts égales."],
          r"Combien de parts y a-t-il en tout ?",
          [('u', '4..20')])]
ORDRES_M5 = {0: ({'a': 2, 'b': 3, 'u': 10, 'N': 50}, ['3', '0', '1', '2'])}

ajouter('17-M5-methode-partage', modele(
    "Méthode : les étapes d'un partage proportionnel", N_RA, '4-059', M5_V,
    specs_choix(1, '2/5 du total', ['2/3 du total', 'moitié', 'moins 3'], {'u': 10}),
    "Ranger les étapes d'un partage proportionnel ; la première part du ratio 2 : 3 est les 2/5 du total", 'method'))

# --- A5 : partage à l'envers -----------------------------------------------------------------------------

A5 = '18-A5-partage-a-l-envers'
A5_DOM0 = dict(a=R(2, 7), b=[2, 4, 5, 8], u=R(3, 15))
A5_C0 = lambda t: t['a'] != t['b'] and gcd(t['a'], t['b']) == 1
A5_DOM1 = dict(a=R(2, 7), b=R(3, 9), u=R(3, 15))
A5_C1 = lambda t: t['b'] - t['a'] >= 3 and gcd(t['a'], t['b']) == 1
A5_V = [
    num_v(A5, 0,
          r"Inès et Tom se partagent une somme dans le ratio ${{a}} : {{b}}$. Inès reçoit ${{eval:a*u}}~€$.\n\nTom"
          r" reçoit $?~€$ et la somme partagée est de $?~€$.",
          [case('{{eval:b*u}}', lambda t: t['b'] * t['u'], [
              ('Ratio inversé', '{{eval:a*a*u/b;d}}',
               "Le ratio Inès : Tom est ${{a}} : {{b}}$ : Tom reçoit ${{b}}$ parts, Inès ${{a}}$.",
               lambda t: Fr(t['a'] * t['a'] * t['u'], t['b'])),
              ('Écart ajouté', '{{eval:a*u+b-a}}',
               "On n'ajoute pas l'écart entre ${{a}}$ et ${{b}}$ : cherche d'abord la valeur d'une part.",
               lambda t: t['a'] * t['u'] + t['b'] - t['a']),
              ('Multiplié sans diviser', '{{eval:a*u*b}}',
               "La part d'Inès vaut ${{a}}$ parts, pas une seule : divise-la par ${{a}}$ avant de multiplier.",
               lambda t: t['a'] * t['u'] * t['b'])]),
           case('{{eval:(a+b)*u}}', lambda t: (t['a'] + t['b']) * t['u'], [
              ('Part d\'Inès multipliée par le nombre de parts', '{{eval:a*u*(a+b)}}',
               "La part d'Inès vaut déjà ${{a}}$ parts : une part vaut sa part divisée par ${{a}}$.",
               lambda t: t['a'] * t['u'] * (t['a'] + t['b'])),
              ('Ratio ajouté', '{{eval:a*u+b}}',
               "On n'ajoute pas le nombre ${{b}}$ du ratio : on ajoute la **part** de Tom.",
               lambda t: t['a'] * t['u'] + t['b']),
              ('Avec la part inversée de Tom', '{{eval:a*u+a*a*u/b;d}}',
               "Tom reçoit plus de parts qu'Inès si ${{b}} > {{a}}$ : sa part vaut ${{b}}$ parts, pas ${{a}}$.",
               lambda t: t['a'] * t['u'] + Fr(t['a'] * t['a'] * t['u'], t['b']))])],
          [r"Inès reçoit ${{a}}$ parts : une part vaut ${{eval:a*u}} \div {{a}} = {{u}}~€$.",
           r"Tom reçoit ${{b}}$ parts : ${{b}} \times {{u}} = " + COUL + r"{ {{eval:b*u}} }~€$.",
           r"La somme partagée fait ${{eval:a+b}}$ parts : ${{eval:a+b}} \times {{u}} = " + COUL
           + r"{ {{eval:(a+b)*u}} }~€$."],
          r"Combien vaut une part ?",
          [('a', '2..7'), ('b', '2|4|5|8'), ('u', '3..15')], ['a!=b', 'gcd(a,b)==1'],
          A5_DOM0, A5_C0, dict(a=3, b=4, u=7)),
    num_v(A5, 1,
          r"Deux associés se partagent un bénéfice dans le ratio ${{a}} : {{b}}$. La seconde part dépasse la première"
          r" de ${{eval:(b-a)*u}}~€$.\n\nLe bénéfice total est de $?~€$.",
          [case('{{eval:(a+b)*u}}', lambda t: (t['a'] + t['b']) * t['u'], [
              ('Écart multiplié par toutes les parts', '{{eval:(b-a)*u*(a+b)}}',
               "L'écart vaut ${{b}} - {{a}}$ parts, pas une seule : divise-le par ce nombre pour trouver une"
               " part.", lambda t: (t['b'] - t['a']) * t['u'] * (t['a'] + t['b'])),
              ("Écart multiplié par l'écart des parts", '{{eval:(b-a)*(b-a)*u}}',
               "L'écart vaut ${{b}} - {{a}}$ parts : on le **divise** par ce nombre, puis on compte toutes les"
               " parts.", lambda t: (t['b'] - t['a']) ** 2 * t['u']),
              ('Écart doublé', '{{eval:2*(b-a)*u}}',
               "Le bénéfice ne vaut pas deux écarts : il compte ${{a}} + {{b}}$ parts.",
               lambda t: 2 * (t['b'] - t['a']) * t['u'])])],
          [r"L'écart vaut ${{b}} - {{a}} = {{eval:b-a}}$ parts : une part vaut ${{eval:(b-a)*u}} \div {{eval:b-a}} ="
           r" {{u}}~€$.",
           r"Le bénéfice compte ${{eval:a+b}}$ parts : ${{eval:a+b}} \times {{u}} = " + COUL
           + r"{ {{eval:(a+b)*u}} }~€$."],
          r"Combien de parts l'écart représente-t-il ?",
          [('a', '2..7'), ('b', '3..9'), ('u', '3..15')], ['b-a>=3', 'gcd(a,b)==1'],
          A5_DOM1, A5_C1, dict(a=2, b=5, u=8)),
]
ajouter(A5, modele("Partage proportionnel à l'envers", N_RA, '4-059', A5_V, specs_num(A5),
                   "Partage proportionnel à l'envers : une part connue donne l'autre et le total ; l'écart des parts"
                   " donne le total", delay=40))

# --- P5 : partager selon un ratio ------------------------------------------------------------------------

P5 = '19-P5-probleme-partage'
P5_DOM1 = dict(h1=R(6, 20), h2=R(6, 20), u=R(5, 20))
P5_C1 = lambda t: t['h1'] != t['h2'] and (t['h1'] * t['h1'] * t['u']) % t['h2'] == 0 and (t['h1'] + t['h2']) * t['u'] < 1000
P5_V = [
    num_v(P5, 0,
          r"Un béton est fait de ciment, de sable et de gravier dans le ratio $1 : 2 : 3$ (en masse).\n\nPour"
          r" ${{m}}~\unit{kg}$ de béton, il faut $?~\unit{kg}$ de sable.",
          [case('{{eval:m/3}}', lambda t: Fr(t['m'], 3), [
              ('Moitié du total', '{{eval:m/2}}',
               "Le sable fait $2$ parts sur $1 + 2 + 3 = 6$ : ce n'est pas la moitié du béton.",
               lambda t: Fr(t['m'], 2)),
              ('Ratio lu comme deux tiers', '{{eval:2*m/3}}',
               "Il y a $6$ parts en tout, pas $3$ : le sable fait les $\\dfrac{2}{6}$ du béton.",
               lambda t: Fr(2 * t['m'], 3)),
              ('Une seule part', '{{eval:m/6}}',
               "C'est la masse d'**une** part (le ciment) : le sable en compte $2$.", lambda t: Fr(t['m'], 6))])],
          [r"Il y a $1 + 2 + 3 = 6$ parts : une part vaut ${{m}} \div 6 = {{eval:m/6}}~\unit{kg}$.",
           r"Le sable compte $2$ parts : $2 \times {{eval:m/6}} = " + COUL + r"{ {{eval:m/3}} }~\unit{kg}$."],
          r"Combien de parts y a-t-il en tout ?",
          [('m', '60|120|180|240|300|600|900')], [], dict(m=[60, 120, 180, 240, 300, 600, 900]), lambda t: True,
          dict(m=180)),
    num_v(P5, 1,
          r"Lou a travaillé ${{h1}}~\unit{h}$ et Sam ${{h2}}~\unit{h}$. Ils se partagent une prime de"
          r" ${{eval:(h1+h2)*u}}~€$ proportionnellement à leurs heures.\n\nLa part de Lou est de $?~€$.",
          [case('{{eval:h1*u}}', lambda t: t['h1'] * t['u'], [
              ('Partage égal', '{{eval:(h1+h2)*u/2;d}}',
               "Le partage n'est pas égal : il est proportionnel aux heures, et Lou n'a pas travaillé autant que"
               " Sam.", lambda t: Fr((t['h1'] + t['h2']) * t['u'], 2)),
              ('Rapport aux heures de Sam', '{{eval:h1*h1*u/h2;d}}',
               "Il y a ${{h1}} + {{h2}}$ heures en tout : on divise la prime par le total des heures, pas par les"
               " heures de Sam.", lambda t: Fr(t['h1'] * t['h1'] * t['u'], t['h2'])),
              ('Part de Sam', '{{eval:h2*u}}',
               "C'est la part de **Sam**, qui a travaillé ${{h2}}~\\unit{h}$. Lou a travaillé ${{h1}}~\\unit{h}$.",
               lambda t: t['h2'] * t['u'])])],
          [r"Il y a ${{h1}} + {{h2}} = {{eval:h1+h2}}$ heures : une heure rapporte"
           r" ${{eval:(h1+h2)*u}} \div {{eval:h1+h2}} = {{u}}~€$.",
           r"Lou reçoit ${{h1}} \times {{u}} = " + COUL + r"{ {{eval:h1*u}} }~€$."],
          r"Combien rapporte une heure de travail ?",
          [('h1', '6..20'), ('h2', '6..20'), ('u', '5..20')],
          ['h1!=h2', 'mod(h1*h1*u,h2)==0', '(h1+h2)*u<1000'], P5_DOM1, P5_C1, dict(h1=12, h2=8, u=10)),
]
ajouter(P5, modele('Problème : partager selon un ratio', N_RA, '4-059', P5_V, specs_num(P5),
                   "Partages proportionnels : le sable d'un béton 1 : 2 : 3, une prime partagée selon les heures",
                   delay=60))


# =============================================================================================
# Étapes à ranger : ordre affiché (relevé par ranger-attendus.ts, sous les variables des specs)
# =============================================================================================

ORDRES = {'04-M2-methode-convertir-km-h': ORDRES_M2, '15-M4-methode-produit-en-croix': ORDRES_M4,
          '17-M5-methode-partage': ORDRES_M5}


def poser_specs_ranger(ordres):
    for nom, m in MODELES:
        if nom in ordres:
            for vi, (var, ordre) in sorted(ordres[nom].items()):
                assert ordre is not None, (nom, vi, 'ordre à relever par ranger-attendus.ts')
                m['testSpecs'] = [s for s in m['testSpecs'] if s['variationIndex'] != vi] + specs_ranger(vi, ordre,
                                                                                                         var)
            m['testSpecs'].sort(key=lambda s: s['variationIndex'])


# =============================================================================================
# Vérification des erreurs prévues sur tous les tirages
# =============================================================================================

def verifier():
    soucis = 0
    for (nom, vi), d in NUM.items():
        ts = tirages(d['dom'], d['cond'])
        for t in ts:
            for c in d['cases']:
                j = Fr(c['juste'](t))
                vals = [Fr(f(t)) for f in c['errs']]
                if j in vals or len(set(vals)) < len(vals) or any(v <= 0 for v in vals):
                    soucis += 1
                    print('SOUCI', nom, vi, t, j, vals)
                for v in [j] + vals:
                    if not c['frac'] and ((v * 10000).denominator != 1 or v >= 10000):
                        soucis += 1
                        print('SOUCI (décimal long ou ≥ 10 000)', nom, vi, t, v)
        print(f'  {nom} v{vi} : {len(ts)} tirages')
    print('soucis :', soucis)
    return soucis


# =============================================================================================
# Écriture
# =============================================================================================

def sans_barre(x):
    """`\\'` des chaînes brutes → apostrophe simple ; `\\n` littéral des chaînes brutes → saut de ligne."""
    if isinstance(x, str):
        return x.replace("\\'", "'").replace('\\n', '\n')
    if isinstance(x, list):
        return [sans_barre(y) for y in x]
    if isinstance(x, dict):
        return {k: sans_barre(v) for k, v in x.items()}
    return x


def ecrire(dossier, nom, m):
    m = sans_barre(m)
    os.makedirs(dossier, exist_ok=True)
    chemin = os.path.join(dossier, nom + '.json')
    if os.path.exists(chemin):
        ancien = json.load(open(chemin, encoding='utf-8'))
        if 'id' in ancien:
            m = {'id': ancien['id'], **m}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


if __name__ == '__main__':
    if verifier():
        sys.exit(1)
    if '--verifier' in sys.argv:
        sys.exit(0)
    sans_ordre = '--sans-ordre' in sys.argv
    if not sans_ordre:
        poser_specs_ranger(ORDRES)
    for nom, m in MODELES:
        ecrire(sys.argv[1], nom, m)
    print(len(MODELES), 'modèles écrits dans', sys.argv[1], '(sans les specs des étapes à ranger)' if sans_ordre
          else '')
