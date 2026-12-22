"""Écrit les 12 modèles neufs du chantier series-1gen-lineaire (1re générale, « Ajouter la même
quantité : la variation linéaire ») dans scripts/questions/1gen-series-lineaire/.

Phase 0 : docs/wip/series-1gen-lineaire-progress.md, section « Lot des modèles : phase 0 »
(C1 à C3, M1 à M4, A1, P1 à P4), validée par David le 2026-12-15 ; contenu : la composition validée,
docs/wip/questions/series-1gen-lineaire-composition.py.

Formes : comme le lot series-seconde-droites (vrai/faux `melanger: non` ; choix simple, bonne
proposition en premier ; étapes à ranger et associer, places des specs relevées par
scripts/questions/ranger-attendus.ts). A1, P1 à P4 : trois erreurs prévues par case d'écriture,
vérifiées sur tous les tirages par la fonction `verifier` ci-dessous (aucune n'égale la bonne
réponse, deux erreurs d'une case jamais égales). Notation u(n). Aucune variable `e` (Euler).

Usage : python3 docs/wip/questions/series-1gen-lineaire.py scripts/questions/1gen-series-lineaire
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


def pm(x):
    """Formule mise en couleur, DÉJÀ entre dollars."""
    return PRIM + '{' + x + '}'


def PRIM_T(mots):
    """Mots mis en couleur : \\textcolor toujours entre dollars."""
    return '$' + PRIM + r'{\text{' + mots + '}}$'


# ---------------------------------------------------------------------------------------------
# Briques
# ---------------------------------------------------------------------------------------------


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def obtenu(message):
    """Message tel que le juge le rend (question:specs, « obtenu »)."""
    return message


def spec(desc, vi, answers, status, variables=None, message=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = obtenu(message)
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
    jamais égales. `domaines` : {variable: liste de valeurs} ; les autres fonctions reçoivent un
    dict des variables (Fraction)."""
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


# Places des étapes à ranger et des cibles à associer dans l'ordre AFFICHÉ, relevées par
# scripts/questions/ranger-attendus.ts (tirage fixe des specs).
ORDRES = json.loads('{"M4-0":["3","0","1","2"],"M4-1":["3","0","1","2"],"C2-0":["2","0","2","0"],"C2-1":["2","0","2","0"]}')


def ordre(cle, n=4):
    return ORDRES.get(cle, [str(k) for k in range(n)])


N_EXPR = 'Fonctions > Fonctions affines > expression et droite'
N_TG = 'Suites > Suites arithmétiques > terme général'
N_MOD = "Suites > Modèles d'évolution"
N_SEUIL = "Suites > Modèles d'évolution > seuil"

R = lambda a, b: list(range(a, b + 1))  # noqa: E731

# =============================================================================================
# Fonctions affines › expression et droite
# =============================================================================================

# --- C1 : sens de variation d'une fonction affine (1GEN-051) ---------------------------------

H_C1 = "Regarde le signe du coefficient de $x$ : c'est lui qui dit si l'on monte ou si l'on descend."
V_C1 = [
    choix(r"La fonction $f$ définie sur $\mathbb{R}$ par $f(x)={{m}}x{{p;+}}$ est :",
          r"croissante",
          [r"décroissante", r"constante", r"croissante puis décroissante"],
          [r"Le coefficient directeur " + p('m={{m}}') + r" est positif : $f$ est "
           + PRIM_T('croissante') + r" sur $\mathbb{R}$.",
           r"L'ordonnée à l'origine ${{p}}$ ne joue aucun rôle dans le sens de variation : elle"
           r" dit seulement où la droite coupe l'axe des ordonnées."],
          H_C1, [var('m', '2..9'), var('p', '-9..-1')]),
    choix(r"La fonction $f$ définie sur $\mathbb{R}$ par $f(x)={{m}}x{{p;+}}$ est :",
          r"décroissante",
          [r"croissante", r"constante", r"décroissante puis croissante"],
          [r"Le coefficient directeur " + p('m={{m}}') + r" est négatif : $f$ est "
           + PRIM_T('décroissante') + r" sur $\mathbb{R}$.",
           r"L'ordonnée à l'origine ${{p}}$, positive, ne change rien au sens de variation."],
          H_C1, [var('m', '-9..-2'), var('p', '1..9')]),
    choix(r"La suite arithmétique $u$ de premier terme $u(0)={{a}}$ et de raison ${{r}}$ a ses"
          r" points sur la droite d'équation $y={{r}}x+{{a}}$. La suite $u$ est :",
          r"décroissante, comme la fonction $x\mapsto {{r}}x+{{a}}$",
          [r"croissante, car $u(0)$ est positif", r"constante",
           r"ni croissante ni décroissante"],
          [r"$u(n)={{a}}+({{r}})n$ : la raison " + p('r={{r}}') + r" est négative, on enlève "
           r"${{eval:abs(r)}}$ à chaque étape. La suite est " + PRIM_T('décroissante') + r".",
           r"C'est le même sens de variation que la fonction affine $x\mapsto {{r}}x+{{a}}$ :"
           r" la raison joue le rôle du coefficient directeur, et le signe de $u(0)$ n'y est"
           r" pour rien."],
          "Le sens de variation d'une suite arithmétique dépend du signe de sa raison, comme celui"
          " d'une fonction affine dépend du signe de son coefficient directeur.",
          [var('a', '3..20'), var('r', '-5..-1')]),
]
S_C1 = (specs_choix(0, 'Croissante', ['décroissante (p négatif)', 'constante', 'non monotone'],
                    {'m': 3, 'p': -5})
        + specs_choix(1, 'Décroissante', ['croissante (p positif)', 'constante', 'non monotone'],
                      {'m': -4, 'p': 7})
        + specs_choix(2, 'Décroissante', ['croissante (u(0) > 0)', 'constante', 'non monotone'],
                      {'a': 12, 'r': -3}))
ajouter('C1-cours-sens-de-variation-fonction-affine', modele(
    "Cours : sens de variation d'une fonction affine", N_EXPR, '1GEN-051', 1, V_C1, S_C1,
    'Choix : sens de variation de f(x) = mx + p selon le signe de m (p de signe contraire pour'
    ' piéger) ; une suite arithmétique a le sens de variation de la fonction x ↦ rx + u(0)'))

# =============================================================================================
# Suites › Modèles d'évolution : reconnaître, modéliser
# =============================================================================================

# --- C2 : phénomène discret ou continu (1GEN-017) --------------------------------------------

SUITE = 'suite arithmétique (discret)'
AFFINE = 'fonction affine (continu)'


def associer(enonce, paires, steps, hint, variables=None):
    bloc = ('\n\n```associer\ngeste: étiquettes\n'
            + ''.join('- ' + s + ' -> ' + c + '\n' for s, c in paires)
            + "- -> ni l'une ni l'autre\n```")
    return {'statement': enonce + bloc, 'variables': variables or [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


E_C2 = (r"Associe chaque situation au modèle qui convient : une suite, quand la grandeur change"
        r" étape par étape, ou une fonction affine, quand elle varie en continu.")
H_C2 = "La grandeur change-t-elle par sauts (chaque mois, chaque rang…) ou à tout instant ?"
V_C2 = [
    associer(E_C2, [
        (r"Chaque mois, Hugo verse ${{m}}~\unit{€}$ sur son livret.", SUITE),
        (r"Le prix d'une course en taxi : ${{k}}~\unit{€}$ par kilomètre parcouru, plus une prise"
         r" en charge.", AFFINE),
        (r"Dans un théâtre, chaque rang compte ${{d}}$ sièges de plus que le précédent.", SUITE),
        (r"La température en degrés Fahrenheit en fonction de la température en degrés Celsius.",
         AFFINE)],
        [r"Le livret change une fois par mois, le nombre de sièges d'un rang au suivant : ce sont"
         r" des " + PRIM_T('suites arithmétiques') + r" (raisons ${{m}}$ et ${{d}}$).",
         r"La distance parcourue et la température en degrés Celsius peuvent prendre toutes les"
         r" valeurs : le prix et la température en degrés Fahrenheit sont des "
         + PRIM_T('fonctions affines') + r" de ces grandeurs."],
        H_C2, [var('m', '20..60'), var('k', '1..3'), var('d', '2..4')]),
    associer(E_C2, [
        (r"Le niveau moyen des océans relevé le 1er janvier de chaque année.", SUITE),
        (r"La hauteur d'une bougie qui se consume régulièrement, en fonction du temps écoulé.",
         AFFINE),
        (r"Le nombre d'allumettes d'un motif qui gagne ${{d}}$ allumettes à chaque étape.", SUITE),
        (r"La masse d'un récipient en fonction du volume d'eau qu'on y verse.", AFFINE)],
        [r"Un relevé une fois par an, un motif étape par étape : la grandeur change par sauts,"
         r" c'est une " + PRIM_T('suite arithmétique') + r".",
         r"Le temps écoulé et le volume versé varient en continu : hauteur et masse sont des "
         + PRIM_T('fonctions affines') + r" de ces grandeurs."],
        H_C2, [var('d', '3..5')]),
]
S_C2 = []
for vi, vs in ((0, {'m': 30, 'k': 2, 'd': 3}), (1, {'d': 4})):
    juste = ORDRES.get(f'C2-{vi}', ['0', '1', '0', '1'])
    # Échanger les deux étiquettes « suite » et « fonction affine » (l'intrus n'est jamais attendu)
    a, b = sorted(set(juste))
    faux = [b if x == a else a for x in juste]
    S_C2 += [spec('Situations bien reliées', vi, juste, 'correct', vs),
             spec('Erreur : discret et continu échangés', vi, faux, 'incorrect', vs)]
ajouter('C2-cours-phenomene-discret-ou-continu', modele(
    'Cours : phénomène discret ou continu ?', N_MOD, '1GEN-017', 1, V_C2, S_C2,
    'Associer quatre situations à « suite arithmétique (discret) » ou « fonction affine'
    ' (continu) » : versement mensuel, taxi au kilomètre, rangs d\'un théâtre, °C → °F ; relevé'
    ' annuel des océans, bougie, motif d\'allumettes, masse d\'un récipient', delay=60))

# --- C3 : croissance linéaire, vrai ou faux (1GEN-017) ----------------------------------------

H_C3 = "Une croissance linéaire, c'est ajouter toujours la même quantité, à pas constant."
items_c3 = [
    (r"Une quantité à laquelle on ajoute la même valeur à chaque étape (chaque mois, chaque"
     r" année…) suit une croissance linéaire.", True,
     [r"C'est la définition : même quantité " + PRIM_T('ajoutée') + r" à pas constant. Elle se"
      r" modélise par une suite arithmétique $u(n)=u(0)+nr$."], None, None),
    (r"Une population qui double chaque année suit une croissance linéaire.", False,
     [r"Doubler, c'est " + PRIM_T('multiplier') + r" par $2$ : la quantité ajoutée grandit"
      r" chaque année ($100$, $200$, $400$, …). Ce n'est pas une croissance linéaire."],
     None, None),
    (r"Les points qui représentent une croissance linéaire sont alignés.", True,
     [r"On ajoute la même quantité à chaque pas : d'un point au suivant, on monte toujours"
      r" autant. Les points sont " + PRIM_T('alignés') + r", sur une droite."], None, None),
    (r"Une quantité qui augmente de ${{r}}$ par an suit une croissance linéaire ; en $10$ ans,"
     r" elle augmente de ${{eval:10*r}}$.", True,
     [r"On ajoute ${{r}}$ chaque année : en $10$ ans, $10\times {{r}}=" + pm('{{eval:10*r}}')
      + r"$."], [var('r', '3..12')], {'r': 5}),
]
V_C3, S_C3 = [], []
for k, (aff, vrai, steps, vs, fixe) in enumerate(items_c3):
    V_C3.append(vrai_faux(aff, vrai, steps, H_C3, vs))
    S_C3 += specs_vf(k, vrai, fixe)
ajouter('C3-cours-croissance-lineaire-vrai-ou-faux', modele(
    'Cours : croissance linéaire, vrai ou faux', N_MOD, '1GEN-017', 1, V_C3, S_C3,
    'Vrai ou faux : même quantité ajoutée à pas constant = croissance linéaire ; doubler n\'en'
    ' est pas une ; points alignés ; + r par an donne + 10r en 10 ans'))

# --- M1 : quel calcul pour un terme de rang donné (1GEN-049) ----------------------------------

H_M1 = "Compte le nombre de pas entre le terme connu et le terme cherché."
V_M1 = [
    choix(r"$u$ est une suite arithmétique : on connaît $u(0)$ et sa raison $r$. Pour obtenir"
          r" $u(50)$, on calcule :",
          r"$u(0)+50r$",
          [r"$u(0)+49r$", r"$50r$", r"seulement les termes un par un, de $u(1)$ à $u(50)$"],
          [r"De $u(0)$ à $u(50)$, il y a $50$ pas de $r$ : " + p('u(50)=u(0)+50r') + r".",
           r"$50r$ oublie le point de départ $u(0)$ ; calculer les termes un par un marche, mais la"
           r" formule donne le résultat directement."],
          H_M1),
    choix(r"$u$ est une suite arithmétique : on connaît $u(1)$ et sa raison $r$. Pour obtenir"
          r" $u(50)$, on calcule :",
          r"$u(1)+49r$",
          [r"$u(1)+50r$", r"$49r$", r"$u(1)\times 50$"],
          [r"De $u(1)$ à $u(50)$, il y a $50-1=49$ pas de $r$ : " + p('u(50)=u(1)+49r') + r".",
           r"$u(1)+50r$ donne $u(51)$ ; $u(1)\times 50$ multiplie au lieu d'ajouter."],
          H_M1),
    choix(r"$u$ est une suite arithmétique : on connaît seulement $u(3)$ et $u(7)$. Pour"
          r" obtenir $u(50)$, on calcule :",
          r"d'abord $r=\dfrac{u(7)-u(3)}{4}$, puis $u(50)=u(7)+43r$",
          [r"d'abord $r=u(7)-u(3)$, puis $u(50)=u(7)+43r$",
           r"d'abord $r=\dfrac{u(7)-u(3)}{4}$, puis $u(50)=u(7)+50r$",
           r"$u(50)=u(3)+u(7)$"],
          [r"De $u(3)$ à $u(7)$, il y a $4$ pas : " + p(r'r=\dfrac{u(7)-u(3)}{4}') + r".",
           r"Puis de $u(7)$ à $u(50)$, il y a $43$ pas : $u(50)=u(7)+43r$.",
           r"$u(7)-u(3)$ est l'écart sur quatre pas, pas la raison."],
          H_M1),
]
S_M1 = (specs_choix(0, 'u(0) + 50r', ['u(0) + 49r', '50r', 'un par un'])
        + specs_choix(1, 'u(1) + 49r', ['u(1) + 50r', '49r', 'produit'])
        + specs_choix(2, 'raison puis 43 pas', ['écart non divisé', '50 pas depuis u(7)',
                                               'somme']))
ajouter('M1-methode-calcul-terme-de-rang-donne', modele(
    'Méthode : quel calcul pour un terme de rang donné ?', N_TG, '1GEN-049', 2, V_M1, S_M1,
    'Choisir le calcul, sans le faire : u(0) + 50r, u(1) + 49r, d\'abord r = (u(7) − u(3))/4'
    ' (pièges : un pas de trop ou de moins, départ oublié, écart non divisé)', delay=45))

# --- M2 : suite arithmétique ou fonction affine ? (1GEN-048) ----------------------------------

H_M2 = ("Repère la grandeur de départ, ce qu'on ajoute à chaque pas, et si le temps avance par"
        " sauts ou en continu.")
V_M2 = [
    choix(r"Un club comptait ${{a}}$ adhérents en $2024$ et en gagne ${{r}}$ chaque année. Pour"
          r" modéliser le nombre d'adhérents en $2024+n$, on choisit :",
          r"la suite arithmétique $u(n)={{a}}+{{r}}n$",
          [r"la suite arithmétique $u(n)={{r}}+{{a}}n$",
           r"la suite arithmétique $u(n)={{a}}+{{r}}(n-1)$",
           r"la suite $u(n)={{a}}\times\left(1+\dfrac{ {{r}} }{100}\right)^n$"],
          [r"Le nombre change une fois par an, en ajoutant ${{r}}$ : suite arithmétique de premier"
           r" terme $u(0)={{a}}$ (en $2024$) et de raison ${{r}}$, " + p('u(n)={{a}}+{{r}}n')
           + r".",
           r"Pièges : raison et premier terme échangés ; $n-1$ décale d'un an ; le pourcentage"
           r" décrit une croissance qui multiplie, pas qui ajoute."],
          H_M2, [var('a', '80..150'), var('r', '6..15')]),
    choix(r"Une bougie mesure ${{h}}$ cm et raccourcit de ${{eval:v/10;d}}$ cm par heure. Pour"
          r" modéliser sa hauteur à tout instant $t$ (en heures, pas forcément entier), on"
          r" choisit :",
          r"la fonction affine $h(t)={{h}}-{{eval:v/10;d}}t$",
          [r"la suite $u(n)={{h}}-{{eval:v/10;d}}n$, pour $n$ entier",
           r"la fonction affine $h(t)={{eval:v/10;d}}-{{h}}t$",
           r"la fonction affine $h(t)={{h}}+{{eval:v/10;d}}t$"],
          [r"La hauteur varie en continu, à vitesse constante : c'est une "
           + PRIM_T('fonction affine') + r" du temps, de coefficient directeur $-{{eval:v/10;d}}$"
           r" et d'ordonnée à l'origine ${{h}}$.",
           r"Une suite ne donnerait la hauteur qu'aux heures entières ; la bougie raccourcit,"
           r" donc le coefficient est négatif."],
          H_M2, [var('h', '15..25'), var('v', '12|15|25')]),
    choix(r"Un cinéma reçoit ${{a}}$ spectateurs le premier mois, puis ${{r}}$ de plus chaque"
          r" mois. On note $u(n)$ le nombre de spectateurs du mois $n$, avec $n=1$ pour le premier"
          r" mois. On choisit :",
          r"$u(n)={{a}}+{{r}}(n-1)$",
          [r"$u(n)={{a}}+{{r}}n$", r"$u(n)={{r}}+{{a}}(n-1)$",
           r"$u(n)={{a}}\times\left(1+\dfrac{ {{r}} }{100}\right)^{n-1}$"],
          [r"Le premier terme est $u(1)={{a}}$ : de $u(1)$ à $u(n)$, il y a $n-1$ pas de ${{r}}$,"
           r" donc " + p('u(n)={{a}}+{{r}}(n-1)') + r".",
           r"$u(n)={{a}}+{{r}}n$ donnerait $u(1)={{eval:a+r}}$ : un mois de décalage."],
          H_M2, [var('a', '200..400'), var('r', '15..40')]),
]
S_M2 = (specs_choix(0, 'u(n) = a + rn', ['échangés', 'décalé', 'pourcentage'],
                    {'a': 100, 'r': 8})
        + specs_choix(1, 'fonction affine', ['suite', 'échangés', 'signe'], {'h': 20, 'v': 15})
        + specs_choix(2, 'u(n) = a + r(n − 1)', ['décalé', 'échangés', 'pourcentage'],
                      {'a': 300, 'r': 20}))
ajouter('M2-methode-suite-arithmetique-ou-fonction-affine', modele(
    'Méthode : suite arithmétique ou fonction affine ?', N_MOD, '1GEN-048', 2, V_M2, S_M2,
    'Choisir le modèle d\'une situation : suite u(n) = u(0) + nr pour un relevé annuel, fonction'
    ' affine pour une bougie (continu), départ à u(1) (pièges : r et u(0) échangés, décalage d\'un'
    ' pas, pourcentage)', delay=45))

# --- M3 : un relevé est-il linéaire ? (1GEN-017) ----------------------------------------------

H_M3 = "Une croissance linéaire ajoute la même quantité pour un même pas."
V_M3 = [
    choix(r"On a relevé une grandeur en $2020$, $2021$, $2022$ et $2023$. Pour savoir si elle"
          r" suit une croissance linéaire, on :",
          r"calcule les écarts entre deux relevés successifs et vérifie qu'ils sont égaux",
          [r"calcule les quotients de deux relevés successifs et vérifie qu'ils sont égaux",
           r"compare seulement le premier et le dernier relevé",
           r"vérifie seulement que les relevés augmentent"],
          [r"Le pas est constant (un an) : la croissance est linéaire si les "
           + PRIM_T('écarts') + r" successifs sont égaux.",
           r"Des quotients égaux disent qu'on multiplie par le même nombre : ce n'est pas"
           r" linéaire. Une grandeur qui augmente n'augmente pas forcément de la même quantité."],
          H_M3),
    choix(r"On a relevé une grandeur en $2010$, $2013$, $2018$ et $2020$. Pour savoir si elle"
          r" suit une croissance linéaire, on :",
          r"compare les taux $\dfrac{\Delta y}{\Delta x}$ entre deux relevés successifs",
          [r"compare les écarts entre deux relevés successifs",
           r"compare les quotients de deux relevés successifs",
           r"compare seulement le premier et le dernier relevé"],
          [r"Les années ne sont pas régulièrement espacées : on divise chaque écart par le nombre"
           r" d'années, " + p(r'\dfrac{\Delta y}{\Delta x}') + r", et on vérifie que ces taux"
           r" sont égaux.",
           r"Comparer les écarts seuls ne tient pas compte des pas différents ($3$ ans, $5$ ans,"
           r" $2$ ans)."],
          H_M3),
    choix(r"On a placé les points d'un relevé dans un repère. La croissance est linéaire si les"
          r" points :",
          r"sont alignés",
          [r"montent de gauche à droite", r"sont sur une droite qui passe par l'origine",
           r"ont le premier et le dernier à la même hauteur"],
          [r"Même quantité ajoutée pour un même pas : les points sont " + PRIM_T('alignés') + r".",
           r"Monter ne suffit pas (la montée peut s'accélérer) ; la droite n'a pas à passer par"
           r" l'origine : la valeur de départ peut ne pas être nulle."],
          H_M3),
]
S_M3 = (specs_choix(0, 'écarts égaux', ['quotients', 'premier et dernier', 'augmente'])
        + specs_choix(1, 'taux égaux', ['écarts', 'quotients', 'premier et dernier'])
        + specs_choix(2, 'alignés', ['montent', 'origine', 'même hauteur']))
ajouter('M3-methode-un-releve-est-il-lineaire', modele(
    'Méthode : un relevé est-il linéaire ?', N_MOD, '1GEN-017', 2, V_M3, S_M3,
    'Choisir comment reconnaître une croissance linéaire : écarts égaux à pas constant, taux'
    ' Δy/Δx à pas irrégulier, points alignés (pièges : quotients, premier et dernier relevé,'
    ' droite par l\'origine)', delay=45))

# =============================================================================================
# Suites › Modèles d'évolution › seuil
# =============================================================================================

# --- M4 : étapes d'un problème de seuil (1GEN-021) --------------------------------------------

V_M4 = [
    ranger(r"Un livret contient $500~\unit{€}$ et reçoit $40~\unit{€}$ chaque mois. On cherche au"
           r" bout de combien de mois il dépassera $1\,000~\unit{€}$.\n\nRange les étapes de la"
           r" résolution dans l'ordre.",
           [r"Écrire $u(n)=500+40n$.",
            r"Poser l'inéquation $500+40n>1\,000$.",
            r"Résoudre : $n>12{,}5$.",
            r"Prendre le plus petit entier qui convient : $13$ mois."],
           [r"On modélise : $u(n)=500+40n$ (en euros, au bout de $n$ mois).",
            r"On traduit « dépasser » : $500+40n>1\,000$, soit $40n>500$, donc $n>12{,}5$.",
            r"$n$ est un nombre de mois entier : le plus petit qui convient est " + p('13') + r"."],
           "Commence par écrire le modèle, termine par la réponse au problème."),
    ranger(r"Un réservoir contient $800$ L et en perd $25$ L par heure, à vitesse constante. On"
           r" cherche à partir de quel instant il contiendra au plus $300$ L.\n\nRange les étapes"
           r" de la résolution dans l'ordre.",
           [r"Écrire $f(t)=800-25t$.",
            r"Poser l'inéquation $800-25t\leqslant 300$.",
            r"Résoudre : $t\geqslant 20$.",
            r"Conclure : à partir de $20$ heures."],
           [r"Le volume varie en continu : $f(t)=800-25t$ (en litres, au bout de $t$ heures).",
            r"$800-25t\leqslant 300$ donne $-25t\leqslant -500$, donc $t\geqslant 20$ (on divise"
            r" par un nombre négatif : le sens change).",
            r"On conclut dans le contexte : " + p(r'\text{à partir de } 20 \text{ heures}') + r"."],
           "Commence par écrire le modèle, termine par la réponse au problème."),
]
S_M4 = specs_ranger(0, ordre('M4-0')) + specs_ranger(1, ordre('M4-1'))
ajouter('M4-methode-probleme-de-seuil-ranger-les-etapes', modele(
    "Méthode : problème de seuil d'une croissance linéaire", N_SEUIL, '1GEN-021', 2, V_M4, S_M4,
    'Ranger les étapes : modèle u(n) = u(0) + nr, inéquation, résolution, plus petit entier'
    ' (discret) ; modèle f(t) = mt + p, inéquation, résolution, conclusion (continu)', delay=60))

# --- A1 : seuil d'une fonction affine (1GEN-021) ----------------------------------------------

M_A1_P = r"Tu as ajouté ${{eval:abs(p)}}$ au lieu de l'enlever : on isole $mx$ en retranchant $p$."
M_A1_D = r"Tu as divisé seulement ${{S}}$ par ${{m}}$ : c'est toute la différence qu'on divise."
M_A1_X = r"Pour isoler $x$, on divise par ${{m}}$, on ne multiplie pas."
M_A1_S = (r"Vérifie le signe : en divisant par ${{m}}$, négatif, le sens de l'inégalité change,"
          r" pas le signe du résultat.")

DOM_A1 = {'m': R(2, 9), 'p': [x for x in R(-20, 20) if x], 'x0': [x for x in R(-10, 10) if x]}
COND_A1 = [lambda v: 2 * v['p'] != v['m'] * (v['m'] ** 2 - 1) * v['x0'],
           lambda v: v['p'] != -v['m'] * (v['m'] + 1) * v['x0']]
S_ = lambda v: v['m'] * v['x0'] + v['p']  # noqa: E731
verifier('A1 v1', DOM_A1, COND_A1, lambda v: v['x0'],
         [lambda v: (S_(v) + v['p']) / v['m'], lambda v: S_(v) / v['m'] - v['p'],
          lambda v: (S_(v) - v['p']) * v['m']])
DOM_A1B = {'m': R(-9, -2), 'p': [x for x in R(-20, 20) if x], 'x0': [x for x in R(-10, 10) if x]}
COND_A1B = [lambda v: v['p'] != -v['m'] * v['x0'],
            lambda v: v['p'] * (1 - v['m']) != -2 * v['m'] * v['x0']]
verifier('A1 v2', DOM_A1B, COND_A1B, lambda v: v['x0'],
         [lambda v: (S_(v) + v['p']) / v['m'], lambda v: S_(v) / v['m'] - v['p'],
          lambda v: -v['x0']])

V_A1 = [
    variation(r"$f$ est la fonction définie sur $\mathbb{R}$ par $f(x)={{m}}x{{p;+}}$.\n\n"
              r"$f(x)\geqslant {{S}}$ si et seulement si $x\geqslant ?$.",
              [var('m', '2..9'), var('p', '-20..20!0'), var('x0', '-10..10!0'),
               var('S', 'eval:m*x0+p')],
              [case('{{x0}}', [
                  erreur('{{eval:(S+p)/m}}', M_A1_P, 'p ajouté'),
                  erreur('{{eval:S/m-p}}', M_A1_D, 'S seul divisé'),
                  erreur('{{eval:(S-p)*m}}', M_A1_X, 'Multiplié par m')])],
              [r"${{m}}x{{p;+}}\geqslant {{S}}$ donne ${{m}}x\geqslant {{eval:S-p}}$.",
               r"${{m}}$ est positif : on divise sans changer le sens, " + p(r'x\geqslant {{x0}}')
               + r"."],
              "Isole $mx$, puis divise par $m$ en regardant son signe.",
              ['2*p != m*(m*m-1)*x0', 'p != -m*(m+1)*x0']),
    variation(r"$f$ est la fonction définie sur $\mathbb{R}$ par $f(x)={{m}}x{{p;+}}$.\n\n"
              r"$f(x)\leqslant {{S}}$ si et seulement si $x\geqslant ?$.",
              [var('m', '-9..-2'), var('p', '-20..20!0'), var('x0', '-10..10!0'),
               var('S', 'eval:m*x0+p')],
              [case('{{x0}}', [
                  erreur('{{eval:(S+p)/m}}', M_A1_P, 'p ajouté'),
                  erreur('{{eval:S/m-p}}', M_A1_D, 'S seul divisé'),
                  erreur('{{eval:-x0}}', M_A1_S, 'Signe')])],
              [r"${{m}}x{{p;+}}\leqslant {{S}}$ donne ${{m}}x\leqslant {{eval:S-p}}$.",
               r"${{m}}$ est négatif : on divise en changeant le sens, "
               + p(r'x\geqslant {{x0}}') + r"."],
              "Isole $mx$, puis divise par $m$ en regardant son signe.",
              ['p != -m*x0', 'p*(1-m) != -2*m*x0']),
]
VA = {'m': 4, 'p': -6, 'x0': 3, 'S': 6}
VB = {'m': -2, 'p': 5, 'x0': 4, 'S': -3}
S_A1 = [
    spec('Bonne réponse', 0, '3', 'correct', VA),
    spec('Erreur : p ajouté', 0, '0', 'incorrect', VA,
         r"Tu as ajouté $6$ au lieu de l'enlever : on isole $m x$ en retranchant $p$."),
    spec('Erreur : S seul divisé', 0, '15/2', 'incorrect', VA,
         r"Tu as divisé seulement $6$ par $4$ : c'est toute la différence qu'on divise."),
    spec('Erreur : multiplié', 0, '48', 'incorrect', VA,
         r"Pour isoler $x$, on divise par $4$, on ne multiplie pas."),
    spec('Bonne réponse', 1, '4', 'correct', VB),
    spec('Erreur : signe', 1, '-4', 'incorrect', VB,
         r"Vérifie le signe : en divisant par $-2$, négatif, le sens de l'inégalité change, pas"
         r" le signe du résultat."),
    spec('Erreur : p ajouté', 1, '-1', 'incorrect', VB,
         r"Tu as ajouté $5$ au lieu de l'enlever : on isole $m x$ en retranchant $p$."),
]
ajouter('A1-seuil-d-une-fonction-affine', modele(
    "Seuil d'une fonction affine", N_SEUIL, '1GEN-021', 2, V_A1, S_A1,
    'f(x) = mx + p : f(x) ⩾ S si et seulement si x ⩾ ? (m > 0), f(x) ⩽ S si et seulement si'
    ' x ⩾ ? (m < 0) ; pièges : p ajouté, S seul divisé, multiplié par m, signe',
    cours=False, delay=60))

# =============================================================================================
# Problèmes : modéliser une croissance linéaire (1GEN-048)
# =============================================================================================

# --- P1 : degrés Celsius et Fahrenheit --------------------------------------------------------

M_P1_32 = r"Tu as oublié les $32$ : à $0~°\text{C}$, il fait $32~°\text{F}$."
M_P1_ECH = r"Coefficient et ordonnée à l'origine sont échangés : $F=32$ quand $C=0$."
M_P1_212 = (r"$\dfrac{212}{100}$ n'est pas le coefficient : on divise l'écart $212-32$ par l'écart"
            r" $100-0$.")
M_P1_PAR = r"On multiplie $C$ par $1{,}8$, puis on ajoute $32$ : pas $1{,}8\times(C+32)$."
M_P1_PLUS = r"On ne passe pas d'une échelle à l'autre en ajoutant $32$ : $C$ est d'abord multiplié."
M_P1_SIG = r"Vérifie le signe : $1{,}8C+32=C$ donne $0{,}8C=-32$."
M_P1_SEUL = r"Les deux températures sont égales : l'équation est $1{,}8C+32=C$, pas $1{,}8C+32=0$."
M_P1_28 = r"$1{,}8C+32=C$ donne $0{,}8C=-32$ : on enlève $C$, on ne l'ajoute pas."

DOM_P1 = {'k': [x for x in R(-4, 7) if x]}
verifier('P1 v2', DOM_P1, [], lambda v: Fr(9, 5) * 5 * v['k'] + 32,
         [lambda v: Fr(9, 5) * 5 * v['k'], lambda v: Fr(9, 5) * (5 * v['k'] + 32),
          lambda v: 5 * v['k'] + 32])

E_P1 = (r"La température $F$ en degrés Fahrenheit est une fonction affine de la température $C$"
        r" en degrés Celsius : $0~°\text{C}$ correspond à $32~°\text{F}$, et $100~°\text{C}$ à"
        r" $212~°\text{F}$.")
V_P1 = [
    variation(E_P1 + r"\n\nComplète : $F=?$.", [],
              [case('1.8C+32', [
                  erreur('1.8C', M_P1_32, '32 oublié'),
                  erreur('32C+1.8', M_P1_ECH, 'Échangés'),
                  erreur('2.12C+32', M_P1_212, '212/100')])],
              [r"Coefficient : $\dfrac{212-32}{100-0}=\dfrac{180}{100}=1{,}8$.",
               r"Ordonnée à l'origine : $F=32$ pour $C=0$. Donc " + p(r'F=1{,}8C+32') + r"."],
              "Calcule le coefficient avec les deux correspondances, puis lis l'ordonnée à"
              " l'origine.", None),
    variation(r"La température $F$ en degrés Fahrenheit se calcule à partir de la température $C$"
              r" en degrés Celsius par $F=1{,}8C+32$.\n\nComplète : ${{c}}~°\text{C}$ correspond"
              r" à $?~°\text{F}$.",
              [var('k', '-4..7!0'), var('c', 'eval:5*k')],
              [case('{{eval:9*k+32}}', [
                  erreur('{{eval:9*k}}', M_P1_32, '32 oublié'),
                  erreur('{{eval:1.8*(c+32)}}', M_P1_PAR, 'Parenthèses'),
                  erreur('{{eval:c+32}}', M_P1_PLUS, '32 ajouté seul')], acceptDecimal=True)],
              [r"$F=1{,}8\times ({{c}})+32={{eval:9*k}}+32=" + pm('{{eval:9*k+32}}') + r"$."],
              "Remplace $C$ par la température donnée."),
    variation(r"La température $F$ en degrés Fahrenheit se calcule à partir de la température $C$"
              r" en degrés Celsius par $F=1{,}8C+32$.\n\nComplète : les deux échelles donnent le"
              r" même nombre pour $?~°\text{C}$.", [],
              [case('-40', [
                  erreur('40', M_P1_SIG, 'Signe'),
                  erreur('-17.8', M_P1_SEUL, '= 0'),
                  erreur('11.4', M_P1_28, '2,8C')], acceptDecimal=True)],
              [r"On cherche $C$ tel que $1{,}8C+32=C$, soit $0{,}8C=-32$.",
               r"$C=\dfrac{-32}{0{,}8}=" + pm('-40') + r"$ : $-40~°\text{C}$ et $-40~°\text{F}$."],
              "Écris l'équation $F=C$, avec $F=1{,}8C+32$."),
]
V_P1[0]['conditions'] = []
S_P1 = [
    spec('Bonne réponse', 0, '1.8C+32', 'correct'),
    spec('Erreur : 32 oublié', 0, '1.8C', 'incorrect', None, M_P1_32),
    spec('Erreur : 212/100', 0, '2.12C+32', 'incorrect', None,
         M_P1_212.replace('212-32', '212 - 32').replace('100-0', '100 - 0')),
    spec('Bonne réponse', 1, '68', 'correct', {'k': 4, 'c': 20}),
    spec('Erreur : parenthèses', 1, '93.6', 'incorrect', {'k': 4, 'c': 20}, M_P1_PAR),
    spec('Erreur : 32 ajouté', 1, '52', 'incorrect', {'k': 4, 'c': 20}, M_P1_PLUS),
    spec('Bonne réponse', 2, '-40', 'correct'),
    spec('Erreur : signe', 2, '40', 'incorrect', None, M_P1_SIG),
    spec('Erreur : = 0', 2, '-17.8', 'incorrect', None, M_P1_SEUL),
]
ajouter('P1-probleme-degres-celsius-et-fahrenheit', modele(
    'Problème : degrés Celsius et Fahrenheit', N_MOD, '1GEN-048', 2, V_P1, S_P1,
    'Trouver F = 1,8C + 32 à partir de 0 °C = 32 °F et 100 °C = 212 °F, convertir, température'
    ' égale dans les deux échelles (−40) ; pièges : 32 oublié, 212/100, parenthèses, signe',
    cours=False, delay=120))

# --- P2 : niveau moyen des océans --------------------------------------------------------------

M_P2_H0 = r"C'est la hausse depuis $2020$ : ajoute le niveau de $2020$."
M_P2_PLUS = r"De $2020$ à {{an}}, il y a ${{d}}$ ans, pas ${{eval:d+1}}$."
M_P2_MOINS = r"De $2020$ à {{an}}, il y a ${{d}}$ ans, pas ${{eval:d-1}}$."
M_P2_P1 = r"Entre ${{a1}}$ et ${{a2}}$, il y a ${{d}}$ hausses annuelles, pas ${{eval:d+1}}$."
M_P2_R = r"C'est la hausse d'une seule année : multiplie par le nombre d'années."
M_P2_D = r"C'est le nombre d'années : multiplie-le par la hausse annuelle."
M_P2_DH = r"C'est la hausse sur toute la période : divise par le nombre d'années."
M_P2_INV = r"Le quotient est à l'envers : millimètres divisés par années."
M_P2_DT1 = r"Entre ${{a1}}$ et ${{a2}}$, il y a ${{d}}$ ans, pas ${{eval:d+1}}$."

RS = [Fr(3), Fr(7, 2), Fr(4), Fr(9, 2)]
verifier('P2 v1', {'r': RS, 'h0': R(90, 110), 'd': R(5, 30)}, [],
         lambda v: v['h0'] + v['r'] * v['d'],
         [lambda v: v['r'] * v['d'], lambda v: v['h0'] + v['r'] * (v['d'] + 1),
          lambda v: v['h0'] + v['r'] * (v['d'] - 1)])
verifier('P2 v2', {'r': RS, 'd': R(6, 40)}, [], lambda v: v['r'] * v['d'],
         [lambda v: v['r'] * (v['d'] + 1), lambda v: v['r'], lambda v: v['d']])
verifier('P2 v3', {'r': RS, 'd': R(6, 30), 'h1': R(60, 100)}, [], lambda v: v['r'],
         [lambda v: v['r'] * v['d'], lambda v: 1 / v['r'],
          lambda v: v['r'] * v['d'] / (v['d'] + 1)])

E_P2 = (r"On modélise l'élévation du niveau moyen des océans par une hausse de ${{eval:r;d}}$ mm"
        r" par an. En $2020$, il était ${{h0}}$ mm au-dessus du niveau de référence.")
V_RS = var('r', '3|3.5|4|4.5')
V_P2 = [
    variation(E_P2 + r"\n\nComplète : selon ce modèle, en ${{an}}$, il sera $?$ mm au-dessus du"
              r" niveau de référence.",
              [V_RS, var('h0', '90..110'), var('d', '5..30'), var('an', 'eval:2020+d')],
              [case('{{eval:h0+r*d}}', [
                  erreur('{{eval:r*d}}', M_P2_H0, 'Niveau de départ oublié'),
                  erreur('{{eval:h0+r*(d+1)}}', M_P2_PLUS, 'Un an de trop'),
                  erreur('{{eval:h0+r*(d-1)}}', M_P2_MOINS, 'Un an de moins')],
                  acceptDecimal=True)],
              [r"De $2020$ à ${{an}}$ : ${{d}}$ ans, donc ${{d}}$ hausses de ${{eval:r;d}}$ mm.",
               r"${{h0}}+{{d}}\times {{eval:r;d}}=" + pm('{{eval:h0+r*d;d}}') + r"$ mm."],
              "C'est une suite arithmétique : u(n) = u(0) + nr, avec n le nombre d'années depuis"
              " 2020."),
    variation(r"On modélise l'élévation du niveau moyen des océans par une hausse de"
              r" ${{eval:r;d}}$ mm par an.\n\nComplète : selon ce modèle, entre ${{a1}}$ et"
              r" ${{a2}}$, le niveau monte de $?$ mm.",
              [V_RS, var('d', '6..40'), var('a1', '2000..2030'), var('a2', 'eval:a1+d')],
              [case('{{eval:r*d}}', [
                  erreur('{{eval:r*(d+1)}}', M_P2_P1, 'Une année de trop'),
                  erreur('{{r}}', M_P2_R, 'Une seule année'),
                  erreur('{{d}}', M_P2_D, 'Nombre d\'années')], acceptDecimal=True)],
              [r"De ${{a1}}$ à ${{a2}}$ : ${{d}}$ ans.",
               r"${{d}}\times {{eval:r;d}}=" + pm('{{eval:r*d;d}}') + r"$ mm."],
              "Compte les années entre les deux dates, puis multiplie par la hausse annuelle."),
    variation(r"En ${{a1}}$, le niveau moyen des océans était ${{h1}}$ mm au-dessus du niveau de"
              r" référence ; en ${{a2}}$, il était ${{eval:h1+r*d;d}}$ mm au-dessus.\n\nComplète :"
              r" selon un modèle linéaire, le niveau monte de $?$ mm par an.",
              [V_RS, var('d', '6..30'), var('h1', '60..100'), var('a1', '1990..2000'),
               var('a2', 'eval:a1+d')],
              [case('{{r}}', [
                  erreur('{{eval:r*d}}', M_P2_DH, 'Hausse totale'),
                  erreur('{{eval:1/r}}', M_P2_INV, 'Quotient à l\'envers'),
                  erreur('{{eval:r*d/(d+1)}}', M_P2_DT1, 'Une année de trop')],
                  acceptDecimal=True)],
              [r"Hausse : ${{eval:h1+r*d;d}}-{{h1}}={{eval:r*d;d}}$ mm en ${{a2}}-{{a1}}={{d}}$"
               r" ans.",
               r"$\dfrac{ {{eval:r*d;d}} }{ {{d}} }=" + pm('{{eval:r;d}}') + r"$ mm par an."],
              "Divise la hausse du niveau par le nombre d'années."),
]
S_P2 = [
    spec('Bonne réponse', 0, '160', 'correct', {'r': 4, 'h0': 100, 'd': 15, 'an': 2035}),
    spec('Erreur : départ oublié', 0, '60', 'incorrect', {'r': 4, 'h0': 100, 'd': 15, 'an': 2035},
         M_P2_H0),
    spec('Bonne réponse', 1, '70', 'correct', {'r': 3.5, 'd': 20, 'a1': 2010, 'a2': 2030}),
    spec('Erreur : une seule année', 1, '3.5', 'incorrect',
         {'r': 3.5, 'd': 20, 'a1': 2010, 'a2': 2030}, M_P2_R),
    spec('Bonne réponse', 2, '3', 'correct', {'r': 3, 'd': 10, 'h1': 80, 'a1': 1995, 'a2': 2005}),
    spec('Erreur : hausse totale', 2, '30', 'incorrect',
         {'r': 3, 'd': 10, 'h1': 80, 'a1': 1995, 'a2': 2005}, M_P2_DH),
]
ajouter('P2-probleme-niveau-moyen-des-oceans', modele(
    'Problème : niveau moyen des océans', N_MOD, '1GEN-048', 2, V_P2, S_P2,
    'Hausse linéaire de r mm par an : niveau une année donnée, hausse sur une période, hausse'
    ' annuelle par deux relevés ; pièges : départ oublié, une année de trop, quotient à l\'envers',
    cours=False, delay=120))

# --- P3 : offre et demande ---------------------------------------------------------------------

M_P3_DIF = r"Dans $O(p)=D(p)$, les termes en $p$ passent du même côté : $({{a}}+{{c}})p$."
M_P3_B = r"En passant ${{b}}$ de l'autre côté, on le soustrait."
M_P3_SIG = r"Vérifie le signe : un prix est positif."
M_P3_PX = r"C'est le prix d'équilibre ; la quantité échangée est $O(p)$ (ou $D(p)$) à ce prix."
M_P3_D = r"C'est la demande pour un prix nul : calcule $D(p)$ au prix d'équilibre."
M_P3_BB = r"C'est l'offre pour un prix nul : calcule $O(p)$ au prix d'équilibre."

DOM_P3 = {'a': R(2, 6), 'c': R(2, 6), 'b': R(2, 20), 'q': R(2, 12)}
COND_P3 = [lambda v: v['a'] != v['c'],
           lambda v: v['q'] + 2 * v['b'] / (v['a'] + v['c'])
           != v['q'] * (v['a'] + v['c']) / (v['a'] - v['c']),
           lambda v: v['q'] != v['b']]
dP3 = lambda v: v['b'] + (v['a'] + v['c']) * v['q']  # noqa: E731
verifier('P3 v1 prix', DOM_P3, COND_P3, lambda v: v['q'],
         [lambda v: (dP3(v) - v['b']) / (v['a'] - v['c']),
          lambda v: (dP3(v) + v['b']) / (v['a'] + v['c']), lambda v: -v['q']])
verifier('P3 v1 quantité', DOM_P3, COND_P3, lambda v: v['a'] * v['q'] + v['b'],
         [lambda v: v['q'], dP3, lambda v: v['b']])

DOM_P3B = {'a': R(3, 8), 'c': R(2, 6), 'b': R(2, 20), 'q': R(4, 15)}
dP3B = lambda v: (v['a'] + v['c']) * v['q'] - v['b']  # noqa: E731
COND_P3B = [lambda v: v['a'] != v['c'], lambda v: v['a'] * v['q'] - v['b'] > 0,
            lambda v: dP3B(v) > 0,
            lambda v: (dP3B(v) - v['b']) / (v['a'] + v['c'])
            != (dP3B(v) + v['b']) / (v['a'] - v['c']),
            lambda v: v['a'] * v['q'] - v['b'] != v['q'],
            lambda v: v['a'] * v['q'] != 2 * v['b'], lambda v: v['q'] != v['b'],
            lambda v: dP3B(v) != v['b'], lambda v: dP3B(v) != v['q']]
verifier('P3 v2 prix', DOM_P3B, COND_P3B, lambda v: v['q'],
         [lambda v: (dP3B(v) - v['b']) / (v['a'] + v['c']),
          lambda v: (dP3B(v) + v['b']) / (v['a'] - v['c']), lambda v: -v['q']])
verifier('P3 v2 quantité', DOM_P3B, COND_P3B, lambda v: v['a'] * v['q'] - v['b'],
         [lambda v: v['q'], dP3B, lambda v: v['b']])

M_P3B_B = r"En passant $-{{b}}$ de l'autre côté, on l'ajoute."

V_P3 = [
    variation(r"Sur un marché, pour un prix de $p$ euros le kilo, les producteurs proposent"
              r" $O(p)={{a}}p+{{b}}$ tonnes de fraises (l'offre) et les clients en demandent"
              r" $D(p)={{d}}-{{c}}p$ tonnes (la demande).\n\nComplète : le prix d'équilibre, pour"
              r" lequel l'offre égale la demande, est $?$ € ; il s'échange alors $?$ tonnes.",
              [var('a', '2..6'), var('c', '2..6'), var('b', '2..20'), var('q', '2..12'),
               var('d', 'eval:b+(a+c)*q')],
              [case('{{q}}', [
                  erreur('{{eval:(d-b)/(a-c)}}', M_P3_DIF, 'Différence des coefficients'),
                  erreur('{{eval:(d+b)/(a+c)}}', M_P3_B, 'b ajouté'),
                  erreur('{{eval:-q}}', M_P3_SIG, 'Signe')], acceptDecimal=True),
               case('{{eval:a*q+b}}', [
                   erreur('{{q}}', M_P3_PX, 'Prix'),
                   erreur('{{d}}', M_P3_D, 'd'),
                   erreur('{{b}}', M_P3_BB, 'b')], acceptDecimal=True)],
              [r"Équilibre : ${{a}}p+{{b}}={{d}}-{{c}}p$, soit ${{eval:a+c}}p={{eval:d-b}}$,"
               r" donc " + p('p={{q}}') + r" €.",
               r"Quantité : $O({{q}})={{a}}\times {{q}}+{{b}}=" + pm('{{eval:a*q+b}}')
               + r"$ tonnes (et $D({{q}})$ donne la même chose)."],
              "Résous O(p) = D(p), puis calcule l'offre à ce prix.",
              ['a != c', '(d-b)*(a+c) != (d+b)*(a-c)', 'q != b']),
    variation(r"Pour un prix de $p$ dizaines d'euros, les fabricants proposent $O(p)={{a}}p-{{b}}$"
              r" milliers de trottinettes (l'offre) et les clients en demandent"
              r" $D(p)={{d}}-{{c}}p$ milliers (la demande).\n\nComplète :"
              r" le prix d'équilibre, pour lequel l'offre égale la demande, est $p=?$ ; il"
              r" s'échange alors $?$ milliers de trottinettes.",
              [var('a', '3..8'), var('c', '2..6'), var('b', '2..20'), var('q', '4..15'),
               var('d', 'eval:(a+c)*q-b')],
              [case('{{q}}', [
                  erreur('{{eval:(d-b)/(a+c)}}', M_P3B_B, '−b retranché'),
                  erreur('{{eval:(d+b)/(a-c)}}', M_P3_DIF, 'Différence des coefficients'),
                  erreur('{{eval:-q}}', M_P3_SIG, 'Signe')], acceptDecimal=True),
               case('{{eval:a*q-b}}', [
                   erreur('{{q}}', M_P3_PX, 'Prix'),
                   erreur('{{d}}', M_P3_D, 'd'),
                   erreur('{{b}}', M_P3_BB, 'b')], acceptDecimal=True)],
              [r"Équilibre : ${{a}}p-{{b}}={{d}}-{{c}}p$, soit ${{eval:a+c}}p={{eval:d+b}}$,"
               r" donc " + p('p={{q}}') + r".",
               r"Quantité : $O({{q}})={{a}}\times {{q}}-{{b}}=" + pm('{{eval:a*q-b}}')
               + r"$ milliers."],
              "Résous O(p) = D(p), puis calcule l'offre à ce prix.",
              ['a != c', 'a*q-b > 0', 'd > 0', '(d-b)*(a-c) != (d+b)*(a+c)', 'a*q-b != q',
               'a*q != 2*b', 'q != b', 'd != b', 'd != q']),
]
VP3 = {'a': 3, 'c': 2, 'b': 4, 'q': 6, 'd': 34}
VP3B = {'a': 5, 'c': 3, 'b': 6, 'q': 8, 'd': 58}
S_P3 = [
    spec('Bonne réponse', 0, ['6', '22'], 'correct', VP3),
    spec('Erreur : différence des coefficients', 0, ['30', '22'], 'incorrect', VP3,
         r"Dans $O \left( p \right) = D \left( p \right)$, les termes en $p$ passent du même"
         r" côté : $\left( 3 + 2 \right) p$."),
    spec('Erreur : prix pour la quantité', 0, ['6', '6'], 'incorrect', VP3,
         M_P3_PX.replace('$O(p)$', r'$O \left( p \right)$').replace('$D(p)$', r'$D \left( p \right)$')),
    spec('Bonne réponse', 1, ['8', '34'], 'correct', VP3B),
    spec('Erreur : −b retranché', 1, ['6.5', '34'], 'incorrect', VP3B,
         r"En passant $-6$ de l'autre côté, on l'ajoute."),
    spec('Erreur : d', 1, ['8', '58'], 'incorrect', VP3B,
         M_P3_D.replace('$D(p)$', r'$D \left( p \right)$')),
]
ajouter('P3-probleme-offre-et-demande', modele(
    'Problème : offre et demande', N_MOD, '1GEN-048', 2, V_P3, S_P3,
    'Offre et demande affines : prix d\'équilibre par O(p) = D(p), puis quantité échangée ;'
    ' pièges : différence des coefficients, b mal passé, signe, prix pris pour la quantité',
    cours=False, delay=120))

# =============================================================================================
# Problèmes de seuil (1GEN-021)
# =============================================================================================

M_P4_M1 = r"Au bout de ${{eval:q}}$ {{u}}, le seuil n'est pas encore franchi : vérifie en remplaçant."
M_P4_P1 = r"Le seuil est déjà franchi avant : prends le plus petit nombre de {{u}} qui convient."
M_P4_Q = r"Le quotient n'est pas entier : la réponse est un nombre entier de {{u}}, arrondi au-dessus."

# Tirages : seuil = départ + q pas + s, avec 0 < s < pas, donc N = q + 1, quotient non entier.
for nom, pas in (('P4', R(2, 9)),):
    verifier(nom, {'r': pas, 'q': R(5, 30), 's': R(1, 8)},
             [lambda v: v['s'] < v['r']], lambda v: v['q'] + 1,
             [lambda v: v['q'], lambda v: v['q'] + 2, lambda v: v['q'] + v['s'] / v['r']])


def p4(enonce, variables, steps, hint, unite):
    return variation(enonce, variables + [var('u', unite)],
                     [case('{{eval:q+1}}', [
                         erreur('{{q}}', M_P4_M1, 'Un de moins'),
                         erreur('{{eval:q+2}}', M_P4_P1, 'Un de plus'),
                         erreur('{{eval:q+s/r}}', M_P4_Q, 'Quotient non arrondi')])],
                     steps, hint, ['s < r'])


V_P4 = [
    p4(r"Lina a ${{a}}~\unit{€}$ et économise ${{r}}~\unit{€}$ par mois. Elle veut acheter un"
       r" vélo à ${{S}}~\unit{€}$.\n\nComplète : elle aura assez d'argent au bout de $?$ mois.",
       [var('a', '20..80'), var('r', '20|25|30|40|50'), var('q', '5..20'), var('s', '5..15'),
        var('S', 'eval:a+q*r+s')],
       [r"Au bout de $n$ mois, elle a ${{a}}+{{r}}n$ euros ; on veut ${{a}}+{{r}}n\geqslant {{S}}$.",
        r"${{r}}n\geqslant {{eval:S-a}}$, donc $n\geqslant {{eval:(S-a)/r;d}}$ environ.",
        r"$n$ est entier : " + p('{{eval:q+1}}') + r" mois."],
       "Écris son épargne au bout de n mois, puis résous l'inéquation.", 'mois'),
    p4(r"Tarif A : ${{c1}}~\unit{€}$ par mois. Tarif B : ${{b}}~\unit{€}$ d'inscription, puis"
       r" ${{c2}}~\unit{€}$ par mois.\n\nComplète : le tarif A devient plus cher que le tarif B"
       r" au bout de $?$ mois.",
       [var('c2', '10..25'), var('r', '3..8'), var('c1', 'eval:c2+r'), var('q', '5..20'),
        var('s', '1..7'), var('b', 'eval:q*r+s')],
       [r"Au bout de $n$ mois : A coûte ${{c1}}n$, B coûte ${{b}}+{{c2}}n$.",
        r"${{c1}}n>{{b}}+{{c2}}n$ donne ${{r}}n>{{b}}$, donc $n>\dfrac{ {{b}} }{ {{r}} }$, qui"
        r" n'est pas entier.",
        r"Le plus petit entier qui convient : " + p('{{eval:q+1}}') + r" mois."],
       "Écris le prix de chaque tarif au bout de n mois, puis résous A > B.", 'mois'),
    p4(r"Le niveau moyen des océans est aujourd'hui ${{a}}$ mm au-dessus du niveau de référence"
       r" et monte de ${{r}}$ mm par an. Une digue protège la côte tant que ce niveau ne dépasse"
       r" pas ${{S}}$ mm.\n\nComplète : selon ce modèle, la digue sera dépassée dans $?$ ans.",
       [var('a', '90..110'), var('r', '3|4'), var('q', '10..30'), var('s', '1..2'),
        var('S', 'eval:a+q*r+s')],
       [r"Dans $n$ ans, le niveau est ${{a}}+{{r}}n$ ; on veut ${{a}}+{{r}}n>{{S}}$.",
        r"${{r}}n>{{eval:S-a}}$, donc $n>\dfrac{ {{eval:S-a}} }{ {{r}} }$, qui n'est pas entier.",
        r"Le plus petit entier qui convient : " + p('{{eval:q+1}}') + r" ans."],
       "Écris le niveau dans n ans, puis résous l'inéquation.", 'ans'),
    p4(r"Un réservoir contient ${{V}}$ L d'eau et en perd ${{r}}$ L par jour. Une alerte se"
       r" déclenche dès qu'il reste moins de ${{S}}$ L.\n\nComplète : l'alerte se déclenche au"
       r" bout de $?$ jours.",
       [var('S', '50..150'), var('r', '20|25|30|40'), var('q', '5..20'), var('s', '5..15'),
        var('V', 'eval:S+q*r+s')],
       [r"Au bout de $n$ jours, il reste ${{V}}-{{r}}n$ litres ; on veut ${{V}}-{{r}}n<{{S}}$.",
        r"$-{{r}}n<{{eval:S-V}}$, donc $n>\dfrac{ {{eval:V-S}} }{ {{r}} }$ (le sens change en"
        r" divisant par $-{{r}}$), qui n'est pas entier.",
        r"Le plus petit entier qui convient : " + p('{{eval:q+1}}') + r" jours."],
       "Écris le volume au bout de n jours, puis résous l'inéquation.", 'jours'),
]
# Les variables u = unité (mot) : remplacer par la valeur fixe dans chaque variation.
for vi, unite in enumerate(('mois', 'mois', 'ans', 'jours')):
    V_P4[vi]['variables'] = [v for v in V_P4[vi]['variables'] if v['name'] != 'u']
    for k, e in enumerate(V_P4[vi]['blanks'][0]['expectedErrors']):
        e['message'] = e['message'].replace('{{u}}', unite)
S_P4 = [
    spec('Bonne réponse', 0, '11', 'correct', {'a': 50, 'r': 25, 'q': 10, 's': 10, 'S': 310}),
    spec('Erreur : un de moins', 0, '10', 'incorrect',
         {'a': 50, 'r': 25, 'q': 10, 's': 10, 'S': 310},
         M_P4_M1.replace('{{u}}', 'mois').replace('{{eval:q}}', '10')),
    spec('Erreur : quotient', 0, '10.4', 'incorrect',
         {'a': 50, 'r': 25, 'q': 10, 's': 10, 'S': 310}, M_P4_Q.replace('{{u}}', 'mois')),
    spec('Bonne réponse', 1, '9', 'correct',
         {'c2': 15, 'r': 5, 'c1': 20, 'q': 8, 's': 2, 'b': 42}),
    spec('Erreur : un de plus', 1, '10', 'incorrect',
         {'c2': 15, 'r': 5, 'c1': 20, 'q': 8, 's': 2, 'b': 42},
         M_P4_P1.replace('{{u}}', 'mois')),
    spec('Bonne réponse', 2, '21', 'correct', {'a': 100, 'r': 4, 'q': 20, 's': 2, 'S': 182}),
    spec('Bonne réponse', 3, '13', 'correct', {'S': 100, 'r': 40, 'q': 12, 's': 10, 'V': 590}),
    spec('Erreur : un de moins', 3, '12', 'incorrect',
         {'S': 100, 'r': 40, 'q': 12, 's': 10, 'V': 590},
         M_P4_M1.replace('{{u}}', 'jours').replace('{{eval:q}}', '12')),
]
ajouter('P4-probleme-seuil-croissance-lineaire', modele(
    "Problème : seuil d'une croissance linéaire", N_SEUIL, '1GEN-021', 2, V_P4, S_P4,
    'Plus petit entier qui franchit un seuil : économies, deux tarifs, digue et niveau des'
    ' océans, réservoir qui se vide ; pièges : un de moins, un de plus, quotient non arrondi',
    cours=False, delay=120))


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
