"""Écrit les 9 modèles neufs du chantier series-1gen-ajustement (1re générale, « Prévoir à partir de
données : l'ajustement affine ») dans scripts/questions/1gen-series-ajustement/.

Phase 0 : docs/wip/series-1gen-ajustement-progress.md, section « Lot des modèles : phase 0 »
(C1 à C5, M1, M2, P1, P2), validée par David le 2026-12-15 ; contenu : la composition validée,
docs/wip/questions/series-1gen-ajustement-composition.py.

Formes : comme le lot series-1gen-lineaire (vrai/faux `melanger: non` ; choix simple, bonne
proposition en premier ; étapes à ranger, places des specs relevées par
scripts/questions/ranger-attendus.ts ; carte de cours). P1, P2 : trois erreurs prévues par case
d'écriture, vérifiées sur tous les tirages par la fonction `verifier` ci-dessous (aucune n'égale la
bonne réponse, deux erreurs d'une case jamais égales). Aucune variable `e` (Euler). Données fictives.

Usage : python3 docs/wip/questions/series-1gen-ajustement.py scripts/questions/1gen-series-ajustement
"""
import itertools
import json
import os
import sys
from fractions import Fraction as Fr

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'

PRIM = r'\textcolor{{{color:primary.0}}}'


def p(x):
    """Formule mise en couleur, entre dollars."""
    return '$' + PRIM + '{' + x + '}$'


def PRIM_T(mots):
    """Mots mis en couleur : \\textcolor toujours entre dollars."""
    return '$' + PRIM + r'{\text{' + mots + '}}$'


# ---------------------------------------------------------------------------------------------
# Briques (comme series-1gen-lineaire.py)
# ---------------------------------------------------------------------------------------------


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def spec(desc, vi, answers, status, variables=None, message=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def modele(title, noeud, point, level, variations, specs, description, delay=30, cours=True,
           options=None):
    opts = {}
    if cours:
        opts['courseQuestion'] = True
    if options:
        opts.update(options)
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['1_GEN'], 'level': level, 'delay': delay,
         'status': 'draft'}
    if opts:
        m['options'] = opts
    m.update({'shared': {}, 'variations': variations, 'testSpecs': specs})
    return m


def choix(enonce, bonne, autres, steps, hint, variables=None, conditions=None):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': variables or [],
            'conditions': conditions or [], 'blanks': [{'expectedAnswer': '0'}],
            'correction': {'steps': steps}, 'hint': hint}


def vrai_faux(affirmation, vrai, steps, hint, variables=None):
    return {'statement': affirmation + VRAI_FAUX, 'variables': variables or [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]}, 'hint': hint}


def ranger(enonce, etapes, steps, hint):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


def variation(statement, variables, blanks, steps, hint, conditions=None):
    return {'statement': statement, 'variables': variables, 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs, **extra):
    c = {'expectedAnswer': attendue}
    c.update(extra)
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai, variables=None):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct', variables),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect', variables)]


def specs_ranger(vi, juste):
    """`juste` = places dans l'ordre affiché (ranger-attendus.ts)."""
    faux_un = list(juste)
    faux_un[1], faux_un[2] = faux_un[2], faux_un[1]
    out = [spec('Étapes dans l\'ordre', vi, juste, 'correct'),
           spec('Erreur : deuxième et troisième étapes échangées', vi, faux_un, 'incorrect')]
    affiche = [str(k) for k in range(len(juste))]
    if affiche != juste:
        out.append(spec('Erreur : ordre affiché recopié', vi, affiche, 'incorrect'))
    return out


def sauts(x):
    """Les chaînes brutes r"…" gardent « \\n\\n » littéral : on le change en saut de ligne."""
    if isinstance(x, str):
        return x.replace('\\n\\n', '\n\n')
    if isinstance(x, list):
        return [sauts(y) for y in x]
    if isinstance(x, dict):
        return {k: sauts(v) for k, v in x.items()}
    return x


def verifier(nom, domaines, conditions, juste, erreurs):
    """Parcourt tous les tirages : aucune erreur n'égale la bonne réponse, deux erreurs d'une case
    jamais égales."""
    noms = list(domaines)
    n = 0
    for valeurs in itertools.product(*(domaines[k] for k in noms)):
        v = {k: Fr(x) for k, x in zip(noms, valeurs)}
        if not all(c(v) for c in conditions):
            continue
        n += 1
        j = juste(v)
        vals = [f(v) for f in erreurs]
        if j in vals:
            raise SystemExit(f'{nom} : une erreur égale la bonne réponse pour {v}')
        if len(set(vals)) < len(vals):
            raise SystemExit(f'{nom} : deux erreurs égales pour {v} : {vals}')
    if n == 0:
        raise SystemExit(f'{nom} : aucun tirage')
    print(f'{nom} : {n} tirages vérifiés')


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# Places des étapes à ranger dans l'ordre AFFICHÉ, relevées par scripts/questions/ranger-attendus.ts
# (tirage fixe des specs).
ORDRES = json.loads('{"M2-0":["4","0","1","2","3"],"M2-1":["4","0","1","2","3"]}')


def ordre(cle, n):
    return ORDRES.get(cle, [str(k) for k in range(n)])


N_TC = 'Statistiques > Tableaux croisés'
N_EFF = "Statistiques > Tableaux croisés > tableau croisé d'effectifs"
N_FREQ = 'Statistiques > Tableaux croisés > fréquences marginales et conditionnelles'
N_AJ = 'Statistiques > Statistique à deux variables > ajustement affine'

R = lambda a, b: list(range(a, b + 1))  # noqa: E731

TABLEAU_LYCEE = ("```tableau-croise\nlignes: Filles ; Garçons\ncolonnes: Externe ; Interne\n"
                 "Filles = {{fx}} ; {{fi}}\nGarçons = {{gx}} ; {{gi}}\ncoin: Sexe \\ Régime\n```")

# =============================================================================================
# Tableaux croisés › tableau croisé d'effectifs
# =============================================================================================

# --- C1 : tableau croisé, vrai ou faux (1GEN-001) ---------------------------------------------

H_C1 = "Une case croise une ligne et une colonne ; les totaux sont au bord du tableau."
VARS_C1 = [var('fx', '20..60'), var('fi', '5..30'), var('gx', '20..60'), var('gi', '5..30')]
VS_C1 = {'fx': 42, 'fi': 18, 'gx': 35, 'gi': 25}
items_c1 = [
    (r"Le tableau croisé ci-dessous répartit les élèves d'un lycée selon leur sexe et leur"
     r" régime.\n\n" + TABLEAU_LYCEE + r"\n\nVrai ou faux : le nombre ${{fi}}$ compte les élèves"
     r" qui sont à la fois des filles et des internes.", True,
     [r"Une case croise une ligne et une colonne : ${{fi}}$ compte les élèves qui ont "
      + PRIM_T('les deux modalités') + r", fille et interne."]),
    (r"Le tableau croisé ci-dessous répartit les élèves d'un lycée selon leur sexe et leur"
     r" régime.\n\n" + TABLEAU_LYCEE + r"\n\nVrai ou faux : le total de la ligne « Filles »,"
     r" ${{eval:fx+fi}}$, est la somme des cases de cette ligne.", True,
     [r"${{fx}}+{{fi}}=" + '{{eval:fx+fi}}' + r"$ : le total d'une ligne est la "
      + PRIM_T('somme de ses cases') + r". C'est l'effectif des filles, une marge du tableau."]),
    (r"Le tableau croisé ci-dessous répartit les élèves d'un lycée selon leur sexe et leur"
     r" régime.\n\n" + TABLEAU_LYCEE + r"\n\nVrai ou faux : l'effectif total du lycée est le total"
     r" des filles plus le total des internes, ${{eval:fx+fi}}+{{eval:fi+gi}}$.", False,
     [r"Les filles internes seraient comptées deux fois. L'effectif total est le total des filles"
      r" plus le " + PRIM_T('total des garçons') + r" : ${{eval:fx+fi}}+{{eval:gx+gi}}="
      r"{{eval:fx+fi+gx+gi}}$."]),
    (r"Le tableau croisé ci-dessous répartit les élèves d'un lycée selon leur sexe et leur"
     r" régime.\n\n" + TABLEAU_LYCEE + r"\n\nVrai ou faux : la somme des totaux des lignes est"
     r" égale à la somme des totaux des colonnes.", True,
     [r"Les deux sommes comptent chaque élève une fois : elles valent toutes deux "
      + PRIM_T("l'effectif total") + r", ${{eval:fx+fi+gx+gi}}$."]),
]
V_C1, S_C1 = [], []
for k, (aff, vrai, steps) in enumerate(items_c1):
    V_C1.append(vrai_faux(aff, vrai, steps, H_C1, VARS_C1))
    S_C1 += specs_vf(k, vrai, VS_C1)
ajouter('C1-cours-tableau-croise-vrai-faux', modele(
    'Cours : tableau croisé, vrai ou faux', N_EFF, '1GEN-001', 1, V_C1, S_C1,
    "Vrai ou faux sur un tableau croisé sexe × régime : ce que compte une case, le total d'une"
    " ligne, l'effectif total (piège : total d'une ligne + total d'une colonne), somme des marges"))

# =============================================================================================
# Tableaux croisés › fréquences marginales et conditionnelles
# =============================================================================================

# --- C2 : fréquence marginale ou conditionnelle ? (1GEN-001) ---------------------------------

H_C2 = "Cherche la population de référence : tout le lycée, ou seulement une partie (« parmi… »)."
O_MARG = 'une fréquence marginale, sur tout le lycée'
O_COND_I = 'une fréquence conditionnelle, parmi les internes'
O_COND_F = 'une fréquence conditionnelle, parmi les filles'
O_CASE = "la fréquence d'une case du tableau, sur tout le lycée"
E_C2 = r"Dans un lycée, on lit : « {phrase} ». Complète : ce pourcentage est ?"
V_C2 = [
    choix(E_C2.format(phrase=r"${{p}}\,\%$ des élèves sont internes"), O_MARG,
          [O_COND_I, O_COND_F, O_CASE],
          [r"La population de référence est " + PRIM_T('tout le lycée') + r", et on ne regarde"
           r" qu'un caractère, le régime : c'est une fréquence marginale.",
           r"Une fréquence conditionnelle se lit « parmi… » : la population de référence est une"
           r" partie du lycée."], H_C2, [var('p', '10..45')]),
    choix(E_C2.format(phrase=r"parmi les internes, ${{p}}\,\%$ sont des filles"), O_COND_I,
          [O_COND_F, O_MARG, O_CASE],
          [r"« Parmi les internes » : la population de référence est " + PRIM_T('les internes')
           + r". C'est la fréquence des filles sachant que l'élève est interne.",
           r"Piège : « parmi les filles » serait la part des internes chez les filles, une autre"
           r" fréquence."], H_C2, [var('p', '30..70')]),
    choix(E_C2.format(phrase=r"${{p}}\,\%$ des filles sont internes"), O_COND_F,
          [O_COND_I, O_MARG, O_CASE],
          [r"« ${{p}}\,\%$ des filles » : la population de référence est " + PRIM_T('les filles')
           + r". C'est la fréquence des internes parmi les filles.",
           r"Piège : ce n'est pas la part des filles parmi les internes, on a divisé par le"
           r" nombre de filles."], H_C2, [var('p', '10..45')]),
    choix(E_C2.format(phrase=r"${{p}}\,\%$ des élèves sont des filles internes"), O_CASE,
          [O_MARG, O_COND_I, O_COND_F],
          [r"On divise le nombre de filles internes, une " + PRIM_T('case du tableau')
           + r", par l'effectif total du lycée.",
           r"Ce n'est pas une marge (deux caractères à la fois), ni une fréquence"
           r" conditionnelle (aucun « parmi »)."], H_C2, [var('p', '5..25')]),
]
S_C2 = (specs_choix(0, 'Marginale', ['conditionnelle (internes)', 'conditionnelle (filles)',
                                     'case'], {'p': 30})
        + specs_choix(1, 'Parmi les internes', ['parmi les filles', 'marginale', 'case'],
                      {'p': 45})
        + specs_choix(2, 'Parmi les filles', ['parmi les internes', 'marginale', 'case'],
                      {'p': 20})
        + specs_choix(3, 'Case', ['marginale', 'conditionnelle (internes)',
                                  'conditionnelle (filles)'], {'p': 12}))
ajouter('C2-cours-frequence-marginale-ou-conditionnelle', modele(
    'Cours : fréquence marginale ou conditionnelle ?', N_FREQ, '1GEN-001', 1, V_C2, S_C2,
    "Choix : une phrase de pourcentage (« des élèves », « parmi les internes », « des filles »,"
    " « des élèves sont des filles internes ») → marginale, conditionnelle (population de"
    " référence), fréquence d'une case"))

# --- M1 : quelle fréquence pour comparer deux groupes ? (1GEN-001) ---------------------------

H_M1 = "Deux groupes qui n'ont pas le même effectif se comparent en proportions, chacun dans son groupe."
V_M1 = [
    choix(r"Dans un lycée, on veut savoir si les filles viennent plus souvent à vélo que les"
          r" garçons. On a le tableau croisé sexe × moyen de transport. Complète : on compare ?",
          r"la part des cyclistes parmi les filles et la part des cyclistes parmi les garçons",
          [r"le nombre de filles et le nombre de garçons qui viennent à vélo",
           r"le nombre de filles cyclistes divisé par l'effectif total du lycée, et de même pour"
           r" les garçons",
           r"la part des filles parmi les cyclistes et la part des garçons parmi les cyclistes"],
          [r"Les filles et les garçons ne sont pas aussi nombreux : on compare des "
           + PRIM_T('fréquences conditionnelles') + r", chacune dans son groupe (parmi les filles,"
           r" parmi les garçons).",
           r"Comparer les effectifs avantage le groupe le plus nombreux ; diviser par l'effectif"
           r" total aussi ; la part des filles parmi les cyclistes répond à une autre question."],
          H_M1),
    choix(r"Lors d'une épidémie, on veut savoir si les personnes vaccinées tombent moins souvent"
          r" malades que les autres. On a le tableau croisé vaccination × maladie. Complète : on"
          r" compare ?",
          r"la part des malades parmi les vaccinés et la part des malades parmi les non vaccinés",
          [r"le nombre de malades vaccinés et le nombre de malades non vaccinés",
           r"le nombre de malades vaccinés divisé par l'effectif total, et de même pour les non"
           r" vaccinés",
           r"la part des vaccinés parmi les malades et la part des non vaccinés parmi les malades"],
          [r"Vaccinés et non vaccinés ne sont pas aussi nombreux : on compare la part des malades "
           + PRIM_T('dans chaque groupe') + r".",
           r"S'il y a beaucoup plus de vaccinés, il peut y avoir plus de malades vaccinés alors"
           r" que le vaccin protège : les effectifs trompent. La part des vaccinés parmi les"
           r" malades dépend surtout du nombre de vaccinés."], H_M1),
    choix(r"Six mois après la fin de leurs études, on veut savoir si les diplômés ont plus"
          r" souvent un emploi que les non-diplômés. On a le tableau croisé diplôme × emploi."
          r" Complète : on compare ?",
          r"la part des personnes en emploi parmi les diplômés et parmi les non-diplômés",
          [r"le nombre de diplômés en emploi et le nombre de non-diplômés en emploi",
           r"le nombre de diplômés en emploi divisé par l'effectif total, et de même pour les"
           r" non-diplômés",
           r"la part des diplômés parmi les personnes en emploi et celle des non-diplômés"],
          [r"On compare l'emploi " + PRIM_T('dans chaque groupe') + r" : la fréquence de l'emploi"
           r" parmi les diplômés, puis parmi les non-diplômés.",
           r"Les effectifs, ou la part de chaque groupe parmi les personnes en emploi, dépendent"
           r" de la taille des groupes."], H_M1),
]
S_M1 = []
for vi in range(3):
    S_M1 += specs_choix(vi, 'Fréquences conditionnelles', ['effectifs', 'sur l\'effectif total',
                                                           'conditionnement inversé'])
ajouter('M1-methode-quelle-frequence-pour-comparer', modele(
    'Méthode : quelle fréquence pour comparer deux groupes ?', N_FREQ, '1GEN-001', 1, V_M1, S_M1,
    "Choix de la démarche, sans calcul : comparer deux groupes par les fréquences conditionnelles"
    " (vélo selon le sexe, maladie selon la vaccination, emploi selon le diplôme) ; pièges :"
    " effectifs, effectif total, conditionnement inversé", delay=60))

# =============================================================================================
# Tableaux croisés : comparer deux groupes
# =============================================================================================

# --- C3 : comparer deux groupes, vrai ou faux (1GEN-001) -------------------------------------

H_C3 = "Comparer deux groupes de tailles différentes, c'est comparer des proportions."
items_c3 = [
    (r"Vrai ou faux : pour comparer deux groupes qui n'ont pas le même effectif, on compare des"
     r" proportions, calculées chacune dans son groupe.", True,
     [r"Les effectifs avantagent le groupe le plus nombreux : on compare des "
      + PRIM_T('proportions') + r", par exemple des pourcentages."], None, None),
    (r"Dans un lycée, ${{f}}$ filles et ${{g}}$ garçons viennent à vélo. Vrai ou faux : les filles"
     r" viennent donc plus souvent à vélo que les garçons.", False,
     [r"On ne sait pas combien il y a de filles et de garçons. S'il y a beaucoup plus de filles,"
      r" leur " + PRIM_T('proportion') + r" de cyclistes peut être plus petite."],
     [var('f', '40..80'), var('g', '15..35')], {'f': 60, 'g': 25}),
    (r"Vrai ou faux : un diagramme circulaire montre la part de chaque modalité dans le groupe"
     r" représenté.", True,
     [r"L'angle de chaque secteur est proportionnel à l'effectif : le diagramme montre des "
      + PRIM_T('parts') + r". Deux diagrammes circulaires comparent donc deux groupes en"
      r" proportions."], None, None),
    (r"Vrai ou faux : si ${{p}}\,\%$ des filles et ${{q}}\,\%$ des garçons font du sport, alors"
     r" il y a plus de filles que de garçons qui font du sport.", False,
     [r"Une proportion plus grande ne donne pas un effectif plus grand : tout dépend du "
      + PRIM_T('nombre de filles et de garçons') + r". Avec $100$ filles et $300$ garçons,"
      r" ${{p}}\,\%$ de $100$ font ${{p}}$ filles, et ${{q}}\,\%$ de $300$ font"
      r" ${{eval:3*q}}$ garçons."],
     [var('p', '40..60'), var('q', '20..35')], {'p': 50, 'q': 30}),
]
V_C3, S_C3 = [], []
for k, (aff, vrai, steps, vs, vals) in enumerate(items_c3):
    V_C3.append(vrai_faux(aff, vrai, steps, H_C3, vs))
    S_C3 += specs_vf(k, vrai, vals)
ajouter('C3-cours-comparer-deux-groupes-vrai-faux', modele(
    'Cours : comparer deux groupes, vrai ou faux', N_TC, '1GEN-001', 1, V_C3, S_C3,
    "Vrai ou faux : comparer en proportions, pas en effectifs ; ce que montre un diagramme"
    " circulaire ; une proportion plus grande ne veut pas dire un effectif plus grand"))

# --- P1 : comparer deux groupes avec un tableau croisé (1GEN-001) ----------------------------

M_P1_EFF = "C'est l'effectif : divise-le par l'effectif du groupe pour avoir un pourcentage."
M_P1_TOT = "Tu as divisé par l'effectif total : la part se calcule dans le groupe seulement."
M_P1_INV = ("Tu as calculé la part de ce groupe parmi ceux qui ont la modalité : divise par"
            " l'effectif du groupe.")

def p1_vals(v):
    v['nB'] = 1000 - v['nA']
    pa, pb = 5 * v['qa'], 5 * v['qb']
    a, b = v['nA'] * pa / 100, v['nB'] * pb / 100
    return pa, pb, a, b


def verifier_p1(nom, qa, qb, sens):
    """sens(pa, pb, a, b) : la condition propre au contexte."""
    dom = {'nA': [600, 700, 800], 'qa': qa, 'qb': qb}
    cond = [lambda v: v['qa'] != v['qb'], lambda v: sens(*p1_vals(v)),
            lambda v: p1_vals(v)[2] != p1_vals(v)[3],
            lambda v: p1_vals(v)[2] + p1_vals(v)[3] not in (100, v['nA'], v['nB'])]
    for k, (pct, eff) in enumerate(((0, 2), (1, 3))):
        verifier(f'{nom} case {k + 1}', dom, cond, lambda v, pct=pct: p1_vals(v)[pct],
                 [lambda v, eff=eff: p1_vals(v)[eff],
                  lambda v, eff=eff: 100 * p1_vals(v)[eff] / (v['nA'] + v['nB']),
                  lambda v, eff=eff: 100 * p1_vals(v)[eff] / (p1_vals(v)[2] + p1_vals(v)[3])])


# v1 : les vaccinés tombent moins souvent malades, mais ils sont plus nombreux parmi les malades
verifier_p1('P1 v1', R(1, 6), R(2, 12), lambda pa, pb, a, b: pa < pb and a > b)
# v2 : les diplômés ont plus souvent un emploi (taux de 60 % à 90 % et de 30 % à 70 %)
verifier_p1('P1 v2', R(12, 18), R(6, 14), lambda pa, pb, a, b: pa > pb)
# v3 : les deux sens, l'effectif dit toujours le contraire de la proportion
verifier_p1('P1 v3', R(1, 12), R(1, 12), lambda pa, pb, a, b: (a > b) != (pa > pb))

COND_P1_S = ['qa != qb', 'a != b', 'a+b != 100', 'a+b != nA', 'a+b != nB']


def vars_p1(qa, qb):
    return [var('nA', '600|700|800'), var('nB', 'eval:1000-nA'), var('qa', qa), var('qb', qb),
            var('pa', 'eval:5*qa'), var('pb', 'eval:5*qb'), var('a', 'eval:nA*pa/100'),
            var('b', 'eval:nB*pb/100')]


def cases_p1():
    def c(eff, pct):
        return case('{{' + pct + '}}', [
            erreur('{{' + eff + '}}', M_P1_EFF, 'Effectif'),
            erreur('{{eval:100*' + eff + '/(nA+nB)}}', M_P1_TOT, 'Effectif total'),
            erreur('{{eval:100*' + eff + '/(a+b)}}', M_P1_INV, 'Conditionnement inversé')],
            acceptDecimal=True)
    return [c('a', 'pa'), c('b', 'pb'), case('{{if:pa>pb|0|1}}', [])]


def p1(contexte, lignes, colonnes, phrase_a, phrase_b, question, choix_a, choix_b, steps,
       variables, conditions):
    return variation(
        contexte + "\n\n```tableau-croise\nlignes: " + lignes[0] + ' ; ' + lignes[1]
        + "\ncolonnes: " + colonnes[0] + ' ; ' + colonnes[1] + "\n" + lignes[0]
        + " = {{a}} ; {{eval:nA-a}}\n" + lignes[1] + " = {{b}} ; {{eval:nB-b}}\n```\n\n"
        + "Complète : " + phrase_a + " $?\\,\\%$ ; " + phrase_b + " $?\\,\\%$.\n\n" + question
        + "\n\n```choix\n- " + choix_a + "\n- " + choix_b + "\n```",
        variables, cases_p1(), steps,
        "Calcule une part dans chaque groupe : l'effectif de la case divisé par le total de sa"
        " ligne.", COND_P1_S + conditions)


V_P1 = [
    p1(r"Lors d'une épidémie, on a relevé dans une ville qui est tombé malade, selon la"
       r" vaccination.", ('Vaccinés', 'Non vaccinés'), ('Malades', 'Non malades'),
       r"parmi les vaccinés, il y a eu", r"parmi les non vaccinés,",
       r"Quel groupe est tombé malade le plus souvent ?", 'les vaccinés', 'les non vaccinés',
       [r"Parmi les vaccinés : $\dfrac{ {{a}} }{ {{nA}} }=" + '{{eval:a/nA}}' + r"$, soit "
        + p(r'{{pa}}\,\%') + r" de malades.",
        r"Parmi les non vaccinés : $\dfrac{ {{b}} }{ {{nB}} }=" + '{{eval:b/nB}}' + r"$, soit "
        + p(r'{{pb}}\,\%') + r".",
        r"Il y a plus de malades vaccinés (${{a}}$ contre ${{b}}$), parce que les vaccinés sont"
        r" bien plus nombreux. En proportion, ce sont les " + PRIM_T('non vaccinés')
        + r" qui sont tombés malades le plus souvent."],
       vars_p1('1..6', '2..12'), ['pa < pb', 'a > b']),
    p1(r"Six mois après la fin de leurs études, on a demandé à des jeunes s'ils avaient un"
       r" emploi.", ('Diplômés', 'Non diplômés'), ('En emploi', 'Sans emploi'),
       r"parmi les diplômés,", r"parmi les non-diplômés,",
       r"Quel groupe a le plus souvent un emploi ?", 'les diplômés', 'les non-diplômés',
       [r"Parmi les diplômés : $\dfrac{ {{a}} }{ {{nA}} }=" + '{{eval:a/nA}}' + r"$, soit "
        + p(r'{{pa}}\,\%') + r" en emploi.",
        r"Parmi les non-diplômés : $\dfrac{ {{b}} }{ {{nB}} }=" + '{{eval:b/nB}}' + r"$, soit "
        + p(r'{{pb}}\,\%') + r".",
        r"En proportion, ce sont les " + PRIM_T('diplômés') + r" qui ont le plus souvent un"
        r" emploi. Les effectifs (${{a}}$ et ${{b}}$) ne suffisent pas à le dire : les"
        r" diplômés sont plus nombreux."],
       vars_p1('12..18', '6..14'), ['pa > pb']),
    p1(r"Dans une ville, on a demandé à des habitants s'ils se déplacent à vélo, selon leur âge.",
       ('Moins de 30 ans', '30 ans et plus'), ('Vélo', 'Autre'),
       r"parmi les moins de $30$ ans,", r"parmi les $30$ ans et plus,",
       r"Quel groupe se déplace le plus souvent à vélo ?", 'les moins de 30 ans',
       'les 30 ans et plus',
       [r"Parmi les moins de $30$ ans : $\dfrac{ {{a}} }{ {{nA}} }=" + '{{eval:a/nA}}'
        + r"$, soit " + p(r'{{pa}}\,\%') + r" à vélo.",
        r"Parmi les $30$ ans et plus : $\dfrac{ {{b}} }{ {{nB}} }=" + '{{eval:b/nB}}'
        + r"$, soit " + p(r'{{pb}}\,\%') + r".",
        r"En proportion, ce sont les {{if:pa>pb|moins de $30$ ans|$30$ ans et plus}} qui se"
        r" déplacent le plus souvent à vélo, alors que les effectifs (${{a}}$ et ${{b}}$) disent"
        r" le contraire."],
       vars_p1('1..12', '1..12'), ['(a-b)*(pa-pb) < 0']),
]
VS_P1 = {'nA': 800, 'nB': 200, 'qa': 2, 'qb': 6, 'pa': 10, 'pb': 30, 'a': 80, 'b': 60}
VS_P1B = {'nA': 800, 'nB': 200, 'qa': 15, 'qb': 10, 'pa': 75, 'pb': 50, 'a': 600, 'b': 100}
S_P1 = []
for vi, vs, rep, eff_a, tot_b in ((0, VS_P1, ['10', '30', '1'], '80', '6'),
                                  (1, VS_P1B, ['75', '50', '0'], '600', '10'),
                                  (2, VS_P1, ['10', '30', '1'], '80', '6')):
    autre = str(1 - int(rep[2]))
    S_P1 += [
        spec('Bonne réponse', vi, rep, 'correct', vs),
        spec('Erreur : mauvaise conclusion', vi, rep[:2] + [autre], 'incorrect', vs),
        spec('Erreur prévue : effectif', vi, [eff_a] + rep[1:], 'incorrect', vs, M_P1_EFF),
        spec('Erreur prévue : effectif total', vi, [rep[0], tot_b, rep[2]], 'incorrect', vs,
             M_P1_TOT),
    ]
ajouter('P1-probleme-comparer-deux-groupes-tableau-croise', modele(
    'Problème : comparer deux groupes avec un tableau croisé', N_TC, '1GEN-001', 2, V_P1, S_P1,
    "Tableau croisé de deux groupes d'effectifs différents (vaccination et maladie, diplôme et"
    " emploi, âge et vélo) : la part dans chaque groupe en %, puis la conclusion ; en v1 et v3,"
    " l'effectif dit le contraire de la proportion", cours=False, delay=120))

# =============================================================================================
# Statistique à deux variables › ajustement affine
# =============================================================================================

# --- C4 : ajuster un nuage par une droite (carte) (1GEN-003) ---------------------------------

STEPS_C4 = [
    r"**Ajuster** un nuage de points par une droite $y=ax+b$, c'est remplacer le nuage par une"
    r" droite qui en suit la tendance, pour **estimer** des valeurs.",
    r"**Au jugé** : on trace une droite proche des points, avec à peu près autant de points"
    r" au-dessus qu'au-dessous. Deux personnes ne trouvent pas la même droite.",
    r"**Droite de Mayer** : on partage le nuage en deux groupes de même effectif (les petites"
    r" valeurs de $x$, puis les grandes), on calcule le point moyen de chaque groupe ; la droite"
    r" passe par ces deux points moyens, et par le point moyen $G$ du nuage.",
    r"**Droite de la calculatrice** (ou du tableur) : la calculatrice donne $a$ et $b$ de la"
    r" droite des moindres carrés ; on arrondit, puis on s'en sert pour estimer.",
]
V_C4 = [
    {'statement': "Comment ajuster un nuage de points par une droite, au jugé ou par la méthode"
                  " de Mayer ?", 'variables': [], 'correction': {'steps': STEPS_C4},
     'hint': 'Proche des points, ou par deux points moyens.'},
    {'statement': "À quoi sert un ajustement affine ? Comment l'obtenir avec une calculatrice ?",
     'variables': [], 'correction': {'steps': STEPS_C4},
     'hint': "Estimer : la calculatrice donne a et b."},
]
ajouter('C4-cours-carte-ajuster-un-nuage', modele(
    'Cours : ajuster un nuage par une droite (carte)', N_AJ, '1GEN-003', 1, V_C4, [],
    "Carte de cours : ajuster pour estimer ; au jugé ; droite de Mayer (deux groupes, deux points"
    " moyens, passe par G) ; droite des moindres carrés donnée par la calculatrice, sans formule",
    options={'courseCard': True}))

# --- C5 : ajustement affine, vrai ou faux (1GEN-003) -----------------------------------------

H_C5 = "Une droite d'ajustement suit la tendance du nuage : elle ne passe pas par tous ses points."
items_c5 = [
    (r"Vrai ou faux : une droite d'ajustement passe par tous les points du nuage.", False,
     [r"Les points ne sont presque jamais alignés : la droite passe " + PRIM_T('au plus près')
      + r" des points, certains au-dessus, d'autres au-dessous."], None, None),
    (r"Vrai ou faux : la droite de Mayer passe par le point moyen $G$ du nuage.", True,
     [r"Les deux groupes ont le même effectif : $G$ est le milieu des deux points moyens, donc"
      r" il est " + PRIM_T('sur la droite') + r" qui les relie."], None, None),
    (r"Vrai ou faux : deux élèves qui ajustent le même nuage au jugé trouvent la même droite.",
     False,
     [r"Au jugé, chacun trace sa droite : les deux droites sont proches, mais en général "
      + PRIM_T('différentes') + r". Les méthodes de Mayer et de la calculatrice donnent, elles,"
      r" toujours la même."], None, None),
    (r"On étudie la masse $y$ (en g) d'un fruit selon son âge $x$ (en jours), ajustée par"
     r" $y={{a}}x+{{b}}$. Vrai ou faux : d'après cet ajustement, la masse augmente d'environ"
     r" ${{a}}$ g par jour.", True,
     [r"Le coefficient directeur $a={{a}}$ est la " + PRIM_T('variation de $y$') + r" quand $x$"
      r" augmente de $1$ : environ ${{a}}$ g de plus par jour. ${{b}}$ est la masse estimée à"
      r" $x=0$."], [var('a', '2..9'), var('b', '10..40')], {'a': 4, 'b': 25}),
]
V_C5, S_C5 = [], []
for k, (aff, vrai, steps, vs, vals) in enumerate(items_c5):
    V_C5.append(vrai_faux(aff, vrai, steps, H_C5, vs))
    S_C5 += specs_vf(k, vrai, vals)
ajouter('C5-cours-ajustement-affine-vrai-faux', modele(
    'Cours : ajustement affine, vrai ou faux', N_AJ, '1GEN-003', 1, V_C5, S_C5,
    "Vrai ou faux : la droite ne passe pas par tous les points ; Mayer passe par G ; deux"
    " ajustements au jugé diffèrent ; a = variation de y quand x augmente de 1"))

# --- M2 : la droite de Mayer (étapes) (1GEN-007) ---------------------------------------------

H_M2 = "Deux points suffisent pour une droite : d'abord les trouver, puis a, puis b."
V_M2 = [
    ranger(r"On veut l'équation $y=ax+b$ de la droite de Mayer d'un nuage de points. Remets les"
           r" étapes dans l'ordre.",
           [r"Partager le nuage en deux groupes de même effectif, selon les valeurs de $x$.",
            r"Calculer le point moyen $G_1$ du premier groupe et $G_2$ du second.",
            r"Calculer le coefficient directeur $a=\dfrac{y_{G_2}-y_{G_1}}{x_{G_2}-x_{G_1}}$.",
            r"Calculer $b$ en écrivant que $G_1$ est sur la droite : $y_{G_1}=a\,x_{G_1}+b$.",
            r"Écrire l'équation $y=ax+b$."],
           [r"La droite de Mayer passe par les " + PRIM_T('deux points moyens') + r" des deux"
            r" groupes : on les trouve d'abord.",
            r"Puis $a$ par ces deux points, $b$ par l'un d'eux, et l'équation."], H_M2),
    ranger(r"On ajuste un nuage par la droite de coefficient directeur $a$ donné qui passe par"
           r" son point moyen $G$. Remets les étapes dans l'ordre pour trouver son équation.",
           [r"Calculer la moyenne $\overline{x}$ des $x_i$.",
            r"Calculer la moyenne $\overline{y}$ des $y_i$.",
            r"Écrire que $G\left(\overline{x}\,;\overline{y}\right)$ est sur la droite :"
            r" $\overline{y}=a\overline{x}+b$.",
            r"En déduire $b=\overline{y}-a\overline{x}$.",
            r"Écrire l'équation $y=ax+b$."],
           [r"On calcule d'abord les " + PRIM_T('coordonnées de $G$') + r", puis on écrit que"
            r" $G$ est sur la droite pour trouver $b$."], H_M2),
]
S_M2 = specs_ranger(0, ordre('M2-0', 5)) + specs_ranger(1, ordre('M2-1', 5))
ajouter('M2-methode-droite-de-mayer', modele(
    'Méthode : la droite de Mayer (étapes)', N_AJ, '1GEN-007', 1, V_M2, S_M2,
    "Étapes à ranger : droite de Mayer (groupes, points moyens, a, b, équation) ; droite par G de"
    " coefficient directeur donné (x̄, ȳ, G sur la droite, b, équation)", delay=60))

# --- P2 : ajuster par la droite de Mayer, puis prévoir (1GEN-045) -----------------------------

M_P2_A1 = "Tu n'as pas divisé l'écart des moyennes par l'écart des rangs, 5 − 2 = 3."
M_P2_A2 = "Les deux points moyens ont pour abscisses 2 et 5 : divise par 3, pas par 6."
M_P2_A3 = "Vérifie le signe : y monte-t-il ou descend-il quand le rang augmente ?"
M_P2_B1 = "b n'est pas la moyenne du premier groupe : retire a × 2, puisque x vaut 2 en G₁."
M_P2_B2 = "Vérifie le signe : b = ȳ₁ − 2a."
M_P2_B3 = "L'abscisse du premier point moyen est 2, la moyenne des rangs 1, 2 et 3."
M_P2_E1 = "Rang décalé : l'année de départ a le rang 1, pas 0."
M_P2_E2 = "Remplace x par le rang de l'année, pas par l'année elle-même."
M_P2_E3 = "Tu as oublié d'ajouter b."


def dom_p2(amin, amax):
    return {'g1': R(30, 60), 'a': [x for x in R(amin, amax) if x != 0], 'r': R(10, 20)}


def p2_juste_e(v):
    return v['a'] * v['r'] + v['g1'] - 2 * v['a']


for nom, d, y0 in (('P2 v1', dom_p2(2, 5), 2015), ('P2 v2', dom_p2(1, 6), 2018),
                   ('P2 v3', dom_p2(-3, -1), 2016)):
    cond = [lambda v: p2_juste_e(v) > 0]
    verifier(nom + ' a', d, cond, lambda v: v['a'],
             [lambda v: 3 * v['a'], lambda v: v['a'] / 2, lambda v: -v['a']])
    verifier(nom + ' b', d, cond, lambda v: v['g1'] - 2 * v['a'],
             [lambda v: v['g1'], lambda v: v['g1'] + 2 * v['a'], lambda v: v['g1'] - v['a']])
    verifier(nom + ' estimation', d, cond, p2_juste_e,
             [lambda v: p2_juste_e(v) - v['a'],
              lambda v, y0=y0: v['a'] * (y0 + v['r'] - 1) + v['g1'] - 2 * v['a'],
              lambda v: v['a'] * v['r']])

TABLE_P2 = ("| Année | Rang $x_i$ | {nom} $y_i$ |\n|---|---|---|\n"
            "| {Y1} | $1$ | ${{{{eval:g1-p1}}}}$ |\n"
            "| {Y2} | $2$ | ${{{{eval:g1+q1}}}}$ |\n"
            "| {Y3} | $3$ | ${{{{eval:g1+p1-q1}}}}$ |\n"
            "| {Y4} | $4$ | ${{{{eval:g2-p2}}}}$ |\n"
            "| {Y5} | $5$ | ${{{{eval:g2+q2}}}}$ |\n"
            "| {Y6} | $6$ | ${{{{eval:g2+p2-q2}}}}$ |\n")


def p2(contexte, y0, nom, unite, a_expr, quoi):
    annees = {f'Y{k}': f'${y0 + k - 1}$' for k in range(1, 7)}
    vs = [var('g1', '30..60'), var('a', a_expr), var('g2', 'eval:g1+3*a'), var('p1', '1..3'),
          var('q1', '-1..1'), var('p2', '1..3'), var('q2', '-1..1'), var('r', '10..20'),
          var('Y', f'eval:{y0 - 1}+r'), var('b', 'eval:g1-2*a')]
    return variation(
        contexte + r"\n\n" + TABLE_P2.format(nom=nom, **annees) + r"\n\n"
        r"On ajuste ce nuage par la droite de Mayer : premier groupe, rangs $1$ à $3$ ; second"
        r" groupe, rangs $4$ à $6$.\n\nComplète : la droite a pour équation $y=?\,x+?$ ; avec cet"
        r" ajustement, on estime " + quoi + r" en ${{Y}}$ à $?$ " + unite + r".",
        vs,
        [case('{{a}}', [erreur('{{eval:3*a}}', M_P2_A1, 'Écart non divisé'),
                        erreur('{{eval:a/2}}', M_P2_A2, 'Divisé par 6'),
                        erreur('{{eval:-a}}', M_P2_A3, 'Signe')], acceptDecimal=True),
         case('{{b}}', [erreur('{{g1}}', M_P2_B1, 'Moyenne du premier groupe'),
                        erreur('{{eval:g1+2*a}}', M_P2_B2, 'Signe'),
                        erreur('{{eval:g1-a}}', M_P2_B3, 'Abscisse 1')], acceptDecimal=True),
         case('{{eval:a*r+b}}', [erreur('{{eval:a*(r-1)+b}}', M_P2_E1, 'Rang décalé'),
                                 erreur('{{eval:a*Y+b}}', M_P2_E2, 'Année au lieu du rang'),
                                 erreur('{{eval:a*r}}', M_P2_E3, 'b oublié')],
              acceptDecimal=True)],
        [r"Premier groupe : $G_1\left(2\,;\dfrac{ {{eval:g1-p1}}+{{eval:g1+q1}}+{{eval:g1+p1-q1}} }{3}"
         r"\right)=G_1(2\,;{{g1}})$. Second groupe : $G_2(5\,;{{g2}})$.",
         r"$a=\dfrac{ {{g2}}-{{g1}} }{5-2}=" + PRIM + r"{ {{a}} }$, puis $G_1$ sur la droite :"
         r" ${{g1}}={{a}}\times 2+b$, donc $b=" + PRIM + r"{ {{b}} }$.",
         r"${{Y}}$ a le rang $x={{r}}$ : $y={{a}}\times {{r}}{{b;+}}=" + PRIM
         + r"{ {{eval:a*r+b}} }$ " + unite + r". C'est une extrapolation : la tendance peut ne"
         r" pas durer."],
        "Calcule les deux points moyens, puis a et b ; pour l'estimation, remplace x par le rang"
        " de l'année.", ['a*r+b > 0'])


V_P2 = [
    p2(r"Le tableau donne l'élévation $y_i$ du niveau moyen des océans (en mm, par rapport à une"
       r" référence) selon le rang $x_i$ de l'année.", 2015, 'Élévation', 'mm', '2..5',
       "l'élévation"),
    p2(r"Le tableau donne la population $y_i$ d'une ville (en milliers d'habitants) selon le rang"
       r" $x_i$ de l'année.", 2018, 'Population', "milliers d'habitants", '1..6', 'la population'),
    p2(r"Le tableau donne les émissions $y_i$ de gaz à effet de serre d'une région (en millions de"
       r" tonnes) selon le rang $x_i$ de l'année.", 2016, 'Émissions', 'millions de tonnes',
       '-3..-1', 'les émissions'),
]
VS_P2 = {'g1': 40, 'a': 3, 'g2': 49, 'p1': 2, 'q1': 1, 'p2': 1, 'q2': 0, 'r': 15, 'Y': 2029,
         'b': 34}
VS_P2C = {'g1': 50, 'a': -2, 'g2': 44, 'p1': 2, 'q1': 1, 'p2': 1, 'q2': 0, 'r': 12, 'Y': 2027,
          'b': 54}
S_P2 = []
for vi, vs in ((0, dict(VS_P2, Y=2029)), (1, dict(VS_P2, Y=2032)), (2, VS_P2C)):
    a, b, r, y = vs['a'], vs['b'], vs['r'], vs['Y']
    e = a * r + b
    S_P2 += [
        spec('Bonne réponse', vi, [str(a), str(b), str(e)], 'correct', vs),
        spec('Erreur prévue : écart non divisé', vi, [str(3 * a), str(b), str(e)], 'incorrect',
             vs, M_P2_A1),
        spec('Erreur prévue : b = moyenne du premier groupe', vi, [str(a), str(vs['g1']), str(e)],
             'incorrect', vs, M_P2_B1),
        spec('Erreur prévue : année au lieu du rang', vi, [str(a), str(b), str(a * y + b)],
             'incorrect', vs, M_P2_E2),
        spec('Erreur prévue : rang décalé', vi, [str(a), str(b), str(e - a)], 'incorrect', vs,
             M_P2_E1),
    ]
ajouter('P2-probleme-mayer-puis-prevoir', modele(
    'Problème : ajuster par la droite de Mayer, puis prévoir', N_AJ, '1GEN-045', 2, V_P2, S_P2,
    "Six relevés par rang d'année (océans, population, émissions) : droite de Mayer (a, b), puis"
    " estimation d'une année future ; pièges : écart non divisé, b = ȳ₁, rang décalé, année au"
    " lieu du rang", cours=False, delay=120))


def ecrire(nom, m):
    m = sauts(m)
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
