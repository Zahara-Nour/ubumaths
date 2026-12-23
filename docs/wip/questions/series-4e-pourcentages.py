"""Écrit les 16 modèles neufs du chantier series-4e-pourcentages (4e, « Faire évoluer une quantité : les
pourcentages ») dans scripts/questions/4e-series-pourcentages/.

Phase 0 validée par David le 2026-12-22 : docs/archive/wip/series-4e-pourcentages-progress.md, section
« Lot des modèles : phase 0 ».

Formes (comme le lot series-4e-ratios) :
- Cours : cartes à retourner (C1, C3, C5 : `courseCard`, modèles à part, non évaluables) et vrai/faux
  (`melanger: non`, Vrai = 0, Faux = 1). Intention `course`.
- Méthodes : choix SIMPLE, sans calcul (bonne proposition écrite en premier, index 0, options mélangées), ou
  étapes à ranger. Intention `method`.
- Applications et problèmes : cases numériques, trois erreurs prévues par case, vérifiées sur tous les tirages
  par `verifier()` (ni la bonne réponse, ni deux erreurs égales, nombres courts ; une erreur gardée par `{{if}}`
  se replie sur une autre vraie erreur) ; choix dans un ordre fixe pour P1 v0 et P3 v2.
Un coup de pouce par variation, qui ne donne jamais la réponse. Variables sans `e` ni `i`.

Rangement = nœud du point (lu en base) : 4-056 « calculs de pourcentages » ; 4-057, 4-058, 4-080 « variations
en pourcentage ».

Usage : python3 docs/wip/questions/series-4e-pourcentages.py scripts/questions/4e-series-pourcentages
        python3 docs/wip/questions/series-4e-pourcentages.py --verifier
"""
import json
import os
import sys
from fractions import Fraction as Fr

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
N_CP = 'Proportionnalité > Pourcentages > calculs de pourcentages'
N_VP = 'Proportionnalité > Évolutions > variations en pourcentage'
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
        return f'{x.numerator:,}'.replace(',', r'\,')
    if frac:
        return r'\frac{%d}{%d}' % (x.numerator, x.denominator)
    return ('%.4f' % float(x)).rstrip('0').rstrip('.').replace('.', '{,}')


MODELES = []
GARDES = {}  # message à `{{if}}` -> message quand la garde est vraie (tirages des specs)
DERIVES = {}  # (nom, vi) -> variables calculées, citées dans les messages
GRANDS = set()  # (nom, vi) dont une erreur dépasse 10 000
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


def garde(label, cond, cond_py, si, sinon):
    """Erreur prévue gardée : `si` quand `cond`, sinon une autre vraie erreur. (gabarit, message, valeur(t))"""
    def g(k):
        return '{{if:' + cond + '|' + si[k] + '|' + sinon[k] + '}}'
    GARDES[g(1)] = si[1]
    return label, g(0), g(1), lambda t: si[2](t) if cond_py(t) else sinon[2](t)


def num_v(nom, vi, enonce, cases, steps, hint, variables, conditions, dom, cond, spec_t):
    NUM[(nom, vi)] = dict(dom=dom, cond=cond, spec=spec_t, cases=[c[1] for c in cases])
    return tirage({'statement': enonce, 'variables': [], 'conditions': [],
                   'blanks': [c[0] for c in cases], 'correction': {'steps': steps}, 'hint': hint},
                  variables, conditions)


def resoudre(msg, t):
    msg = GARDES.get(msg, msg)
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
                out.append(spec(pref + l[0].lower() + l[1:], vi, a, 'incorrect', t, resoudre(m, {**t, **DERIVES.get((nom, vi), lambda t: {})(t)})))
    return out


R = lambda a, b: list(range(a, b + 1))

# =============================================================================================
# Partie 1 : calculer avec des pourcentages (4-056)
# =============================================================================================

ajouter('01-C1-carte-ecriture-decimale', modele(
    'Cours : un pourcentage en écriture décimale', N_CP, '4-056',
    [carte_v(r"Comment écrire $t~\%$ en écriture décimale ? Comment calculer $t~\%$ d'un nombre ?",
             [r"$t~\%$, c'est $\dfrac{t}{100}$ : $35~\% = 0{,}35$ ; $4{,}5~\% = 0{,}045$ ; $150~\% = 1{,}5$.",
              r"Prendre $t~\%$ d'un nombre, c'est le **multiplier** par $\dfrac{t}{100}$ : $35~\%$ de $80$, c'est"
              r" $0{,}35 \times 80 = 28$. Au-delà de $100~\%$, on trouve plus que le nombre de départ.",
              r"De tête : $100~\%$, le nombre entier ; $50~\%$, la moitié ; $25~\%$, le quart ; $10~\%$, le dixième ;"
              r" $1~\%$, le centième.",
              r"On peut échanger les deux nombres : $20~\%$ de $50$, c'est autant que $50~\%$ de $20$, soit $10$."],
             r"Que veut dire « pour cent » ?")],
    [], "Carte de cours : t % en écriture décimale (taux à virgule, au-delà de 100 %), raccourcis de tête, échange des"
    " deux nombres", 'course', carte=True, delay=30))

ajouter('02-C2-vrai-faux-ecriture-decimale', modele(
    "Cours : vrai ou faux sur l'écriture décimale d'un pourcentage", N_CP, '4-056',
    [vrai_faux(r"${{t}}~\%$ de ${{n}}$, c'est $0{,}{{t}} \times {{n}}$.", True,
               [r"${{t}}~\% = \dfrac{ {{t}} }{100} = 0{,}{{t}}$.",
                r"Prendre ${{t}}~\%$ d'un nombre, c'est le multiplier par $0{,}{{t}}$."],
               r"Quelle fraction de dénominateur $100$ est ${{t}}~\%$ ?",
               [('t', '15|35|45|65|85'), ('n', '40|60|80|120')]),
     vrai_faux(r"${{t}}~\% = 0{,}{{t}}$.", False,
               [r"${{t}}~\% = \dfrac{ {{t}} }{100} = 0{,}0{{t}}$ : ce sont des **centièmes**.",
                r"$0{,}{{t}}$, c'est ${{t}}$ dixièmes, soit ${{t}}0~\%$."],
               r"Quel est le rang des centièmes après la virgule ?", [('t', '2..9')]),
     vrai_faux(r"$150~\%$ de ${{n}}$ sont égaux à ${{eval:3*n/2}}$.", True,
               [r"$150~\% = 1{,}5$ : $1{,}5 \times {{n}} = {{eval:3*n/2}}$.",
                r"Au-delà de $100~\%$, on trouve plus que le nombre de départ : ici, ${{n}}$ et sa moitié."],
               r"$150~\%$, c'est $100~\%$ et encore $50~\%$.", [('n', '20|40|60|80')]),
     vrai_faux(r"${{a}}~\%$ de ${{b}}$ sont égaux à ${{b}}~\%$ de ${{a}}$.", True,
               [r"$\dfrac{ {{a}} }{100} \times {{b}} = \dfrac{ {{a}} \times {{b}} }{100} = \dfrac{ {{b}} }{100}"
                r" \times {{a}}$.",
                r"L'ordre des facteurs ne change pas le produit : on choisit le calcul le plus facile."],
               r"Écris chaque pourcentage comme une fraction, puis compare les deux produits.",
               [('a', '12|16|20|24|32'), ('b', '25|50|75')])],
    specs_vf(0, True, {'t': 35, 'n': 80}) + specs_vf(1, False, {'t': 5}) + specs_vf(2, True, {'n': 40})
    + specs_vf(3, True, {'a': 20, 'b': 50}),
    "Vrai ou faux : t % de N est 0,t × N, 5 % n'est pas 0,5, 150 % d'un nombre, échanger les deux nombres",
    'course'))

ajouter('03-M1-methode-raccourci-ou-decimal', modele(
    'Méthode : le raccourci ou le décimal pour t %', N_CP, '4-056',
    [choix(r"Pour calculer de tête $25~\%$ d'un nombre, on…",
           r"divise ce nombre par $4$",
           [r"divise ce nombre par $25$", r"enlève $25$ à ce nombre", r"multiplie ce nombre par $25$"],
           [r"$25~\% = \dfrac{25}{100} = \dfrac{1}{4}$ : on prend le **quart** du nombre, donc on le divise par $4$.",
            r"Diviser par $25$ donne $4~\%$ du nombre ; enlever $25$ n'est pas prendre un pourcentage ; multiplier"
            r" par $25$ oublie de diviser par $100$."],
           r"Quelle fraction simple est égale à $\dfrac{25}{100}$ ?"),
     choix(r"Pour calculer $4{,}5~\%$ d'un nombre, on le multiplie par…",
           r"$0{,}045$",
           [r"$0{,}45$", r"$4{,}5$", r"$45$"],
           [r"$4{,}5~\% = \dfrac{4{,}5}{100} = 4{,}5 \div 100 = 0{,}045$.",
            r"$0{,}45$, c'est $45~\%$ ; $4{,}5$, c'est $450~\%$ ; $45$, c'est $4\,500~\%$."],
           r"Diviser par $100$, de combien de rangs cela déplace-t-il les chiffres ?"),
     choix(r"Pour calculer de tête $75~\%$ d'un nombre, on…",
           r"prend le quart de ce nombre, puis on le multiplie par $3$",
           [r"enlève $75$ à ce nombre", r"divise ce nombre par $75$",
            r"divise ce nombre par $3$, puis on multiplie par $4$"],
           [r"$75~\% = \dfrac{75}{100} = \dfrac{3}{4}$ : trois quarts du nombre, donc le quart, puis fois $3$.",
            r"Diviser par $3$ puis multiplier par $4$ prend les $\dfrac{4}{3}$ : on trouverait plus que le nombre."
            r" Enlever $75$ ou diviser par $75$ ne donne pas $75~\%$."],
           r"Quelle fraction simple est égale à $\dfrac{75}{100}$ ?")],
    specs_choix(0, '÷ 4', ['÷ 25', '− 25', '× 25']) + specs_choix(1, '0,045', ['0,45', '4,5', '45'])
    + specs_choix(2, 'le quart, puis × 3', ['− 75', '÷ 75', '÷ 3, puis × 4']),
    "Choisir sans calculer : 25 % est le quart, 4,5 % est 0,045, 75 % est trois quarts", 'method'))

# --- A1 : taux à virgule, au-delà de 100 %, de tête -----------------------------------------------------

A1 = '04-A1-pourcentages-virgule-au-dela-de-100'
A1_CTR = [100, 1250, 10]  # a × b d'un raccourci confondu (100 % et 1 %, 50 % et 25 %, 10 % et 1 %)
A1_V = [
    num_v(A1, 0, r"${{eval:u/10;d}}~\%$ de ${{n}}$ sont égaux à $?$.",
          [case('{{eval:u*n/1000;d}}', lambda t: Fr(t['u'] * t['n'], 1000), [
              ('Virgule mal placée', '{{eval:u*n/100;d}}',
               "Virgule mal placée : pour écrire un pourcentage en écriture décimale, on divise par $100$, pas par"
               " $10$. Par exemple, $3{,}5~\\% = 0{,}035$.",
               lambda t: Fr(t['u'] * t['n'], 100)),
              ('Pas divisé par 100', '{{eval:u*n/10;d}}',
               "Tu as multiplié par le taux sans diviser par $100$ : « pour cent » veut dire « divisé par $100$ ».",
               lambda t: Fr(t['u'] * t['n'], 10)),
              ('Taux soustrait', '{{eval:n-u/10;d}}',
               "Prendre un pourcentage d'un nombre, c'est le **multiplier** par le taux, pas lui soustraire le taux.",
               lambda t: t['n'] - Fr(t['u'], 10))])],
          [r"${{eval:u/10;d}}~\% = {{eval:u/10;d}} \div 100 = {{eval:u/1000;d}}$.",
           r"${{eval:u/1000;d}} \times {{n}} = " + COUL + r"{ {{eval:u*n/1000;d}} }$."],
          r"Commence par écrire le taux en écriture décimale : divise-le par $100$.",
          [('u', '5|25|45|125'), ('n', '40|60|80|120|200|400|600')], [],
          dict(u=[5, 25, 45, 125], n=[40, 60, 80, 120, 200, 400, 600]), lambda t: True, dict(u=45, n=200)),
    num_v(A1, 1, r"${{t}}~\%$ de ${{n}}$ sont égaux à $?$.",
          [case('{{eval:t*n/100;d}}', lambda t: Fr(t['t'] * t['n'], 100), [
              ("L'excédent seul", '{{eval:(t-100)*n/100;d}}',
               "Tu as calculé seulement ce qui dépasse $100~\\%$ : ajoute les $100~\\%$, c'est-à-dire ${{n}}$.",
               lambda t: Fr((t['t'] - 100) * t['n'], 100)),
              ('Pas divisé par 100', '{{eval:t*n}}',
               "Tu as multiplié par ${{t}}$ sans diviser par $100$.",
               lambda t: t['t'] * t['n']),
              ('Taux ajouté', '{{eval:n+t}}',
               "On n'ajoute pas le taux au nombre : prendre ${{t}}~\\%$, c'est multiplier par $\\dfrac{{{t}}}{100}$.",
               lambda t: t['n'] + t['t'])])],
          [r"${{t}}~\% = {{t}} \div 100 = {{eval:t/100;d}}$.",
           r"${{eval:t/100;d}} \times {{n}} = " + COUL + r"{ {{eval:t*n/100;d}} }$ : c'est plus que ${{n}}$, car"
           r" ${{t}}~\%$ dépasse $100~\%$."],
          r"Le résultat est-il plus petit ou plus grand que ${{n}}$ ?",
          [('t', '120|150|200|250'), ('n', '14|16|18|24|26|30|36')], [],
          dict(t=[120, 150, 200, 250], n=[14, 16, 18, 24, 26, 30, 36]), lambda t: True, dict(t=150, n=24)),
    num_v(A1, 2, r"${{a}}~\%$ de ${{c}}$ sont égaux à $?$.",
          [case('{{eval:a*c/100;d}}', lambda t: Fr(t['a'] * t['c'], 100), [
              ('Pas divisé par 100', '{{eval:a*c}}',
               "Tu as multiplié par ${{a}}$ sans diviser par $100$.",
               lambda t: t['a'] * t['c']),
              ('Taux soustrait', '{{eval:c-a}}',
               "On ne soustrait pas le taux : ${{a}}~\\%$ de ${{c}}$, c'est une part de ${{c}}$.",
               lambda t: t['c'] - t['a']),
              ('Mauvais raccourci', '{{eval:b*c/100;d}}',
               "Tu as calculé ${{b}}~\\%$ de ${{c}}$. Les raccourcis : $50~\\%$, la moitié ; $25~\\%$, le quart ;"
               " $10~\\%$, le dixième ; $1~\\%$, le centième.",
               lambda t: Fr(t['b'] * t['c'], 100))])],
          [r"{{if:a==100|$100~\%$ d'un nombre, c'est ce nombre entier.|Prendre ${{a}}~\%$ d'un nombre, c'est le"
           r" diviser par ${{r}}$ : $\dfrac{ {{a}} }{100} = \dfrac{1}{ {{r}} }$.}}",
           r"${{a}}~\%$ de ${{c}}$ sont égaux à $" + COUL + r"{ {{eval:a*c/100;d}} }$."],
          r"Quelle fraction simple du nombre est ${{a}}~\%$ ?",
          [('a', '100|50|25|10|1'), ('b', '1|10|25|50'), ('c', '120|140|160|180|220|240|260|280|320|360|420|480'),
           ('r', 'eval:100/a')],
          ['a!=b', '(a*b-100)*(a*b-1250)*(a*b-10)==0'],
          dict(a=[100, 50, 25, 10, 1], b=[1, 10, 25, 50],
               c=[120, 140, 160, 180, 220, 240, 260, 280, 320, 360, 420, 480]),
          lambda t: t['a'] != t['b'] and t['a'] * t['b'] in A1_CTR, dict(a=25, b=50, c=240)),
]
GRANDS.add((A1, 2))  # 100 % de c : l'erreur « a × c » a cinq chiffres (spec ajoutée pour ce tirage)
ajouter(A1, modele('Pourcentages à virgule, au-delà de 100 % et de tête', N_CP, '4-056', A1_V,
                   specs_num(A1)
                   + [spec('Juste : 100 % de 240', 2, '240', 'correct', dict(a=100, b=1, c=240)),
                      spec('Erreur prévue : 100 × 240', 2, r'24\,000', 'incorrect', dict(a=100, b=1, c=240),
                           "Tu as multiplié par $100$ sans diviser par $100$.")],
                   "Prendre 4,5 % ou 150 % d'un nombre ; 100, 50, 25, 10 ou 1 % d'un nombre, de tête", delay=30))

# --- P1 : pourcentages de la vie courante ---------------------------------------------------------------

P1 = '05-P1-probleme-pourcentages-vie-courante'
P1_V = [
    choix_tire(r"Ana dépense ${{a}}~\%$ de ses ${{b}}~\unit{€}$. Léo dépense ${{b}}~\%$ de ses ${{c}}~\unit{€}$."
               r"\n\nCelui qui dépense le plus est…",
               ['Ana', 'Léo', 'ni Ana ni Léo : ils dépensent autant'],
               [r"Ana : $\dfrac{ {{a}} }{100} \times {{b}} = {{eval:a*b/100;d}}~\unit{€}$. Léo :"
                r" $\dfrac{ {{b}} }{100} \times {{c}} = {{eval:b*c/100;d}}~\unit{€}$.",
                r"{{if:k==0|Ana dépense le plus, même si le taux de Léo est plus grand.|}}"
                r"{{if:k==1|Léo dépense le plus, même si Ana a la plus grande somme.|}}"
                r"{{if:k==2|Ils dépensent autant : ${{a}}~\%$ de ${{b}}$ et ${{b}}~\%$ de ${{a}}$ sont égaux.|}}"],
               r"Calcule la dépense de chacun, en euros.",
               [('k', '0..2'), ('a', '20|30|40'), ('b', '60|70|80'), ('c', 'eval:a+10*(2-k)*(3*k-1)/2')]),
    num_v(P1, 1,
          r"Un forfait compte ${{g}}~\unit{Go}$ d'internet par mois. Ce mois-ci, ${{t}}~\%$ sont déjà utilisés.\n\nIl"
          r" reste $?~\unit{Go}$.",
          [case('{{eval:g*(100-t)/100;d}}', lambda t: Fr(t['g'] * (100 - t['t']), 100), [
              ('Part utilisée', '{{eval:g*t/100;d}}',
               "C'est la part déjà **utilisée**. La question demande ce qui **reste**.",
               lambda t: Fr(t['g'] * t['t'], 100)),
              ('Taux soustrait', '{{eval:g-t}}',
               "${{t}}~\\%$, ce ne sont pas ${{t}}~\\unit{Go}$ : calcule d'abord le pourcentage qui reste.",
               lambda t: t['g'] - t['t']),
              ('Pas divisé par 100', '{{eval:g*(100-t)}}',
               "Tu as trouvé le bon pourcentage restant, mais il faut encore diviser par $100$.",
               lambda t: t['g'] * (100 - t['t']))])],
          [r"Il reste $100 - {{t}} = {{eval:100-t}}~\%$ du forfait.",
           r"$\dfrac{ {{eval:100-t}} }{100} \times {{g}} = " + COUL + r"{ {{eval:g*(100-t)/100;d}} }~\unit{Go}$."],
          r"Quel pourcentage du forfait n'est pas encore utilisé ?",
          [('g', '60|80|90|120'), ('t', '25|30|35|40|45|60|65|70')], ['t<g'],
          dict(g=[60, 80, 90, 120], t=[25, 30, 35, 40, 45, 60, 65, 70]), lambda t: t['t'] < t['g'],
          dict(g=80, t=35)),
    num_v(P1, 2,
          r"Les matières grasses représentent $3{,}5~\%$ de la masse d'un lait.\n\nDans ${{m}}~\unit{g}$ de ce lait, il"
          r" y a $?~\unit{g}$ de matières grasses.",
          [case('{{eval:35*m/1000;d}}', lambda t: Fr(35 * t['m'], 1000), [
              ('Virgule mal placée', '{{eval:35*m/100;d}}',
               "$3{,}5~\\%$, c'est $0{,}035$ et non $0{,}35$ : on divise $3{,}5$ par $100$.",
               lambda t: Fr(35 * t['m'], 100)),
              ('Pas divisé par 100', '{{eval:35*m/10;d}}',
               "Tu as multiplié par $3{,}5$ sans diviser par $100$ : il y aurait plus de matières grasses que de"
               " lait !",
               lambda t: Fr(35 * t['m'], 10)),
              ('Taux soustrait', '{{eval:m-35/10;d}}',
               "$3{,}5~\\%$ est une part de la masse du lait, pas une masse à soustraire.",
               lambda t: t['m'] - Fr(35, 10))])],
          [r"$3{,}5~\% = 3{,}5 \div 100 = 0{,}035$.",
           r"$0{,}035 \times {{m}} = " + COUL + r"{ {{eval:35*m/1000;d}} }~\unit{g}$."],
          r"Écris $3{,}5~\%$ en écriture décimale.",
          [('m', '120|200|240|300|400|500|600')], [],
          dict(m=[120, 200, 240, 300, 400, 500, 600]), lambda t: True, dict(m=200)),
]
ajouter(P1, modele('Problème : des pourcentages de la vie courante', N_CP, '4-056', P1_V,
                   specs_choix(0, 'Ana (18 € et 12 €)', ['Léo', 'autant'], {'k': 0, 'a': 30, 'b': 60})
                   + specs_choix(0, 'Léo (18 € et 24 €)', ['Ana', 'autant'], {'k': 1, 'a': 30, 'b': 60}, bonne='1')
                   + specs_choix(0, 'autant (18 € et 18 €)', ['Ana', 'Léo'], {'k': 2, 'a': 30, 'b': 60}, bonne='2')
                   + specs_num(P1),
                   "Comparer deux dépenses, comme 30 % de 60 € et 60 % de 30 € ; ce qui reste d'un forfait internet ; les matières grasses"
                   " d'un lait", delay=60))

# =============================================================================================
# Partie 1 : retrouver le taux ou la quantité (4-056)
# =============================================================================================

ajouter('06-C3-carte-retrouver-taux-quantite', modele(
    'Cours : retrouver un taux ou une quantité de départ', N_CP, '4-056',
    [carte_v(r"Comment trouver quel pourcentage d'un total représente une part ? Comment retrouver un nombre dont on"
             r" connaît $t~\%$ ?",
             [r"**Le taux** : on divise la part par le total, puis on écrit le quotient en pourcentage. $18$ sur"
              r" $72$ : $18 \div 72 = 0{,}25$, soit $25~\%$.",
              r"**La quantité de départ** : si $t~\%$ d'un nombre valent $v$, alors $1~\%$ vaut $v \div t$ et le"
              r" nombre vaut $v \div t \times 100$.",
              r"Par exemple, si $30~\%$ d'un nombre valent $12$, alors $1~\%$ vaut $12 \div 30 = 0{,}4$ et ce nombre"
              r" est $40$.",
              r"On peut aussi compléter une égalité : $30 = \dfrac{3}{100} \times 1\,000$, donc $30$ est égal à"
              r" $3~\%$ de $1\,000$."],
             r"Que cherches-tu : le taux, ou le nombre entier (les $100~\%$) ?")],
    [], "Carte de cours : taux = part ÷ total ; t % valent v, donc le nombre est v ÷ t × 100", 'course', carte=True,
    delay=30))

ajouter('07-C4-vrai-faux-taux-quantite', modele(
    'Cours : vrai ou faux sur le taux et la quantité de départ', N_CP, '4-056',
    [vrai_faux(r"${{p}}$ élèves sur ${{n}}$, c'est ${{p}}~\%$ des élèves.", False,
               [r"${{p}}~\%$, ce serait ${{p}}$ élèves sur **$100$**, pas sur ${{n}}$.",
                r"${{p}} \div {{n}} = {{eval:p/n;d}}$, soit ${{eval:100*p/n}}~\%$."],
               r"« Pour cent » : combien d'élèves faudrait-il en tout ?",
               [('p', '6|9|12|15|18|24'), ('n', '40|50|60')], ['mod(100*p,n)==0']),
     vrai_faux(r"Si $10~\%$ d'un nombre valent ${{v}}$, ce nombre est ${{eval:10*v}}$.", True,
               [r"$10~\%$, c'est le dixième : le nombre est $10$ fois plus grand que ${{v}}$.",
                r"${{v}} \times 10 = {{eval:10*v}}$."],
               r"Combien de fois $10~\%$ faut-il pour faire $100~\%$ ?", [('v', '3..25')]),
     vrai_faux(r"${{c}}0 = \dfrac{ {{c}} }{100} \times 1\,000$.", True,
               [r"$1~\%$ de $1\,000$, c'est $10$ : ${{c}}~\%$ de $1\,000$, c'est ${{c}} \times 10 = {{c}}0$."],
               r"Que vaut $1~\%$ de $1\,000$ ?", [('c', '2..9')]),
     vrai_faux(r"Si $20~\%$ d'un nombre valent ${{v}}$, ce nombre est ${{v}} \times 20$.", False,
               [r"$20~\%$, c'est le cinquième : il faut $5$ fois $20~\%$ pour faire $100~\%$.",
                r"Le nombre est ${{v}} \times 5 = {{eval:5*v}}$, et non ${{v}} \times 20 = {{eval:20*v}}$."],
               r"Combien de fois $20~\%$ faut-il pour faire $100~\%$ ?", [('v', '6..18')])],
    specs_vf(0, False, {'p': 15, 'n': 60}) + specs_vf(1, True, {'v': 7}) + specs_vf(2, True, {'c': 3})
    + specs_vf(3, False, {'v': 8}),
    "Vrai ou faux : 15 sur 60 n'est pas 15 %, 10 % valent 7 donc le nombre est 70, 30 = 3/100 × 1 000", 'course'))

ajouter('08-M2-methode-taux-ou-quantite', modele(
    'Méthode : quel calcul pour le taux ou la quantité de départ ?', N_CP, '4-056',
    [choix(r"On connaît une part et le total. Pour trouver quel pourcentage du total représente la part, on…",
           r"divise la part par le total, puis on écrit le résultat en pourcentage",
           [r"divise le total par la part, puis on écrit le résultat en pourcentage",
            r"soustrait la part du total", r"multiplie la part par $100$"],
           [r"Le taux est la fraction du total : part ÷ total, écrite sur $100$.",
            r"Le quotient inversé dépasse toujours $100~\%$ pour une part plus petite que le total ; la soustraction"
            r" donne ce qui manque ; multiplier par $100$ oublie le total."],
           r"Essaie avec une part de $10$ sur un total de $20$ : tu connais déjà le pourcentage."),
     choix(r"$t~\%$ d'un nombre valent $v$. Pour trouver ce nombre, on calcule…",
           r"$v \div t \times 100$",
           [r"$v \times t \div 100$", r"$v \times t$", r"$v + t$"],
           [r"$1~\%$ du nombre vaut $v \div t$ ; le nombre entier, ce sont $100~\%$ : $v \div t \times 100$.",
            r"$v \times t \div 100$ calcule $t~\%$ de $v$, un nombre plus petit que $v$ ; $v \times t$ oublie que"
            r" $1~\%$ vaut $v \div t$ ; $v + t$ ajoute un pourcentage à une quantité."],
           r"Que vaut $1~\%$ du nombre ?"),
     choix(r"Dans une classe, $7$ élèves sur $25$ portent des lunettes. Pour trouver le pourcentage, on commence par"
           r" calculer…",
           r"$7 \div 25$",
           [r"$25 \div 7$", r"$25 - 7$", r"$7 \times 25$"],
           [r"Le taux est la part divisée par le total : $7 \div 25 = 0{,}28$, soit $28~\%$.",
            r"$25 \div 7$ est le quotient inversé, plus grand que $1$ ; $25 - 7$ compte les élèves sans lunettes ;"
            r" $7 \times 25$ n'a pas de sens ici."],
           r"Quelle est la part ? Quel est le total ?")],
    specs_choix(0, 'part ÷ total', ['total ÷ part', 'total − part', 'part × 100'])
    + specs_choix(1, 'v ÷ t × 100', ['v × t ÷ 100', 'v × t', 'v + t'])
    + specs_choix(2, '7 ÷ 25', ['25 ÷ 7', '25 − 7', '7 × 25']),
    "Choisir sans calculer : part ÷ total pour le taux, v ÷ t × 100 pour la quantité de départ", 'method'))

# --- A2 : quel pourcentage ? ------------------------------------------------------------------------------

A2 = '09-A2-quel-pourcentage'
A2_P = [3, 4, 5, 6, 7, 8, 9, 12, 14, 16, 18, 24, 30, 32, 36, 60, 80]
A2_T = [2, 3, 4, 5, 6, 7, 8, 9, 12, 15, 20, 25, 30, 35, 40, 45]
A2_V = [
    num_v(A2, 0, r"${{p}}$ représente $?~\%$ de ${{n}}$.",
          [case('{{eval:100*p/n}}', lambda t: Fr(100 * t['p'], t['n']), [
              garde('Quotient inversé', 'mod(10000*n,p)==0', lambda t: 10000 * t['n'] % t['p'] == 0,
                    ('{{eval:100*n/p;d}}',
                     "Quotient inversé : on divise la part, ${{p}}$, par le total, ${{n}}$, et non le contraire.",
                     lambda t: Fr(100 * t['n'], t['p'])),
                    ('{{eval:n-p}}',
                     "C'est ce qui manque à ${{p}}$ pour faire ${{n}}$ : divise plutôt ${{p}}$ par ${{n}}$.",
                     lambda t: t['n'] - t['p'])),
              ('Pas multiplié par 100', '{{eval:p/n;d}}',
               "Le quotient est juste, mais il reste à l'écrire en pourcentage : multiplie-le par $100$.",
               lambda t: Fr(t['p'], t['n'])),
              ('Part recopiée', '{{p}}',
               "${{p}}~\\%$, ce serait ${{p}}$ sur $100$. Ici, le total est ${{n}}$.",
               lambda t: t['p'])])],
          [r"On divise la part par le total : ${{p}} \div {{n}} = {{eval:p/n;d}}$.",
           r"${{eval:p/n;d}} = \dfrac{ {{eval:100*p/n}} }{100}$ : ${{p}}$ représente $" + COUL
           + r"{ {{eval:100*p/n}} }~\%$ de ${{n}}$."],
          r"Quelle fraction de ${{n}}$ est ${{p}}$ ? Écris-la avec le dénominateur $100$.",
          [('p', '|'.join(map(str, A2_P))), ('n', '20|25|40|50|200|400')],
          ['p<n', 'mod(100*p,n)==0', '100*p>n'],
          dict(p=A2_P, n=[20, 25, 40, 50, 200, 400]),
          lambda t: t['p'] < t['n'] and 100 * t['p'] % t['n'] == 0 and 100 * t['p'] > t['n'], dict(p=8, n=40)),
    num_v(A2, 1, r"$${{eval:t*m}} = \dfrac{?}{100} \times {{if:m==10|1\,000|{{n}}}}$$",
          [case('{{t}}', lambda t: t['t'], [
              garde('Quotient inversé', 'mod(1000000,t)==0', lambda t: 1000000 % t['t'] == 0,
                    ('{{eval:10000/t;d}}',
                     "Quotient inversé : on divise le résultat, ${{c}}$, par le nombre de départ, et non le contraire.",
                     lambda t: Fr(10000, t['t'])),
                    ('{{eval:n-t*m}}',
                     "On ne soustrait pas : cherche par quelle fraction de dénominateur $100$ on multiplie.",
                     lambda t: 100 * t['m'] - t['t'] * t['m'])),
              ('Pas multiplié par 100', '{{eval:t/100;d}}',
               "Ce quotient est juste, mais le dénominateur $100$ est déjà écrit : la case est $100$ fois plus"
               " grande.",
               lambda t: Fr(t['t'], 100)),
              ('Résultat multiplié par 100', '{{eval:100*t*m}}',
               "Tu as multiplié ${{c}}$ par $100$, mais il faut aussi diviser par le nombre de départ.",
               lambda t: 100 * t['t'] * t['m'])])],
          [r"$1~\%$ de ${{if:m==10|1\,000|{{n}}}}$, c'est ${{m}}$ : on cherche combien de fois ${{m}}$ il y a dans"
           r" ${{c}}$.",
           r"${{c}} \div {{m}} = " + COUL + r"{ {{t}} }$."],
          r"Que vaut $\dfrac{1}{100}$ du nombre de départ ?",
          [('t', '|'.join(map(str, A2_T))), ('m', '2|5|10'), ('n', 'eval:100*m'), ('c', 'eval:t*m')], ['t*m<100'],
          dict(t=A2_T, m=[2, 5, 10]), lambda t: t['t'] * t['m'] < 100, dict(t=8, m=10)),
]
DERIVES[(A2, 1)] = lambda t: dict(n=100 * t['m'], c=t['t'] * t['m'])
ajouter(A2, modele("Quel pourcentage d'une quantité ?", N_CP, '4-056', A2_V, specs_num(A2),
                   "Quel pourcentage de 40 représente 8 ? Compléter 30 = ?/100 × 1 000", delay=40))

# --- A3 : retrouver la quantité de départ --------------------------------------------------------------------

A3 = '10-A3-retrouver-une-quantite'
A3_Q0 = [20, 25, 40, 50, 60, 75, 80, 120]
A3_Q1 = [20, 24, 25, 28, 30, 32, 35]
A3_V = [
    num_v(A3, 0, r"${{t}}~\%$ d'un nombre valent ${{v}}$.\n\nCe nombre est $?$.",
          [case('{{q}}', lambda t: t['q'], [
              ('t % de v', '{{eval:v*t/100;d}}',
               "Tu as calculé ${{t}}~\\%$ de ${{v}}$. Ici, ${{v}}$ est déjà le résultat : on cherche le nombre de"
               " départ, plus grand.",
               lambda t: Fr(t['t'] ** 2 * t['q'], 10000)),
              ('v × t', '{{eval:v*t}}',
               "$1~\\%$ du nombre vaut ${{v}} \\div {{t}}$ : on divise par ${{t}}$, puis on multiplie par $100$.",
               lambda t: Fr(t['t'] ** 2 * t['q'], 100)),
              ('v × 100', '{{eval:v*100}}',
               "${{v}}$, ce sont ${{t}}~\\%$ du nombre, pas $1~\\%$ : divise d'abord par ${{t}}$.",
               lambda t: t['t'] * t['q'])])],
          [r"${{t}}~\%$ du nombre valent ${{v}}$, donc $1~\%$ vaut ${{v}} \div {{t}} = {{eval:q/100;d}}$.",
           r"Le nombre entier, ce sont $100~\%$ : ${{eval:q/100;d}} \times 100 = " + COUL + r"{ {{q}} }$."],
          r"Que vaut $1~\%$ de ce nombre ?",
          [('t', '4|15|35|40|60|75'), ('q', '|'.join(map(str, A3_Q0))), ('v', 'eval:t*q/100')],
          ['mod(t*q,100)==0'], dict(t=[4, 15, 35, 40, 60, 75], q=A3_Q0), lambda t: t['t'] * t['q'] % 100 == 0,
          dict(t=35, q=60)),
    num_v(A3, 1,
          r"Dans une classe, ${{n}}$ élèves viennent à vélo, soit ${{t}}~\%$ de la classe.\n\nLa classe compte $?$"
          r" élèves.",
          [case('{{q}}', lambda t: t['q'], [
              ('t % de n', '{{eval:n*t/100;d}}',
               "Tu as calculé ${{t}}~\\%$ de ${{n}}$ élèves. La classe entière compte **plus** de ${{n}}$ élèves.",
               lambda t: Fr(t['t'] ** 2 * t['q'], 10000)),
              ('n × t', '{{eval:n*t}}',
               "$1~\\%$ de la classe, c'est ${{n}} \\div {{t}}$ : on divise par ${{t}}$, puis on multiplie par"
               " $100$.",
               lambda t: Fr(t['t'] ** 2 * t['q'], 100)),
              ('n × 100', '{{eval:n*100}}',
               "${{n}}$ élèves, c'est ${{t}}~\\%$ de la classe, pas $1~\\%$ : divise d'abord par ${{t}}$.",
               lambda t: t['t'] * t['q'])])],
          [r"${{t}}~\%$ de la classe, ce sont ${{n}}$ élèves, donc $1~\%$ correspond à"
           r" ${{n}} \div {{t}} = {{eval:q/100;d}}$.",
           r"La classe entière, ce sont $100~\%$ : ${{eval:q/100;d}} \times 100 = " + COUL + r"{ {{q}} }$ élèves."],
          r"La classe entière, c'est quel pourcentage ?",
          [('t', '20|25|40|60|75|80'), ('q', '|'.join(map(str, A3_Q1))), ('n', 'eval:t*q/100')],
          ['mod(t*q,100)==0'], dict(t=[20, 25, 40, 60, 75, 80], q=A3_Q1), lambda t: t['t'] * t['q'] % 100 == 0,
          dict(t=40, q=30)),
]
DERIVES[(A3, 0)] = lambda t: dict(v=t['t'] * t['q'] // 100)
DERIVES[(A3, 1)] = lambda t: dict(n=t['t'] * t['q'] // 100)
ajouter(A3, modele('Retrouver une quantité dont on connaît un pourcentage', N_CP, '4-056', A3_V, specs_num(A3),
                   "35 % d'un nombre valent 21 : ce nombre ; 12 élèves, soit 40 % de la classe : l'effectif", delay=40))

# --- P2 : problèmes, le taux ou la quantité de départ ---------------------------------------------------------

P2 = '11-P2-probleme-prix-taux-capacite'
P2_X = [20, 40, 50, 60, 80, 90, 120, 150, 200]
P2_T1 = [12, 16, 18, 24, 32, 36, 45, 62, 64, 68]
P2_Q = [40, 50, 60, 80, 120]
P2_V = [
    num_v(P2, 0,
          r"Pendant les soldes, un manteau coûte ${{r}}~\unit{€}$ de moins : c'est une réduction de ${{t}}~\%$.\n\nAvant"
          r" les soldes, ce manteau coûtait $?~\unit{€}$.",
          [case('{{x}}', lambda t: t['x'], [
              ('t % de la réduction', '{{eval:r*t/100;d}}',
               "Tu as calculé ${{t}}~\\%$ de la réduction. Les ${{t}}~\\%$ portent sur le **prix**, qu'on cherche.",
               lambda t: Fr(t['t'] ** 2 * t['x'], 10000)),
              ('Taux ajouté', '{{eval:r+t}}',
               "On n'ajoute pas des euros et un pourcentage : ${{r}}~\\unit{€}$, ce sont ${{t}}~\\%$ du prix.",
               lambda t: Fr(t['t'] * t['x'], 100) + t['t']),
              ('Prix payé', '{{eval:x-r}}',
               "C'est le prix **après** la réduction. La question demande le prix avant les soldes.",
               lambda t: t['x'] - Fr(t['t'] * t['x'], 100))])],
          [r"${{t}}~\%$ du prix valent ${{r}}~\unit{€}$, donc $1~\%$ vaut"
           r" ${{r}} \div {{t}} = {{eval:x/100;d}}~\unit{€}$.",
           r"Le prix avant les soldes : ${{eval:x/100;d}} \times 100 = " + COUL + r"{ {{x}} }~\unit{€}$."],
          r"De quel nombre ${{r}}$ représente-t-il ${{t}}~\%$ ?",
          [('t', '10|15|20|25|30'), ('x', '|'.join(map(str, P2_X))), ('r', 'eval:t*x/100')],
          ['mod(t*x,100)==0'], dict(t=[10, 15, 20, 25, 30], x=P2_X), lambda t: t['t'] * t['x'] % 100 == 0,
          dict(t=30, x=80)),
    num_v(P2, 1,
          r"Lors d'un sondage, ${{p}}$ personnes sur ${{n}}$ ont répondu « oui ».\n\nLe « oui » représente $?~\%$ des"
          r" réponses.",
          [case('{{t}}', lambda t: t['t'], [
              garde('Quotient inversé', 'mod(1000000,t)==0', lambda t: 1000000 % t['t'] == 0,
                    ('{{eval:10000/t;d}}',
                     "Quotient inversé : on divise les « oui » par le nombre de personnes interrogées, et non le"
                     " contraire.",
                     lambda t: Fr(10000, t['t'])),
                    ('{{eval:n-p}}',
                     "C'est le nombre de personnes qui n'ont pas répondu « oui ».",
                     lambda t: t['n'] - Fr(t['t'] * t['n'], 100))),
              ('Pas multiplié par 100', '{{eval:t/100;d}}',
               "Le quotient est juste, mais il reste à l'écrire en pourcentage : multiplie-le par $100$.",
               lambda t: Fr(t['t'], 100)),
              ('Nombre de « oui » recopié', '{{p}}',
               "${{p}}$ est un nombre de personnes sur ${{n}}$, pas sur $100$ : ce n'est pas un pourcentage.",
               lambda t: Fr(t['t'] * t['n'], 100))])],
          [r"On divise les « oui » par le total : ${{p}} \div {{n}} = {{eval:t/100;d}}$.",
           r"${{eval:t/100;d}} = \dfrac{ {{t}} }{100}$ : le « oui » représente $" + COUL + r"{ {{t}} }~\%$ des réponses."],
          r"Quelle fraction des personnes interrogées a répondu « oui » ?",
          [('t', '|'.join(map(str, P2_T1))), ('n', '200|250|400|500'), ('p', 'eval:t*n/100')],
          ['mod(t*n,100)==0'], dict(t=P2_T1, n=[200, 250, 400, 500]), lambda t: t['t'] * t['n'] % 100 == 0,
          dict(t=64, n=250)),
    num_v(P2, 2,
          r"Un réservoir rempli à ${{t}}~\%$ contient ${{v}}~\unit{L}$.\n\nPlein, il contient $?~\unit{L}$.",
          [case('{{q}}', lambda t: t['q'], [
              ('t % de v', '{{eval:v*t/100;d}}',
               "Tu as calculé ${{t}}~\\%$ de ${{v}}~\\unit{L}$. Plein, le réservoir contient **plus** de"
               " ${{v}}~\\unit{L}$.",
               lambda t: Fr(t['t'] ** 2 * t['q'], 10000)),
              ('v × t', '{{eval:v*t}}',
               "$1~\\%$ de la capacité, c'est ${{v}} \\div {{t}}$ : on divise par ${{t}}$, puis on multiplie par"
               " $100$.",
               lambda t: Fr(t['t'] ** 2 * t['q'], 100)),
              ('Ce qui manque', '{{eval:q-v}}',
               "C'est ce qui **manque** pour le remplir. La question demande tout ce qu'il contient quand il est"
               " plein.",
               lambda t: t['q'] - Fr(t['t'] * t['q'], 100))])],
          [r"${{t}}~\%$ de la capacité, ce sont ${{v}}~\unit{L}$, donc $1~\%$ vaut"
           r" ${{v}} \div {{t}} = {{eval:q/100;d}}~\unit{L}$.",
           r"Plein, c'est $100~\%$ : ${{eval:q/100;d}} \times 100 = " + COUL + r"{ {{q}} }~\unit{L}$."],
          r"Un réservoir plein, c'est quel pourcentage de sa capacité ?",
          [('t', '15|20|30|35|60|70|75'), ('q', '|'.join(map(str, P2_Q))), ('v', 'eval:t*q/100')],
          ['mod(t*q,100)==0'], dict(t=[15, 20, 30, 35, 60, 70, 75], q=P2_Q), lambda t: t['t'] * t['q'] % 100 == 0,
          dict(t=35, q=60)),
]
DERIVES[(P2, 0)] = lambda t: dict(r=t['t'] * t['x'] // 100)
DERIVES[(P2, 1)] = lambda t: dict(p=t['t'] * t['n'] // 100)
DERIVES[(P2, 2)] = lambda t: dict(v=t['t'] * t['q'] // 100)
ajouter(P2, modele('Problème : retrouver un prix, un taux ou une capacité', N_CP, '4-056', P2_V, specs_num(P2),
                   "Le prix avant les soldes, le taux de « oui » d'un sondage, la capacité d'un réservoir", delay=60))

# =============================================================================================
# Partie 2 : le coefficient multiplicateur (4-057, 4-058, 4-080)
# =============================================================================================

ajouter('12-C5-carte-coefficient-multiplicateur', modele(
    'Cours : le coefficient multiplicateur', N_VP, '4-058',
    [carte_v(r"Qu'est-ce que le coefficient multiplicateur d'une évolution ? Comment passe-t-on du taux au coefficient ?",
             [r"C'est le nombre par lequel on **multiplie** la valeur de départ pour obtenir la valeur d'arrivée :"
              r" valeur d'arrivée ÷ valeur de départ.",
              r"Augmenter de $t~\%$, c'est multiplier par $1 + \dfrac{t}{100}$ : $+ 20~\%$, c'est $\times~1{,}2$."
              r" Diminuer de $t~\%$, c'est multiplier par $1 - \dfrac{t}{100}$ : $- 20~\%$, c'est $\times~0{,}8$.",
              r"Coefficient plus grand que $1$ : hausse. Coefficient plus petit que $1$ : baisse.",
              r"Pour lire le taux, on compare à $1$ : $\times~1{,}07$, c'est $+ 7~\%$ ; $\times~0{,}65$, c'est"
              r" $- 35~\%$, car $1 - 0{,}65 = 0{,}35$."],
             r"Après une baisse de $20~\%$, quel pourcentage du prix reste-t-il ?")],
    [], "Carte de cours : définition du coefficient multiplicateur, hausse et baisse de t %, lire le taux", 'course',
    carte=True, delay=30))

ajouter('13-C6-vrai-faux-coefficient-multiplicateur', modele(
    'Cours : vrai ou faux sur le coefficient multiplicateur', N_VP, '4-058',
    [vrai_faux(r"Augmenter un prix de ${{t}}~\%$, c'est le multiplier par $1{,}{{t}}$.", True,
               [r"On garde $100~\%$ du prix et on ajoute ${{t}}~\%$ : $1 + \dfrac{ {{t}} }{100} = 1{,}{{t}}$."],
               r"Après la hausse, quel pourcentage de l'ancien prix paie-t-on ?", [('t', '15|25|35|45')]),
     vrai_faux(r"Diminuer un prix de ${{t}}~\%$, c'est le multiplier par ${{eval:t/100;d}}$.", False,
               [r"Il reste $100 - {{t}} = {{eval:100-t}}~\%$ du prix : on multiplie par ${{eval:1-t/100;d}}$.",
                r"Multiplier par ${{eval:t/100;d}}$ donne la **réduction**, pas le nouveau prix."],
               r"Après la baisse, quel pourcentage de l'ancien prix reste-t-il ?", [('t', '15|20|25|30|35|40')]),
     vrai_faux(r"Multiplier une quantité par $0{,}{{eval:100-t}}$, c'est la diminuer de ${{t}}~\%$.", True,
               [r"$1 - 0{,}{{eval:100-t}} = 0{,}0{{t}}$, soit ${{t}}~\%$ de moins.",
                r"Le coefficient est plus petit que $1$ : c'est bien une baisse."],
               r"Quel pourcentage de la quantité reste-t-il ?", [('t', '2..9')]),
     vrai_faux(r"Un prix passe de ${{a}}~\unit{€}$ à ${{eval:a+10}}~\unit{€}$ : le coefficient multiplicateur est $10$.",
               False,
               [r"$10~\unit{€}$, c'est l'**écart** entre les deux prix.",
                r"Le coefficient multiplicateur est ${{eval:a+10}} \div {{a}} = {{eval:(a+10)/a;d}}$ :"
                r" ${{a}} \times {{eval:(a+10)/a;d}} = {{eval:a+10}}$."],
               r"Que trouve-t-on en multipliant ${{a}}$ par $10$ ?", [('a', '20|40|50')])],
    specs_vf(0, True, {'t': 25}) + specs_vf(1, False, {'t': 30}) + specs_vf(2, True, {'t': 5})
    + specs_vf(3, False, {'a': 50}),
    "Vrai ou faux : + 25 % est × 1,25, − 30 % n'est pas × 0,3, × 0,95 est − 5 %, écart et coefficient", 'course'))

ajouter('14-M3-methode-taux-et-coefficient', modele(
    'Méthode : du taux au coefficient et du coefficient au taux', N_VP, '4-057',
    [choix(r"Pour trouver le coefficient multiplicateur d'une hausse de $t~\%$, on calcule…",
           r"$1 + \dfrac{t}{100}$",
           [r"$\dfrac{t}{100}$", r"$1 + t$", r"$t \times 100$"],
           [r"On garde la quantité entière ($100~\%$, soit $1$) et on ajoute $\dfrac{t}{100}$.",
            r"$\dfrac{t}{100}$ donne seulement l'augmentation ; $1 + t$ oublie de diviser le taux par $100$ ;"
            r" $t \times 100$ multiplie au lieu de diviser."],
           r"Après une hausse, le coefficient est-il plus petit ou plus grand que $1$ ?"),
     choix(r"Pour savoir si un coefficient multiplicateur traduit une hausse ou une baisse, on le compare à…",
           r"$1$",
           [r"$0$", r"$100$", r"$0{,}5$"],
           [r"Multiplier par $1$ ne change rien. Plus grand que $1$, le coefficient augmente la quantité ; plus petit"
            r" que $1$, il la diminue.",
            r"Un coefficient n'est jamais négatif, donc le comparer à $0$ n'apprend rien ; $100$ est le nombre des"
            r" pourcentages ; $0{,}5$ et $0{,}8$ sont tous deux des baisses."],
           r"Par quel nombre multiplie-t-on une quantité qui ne change pas ?"),
     choix(r"Une quantité est multipliée par ${{eval:k/100;d}}$. Pour trouver le taux de la baisse, on…",
           r"calcule $1 - {{eval:k/100;d}}$, puis on écrit le résultat en pourcentage",
           [r"écrit ${{eval:k/100;d}}$ en pourcentage",
            r"calcule $1 + {{eval:k/100;d}}$, puis on écrit le résultat en pourcentage",
            r"divise ${{eval:k/100;d}}$ par $100$"],
           [r"Il reste ${{k}}~\%$ de la quantité : la baisse est ce qui manque pour faire $1$, c'est-à-dire $100~\%$.",
            r"${{k}}~\%$, c'est ce qui **reste**, pas la baisse ; ajouter $1$ sert pour une hausse ; diviser par $100$"
            r" ne donne pas un taux."],
           r"Quel pourcentage de la quantité reste-t-il après la baisse ?", [('k', '65|72|85|92')])],
    specs_choix(0, '1 + t/100', ['t/100', '1 + t', 't × 100']) + specs_choix(1, '1', ['0', '100', '0,5'])
    + specs_choix(2, '1 − k', ['k lu comme le taux', '1 + k', 'k ÷ 100'], {'k': 65}),
    "Choisir sans calculer : le coefficient d'une hausse, comparer à 1, le taux d'une baisse", 'method'))

M4 = '15-M4-methode-evolution-coefficient'
M4_V = [
    ranger(r"Un prix de ${{p}}~\unit{€}$ baisse de ${{t}}~\%$. Range les étapes du calcul du nouveau prix.",
           [r"On écrit le taux en écriture décimale : ${{t}}~\% = {{eval:t/100;d}}$.",
            r"On calcule le coefficient multiplicateur : $1 - {{eval:t/100;d}} = {{eval:1-t/100;d}}$.",
            r"On multiplie l'ancien prix par ce coefficient : ${{p}} \times {{eval:1-t/100;d}} ="
            r" {{eval:p*(100-t)/100;d}}$.",
            r"On conclut : le nouveau prix est ${{eval:p*(100-t)/100;d}}~\unit{€}$."],
           [r"Le taux d'abord, puis le coefficient, puis une seule multiplication.",
            r"Le coefficient est plus petit que $1$ : le nouveau prix est plus petit que l'ancien, comme prévu."],
           r"De quoi as-tu besoin pour trouver le coefficient ?",
           [('p', '40|60|80|120'), ('t', '15|20|25|30|35')]),
    choix(r"Un prix passe de ${{a}}~\unit{€}$ à ${{b}}~\unit{€}$. Pour trouver le coefficient multiplicateur, puis le"
          r" pourcentage d'évolution, on commence par calculer…",
          r"${{b}} \div {{a}}$",
          [r"${{b}} - {{a}}$, qui est le pourcentage", r"${{a}} \div {{b}}$", r"${{a}} \times {{b}}$"],
          [r"Le coefficient multiplicateur est la valeur d'**arrivée** divisée par la valeur de **départ** :"
           r" ${{b}} \div {{a}} = {{eval:b/a;d}}$. On le compare ensuite à $1$ pour lire le taux.",
           r"${{b}} - {{a}}$ est un écart en euros, pas un pourcentage ; ${{a}} \div {{b}}$ revient de l'arrivée au"
           r" départ ; le produit des deux prix n'a pas de sens."],
          r"Par quel nombre faut-il multiplier ${{a}}$ pour obtenir ${{b}}$ ?",
          [('a', '40|50|80'), ('h', '4|8|12'), ('b', 'eval:a+h')]),
]
ORDRES_M4 = {0: ({'p': 80, 't': 25}, ['3', '0', '1', '2'])}
ajouter(M4, modele('Méthode : calculer une évolution avec le coefficient', N_VP, '4-080', M4_V,
                   specs_choix(1, 'arrivée ÷ départ', ["l'écart lu comme un pourcentage", 'départ ÷ arrivée',
                                                       'le produit'], {'a': 50, 'h': 8}),
                   "Ranger les étapes d'une baisse de t % ; le premier calcul pour retrouver un taux", 'method'))

# --- P3 : TVA, population, soldes, salaire --------------------------------------------------------------------

P3 = '16-P3-probleme-tva-population-soldes-salaire'
P3_X = [15, 25, 35, 40, 45, 50, 60, 75, 80, 120, 150, 250]
P3_N = [240, 280, 320, 360, 400, 440, 480, 520, 560, 600, 640, 680, 720, 760]
P3_V = [
    num_v(P3, 0,
          r"Un outil coûte ${{x}}~\unit{€}$ hors taxes. On ajoute la TVA, qui est de $20~\%$.\n\nLe prix, taxe comprise,"
          r" est de $?~\unit{€}$.",
          [case('{{eval:12*x/10}}', lambda t: Fr(12 * t['x'], 10), [
              ('Montant de la TVA seul', '{{eval:2*x/10}}',
               "C'est le montant de la **TVA** seule : il faut l'ajouter au prix hors taxes.",
               lambda t: Fr(2 * t['x'], 10)),
              ('20 € ajoutés', '{{eval:x+20}}',
               "$20~\\%$, ce ne sont pas $20~\\unit{€}$ : la taxe dépend du prix.",
               lambda t: t['x'] + 20),
              ('Baisse de 20 %', '{{eval:8*x/10}}',
               "Tu as calculé une **baisse** de $20~\\%$. La TVA s'ajoute : le prix augmente.",
               lambda t: Fr(8 * t['x'], 10))])],
          [r"Augmenter de $20~\%$, c'est multiplier par $1 + \dfrac{20}{100} = 1{,}2$.",
           r"${{x}} \times 1{,}2 = " + COUL + r"{ {{eval:12*x/10}} }~\unit{€}$."],
          r"Par quel nombre multiplie-t-on pour augmenter de $20~\%$ ?",
          [('x', '|'.join(map(str, P3_X)))], [], dict(x=P3_X), lambda t: True, dict(x=45)),
    num_v(P3, 1,
          r"Un village compte ${{n}}$ habitants. En un an, sa population augmente de $2{,}5~\%$.\n\nIl compte alors $?$"
          r" habitants.",
          [case('{{eval:1025*n/1000}}', lambda t: Fr(1025 * t['n'], 1000), [
              ('Virgule mal placée', '{{eval:125*n/100}}',
               "$2{,}5~\\%$, c'est $0{,}025$ : le coefficient est $1{,}025$, et non $1{,}25$.",
               lambda t: Fr(125 * t['n'], 100)),
              ('Taux ajouté', '{{eval:n+5/2;d}}',
               "$2{,}5~\\%$, ce ne sont pas $2{,}5$ habitants : l'augmentation dépend de la population.",
               lambda t: t['n'] + Fr(5, 2)),
              ('Augmentation seule', '{{eval:25*n/1000}}',
               "C'est le nombre d'habitants **en plus** : ajoute-le à la population de départ.",
               lambda t: Fr(25 * t['n'], 1000))])],
          [r"Augmenter de $2{,}5~\%$, c'est multiplier par $1 + 0{,}025 = 1{,}025$.",
           r"${{n}} \times 1{,}025 = " + COUL + r"{ {{eval:1025*n/1000}} }$ habitants."],
          r"Écris d'abord $2{,}5~\%$ en écriture décimale.",
          [('n', '|'.join(map(str, P3_N)))], [], dict(n=P3_N), lambda t: True, dict(n=480)),
    choix_tire(r"Un pull coûte ${{p}}~\unit{€}$. Offre A : $20~\%$ de réduction. Offre B : $15~\unit{€}$ de réduction."
               r"\n\nL'offre qui donne le prix le plus bas est…",
               ["l'offre A", "l'offre B", 'ni A ni B : les deux prix sont égaux'],
               [r"Offre A : ${{p}} \times 0{,}8 = {{eval:8*p/10}}~\unit{€}$. Offre B :"
                r" ${{p}} - 15 = {{eval:p-15}}~\unit{€}$.",
                r"{{if:k==0|L'offre A est la moins chère.|}}{{if:k==1|L'offre B est la moins chère.|}}"
                r"{{if:k==2|Les deux prix sont égaux.|}}"],
               r"Combien d'euros font $20~\%$ du prix du pull ?",
               [('k', '0..2'), ('d', '10|15|25|30'),
                ('p', 'eval:75+d*((k-1)*(k-2)/2-k*(2-k))')]),
    num_v(P3, 3,
          r"Un salaire de $1\,{{h}}00~\unit{€}$ augmente de $3~\%$.\n\nLe nouveau salaire est de $?~\unit{€}$.",
          [case('{{eval:1030+103*h}}', lambda t: 1030 + 103 * t['h'], [
              ('Virgule mal placée', '{{eval:1300+130*h}}',
               "$3~\\%$, c'est $0{,}03$ : le coefficient est $1{,}03$, et non $1{,}3$.",
               lambda t: 1300 + 130 * t['h']),
              ('3 € ajoutés', '{{eval:1003+100*h}}',
               "$3~\\%$, ce ne sont pas $3~\\unit{€}$ : l'augmentation dépend du salaire.",
               lambda t: 1003 + 100 * t['h']),
              ('Augmentation seule', '{{eval:30+3*h}}',
               "C'est l'**augmentation** seule : ajoute-la au salaire de départ.",
               lambda t: 30 + 3 * t['h'])])],
          [r"Augmenter de $3~\%$, c'est multiplier par $1 + 0{,}03 = 1{,}03$.",
           r"$1\,{{h}}00 \times 1{,}03 = " + COUL + r"{1\,{{eval:30+103*h}} }~\unit{€}$."],
          r"Par quel nombre multiplie-t-on pour augmenter de $3~\%$ ?",
          [('h', '4..9')], [], dict(h=R(4, 9)), lambda t: True, dict(h=5)),
]
ajouter(P3, modele('Problème : TVA, population, soldes et salaire', N_VP, '4-057', P3_V,
                   sorted(specs_num(P3)
                          + specs_choix(2, "l'offre A (105 €)", ["l'offre B", 'égaux'], {'k': 0, 'd': 30})
                          + specs_choix(2, "l'offre B (45 €)", ["l'offre A", 'égaux'], {'k': 1, 'd': 30}, bonne='1')
                          + specs_choix(2, 'égaux (75 €)', ["l'offre A", "l'offre B"], {'k': 2, 'd': 30}, bonne='2'),
                          key=lambda s: s['variationIndex']),
                   "Prix avec TVA, population qui augmente de 2,5 %, − 20 % ou − 15 €, salaire augmenté de 3 %",
                   delay=60))


# =============================================================================================
# Étapes à ranger : ordre affiché (relevé par ranger-attendus.ts, sous les variables des specs)
# =============================================================================================

ORDRES = {M4: ORDRES_M4}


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
                    if not c['frac'] and ((v * 10000).denominator != 1 or (v >= 10000 and (nom, vi) not in GRANDS)):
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
