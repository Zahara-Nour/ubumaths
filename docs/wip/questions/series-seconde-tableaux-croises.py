"""Écrit les 8 modèles neufs du chantier series-seconde-tableaux-croises (2de, « Croiser deux
caractères : les tableaux croisés ») dans scripts/questions/2-series-tableaux-croises/.

Phase 0 : docs/wip/series-seconde-tableaux-croises-progress.md, section « Lot des modèles : phase 0 »
(C1, M1, A1, C2, C3, M2, P1, P2) ; contenu : la composition validée,
docs/wip/questions/series-seconde-tableaux-croises-composition.py (champ `ecrire` de chaque série).

Formes : comme le lot series-seconde-signe (cartes `courseCard` ; vrai/faux `melanger: non` ;
choix simple, bonne proposition en premier). Intention : `course` (C1, C2, C3), `method` (M1, M2),
aucune pour A1, P1, P2 ; jamais `courseQuestion`.
A1, P1, P2 : trois erreurs prévues par case d'écriture, parcourues sur les tirages par
le script du scratchpad (aucune ne vaut la réponse, deux erreurs d'une case jamais égales) ; les
coïncidences sont écartées par des `conditions` (rares, bien sous MAX_CONDITION_RETRIES) et par
les plages. Pourcentages au dixième : variable `round(1000*x/y)/10`, la même pour les erreurs.
Aucune variable `e` (Euler) ni `i`. Tableaux croisés de 2 × 3 au plus (petit téléphone).

Usage : python3 docs/wip/questions/series-seconde-tableaux-croises.py scripts/questions/2-series-tableaux-croises
"""
import json
import math
import os
import sys
from fractions import Fraction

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
# Briques
# ---------------------------------------------------------------------------------------------


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def obtenu(message, variables=None):
    """Message tel que le juge le rend (question:specs, « obtenu ») : variables remplacées."""
    for k, v in (variables or {}).items():
        message = message.replace('{{' + k + '}}', str(v))
    return message


def spec(desc, vi, answers, status, variables=None, message=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = obtenu(message, variables)
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def modele(title, noeud, point, level, variations, specs, description, carte=False, delay=30,
           intent=None, shared=None):
    opts = {}
    if intent:
        opts['intent'] = intent
    if carte:
        opts['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['2'], 'level': level, 'delay': delay,
         'status': 'draft'}
    if opts:
        m['options'] = opts
    m.update({'shared': shared or {}, 'variations': variations, 'testSpecs': specs})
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
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]}, 'hint': hint}


def variation(statement, variables, blanks, steps, hint, conditions=None):
    return {'statement': statement, 'variables': variables, 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs, **extra):
    c = {'expectedAnswer': attendue}
    c.update(extra)
    c['expectedErrors'] = erreurs
    return c


def specs_choix(vi, juste, erreurs):
    out = [spec(juste, vi, '0', 'correct')]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect'))
    return out


def specs_vf(vi, vrai):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct'),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect')]


def serie_vf(items, hint):
    """items = [(affirmation, vrai, steps)] → (variations, specs)."""
    variations, specs = [], []
    for k, (aff, vrai, steps) in enumerate(items):
        variations.append(vrai_faux(aff, vrai, steps, hint))
        specs += specs_vf(k, vrai)
    return variations, specs


def serie_choix(items, hint):
    """items = [(enonce, bonne, autres, steps, (juste, erreurs))] → (variations, specs)."""
    variations, specs = [], []
    for k, (enonce, bonne, autres, steps, (juste, erreurs)) in enumerate(items):
        variations.append(choix(enonce, bonne, autres, steps, hint))
        specs += specs_choix(k, juste, erreurs)
    return variations, specs


def sauts(x):
    """Les chaînes brutes r"…" gardent « \\n\\n » littéral : on le change en saut de ligne
    (jamais un « \\n » seul, qui commence \\neq)."""
    if isinstance(x, str):
        return x.replace('\\n\\n', '\n\n')
    if isinstance(x, list):
        return [sauts(y) for y in x]
    if isinstance(x, dict):
        return {k: sauts(v) for k, v in x.items()}
    return x


def croise(lignes, colonnes, cases, coin=None, masquer=None, totaux=True):
    """Bloc ```tableau-croise (lignes séparées par de vrais sauts de ligne)."""
    t = '```tableau-croise\nlignes: ' + ' ; '.join(lignes) + '\ncolonnes: ' + ' ; '.join(colonnes)
    for nom, valeurs in zip(lignes, cases):
        t += '\n' + nom + ' = ' + ' ; '.join(str(v) for v in valeurs)
    if coin:
        t += '\ncoin: ' + coin
    if masquer:
        t += '\nmasquer: ' + ' ; '.join(masquer)
    if not totaux:
        t += '\ntotaux: non'
    return t + '\n```'


def arrondi10(num, den):
    """round(1000*num/den)/10 du juge (positifs : demi vers le haut), en écriture JSON."""
    v = math.floor(Fraction(1000 * num, den) + Fraction(1, 2))
    return str(v // 10) if v % 10 == 0 else str(v / 10)


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


N_TCE = "Statistiques > Tableaux croisés > tableau croisé d'effectifs"
N_FMC = 'Statistiques > Tableaux croisés > fréquences marginales et conditionnelles'

SEXE_REGIME = ('Filles', 'Garçons'), ('Externe', 'Demi-pensionnaire', 'Interne'), 'Sexe \\ Régime'

# Exemple des cartes C1, C2 et des corrections de C3 : 200 élèves
EX = [[24, 36, 20], [26, 54, 40]]   # filles 80, garçons 120 ; colonnes 50, 90, 60
TAB_EX = croise(SEXE_REGIME[0], SEXE_REGIME[1], EX, coin=SEXE_REGIME[2])

# =============================================================================================
# Tableau croisé d'effectifs · Cours (C1, 2-383), Méthodes (M1, 2-386), Applications (A1, 2-383)
# =============================================================================================

ajouter('C1-cours-carte-le-tableau-croise-d-effectifs', modele(
    "Cours : le tableau croisé d'effectifs", N_TCE, '2-383', 1,
    [carte_v(r"Qu'est-ce qu'un tableau croisé d'effectifs ? Que compte une case, une marge, le"
             r" total général ?",
             [r"Un tableau croisé d'effectifs répartit une population selon " + PRIM_T('deux caractères')
              + r" : les modalités de l'un en lignes, celles de l'autre en colonnes.",
              r"Une **case** compte les individus qui ont à la fois la modalité de sa ligne **et** celle"
              r" de sa colonne.",
              r"Les **marges** (la colonne et la ligne « Total ») comptent une seule modalité : le total"
              r" d'une ligne est la somme de ses cases.",
              r"Le " + PRIM_T('total général') + r" est l'effectif de la population : somme des totaux"
              r" des lignes $=$ somme des totaux des colonnes.",
              r"Exemple : 200 élèves d'un lycée, selon leur sexe et leur régime.",
              TAB_EX,
              r"$20$ filles sont internes (case) ; le lycée compte $80$ filles (total de la ligne) et"
              r" $60$ internes (total de la colonne) ; $80+120=50+90+60=200$."],
             "Pense à ce que compte une case : les individus de sa ligne et de sa colonne à la fois.")],
    [], "Carte de cours : deux caractères, l'un en lignes, l'autre en colonnes ; case = ligne ET"
    " colonne ; marges ; total général, somme des totaux des lignes = somme des totaux des colonnes ;"
    " exemple dessiné (sexe × régime, 200 élèves)", carte=True, intent='course'))

# --- M1 : compléter un tableau croisé, quel calcul ? (2-386) --------------------------------

M1_CASES = [[42, 35, 18], [38, 40, 27]]   # filles 95, garçons 105 ; colonnes 80, 75, 45 ; 200


def tab_m1(masquer):
    return croise(SEXE_REGIME[0], SEXE_REGIME[1], M1_CASES, coin=SEXE_REGIME[2], masquer=masquer)


E_M1 = r"Dans ce tableau croisé, une case est cachée.\n\n"
E_M1_DEUX = r"Dans ce tableau croisé, deux cases sont cachées.\n\n"
H_M1 = "Repère une ligne ou une colonne où il ne manque qu'un nombre : son total en est la somme."
V_M1, S_M1 = serie_choix([
    (E_M1 + tab_m1(['Filles/Interne']) + r"\n\nPour trouver le nombre de filles internes, on calcule :",
     r"$95-42-35$ : le total des filles moins les autres cases de leur ligne",
     [r"$95+42+35$ : le total des filles plus les autres cases de leur ligne",
      r"$105-38-40$ : le total des garçons moins les autres cases de leur ligne",
      r"$200-95$ : le total général moins le total des filles"],
     [r"Le total d'une ligne est la " + PRIM_T('somme de ses cases') + r" : la case cachée est le"
      r" total moins les autres cases, $95-42-35=" + PRIM + r"{18}$.",
      r"Ajouter les cases au total le dépasse ; la ligne des garçons donne les garçons internes ;"
      r" $200-95$ est le nombre de garçons."],
     ('total de la ligne moins les autres cases',
      ['total plus les cases', 'mauvaise ligne', 'total général moins un total'])),
    (E_M1 + tab_m1(['Total/Externe']) + r"\n\nPour trouver le nombre total d'externes, on calcule :",
     r"$42+38$ : la somme des cases de la colonne Externe",
     [r"$42+35+18$ : la somme des cases de la ligne des filles",
      r"$200-42-38$ : le total général moins les cases de la colonne",
      r"$95+105$ : la somme des totaux des lignes"],
     [r"Le total d'une colonne est la " + PRIM_T('somme de ses cases') + r" : $42+38="
      + PRIM + r"{80}$ externes.",
      r"La ligne des filles donne le nombre de filles ; $200-42-38$ compte les élèves qui ne sont"
      r" pas externes ; $95+105$ est le total général."],
     ('somme de la colonne', ['somme d\'une ligne', 'total général moins la colonne',
                              'total général'])),
    (E_M1_DEUX + tab_m1(['Filles/Externe', 'Filles/Demi-pensionnaire'])
     + r"\n\nPour trouver le nombre de filles externes, on calcule :",
     r"$80-38$ : le total des externes moins les garçons externes",
     [r"$95-18$ : le total des filles moins les filles internes",
      r"$80+38$ : le total des externes plus les garçons externes",
      r"rien : il manque deux cases sur la ligne des filles, on ne peut pas la trouver"],
     [r"Sur la ligne des filles, il manque deux cases : on passe par la " + PRIM_T('colonne')
      + r" Externe, où il ne manque qu'une case : $80-38=" + PRIM + r"{42}$.",
      r"$95-18$ compte les filles externes et demi-pensionnaires ensemble ; ajouter les garçons au"
      r" total le dépasse."],
     ('passer par la colonne', ['deux cases ensemble', 'total plus une case', 'impossible'])),
    (E_M1 + tab_m1(['Total/Total']) + r"\n\nPour trouver l'effectif total, on calcule :",
     r"$95+105$ : la somme des totaux des lignes",
     [r"$95+80$ : le total d'une ligne plus le total d'une colonne",
      r"$80+75+45+95+105$ : la somme de tous les totaux",
      r"$42+38$ : la somme de la première colonne"],
     [r"Le " + PRIM_T('total général') + r" est la somme des totaux des lignes, $95+105="
      + PRIM + r"{200}$, ou celle des totaux des colonnes, $80+75+45=200$.",
      r"Additionner un total de ligne et un total de colonne compte deux fois les filles externes ;"
      r" additionner tous les totaux compte chaque élève deux fois."],
     ('somme des totaux des lignes', ['ligne plus colonne', 'tous les totaux', 'une colonne'])),
    (r"On a complété toutes les cases d'un tableau croisé et ses totaux. Pour vérifier ses calculs,"
     r" on contrôle que :",
     r"la somme des totaux des lignes est égale à celle des totaux des colonnes, et au total général",
     [r"le total général est égal au total d'une ligne plus le total d'une colonne",
      r"toutes les lignes ont le même total",
      r"chaque case est plus petite que le total général"],
     [r"Les deux sommes comptent chacune une fois tous les individus : " + PRIM_T('elles sont égales')
      + r" au total général. Sinon, une case ou un total est faux.",
      r"Deux lignes ont rarement le même total ; une case plus petite que le total général ne"
      r" prouve rien."],
     ('sommes des marges égales', ['ligne plus colonne', 'lignes égales', 'cases plus petites']))],
    H_M1)
ajouter('M1-methode-completer-un-tableau-croise-quel-calcul', modele(
    'Méthode : compléter un tableau croisé, quel calcul ?', N_TCE, '2-386', 2, V_M1, S_M1,
    'Choisir le calcul, sans le faire : case d\'une ligne (total moins les autres cases), total'
    ' d\'une colonne (somme), deux cases cachées sur une ligne (passer par la colonne), total'
    ' général (somme des totaux des lignes), vérifier (sommes des marges égales) (pièges :'
    ' total plus les cases, mauvaise ligne, total ligne + total colonne)', delay=45,
    intent='method'))

# --- A1 : compter avec ET, OU, NON (2-383) --------------------------------------------------

A1_VARS = [var('f1', '10..60'), var('f2', '10..60'), var('f3', '10..60'),
           var('g1', '10..60'), var('g2', '10..60'), var('g3', '10..60'),
           var('tf', 'eval:f1+f2+f3'), var('tg', 'eval:g1+g2+g3'),
           var('t1', 'eval:f1+g1'), var('t2', 'eval:f2+g2'), var('t3', 'eval:f3+g3'),
           var('nt', 'eval:tf+tg')]
A1_TAB = croise(SEXE_REGIME[0], SEXE_REGIME[1],
                [['{{f1}}', '{{f2}}', '{{f3}}'], ['{{g1}}', '{{g2}}', '{{g3}}']], coin=SEXE_REGIME[2])
A1_E = r"Le tableau donne la répartition des élèves d'un lycée selon leur sexe et leur régime.\n\n" \
    + A1_TAB + r"\n\n"
H_A1 = "« Ou » compte les élèves d'un groupe, de l'autre, ou des deux, une seule fois ; « non » est tout le reste."

M_A1A_DEUX = (r"Tu as compté deux fois les filles internes : elles sont dans le total des filles et dans"
              r" celui des internes.")
M_A1A_ET = (r"Tu as compté les filles internes seulement : « ou » compte aussi les autres filles et les"
            r" garçons internes.")
M_A1A_CON = r"Tu as compté les garçons qui ne sont pas internes : c'est le contraire de ce qu'on cherche."
M_A1B_EXT = r"Tu as compté les externes : on cherche les élèves qui ne sont pas externes."
M_A1B_COL = (r"Tu n'as compté que les internes : les élèves non externes sont les demi-pensionnaires et"
             r" les internes.")
M_A1B_FIL = r"Tu as retiré seulement les filles externes : retire aussi les garçons externes."
M_A1C_INT = r"Tu as compté les filles internes : on cherche les filles qui ne sont pas internes."
M_A1C_TOUS = (r"Tu as compté tous les élèves non internes, garçons compris : on cherche les filles"
              r" seulement.")
M_A1C_UNE = r"Tu n'as compté que les filles externes : ajoute les filles demi-pensionnaires."

V_A1 = [
    variation(A1_E + r"Le nombre d'élèves qui sont des filles **ou** des internes est $?$.",
              A1_VARS,
              [case('{{eval:tf+g3}}', [
                  erreur('{{eval:tf+t3}}', M_A1A_DEUX, 'Case commune comptée deux fois'),
                  erreur('{{eval:f3}}', M_A1A_ET, 'ET au lieu de OU'),
                  erreur('{{eval:g1+g2}}', M_A1A_CON, 'Le contraire')])],
              [r"« Filles ou internes » : toutes les filles, et les internes qui ne sont pas des"
               r" filles, c'est-à-dire les garçons internes.",
               r"${{tf}}+{{g3}}=" + PRIM + r"{ {{eval:tf+g3}} }$, ou ${{tf}}+{{t3}}-{{f3}}$ : on retire"
               r" les filles internes, " + PRIM_T('comptées deux fois') + r"."],
              H_A1,
              ['g1+g2 != tf+g3', 'g1+g2 != tf+t3', 'g1+g2 != f3']),
    variation(A1_E + r"Le nombre d'élèves qui ne sont **pas** externes est $?$.",
              A1_VARS,
              [case('{{eval:t2+t3}}', [
                  erreur('{{eval:t1}}', M_A1B_EXT, 'Externes au lieu de non externes'),
                  erreur('{{eval:t3}}', M_A1B_COL, 'Une seule colonne'),
                  erreur('{{eval:nt-f1}}', M_A1B_FIL, 'Filles externes seulement retirées')])],
              [r"Les élèves non externes sont " + PRIM_T('tous les autres') + r" : l'effectif total"
               r" moins les externes.",
               r"${{nt}}-{{t1}}=" + PRIM + r"{ {{eval:t2+t3}} }$, ou ${{t2}}+{{t3}}$ (demi-pensionnaires"
               r" et internes)."],
              H_A1,
              ['t1 != t2+t3', 't1 != t3', 't1 != nt-f1']),
    variation(A1_E + r"Le nombre de filles qui ne sont **pas** internes est $?$.",
              A1_VARS,
              [case('{{eval:f1+f2}}', [
                  erreur('{{eval:f3}}', M_A1C_INT, 'Internes au lieu de non internes'),
                  erreur('{{eval:t1+t2}}', M_A1C_TOUS, 'Garçons comptés'),
                  erreur('{{eval:f1}}', M_A1C_UNE, 'Une seule case')])],
              [r"On reste sur la " + PRIM_T('ligne des filles') + r" : toutes les filles moins les"
               r" filles internes.",
               r"${{tf}}-{{f3}}=" + PRIM + r"{ {{eval:f1+f2}} }$, ou ${{f1}}+{{f2}}$ (externes et"
               r" demi-pensionnaires)."],
              H_A1,
              ['f3 != f1+f2', 'f3 != t1+t2', 'f3 != f1']),
]
VA1 = {'f1': 40, 'f2': 55, 'f3': 15, 'g1': 35, 'g2': 45, 'g3': 20}
VA1.update({'tf': 110, 'tg': 100, 't1': 75, 't2': 100, 't3': 35, 'nt': 210})
S_A1 = [
    spec('Filles ou internes : 110 + 20 = 130', 0, '130', 'correct', VA1),
    spec('Erreur : case commune comptée deux fois (145)', 0, '145', 'incorrect', VA1, M_A1A_DEUX),
    spec('Erreur : ET au lieu de OU (15)', 0, '15', 'incorrect', VA1, M_A1A_ET),
    spec('Erreur : le contraire (80)', 0, '80', 'incorrect', VA1, M_A1A_CON),
    spec('Non externes : 210 − 75 = 135', 1, '135', 'correct', VA1),
    spec('Erreur : externes (75)', 1, '75', 'incorrect', VA1, M_A1B_EXT),
    spec('Erreur : une seule colonne (35)', 1, '35', 'incorrect', VA1, M_A1B_COL),
    spec('Erreur : filles externes seulement retirées (170)', 1, '170', 'incorrect', VA1, M_A1B_FIL),
    spec('Filles non internes : 110 − 15 = 95', 2, '95', 'correct', VA1),
    spec('Erreur : filles internes (15)', 2, '15', 'incorrect', VA1, M_A1C_INT),
    spec('Erreur : garçons comptés (175)', 2, '175', 'incorrect', VA1, M_A1C_TOUS),
    spec('Erreur : une seule case (40)', 2, '40', 'incorrect', VA1, M_A1C_UNE),
]
ajouter('A1-application-tableau-croise-compter-avec-et-ou-non', modele(
    'Tableau croisé : compter avec ET, OU, NON', N_TCE, '2-383', 2, V_A1, S_A1,
    'Tableau croisé sexe × régime : filles OU internes, élèves NON externes, filles NON internes'
    ' (pièges : case commune comptée deux fois, ET au lieu de OU, une seule colonne, le contraire)',
    delay=90))

# =============================================================================================
# Fréquences marginales et conditionnelles · Cours (C2, C3, 2-384), Méthodes (M2, 2-385),
# Problèmes (P1, 2-487)
# =============================================================================================

ajouter('C2-cours-carte-frequence-marginale-frequence-conditionnelle', modele(
    'Cours : fréquence marginale, fréquence conditionnelle', N_FMC, '2-384', 1,
    [carte_v(r"Dans un tableau croisé, qu'est-ce qu'une fréquence marginale ? une fréquence"
             r" conditionnelle ?",
             [r"La " + PRIM_T('fréquence marginale') + r" d'une modalité est son total (de ligne ou de"
              r" colonne) divisé par l'**effectif total**.",
              r"La " + PRIM_T('fréquence conditionnelle') + r" de $B$ parmi $A$ est l'effectif de la case"
              r" « $A$ et $B$ » divisé par l'**effectif de $A$**.",
              r"« Parmi les $A$ », « des $A$ » : on divise par l'effectif de $A$.",
              r"La fréquence de $B$ parmi $A$ n'est pas celle de $A$ parmi $B$ : on ne divise pas par"
              r" le même effectif.",
              TAB_EX,
              r"Fréquence marginale des internes : $\dfrac{60}{200}=30\,\%$. Parmi les filles, les"
              r" internes : $\dfrac{20}{80}=25\,\%$. Parmi les internes, les filles :"
              r" $\dfrac{20}{60}\approx 33{,}3\,\%$."],
             "Pense au dénominateur : tout le monde, ou seulement un groupe ?")],
    [], 'Carte de cours : fréquence marginale (total ÷ effectif total), fréquence conditionnelle'
    ' de B parmi A (case ÷ effectif de A), « parmi les A », sens de lecture ; exemple chiffré sur'
    ' le tableau de la carte du tableau croisé', carte=True, intent='course'))

H_C3 = "Cherche le dénominateur de chaque fréquence : tout le monde, ou un seul groupe ?"
V_C3, S_C3 = serie_vf([
    (r"La fréquence des internes parmi les filles est égale à celle des filles parmi les internes.",
     False,
     [r"Elles ont la même case au numérateur, mais " + PRIM_T('pas le même dénominateur') + r" :"
      r" le nombre de filles pour l'une, le nombre d'internes pour l'autre.",
      r"Avec 20 filles internes, 80 filles et 60 internes : $\dfrac{20}{80}=25\,\%$, mais"
      r" $\dfrac{20}{60}\approx 33{,}3\,\%$."]),
    (r"Parmi les filles, les fréquences des externes, des demi-pensionnaires et des internes ont"
     r" pour somme $1$.", True,
     [r"Chaque fille est dans une seule colonne : les trois fréquences, de même dénominateur (le"
      r" nombre de filles), ont pour somme " + PRIM_T('100 %') + r".",
      r"Avec 24, 36 et 20 filles sur 80 : $\dfrac{24+36+20}{80}=1$."]),
    (r"Une fréquence marginale se calcule en divisant le total d'une ligne, ou d'une colonne, par"
     r" l'effectif total.", True,
     [r"C'est la définition : la fréquence marginale porte sur " + PRIM_T('toute la population')
      + r", une seule modalité à la fois.",
      r"Les internes : $\dfrac{60}{200}=30\,\%$ des élèves."]),
    (r"Dans un lycée, $30\,\%$ des filles et $40\,\%$ des garçons sont internes. Donc $70\,\%$ des"
     r" élèves sont internes.", False,
     [r"Ces pourcentages portent sur " + PRIM_T('deux groupes différents') + r" : on ne peut pas"
      r" les additionner.",
      r"La part des internes est entre $30\,\%$ et $40\,\%$ : avec 100 filles et 100 garçons, il y"
      r" a $30+40=70$ internes sur 200 élèves, soit $35\,\%$."]),
    (r"Une fréquence conditionnelle est toujours plus petite que la fréquence marginale de la même"
     r" modalité.", False,
     [r"Elle peut être " + PRIM_T('plus grande') + r" : c'est même ce qui montre qu'un groupe se"
      r" distingue.",
      r"Avec 40 garçons internes sur 120 et 60 internes sur 200 : parmi les garçons,"
      r" $\dfrac{40}{120}\approx 33{,}3\,\%$ sont internes, plus que $\dfrac{60}{200}=30\,\%$ de"
      r" tous les élèves."])],
    H_C3)
ajouter('C3-cours-frequences-conditionnelles-vrai-ou-faux', modele(
    'Cours : fréquences conditionnelles, vrai ou faux', N_FMC, '2-384', 1, V_C3, S_C3,
    'Vrai ou faux : B parmi A ≠ A parmi B, somme des fréquences d\'une ligne parmi les filles,'
    ' fréquence marginale, pourcentages de deux groupes additionnés, conditionnelle plus grande'
    ' que la marginale', intent='course'))

# --- M2 : une phrase des médias, on divise par qui ? (2-385) ---------------------------------

H_M2 = "Le groupe qui suit « des » ou « parmi les » est celui par lequel on divise."
E_M2 = r"Pour calculer le pourcentage de la phrase "
V_M2, S_M2 = serie_choix([
    (E_M2 + r"« $12\,\%$ des conducteurs contrôlés étaient alcoolisés », on divise par le nombre :",
     r"de conducteurs contrôlés",
     [r"de conducteurs alcoolisés",
      r"de conducteurs contrôlés et alcoolisés",
      r"de conducteurs du pays"],
     [r"« Des conducteurs contrôlés » : le pourcentage porte sur " + PRIM_T('les contrôlés') + r"."
      r" On divise le nombre d'alcoolisés par le nombre de contrôlés.",
      r"Les alcoolisés sont au numérateur ; les conducteurs du pays n'ont pas tous été contrôlés."],
     ('les contrôlés', ['les alcoolisés', 'la case', 'tout le pays'])),
    (E_M2 + r"« parmi les blessés graves, $30\,\%$ n'avaient pas de ceinture », on divise par le"
     r" nombre :",
     r"de blessés graves",
     [r"de conducteurs sans ceinture",
      r"de blessés graves sans ceinture",
      r"de conducteurs de l'étude"],
     [r"« Parmi les blessés graves » : on divise par le nombre de " + PRIM_T('blessés graves') + r".",
      r"Diviser par le nombre de conducteurs sans ceinture donnerait la part des blessés graves"
      r" parmi eux : une autre information."],
     ('les blessés graves', ['sans ceinture', 'la case', 'tous'])),
    (E_M2 + r"« $45\,\%$ des internes sont des filles », on divise par le nombre :",
     r"d'internes",
     [r"de filles",
      r"d'élèves du lycée",
      r"de filles internes"],
     [r"« Des internes » : le pourcentage porte sur " + PRIM_T('les internes') + r". On divise le"
      r" nombre de filles internes par le nombre d'internes.",
      r"Diviser par le nombre de filles donnerait la part des internes parmi les filles."],
     ('les internes', ['les filles', 'tous les élèves', 'la case'])),
    (E_M2 + r"« $8\,\%$ des élèves sont des filles internes », on divise par le nombre :",
     r"d'élèves du lycée",
     [r"de filles",
      r"d'internes",
      r"de filles internes"],
     [r"« Des élèves » : le pourcentage porte sur " + PRIM_T('tous les élèves') + r". Les filles"
      r" internes sont au numérateur.",
      r"« Filles internes » nomme la case qu'on compte, pas le groupe par lequel on divise."],
     ('tous les élèves', ['les filles', 'les internes', 'la case'])),
    (E_M2 + r"« la moitié des garçons sont externes », on divise par le nombre :",
     r"de garçons",
     [r"d'externes",
      r"d'élèves du lycée",
      r"de garçons externes"],
     [r"« Des garçons » : la moitié porte sur " + PRIM_T('les garçons') + r". On divise le nombre"
      r" de garçons externes par le nombre de garçons.",
      r"Diviser par le nombre d'externes donnerait la part des garçons parmi les externes."],
     ('les garçons', ['les externes', 'tous les élèves', 'la case']))],
    H_M2)
ajouter('M2-methode-une-phrase-des-medias-on-divise-par-qui', modele(
    'Méthode : une phrase des médias, on divise par qui ?', N_FMC, '2-385', 2, V_M2, S_M2,
    'Choisir l\'effectif par lequel on divise : conducteurs contrôlés, blessés graves, internes,'
    ' tous les élèves, garçons (pièges : le groupe cité en second, la case, l\'effectif total)',
    delay=45, intent='method'))

# --- P1 : un tableau croisé à partir d'un texte (2-487) -------------------------------------
# N = 200 m, p = 10 t, q = 5 c, r = 5 d : nf = 20 t m, ng = 20 m (10 − t), fi = c t m,
# gi = d m (10 − t), tous entiers. Case 3 au dixième : pf = round(1000 fi / ni) / 10.
# t ≠ 5 (sinon fi + r % de nf = ni) ; c ≠ 2 t (sinon q % de N = nf, deux erreurs égales) ;
# pf ≠ q et pf ≠ p (deux erreurs qui vaudraient la réponse).

P1_VARS_BASE = [var('nt', 'eval:200*m'), var('p', 'eval:10*t'), var('q', 'eval:5*c'),
                var('r', 'eval:5*d'), var('nf', 'eval:20*t*m'), var('ng', 'eval:20*m*(10-t)'),
                var('fi', 'eval:c*t*m'), var('gi', 'eval:d*m*(10-t)'), var('ni', 'eval:fi+gi'),
                var('pf', 'eval:round(1000*fi/ni)/10')]
P1_COND = ['t != 5', 'c != 2*t', 'pf != q', 'pf != p']


def p1_variation(contexte, q1, q2, q3, lignes, colonnes, plages, messages, etapes, hint):
    (m11, m12, m13), (m21, m22, m23), (m31, m32, m33) = messages
    return variation(
        contexte + r"\n\n" + q1 + r" $?$.\n\n" + q2 + r" $?$.\n\n" + q3
        + r" $?\,\%$ (arrondie au dixième).",
        plages + P1_VARS_BASE,
        [case('{{eval:fi}}', [
            erreur('{{eval:q*nt/100}}', m11, 'Pourcentage pris sur l\'effectif total'),
            erreur('{{eval:q}}', m12, 'Pourcentage recopié'),
            erreur('{{eval:nf}}', m13, 'Effectif de la ligne')]),
         case('{{eval:ni}}', [
             erreur('{{eval:(q+r)*nt/100}}', m21, 'Pourcentages additionnés'),
             erreur('{{eval:fi+r*nt/100}}', m22, 'Second pourcentage pris sur l\'effectif total'),
             erreur('{{eval:fi+r*nf/100}}', m23, 'Second pourcentage pris sur la mauvaise ligne')]),
         case('{{eval:pf}}', [
             erreur('{{eval:q}}', m31, 'Fréquence lue à l\'envers'),
             erreur('{{eval:round(1000*fi/nt)/10}}', m32, 'Divisé par l\'effectif total'),
             erreur('{{eval:p}}', m33, 'Fréquence marginale de la ligne')])],
        etapes + [croise(lignes, colonnes, [['{{fi}}', '{{eval:nf-fi}}'], ['{{gi}}', '{{eval:ng-gi}}']])],
        hint, P1_COND)


H_P1 = "Dresse le tableau croisé : commence par l'effectif de chaque ligne, puis applique chaque pourcentage à sa ligne."

M_P1 = [
    [(r"Tu as appliqué le pourcentage des filles internes à tous les élèves : il porte sur les filles"
      r" seulement. Calcule d'abord le nombre de filles."),
     r"Tu as recopié le pourcentage : on cherche un nombre d'élèves.",
     r"Tu as donné le nombre de filles : prends-en le pourcentage des internes."],
    [(r"Tu as additionné les deux pourcentages : ils portent sur deux groupes différents. Calcule les"
      r" filles internes et les garçons internes, puis ajoute-les."),
     r"Tu as pris le pourcentage des garçons internes sur tous les élèves : il porte sur les garçons.",
     r"Tu as pris le pourcentage des garçons internes sur les filles : il porte sur les garçons."],
    [(r"Tu as donné la part des internes parmi les filles : on cherche l'inverse, la part des filles"
      r" parmi les internes."),
     r"Tu as divisé par l'effectif total : on cherche la part parmi les internes seulement.",
     r"Tu as donné la part des filles dans tout le lycée : on cherche leur part parmi les internes."],
]
M_P1B = [
    [(r"Tu as appliqué le pourcentage du magasin A à tous les clients : il porte sur les clients du"
      r" magasin A seulement. Calcule d'abord leur nombre."),
     r"Tu as recopié le pourcentage : on cherche un nombre de clients.",
     r"Tu as donné le nombre de clients du magasin A : prends-en le pourcentage des satisfaits."],
    [(r"Tu as additionné les deux pourcentages : ils portent sur deux magasins différents. Calcule les"
      r" satisfaits de chaque magasin, puis ajoute-les."),
     r"Tu as pris le pourcentage du magasin B sur tous les clients : il porte sur le magasin B.",
     r"Tu as pris le pourcentage du magasin B sur les clients du magasin A : il porte sur le magasin B."],
    [(r"Tu as donné la part des satisfaits parmi les clients du magasin A : on cherche l'inverse, la"
      r" part du magasin A parmi les satisfaits."),
     r"Tu as divisé par l'effectif total : on cherche la part parmi les clients satisfaits seulement.",
     r"Tu as donné la part du magasin A parmi tous les clients : on cherche sa part parmi les satisfaits."],
]
M_P1C = [
    [(r"Tu as appliqué le pourcentage des malades testés positifs à toutes les personnes : il porte"
      r" sur les malades seulement. Calcule d'abord leur nombre."),
     r"Tu as recopié le pourcentage : on cherche un nombre de personnes.",
     r"Tu as donné le nombre de malades : prends-en le pourcentage des tests positifs."],
    [(r"Tu as additionné les deux pourcentages : ils portent sur deux groupes différents. Calcule les"
      r" tests positifs des malades et des non malades, puis ajoute-les."),
     r"Tu as pris le pourcentage des non malades sur toutes les personnes : il porte sur les non malades.",
     r"Tu as pris le pourcentage des non malades sur les malades : il porte sur les non malades."],
    [(r"Tu as donné la part des tests positifs parmi les malades : on cherche l'inverse, la part des"
      r" malades parmi les tests positifs."),
     r"Tu as divisé par l'effectif total : on cherche la part parmi les tests positifs seulement.",
     r"Tu as donné la part des malades parmi toutes les personnes : on cherche leur part parmi les"
     r" tests positifs."],
]


def etapes_p1(lf, lg, cas_f, cas_g, total):
    """Étapes de correction de P1 (lf, lg : lignes ; cas_* : phrase de la case)."""
    return [
        r"Effectifs des lignes : ${{p}}\,\%$ de ${{nt}}$, soit $\dfrac{ {{p}}\times {{nt}} }{100}="
        r"{{nf}}$ " + lf + r", et ${{nt}}-{{nf}}={{ng}}$ " + lg + r".",
        r"Chaque pourcentage porte sur " + PRIM_T('sa ligne') + r" : " + cas_f
        + r" $\dfrac{ {{q}}\times {{nf}} }{100}=" + PRIM + r"{ {{fi}} }$ ; " + cas_g
        + r" $\dfrac{ {{r}}\times {{ng}} }{100}={{gi}}$.",
        total + r" ${{fi}}+{{gi}}=" + PRIM + r"{ {{ni}} }$ ; la part cherchée est"
        r" $\dfrac{ {{fi}} }{ {{ni}} }\approx" + PRIM + r"{ {{eval:pf;d}}\,\% }$.",
    ]


V_P1 = [
    p1_variation(
        r"Un lycée compte ${{nt}}$ élèves, dont ${{p}}\,\%$ de filles. ${{q}}\,\%$ des filles et"
        r" ${{r}}\,\%$ des garçons sont internes.",
        r"Le nombre de filles internes est",
        r"Le nombre d'internes est",
        r"Parmi les internes, la part des filles est",
        ('Filles', 'Garçons'), ('Interne', 'Non interne'),
        [var('m', '2..5'), var('t', '3..7'), var('c', '2..8'), var('d', '2..8')],
        M_P1,
        etapes_p1('filles', 'garçons', 'filles internes,', 'garçons internes,', 'Internes :'),
        H_P1),
    p1_variation(
        r"Une enseigne a interrogé ${{nt}}$ clients de ses deux magasins, dont ${{p}}\,\%$ au"
        r" magasin A. ${{q}}\,\%$ des clients du magasin A et ${{r}}\,\%$ des clients du magasin B"
        r" se disent satisfaits.",
        r"Le nombre de clients du magasin A satisfaits est",
        r"Le nombre de clients satisfaits est",
        r"Parmi les clients satisfaits, la part de ceux du magasin A est",
        ('Magasin A', 'Magasin B'), ('Satisfait', 'Non satisfait'),
        [var('m', '2..5'), var('t', '3..7'), var('c', '12..18'), var('d', '12..18')],
        M_P1B,
        etapes_p1('clients au magasin A', 'au magasin B', 'satisfaits du magasin A,',
                  'satisfaits du magasin B,', 'Satisfaits :'),
        H_P1),
    p1_variation(
        r"Un test de dépistage est fait sur ${{nt}}$ personnes, dont ${{p}}\,\%$ sont malades. Le"
        r" test est positif pour ${{q}}\,\%$ des malades et pour ${{r}}\,\%$ des personnes non"
        r" malades.",
        r"Le nombre de malades testés positifs est",
        r"Le nombre de tests positifs est",
        r"Parmi les personnes testées positives, la part des malades est",
        ('Malades', 'Non malades'), ('Positif', 'Négatif'),
        [var('m', '2..4'), var('t', '1..2'), var('c', '17..19'), var('d', '1..3')],
        M_P1C,
        etapes_p1('malades', 'non malades', 'malades positifs,', 'non malades positifs,',
                  'Tests positifs :'),
        H_P1),
]


def vp1(m, t, c, d):
    nt, nf, ng, fi, gi = 200 * m, 20 * t * m, 20 * m * (10 - t), c * t * m, d * m * (10 - t)
    ni = fi + gi
    return {'m': m, 't': t, 'c': c, 'd': d, 'nt': nt, 'p': 10 * t, 'q': 5 * c, 'r': 5 * d,
            'nf': nf, 'ng': ng, 'fi': fi, 'gi': gi, 'ni': ni, 'pf': arrondi10(fi, ni)}


def specs_p1(vi, v):
    fi, ni, nt, nf, q, r, p_ = v['fi'], v['ni'], v['nt'], v['nf'], v['q'], v['r'], v['p']
    juste = [str(fi), str(ni), v['pf']]
    mess = [M_P1, M_P1B, M_P1C][vi]
    faux = [
        (0, str(q * nt // 100), 'pourcentage pris sur l\'effectif total'),
        (0, str(q), 'pourcentage recopié'),
        (0, str(nf), 'effectif de la ligne'),
        (1, str((q + r) * nt // 100), 'pourcentages additionnés'),
        (1, str(fi + r * nt // 100), 'second pourcentage sur l\'effectif total'),
        (1, str(fi + r * nf // 100), 'second pourcentage sur la mauvaise ligne'),
        (2, str(q), 'fréquence lue à l\'envers'),
        (2, arrondi10(fi, nt), 'divisé par l\'effectif total'),
        (2, str(p_), 'fréquence marginale de la ligne'),
    ]
    out = [spec('Bonne réponse : ' + ', '.join(juste), vi, juste, 'correct', v)]
    for k, (casej, val, nom) in enumerate(faux):
        rep = list(juste)
        rep[casej] = val
        out.append(spec('Erreur : ' + nom + ' (' + val + ')', vi, rep, 'incorrect', v,
                        mess[casej][k % 3]))
    return out


VP1 = [vp1(3, 4, 5, 3), vp1(4, 6, 15, 13), vp1(3, 1, 18, 2)]
S_P1 = specs_p1(0, VP1[0]) + specs_p1(1, VP1[1]) + specs_p1(2, VP1[2])
ajouter('P1-probleme-un-tableau-croise-a-partir-d-un-texte', modele(
    "Problème : un tableau croisé à partir d'un texte", N_TCE, '2-487', 3, V_P1, S_P1,
    'Un texte à pourcentages (lycée, sondage de deux magasins, dépistage) mis en tableau croisé :'
    ' effectif d\'une case, total d\'une colonne, part d\'une ligne parmi la colonne (au dixième) ;'
    ' pièges : pourcentage pris sur l\'effectif total, pourcentages additionnés, fréquence lue à'
    ' l\'envers', delay=180, shared={'blankDefaults': {'acceptDecimal': True}}))

# =============================================================================================
# Comparer deux groupes · Problèmes (P2, 2-385)
# =============================================================================================
# a = ka u, b = kb u (la phrase des médias : ka / (ka + kb)) ; na = 50 al (al de 10 à 24),
# nb = 10 be. be ≥ 11 : b ≠ part parmi nb ; la part parmi les « sans » dépasse toujours celle
# parmi les « avec » (150 al > 70 be ; vaccin : 50 al > 30 be, d'où be ≤ 16 ; 100 al > 30 be) :
# la conclusion est la même à chaque tirage. Alarme : u ≥ 5 (u = 4, al = 23, be = 11 : part
# parmi les « avec » et erreur « effectif total » arrondies toutes deux à 1 %).
# Parts au dixième : round(1000 x / y) / 10, les erreurs aussi.

P2_VARS_BASE = [var('na', 'eval:50*al'), var('nb', 'eval:10*be'), var('nt', 'eval:na+nb'),
                var('pa', 'eval:round(1000*a/na)/10'), var('pb', 'eval:round(1000*b/nb)/10')]


def p2_variation(contexte, phrase, l_avec, l_sans, colonnes, coin, q1, q2, conclusion, autres,
                 plages, messages, etapes, hint, conditions):
    (m11, m12, m13), (m21, m22, m23) = messages
    tab = croise((l_avec, l_sans), colonnes,
                 [['{{a}}', '{{eval:na-a}}'], ['{{b}}', '{{eval:nb-b}}']], coin=coin)
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [conclusion] + autres) + '```'
    return variation(
        contexte + r" Un journal titre : « " + phrase + r" ».\n\n" + tab + r"\n\n" + q1
        + r" $?\,\%$ (arrondie au dixième).\n\n" + q2 + r" $?\,\%$ (arrondie au dixième).\n\n"
        r"On peut en conclure que :" + bloc,
        plages + P2_VARS_BASE,
        [case('{{eval:pa}}', [
            erreur('{{eval:round(1000*a/(a+b))/10}}', m11, 'Lue dans l\'autre sens'),
            erreur('{{eval:round(1000*a/nt)/10}}', m12, 'Divisé par l\'effectif total'),
            erreur('{{eval:a}}', m13, 'Effectif au lieu de la part')]),
         case('{{eval:pb}}', [
             erreur('{{eval:round(1000*b/(a+b))/10}}', m21, 'Lue dans l\'autre sens'),
             erreur('{{eval:round(1000*b/nt)/10}}', m22, 'Divisé par l\'effectif total'),
             erreur('{{eval:b}}', m23, 'Effectif au lieu de la part')]),
         {'expectedAnswer': '0'}],
        etapes, hint, conditions)


H_P2 = "Compare la part dans chaque ligne : divise chaque case par le total de sa ligne."


def messages_p2(avec, sans, col):
    def m(groupe):
        return [
            (r"Tu as divisé par le nombre de " + col + r" : c'est la part des " + groupe + r" parmi"
             r" les " + col + r". On cherche l'inverse, la part des " + col + r" parmi les "
             + groupe + r"."),
            r"Tu as divisé par l'effectif total : on cherche la part parmi les " + groupe
            + r" seulement.",
            r"Tu as donné l'effectif : divise-le par le nombre de " + groupe + r", en pourcentage.",
        ]
    return [m(avec), m(sans)]


M_P2A = messages_p2('conducteurs avec ceinture', 'conducteurs sans ceinture', 'blessés graves')
M_P2B = messages_p2('personnes vaccinées', 'personnes non vaccinées', 'malades')
M_P2C = messages_p2('maisons avec alarme', 'maisons sans alarme', 'maisons cambriolées')


def etapes_p2(avec, sans, col, lecture, piege):
    return [
        r"Parmi les " + avec + r", la part des " + col + r" est $\dfrac{ {{a}} }{ {{na}} }\approx"
        + PRIM + r"{ {{eval:pa;d}}\,\% }$ ; parmi les " + sans + r", $\dfrac{ {{b}} }{ {{nb}} }"
        r"\approx" + PRIM + r"{ {{eval:pb;d}}\,\% }$.",
        lecture,
        r"Le titre du journal divise par le nombre de " + col + r" : " + piege,
    ]


V_P2 = [
    p2_variation(
        r"Une étude porte sur ${{nt}}$ conducteurs accidentés.",
        r"${{eval:100*a/(a+b)}}\,\%$ des blessés graves portaient leur ceinture",
        'Avec ceinture', 'Sans ceinture', ('Blessé grave', 'Pas blessé grave'),
        'Ceinture \\ Blessure',
        r"Parmi les conducteurs avec ceinture, la part des blessés graves est",
        r"Parmi les conducteurs sans ceinture, elle est",
        r"la ceinture protège : on est moins souvent blessé grave avec la ceinture",
        [r"la ceinture ne protège pas : la plupart des blessés graves la portaient",
         r"la ceinture augmente le risque d'être blessé grave",
         r"on ne peut rien conclure de ces chiffres"],
        [var('u', '3..9'), var('al', '10..24'), var('be', '11..20'), var('a', 'eval:7*u'),
         var('b', 'eval:3*u')],
        M_P2A,
        etapes_p2('conducteurs avec ceinture', 'conducteurs sans ceinture', 'blessés graves',
                  r"La part des blessés graves est " + PRIM_T('plus faible avec la ceinture')
                  + r" : la ceinture protège.",
                  r"la plupart des blessés graves portaient leur ceinture parce que la plupart des"
                  r" conducteurs la portent. Ce n'est pas la part qui compare les deux groupes."),
        H_P2, []),
    p2_variation(
        r"Pendant une épidémie, une étude suit ${{nt}}$ personnes.",
        r"${{eval:100*a/(a+b)}}\,\%$ des malades étaient vaccinés",
        'Vaccinées', 'Non vaccinées', ('Malade', 'Non malade'), 'Vaccin \\ Maladie',
        r"Parmi les personnes vaccinées, la part des malades est",
        r"Parmi les personnes non vaccinées, elle est",
        r"le vaccin protège : on est moins souvent malade quand on est vacciné",
        [r"le vaccin ne protège pas : la plupart des malades étaient vaccinés",
         r"le vaccin rend malade",
         r"on ne peut rien conclure de ces chiffres"],
        [var('u', '5..12'), var('al', '10..24'), var('be', '11..16'), var('a', 'eval:3*u'),
         var('b', 'eval:u')],
        M_P2B,
        etapes_p2('personnes vaccinées', 'personnes non vaccinées', 'malades',
                  r"La part des malades est " + PRIM_T('plus faible chez les vaccinés')
                  + r" : le vaccin protège.",
                  r"la plupart des malades étaient vaccinés parce que la plupart des personnes sont"
                  r" vaccinées. Ce n'est pas la part qui compare les deux groupes."),
        H_P2, []),
    p2_variation(
        r"Dans une ville, une assurance a suivi ${{nt}}$ maisons pendant un an.",
        r"${{eval:100*a/(a+b)}}\,\%$ des maisons cambriolées avaient une alarme",
        'Avec alarme', 'Sans alarme', ('Cambriolée', 'Non cambriolée'), 'Alarme \\ Cambriolage',
        r"Parmi les maisons avec alarme, la part des maisons cambriolées est",
        r"Parmi les maisons sans alarme, elle est",
        r"l'alarme protège : une maison est moins souvent cambriolée avec une alarme",
        [r"l'alarme ne protège pas : la plupart des maisons cambriolées en avaient une",
         r"l'alarme attire les cambrioleurs",
         r"on ne peut rien conclure de ces chiffres"],
        [var('u', '5..10'), var('al', '10..24'), var('be', '11..20'), var('a', 'eval:3*u'),
         var('b', 'eval:2*u')],
        M_P2C,
        etapes_p2('maisons avec alarme', 'maisons sans alarme', 'maisons cambriolées',
                  r"La part des maisons cambriolées est " + PRIM_T('plus faible avec une alarme')
                  + r" : l'alarme protège.",
                  r"la plupart des maisons cambriolées avaient une alarme parce que la plupart des"
                  r" maisons en ont une. Ce n'est pas la part qui compare les deux groupes."),
        H_P2, []),
]


def vp2(u, ka, kb, al, be):
    a, b, na, nb = ka * u, kb * u, 50 * al, 10 * be
    return {'u': u, 'a': a, 'b': b, 'al': al, 'be': be, 'na': na, 'nb': nb, 'nt': na + nb,
            'pa': arrondi10(a, na), 'pb': arrondi10(b, nb)}


def specs_p2(vi, v, mess):
    a, b, nt = v['a'], v['b'], v['nt']
    juste = [v['pa'], v['pb'], '0']
    faux = [
        (0, arrondi10(a, a + b), 'lue dans l\'autre sens'),
        (0, arrondi10(a, nt), 'divisé par l\'effectif total'),
        (0, str(a), 'effectif au lieu de la part'),
        (1, arrondi10(b, a + b), 'lue dans l\'autre sens'),
        (1, arrondi10(b, nt), 'divisé par l\'effectif total'),
        (1, str(b), 'effectif au lieu de la part'),
    ]
    out = [spec('Bonne réponse : ' + ', '.join(juste), vi, juste, 'correct', v)]
    for k, (casej, val, nom) in enumerate(faux):
        rep = list(juste)
        rep[casej] = val
        out.append(spec('Erreur, case ' + str(casej + 1) + ' : ' + nom + ' (' + val + ')', vi, rep,
                        'incorrect', v, mess[casej][k % 3]))
    for k in (1, 2, 3):
        out.append(spec('Erreur : conclusion ' + str(k), vi, [v['pa'], v['pb'], str(k)],
                        'incorrect', v))
    return out


VP2 = [vp2(5, 7, 3, 16, 15), vp2(8, 3, 1, 12, 15), vp2(6, 3, 2, 20, 12)]
S_P2 = specs_p2(0, VP2[0], M_P2A) + specs_p2(1, VP2[1], M_P2B) + specs_p2(2, VP2[2], M_P2C)
ajouter('P2-probleme-lire-une-statistique-dans-les-deux-sens', modele(
    'Problème : lire une statistique dans les deux sens', N_FMC, '2-385', 3, V_P2, S_P2,
    'Titre de journal (« la plupart des blessés graves portaient leur ceinture », vaccin, alarme)'
    ' et tableau croisé : part dans chaque groupe (au dixième), puis conclure ; pièges : part lue'
    ' dans l\'autre sens, divisé par l\'effectif total, effectif au lieu de la part',
    delay=180, shared={'blankDefaults': {'acceptDecimal': True}}))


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
