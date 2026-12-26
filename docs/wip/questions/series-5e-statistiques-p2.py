"""Écrit les 8 modèles neufs de la partie 2 « Représenter et interpréter des données » du chantier
series-5e-statistiques (5e, chapitre « Statistiques ») dans le dossier donné
(scripts/questions/5e-series-statistiques), préfixes 10 à 17.

Phase 0 validée par David le 2026-12-21 : docs/wip/series-5e-statistiques-progress.md, section
« Lot des modèles : phase 0 » (C5, C6, M3, C7, C8, M4, A1, C9). Détail des variations :
docs/wip/questions/series-5e-statistiques-composition.py.

Formes :
- Cours : cartes à retourner (C5, C7, C9 : `courseCard`, modèles à part, non évaluables) et vrai/faux
  (C6, C8 : `melanger: non`, Vrai = 0, Faux = 1). Intention `course`.
- Méthodes (M3, M4) : choix SIMPLE de la démarche, sans calcul (bonne proposition écrite en premier,
  index 0, options mélangées). Intention `method`. Le piège de chaque option est dit dans la correction.
- Application A1 : une case à saisie par variation, trois erreurs prévues. Chaque réponse (juste ou
  erreur) est écrite une seule fois, en texte du modèle (`{{v}}`, `{{eval:…}}`, `{{if:…}}`), et le même
  texte sert au contrôle : sur TOUS les tirages, aucune erreur n'égale la bonne réponse, deux erreurs d'une
  case ne sont jamais égales, toutes sont entières, positives et < 10 000 (`controles`).
- C6 v0 (« l'âge le plus fréquent est 14 ans, le plus grand ») : nombres tirés ; le contrôle vérifie que
  l'affirmation est fausse sur chaque tirage.
Un coup de pouce par variation, qui ne donne jamais la réponse. Jamais `courseQuestion`.
Variables : jamais `e` ni `i`. Aucune `\\'` : chaînes brutes entre guillemets doubles.

Rangement : 5-137, 5-112 → « … > diagrammes en barres » ; 5-136 → « … > tableaux » ;
5-135 → « … > courbes et repères » ; 5-113 → « … > diagrammes circulaires » ;
5-079 → « … > choisir une représentation ».

Usage : python3 docs/wip/questions/series-5e-statistiques-p2.py scripts/questions/5e-series-statistiques
"""
import json
import os
import re
import sys
from fractions import Fraction

DOSSIER = sys.argv[1] if __name__ == '__main__' else None

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
N_RD = 'Statistiques > Représenter des données'
N_BARRES = N_RD + ' > diagrammes en barres'
N_TABLEAUX = N_RD + ' > tableaux'
N_COURBES = N_RD + ' > courbes et repères'
N_CIRC = N_RD + ' > diagrammes circulaires'
N_CHOISIR = N_RD + ' > choisir une représentation'


# ---------------------------------------------------------------------------------------------
# Évaluation des textes du modèle ({{v}}, {{eval:…}}, {{if:cond|oui|non}})
# ---------------------------------------------------------------------------------------------

def _py(expr):
    return expr.replace('^', '**').replace('&&', ' and ')


def _valeur(expr, env):
    r = eval(_py(expr), {'mod': lambda a, b: a % b},
             {k: Fraction(v) for k, v in env.items() if not isinstance(v, str)})
    return Fraction(r)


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
            else:
                out += _texte_nombre(env[corps])
            i = j
        else:
            out += texte[i]
            i += 1
    return out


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


# Vrai/faux à nombres tirés gardés pour le contrôle : nom → (domaines, conditions, affirmation_fausse)
VF_TIRES = {}


def vrai_faux(affirmation, vrai, steps, hint, variables=None, conditions=None):
    return tirage({'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
                   'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
                   'hint': hint}, variables, conditions)


def E(answer, message, label):
    """Erreur prévue : `answer` = texte du modèle (`{{n}}`, `{{eval:3.6*p}}`…)."""
    return {'answer': answer, 'message': message, 'label': label}


def G(cond, sinon, sioui):
    """Erreur gardée : `sioui` quand `cond` est vraie, `sinon` sinon."""
    return {'cond': cond, 'sinon': sinon, 'sioui': sioui}


def _ecrire_erreur(e):
    if 'cond' in e:
        oui, non = _ecrire_erreur(e['sioui']), _ecrire_erreur(e['sinon'])
        return {'answer': '{{if:' + e['cond'] + '|' + oui['answer'] + '|' + non['answer'] + '}}',
                'message': '{{if:' + e['cond'] + '|' + oui['message'] + '|' + non['message'] + '}}',
                'label': non['label'] + ' ; ' + oui['label'] + ' si ' + e['cond']}
    return {'answer': e['answer'], 'message': e['message'], 'label': e['label']}


# Saisies gardées pour les contrôles et les specs : nom → (domaines, conditions, juste, erreurs)
SAISIES = {}


def saisie(nom, enonce, juste, erreurs, steps, hint, domaines=(), conditions=()):
    """Une case à saisie d'un nombre entier."""
    SAISIES[nom] = (list(domaines), list(conditions), juste, erreurs)
    b = {'expectedAnswer': juste, 'expectedErrors': [_ecrire_erreur(e) for e in erreurs]}
    return tirage({'statement': enonce, 'variables': [], 'conditions': [], 'blanks': [b],
                   'correction': {'steps': steps}, 'hint': hint}, list(domaines), list(conditions))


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
    env = dict(env)
    for nom, expr in domaines:
        if nom in env:
            env[nom] = Fraction(env[nom])
            continue
        texte = resoudre(expr, env)
        assert '..' not in texte and '|' not in texte, f'variable tirée {nom} absente de la spec'
        env[nom] = Fraction(texte)
    return env


def message_obtenu(message):
    """Message tel que le juge le rend (`question:specs`, « obtenu ») : dans `$…$`, `90°` → `90 °`."""
    morceaux = message.split('$')
    for k in range(1, len(morceaux), 2):
        morceaux[k] = re.sub(r'(?<![}\d])(\d+)°', r'\1 °', morceaux[k])
        morceaux[k] = re.sub(r'(\d)([a-zA-Z])', r'\1 \2', morceaux[k])
    return '$'.join(morceaux)


def specs_saisie(nom, vi, variables):
    """Spec juste + une spec par erreur prévue."""
    domaines, _, juste, erreurs = SAISIES[nom]
    env = derives(domaines, variables)
    out = [spec('Réponse juste', vi, resoudre(juste, env), 'correct', variables)]
    for e in erreurs:
        w = _ecrire_erreur(e)
        message = message_obtenu(resoudre(w['message'], env))
        out.append(spec('Erreur prévue : ' + resoudre(w['label'], env), vi,
                        resoudre(w['answer'], env), 'incorrect', variables, message))
    return out


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# =============================================================================================
# Interpréter des données (5-137, 5-136, 5-135)
# =============================================================================================

VERSO_C5 = [
    r"La valeur **la plus fréquente** est celle qui a **le plus grand effectif** : la barre la plus"
    r" haute, le plus grand secteur, la plus grande case du tableau. Ce n'est pas forcément la plus"
    r" grande valeur.",
    r"Dans un diagramme circulaire, la part d'un secteur est proportionnelle à son angle : un"
    r" demi-disque ($180°$) représente $50\,\%$, un quart de disque ($90°$) représente $25\,\%$.",
    r"Sur un graphique, la plus forte hausse est le segment qui **monte le plus** d'une année à la"
    r" suivante, pas le point le plus haut. Un segment qui descend est une baisse."]
ajouter('10-C5-carte-interpreter-des-donnees', modele(
    'Carte : interpréter des données', '5-137', N_BARRES,
    [carte_v(r"Comment interpréter un tableau, un diagramme ou un graphique ?", VERSO_C5,
             r"Où lit-on la valeur la plus fréquente ? Et une hausse ?")],
    [], 'Carte de cours : la valeur la plus fréquente a le plus grand effectif (barre la plus haute,'
    ' plus grand secteur), pas la plus grande valeur ; part d’un secteur proportionnelle à son angle'
    ' (demi-disque 50 %, quart 25 %) ; la plus forte hausse est le segment qui monte le plus',
    intent='course', carte=True))

# C6 v0 : âges 11 à 14 ans, effectifs distincts ; 14 ans n'a jamais le plus grand effectif
# (d < m, m = le plus grand des trois autres), donc l'affirmation est fausse sur chaque tirage.
C6_DOM = [('a', '2..15'), ('b', '2..15'), ('c', '2..15'), ('d', '2..15'),
          ('m', '{{if:a>b && a>c|{{a}}|{{if:b>c|{{b}}|{{c}}}}}}'),
          ('r', '{{if:a>b && a>c|11|{{if:b>c|12|13}}}}')]
C6_COND = ['a!=b', 'a!=c', 'a!=d', 'b!=c', 'b!=d', 'c!=d', 'd<m']
TABLEAU_AGES = ("Voici l'âge des élèves du club de théâtre.\\n\\n"
                "| Âge (ans) | 11 | 12 | 13 | 14 |\n| --- | --- | --- | --- | --- |\n"
                "| Effectif | ${{a}}$ | ${{b}}$ | ${{c}}$ | ${{d}}$ |\\n\\n")
ajouter('11-C6-vrai-faux-interpreter-des-donnees', modele(
    'Cours : vrai ou faux sur l’interprétation des données', '5-136', N_TABLEAUX,
    [vrai_faux(TABLEAU_AGES + r"L'âge le plus fréquent est $14$ ans, puisque c'est le plus grand âge.",
               False,
               [r"L'âge le plus fréquent est celui qui a **le plus grand effectif**, pas le plus grand âge.",
                r"Le plus grand effectif est ${{m}}$ : l'âge le plus fréquent est"
                r" $\textcolor{{{color:primary}}}{ {{r}} }$ ans. Les élèves de $14$ ans ne sont que"
                r" ${{d}}$."],
               r"Quel âge a le plus grand effectif ?", C6_DOM, C6_COND),
     vrai_faux(r"Dans un diagramme circulaire, le plus grand secteur représente la catégorie la plus"
               r" nombreuse.", True,
               [r"L'angle d'un secteur est proportionnel à l'effectif de sa catégorie.",
                r"Le plus grand secteur est donc celui de la catégorie qui a le plus grand effectif."],
               r"De quoi dépend l'angle d'un secteur ?"),
     vrai_faux(r"Sur un graphique, entre deux années qui se suivent, la hausse est la plus forte là où"
               r" la courbe est la plus haute.", False,
               [r"La hausse se lit sur **l'écart** d'une année à la suivante : c'est le segment qui monte"
                r" le plus, pas le point le plus haut.",
                r"Par exemple, passer de $2$ à $6$ est une hausse de $4$, alors que passer de $9$ à $10$,"
                r" plus haut sur le graphique, n'est qu'une hausse de $1$."],
               r"Compare une hausse de $2$ à $6$ et une hausse de $9$ à $10$.")],
    specs_vf(0, False, {'a': 5, 'b': 12, 'c': 7, 'd': 3}) + specs_vf(1, True) + specs_vf(2, False),
    'Vrai ou faux : l’âge le plus fréquent est 14 ans, le plus grand (faux, effectifs tirés) ; le plus'
    ' grand secteur représente la catégorie la plus nombreuse (vrai) ; la plus forte hausse est là où la'
    ' courbe est la plus haute (faux)', intent='course', delay=20))
VF_TIRES['C6-v0'] = (C6_DOM, C6_COND, lambda env: env['r'] != 14 and env['d'] < env['m'])

ajouter('12-M3-methode-interpreter-un-graphique', modele(
    'Méthode : interpréter un graphique ou un diagramme', '5-135', N_COURBES,
    [choix(r"Un graphique donne le nombre de visiteurs d'un musée chaque année. Pour savoir entre"
           r" quelles années ce nombre a le plus augmenté, on…",
           r"calcule l'écart d'une année à la suivante et on prend le plus grand",
           [r"cherche l'année où la courbe est la plus haute",
            r"compare la première et la dernière année"],
           [r"Une hausse se mesure par l'écart entre deux années qui se suivent : on calcule chaque"
            r" écart et on garde le plus grand (le segment qui monte le plus).",
            r"Le point le plus haut dit l'année du plus grand nombre de visiteurs, pas la plus forte"
            r" hausse ; la première et la dernière année ne disent rien des années entre les deux."],
           r"Une hausse, c'est la différence entre quelles valeurs ?"),
     choix(r"Pour trouver l'âge le plus fréquent dans un tableau des âges, on cherche…",
           r"l'âge qui a le plus grand effectif",
           [r"le plus grand âge du tableau",
            r"l'âge écrit au milieu du tableau"],
           [r"L'âge le plus fréquent est celui qu'ont le plus d'élèves : on cherche le plus grand"
            r" effectif, puis on lit l'âge de sa colonne.",
            r"Le plus grand âge et l'âge du milieu ne dépendent pas des effectifs : ils ne disent pas"
            r" combien d'élèves ont cet âge."],
           r"« Fréquent » veut-il dire « grand » ou « nombreux » ?"),
     choix(r"Dans un diagramme circulaire, un secteur mesure $90°$. Pour trouver la part qu'il"
           r" représente, on calcule…",
           r"$90 \div 360$",
           [r"$90 \div 100$",
            r"$360 \div 90$"],
           [r"Le disque entier, $360°$, représente le tout : la part du secteur est"
            r" $\dfrac{90}{360} = \dfrac{1}{4}$, soit $25\,\%$.",
            r"Diviser par $100$ confond les degrés et les pourcentages ; $360 \div 90 = 4$ dit"
            r" combien de fois le secteur tient dans le disque, pas sa part."],
           r"Combien de degrés fait le disque entier ?")],
    specs_choix(0, 'Écarts d’une année à la suivante', ['courbe la plus haute', 'première et dernière'])
    + specs_choix(1, 'Plus grand effectif', ['plus grand âge', 'âge du milieu'])
    + specs_choix(2, '90 ÷ 360', ['90 ÷ 100', '360 ÷ 90']),
    'Choix sans calcul : la plus forte hausse se trouve en comparant les écarts d’une année à la'
    ' suivante ; l’âge le plus fréquent a le plus grand effectif ; la part d’un secteur de 90° est'
    ' 90 ÷ 360', intent='method', delay=20))


# =============================================================================================
# Représenter des données (5-112, 5-113)
# =============================================================================================

VERSO_C7 = [
    r"Un **tableau** range les catégories et leurs effectifs, avec le total.",
    r"Un **diagramme en barres** : une barre par catégorie, toutes de même largeur, de hauteur"
    r" proportionnelle à l'effectif ; l'axe est gradué régulièrement à partir de $0$.",
    r"Un **diagramme circulaire** : l'angle de chaque secteur est proportionnel à l'effectif,"
    r" $\text{angle} = \text{fréquence} \times 360°$.",
    r"Un **graphique** dans un repère : un point par couple (abscisse ; ordonnée). On relie les"
    r" points quand la grandeur varie de façon continue, comme une température heure par heure."]
ajouter('13-C7-carte-representer-des-donnees', modele(
    'Carte : représenter des données', '5-112', N_BARRES,
    [carte_v(r"Comment représenter une série de données ?", VERSO_C7,
             r"Que montre la hauteur d'une barre ? Et l'angle d'un secteur ?")],
    [], 'Carte de cours : tableau des effectifs avec le total ; diagramme en barres (même largeur,'
    ' hauteur proportionnelle, axe régulier depuis 0) ; diagramme circulaire (angle = fréquence × 360°) ;'
    ' graphique dans un repère, points reliés quand la grandeur varie de façon continue',
    intent='course', carte=True))

ajouter('14-C8-vrai-faux-diagrammes', modele(
    'Cours : vrai ou faux sur les diagrammes', '5-113', N_CIRC,
    [vrai_faux(r"Dans un diagramme circulaire, un secteur de fréquence $25\,\%$ a un angle de $25°$.",
               False,
               [r"Le disque entier, $360°$, représente $100\,\%$ : l'angle est"
                r" $\dfrac{25}{100} \times 360° = 90°$.",
                r"Un secteur de $25\,\%$ est un quart de disque : son angle est"
                r" $\textcolor{{{color:primary}}}{90°}$, pas $25°$."],
               r"Combien de degrés fait le disque entier, qui représente $100\,\%$ ?"),
     vrai_faux(r"L'axe d'un diagramme en barres peut commencer à $50$ sans changer ce que montre le"
               r" diagramme.", False,
               [r"La hauteur d'une barre doit être proportionnelle à l'effectif : l'axe commence à $0$.",
                r"Par exemple, pour $60$ et $70$ : depuis $0$, les barres sont presque égales ; depuis"
                r" $50$, elles mesurent $10$ et $20$ graduations, et la seconde paraît deux fois plus"
                r" grande."],
               r"Dessine deux barres de $60$ et $70$, depuis $0$ puis depuis $50$."),
     vrai_faux(r"Dans un diagramme circulaire, les angles de tous les secteurs font $360°$ en tout.",
               True,
               [r"Les secteurs remplissent tout le disque, qui représente $100\,\%$ des données.",
                r"La somme de leurs angles est donc l'angle du disque entier, $360°$."],
               r"Que remplissent tous les secteurs réunis ?")],
    specs_vf(0, False) + specs_vf(1, False) + specs_vf(2, True),
    'Vrai ou faux : un secteur de 25 % a un angle de 25° (faux, 90°) ; l’axe d’un diagramme en barres'
    ' peut commencer à 50 (faux) ; les angles des secteurs font 360° en tout (vrai)', intent='course',
    delay=20))

ajouter('15-M4-methode-construire-un-diagramme', modele(
    'Méthode : construire un diagramme', '5-113', N_CIRC,
    [choix(r"Dans une classe de $30$ élèves, $12$ viennent à vélo. Pour l'angle du secteur « Vélo »"
           r" d'un diagramme circulaire, on calcule…",
           r"$\dfrac{12}{30} \times 360°$",
           [r"$12 \times 360°$",
            r"$\dfrac{12}{30} \times 100$",
            r"$12°$"],
           [r"La fréquence des élèves à vélo est $\dfrac{12}{30}$ ; l'angle de leur secteur est cette"
            r" fréquence multipliée par l'angle du disque entier :"
            r" $\dfrac{12}{30} \times 360° = 144°$.",
            r"$12 \times 360°$ oublie de diviser par l'effectif total ; $\dfrac{12}{30} \times 100$"
            r" donne le pourcentage ($40\,\%$), pas l'angle ; $12°$ prend l'effectif pour un angle."],
           r"Quelle est la fréquence des élèves à vélo ?"),
     choix(r"Pour choisir l'échelle de l'axe vertical d'un diagramme en barres, on regarde d'abord…",
           r"le plus grand effectif",
           [r"le plus petit effectif",
            r"le nombre de catégories"],
           [r"L'axe part de $0$ et doit aller au moins jusqu'au plus grand effectif, pour que la plus"
            r" haute barre tienne : c'est lui qui fixe l'échelle.",
            r"Le plus petit effectif tient toujours sous les autres ; le nombre de catégories fixe le"
            r" nombre de barres, sur l'axe horizontal, pas l'échelle."],
           r"Quelle barre risque de ne pas tenir sur le dessin ?")],
    specs_choix(0, '12/30 × 360°', ['12 × 360°', '12/30 × 100', '12°'])
    + specs_choix(1, 'Plus grand effectif', ['plus petit effectif', 'nombre de catégories']),
    'Choix sans calcul : l’angle du secteur de 12 élèves sur 30 est 12/30 × 360° ; l’échelle de l’axe'
    ' d’un diagramme en barres se choisit d’après le plus grand effectif', intent='method', delay=20))

# A1 v0 : n élèves sur N (36, 60 ou 72) ; angle = 360 n / N, entier.
M_A1_PCT = (r"Tu as calculé le pourcentage, ${{eval:100*n/N}}\,\%$ : l'angle est la fréquence"
            r" multipliée par $360°$, pas par $100$.")
M_A1_360 = r"Tu as multiplié l'effectif par $360°$ sans diviser par l'effectif total, ${{N}}$."
M_A1_EFF = r"Tu as pris l'effectif pour l'angle : il faut d'abord calculer la fréquence, ${{n}}$ sur ${{N}}$."
M_A1_180 = r"Tu as multiplié la fréquence par $180°$ : le disque entier fait $360°$."
M_A1_RESTE = r"Tu as calculé l'angle des autres secteurs : on demande celui des élèves qui viennent à pied."
# A1 v1 : pourcentage p = 5k ; angle = 3,6 p = 18k.
M_A1_P = r"Tu as gardé le pourcentage : $100\,\%$ correspond à $360°$, pas à $100°$."
M_A1_P180 = r"Tu as pris $180°$ pour le disque entier : $100\,\%$ correspond à $360°$."
M_A1_PRESTE = r"Tu as calculé l'angle des autres secteurs : celui demandé représente ${{p}}\,\%$."
M_A1_P36 = r"Tu as multiplié par $36$ : $1\,\%$ correspond à $\dfrac{360}{100} = 3{,}6°$."
# A1 v2 : trois angles a, b, c donnés (somme s < 180) ; angle restant 360 − s.
M_A1_180S = r"Tu as soustrait à $180°$ : le disque entier fait $360°$."
M_A1_SOMME = r"Tu as additionné les trois angles : il reste à soustraire leur somme de $360°$."
M_A1_OUBLI = r"Tu as oublié un secteur : il faut soustraire les trois angles donnés de $360°$."

ajouter('16-A1-calculer-l-angle-d-un-secteur', modele(
    'Calculer l’angle d’un secteur', '5-113', N_CIRC,
    [saisie('A1-v0',
            r"${{n}}$ des ${{N}}$ élèves interrogés viennent au collège à pied.\n\nDans le diagramme"
            r" circulaire des moyens de transport, le secteur « À pied » mesure $?°$.",
            '{{eval:360*n/N}}',
            [G('mod(100*n,N)==0', E('{{eval:360*n}}', M_A1_360, 'effectif × 360'),
               E('{{eval:100*n/N}}', M_A1_PCT, 'pourcentage pris pour l’angle')),
             E('{{n}}', M_A1_EFF, 'effectif pris pour l’angle'),
             G('mod(180*n,N)==0', E('{{eval:360-360*n/N}}', M_A1_RESTE, 'angle des autres'),
               E('{{eval:180*n/N}}', M_A1_180, 'angle sur 180°'))],
            [r"La fréquence des élèves qui viennent à pied est $\dfrac{ {{n}} }{ {{N}} }$.",
             r"L'angle du secteur est cette fréquence multipliée par $360°$ :"
             r" $\dfrac{ {{n}} }{ {{N}} } \times 360° = \textcolor{{{color:primary}}}{ {{eval:360*n/N}}° }$."],
            r"Quelle est la fréquence des élèves qui viennent à pied ?",
            [('N', '36|60|72'), ('n', '2..27')]),
     saisie('A1-v1',
            r"Dans un sondage, ${{p}}\,\%$ des personnes interrogées préfèrent la montagne.\n\nDans le"
            r" diagramme circulaire du sondage, le secteur « Montagne » mesure $?°$.",
            '{{eval:18*k}}',
            [E('{{p}}', M_A1_P, 'pourcentage pris pour l’angle'),
             E('{{eval:9*k}}', M_A1_P180, 'angle sur 180°'),
             G('k==10', E('{{eval:360-18*k}}', M_A1_PRESTE, 'angle du reste'),
               E('{{eval:180*k}}', M_A1_P36, 'multiplié par 36'))],
            [r"Le disque entier, $360°$, représente $100\,\%$ : $1\,\%$ correspond à"
             r" $\dfrac{360}{100} = 3{,}6°$.",
             r"$${{p}} \times 3{,}6 = \textcolor{{{color:primary}}}{ {{eval:18*k}} }$$",
             r"Le secteur « Montagne » mesure $\textcolor{{{color:primary}}}{ {{eval:18*k}}° }$."],
            r"Combien de degrés correspondent à $1\,\%$ ?",
            [('k', '1..18'), ('p', '{{eval:5*k}}')]),
     saisie('A1-v2',
            r"Un diagramme circulaire a quatre secteurs. Les secteurs « Football », « Basket » et"
            r" « Danse » mesurent ${{a}}°$, ${{b}}°$ et ${{c}}°$.\n\nLe secteur « Natation » mesure $?°$.",
            '{{eval:360-a-b-c}}',
            [E('{{eval:180-a-b-c}}', M_A1_180S, '180° − somme'),
             E('{{eval:a+b+c}}', M_A1_SOMME, 'somme des autres'),
             E('{{eval:360-a-b}}', M_A1_OUBLI, 'un angle oublié')],
            [r"Les quatre secteurs remplissent le disque : leurs angles font $360°$ en tout.",
             r"$$360 - {{a}} - {{b}} - {{c}} = \textcolor{{{color:primary}}}{ {{eval:360-a-b-c}} }$$",
             r"Le secteur « Natation » mesure"
             r" $\textcolor{{{color:primary}}}{ {{eval:360-a-b-c}}° }$."],
            r"Combien de degrés font les quatre secteurs ensemble ?",
            [('x', '7..18'), ('y', '7..18'), ('z', '7..18'), ('a', '{{eval:5*x}}'),
             ('b', '{{eval:5*y}}'), ('c', '{{eval:5*z}}')], ['a+b+c<=175'])],
    [], 'Calculer l’angle d’un secteur : n élèves sur 36, 60 ou 72 (360 n / N) ; un pourcentage multiple'
    ' de 5 (3,6 p) ; l’angle restant quand trois angles sont donnés ; erreurs prévues : pourcentage ou'
    ' effectif pris pour l’angle, disque de 180°, angle du reste, somme des autres, angle oublié',
    delay=60))


# =============================================================================================
# Choisir une représentation (5-079)
# =============================================================================================

VERSO_C9 = [
    r"Le **diagramme circulaire** montre la part de chaque catégorie dans un tout.",
    r"Le **diagramme en barres** compare les effectifs des catégories.",
    r"Le **graphique** dans un repère montre une évolution, le plus souvent dans le temps.",
    r"Le **tableau** donne les valeurs exactes."]
ajouter('17-C9-carte-choisir-une-representation', modele(
    'Carte : choisir une représentation', '5-079', N_CHOISIR,
    [carte_v(r"Quelle représentation choisir pour des données ?", VERSO_C9,
             r"Veut-on voir des parts, comparer, suivre une évolution ou lire des valeurs exactes ?")],
    [], 'Carte de cours : diagramme circulaire pour les parts d’un tout ; diagramme en barres pour'
    ' comparer des effectifs ; graphique pour une évolution dans le temps ; tableau pour les valeurs'
    ' exactes', intent='course', carte=True))


# =============================================================================================
# Specs des saisies (variables fixes)
# =============================================================================================

SPECS_SAISIES = {
    '16-A1': [('A1-v0', 0, {'N': 60, 'n': 15}), ('A1-v0', 0, {'N': 36, 'n': 10}),
              ('A1-v1', 1, {'k': 5}), ('A1-v1', 1, {'k': 10}),
              ('A1-v2', 2, {'x': 8, 'y': 10, 'z': 12})],
}


# =============================================================================================
# Contrôles par script
# =============================================================================================

def enumerer(domaines, conditions):
    def rec(i, env):
        if i == len(domaines):
            if all(_valeur(resoudre(c, env), env) for c in conditions):
                yield dict(env)
            return
        nom, expr = domaines[i]
        texte = resoudre(expr, env)
        if '..' in texte:
            lo, hi = texte.split('..')
            valeurs = [Fraction(v) for v in range(int(lo), int(hi) + 1)]
        elif '|' in texte:
            valeurs = [Fraction(v) for v in texte.split('|')]
        else:
            valeurs = [Fraction(texte)]
        for v in valeurs:
            env[nom] = v
            yield from rec(i + 1, env)
        del env[nom]
    return rec(0, {})


def controles():
    total = 0
    for nom, (domaines, conditions, juste, erreurs) in SAISIES.items():
        n = 0
        for env in enumerer(domaines, conditions):
            j = Fraction(resoudre(juste, env))
            errs = [Fraction(resoudre(_ecrire_erreur(e)['answer'], env)) for e in erreurs]
            assert all(x != j for x in errs), (nom, env, j, errs)
            assert len(set(errs)) == len(errs), (nom, env, j, errs)
            for x in [j] + errs:
                assert x.denominator == 1 and 0 < x < 10000, (nom, env, j, errs)
            n += 1
        assert n, nom
        total += n
        print(f'  {nom} : {n} tirage(s)')
    for nom, (domaines, conditions, faux) in VF_TIRES.items():
        n = 0
        for env in enumerer(domaines, conditions):
            assert faux(env), (nom, env)
            n += 1
        assert n, nom
        total += n
        print(f'  {nom} (vrai/faux, affirmation fausse) : {n} tirage(s)')
    print('tirages vérifiés :', total)
    return total


def sans_barre(x):
    """`\\n\\n` littéral des chaînes brutes → saut de paragraphe (pas `\\n` seul : il casserait `\\neq`)."""
    if isinstance(x, str):
        assert "\\'" not in x, x
        return x.replace('\\n\\n', '\n\n')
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
