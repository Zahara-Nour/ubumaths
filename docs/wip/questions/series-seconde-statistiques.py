"""Écrit les 17 modèles neufs du chantier series-seconde-statistiques (2de, « Comparer deux
séries : moyenne, médiane, dispersion ») dans scripts/questions/2-series-statistiques/.

Phase 0 : docs/wip/series-seconde-statistiques-progress.md, section « Lot des modèles : phase 0 »
(C1 à C10, M1 à M4, A1, P1, P2) ; contenu : la composition validée,
docs/wip/questions/series-seconde-statistiques-composition.py (champ `ecrire` de chaque série).

Formes (comme le lot series-seconde-variations) :
- Cours : marqueur « question de cours » (`options.courseQuestion`) ; vrai/faux en `melanger: non`
  (Vrai = 0, Faux = 1). Les cartes à retourner sont des modèles à part (`courseCard`).
- Méthodes : choix simple (bonne proposition écrite en premier, index 0), sans calcul ; étapes à
  ranger : ```ranger, `signe: aucun`, étapes écrites dans le bon ordre ; réponses des specs =
  places dans l'ordre AFFICHÉ (scripts/questions/ranger-attendus.ts).
  Aucune erreur prévue sur ces cases (outil n° 124) : le piège de chaque option va dans la
  correction.
- A1, P1, P2 : cases d'écriture, trois erreurs prévues par case. `verifier_tirages()` parcourt
  TOUS les tirages de chaque variation (mêmes formules, recopiées en Python) : aucune erreur
  n'égale la bonne réponse, ni une autre erreur ; réponse décimale finie, < 10 000. Quand une
  erreur peut tomber sur la bonne réponse, une garde `{{if}}` la remplace par une autre vraie
  erreur (réponse et message).
- Lectures graphiques sur la grille : effectifs entiers (histogramme gradué de 1 en 1), médianes
  des polygones à une borne de classe (fréquence cumulée 50 % à une borne), boîtes à moustaches
  aux valeurs paires sur un axe de 2 en 2.
- Tableaux de plus de 4 colonnes : verticaux (petit téléphone).
Un coup de pouce par variation, qui ne donne jamais la réponse. Aucune variable `e` (Euler).

Rangement = nœud du point (arbre en prod) : les modèles de séries en classes sont rangés sur la
sous-notion de leur point (moyenne, médiane), pas sur « Indicateurs » (phase 0).

Usage : python3 docs/wip/questions/series-seconde-statistiques.py scripts/questions/2-series-statistiques
"""
import itertools
import re
import json
import os
import sys
from fractions import Fraction as Fr

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'

N_MOY = 'Statistiques > Indicateurs > moyenne'
N_MED = 'Statistiques > Indicateurs > médiane'
N_ET = 'Statistiques > Indicateurs > écart-type'
N_IND = 'Statistiques > Indicateurs'
N_REP = 'Statistiques > Représenter des données'
PRIM = r'\textcolor{{{color:primary.0}}}'


def p(x):
    """Formule mise en couleur, entre dollars."""
    return '$' + PRIM + '{' + x + '}$'


def PRIM_T(mots):
    """Mots mis en couleur : \\textcolor toujours entre dollars."""
    return '$' + PRIM + r'{\text{' + mots + '}}$'


# ---------------------------------------------------------------------------------------------
# Briques (celles de series-seconde-variations.py)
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


def modele(title, noeud, point, level, variations, specs, description, carte=False, delay=30,
           cours=True, options=None):
    opts = {}
    if cours:
        opts['courseQuestion'] = True
    if carte:
        opts['courseCard'] = True
    if options:
        opts.update(options)
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['2'], 'level': level, 'delay': delay,
         'status': 'draft'}
    if opts:
        m['options'] = opts
    m.update({'shared': {}, 'variations': variations, 'testSpecs': specs})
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


def ranger(enonce, etapes, steps, hint):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


def variation(statement, variables, blanks, steps, hint, conditions=None):
    return {'statement': statement, 'variables': variables, 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None, **extra):
    c = {'expectedAnswer': attendue}
    c.update(extra)
    if erreurs:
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
        x = x.replace('\\n\\n', '\n\n')
        # « \n » seul devant une ligne de bloc ou de tableau (jamais devant une lettre
        # minuscule de commande LaTeX : \neq, \nu…)
        return re.sub(r'\\n(?=melanger|- |\||axe:|titre:|Ligne |```|On |$)', '\n', x)
    if isinstance(x, list):
        return [sauts(y) for y in x]
    if isinstance(x, dict):
        return {k: sauts(v) for k, v in x.items()}
    return x


def classe(a, b):
    """Classe [a ; b[ en LaTeX, bornes = expressions de variables."""
    return r'\left[{{eval:' + a + r'}}\,;{{eval:' + b + r'}}\right['


def borne(x0, h, k):
    return x0 + ('+' + str(k) + '*' + h if k else '')


def bloc_classes(genre, x0, h, effectifs, axes, extra=''):
    """Bloc ```histogramme ou ```frequences-cumulees : une ligne par classe [x0+kh ; x0+(k+1)h[."""
    lignes = ''.join('[{{eval:' + borne(x0, h, k) + '}} ; {{eval:' + borne(x0, h, k + 1)
                     + '}}[ = ' + n + '\n' for k, n in enumerate(effectifs))
    return '```' + genre + '\naxes: ' + axes + '\n' + extra + lignes + '```'


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# Places des étapes à ranger dans l'ordre AFFICHÉ, relevées par
# scripts/questions/ranger-attendus.ts (tirage fixe des specs).
ORDRES = json.loads('{"M4-0":["4","0","1","2","3"],"M4-1":["4","0","1","2","3"]}')


def ordre(cle, n=5):
    return ORDRES.get(cle, [str(k) for k in range(n)])


# ---------------------------------------------------------------------------------------------
# Vérification des tirages (A1, P1, P2)
# ---------------------------------------------------------------------------------------------

VERIFS = []


def verifier(nom, domaines, calcul, conditions=lambda v: True):
    """domaines = {variable: valeurs} ; calcul(v) → [(réponse, {label: erreur}), …] par case
    d'écriture. Enregistré, puis joué par verifier_tirages()."""
    VERIFS.append((nom, domaines, calcul, conditions))


def decimale_finie(x):
    d = Fr(x).denominator
    for f in (2, 5):
        while d % f == 0:
            d //= f
    return d == 1


def verifier_tirages():
    problemes, total = [], 0
    for nom, domaines, calcul, conditions in VERIFS:
        noms = list(domaines)
        n = 0
        for valeurs in itertools.product(*(domaines[k] for k in noms)):
            v = dict(zip(noms, valeurs))
            if not conditions(v):
                continue
            n += 1
            for k, (rep, erreurs) in enumerate(calcul(v)):
                ou = f'{nom} case {k + 1} {v}'
                if not decimale_finie(rep) or abs(rep) >= 10000:
                    problemes.append(f'{ou} : réponse {rep}')
                vals = list(erreurs.values())
                for lab, x in erreurs.items():
                    if Fr(x) == Fr(rep):
                        problemes.append(f'{ou} : « {lab} » vaut la bonne réponse {rep}')
                if len(set(Fr(x) for x in vals)) != len(vals):
                    problemes.append(f'{ou} : deux erreurs égales {erreurs}')
        if n == 0:
            problemes.append(f'{nom} : aucun tirage')
        total += n
    for pb in problemes[:30]:
        print('PROBLÈME', pb)
    if problemes:
        sys.exit(f'{len(problemes)} problème(s) de tirages')
    print(total, 'tirages vérifiés,', len(VERIFS), 'variations')


# =============================================================================================
# Moyenne · Cours (2-369, 2-371), Méthodes (2-371)
# =============================================================================================

ajouter('C1-cours-carte-moyenne-linearite-et-ajout', modele(
    "Cours : moyenne, linéarité et ajout d'une valeur", N_MOY, '2-369', 1,
    [carte_v(r"Comment calcule-t-on la moyenne d'une série ? Que devient-elle si on ajoute $b$ à"
             r" chaque valeur, ou si on multiplie chaque valeur par $a$ ? Et si on ajoute une valeur"
             r" à la série ?",
             [r"La **moyenne** d'une série de $N$ valeurs est $\bar{x}=\dfrac{\text{somme des"
              r" valeurs}}{N}$ ; donc la somme des valeurs vaut " + p(r"N\times\bar{x}") + r".",
              r"Si on **ajoute** $b$ à chaque valeur, la moyenne augmente de $b$ ; si on"
              r" **multiplie** chaque valeur par $a$, la moyenne est multipliée par $a$ : les"
              r" valeurs $ax+b$ ont pour moyenne " + p(r"a\bar{x}+b") + r".",
              r"Si on ajoute à la série une valeur **plus grande** que la moyenne, la moyenne"
              r" augmente ; **plus petite**, elle diminue ; **égale**, elle ne change pas.",
              r"Après l'ajout d'une valeur $v$, la nouvelle moyenne est $\dfrac{N\times\bar{x}+v}"
              r"{N+1}$ : il y a maintenant " + p(r"N+1") + r" valeurs."],
             "Pense à ce que vaut la somme des valeurs quand on connaît la moyenne et l'effectif.")],
    [], 'Carte de cours : moyenne = somme / effectif, somme = N × moyenne, ax + b → am + b, ajout'
    ' d\'une valeur plus grande, plus petite ou égale à la moyenne, division par N + 1',
    carte=True))

H_C2 = "Écris la somme des valeurs : effectif × moyenne. Que devient-elle ?"
V_C2, S_C2 = serie_vf([
    (r"Vrai ou faux : si on ajoute $2$ points à chaque note d'une série, la moyenne augmente de"
     r" $2$.", True,
     [r"Chaque valeur augmente de $2$ : la somme des $N$ valeurs augmente de $2N$, et la moyenne de"
      r" " + p(r"\dfrac{2N}{N}=2") + r"."]),
    (r"Vrai ou faux : si on double chaque valeur d'une série, la moyenne augmente de $2$.", False,
     [r"Si on multiplie chaque valeur par $2$, la moyenne est " + PRIM_T('multipliée par 2')
      + r" : une moyenne de $12$ devient $24$, pas $14$."]),
    (r"Vrai ou faux : ajouter à une série une valeur égale à sa moyenne ne change pas la"
     r" moyenne.", True,
     [r"Avec $N$ valeurs de moyenne $\bar{x}$, la somme devient $N\bar{x}+\bar{x}=(N+1)\bar{x}$ ;"
      r" divisée par $N+1$, elle redonne " + p(r"\bar{x}") + r"."]),
    (r"Vrai ou faux : une série de $10$ valeurs de moyenne $12$ a pour somme $120$.", True,
     [r"Somme des valeurs = effectif × moyenne : " + p(r"10\times 12=120") + r"."]),
    (r"Vrai ou faux : la moyenne de deux groupes réunis est toujours la moyenne de leurs deux"
     r" moyennes.", False,
     [r"Il faut " + PRIM_T('pondérer par les effectifs') + r" : $20$ élèves de moyenne $10$ et"
      r" $5$ élèves de moyenne $15$ ont pour moyenne $\dfrac{20\times 10+5\times 15}{25}=11$, pas"
      r" $12{,}5$.",
      r"Ce n'est vrai que si les deux groupes ont le même effectif."])],
    H_C2)
ajouter('C2-cours-vrai-faux-moyenne', modele(
    'Cours : moyenne, vrai ou faux', N_MOY, '2-371', 1, V_C2, S_C2,
    'Vrai ou faux : + 2 à chaque note, valeurs doublées, ajout d\'une valeur égale à la moyenne,'
    ' somme = effectif × moyenne, moyenne de deux groupes ≠ moyenne des moyennes'))

H_M1 = "Reviens à la définition : la moyenne, c'est la somme des valeurs divisée par leur nombre."
V_M1, S_M1 = serie_choix([
    (r"Une série de $N$ valeurs a pour moyenne $\bar{x}$. On lui ajoute une valeur $v$. Comment"
     r" trouver la nouvelle moyenne ?",
     r"calculer la somme $N\times\bar{x}$, lui ajouter $v$, puis diviser par $N+1$",
     [r"calculer $N\times\bar{x}+v$, puis diviser par $N$",
      r"calculer la moyenne de $\bar{x}$ et de $v$ : $\dfrac{\bar{x}+v}{2}$",
      r"ajouter $v$ à $\bar{x}$"],
     [r"La moyenne est la somme divisée par l'effectif : on " + PRIM_T('retrouve la somme')
      + r" $N\times\bar{x}$, on ajoute $v$, et il y a maintenant $N+1$ valeurs.",
      r"Diviser par $N$ oublie la nouvelle valeur dans l'effectif ; $\dfrac{\bar{x}+v}{2}$ donne"
      r" à $v$ autant de poids qu'aux $N$ autres valeurs réunies."],
     ('somme, puis division par N + 1', ['division par N', '(moyenne + v)/2', 'moyenne + v'])),
    (r"Chaque valeur $x$ d'une série de moyenne $\bar{x}$ est remplacée par $1{,}8x+32$ (degrés"
     r" Celsius en degrés Fahrenheit). Comment trouver la nouvelle moyenne ?",
     r"calculer $1{,}8\bar{x}+32$, sans recalculer toutes les valeurs",
     [r"calculer $1{,}8\bar{x}$ : ajouter $32$ ne change pas la moyenne",
      r"calculer $\bar{x}+32$",
      r"on ne peut pas sans connaître toutes les valeurs"],
     [r"La moyenne suit la même transformation que les valeurs : les valeurs $ax+b$ ont pour"
      r" moyenne " + p(r"a\bar{x}+b") + r".",
      r"Ajouter $32$ à chaque valeur ajoute $32$ à la moyenne ; multiplier par $1{,}8$ la"
      r" multiplie par $1{,}8$ : il faut les deux."],
     ('1,8m + 32', ['sans + 32', 'sans × 1,8', 'impossible'])),
    (r"Un groupe de $20$ élèves a pour moyenne $11$, un autre de $10$ élèves a pour moyenne $14$."
     r" Comment trouver la moyenne des $30$ élèves ?",
     r"calculer $\dfrac{20\times 11+10\times 14}{30}$",
     [r"calculer $\dfrac{11+14}{2}$",
      r"calculer $\dfrac{10\times 11+20\times 14}{30}$",
      r"calculer $\dfrac{20\times 11+10\times 14}{2}$"],
     [r"On " + PRIM_T('pondère par les effectifs') + r" : la somme des notes des $30$ élèves est"
      r" $20\times 11+10\times 14$.",
      r"La moyenne des deux moyennes oublie que le premier groupe compte deux fois plus d'élèves ;"
      r" échanger les effectifs, ou diviser par $2$, donne aussi une moyenne fausse."],
     ('moyenne pondérée', ['moyenne des moyennes', 'effectifs échangés', 'division par 2'])),
    (r"Après $4$ devoirs, la moyenne de Lina est $11$. Elle veut $12$ de moyenne après le"
     r" cinquième. Comment trouver la note qu'il lui faut ?",
     r"calculer la somme visée $5\times 12$, puis lui retirer la somme actuelle $4\times 11$",
     [r"calculer $12-11$ : il lui faut $1$ point",
      r"il lui faut $12$, la moyenne visée",
      r"calculer $12+(12-11)$"],
     [r"La somme visée est $5\times 12=60$, la somme actuelle $4\times 11=44$ : il lui faut "
      + PRIM_T('la différence des sommes') + r".",
      r"$12$ ne suffit pas : la cinquième note doit aussi rattraper le point qui manque sur chacun"
      r" des $4$ premiers devoirs, pas sur un seul."],
     ('différence des sommes', ['12 − 11', 'la moyenne visée', '12 + (12 − 11)'])),
    (r"Une série est donnée par un tableau d'effectifs (chaque valeur et le nombre de fois qu'elle"
     r" apparaît). Comment calculer la moyenne ?",
     r"multiplier chaque valeur par son effectif, additionner, puis diviser par l'effectif total",
     [r"additionner les valeurs du tableau et diviser par le nombre de colonnes",
      r"additionner les effectifs et diviser par le nombre de valeurs différentes",
      r"multiplier chaque valeur par son effectif, additionner, puis diviser par le nombre de"
      r" colonnes"],
     [r"Une valeur qui apparaît $n$ fois compte $n$ fois dans la somme : c'est la "
      + PRIM_T('moyenne pondérée') + r".",
      r"On divise par l'effectif total, le nombre de valeurs de la série, pas par le nombre de"
      r" colonnes du tableau ; la moyenne des effectifs n'est pas une valeur de la série."],
     ('moyenne pondérée', ['sans les effectifs', 'moyenne des effectifs', 'nombre de colonnes']))],
    H_M1)
ajouter('M1-methode-moyenne-que-faire', modele(
    'Méthode : moyenne, que faire ?', N_MOY, '2-371', 2, V_M1, S_M1,
    'Choisir la démarche, sans calculer : ajout d\'une valeur (somme, puis N + 1), ax + b → am + b,'
    ' moyenne de deux groupes pondérée, note à obtenir (différence des sommes), tableau d\'effectifs'
    ' (pièges : diviser par N au lieu de N + 1, moyenne des moyennes)', delay=45))

# =============================================================================================
# Écart type · Cours (2-370)
# =============================================================================================

ajouter('C3-cours-carte-ecart-type', modele(
    "Cours : écart type d'une série", N_ET, '2-370', 1,
    [carte_v(r"Que mesure l'écart type $\sigma$ d'une série ? Comment le calcule-t-on ? Que"
             r" devient-il si on ajoute $b$ à chaque valeur, ou si on les multiplie par $a>0$ ?",
             [r"L'**écart type** $\sigma$ mesure la " + PRIM_T('dispersion') + r" des valeurs"
              r" autour de la moyenne : plus il est grand, plus les valeurs sont dispersées.",
              r"$\sigma$ est la racine carrée de la moyenne des carrés des écarts à la moyenne : "
              + p(r"\sigma=\sqrt{\dfrac{(x_1-\bar{x})^2+\cdots+(x_N-\bar{x})^2}{N}}")
              + r" ; il a la même unité que les valeurs.",
              r"$\sigma\geqslant 0$, et $\sigma=0$ si et seulement si toutes les valeurs sont"
              r" égales. On le calcule avec la calculatrice ou un tableur.",
              r"Ajouter $b$ à chaque valeur " + PRIM_T('ne change pas') + r" $\sigma$ ; multiplier"
              r" chaque valeur par $a>0$ multiplie $\sigma$ par $a$."],
             "Pense aux écarts entre chaque valeur et la moyenne : que se passe-t-il s'ils sont"
             " tous nuls ?")],
    [], 'Carte de cours : σ mesure la dispersion autour de la moyenne, racine de la moyenne des'
    ' carrés des écarts, même unité, σ = 0 ssi valeurs égales, calculatrice, + b ne change pas σ,'
    ' × a le multiplie par a', carte=True))

H_C4 = "L'écart type mesure les écarts entre les valeurs et la moyenne : que deviennent ces écarts ?"
V_C4, S_C4 = serie_vf([
    (r"Vrai ou faux : un écart type peut être négatif.", False,
     [r"$\sigma$ est une racine carrée : il est toujours " + PRIM_T('positif ou nul') + r"."]),
    (r"Vrai ou faux : plus l'écart type est grand, plus les valeurs sont dispersées autour de la"
     r" moyenne.", True,
     [r"$\sigma$ mesure les écarts à la moyenne : de grands écarts donnent un "
      + PRIM_T('grand écart type') + r"."]),
    (r"Vrai ou faux : si on ajoute $3$ à chaque valeur d'une série, l'écart type augmente de $3$.",
     False,
     [r"Les valeurs et la moyenne augmentent toutes de $3$ : les écarts à la moyenne "
      + PRIM_T('ne changent pas') + r", l'écart type non plus."]),
    (r"Vrai ou faux : deux séries de même moyenne ont le même écart type.", False,
     [r"Les séries $10\,;10\,;10$ et $0\,;10\,;20$ ont pour moyenne $10$ ; l'écart type de la"
      r" première est " + p(r"0") + r", pas celui de la seconde, dont les valeurs sont plus"
      r" dispersées."]),
    (r"Vrai ou faux : si toutes les valeurs d'une série sont égales, son écart type est nul.",
     True,
     [r"Chaque valeur est égale à la moyenne : tous les écarts sont nuls, donc "
      + p(r"\sigma=0") + r"."])],
    H_C4)
ajouter('C4-cours-vrai-faux-ecart-type', modele(
    'Cours : écart type, vrai ou faux', N_ET, '2-370', 1, V_C4, S_C4,
    'Vrai ou faux : σ négatif, σ grand = valeurs dispersées, + 3 ne change pas σ, même moyenne ≠'
    ' même σ, valeurs égales → σ = 0'))

# =============================================================================================
# Comparer deux séries · Cours (2-382, 2-483), Méthodes (2-483), Problèmes (2-382)
# =============================================================================================

ajouter('C5-cours-carte-comparer-deux-series', modele(
    'Cours : comparer deux séries', N_IND, '2-382', 1,
    [carte_v(r"Pour comparer deux séries, que compare-t-on ? Quels indicateurs vont ensemble ?",
             [r"On compare leur **position** (moyenne ou médiane : où sont les valeurs) et leur"
              r" **dispersion** (écart type ou écart interquartile $Q_3-Q_1$ : à quel point elles"
              r" sont étalées).",
              r"On compare des indicateurs de même nature : le couple "
              + PRIM_T('moyenne – écart type') + r", ou le couple "
              + PRIM_T('médiane – écart interquartile') + r".",
              r"La médiane et l'écart interquartile ne sont pas sensibles aux valeurs extrêmes : on"
              r" les préfère quand la série en a.",
              r"Deux boîtes à moustaches mettent ce second couple sous les yeux : la position de la"
              r" médiane, la largeur de la boîte."],
             "Deux questions : où sont les valeurs ? Sont-elles regroupées ou étalées ?")],
    [], 'Carte de cours : position et dispersion, couples moyenne – écart type et médiane – écart'
    ' interquartile, valeurs extrêmes, boîtes à moustaches', carte=True))

H_C6 = ("Position (où sont les valeurs) ou dispersion (à quel point elles s'étalent) : de quoi"
        " parle l'affirmation ?")
V_C6, S_C6 = serie_vf([
    (r"Vrai ou faux : la série qui a le plus grand écart type a les meilleurs résultats.", False,
     [r"L'écart type mesure la " + PRIM_T('dispersion') + r", pas le niveau : pour les"
      r" résultats, on compare les moyennes ou les médianes."]),
    (r"Vrai ou faux : si on remplace la plus grande valeur d'une série par une valeur beaucoup plus"
     r" grande, la moyenne change, mais pas la médiane.", True,
     [r"La somme augmente, donc la " + PRIM_T('moyenne aussi') + r" ; la valeur du milieu de la"
      r" série rangée reste la même : la médiane ne change pas.",
      r"La médiane n'est pas sensible aux valeurs extrêmes."]),
    (r"Vrai ou faux : l'écart interquartile est la différence entre la plus grande et la plus"
     r" petite valeur.", False,
     [r"Cette différence est l'" + PRIM_T('étendue') + r". L'écart interquartile est "
      + p(r"Q_3-Q_1") + r" : la largeur de la boîte, où se trouve la moitié centrale des"
      r" valeurs."]),
    (r"Vrai ou faux : pour comparer deux séries, on peut comparer la moyenne de l'une à la médiane"
     r" de l'autre.", False,
     [r"On compare des indicateurs " + PRIM_T('de même nature') + r" : les deux moyennes (avec les"
      r" écarts types), ou les deux médianes (avec les écarts interquartiles)."]),
    (r"Vrai ou faux : deux séries peuvent avoir la même médiane et des dispersions très"
     r" différentes.", True,
     [r"$9\,;10\,;11$ et $0\,;10\,;20$ ont pour médiane " + p(r"10") + r", mais les valeurs de"
      r" la seconde sont beaucoup plus étalées."])],
    H_C6)
ajouter('C6-cours-vrai-faux-comparer-deux-series', modele(
    'Cours : comparer deux séries, vrai ou faux', N_IND, '2-483', 1, V_C6, S_C6,
    'Vrai ou faux : grand écart type ≠ meilleurs résultats, valeur extrême et médiane, écart'
    ' interquartile ≠ étendue, indicateurs de même nature, même médiane et dispersions'
    ' différentes'))

H_M2 = "La question porte-t-elle sur le niveau (la position) ou sur la régularité (la dispersion) ?"
V_M2, S_M2 = serie_choix([
    (r"Les salaires de deux entreprises comptent quelques valeurs très grandes (ceux des"
     r" dirigeants). Quels indicateurs comparer ?",
     r"les médianes et les écarts interquartiles",
     [r"les moyennes et les écarts types", r"les étendues seulement",
      r"la moyenne de l'une et la médiane de l'autre"],
     [r"Les valeurs extrêmes tirent la moyenne et l'écart type ; la " + PRIM_T('médiane')
      + r" et l'écart interquartile n'y sont pas sensibles.",
      r"L'étendue dépend justement des deux valeurs extrêmes ; et on ne compare jamais une moyenne"
      r" à une médiane."],
     ('médiane et écart interquartile', ['moyenne et écart type', 'étendues', 'mélange'])),
    (r"On connaît la moyenne et l'écart type des notes de deux classes. Que comparer ?",
     r"les moyennes pour le niveau, les écarts types pour l'homogénéité",
     [r"les écarts types pour le niveau", r"la moyenne de la première à l'écart type de la seconde",
      r"seulement les moyennes : l'écart type ne sert pas à comparer"],
     [r"Le couple " + PRIM_T('moyenne – écart type') + r" : la moyenne situe les notes, l'écart"
      r" type mesure leur dispersion.",
      r"L'écart type ne dit pas qui a les meilleures notes ; il dit laquelle des deux classes est"
      r" la plus homogène."],
     ('moyenne et écart type', ['écart type = niveau', 'mélange', 'moyennes seules'])),
    (r"On a les boîtes à moustaches de deux séries. Que regarder ?",
     r"la position des médianes, puis la largeur des boîtes, $Q_3-Q_1$",
     [r"la longueur des moustaches seulement",
      r"la boîte la plus large : c'est elle qui a les plus grandes valeurs",
      r"la position des maximums seulement"],
     [r"La médiane, le trait dans la boîte, donne la " + PRIM_T('position') + r" ; la largeur de"
      r" la boîte, l'écart interquartile, donne la dispersion.",
      r"Les moustaches vont jusqu'aux valeurs extrêmes ; une boîte large n'a pas forcément des"
      r" valeurs plus grandes, ses valeurs sont plus étalées."],
     ('médianes et largeur des boîtes', ['moustaches', 'boîte large = grand', 'maximums'])),
    (r"On demande lequel de deux archers est le plus régulier. Que compare-t-on ?",
     r"leurs écarts types : le plus petit est le plus régulier",
     [r"leurs moyennes : la plus grande est la plus régulière",
      r"leurs écarts types : le plus grand est le plus régulier",
      r"leurs meilleurs scores"],
     [r"Régulier veut dire des scores " + PRIM_T('peu dispersés') + r" : on compare les écarts"
      r" types, et le plus petit l'emporte.",
      r"La moyenne dit qui marque le plus de points, pas qui est régulier ; un grand écart type"
      r" signale des scores très variables."],
     ('plus petit écart type', ['moyennes', 'plus grand écart type', 'meilleurs scores'])),
    (r"Deux classes ont passé le même devoir. On demande laquelle a les meilleurs résultats. Que"
     r" compare-t-on ?",
     r"un indicateur de position : les moyennes, ou les médianes",
     [r"les écarts types", r"les écarts interquartiles", r"la meilleure note de chaque classe"],
     [r"Les meilleurs résultats : on regarde " + PRIM_T('où sont les notes') + r", donc la"
      r" moyenne ou la médiane.",
      r"Écart type et écart interquartile mesurent la dispersion ; la meilleure note seule ne"
      r" représente pas la classe."],
     ('position', ['écarts types', 'écarts interquartiles', 'meilleure note']))],
    H_M2)
ajouter('M2-methode-quel-couple-d-indicateurs', modele(
    "Méthode : comparer deux séries, quel couple d'indicateurs ?", N_IND, '2-483', 2, V_M2, S_M2,
    'Choisir les indicateurs, sans calculer : valeurs extrêmes → médiane et écart interquartile,'
    ' moyenne et écart type, boîtes à moustaches, régularité → dispersion, résultats → position'
    ' (pièges : prendre l\'écart type pour un niveau, mélanger moyenne et médiane)', delay=45))

# --- P1 : choisir en comparant deux séries (2-382) --------------------------------------------

# v0 : deux archers. Écarts à la moyenne choisis pour que σ soit entier (2 ou 3).
P1_D0 = [1, -4, 2, 1, -1, 1]   # σ = 2, étendue 6
P1_D1 = [3, -5, 1, 3, -3, 1]   # σ = 3, étendue 8
M_P1_VAR = (r"Tu as donné la variance, la moyenne des carrés des écarts : l'écart type en est la"
            r" racine carrée.")
M_P1_ETE = (r"Tu as calculé l'étendue, la plus grande valeur moins la plus petite : l'écart type"
            r" mesure les écarts à la moyenne.")
M_P1_MOY = r"C'est la moyenne des scores ; on demande l'écart type, qui mesure leur dispersion."
P1_SCORES = ' ; '.join('${{eval:m+' + str(a) + '+p*(' + str(b - a) + ')}}$'
                       for a, b in zip(P1_D0, P1_D1))
V_P1_0 = variation(
    r"Un club doit sélectionner l'un de ses deux archers pour une compétition. Il veut le plus"
    r" régulier. Voici les scores, sur $10$, des six dernières flèches de l'archer A :\n\n"
    + P1_SCORES + r"\n\nPour l'archer B, la calculatrice donne une moyenne de ${{eval:m+0.5;d}}$ et"
    r" un écart type de ${{eval:s-0.9+1.7*q;d}}$.\n\nCalcule, avec la calculatrice, l'écart type"
    r" $\sigma$ des scores de l'archer A.\n\n$\sigma=?$\n\nQuel archer le club doit-il"
    r" sélectionner ?\n\n```choix\nmelanger: non\n- l'archer A\n- l'archer B\n```",
    [var('m', '5|7'), var('p', '0|1'), var('q', '0|1'), var('s', 'eval:2+p')],
    [case('{{s}}', [erreur('{{eval:s^2}}', M_P1_VAR, 'Variance'),
                    erreur('{{eval:6+2*p}}', M_P1_ETE, 'Étendue'),
                    erreur('{{m}}', M_P1_MOY, 'Moyenne')]),
     case('{{eval:1-q}}')],
    [r"La moyenne des scores de A est ${{m}}$ ; les écarts à la moyenne sont "
     + ' ; '.join('${{eval:' + str(a) + '+p*(' + str(b - a) + ')}}$' for a, b in zip(P1_D0, P1_D1))
     + r".",
     r"$\sigma=\sqrt{\dfrac{ {{eval:6*s^2}} }{6}}=\sqrt{ {{eval:s^2}} }=" + PRIM
     + r"{ {{s}} }$ (la calculatrice l'affiche sous le nom $\sigma x$).",
     r"Le plus régulier a le plus petit écart type : ${{s}}$ pour A, ${{eval:s-0.9+1.7*q;d}}$ pour"
     r" B. Le club sélectionne " + PRIM_T("{{if:q==1|l'archer A|l'archer B}}")
     + r", même si sa moyenne n'est pas la plus grande."],
    r"Entre les scores dans une liste de la calculatrice, puis lis $\sigma x$ dans les statistiques"
    r" à une variable. Le plus régulier a les scores les moins dispersés.")
verifier('P1 v0', {'m': [5, 7], 'p': [0, 1], 'q': [0, 1]},
         lambda v: [(2 + v['p'], {'Variance': (2 + v['p']) ** 2, 'Étendue': 6 + 2 * v['p'],
                                   'Moyenne': v['m']})])

# v1 : deux machines. w = 0 : la machine A est décalée (moyenne trop grande, σ petit).
M_P1_SDD = (r"Le réglage décale toutes les masses de la même quantité : les écarts entre les"
            r" paquets ne changent pas, l'écart type non plus.")
M_P1_500 = r"C'est la nouvelle moyenne des masses ; on demande l'écart type, qui mesure leur dispersion."
M_P1_AUT = r"C'est l'écart type de l'autre machine ; on demande celui de la machine réglée."
V_P1_1 = variation(
    r"Deux machines remplissent des paquets de riz qui doivent peser $500$ g. On a pesé un grand"
    r" nombre de paquets de chaque machine.\n\n| | Moyenne (g) | Écart type (g) |\n|---|---|---|\n"
    r"| Machine A | ${{eval:500+dd*(1-w)}}$ | ${{eval:sd*(1-w)+ss*w}}$ |\n"
    r"| Machine B | ${{eval:500+dd*w}}$ | ${{eval:sd*w+ss*(1-w)}}$ |\n\n"
    r"Régler une machine ajoute ou retire la même masse à chaque paquet. Quelle machine suffit-il"
    r" de régler pour obtenir des paquets de $500$ g en moyenne, aux masses bien regroupées ?"
    r"\n\n```choix\nmelanger: non\n- la machine A\n- la machine B\n```\n\nOn règle cette machine"
    r" pour qu'elle mette ${{dd}}$ g de moins dans chaque paquet. Quel est alors l'écart type de"
    r" ses masses ?\n\n$?$ g",
    [var('w', '0|1'), var('dd', '3|4|5'), var('sd', '2|3'), var('ss', '8|10|12')],
    [case('{{w}}'),
     case('{{sd}}', [erreur('{{eval:sd-dd}}', M_P1_SDD, 'Décalage retiré à l\'écart type'),
                     erreur('500', M_P1_500, 'Nouvelle moyenne'),
                     erreur('{{ss}}', M_P1_AUT, 'Écart type de l\'autre machine')])],
    [r"La machine {{if:w==0|A|B}} a un petit écart type, ${{sd}}$ g : ses paquets sont"
     r" réguliers, mais trop lourds de ${{dd}}$ g en moyenne. La machine {{if:w==0|B|A}} a la bonne"
     r" moyenne, mais un écart type de ${{ss}}$ g : ses paquets sont très dispersés.",
     r"Un réglage décale toutes les masses : il corrige la moyenne, pas la dispersion. On règle "
     + PRIM_T('la machine {{if:w==0|A|B}}') + r".",
     r"Retirer ${{dd}}$ g à chaque paquet fait passer la moyenne à $500$ g et ne change pas les"
     r" écarts à la moyenne : l'écart type reste " + p(r"{{sd}}") + r" g."],
    r"Un réglage déplace toutes les masses de la même quantité : que change-t-il à la moyenne, et"
    r" aux écarts entre les paquets ?")
verifier('P1 v1', {'w': [0, 1], 'dd': [3, 4, 5], 'sd': [2, 3], 'ss': [8, 10, 12]},
         lambda v: [(v['sd'], {'Décalage': v['sd'] - v['dd'], 'Moyenne': 500,
                               'Autre': v['ss']})])

# v2 : deux lignes de bus, boîtes à moustaches. w = 0 : la ligne 1 est la plus régulière.
M_P1_Q3ME = (r"Tu as calculé $Q_3$ moins la médiane : l'écart interquartile va du premier au"
             r" troisième quartile, toute la largeur de la boîte.")
M_P1_MEQ1 = (r"Tu as calculé la médiane moins $Q_1$ : l'écart interquartile va du premier au"
             r" troisième quartile, toute la largeur de la boîte.")
M_P1_ETEN = (r"Tu as calculé l'étendue, d'une moustache à l'autre : l'écart interquartile est la"
             r" largeur de la boîte, $Q_3 - Q_1$.")


def boite(n):
    """Cinq valeurs de la ligne n (1 ou 2) : régulière (R) si n = 1 et w = 0, ou n = 2 et w = 1."""
    t = '(1-w)' if n == 1 else 'w'
    u = 'w' if n == 1 else '(1-w)'
    reg = ['aR', '2*qR', '2*qR+2*gR', '2*qR+2*gR+2*hR', '2*qR+2*gR+2*hR+2*kR']
    dis = ['0', '2*qD', '2*qD+2*gD', '2*qD+2*gD+2*hD', '2*qD+2*gD+2*hD+2*kD']
    return ['(' + a + ')*' + t + '+(' + b + ')*' + u for a, b in zip(reg, dis)]


B1, B2 = boite(1), boite(2)
V_P1_2 = variation(
    r"On a relevé pendant un mois les retards, en minutes, des bus de deux lignes. Voici leurs"
    r" boîtes à moustaches.\n\n```boite-a-moustaches\naxe: 0 à 30, de 2 en 2\ntitre: Retard (min)\n"
    "Ligne 1 = " + ' ; '.join('{{eval:' + x + '}}' for x in B1) + "\n"
    "Ligne 2 = " + ' ; '.join('{{eval:' + x + '}}' for x in B2) + "\n```\n\n"
    r"Quel est l'écart interquartile des retards de la ligne 1 ?\n\n$?$ min\n\nQuelle ligne a les"
    r" retards les plus réguliers ?\n\n```choix\nmelanger: non\n- la ligne 1\n- la ligne 2\n```",
    [var('w', '0|1'), var('aR', '0|2'), var('qR', '2|3'), var('gR', '1|2'), var('hR', '3|4'),
     var('kR', '3|4|5'), var('qD', '1|2'), var('gD', '2|3'), var('hD', '5|6'), var('kD', '1|2')],
    [case('{{eval:(2*gR+2*hR)*(1-w)+(2*gD+2*hD)*w}}', [
        erreur('{{eval:2*hR*(1-w)+2*hD*w}}', M_P1_Q3ME, 'Q3 moins la médiane'),
        erreur('{{eval:2*gR*(1-w)+2*gD*w}}', M_P1_MEQ1, 'Médiane moins Q1'),
        erreur('{{eval:(' + B1[4] + ')-(' + B1[0] + ')}}', M_P1_ETEN, 'Étendue')]),
     case('{{w}}')],
    [r"Ligne 1 : $Q_1={{eval:" + B1[1] + r"}}$ et $Q_3={{eval:" + B1[3] + r"}}$, donc"
     r" $Q_3-Q_1=" + PRIM + r"{ {{eval:(" + B1[3] + ")-(" + B1[1] + r")}} }$ min.",
     r"Ligne 2 : $Q_3-Q_1={{eval:" + B2[3] + r"}}-{{eval:" + B2[1] + r"}}={{eval:(" + B2[3]
     + ")-(" + B2[1] + r")}}$ min.",
     r"La boîte la plus étroite a les retards les moins dispersés : "
     + PRIM_T('la ligne {{if:w==0|1|2}}') + r" est la plus régulière."],
    r"L'écart interquartile est la largeur de la boîte : de $Q_1$, son bord gauche, à $Q_3$, son"
    r" bord droit.")


def calc_p1v2(v):
    w = v['w']
    reg = (v['gR'], v['hR'], 2 * v['qR'] + 2 * (v['gR'] + v['hR'] + v['kR']) - v['aR'])
    dis = (v['gD'], v['hD'], 2 * v['qD'] + 2 * (v['gD'] + v['hD'] + v['kD']))
    g, h, eten = dis if w else reg
    return [(2 * g + 2 * h, {'Q3 − Me': 2 * h, 'Me − Q1': 2 * g, 'Étendue': eten})]


verifier('P1 v2', {'w': [0, 1], 'aR': [0, 2], 'qR': [2, 3], 'gR': [1, 2], 'hR': [3, 4],
                   'kR': [3, 4, 5], 'qD': [1, 2], 'gD': [2, 3], 'hD': [5, 6], 'kD': [1, 2]},
         calc_p1v2)

VP0 = {'m': 5, 'p': 0, 'q': 1}
VP1 = {'w': 0, 'dd': 4, 'sd': 2, 'ss': 10}
VP2 = {'w': 0, 'aR': 2, 'qR': 2, 'gR': 1, 'hR': 3, 'kR': 4, 'qD': 1, 'gD': 2, 'hD': 5, 'kD': 2}
S_P1 = [
    spec('m 5, p 0, q 1 : σ = 2, archer A', 0, ['2', '0'], 'correct', VP0),
    spec('Archer B choisi (plus grande moyenne)', 0, ['2', '1'], 'incorrect', VP0),
    spec('Variance', 0, ['4', '0'], 'incorrect', VP0, M_P1_VAR),
    spec('Étendue', 0, ['6', '0'], 'incorrect', VP0, M_P1_ETE),
    spec('Moyenne', 0, ['5', '0'], 'incorrect', VP0, M_P1_MOY),
    spec('m 7, p 1, q 0 : σ = 3, archer B', 0, ['3', '1'], 'correct',
         {'m': 7, 'p': 1, 'q': 0}),
    spec('w 0, dd 4, sd 2, ss 10 : machine A, σ = 2', 1, ['0', '2'], 'correct', VP1),
    spec('Machine B choisie', 1, ['1', '2'], 'incorrect', VP1),
    spec('Décalage retiré à l\'écart type', 1, ['0', '-2'], 'incorrect', VP1, M_P1_SDD),
    spec('Nouvelle moyenne', 1, ['0', '500'], 'incorrect', VP1, M_P1_500),
    spec('Écart type de l\'autre machine', 1, ['0', '10'], 'incorrect', VP1, M_P1_AUT),
    spec('w 0 : écart interquartile 8, ligne 1', 2, ['8', '0'], 'correct', VP2),
    spec('Ligne 2 choisie', 2, ['8', '1'], 'incorrect', VP2),
    spec('Q3 moins la médiane', 2, ['6', '0'], 'incorrect', VP2, M_P1_Q3ME),
    spec('Médiane moins Q1', 2, ['2', '0'], 'incorrect', VP2, M_P1_MEQ1),
    spec('Étendue', 2, ['18', '0'], 'incorrect', VP2, M_P1_ETEN),
    spec('w 1 : écart interquartile de la ligne 1 (dispersée) 14, ligne 2', 2, ['14', '1'],
         'correct', {**VP2, 'w': 1}),
]
ajouter('P1-probleme-choisir-en-comparant-deux-series', modele(
    'Problème : choisir en comparant deux séries', N_IND, '2-382', 3,
    [V_P1_0, V_P1_1, V_P1_2], S_P1,
    'Deux archers (σ à la calculatrice, le plus régulier), deux machines (laquelle régler, σ'
    ' inchangé par le réglage), deux lignes de bus (boîtes à moustaches, écart interquartile, la'
    ' plus régulière)', delay=240, cours=False))

# =============================================================================================
# Histogramme et polygone des fréquences cumulées · Cours (2-372, 2-480)
# =============================================================================================

ajouter('C7-cours-carte-histogramme-et-polygone', modele(
    'Cours : histogramme et polygone des fréquences cumulées', N_REP, '2-372', 1,
    [carte_v(r"Comment représenter une série regroupée en classes de même amplitude ? Comment"
             r" construire le polygone des fréquences cumulées croissantes, et qu'y lit-on ?",
             [r"Une série continue est regroupée en **classes** de même amplitude, comme"
              r" $[10\,;20[$, $[20\,;30[$…",
              r"**Histogramme** : un rectangle par classe, de hauteur "
              + PRIM_T("proportionnelle à l'effectif") + r" de la classe.",
              r"**Polygone des fréquences cumulées croissantes** : on relie les points (borne"
              r" supérieure de la classe ; fréquence cumulée), en partant du point (borne"
              r" inférieure de la première classe ; $0$). Il monte jusqu'à " + p(r"1")
              + r", ou $100\,\%$.",
              r"On y lit une estimation de la **médiane** : l'abscisse du point d'ordonnée "
              + p(r"0{,}5") + r" ; et des quartiles, aux ordonnées $0{,}25$ et $0{,}75$."],
             "Pense à ce que représente la hauteur d'un rectangle, puis à ce qu'on cumule.")],
    [], 'Carte de cours : classes de même amplitude, histogramme (hauteur ∝ effectif), polygone des'
    ' fréquences cumulées (borne supérieure, départ à 0, arrivée à 1), médiane à 0,5, quartiles',
    carte=True))

H_C8 = ("Fréquence cumulée : la proportion des valeurs inférieures à une borne. Que fait-elle quand"
        " la borne augmente ?")
V_C8, S_C8 = serie_vf([
    (r"Vrai ou faux : dans un histogramme dont les classes ont la même amplitude, le plus haut"
     r" rectangle est celui de la classe de plus grand effectif.", True,
     [r"Les classes ont la même largeur : la hauteur est "
      + PRIM_T("proportionnelle à l'effectif") + r", donc le plus haut rectangle a le plus grand"
      r" effectif."]),
    (r"Vrai ou faux : le polygone des fréquences cumulées croissantes peut redescendre.", False,
     [r"On ajoute à chaque classe une fréquence positive ou nulle : les fréquences cumulées "
      + PRIM_T('ne diminuent jamais') + r"."]),
    (r"Vrai ou faux : le dernier point du polygone des fréquences cumulées croissantes a pour"
     r" ordonnée $1$, ou $100\,\%$.", True,
     [r"À la fin de la dernière classe, on a cumulé " + PRIM_T('toutes les valeurs')
      + r" : la fréquence cumulée vaut " + p(r"1") + r"."]),
    (r"Vrai ou faux : on place la fréquence cumulée d'une classe au centre de cette classe.", False,
     [r"On la place à la " + PRIM_T('borne supérieure') + r" de la classe : c'est la proportion"
      r" des valeurs inférieures à cette borne."]),
    (r"Vrai ou faux : sur le polygone des fréquences cumulées croissantes, la médiane se lit à"
     r" l'abscisse du point d'ordonnée $0{,}5$.", True,
     [r"La moitié des valeurs est inférieure à l'abscisse du point d'ordonnée " + p(r"0{,}5")
      + r" : c'est une estimation de la médiane."])],
    H_C8)
ajouter('C8-cours-vrai-faux-histogramme-et-polygone', modele(
    'Cours : histogramme et polygone, vrai ou faux', N_REP, '2-480', 1, V_C8, S_C8,
    'Vrai ou faux : plus haut rectangle = plus grand effectif, le polygone ne redescend pas,'
    ' dernier point à 1, fréquence cumulée à la borne supérieure (pas au centre), médiane à 0,5'))

# =============================================================================================
# Moyenne et médiane d'une série en classes · Cours (2-481, 2-381), Méthodes (2-380, 2-482),
# Applications (2-481), Problèmes (2-484)
# =============================================================================================

ajouter('C9-cours-carte-serie-en-classes-moyenne-et-mediane', modele(
    'Cours : série regroupée en classes, moyenne et médiane', N_MOY, '2-481', 1,
    [carte_v(r"Une série est regroupée en classes. Comment estimer sa moyenne ? Qu'est-ce que la"
             r" classe médiane, et comment estimer la médiane ?",
             [r"Si on suppose les valeurs **réparties uniformément** dans chaque classe, on"
              r" remplace chaque valeur par le " + PRIM_T('centre de sa classe') + r" : la moyenne"
              r" est la moyenne des centres pondérée par les effectifs.",
              r"Si on connaît la moyenne de chaque classe, la moyenne de la série est la moyenne de"
              r" ces moyennes, " + PRIM_T('pondérée par les effectifs') + r".",
              r"La **classe médiane** est la classe où l'effectif cumulé croissant atteint ou"
              r" dépasse la moitié de l'effectif total.",
              r"On estime la médiane en supposant la répartition uniforme dans la classe médiane :"
              r" si la classe $[a\,;b[$ contient $n$ valeurs et qu'il en manque $k$ pour atteindre"
              r" la moitié de l'effectif, la médiane est environ "
              + p(r"a+\dfrac{k}{n}\times(b-a)") + r"."],
             "Pense à ce qu'on suppose sur les valeurs à l'intérieur d'une classe.")],
    [], 'Carte de cours : répartition uniforme, centres pondérés par les effectifs, moyennes des'
    ' classes pondérées, classe médiane (effectif cumulé), médiane estimée par proportionnalité',
    carte=True))

H_C10 = ("Distingue la classe la plus remplie, la classe qui contient la valeur du milieu, et le"
         " centre d'une classe.")
V_C10, S_C10 = serie_vf([
    (r"Vrai ou faux : la classe médiane est la classe qui a le plus grand effectif.", False,
     [r"La classe de plus grand effectif est la " + PRIM_T('classe modale') + r". La classe"
      r" médiane est celle où l'effectif cumulé atteint la moitié de l'effectif total."]),
    (r"Vrai ou faux : la moyenne calculée avec les centres des classes est une valeur approchée de"
     r" la moyenne de la série.", True,
     [r"On remplace chaque valeur par le centre de sa classe : on obtient une "
      + PRIM_T('estimation') + r", pas la moyenne exacte."]),
    (r"Vrai ou faux : la moyenne d'une série regroupée en classes est la moyenne des centres des"
     r" classes.", False,
     [r"Chaque centre doit être " + PRIM_T("pondéré par l'effectif") + r" de sa classe : une"
      r" classe de $30$ valeurs compte plus qu'une classe de $2$ valeurs."]),
    (r"Vrai ou faux : la médiane estimée d'une série regroupée en classes se trouve dans la classe"
     r" médiane.", True,
     [r"La classe médiane est justement celle qui " + PRIM_T('contient la médiane') + r" : on"
      r" l'estime à l'intérieur de cette classe."]),
    (r"Vrai ou faux : le centre de la classe $[10\,;20[$ est $15$.", True,
     [r"Le centre est la moyenne des bornes : " + p(r"\dfrac{10+20}{2}=15") + r"."])],
    H_C10)
ajouter('C10-cours-vrai-faux-serie-en-classes', modele(
    'Cours : série regroupée en classes, vrai ou faux', N_MED, '2-381', 1, V_C10, S_C10,
    'Vrai ou faux : classe médiane ≠ classe modale, moyenne par les centres = estimation, centres'
    ' pondérés, la médiane estimée est dans la classe médiane, centre d\'une classe'))

H_M3 = "Moyenne : chaque classe compte selon son effectif. Médiane : on cumule jusqu'à la moitié."
V_M3, S_M3 = serie_choix([
    (r"On connaît, pour chaque classe, son effectif et la moyenne des valeurs de la classe. Comment"
     r" calculer la moyenne de la série ?",
     r"faire la moyenne des moyennes des classes, pondérée par les effectifs",
     [r"faire la moyenne des moyennes des classes, sans les effectifs",
      r"faire la moyenne pondérée des centres des classes, sans les moyennes données",
      r"diviser la somme des moyennes des classes par l'effectif total"],
     [r"Moyenne d'une classe × effectif = " + PRIM_T('somme des valeurs') + r" de la classe : on"
      r" additionne ces sommes et on divise par l'effectif total.",
      r"Sans les effectifs, une petite classe compte autant qu'une grande ; les centres ne donnent"
      r" qu'une estimation, moins précise que les moyennes données."],
     ('moyennes pondérées', ['sans les effectifs', 'centres', 'somme des moyennes / N'])),
    (r"On ne connaît que les classes et leurs effectifs. Comment estimer la moyenne ?",
     r"remplacer chaque valeur par le centre de sa classe, puis faire la moyenne pondérée par les"
     r" effectifs",
     [r"faire la moyenne des centres des classes",
      r"remplacer chaque valeur par la borne inférieure de sa classe",
      r"diviser l'effectif total par le nombre de classes"],
     [r"Les valeurs sont supposées réparties uniformément : chaque classe est représentée par son "
      + PRIM_T('centre') + r", compté autant de fois que son effectif.",
      r"La borne inférieure sous-estime chaque valeur ; l'effectif total divisé par le nombre de"
      r" classes est un effectif moyen, pas une valeur de la série."],
     ('centres pondérés', ['centres seuls', 'bornes inférieures', 'effectif moyen'])),
    (r"Comment trouver la classe médiane d'une série regroupée en classes ?",
     r"calculer les effectifs cumulés croissants, et chercher la classe où ils atteignent la"
     r" moitié de l'effectif total",
     [r"prendre la classe de plus grand effectif",
      r"prendre la classe du milieu du tableau",
      r"prendre la classe dont l'effectif est le plus proche de la moitié de l'effectif total"],
     [r"La médiane partage la série en deux moitiés : on " + PRIM_T('cumule') + r" les effectifs"
      r" jusqu'à atteindre la moitié de l'effectif total.",
      r"La classe de plus grand effectif est la classe modale ; la classe du milieu du tableau ne"
      r" tient pas compte des effectifs."],
     ('effectifs cumulés', ['classe modale', 'classe du milieu', 'effectif proche de N/2'])),
    (r"On connaît la classe médiane $[a\,;b[$. Comment estimer la médiane ?",
     r"avancer dans la classe en proportion des valeurs qui manquent pour atteindre la moitié de"
     r" l'effectif",
     [r"prendre le centre de la classe, $\dfrac{a+b}{2}$",
      r"prendre la borne inférieure $a$", r"prendre la borne supérieure $b$"],
     [r"On suppose les valeurs réparties uniformément dans la classe médiane : on y avance "
      + PRIM_T('proportionnellement') + r" au nombre de valeurs qui manquent pour atteindre la"
      r" moitié.",
      r"Le centre de la classe n'est la médiane estimée que si la moitié tombe pile au milieu de"
      r" la classe ; les bornes ne le sont presque jamais."],
     ('proportionnalité', ['centre', 'borne inférieure', 'borne supérieure'])),
    (r"On a le polygone des fréquences cumulées croissantes. Comment lire une estimation de la"
     r" médiane ?",
     r"lire l'abscisse du point du polygone d'ordonnée $0{,}5$",
     [r"lire l'ordonnée du point d'abscisse $0{,}5$",
      r"lire l'abscisse du point le plus haut",
      r"lire l'abscisse du point d'ordonnée $0{,}25$"],
     [r"La médiane est la valeur sous laquelle se trouve " + PRIM_T('la moitié') + r" des valeurs :"
      r" on part de $0{,}5$ sur l'axe des ordonnées et on lit l'abscisse.",
      r"Le point le plus haut est à $1$ : c'est la fin de la série ; l'ordonnée $0{,}25$ donne le"
      r" premier quartile."],
     ('abscisse du point d\'ordonnée 0,5', ['axes inversés', 'point le plus haut', 'quartile']))],
    H_M3)
ajouter('M3-methode-serie-en-classes-que-faire', modele(
    'Méthode : série regroupée en classes, que faire ?', N_MOY, '2-380', 2, V_M3, S_M3,
    'Choisir la démarche, sans calculer : moyennes des classes pondérées, centres pondérés, classe'
    ' médiane par les effectifs cumulés, médiane par proportionnalité, médiane sur le polygone'
    ' (pièges : centres sans les effectifs, classe de plus grand effectif)', delay=45))

H_M4 = "Commence par ce qui concerne toute la série, et finis par le calcul dans une seule classe."
M4_TAB = (r"| Durée (min) | Effectif |\n|---|---|\n| $[0\,;10[$ | $6$ |\n| $[10\,;20[$ | $14$ |\n"
          r"| $[20\,;30[$ | $20$ |\n| $[30\,;40[$ | $10$ |")
V_M4 = [
    ranger(r"On veut estimer la médiane d'une série regroupée en classes, en supposant les valeurs"
           r" réparties uniformément dans chaque classe. Remets les étapes dans l'ordre.",
           [r"Calculer l'effectif total $N$, puis sa moitié $\dfrac{N}{2}$.",
            r"Calculer les effectifs cumulés croissants.",
            r"Repérer la classe médiane : la première où l'effectif cumulé atteint $\dfrac{N}{2}$.",
            r"Calculer la part de la classe médiane à parcourir : le nombre de valeurs qui"
            r" manquent pour atteindre $\dfrac{N}{2}$, divisé par l'effectif de la classe.",
            r"Ajouter à la borne inférieure de la classe cette part multipliée par l'amplitude."],
           [r"D'abord toute la série : l'" + PRIM_T('effectif total') + r" et les effectifs"
            r" cumulés, qui désignent la classe médiane.",
            r"Puis le calcul dans cette seule classe : la " + PRIM_T('part à parcourir')
            + r", multipliée par l'amplitude, ajoutée à la borne inférieure."],
           H_M4),
    ranger(r"On a relevé la durée, en minutes, de $50$ appels :\n\n" + M4_TAB
           + r"\n\nOn veut estimer la médiane, en supposant les durées réparties uniformément dans"
           r" chaque classe. Remets les étapes dans l'ordre.",
           [r"$N=50$, donc $\dfrac{N}{2}=25$.",
            r"Effectifs cumulés croissants : $6$ ; $20$ ; $40$ ; $50$.",
            r"La classe médiane est $[20\,;30[$ : l'effectif cumulé y passe de $20$ à $40$.",
            r"Il manque $25-20=5$ valeurs sur les $20$ de la classe : on parcourt"
            r" $\dfrac{5}{20}=\dfrac{1}{4}$ de la classe.",
            r"Médiane $\approx 20+\dfrac{1}{4}\times 10=22{,}5$ min."],
           [r"$\dfrac{N}{2}=25$, puis les effectifs cumulés : la $25^{\text{e}}$ valeur est dans"
            r" la classe " + PRIM_T('[20 ; 30[') + r".",
            r"On y parcourt $\dfrac{1}{4}$ de l'amplitude $10$ : médiane $\approx"
            + PRIM + r"{22{,}5}$ min."],
           H_M4),
]
S_M4 = specs_ranger(0, ordre('M4-0')) + specs_ranger(1, ordre('M4-1'))
ajouter('M4-methode-estimer-la-mediane-ranger-les-etapes', modele(
    "Méthode : estimer la médiane d'une série en classes, ranger les étapes", N_MED, '2-482', 2,
    V_M4, S_M4,
    'Ranger : effectif total et moitié, effectifs cumulés, classe médiane, part à parcourir, borne'
    ' inférieure + part × amplitude (cas général, puis un tableau de 50 appels)', delay=60))

# --- A1 : série en classes lue sur un histogramme (2-481) -------------------------------------

M_BINF = (r"Tu as remplacé chaque classe par sa borne inférieure : prends son centre, au milieu des"
          r" deux bornes.")
M_BSUP = (r"Tu as remplacé chaque classe par sa borne supérieure : prends son centre, au milieu des"
          r" deux bornes.")
M_CSE = (r"Tu as fait la moyenne des centres sans tenir compte des effectifs : chaque centre compte"
         r" autant de fois que l'effectif de sa classe.")
M_DIVC = r"Tu as divisé par le nombre de classes : on divise par l'effectif total."


def centres(x0, h, k):
    """Centre de la classe k (0, 1, …) : x0 + (2k+1)h/2."""
    return '(' + x0 + '+' + str(2 * k + 1) + '*' + h + '/2)'


def erreurs_moyenne(somme, total, nb, x0, h, dk):
    """Trois erreurs d'une moyenne par les centres. La moyenne vaut (moyenne des centres)
    + dk × h / 20 : dk = 0, la moyenne des centres sans effectifs tombe sur la bonne réponse ;
    dk = 10, sur l'erreur des bornes inférieures. Dans ces deux cas (produit nul : la condition
    refuse « || »), on la remplace par les bornes supérieures."""
    rep = somme + '/' + total
    garde = dk + '*(' + dk + '-10)==0'
    return [
        erreur('{{eval:' + rep + '-' + h + '/2;d}}', M_BINF, 'Bornes inférieures'),
        erreur('{{if:' + garde + '|{{eval:' + rep + '+' + h + '/2;d}}|{{eval:' + x0 + '+' + str(nb)
               + '*' + h + '/2;d}}}}',
               '{{if:' + garde + '|' + M_BSUP + '|' + M_CSE + '}}',
               'Centres sans les effectifs (ou bornes supérieures)'),
        erreur('{{eval:' + somme + '/' + str(nb) + ';d}}', M_DIVC, 'Division par le nombre de'
               ' classes')]


# v0 : moyenne estimée lue sur un histogramme (5 classes, 20 élèves).
A1_N0 = ['n1', 'n2', 'n3', 'n4', 'n5']
A1_SOM0 = '(' + '+'.join(n + '*' + centres('x0', 'h', k) for k, n in enumerate(A1_N0)) + ')'
V_A1_0 = variation(
    r"L'histogramme ci-dessous donne le temps, en minutes, passé devant un écran un soir de"
    r" semaine par les $20$ élèves d'un groupe.\n\n"
    + bloc_classes('histogramme', 'x0', 'h', ['{{' + n + '}}' for n in A1_N0],
                   'Temps (min) ; Effectif',
                   'description: Histogramme de cinq classes de même amplitude.\n')
    + r"\n\nOn suppose les temps répartis uniformément dans chaque classe. Estime le temps"
    r" moyen.\n\nTemps moyen : $?$ min",
    [var('x0', '0|30|60'), var('h', '10|20'), var('n1', '1..3'), var('n2', '3..5'),
     var('n3', '5..7'), var('n4', '2..4'), var('n5', 'eval:20-n1-n2-n3-n4'),
     var('dk', 'eval:-2*n1-n2+n4+2*n5')],
    [case('{{eval:' + A1_SOM0 + '/20}}', erreurs_moyenne(A1_SOM0, '20', 5, 'x0', 'h', 'dk'),
          acceptDecimal=True)],
    [r"Hauteurs lues : ${{n1}}$ ; ${{n2}}$ ; ${{n3}}$ ; ${{n4}}$ ; ${{n5}}$ élèves, $20$ en tout."
     r" Centres des classes : "
     + ' ; '.join('${{eval:' + centres('x0', 'h', k) + '}}$' for k in range(5)) + r".",
     r"Temps moyen $\approx\dfrac{"
     + '+'.join('{{' + n + r'}}\times{{eval:' + centres('x0', 'h', k) + '}}'
                for k, n in enumerate(A1_N0))
     + r"}{20}=" + PRIM + r"{ {{eval:" + A1_SOM0 + r"/20;d}} }$ min."],
    r"Remplace chaque classe par son centre, compté autant de fois que la hauteur de son"
    r" rectangle.")


def calc_a1v0(v):
    n = [v['n1'], v['n2'], v['n3'], v['n4'], 20 - v['n1'] - v['n2'] - v['n3'] - v['n4']]
    x0, h = v['x0'], v['h']
    som = sum(Fr(nk) * (x0 + Fr(2 * k + 1, 2) * h) for k, nk in enumerate(n))
    rep = som / 20
    dk = -2 * n[0] - n[1] + n[3] + 2 * n[4]
    e2 = rep + Fr(h, 2) if dk * (dk - 10) == 0 else x0 + Fr(5 * h, 2)
    return [(rep, {'Bornes inf.': rep - Fr(h, 2), 'Centres seuls': e2, 'Div. 5': som / 5})]


verifier('A1 v0', {'x0': [0, 30, 60], 'h': [10, 20], 'n1': [1, 2, 3], 'n2': [3, 4, 5],
                   'n3': [5, 6, 7], 'n4': [2, 3, 4]}, calc_a1v0)

# v1 : effectif cumulé, puis classe médiane, lus sur un histogramme (5 classes).
M_A1_CL = (r"Tu n'as compté que la classe juste avant cette taille : ajoute les effectifs de toutes"
           r" les classes situées avant elle.")
M_A1_TROP = (r"Tu as compté une classe de trop : les joueurs de la classe qui commence à cette"
             r" taille ne mesurent pas moins qu'elle.")
M_A1_COMP = (r"Tu as compté les joueurs qui mesurent au moins cette taille : on demande ceux qui"
             r" mesurent moins.")
M_A1_TOUS = (r"Tu as compté tous les joueurs : on demande seulement ceux qui mesurent moins de cette"
             r" taille.")
# n1 + n2 = n4 + n5 : « au moins cette taille » vaudrait « une classe de trop » ; remplacée par
# l'effectif total.
A1_N1 = ['n1', 'n2', 'n3', 'n4', 'n5']
A1_CUM1 = ['n1', 'n1+n2', 'n1+n2+n3', 'n1+n2+n3+n4']
V_A1_1 = variation(
    r"L'histogramme ci-dessous donne la taille, en centimètres, des joueurs d'un club de"
    r" basket.\n\n"
    + bloc_classes('histogramme', 'x0', '5', ['{{' + n + '}}' for n in A1_N1],
                   'Taille (cm) ; Effectif',
                   'description: Histogramme de cinq classes de même amplitude.\n')
    + r"\n\nCombien de joueurs mesurent moins de ${{eval:x0+10}}$ cm ?\n\n$?$ joueurs\n\nQuelle"
    r" est la classe médiane ?\n\n```choix\nmelanger: non\n"
    + ''.join('- $' + classe(borne('x0', '5', k), borne('x0', '5', k + 1)) + '$\n'
              for k in range(5)) + '```',
    [var('x0', '150|155|160'), var('n1', '2..4'), var('n2', '3..6'), var('n3', '4..8'),
     var('n4', '3..6'), var('n5', '1..4'), var('nt', 'eval:n1+n2+n3+n4+n5'),
     var('mc', 'eval:' + '+'.join('min(1,max(0,nt-2*(' + c + ')))' for c in A1_CUM1))],
    [case('{{eval:n1+n2}}', [erreur('{{n2}}', M_A1_CL, 'Une seule classe'),
                             erreur('{{eval:n1+n2+n3}}', M_A1_TROP, 'Une classe de trop'),
                             erreur('{{if:n1+n2==n4+n5|{{nt}}|{{eval:nt-n1-n2}}}}',
                                    '{{if:n1+n2==n4+n5|' + M_A1_TOUS + '|' + M_A1_COMP + '}}',
                                    'Au moins cette taille (ou tous les joueurs)')]),
     case('{{mc}}')],
    [r"Les joueurs de moins de ${{eval:x0+10}}$ cm sont dans les deux premières classes : "
     + p(r"{{n1}}+{{n2}}={{eval:n1+n2}}") + r" joueurs.",
     r"Effectif total : ${{nt}}$, dont la moitié est ${{eval:nt/2;d}}$. Effectifs cumulés"
     r" croissants : " + ' ; '.join('${{eval:' + c + '}}$' for c in A1_CUM1) + r" ; ${{nt}}$.",
     r"La classe médiane est la première où l'effectif cumulé dépasse ${{eval:nt/2;d}}$ : "
     + p(classe('x0+5*mc', 'x0+5*mc+5')) + r"."],
    r"Les effectifs se lisent sur la hauteur des rectangles. Pour la classe médiane, cumule les"
    r" effectifs jusqu'à la moitié de l'effectif total.",
    ['nt != 2*(' + c + ')' for c in A1_CUM1])


def calc_a1v1(v):
    n1, n2, n3 = v['n1'], v['n2'], v['n3']
    nt = n1 + n2 + n3 + v['n4'] + v['n5']
    comp = nt if n1 + n2 == v['n4'] + v['n5'] else nt - n1 - n2
    return [(n1 + n2, {'Une classe': n2, 'Une de trop': n1 + n2 + n3, 'Complément': comp})]


def cond_a1v1(v):
    n = [v['n1'], v['n2'], v['n3'], v['n4'], v['n5']]
    cum = list(itertools.accumulate(n))
    return all(2 * c != cum[-1] for c in cum[:4])


verifier('A1 v1', {'x0': [150], 'n1': [2, 3, 4], 'n2': [3, 4, 5, 6], 'n3': list(range(4, 9)),
                   'n4': [3, 4, 5, 6], 'n5': [1, 2, 3, 4]}, calc_a1v1, cond_a1v1)

# v2 : médiane estimée à partir d'un tableau d'effectifs cumulés (100 trajets).
M_A1_CEN = (r"Tu as pris le centre de la classe médiane : avance dans la classe en proportion des"
            r" valeurs qui manquent pour atteindre la moitié.")
M_A1_BI = (r"Tu as donné la borne inférieure de la classe médiane : ajoute la part de la classe qu'il"
           r" faut parcourir pour atteindre la moitié.")
M_A1_INV = (r"Tu as pris la part de la classe à l'envers : compte les valeurs qui manquent pour"
            r" atteindre la moitié, depuis la borne inférieure.")
A1_CUM2 = ['c-w', 'c', 'c+nn', '100-v', '100']
V_A1_2 = variation(
    r"On a relevé la durée, en minutes, de $100$ trajets entre le domicile et le lycée. Voici les"
    r" effectifs cumulés croissants.\n\n| Durée (min) | Effectif cumulé |\n|---|---|\n"
    + ''.join('| $' + classe(borne('x0', 'h', k), borne('x0', 'h', k + 1)) + '$ | ${{eval:' + c
              + '}}$ |\n' for k, c in enumerate(A1_CUM2))
    + r"\nOn suppose les durées réparties uniformément dans chaque classe. Estime la médiane.\n\n"
    r"Médiane : $?$ min",
    [var('x0', '0|10|20'), var('h', '10|20'), var('nn', '20|40'), var('u', '1|3'),
     var('w', '10|15'), var('v', '5|10'), var('c', 'eval:50-u*nn/4')],
    [case('{{eval:x0+2*h+u*h/4}}', [
        erreur('{{eval:x0+5*h/2}}', M_A1_CEN, 'Centre de la classe médiane'),
        erreur('{{eval:x0+2*h}}', M_A1_BI, 'Borne inférieure'),
        erreur('{{eval:x0+3*h-u*h/4;d}}', M_A1_INV, 'Proportion à l\'envers')],
        acceptDecimal=True)],
    [r"La moitié de l'effectif est $50$ : l'effectif cumulé passe de ${{c}}$ à ${{eval:c+nn}}$"
     r" dans la classe $" + classe('x0+2*h', 'x0+3*h') + r"$, la classe médiane, qui contient"
     r" ${{nn}}$ trajets.",
     r"Il manque $50-{{c}}={{eval:50-c}}$ trajets pour atteindre $50$ : on parcourt"
     r" $\dfrac{ {{eval:50-c}} }{ {{nn}} }$ de la classe.",
     r"Médiane $\approx {{eval:x0+2*h}}+\dfrac{ {{eval:50-c}} }{ {{nn}} }\times {{h}}="
     + PRIM + r"{ {{eval:x0+2*h+u*h/4;d}} }$ min."],
    r"Repère la classe où l'effectif cumulé dépasse $50$, puis avance dans cette classe en"
    r" proportion des trajets qui manquent.")
verifier('A1 v2', {'x0': [0, 10, 20], 'h': [10, 20], 'nn': [20, 40], 'u': [1, 3], 'w': [10, 15],
                   'v': [5, 10]},
         lambda v: [(v['x0'] + 2 * v['h'] + Fr(v['u'] * v['h'], 4),
                     {'Centre': v['x0'] + Fr(5 * v['h'], 2), 'Borne inf.': v['x0'] + 2 * v['h'],
                      'Envers': v['x0'] + 3 * v['h'] - Fr(v['u'] * v['h'], 4)})],
         lambda v: 0 < 50 - v['u'] * v['nn'] // 4 - v['w'] and 50 - v['u'] * v['nn'] // 4 + v['nn']
         < 100 - v['v'])

VA0 = {'x0': 30, 'h': 10, 'n1': 2, 'n2': 4, 'n3': 6, 'n4': 3}       # 30;40… : n5 = 5, dk = 5
VA0G = {'x0': 0, 'h': 10, 'n1': 3, 'n2': 5, 'n3': 5, 'n4': 3}       # n5 = 4, dk = −2−… = 0
VA1 = {'x0': 155, 'n1': 3, 'n2': 5, 'n3': 6, 'n4': 4, 'n5': 1}     # nt 19, classe médiane 3e
VA2 = {'x0': 10, 'h': 10, 'nn': 40, 'u': 1, 'w': 10, 'v': 5}       # c = 40
S_A1 = [
    spec('x0 30, h 10 : moyenne 57,5', 0, ['57,5'], 'correct', VA0),
    spec('Moyenne en fraction', 0, ['\\frac{115}{2}'], 'correct', VA0),
    spec('Bornes inférieures', 0, ['52,5'], 'incorrect', VA0, M_BINF),
    spec('Centres sans les effectifs', 0, ['55'], 'incorrect', VA0, M_CSE),
    spec('Division par le nombre de classes', 0, ['230'], 'incorrect', VA0, M_DIVC),
    spec('Garde : centres sans effectifs = moyenne (dk = 0) → bornes supérieures', 0, ['30'],
         'incorrect', VA0G, M_BSUP),
    spec('Garde : moyenne 25', 0, ['25'], 'correct', VA0G),
    spec('x0 155 : 8 joueurs, classe médiane [165 ; 170[', 1, ['8', '2'], 'correct', VA1),
    spec('Classe précédente choisie', 1, ['8', '1'], 'incorrect', VA1),
    spec('Une seule classe', 1, ['5', '2'], 'incorrect', VA1, M_A1_CL),
    spec('Une classe de trop', 1, ['14', '2'], 'incorrect', VA1, M_A1_TROP),
    spec('Au moins cette taille', 1, ['11', '2'], 'incorrect', VA1, M_A1_COMP),
    spec('x0 10, h 10, c 40 : médiane 32,5', 2, ['32,5'], 'correct', VA2),
    spec('Médiane en fraction', 2, ['\\frac{65}{2}'], 'correct', VA2),
    spec('Centre de la classe médiane', 2, ['35'], 'incorrect', VA2, M_A1_CEN),
    spec('Borne inférieure', 2, ['30'], 'incorrect', VA2, M_A1_BI),
    spec('Proportion à l\'envers', 2, ['37,5'], 'incorrect', VA2, M_A1_INV),
]
ajouter('A1-serie-en-classes-lue-sur-un-histogramme', modele(
    'Série en classes lue sur un histogramme', N_MOY, '2-481', 2, [V_A1_0, V_A1_1, V_A1_2], S_A1,
    'Moyenne estimée par les centres lue sur un histogramme ; effectif cumulé et classe médiane lus'
    ' sur un histogramme ; médiane estimée depuis un tableau d\'effectifs cumulés',
    delay=180, cours=False))

# --- P2 : comparer deux séries regroupées en classes (2-484) ----------------------------------

# v0 : deux histogrammes (temps sur 2 km de deux classes, 20 élèves chacune, 4 classes).
P2_NA = ['n1', 'n2', 'n3', 'n4']
P2_NB = ['m1', 'm2', 'm3', 'm4']
P2_SA = '(' + '+'.join(n + '*' + centres('x0', '2', k) for k, n in enumerate(P2_NA)) + ')'
P2_SB = '(' + '+'.join(n + '*' + centres('x0', '2', k) for k, n in enumerate(P2_NB)) + ')'
P2_VARS_AB = [var('n1', '2..4'), var('n2', '4..7'), var('n3', '4..7'),
              var('n4', 'eval:20-n1-n2-n3'), var('m1', '1..3'), var('m2', '3..6'),
              var('m3', '5..8'), var('m4', 'eval:20-m1-m2-m3'), var('dk', 'eval:n2+2*n3+3*n4-30')]
V_P2_0 = variation(
    r"Les $20$ élèves de la classe A et les $20$ élèves de la classe B ont couru $2$ km. Voici les"
    r" histogrammes de leurs temps, en minutes.\n\n"
    + bloc_classes('histogramme', 'x0', '2', ['{{' + n + '}}' for n in P2_NA],
                   'Temps (min) ; Effectif', 'titre: Classe A\n')
    + r"\n\n"
    + bloc_classes('histogramme', 'x0', '2', ['{{' + n + '}}' for n in P2_NB],
                   'Temps (min) ; Effectif', 'titre: Classe B\n')
    + r"\n\nOn suppose les temps répartis uniformément dans chaque classe. Estime le temps moyen"
    r" de la classe A.\n\nClasse A : $?$ min\n\nEstime le temps moyen de la classe B.\n\n"
    r"Classe B : $?$ min\n\nQuelle classe a été la plus rapide en moyenne ?\n\n```choix\n"
    r"melanger: non\n- la classe A\n- la classe B\n```",
    [var('x0', '8|10')] + P2_VARS_AB + [var('dj', 'eval:m2+2*m3+3*m4-30')],
    [case('{{eval:' + P2_SA + '/20}}', erreurs_moyenne(P2_SA, '20', 4, 'x0', '2', 'dk'),
          acceptDecimal=True),
     case('{{eval:' + P2_SB + '/20}}', erreurs_moyenne(P2_SB, '20', 4, 'x0', '2', 'dj'),
          acceptDecimal=True),
     case('{{if:' + P2_SA + '<' + P2_SB + '|0|1}}')],
    [r"Centres des classes : " + ' ; '.join('${{eval:' + centres('x0', '2', k) + '}}$'
                                             for k in range(4))
     + r". Classe A : $\dfrac{"
     + '+'.join('{{' + n + r'}}\times{{eval:' + centres('x0', '2', k) + '}}'
                for k, n in enumerate(P2_NA))
     + r"}{20}=" + PRIM + r"{ {{eval:" + P2_SA + r"/20;d}} }$ min.",
     r"Classe B : $\dfrac{"
     + '+'.join('{{' + n + r'}}\times{{eval:' + centres('x0', '2', k) + '}}'
                for k, n in enumerate(P2_NB))
     + r"}{20}=" + PRIM + r"{ {{eval:" + P2_SB + r"/20;d}} }$ min.",
     r"Le plus petit temps moyen est le plus rapide : "
     + PRIM_T('la classe {{if:' + P2_SA + '<' + P2_SB + '|A|B}}') + r"."],
    r"Pour chaque classe, remplace chaque intervalle par son centre, compté autant de fois que la"
    r" hauteur de son rectangle. Plus rapide veut dire un temps plus petit.",
    [P2_SA + ' != ' + P2_SB])


def moy_classes(n, x0, h):
    som = sum(Fr(nk) * (x0 + Fr(2 * k + 1, 2) * h) for k, nk in enumerate(n))
    return som, som / sum(n)


def erreurs_py(n, x0, h):
    som, rep = moy_classes(n, x0, h)
    nb = len(n)
    centre_seul = x0 + Fr(nb * h, 2)
    dk = (rep - centre_seul) * 20 / h
    e2 = rep + Fr(h, 2) if dk * (dk - 10) == 0 else centre_seul
    return (rep, {'Bornes inf.': rep - Fr(h, 2), 'Centres seuls': e2, 'Div. classes': som / nb})


def calc_p2v0(v, h=2):
    na = [v['n1'], v['n2'], v['n3'], 20 - v['n1'] - v['n2'] - v['n3']]
    nb = [v['m1'], v['m2'], v['m3'], 20 - v['m1'] - v['m2'] - v['m3']]
    return [erreurs_py(na, v['x0'], h), erreurs_py(nb, v['x0'], h)]


def cond_p2(v, h=2):
    na = [v['n1'], v['n2'], v['n3'], 20 - v['n1'] - v['n2'] - v['n3']]
    nb = [v['m1'], v['m2'], v['m3'], 20 - v['m1'] - v['m2'] - v['m3']]
    return moy_classes(na, v['x0'], h)[1] != moy_classes(nb, v['x0'], h)[1]


DOM_AB = {'n1': [2, 3, 4], 'n2': [4, 5, 6, 7], 'n3': [4, 5, 6, 7], 'm1': [1, 2, 3],
          'm2': [3, 4, 5, 6], 'm3': [5, 6, 7, 8]}
verifier('P2 v0', {'x0': [8, 10], **DOM_AB}, calc_p2v0, cond_p2)

# v1 : deux polygones des fréquences cumulées (durées de vie de deux ampoules, 100 chacune).
# t = 0 : la médiane de A est à 2h (Q1 à h), celle de B à 3h (Q1 à 2h) ; t = 1 : l'inverse.
M_P2_50 = (r"Tu as donné la fréquence cumulée, 50 % : la médiane est une durée, l'abscisse du point"
           r" d'ordonnée 50 %.")
M_P2_Q1 = (r"Tu as lu l'abscisse du point d'ordonnée 25 % : c'est le premier quartile ; la médiane"
           r" se lit à 50 %.")
M_P2_MIL = (r"Tu as pris le milieu de l'axe des durées : la médiane se lit sur le polygone, à"
            r" l'ordonnée 50 %.")


def cumuls(t):
    """Cumuls (en %) aux bornes 1 à 4 ; t = expression qui vaut 0 (médiane en 2h) ou 1 (en 3h)."""
    deux = ['25', '50', 'f3', 'f4']
    trois = ['g1', '25', '50', 'g4']
    return ['(' + a + ')*(1-' + t + ')+(' + b + ')*' + t for a, b in zip(deux, trois)]


def effectifs(cum):
    bornes = ['0'] + cum + ['100']
    return ['{{eval:(' + b + ')-(' + a + ')}}' for a, b in zip(bornes, bornes[1:])]


CA, CB = cumuls('t'), cumuls('(1-t)')
V_P2_1 = variation(
    r"Un magasin compare deux modèles d'ampoules, A et B. On a mesuré la durée de vie, en heures,"
    r" de $100$ ampoules de chaque modèle. Voici les polygones des fréquences cumulées"
    r" croissantes.\n\n"
    + bloc_classes('frequences-cumulees', '0', 'h', effectifs(CA),
                   'Durée de vie (h) ; Fréquence cumulée', 'titre: Ampoules A\n')
    + r"\n\n"
    + bloc_classes('frequences-cumulees', '0', 'h', effectifs(CB),
                   'Durée de vie (h) ; Fréquence cumulée', 'titre: Ampoules B\n')
    + r"\n\nLis une estimation de la durée de vie médiane des ampoules A.\n\nA : $?$ h\n\nLis une"
    r" estimation de la durée de vie médiane des ampoules B.\n\nB : $?$ h\n\nQuel modèle le"
    r" magasin doit-il choisir pour que la moitié de ses ampoules dure le plus longtemps"
    r" possible ?\n\n```choix\nmelanger: non\n- le modèle A\n- le modèle B\n```",
    [var('h', '300|400|500'), var('t', '0|1'), var('f3', '70|80'), var('f4', '90|95'),
     var('g1', '5|10'), var('g4', '80|90')],
    [case('{{eval:(2+t)*h}}', [erreur('50', M_P2_50, 'Fréquence au lieu de la durée'),
                               erreur('{{eval:(1+t)*h}}', M_P2_Q1, 'Lecture à 25 %'),
                               erreur('{{eval:5*h/2}}', M_P2_MIL, 'Milieu de l\'axe')]),
     case('{{eval:(3-t)*h}}', [erreur('50', M_P2_50, 'Fréquence au lieu de la durée'),
                               erreur('{{eval:(2-t)*h}}', M_P2_Q1, 'Lecture à 25 %'),
                               erreur('{{eval:5*h/2}}', M_P2_MIL, 'Milieu de l\'axe')]),
     case('{{eval:1-t}}')],
    [r"On part de $50\,\%$ sur l'axe des ordonnées et on lit l'abscisse du point du polygone :"
     r" pour A, " + p(r"{{eval:(2+t)*h}}") + r" h ; pour B, " + p(r"{{eval:(3-t)*h}}") + r" h.",
     r"La moitié des ampoules {{if:t==1|A|B}} durent plus de ${{eval:3*h}}$ h, contre"
     r" ${{eval:2*h}}$ h pour les ampoules {{if:t==1|B|A}} : le magasin choisit "
     + PRIM_T('le modèle {{if:t==1|A|B}}') + r"."],
    r"La médiane se lit sur l'axe des abscisses, sous le point du polygone d'ordonnée $50\,\%$.")
verifier('P2 v1', {'h': [300, 400, 500], 't': [0, 1]},
         lambda v: [((2 + v['t']) * v['h'], {'50': 50, 'Q1': (1 + v['t']) * v['h'],
                                              'Milieu': Fr(5 * v['h'], 2)}),
                    ((3 - v['t']) * v['h'], {'50': 50, 'Q1': (2 - v['t']) * v['h'],
                                              'Milieu': Fr(5 * v['h'], 2)})])

# v2 : tableau en classes de deux usines (masses de pièces, 20 pièces chacune, 4 classes).
P2_SA2 = '(' + '+'.join(n + '*' + centres('x0', 'h', k) for k, n in enumerate(P2_NA)) + ')'
P2_SB2 = '(' + '+'.join(n + '*' + centres('x0', 'h', k) for k, n in enumerate(P2_NB)) + ')'
P2_CUMB = ['m1', 'm1+m2', 'm1+m2+m3']
V_P2_2 = variation(
    r"Deux usines fabriquent la même pièce. On a pesé $20$ pièces de chaque usine ; voici la"
    r" répartition de leurs masses, en grammes.\n\n| Masse (g) | Usine A | Usine B |\n|---|---|---|\n"
    + ''.join('| $' + classe(borne('x0', 'h', k), borne('x0', 'h', k + 1)) + '$ | ${{' + a
              + '}}$ | ${{' + b + '}}$ |\n' for k, (a, b) in enumerate(zip(P2_NA, P2_NB)))
    + r"\nOn suppose les masses réparties uniformément dans chaque classe. Estime la masse moyenne"
    r" des pièces de l'usine A.\n\nUsine A : $?$ g\n\nLa masse moyenne estimée des pièces de"
    r" l'usine B est ${{eval:" + P2_SB2 + r"/20;d}}$ g. Quelle usine fabrique les pièces les plus"
    r" lourdes en moyenne ?\n\n```choix\nmelanger: non\n- l'usine A\n- l'usine B\n```\n\nQuelle est"
    r" la classe médiane des masses de l'usine B ?\n\n```choix\nmelanger: non\n"
    + ''.join('- $' + classe(borne('x0', 'h', k), borne('x0', 'h', k + 1)) + '$\n'
              for k in range(4)) + '```',
    [var('x0', '180|190|200'), var('h', '4|6')] + P2_VARS_AB
    + [var('mc', 'eval:' + '+'.join('min(1,max(0,20-2*(' + c + ')))' for c in P2_CUMB))],
    [case('{{eval:' + P2_SA2 + '/20}}', erreurs_moyenne(P2_SA2, '20', 4, 'x0', 'h', 'dk'),
          acceptDecimal=True),
     case('{{if:' + P2_SA2 + '>' + P2_SB2 + '|0|1}}'),
     case('{{mc}}')],
    [r"Centres des classes : " + ' ; '.join('${{eval:' + centres('x0', 'h', k) + '}}$'
                                             for k in range(4))
     + r". Usine A : $\dfrac{"
     + '+'.join('{{' + n + r'}}\times{{eval:' + centres('x0', 'h', k) + '}}'
                for k, n in enumerate(P2_NA))
     + r"}{20}=" + PRIM + r"{ {{eval:" + P2_SA2 + r"/20;d}} }$ g.",
     r"Contre ${{eval:" + P2_SB2 + r"/20;d}}$ g pour B : les pièces les plus lourdes en moyenne"
     r" viennent de " + PRIM_T("l'usine {{if:" + P2_SA2 + '>' + P2_SB2 + "|A|B}}") + r".",
     r"Usine B : effectifs cumulés " + ' ; '.join('${{eval:' + c + '}}$' for c in P2_CUMB)
     + r" ; $20$. La moitié, $10$, est atteinte dans la classe "
     + p(classe('x0+mc*h', 'x0+mc*h+h')) + r", la classe médiane."],
    r"Remplace chaque classe par son centre, compté autant de fois que son effectif. Pour la classe"
    r" médiane, cumule les effectifs jusqu'à la moitié, $10$.",
    [P2_SA2 + ' != ' + P2_SB2] + ['2*(' + c + ') != 20' for c in P2_CUMB])


def calc_p2v2(v):
    na = [v['n1'], v['n2'], v['n3'], 20 - v['n1'] - v['n2'] - v['n3']]
    return [erreurs_py(na, v['x0'], v['h'])]


def cond_p2v2(v):
    nb = [v['m1'], v['m2'], v['m3']]
    cum = list(itertools.accumulate(nb))
    return cond_p2(v, v['h']) and all(c != 10 for c in cum)


verifier('P2 v2', {'x0': [180, 190, 200], 'h': [4, 6], **DOM_AB}, calc_p2v2, cond_p2v2)

VQ0 = {'x0': 10, 'n1': 3, 'n2': 6, 'n3': 5, 'm1': 2, 'm2': 4, 'm3': 6}   # n4 6, m4 8 ; B : dj = 10
VQ1 = {'h': 400, 't': 0, 'f3': 80, 'f4': 95, 'g1': 10, 'g4': 90}
VQ2 = {'x0': 200, 'h': 4, 'n1': 3, 'n2': 6, 'n3': 5, 'm1': 2, 'm2': 4, 'm3': 6}
S_P2 = [
    spec('x0 10 : A 14,4 min, B 15 min, classe A', 0, ['14,4', '15', '0'], 'correct', VQ0),
    spec('Classe B choisie', 0, ['14,4', '15', '1'], 'incorrect', VQ0),
    spec('Bornes inférieures (A)', 0, ['13,4', '15', '0'], 'incorrect', VQ0, M_BINF),
    spec('Centres sans les effectifs (A)', 0, ['14', '15', '0'], 'incorrect', VQ0, M_CSE),
    spec('Division par le nombre de classes (A)', 0, ['72', '15', '0'], 'incorrect', VQ0,
         M_DIVC),
    spec('Bornes inférieures (B)', 0, ['14,4', '14', '0'], 'incorrect', VQ0, M_BINF),
    spec('Garde (B, dj = 10) : bornes supérieures', 0, ['14,4', '16', '0'], 'incorrect', VQ0,
         M_BSUP),
    spec('Division par le nombre de classes (B)', 0, ['14,4', '75', '0'], 'incorrect', VQ0,
         M_DIVC),
    spec('h 400, t 0 : A 800 h, B 1 200 h, modèle B', 1, ['800', '1200', '1'], 'correct', VQ1),
    spec('Modèle A choisi', 1, ['800', '1200', '0'], 'incorrect', VQ1),
    spec('Fréquence au lieu de la durée (A)', 1, ['50', '1200', '1'], 'incorrect', VQ1, M_P2_50),
    spec('Lecture à 25 % (A)', 1, ['400', '1200', '1'], 'incorrect', VQ1, M_P2_Q1),
    spec('Milieu de l\'axe (A)', 1, ['1000', '1200', '1'], 'incorrect', VQ1, M_P2_MIL),
    spec('Fréquence au lieu de la durée (B)', 1, ['800', '50', '1'], 'incorrect', VQ1, M_P2_50),
    spec('Lecture à 25 % (B)', 1, ['800', '800', '1'], 'incorrect', VQ1, M_P2_Q1),
    spec('Milieu de l\'axe (B)', 1, ['800', '1000', '1'], 'incorrect', VQ1, M_P2_MIL),
    spec('x0 200, h 4 : A 208,8 g, usine B, classe médiane [208 ; 212[', 2, ['208,8', '1', '2'],
         'correct', VQ2),
    spec('Usine choisie à l\'envers', 2, ['208,8', '0', '2'], 'incorrect', VQ2),
    spec('Classe modale de B choisie', 2, ['208,8', '1', '3'], 'incorrect', VQ2),
    spec('Bornes inférieures', 2, ['206,8', '1', '2'], 'incorrect', VQ2, M_BINF),
    spec('Centres sans les effectifs', 2, ['208', '1', '2'], 'incorrect', VQ2, M_CSE),
    spec('Division par le nombre de classes', 2, ['1044', '1', '2'], 'incorrect', VQ2, M_DIVC),
]
ajouter('P2-probleme-comparer-deux-series-en-classes', modele(
    'Problème : comparer deux séries regroupées en classes', N_IND, '2-484', 3,
    [V_P2_0, V_P2_1, V_P2_2], S_P2,
    'Deux histogrammes (temps moyens estimés, la classe la plus rapide) ; deux polygones des'
    ' fréquences cumulées (médianes lues, quelle ampoule choisir) ; deux usines en tableau (masse'
    ' moyenne estimée, la plus lourde, classe médiane)', delay=300, cours=False))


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


verifier_tirages()
for nom, m in MODELES:
    ecrire(nom, m)
print(len(MODELES), 'modèles écrits dans', DOSSIER)
