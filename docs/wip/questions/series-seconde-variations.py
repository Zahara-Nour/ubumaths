"""Écrit les 16 modèles neufs du chantier series-seconde-variations (2de, « Repérer un maximum :
variations et extrémums ») dans scripts/questions/2-series-variations/.

Phase 0 : docs/wip/series-seconde-variations-progress.md, section « Lot des modèles : phase 0 »
(C1 à C8, M1 à M5, A1, A2, P1) ; contenu : la composition validée,
docs/wip/questions/series-seconde-variations-composition.py (champ `ecrire` de chaque série).

Formes (comme le lot series-seconde-equations) :
- Cours : marqueur « question de cours » (`options.courseQuestion`) ; vrai/faux en `melanger: non`
  (Vrai = 0, Faux = 1). Les cartes à retourner sont des modèles à part (`courseCard`).
- Méthodes : choix simple (bonne proposition écrite en premier, index 0), sans calcul ; étapes à
  ranger : ```ranger, `signe: aucun`, étapes écrites dans le bon ordre ; réponses des specs =
  places dans l'ordre AFFICHÉ (scripts/questions/ranger-attendus.ts).
  Aucune erreur prévue sur ces cases (outil n° 124) : le piège de chaque option va dans la
  correction.
- A1, A2, P1 : cases d'écriture, trois erreurs prévues par case, vérifiées sur tous les tirages
  (aucune n'égale la bonne réponse).
Un coup de pouce par variation, qui ne donne jamais la réponse. Aucune variable `e` (Euler).

Rangement = nœud du point (arbre en prod, 2026-12-14).

Usage : python3 docs/wip/questions/series-seconde-variations.py scripts/questions/2-series-variations
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'

N_VAR = 'Fonctions > Généralités sur les fonctions > variations'
N_EXT = 'Fonctions > Généralités sur les fonctions > extremums'
N_MP = "Fonctions > Fonctions affines > coefficient directeur et ordonnée à l'origine"
N_VS = 'Fonctions > Fonctions affines > variations et signe'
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


def obtenu(message):
    """Message tel que le juge le rend (question:specs, « obtenu ») : f(x) → f\\left( x \\right)."""
    return (message.replace('f(x)', r'f\left( x \right)')
            .replace('V(x)', r'V \left( x \right)'))


def spec(desc, vi, answers, status, variables=None, message=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = obtenu(message)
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
        return x.replace('\\n\\n', '\n\n')
    if isinstance(x, list):
        return [sauts(y) for y in x]
    if isinstance(x, dict):
        return {k: sauts(v) for k, v in x.items()}
    return x


def tableau(lignes, entete=r'| $x$ | $f(x)$ |'):
    """Tableau de valeurs VERTICAL : une ligne par valeur de x."""
    return entete + '\n|---|---|\n' + ''.join('| $' + a + '$ | $' + b + '$ |\n' for a, b in lignes)


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# Places des étapes à ranger dans l'ordre AFFICHÉ, relevées par
# scripts/questions/ranger-attendus.ts (tirage fixe des specs).
ORDRES = json.loads('{"M2-0":["3","0","1","2"],"M2-1":["3","0","1","2"]}')


def ordre(cle, n=4):
    return ORDRES.get(cle, [str(k) for k in range(n)])


# =============================================================================================
# Sens de variation · Cours (2-345, 2-473), Méthodes (2-349), Applications (2-351)
# =============================================================================================

ajouter('C1-cours-carte-sens-de-variation', modele(
    "Cours : sens de variation d'une fonction", N_VAR, '2-345', 1,
    [carte_v(r"Que signifie « $f$ est croissante sur l'intervalle $I$ » ? Et « décroissante » ?"
             r" Que résume un tableau de variations ?",
             [r"$f$ est **croissante** sur $I$ si, pour tous nombres $a$ et $b$ de $I$ :"
              r" " + p(r"a<b\Rightarrow f(a)\leqslant f(b)") + r". Sa courbe "
              + PRIM_T('monte') + r" quand on la parcourt de gauche à droite.",
              r"$f$ est **décroissante** sur $I$ si, pour tous $a<b$ de $I$, "
              + p(r"f(a)\geqslant f(b)") + r" : sa courbe descend.",
              r"$f$ est **monotone** sur $I$ si elle est croissante sur tout $I$, ou décroissante sur"
              r" tout $I$.",
              r"Le **tableau de variations** résume tout : une flèche par intervalle (vers le haut :"
              r" croissante ; vers le bas : décroissante), avec les images aux bornes et aux"
              r" changements de sens."],
             "Pense à la courbe parcourue de gauche à droite : que fait-elle quand f est croissante ?")],
    [], 'Carte de cours : croissante, décroissante (pour tous a < b), monotone, tableau de'
    ' variations (flèches, images aux bornes et aux changements de sens)', carte=True))

H_C2 = "Reviens à la définition : « pour tous a < b de l'intervalle ». Deux valeurs suffisent-elles ?"
V_C2, S_C2 = serie_vf([
    (r"Vrai ou faux : si $f$ est croissante sur $[0\,;5]$, alors $f(1)\leqslant f(4)$.", True,
     [r"$1$ et $4$ sont dans $[0\,;5]$, avec $1<4$ : comme $f$ y est croissante, "
      + p(r"f(1)\leqslant f(4)") + r"."]),
    (r"Vrai ou faux : si $f(0)<f(3)$, alors $f$ est croissante sur $[0\,;3]$.", False,
     [r"Deux valeurs " + PRIM_T('ne suffisent pas') + r" : $f$ peut descendre puis remonter"
      r" entre $0$ et $3$.",
      r"La définition demande $f(a)\leqslant f(b)$ pour **tous** $a<b$ de l'intervalle."]),
    (r"Vrai ou faux : dans un tableau de variations, une flèche vers le bas signifie que $f$ est"
     r" négative.", False,
     [r"Une flèche vers le bas signifie que $f$ est " + PRIM_T('décroissante') + r" : ses valeurs"
      r" diminuent, mais elles peuvent rester positives (de $10$ à $3$, par exemple)."]),
    (r"Vrai ou faux : une fonction croissante sur $[0\,;2]$ et sur $[2\,;5]$ est croissante sur"
     r" $[0\,;5]$.", True,
     [r"La courbe monte jusqu'en $2$, puis continue de monter à partir de $2$ : elle"
      r" " + PRIM_T('monte sur tout') + r" $[0\,;5]$."]),
    (r"Vrai ou faux : un tableau de valeurs obtenu avec la calculatrice prouve le sens de variation"
     r" d'une fonction.", False,
     [r"Un tableau ne donne que quelques valeurs : il permet de " + PRIM_T('conjecturer')
      + r" le sens de variation, pas de le prouver.",
      r"Entre deux lignes du tableau, la fonction peut changer de sens."])],
    H_C2)
ajouter('C2-cours-vrai-faux-sens-de-variation', modele(
    'Cours : sens de variation, vrai ou faux', N_VAR, '2-473', 1, V_C2, S_C2,
    'Vrai ou faux : f croissante donne f(1) ⩽ f(4), deux valeurs ne suffisent pas, flèche vers le'
    ' bas ≠ négative, croissante sur deux intervalles accolés, un tableau de valeurs ne prouve rien'))

H_M1 = "Demande-toi ce que montre l'outil dont tu disposes : une courbe, un tableau, une formule ?"
V_M1, S_M1 = serie_choix([
    (r"La courbe de $f$ est tracée. Comment savoir si $f$ est croissante sur un intervalle ?",
     r"regarder si la courbe monte quand on la parcourt de gauche à droite",
     [r"regarder si la courbe monte quand on la parcourt de droite à gauche",
      r"regarder si la courbe est au-dessus de l'axe des abscisses",
      r"comparer seulement les images aux deux bornes"],
     [r"Croissante : quand $x$ augmente, $f(x)$ augmente ; on lit la courbe "
      + PRIM_T('de gauche à droite') + r", et elle monte.",
      r"Être au-dessus de l'axe des abscisses, c'est être positive, pas croissante ; les deux"
      r" bornes seules ne disent rien de ce qui se passe entre elles."],
     ('gauche à droite', ['droite à gauche', 'au-dessus de l\'axe', 'deux bornes'])),
    (r"On a le tableau de variations de $f$. Comment y lire le sens de variation ?",
     r"lire le sens des flèches, intervalle par intervalle",
     [r"lire le signe des nombres écrits au bout des flèches",
      r"une flèche vers le bas signifie que $f$ est négative",
      r"comparer seulement le premier et le dernier nombre"],
     [r"Chaque " + PRIM_T('flèche') + r" donne le sens sur son intervalle : vers le haut,"
      r" croissante ; vers le bas, décroissante.",
      r"Le signe des nombres dit si $f$ est positive ou négative, pas si elle monte ou descend."],
     ('les flèches', ['signe des nombres', 'flèche = signe', 'premier et dernier'])),
    (r"$f$ est donnée par sa formule, $f(x)=x^3-3x$. Comment décrire ses variations en seconde ?",
     r"tracer sa courbe ou un tableau de valeurs à la calculatrice : on obtient une conjecture",
     [r"un tableau de valeurs de la calculatrice prouve le sens de variation",
      r"calculer $f(0)$ et $f(1)$ : leur ordre donne le sens de variation",
      r"regarder le signe du nombre devant $x^3$"],
     [r"Sans autre outil, la calculatrice (courbe ou tableau de valeurs) permet de "
      + PRIM_T('conjecturer') + r" les variations.",
      r"Un tableau ou deux valeurs ne prouvent rien : entre deux valeurs, la fonction peut changer"
      r" de sens. Le signe du nombre devant $x$ ne vaut que pour une fonction affine."],
     ('conjecture à la calculatrice', ['le tableau prouve', 'deux valeurs', 'signe devant x³'])),
    (r"$f$ est croissante sur $[0\,;2]$ et décroissante sur $[2\,;6]$. Comment comparer $f(3)$ et"
     r" $f(5)$ ?",
     r"$3$ et $5$ sont dans $[2\,;6]$, où $f$ est décroissante : $f(3)\geqslant f(5)$",
     [r"$3<5$, donc $f(3)\leqslant f(5)$",
      r"$f$ est croissante sur $[0\,;2]$, donc $f(3)\leqslant f(5)$",
      r"on ne peut pas comparer sans calculer $f(3)$ et $f(5)$"],
     [r"On cherche un intervalle où $f$ est monotone et qui contient $3$ et $5$ : c'est"
      r" $[2\,;6]$, où $f$ est " + PRIM_T('décroissante') + r" ; l'ordre est inversé.",
      r"« $3<5$, donc $f(3)\leqslant f(5)$ » ne vaut que pour une fonction croissante. Si les deux"
      r" nombres étaient de part et d'autre de $2$, on ne pourrait pas conclure."],
     ('même intervalle, décroissante', ['ordre gardé', 'mauvais intervalle', 'impossible'])),
    (r"$f(x)=7-2x$. Comment trouver son sens de variation ?",
     r"regarder le signe du coefficient de $x$, ici $-2$",
     [r"regarder le signe de $7$, le premier nombre écrit",
      r"regarder le signe de $f(0)$",
      r"on ne peut pas le savoir sans tracer la courbe"],
     [r"$f$ est affine : son sens de variation est donné par le " + PRIM_T('signe de m')
      + r", le coefficient de $x$. Ici $m=-2<0$ : $f$ est décroissante.",
      r"$7$ est l'ordonnée à l'origine : il dit où la droite coupe l'axe des ordonnées, pas si elle"
      r" monte."],
     ('signe de m', ['premier nombre', 'signe de f(0)', 'courbe nécessaire']))],
    H_M1)
ajouter('M1-methode-decrire-les-variations', modele(
    'Méthode : comment décrire les variations ?', N_VAR, '2-349', 2, V_M1, S_M1,
    'Choisir l\'outil, sans calculer : courbe de gauche à droite, flèches du tableau, calculatrice'
    ' (conjecture), même intervalle monotone pour comparer, signe de m (pièges : lire de droite à'
    ' gauche, croire qu\'un tableau de valeurs prouve, comparer à travers un changement de sens)',
    delay=45))

M2_COURBE = ('```courbe\nx: -3 ; 5\ny: -5 ; 6\ngrille: 1 ; 1\n'
             'f(x) = x^2-2*x-3 sur [-2 ; 4]   bleu   nom=C_f\ntaille: moyenne\n'
             'description: Parabole tournée vers le haut, de (−2 ; 5) à (4 ; 5), point le plus bas'
             ' (1 ; −4).\n```')
H_M2 = "Commence par ce qu'on écrit sur la ligne des x, et finis par ce qui relie les nombres."
V_M2 = [
    ranger(r"On veut dresser le tableau de variations d'une fonction $f$ dont on a la courbe."
           r" Remets les étapes dans l'ordre.",
           [r"Lire l'ensemble de définition (abscisses des extrémités de la courbe) et l'écrire sur"
            r" la ligne des $x$.",
            r"Repérer les abscisses où la courbe change de sens et les placer sur la ligne des $x$.",
            r"Lire les images aux bornes et en ces abscisses, et les écrire sur la ligne de $f$.",
            r"Relier ces images par des flèches : vers le haut où la courbe monte, vers le bas où"
            r" elle descend."],
           [r"On écrit d'abord la ligne des $x$ : les bornes, puis les abscisses des "
            + PRIM_T('changements de sens') + r".",
            r"Ensuite les images de ces abscisses, et enfin les " + PRIM_T('flèches') + r" qui les"
            r" relient."],
           H_M2),
    ranger(r"Voici la courbe $\mathcal{C}_f$ d'une fonction $f$.\n\n" + M2_COURBE
           + r"\n\nOn veut dresser son tableau de variations. Remets les étapes dans l'ordre.",
           [r"Sur la ligne des $x$, écrire les bornes $-2$ et $4$.",
            r"Ajouter $1$ sur la ligne des $x$ : la courbe y change de sens.",
            r"Écrire les images : $f(-2)=5$, $f(1)=-4$ et $f(4)=5$.",
            r"Tracer une flèche vers le bas de $5$ à $-4$, puis vers le haut de $-4$ à $5$."],
           [r"Ligne des $x$ : les bornes $-2$ et $4$, puis l'abscisse du "
            + PRIM_T('changement de sens') + r", $1$.",
            r"Images lues sur la courbe, puis flèches : $f$ est décroissante sur $[-2\,;1]$ et"
            r" croissante sur $[1\,;4]$."],
           H_M2),
]
S_M2 = specs_ranger(0, ordre('M2-0')) + specs_ranger(1, ordre('M2-1'))
ajouter('M2-methode-tableau-de-variations-ranger-les-etapes', modele(
    'Méthode : dresser un tableau de variations, ranger les étapes', N_VAR, '2-349', 2, V_M2, S_M2,
    'Ranger : bornes sur la ligne des x, abscisses des changements de sens, images, flèches'
    ' (cas général, puis une parabole tracée)', delay=60))

# --- A1 : conjecturer les variations avec la calculatrice (2-351) -----------------------------

M_A1_DEC = (r"Sur cet intervalle, les valeurs de $f(x)$ diminuent quand $x$ augmente : $f$ y semble"
            r" décroissante.")
M_A1_TOUT = (r"$f(x)$ diminue d'abord, puis augmente : $f$ n'est pas croissante sur tout"
             r" l'intervalle du tableau.")
M_A1_IMG = (r"Ces bornes sont des valeurs de $f(x)$ : l'intervalle cherché porte sur $x$, lis la"
            r" colonne des $x$.")
A1_V0_X = ['a-2', 'a-1.5', 'a-1', 'a-0.5', 'a', 'a+0.5', 'a+1', 'a+1.5', 'a+2']
A1_V0_Y = ['k+4', 'k+2.25', 'k+1', 'k+0.25', 'k', 'k+0.25', 'k+1', 'k+2.25', 'k+4']
A1_V0_TAB = tableau([('{{eval:' + x + ';d}}', '{{eval:' + y + ';d}}')
                     for x, y in zip(A1_V0_X, A1_V0_Y)])

M_A1_GROS = (r"Avec le pas de $1$, $f(x)$ a la même valeur aux deux premières lignes : c'est le"
             r" second tableau, au pas de $0{,}25$, qui montre où $f(x)$ est la plus petite.")
M_A1_VAL = (r"C'est la plus petite valeur de $f(x)$ ; on demande la valeur de $x$ où elle est"
            r" atteinte.")
M_A1_VOIS = (r"Regarde la ligne suivante du second tableau : $f(x)$ y est encore plus petite.")
A1_V1_X1 = ['s', 's+1', 's+2', 's+3']
A1_V1_Y1 = ['c', 'c', 'c+2', 'c+6']
A1_V1_X2 = ['s', 's+0.25', 's+0.5', 's+0.75', 's+1']
A1_V1_Y2 = ['c', 'c-0.1875', 'c-0.25', 'c-0.1875', 'c']
A1_V1_TAB1 = tableau([('{{eval:' + x + '}}', '{{eval:' + y + '}}') for x, y in zip(A1_V1_X1, A1_V1_Y1)])
A1_V1_TAB2 = tableau([('{{eval:' + x + ';d}}', '{{eval:' + y + ';d}}')
                      for x, y in zip(A1_V1_X2, A1_V1_Y2)])

M_A1_MAXVAL = (r"C'est la plus grande valeur de $f(x)$, le maximum ; on demande la valeur de $x$ où"
               r" il semble atteint.")
M_A1_DERN = (r"C'est la dernière ligne du tableau ; cherche plutôt la ligne où $f(x)$ est la plus"
             r" grande.")
M_A1_ENT = (r"Ce $x$ entier n'est pas sur la bonne ligne : regarde aussi les lignes à virgule du"
            r" tableau, où $f(x)$ est la plus grande.")
A1_V2_X = ['m-1.5', 'm-1', 'm-0.5', 'm', 'm+0.5', 'm+1', 'm+1.5', 'm+2', 'm+2.5']
A1_V2_TAB = tableau([('{{eval:' + x + ';d}}',
                      '{{eval:-(' + x + ')^2+(2*m+1)*(' + x + ')+c;d}}') for x in A1_V2_X])

V_A1 = [
    variation(r"Avec la calculatrice, Inès obtient ce tableau de valeurs de la fonction"
              r" $f(x)=x^2-{{eval:2*a}}x{{eval:a^2+k;+}}$, avec un pas de $0{,}5$.\n\n" + A1_V0_TAB
              + r"\n\nD'après ce tableau, sur quel intervalle $f$ semble-t-elle croissante ?\n\n$?$",
              [var('a', '1..4'), var('k', '-3..3')],
              [case('[{{a}};{{eval:a+2}}]', [
                  erreur('[{{eval:a-2}};{{a}}]', M_A1_DEC, 'Intervalle où f décroît'),
                  erreur('[{{eval:a-2}};{{eval:a+2}}]', M_A1_TOUT, 'Tout le tableau'),
                  erreur('[{{k}};{{eval:k+4}}]', M_A1_IMG, 'Valeurs de f(x)')],
                  answerKind='intervalles')],
              [r"De $x={{eval:a-2}}$ à $x={{a}}$, $f(x)$ diminue, de ${{eval:k+4}}$ à ${{k}}$ ;"
               r" de $x={{a}}$ à $x={{eval:a+2}}$, elle augmente, de ${{k}}$ à ${{eval:k+4}}$.",
               r"$f$ semble croissante sur " + p(r"\left[{{a}}\,;{{eval:a+2}}\right]")
               + r". C'est une conjecture : le tableau ne montre que quelques valeurs."],
              r"Parcours la colonne des $f(x)$ de haut en bas : à partir de quelle ligne les valeurs"
              r" augmentent-elles ?",
              ['a^2+k != 0', 'k != a-2']),
    variation(r"Léo étudie $f(x)=x^2-{{eval:2*s+1}}x{{eval:s^2+s+c;+}}$. Avec un pas de $1$, sa"
              r" calculatrice donne :\n\n" + A1_V1_TAB1
              + r"\n\nIl pense que $f$ est croissante sur $\left[{{s}}\,;{{eval:s+3}}\right]$. Il"
              r" resserre le pas à $0{,}25$ entre ${{s}}$ et ${{eval:s+1}}$ :\n\n" + A1_V1_TAB2
              + r"\n\nD'après le second tableau, pour quelle valeur de $x$ la fonction $f$"
              r" semble-t-elle atteindre son minimum ?\n\n$x=?$",
              [var('s', '1..3'), var('c', '-3..4')],
              [case('{{eval:s+1/2}}', [
                  erreur('{{s}}', M_A1_GROS, 'Lecture au pas de 1'),
                  erreur('{{eval:c-1/4}}', M_A1_VAL, 'Valeur du minimum'),
                  erreur('{{eval:s+1/4}}', M_A1_VOIS, 'Ligne voisine')],
                  acceptDecimal=True)],
              [r"Au pas de $1$, $f({{s}})=f({{eval:s+1}})={{c}}$ : le tableau cache ce qui se passe"
               r" entre les deux.",
               r"Au pas de $0{,}25$, $f(x)$ descend jusqu'à ${{eval:c-0.25;d}}$, puis remonte : $f$"
               r" n'est pas croissante sur $\left[{{s}}\,;{{eval:s+3}}\right]$, et son minimum"
               r" semble atteint en " + p(r"x={{eval:s+0.5;d}}") + r"."],
              r"Dans le second tableau, cherche la ligne où $f(x)$ est la plus petite.",
              ['s^2+s+c != 0']),
    variation(r"Avec la calculatrice, on obtient ce tableau de valeurs de"
              r" $f(x)=-x^2+{{eval:2*m+1}}x{{eval:c;+}}$, avec un pas de $0{,}5$.\n\n" + A1_V2_TAB
              + r"\n\nVers quelle valeur de $x$ le maximum de $f$ semble-t-il atteint ?\n\n$x=?$",
              [var('m', '1..4'), var('c', '-2..3')],
              [case('{{eval:m+1/2}}', [
                  erreur('{{eval:(m+1/2)^2+c}}', M_A1_MAXVAL, 'Valeur du maximum'),
                  erreur('{{eval:m+5/2}}', M_A1_DERN, 'Dernière ligne'),
                  erreur('{{m}}', M_A1_ENT, 'Valeur entière voisine')],
                  acceptDecimal=True)],
              [r"La plus grande valeur de la colonne $f(x)$ est ${{eval:(m+0.5)^2+c;d}}$, sur la"
               r" ligne $x={{eval:m+0.5;d}}$ : avant, $f(x)$ augmente ; après, elle diminue.",
               r"Le maximum semble atteint vers " + p(r"x={{eval:m+0.5;d}}")
               + r" ; c'est une conjecture, qu'un pas plus petit permettrait d'affiner."],
              r"Cherche la ligne où $f(x)$ est la plus grande, et lis son $x$.",
              ['c != 0']),
]
S_A1 = [
    spec('a 2, k 1 : [2 ; 4]', 0, ['[2;4]'], 'correct', {'a': 2, 'k': 1}),
    spec('Intervalle où f décroît', 0, ['[0;2]'], 'incorrect', {'a': 2, 'k': 1}, M_A1_DEC),
    spec('Tout le tableau', 0, ['[0;4]'], 'incorrect', {'a': 2, 'k': 1}, M_A1_TOUT),
    spec('Valeurs de f(x)', 0, ['[1;5]'], 'incorrect', {'a': 2, 'k': 1}, M_A1_IMG),
    spec('s 2, c 1 : x = 2,5', 1, ['2,5'], 'correct', {'s': 2, 'c': 1}),
    spec('s 2, c 1 : x = 5/2', 1, ['\\frac{5}{2}'], 'correct', {'s': 2, 'c': 1}),
    spec('Lecture au pas de 1', 1, ['2'], 'incorrect', {'s': 2, 'c': 1}, M_A1_GROS),
    spec('Valeur du minimum', 1, ['0,75'], 'incorrect', {'s': 2, 'c': 1}, M_A1_VAL),
    spec('Ligne voisine', 1, ['2,25'], 'incorrect', {'s': 2, 'c': 1}, M_A1_VOIS),
    spec('m 2, c 1 : x = 2,5', 2, ['2,5'], 'correct', {'m': 2, 'c': 1}),
    spec('Valeur du maximum', 2, ['7,25'], 'incorrect', {'m': 2, 'c': 1}, M_A1_MAXVAL),
    spec('Dernière ligne', 2, ['4,5'], 'incorrect', {'m': 2, 'c': 1}, M_A1_DERN),
    spec('Valeur entière voisine', 2, ['2'], 'incorrect', {'m': 2, 'c': 1}, M_A1_ENT),
]
ajouter('A1-conjecturer-les-variations-avec-la-calculatrice', modele(
    'Conjecturer les variations avec la calculatrice', N_VAR, '2-351', 2, V_A1, S_A1,
    'Tableau de valeurs de la calculatrice (vertical) : intervalle où f semble croissante ; un pas'
    ' trop grossier cache un changement de sens (resserrer le pas) ; abscisse du maximum',
    delay=120, cours=False))

# =============================================================================================
# Extrémums · Cours (2-346), Méthodes (2-350), Problèmes (2-353)
# =============================================================================================

ajouter('C3-cours-carte-maximum-et-minimum', modele(
    "Cours : maximum et minimum d'une fonction", N_EXT, '2-346', 1,
    [carte_v(r"Qu'est-ce que le maximum d'une fonction $f$ sur un intervalle $I$ ? Et le minimum ?"
             r" Où les chercher ?",
             [r"$M$ est le **maximum** de $f$ sur $I$ s'il existe un nombre $a$ de $I$ tel que"
              r" " + p(r"f(a)=M") + r" et si " + p(r"f(x)\leqslant M") + r" pour tout $x$ de $I$."
              r" On dit que le maximum est **atteint** en $a$.",
              r"Le **minimum** $m$ : $f(x)\geqslant m$ pour tout $x$ de $I$, et $m$ est atteint.",
              r"Le maximum est une " + PRIM_T('valeur de f') + r" (une ordonnée), pas une abscisse :"
              r" « le maximum vaut $M$, atteint en $x=a$ ».",
              r"Sur un intervalle fermé, on le trouve à un changement de sens ou à une"
              r" **borne** de l'intervalle."],
             "Pense au point le plus haut de la courbe : que donnent son ordonnée et son abscisse ?")],
    [], 'Carte de cours : maximum (f(x) ⩽ M pour tout x, et atteint), minimum, valeur et non'
    ' abscisse, à un changement de sens ou à une borne', carte=True))

H_C4 = "Un maximum doit être une valeur atteinte par f, et la plus grande sur l'intervalle étudié."
V_C4, S_C4 = serie_vf([
    (r"Vrai ou faux : si $f(x)\leqslant 7$ pour tout $x$ de $I$, alors $7$ est le maximum de $f$ sur"
     r" $I$.", False,
     [r"Il faut aussi que $7$ soit " + PRIM_T('atteint') + r" : un nombre $a$ de $I$ avec"
      r" $f(a)=7$.",
      r"Par exemple, si $f(x)\leqslant 5$ partout, on a aussi $f(x)\leqslant 7$, mais $7$ n'est"
      r" pas le maximum."]),
    (r"Vrai ou faux : le maximum de $f$ sur $[-2\,;5]$ est atteint en $x=3$, donc le maximum vaut"
     r" $3$.", False,
     [r"$3$ est l'abscisse où le maximum est atteint ; le maximum, c'est la " + PRIM_T('valeur')
      + r" " + p(r"f(3)") + r"."]),
    (r"Vrai ou faux : un minimum peut être atteint à une borne de l'intervalle.", True,
     [r"Oui : si $f$ est croissante sur $[a\,;b]$, son minimum est $f(a)$, atteint à la"
      r" " + PRIM_T('borne') + r" $a$."]),
    (r"Vrai ou faux : si $f$ est croissante sur $[a\,;b]$, alors son maximum sur $[a\,;b]$ est"
     r" $f(b)$.", True,
     [r"Pour tout $x$ de $[a\,;b]$, $x\leqslant b$, donc $f(x)\leqslant f(b)$ : le maximum est"
      r" " + p(r"f(b)") + r", atteint en $b$."]),
    (r"Vrai ou faux : le maximum de $f$ sur $[0\,;2]$ est aussi son maximum sur $[0\,;10]$.",
     False,
     [r"Sur $[0\,;10]$, $f$ peut prendre des valeurs " + PRIM_T('plus grandes')
      + r" entre $2$ et $10$ : le maximum dépend de l'intervalle."])],
    H_C4)
ajouter('C4-cours-vrai-faux-maximum-et-minimum', modele(
    'Cours : maximum et minimum, vrai ou faux', N_EXT, '2-346', 1, V_C4, S_C4,
    'Vrai ou faux : majorant non atteint, abscisse ≠ maximum, minimum à une borne, f croissante a'
    ' pour maximum f(b), le maximum dépend de l\'intervalle'))

H_M3 = "Un maximum, c'est la plus grande valeur de f(x) sur l'intervalle demandé, et pas une abscisse."
V_M3, S_M3 = serie_choix([
    (r"On a le tableau de variations de $f$ sur $[a\,;b]$. Où chercher son maximum ?",
     r"comparer les nombres au bout des flèches qui montent : les sommets et les bornes",
     [r"prendre le plus grand nombre de la ligne des $x$",
      r"prendre l'image de la borne de droite, $f(b)$",
      r"prendre le premier sommet du tableau, sans comparer"],
     [r"Le maximum est la plus grande valeur de $f$ : on " + PRIM_T('compare')
      + r" les sommets (en haut des flèches) et, si besoin, les images des bornes.",
      r"La ligne des $x$ donne des abscisses, pas des valeurs de $f$ ; $f(b)$ n'est le maximum que"
      r" si $f$ est croissante jusqu'en $b$."],
     ('comparer les sommets', ['ligne des x', 'f(b)', 'premier sommet'])),
    (r"On a la courbe de $f$. Comment lire son maximum, et où il est atteint ?",
     r"trouver le point le plus haut : son ordonnée est le maximum, son abscisse dit où il est"
     r" atteint",
     [r"trouver le point le plus haut : son abscisse est le maximum",
      r"trouver le point le plus à droite de la courbe",
      r"lire où la courbe coupe l'axe des ordonnées"],
     [r"Le maximum est une valeur de $f$ : c'est l'" + PRIM_T('ordonnée') + r" du point le plus"
      r" haut ; son abscisse dit où il est atteint.",
      r"Le point le plus à droite a la plus grande abscisse, pas forcément la plus grande"
      r" ordonnée."],
     ('ordonnée du point le plus haut', ['abscisse', 'point le plus à droite', 'axe des'
                                         ' ordonnées'])),
    (r"Le tableau de variations de $f$ va de $-2$ à $5$. On cherche le maximum de $f$ sur"
     r" $[0\,;3]$. Que faire ?",
     r"ne garder que la partie du tableau entre $0$ et $3$, puis y chercher la plus grande valeur",
     [r"prendre le maximum de $f$ sur tout le tableau",
      r"prendre un sommet du tableau, même s'il est en dehors de $[0\,;3]$",
      r"prendre $f(0)$, la première valeur"],
     [r"Le maximum dépend de l'intervalle : on " + PRIM_T('restreint') + r" le tableau à"
      r" $[0\,;3]$.",
      r"Un sommet situé hors de $[0\,;3]$ ne compte pas : la valeur doit être atteinte dans"
      r" l'intervalle."],
     ('restreindre le tableau', ['tout le tableau', 'sommet hors de l\'intervalle', 'f(0)'])),
    (r"$f$ est croissante sur $[a\,;b]$. Où est son maximum sur $[a\,;b]$ ?",
     r"c'est $f(b)$, atteint en $b$",
     [r"c'est $f(a)$, atteint en $a$", r"c'est le nombre $b$",
      r"on ne peut pas le savoir sans la courbe"],
     [r"$f$ croissante : plus $x$ est grand, plus $f(x)$ est grand ; le maximum est "
      + p(r"f(b)") + r".",
      r"$b$ est l'endroit où le maximum est atteint ; le maximum, c'est la valeur $f(b)$."],
     ('f(b)', ['f(a)', 'le nombre b', 'impossible'])),
    (r"Un éleveur veut un enclos rectangulaire d'aire maximale avec une longueur de grillage"
     r" donnée. Quelle démarche suivre ?",
     r"exprimer l'aire en fonction d'une longueur $x$, puis lire le maximum sur la courbe ou le"
     r" tableau de cette fonction",
     [r"essayer deux ou trois rectangles et garder le plus grand",
      r"prendre $x$ le plus grand possible",
      r"calculer le périmètre de l'enclos"],
     [r"On " + PRIM_T('modélise') + r" : l'aire devient une fonction de $x$, dont on cherche le"
      r" maximum.",
      r"Quelques essais ne garantissent pas d'avoir trouvé le plus grand ; le $x$ le plus grand"
      r" peut donner une aire nulle."],
     ('modéliser par une fonction', ['quelques essais', 'x le plus grand', 'périmètre']))],
    H_M3)
ajouter('M3-methode-ou-chercher-le-maximum', modele(
    'Méthode : où chercher le maximum ?', N_EXT, '2-350', 2, V_M3, S_M3,
    'Choisir la démarche, sans calculer : sommets et bornes du tableau, ordonnée du point le plus'
    ' haut, restreindre à l\'intervalle, f croissante → f(b), modéliser (pièges : donner'
    ' l\'abscisse, garder un sommet hors de l\'intervalle)', delay=45))

# --- P1 : problèmes d'optimisation (2-353) ----------------------------------------------------

M_P1_ORD = r"C'est l'aire maximale, une ordonnée ; on demande la largeur $x$, une abscisse."
M_P1_NUL = r"Pour cette largeur, l'aire est nulle : c'est le point le plus bas, pas le plus haut."
M_P1_PER = r"C'est le périmètre du rectangle ; lis la largeur sous le point le plus haut de la courbe."
M_P1_ABS = r"C'est la largeur $x$, une abscisse ; l'aire maximale est l'ordonnée du point le plus haut."
M_P1_PER2 = r"C'est le périmètre du rectangle ; l'aire maximale se lit sur l'axe des ordonnées."
M_P1_NUL2 = r"C'est la largeur pour laquelle l'aire est nulle ; lis l'ordonnée du point le plus haut."
V_P1_0 = variation(
    r"Avec ${{eval:4*n}}$ m de grillage, on veut clôturer un enclos rectangulaire. On note $x$ sa"
    r" largeur, en mètres, et $A(x)$ son aire, en m². Voici la courbe de la fonction $A$.\n\n"
    "```courbe\nx: -1 ; {{eval:2*n+1}}\ny: -1 ; {{eval:n^2+n}}\ngrille: 1 ; {{n}}\n"
    "axes: x = Largeur (m) ; y = Aire (m²)\nf(x) = x*({{eval:2*n}}-x) sur [0 ; {{eval:2*n}}]   bleu\n"
    "taille: grande\ndescription: Courbe en cloche : aire nulle pour x = 0 et x = {{eval:2*n}},"
    " point le plus haut ({{n}} ; {{eval:n^2}}).\n```\n\n"
    r"Pour quelle largeur l'aire est-elle maximale ?\n\n$x=?$ m\n\nQuelle est l'aire maximale ?"
    r"\n\n$?$ m²",
    [var('n', '3|5|6')],
    [case('{{n}}', [erreur('{{eval:n^2}}', M_P1_ORD, 'Aire au lieu de la largeur'),
                    erreur('{{eval:2*n}}', M_P1_NUL, 'Aire nulle'),
                    erreur('{{eval:4*n}}', M_P1_PER, 'Périmètre')]),
     case('{{eval:n^2}}', [erreur('{{n}}', M_P1_ABS, 'Largeur au lieu de l\'aire'),
                           erreur('{{eval:4*n}}', M_P1_PER2, 'Périmètre'),
                           erreur('{{eval:2*n}}', M_P1_NUL2, 'Abscisse où l\'aire est nulle')])],
    [r"Le point le plus haut de la courbe est $({{n}}\,;{{eval:n^2}})$ : l'aire est maximale pour"
     r" " + p(r"x={{n}}") + r" m.",
     r"L'aire maximale est son ordonnée, " + p(r"{{eval:n^2}}") + r" m². L'enclos est alors un"
     r" carré de ${{n}}$ m de côté."],
    r"Cherche le point le plus haut de la courbe : que donnent son abscisse et son ordonnée ?")

M_P1_T = r"C'est l'instant où la balle est au plus haut, une abscisse ; on demande une hauteur."
M_P1_H0 = r"C'est la hauteur au départ, à $t = 0$ ; la balle monte encore ensuite."
M_P1_SOL = r"C'est l'instant où la balle touche le sol ; on demande une hauteur."
M_P1_H = r"C'est la hauteur maximale, une ordonnée ; on demande l'instant, une abscisse."
M_P1_SOL2 = r"À cet instant, la balle touche le sol ; elle est au plus haut avant."
M_P1_ZERO = r"À $t = 0$, la balle vient d'être lancée et monte encore."
V_P1_1 = variation(
    r"Une balle est lancée vers le haut. Sa hauteur, en mètres, au bout de $t$ secondes est $h(t)$ ;"
    r" voici la courbe de la fonction $h$.\n\n"
    "```courbe\nx: -1 ; {{eval:T+r+1}}\ny: -2 ; {{eval:5*r^2+5}}\ngrille: 1 ; 5\n"
    "axes: x = Temps (s) ; y = Hauteur (m)\n"
    "f(x) = {{eval:5*r^2}}-5*(x-{{T}})^2 sur [0 ; {{eval:T+r}}]   bleu\n"
    "taille: grande\ndescription: Courbe en cloche : hauteur {{eval:5*r^2-5*T^2}} m au départ,"
    " point le plus haut ({{T}} ; {{eval:5*r^2}}), sol atteint à t = {{eval:T+r}} s.\n```\n\n"
    r"Quelle est la hauteur maximale atteinte par la balle ?\n\n$?$ m\n\nAu bout de combien de"
    r" secondes est-elle atteinte ?\n\n$t=?$ s",
    [var('r', '2|3'), var('T', '1|2')],
    [case('{{eval:5*r^2}}', [erreur('{{T}}', M_P1_T, 'Instant au lieu de la hauteur'),
                             erreur('{{eval:5*r^2-5*T^2}}', M_P1_H0, 'Hauteur de départ'),
                             erreur('{{eval:T+r}}', M_P1_SOL, 'Instant du sol')]),
     case('{{T}}', [erreur('{{eval:5*r^2}}', M_P1_H, 'Hauteur au lieu de l\'instant'),
                    erreur('{{eval:T+r}}', M_P1_SOL2, 'Instant du sol'),
                    erreur('0', M_P1_ZERO, 'Instant du lancer')])],
    [r"Le point le plus haut de la courbe est $({{T}}\,;{{eval:5*r^2}})$.",
     r"La hauteur maximale est son ordonnée, " + p(r"{{eval:5*r^2}}") + r" m, atteinte au bout de"
     r" " + p(r"{{T}}") + r" s, son abscisse."],
    r"Le maximum se lit en ordonnée, l'instant en abscisse, au même point de la courbe.")

M_P1_BVAL = r"C'est le bénéfice maximal, en euros ; on demande le nombre d'objets, une valeur de $x$."
M_P1_BORNE = (r"C'est la plus grande production possible ; le bénéfice n'y est pas maximal : la flèche"
              r" descend avant.")
M_P1_BMIN = r"En $x = 0$, le bénéfice est le plus petit : c'est le minimum, pas le maximum."
M_P1_BX = r"C'est le nombre d'objets ; on demande le bénéfice, la valeur au sommet du tableau."
M_P1_BFIN = r"C'est le bénéfice pour la plus grande production ; il est plus petit que celui du sommet."
M_P1_BNEG = r"C'est le minimum du bénéfice, une perte ; le maximum est en haut d'une flèche."
V_P1_2 = variation(
    r"Un artisan fabrique entre $0$ et $60$ objets par semaine. Son bénéfice, en euros, pour $x$"
    r" objets est $B(x)$, dont voici le tableau de variations.\n\n"
    "```variation\nvariable: x\ndomain: 0, {{a}}, 60\n\nvariation: B(x)\n  0: -200, bottom\n"
    "  {{a}}: {{M}}, top\n  60: {{d}}, bottom\n```\n\n"
    r"Combien d'objets doit-il fabriquer pour que son bénéfice soit maximal ?\n\n$x=?$\n\n"
    r"Quel est alors son bénéfice ?\n\n$?$ €",
    [var('a', '20|30|40'), var('M', '600|800|900'), var('d', '100|200|300')],
    [case('{{a}}', [erreur('{{M}}', M_P1_BVAL, 'Bénéfice au lieu du nombre d\'objets'),
                    erreur('60', M_P1_BORNE, 'Plus grande production'),
                    erreur('0', M_P1_BMIN, 'Minimum')]),
     case('{{M}}', [erreur('{{a}}', M_P1_BX, 'Nombre d\'objets au lieu du bénéfice'),
                    erreur('{{d}}', M_P1_BFIN, 'Bénéfice à 60 objets'),
                    erreur('-200', M_P1_BNEG, 'Minimum')])],
    [r"$B$ est croissante sur $[0\,;{{a}}]$, puis décroissante sur $[{{a}}\,;60]$ : le maximum est"
     r" au sommet du tableau.",
     r"Il doit fabriquer " + p(r"{{a}}") + r" objets ; son bénéfice est alors de "
     + p(r"{{M}}") + r" €."],
    r"Le maximum est en haut d'une flèche qui monte : lis le $x$ et la valeur de ce sommet.")

M_P1_XB = (r"Avec le tableau seul, on n'en est pas sûr : le maximum peut se trouver un peu avant cette"
           r" valeur, le tableau ne dit pas de quel côté du plus grand volume il est.")
M_P1_XB2 = (r"Avec le tableau seul, on n'en est pas sûr : le maximum peut se trouver un peu après cette"
            r" valeur, le tableau ne dit pas de quel côté du plus grand volume il est.")
M_P1_VMAX = r"C'est un volume, une valeur de $V(x)$ ; l'encadrement porte sur $x$."
M_P1_LARGE0 = (r"C'est vrai, mais trop large : le tableau permet d'encadrer $x$ entre deux de ses"
               r" lignes.")
P1_V3_X = ['0.5', '1', '1.5', '2', '2.5', '3', '3.5', '4', '4.5']
P1_V3_TAB = tableau([('{{eval:' + x + ';d}}', '{{eval:' + x + '*(10+4*k-2*' + x + ')^2;d}}')
                     for x in P1_V3_X], r'| $x$ | $V(x)$ |')
V_P1_3 = variation(
    r"Dans une plaque carrée de ${{eval:10+4*k}}$ cm de côté, on découpe un carré de $x$ cm de côté"
    r" à chaque coin, puis on plie pour former une boîte sans couvercle. Son volume, en cm³, est"
    r" $V(x)=x({{eval:10+4*k}}-2x)^2$. La calculatrice donne ce tableau de valeurs :\n\n"
    + P1_V3_TAB
    + r"\n\nAvec ce tableau seul, donne les deux valeurs de $x$ du tableau, les plus proches"
    r" possible, entre lesquelles on est sûr que se trouve la valeur de $x$ pour laquelle le volume"
    r" est maximal.\n\n$?\leqslant x\leqslant ?$",
    [var('k', '0|1')],
    [case('{{eval:k+1}}', [erreur('{{eval:k+3/2}}', M_P1_XB, 'Borne au plus grand volume'),
                           erreur('{{eval:(k+3/2)*(7+4*k-2*k)^2}}', M_P1_VMAX, 'Volume'),
                           erreur('0', M_P1_LARGE0, 'Encadrement trop large')],
          acceptDecimal=True),
     case('{{eval:k+2}}', [erreur('{{eval:k+3/2}}', M_P1_XB2, 'Borne au plus grand volume'),
                           erreur('{{eval:(k+3/2)*(7+4*k-2*k)^2}}', M_P1_VMAX, 'Volume'),
                           erreur('{{eval:5+2*k}}', M_P1_LARGE0, 'Encadrement trop large')],
          acceptDecimal=True)],
    [r"Le plus grand volume du tableau est atteint pour $x={{eval:k+1.5;d}}$ ; avant, $V(x)$"
     r" augmente, après, il diminue.",
     r"Le maximum est donc entre les lignes voisines : "
     + p(r"{{eval:k+1}}\leqslant x\leqslant {{eval:k+2}}") + r". On ne peut pas dire de quel côté"
     r" de ${{eval:k+1.5;d}}$ il se trouve."],
    r"Trouve la ligne du plus grand volume : le maximum peut être un peu avant ou un peu après.")

V_P1 = [V_P1_0, V_P1_1, V_P1_2, V_P1_3]
VP0 = {'n': 5}
VP1 = {'r': 3, 'T': 2}
VP2 = {'a': 30, 'M': 800, 'd': 200}
VP3 = {'k': 0}
S_P1 = [
    spec('n 5 : x = 5, aire 25', 0, ['5', '25'], 'correct', VP0),
    spec('Aire au lieu de la largeur', 0, ['25', '25'], 'incorrect', VP0, M_P1_ORD),
    spec('Aire nulle', 0, ['10', '25'], 'incorrect', VP0, M_P1_NUL),
    spec('Périmètre', 0, ['20', '25'], 'incorrect', VP0, M_P1_PER),
    spec('Largeur au lieu de l\'aire', 0, ['5', '5'], 'incorrect', VP0, M_P1_ABS),
    spec('Périmètre (aire)', 0, ['5', '20'], 'incorrect', VP0, M_P1_PER2),
    spec('Abscisse où l\'aire est nulle', 0, ['5', '10'], 'incorrect', VP0, M_P1_NUL2),
    spec('r 3, T 2 : 45 m, 2 s', 1, ['45', '2'], 'correct', VP1),
    spec('Instant au lieu de la hauteur', 1, ['2', '2'], 'incorrect', VP1, M_P1_T),
    spec('Hauteur de départ', 1, ['25', '2'], 'incorrect', VP1, M_P1_H0),
    spec('Instant du sol', 1, ['5', '2'], 'incorrect', VP1, M_P1_SOL),
    spec('Hauteur au lieu de l\'instant', 1, ['45', '45'], 'incorrect', VP1, M_P1_H),
    spec('Instant du sol (t)', 1, ['45', '5'], 'incorrect', VP1, M_P1_SOL2),
    spec('Instant du lancer', 1, ['45', '0'], 'incorrect', VP1, M_P1_ZERO),
    spec('a 30, M 800, d 200 : 30 objets, 800 €', 2, ['30', '800'], 'correct', VP2),
    spec('Bénéfice au lieu du nombre d\'objets', 2, ['800', '800'], 'incorrect', VP2, M_P1_BVAL),
    spec('Plus grande production', 2, ['60', '800'], 'incorrect', VP2, M_P1_BORNE),
    spec('Minimum (x)', 2, ['0', '800'], 'incorrect', VP2, M_P1_BMIN),
    spec('Nombre d\'objets au lieu du bénéfice', 2, ['30', '30'], 'incorrect', VP2, M_P1_BX),
    spec('Bénéfice à 60 objets', 2, ['30', '200'], 'incorrect', VP2, M_P1_BFIN),
    spec('Minimum (bénéfice)', 2, ['30', '-200'], 'incorrect', VP2, M_P1_BNEG),
    spec('k 0 : 1 ⩽ x ⩽ 2', 3, ['1', '2'], 'correct', VP3),
    spec('Borne au plus grand volume (gauche)', 3, ['1,5', '2'], 'incorrect', VP3, M_P1_XB),
    spec('Volume', 3, ['73,5', '2'], 'incorrect', VP3, M_P1_VMAX),
    spec('Encadrement trop large (gauche)', 3, ['0', '2'], 'incorrect', VP3, M_P1_LARGE0),
    spec('Borne au plus grand volume (droite)', 3, ['1', '1,5'], 'incorrect', VP3, M_P1_XB2),
    spec('Encadrement trop large (droite)', 3, ['1', '5'], 'incorrect', VP3, M_P1_LARGE0),
]
ajouter('P1-probleme-optimisation-lire-un-maximum', modele(
    "Problème d'optimisation : lire un maximum", N_EXT, '2-353', 3, V_P1, S_P1,
    'Aire maximale d\'un enclos (courbe), hauteur maximale d\'une balle et instant (courbe),'
    ' bénéfice maximal (tableau de variations), volume d\'une boîte (tableau de valeurs, encadrer'
    ' x du maximum)', delay=240, cours=False))

# =============================================================================================
# Coefficient directeur et ordonnée à l'origine · Cours (2-347, 2-474), Méthodes, Applications
# =============================================================================================

ajouter('C5-cours-carte-fonction-affine-m-et-p', modele(
    "Cours : fonction affine, coefficient directeur et ordonnée à l'origine", N_MP, '2-347', 1,
    [carte_v(r"$f(x)=mx+p$ est une fonction affine. Que représentent $p$ et $m$ ? Comment calculer"
             r" $m$ ? Comment les lire sur la droite ?",
             [r"$p=f(0)$ est l'**ordonnée à l'origine** : la droite coupe l'axe des ordonnées au"
              r" point " + p(r"(0\,;p)") + r".",
              r"$m$ est le **coefficient directeur** : pour tous nombres $a\neq b$, "
              + p(r"m=\dfrac{f(b)-f(a)}{b-a}") + r". C'est le " + PRIM_T("taux d'accroissement")
              + r", le même partout.",
              r"Quand $x$ augmente de $1$, $f(x)$ augmente de $m$ ; quand $x$ augmente de $h$,"
              r" $f(x)$ augmente de $m\times h$.",
              r"Sur la droite : depuis un de ses points, on avance de $1$ vers la droite, et on monte"
              r" de $m$ (on descend si $m<0$)."],
             "Pense à f(0), puis à ce qui se passe quand x augmente de 1.")],
    [], 'Carte de cours : p = f(0), m = (f(b) − f(a))/(b − a), taux d\'accroissement constant,'
    ' x + h → f(x) + mh, lecture sur la droite', carte=True))

H_C6 = "p est la valeur de f en 0 ; m est l'augmentation de f(x) quand x augmente de 1."
V_C6, S_C6 = serie_vf([
    (r"Vrai ou faux : pour $f(x)=3-2x$, l'ordonnée à l'origine est $-2$.", False,
     [r"$f(0)=3-2\times 0=" + PRIM + r"{3}$ : l'ordonnée à l'origine est $3$.",
      r"$-2$ est le coefficient directeur, le nombre qui multiplie $x$."]),
    (r"Vrai ou faux : si $f(x)=4x+1$, quand $x$ augmente de $1$, $f(x)$ augmente de $4$.", True,
     [r"$f(x+1)=4x+4+1=f(x)+" + PRIM + r"{4}$ : c'est le coefficient directeur."]),
    (r"Vrai ou faux : pour une fonction affine $f$, le quotient $\dfrac{f(b)-f(a)}{b-a}$ dépend"
     r" des nombres $a$ et $b$ choisis.", False,
     [r"Pour une fonction affine, ce quotient vaut toujours " + p(r"m") + r", quels que soient"
      r" $a\neq b$ : le taux d'accroissement est " + PRIM_T('le même partout') + r"."]),
    (r"Vrai ou faux : la droite qui représente $f(x)=mx+p$ passe par le point $(0\,;p)$.", True,
     [r"$f(0)=m\times 0+p=p$ : le point " + p(r"(0\,;p)") + r" est sur la droite, sur l'axe des"
      r" ordonnées."]),
    (r"Vrai ou faux : si $f$ est affine, avec $f(2)=5$ et $f(4)=9$, alors $m=2$.", True,
     [r"$m=\dfrac{f(4)-f(2)}{4-2}=\dfrac{9-5}{2}=" + PRIM + r"{2}$."])],
    H_C6)
ajouter('C6-cours-vrai-faux-coefficient-directeur-et-ordonnee', modele(
    "Cours : coefficient directeur et ordonnée à l'origine, vrai ou faux", N_MP, '2-474', 1,
    V_C6, S_C6,
    'Vrai ou faux : p de 3 − 2x, augmentation de 4 pour 4x + 1, quotient indépendant de a et b,'
    ' point (0 ; p), m par deux images'))

H_M4 = "m est un quotient de différences ; p est la valeur de f en 0."
V_M4, S_M4 = serie_choix([
    (r"$f$ est affine, avec $f(2)=5$ et $f(6)=13$. Comment trouver $m$ ?",
     r"$m=\dfrac{f(6)-f(2)}{6-2}$",
     [r"$m=\dfrac{6-2}{f(6)-f(2)}$", r"$m=f(6)-f(2)$", r"$m=\dfrac{f(6)}{6}$"],
     [r"$m$ est le quotient de la différence des " + PRIM_T('images') + r" par la différence des"
      r" abscisses : $\dfrac{13-5}{6-2}=2$.",
      r"Le quotient inversé, ou la seule différence des images, ne donnent pas $m$ ; $\dfrac{f(6)}{6}$"
      r" oublie l'ordonnée à l'origine."],
     ('quotient des différences', ['quotient inversé', 'différence seule', 'f(6)/6'])),
    (r"La droite qui représente $f$ est tracée. Comment lire $m$ ?",
     r"partir d'un point de la droite, avancer de $1$ vers la droite et compter de combien on monte"
     r" ou on descend",
     [r"lire où la droite coupe l'axe des ordonnées",
      r"lire où la droite coupe l'axe des abscisses",
      r"avancer de $1$ vers la droite et compter de combien on monte, sans tenir compte d'une"
      r" descente"],
     [r"Quand $x$ augmente de $1$, $f(x)$ varie de $m$ : on avance de $1$ et on compte la"
      r" " + PRIM_T('montée') + r" (négative si la droite descend).",
      r"Où la droite coupe l'axe des ordonnées, on lit $p$, pas $m$."],
     ('avancer de 1', ['axe des ordonnées', 'axe des abscisses', 'signe oublié'])),
    (r"$f(x)=3-2x$. Que vaut $m$ ?",
     r"$-2$, le nombre qui multiplie $x$",
     [r"$3$, le premier nombre écrit", r"$2$", r"$-3$"],
     [r"$f(x)=-2x+3$ : le coefficient directeur est le " + PRIM_T('coefficient de x')
      + r", signe compris : $m=-2$.",
      r"$3$ est l'ordonnée à l'origine ; écrire $2$ oublie le signe."],
     ('coefficient de x', ['premier nombre', 'signe oublié', '−3'])),
    (r"$f(x)=2(x-3)$. Comment trouver $m$ et $p$ ?",
     r"développer d'abord : $f(x)=2x-6$, puis lire les coefficients",
     [r"lire directement $m=2$ et $p=-3$", r"lire directement $m=2$ et $p=3$",
      r"$f$ n'est pas affine, à cause de la parenthèse"],
     [r"On " + PRIM_T('développe') + r" pour avoir la forme $mx+p$ : $f(x)=2x-6$, donc $m=2$ et"
      r" $p=-6$.",
      r"Le $-3$ de la parenthèse est multiplié par $2$ : ce n'est pas $p$."],
     ('développer', ['p = −3', 'p = 3', 'pas affine'])),
    (r"Comment trouver l'ordonnée à l'origine $p$ d'une fonction affine $f$ ?",
     r"calculer $f(0)$, ou lire l'ordonnée du point où la droite coupe l'axe des ordonnées",
     [r"lire l'abscisse du point où la droite coupe l'axe des abscisses",
      r"calculer $f(1)$",
      r"calculer $f(1)-f(0)$"],
     [r"$p=" + PRIM + r"{f(0)}$ : c'est la hauteur où la droite coupe l'axe des ordonnées.",
      r"L'axe des abscisses donne la valeur où $f$ s'annule ; $f(1)-f(0)$ donne $m$."],
     ('f(0)', ['axe des abscisses', 'f(1)', 'f(1) − f(0)']))],
    H_M4)
ajouter('M4-methode-trouver-m-ou-p', modele(
    'Méthode : comment trouver m ou p ?', N_MP, '2-347', 2, V_M4, S_M4,
    'Choisir la démarche, sans calculer : quotient des différences, avancer de 1 sur la droite,'
    ' coefficient de x, développer d\'abord, p = f(0) (pièges : quotient inversé, lire p sur l\'axe'
    ' des abscisses, prendre le premier nombre écrit)', delay=45))

# --- A2 : m comme taux d'accroissement (2-347) ------------------------------------------------

M_A2_M = r"C'est la variation pour une augmentation de $1$ ; ici $x$ augmente de plus que $1$."
M_A2_IMG = r"C'est une image de $f$ ; on demande de combien $f(x)$ varie, c'est-à-dire une différence."
M_A2_SOM = r"On multiplie $m$ par l'augmentation de $x$, on ne les additionne pas."
M_A2_DIFF = (r"C'est la différence des images ; divise-la par la différence des valeurs de $x$, le pas"
             r" du tableau.")
M_A2_INV = r"Tu as divisé la différence des $x$ par celle des images : c'est l'inverse."
M_A2_SIGNE = r"Vérifie le signe : $f(x)$ augmente-t-il ou diminue-t-il quand $x$ augmente ?"
M_A2_PREM = (r"C'est l'image de la première valeur du tableau, qui n'est pas $0$ ; $p$ est l'image de"
             r" $0$.")
M_A2_PSIG = (r"Pour remonter de $x$ jusqu'à $0$, $x$ diminue : on retire $m$ fois cet écart, on ne"
             r" l'ajoute pas.")
M_A2_PUN = (r"Tu n'as reculé que d'une unité : pour aller jusqu'à $x = 0$, il faut reculer de la"
            r" première valeur de $x$ du tableau.")
A2_TAB = tableau([('{{eval:x0+' + str(i) + '*h}}', '{{eval:m*(x0+' + str(i) + '*h)+p}}')
                  for i in range(4)])

M_A2_MOY = (r"Tu as divisé le prix par le nombre de kilomètres : ce prix moyen contient aussi le"
            r" forfait.")
M_A2_TDIFF = (r"C'est la différence de prix ; divise-la par la différence des distances.")
M_A2_TINV = r"Tu as divisé la différence des distances par celle des prix : c'est l'inverse."
M_A2_TPREM = (r"C'est le prix de la première course ; il contient le forfait et le prix des"
              r" kilomètres.")
M_A2_TSIG = r"Il faut retirer le prix des kilomètres de la première course, pas l'ajouter."
M_A2_TUN = r"Tu n'as retiré le prix que d'un kilomètre ; la première course en fait davantage."

V_A2 = [
    variation(r"$f$ est la fonction affine $f(x)={{m}}x{{eval:p;+}}$.\n\nQuand $x$ augmente de"
              r" ${{h}}$, de combien $f(x)$ varie-t-il ? Donne un nombre négatif si $f(x)$"
              r" diminue.\n\n$?$",
              [var('m', '-4|-3|-2|2|3|4|5'), var('h', '2..6'), var('p', '-6..6')],
              [case('{{eval:m*h}}', [erreur('{{m}}', M_A2_M, 'Variation pour 1'),
                                     erreur('{{eval:m*h+p}}', M_A2_IMG, 'Image f(h)'),
                                     erreur('{{eval:m+h}}', M_A2_SOM, 'Somme m + h')])],
              [r"Quand $x$ augmente de $1$, $f(x)$ varie de $m={{m}}$.",
               r"Quand $x$ augmente de ${{h}}$, $f(x)$ varie de $m\times {{h}}={{m}}\times {{h}}="
               + PRIM + r"{ {{eval:m*h}} }$."],
              r"Pour une augmentation de $1$, $f(x)$ varie de $m$ ; et pour une augmentation de"
              r" ${{h}}$ ?",
              ['p != 0', 'm*h != m+h', 'm != m*h+p', 'm+h != m*h+p']),
    variation(r"$f$ est une fonction affine, $f(x)=mx+p$. Voici un tableau de ses valeurs :\n\n"
              + A2_TAB + r"\n\nQue vaut $m$ ?\n\n$m=?$\n\nQue vaut $p$ ?\n\n$p=?$",
              [var('m', '-3|-2|2|3'), var('h', '2|3'), var('x0', '2..4'), var('p', '-5..5')],
              [case('{{m}}', [erreur('{{eval:m*h}}', M_A2_DIFF, 'Différence des images'),
                              erreur('{{eval:1/m}}', M_A2_INV, 'Quotient inversé'),
                              erreur('{{eval:-m}}', M_A2_SIGNE, 'Signe')]),
               case('{{p}}', [erreur('{{eval:m*x0+p}}', M_A2_PREM, 'Première image'),
                              erreur('{{eval:2*m*x0+p}}', M_A2_PSIG, 'Écart ajouté'),
                              erreur('{{eval:m*(x0-1)+p}}', M_A2_PUN, 'Une seule unité')])],
              [r"Quand $x$ augmente de ${{h}}$, $f(x)$ varie de ${{eval:m*h}}$ : "
               r"$m=\dfrac{ {{eval:m*h}} }{ {{h}} }=" + PRIM + r"{ {{m}} }$.",
               r"De $x={{x0}}$ à $x=0$, $x$ diminue de ${{x0}}$ : "
               r"$p=f({{x0}})-{{m;()}}\times {{x0}}={{eval:m*x0+p}}{{eval:-m*x0;+}}="
               + PRIM + r"{ {{p}} }$."],
              r"Le pas du tableau est constant : de combien $f(x)$ varie-t-il d'une ligne à"
              r" l'autre ?",
              ['m*(x0-1)+p != 2*m*x0+p']),
    variation(r"Un taxi facture un forfait de prise en charge, plus un prix fixe par kilomètre. Le"
              r" prix, en euros, d'une course de $x$ km est $f(x)=mx+p$. Une course de ${{a}}$ km"
              r" coûte ${{eval:p+q*a/2}}$ €, une course de ${{eval:a+d}}$ km coûte"
              r" ${{eval:p+q*(a+d)/2}}$ €.\n\nQuel est le prix d'un kilomètre, $m$ ?\n\n$m=?$ €"
              r"\n\nQuel est le forfait, $p$ ?\n\n$p=?$ €",
              [var('q', '3|4|5'), var('p', '3..6'), var('a', '4|6|8'), var('d', '4|6|10')],
              [case('{{eval:q/2}}', [erreur('{{eval:(p+q*(a+d)/2)/(a+d)}}', M_A2_MOY, 'Prix moyen'),
                                     erreur('{{eval:q*d/2}}', M_A2_TDIFF, 'Différence des prix'),
                                     erreur('{{eval:2/q}}', M_A2_TINV, 'Quotient inversé')],
                    acceptDecimal=True),
               case('{{p}}', [erreur('{{eval:p+q*a/2}}', M_A2_TPREM, 'Prix de la première course'),
                              erreur('{{eval:p+q*a}}', M_A2_TSIG, 'Kilomètres ajoutés'),
                              erreur('{{eval:p+q*(a-1)/2}}', M_A2_TUN, 'Un seul kilomètre')],
                    acceptDecimal=True)],
              [r"$m$ est le prix d'un kilomètre : $m=\dfrac{ {{eval:p+q*(a+d)/2}}-{{eval:p+q*a/2}} }"
               r"{ {{eval:a+d}}-{{a}} }=\dfrac{ {{eval:q*d/2}} }{ {{d}} }="
               + PRIM + r"{ {{eval:q/2;d}} }$ €.",
               r"$p$ est le forfait, le prix pour $0$ km : $p={{eval:p+q*a/2}}-{{eval:q/2;d}}\times"
               r" {{a}}=" + PRIM + r"{ {{p}} }$ €."],
              r"Deux courses diffèrent de ${{d}}$ km : de combien leurs prix diffèrent-ils ?",
              ['(p+q*(a+d)/2)/(a+d) != q*d/2']),
]
VA0 = {'m': 3, 'h': 4, 'p': 2}
VA1 = {'m': -2, 'h': 3, 'x0': 2, 'p': 5}
VA2 = {'q': 3, 'p': 4, 'a': 6, 'd': 4}
S_A2 = [
    spec('m 3, h 4, p 2 : 12', 0, ['12'], 'correct', VA0),
    spec('Variation pour 1', 0, ['3'], 'incorrect', VA0, M_A2_M),
    spec('Image f(h)', 0, ['14'], 'incorrect', VA0, M_A2_IMG),
    spec('Somme m + h', 0, ['7'], 'incorrect', VA0, M_A2_SOM),
    spec('m −2, h 3, x0 2, p 5 : m = −2, p = 5', 1, ['-2', '5'], 'correct', VA1),
    spec('Différence des images', 1, ['-6', '5'], 'incorrect', VA1, M_A2_DIFF),
    spec('Quotient inversé', 1, ['-\\frac{1}{2}', '5'], 'incorrect', VA1, M_A2_INV),
    spec('Signe', 1, ['2', '5'], 'incorrect', VA1, M_A2_SIGNE),
    spec('Première image', 1, ['-2', '1'], 'incorrect', VA1, M_A2_PREM),
    spec('Écart ajouté', 1, ['-2', '-3'], 'incorrect', VA1, M_A2_PSIG),
    spec('Une seule unité', 1, ['-2', '3'], 'incorrect', VA1, M_A2_PUN),
    spec('q 3, p 4, a 6, d 4 : m = 1,5, p = 4', 2, ['1,5', '4'], 'correct', VA2),
    spec('Prix moyen', 2, ['1,9', '4'], 'incorrect', VA2, M_A2_MOY),
    spec('Différence des prix', 2, ['6', '4'], 'incorrect', VA2, M_A2_TDIFF),
    spec('Quotient inversé', 2, ['\\frac{2}{3}', '4'], 'incorrect', VA2, M_A2_TINV),
    spec('Prix de la première course', 2, ['1,5', '13'], 'incorrect', VA2, M_A2_TPREM),
    spec('Kilomètres ajoutés', 2, ['1,5', '22'], 'incorrect', VA2, M_A2_TSIG),
    spec('Un seul kilomètre', 2, ['1,5', '11,5'], 'incorrect', VA2, M_A2_TUN),
]
ajouter('A2-coefficient-directeur-et-taux-d-accroissement', modele(
    "Coefficient directeur et taux d'accroissement", N_MP, '2-347', 2, V_A2, S_A2,
    'm comme taux d\'accroissement : variation de f(x) quand x augmente de h ; m et p d\'un tableau'
    ' de valeurs à pas constant ; prix au kilomètre et forfait d\'un taxi',
    delay=120, cours=False))

# =============================================================================================
# Variations et signe d'une fonction affine · Cours (2-348, 2-352), Méthodes (2-352)
# =============================================================================================

ajouter('C7-cours-carte-variations-et-signe-affine', modele(
    "Cours : variations et signe d'une fonction affine", N_VS, '2-348', 1,
    [carte_v(r"$f(x)=mx+p$. Quel est le sens de variation de $f$ ? Où s'annule-t-elle, et quel est"
             r" son signe ?",
             [r"Si " + p(r"m>0") + r", $f$ est **croissante** : la droite monte. Si " + p(r"m<0")
              + r", $f$ est **décroissante** : la droite descend. Si $m=0$, $f$ est constante.",
              r"Le sens de variation ne dépend " + PRIM_T('que du signe de m') + r", jamais de $p$.",
              r"Pour $m\neq 0$ : $f(x)=0$ pour " + p(r"x=-\dfrac{p}{m}") + r".",
              r"$f(x)$ est du **signe de $m$** à droite de $-\dfrac{p}{m}$, du signe contraire à"
              r" gauche : on le résume dans un tableau de signes."],
             "Pense à la droite : monte-t-elle ou descend-elle ? Où coupe-t-elle l'axe des abscisses ?")],
    [], 'Carte de cours : m > 0 croissante, m < 0 décroissante, m = 0 constante ; racine −p/m ;'
    ' signe de m à droite de la racine', carte=True))

H_C8 = "Le sens de variation dépend du signe de m seulement ; le signe de f(x) dépend de x."
V_C8, S_C8 = serie_vf([
    (r"Vrai ou faux : $f(x)=-3x+5$ est croissante, car $5>0$.", False,
     [r"Le sens de variation se lit sur $m=-3<0$ : $f$ est " + PRIM_T('décroissante') + r".",
      r"$5$ est l'ordonnée à l'origine : il ne dit rien du sens."]),
    (r"Vrai ou faux : $f(x)=2x-6$ est négative sur $\left]-\infty\,;3\right[$.", True,
     [r"$2x-6=0$ pour $x=3$, et $m=2>0$ : $f(x)$ est " + PRIM_T('négative à gauche') + r" de"
      r" $3$, positive à droite."]),
    (r"Vrai ou faux : la droite qui représente une fonction affine décroissante coupe toujours"
     r" l'axe des abscisses à droite de l'origine.", False,
     [r"Cela dépend aussi de $p$ : $f(x)=-x-2$ est décroissante et s'annule en"
      r" $x=" + PRIM + r"{-2}$, à gauche de l'origine."]),
    (r"Vrai ou faux : $f(x)=4-x$ est décroissante.", True,
     [r"$f(x)=-x+4$ : $m=" + PRIM + r"{-1}<0$, $f$ est décroissante."]),
    (r"Vrai ou faux : une fonction affine croissante est positive.", False,
     [r"Croissante ne veut pas dire positive : $f(x)=x-3$ est croissante, mais"
      r" " + p(r"f(0)=-3<0") + r"."])],
    H_C8)
ajouter('C8-cours-vrai-faux-variations-et-signe-affine', modele(
    "Cours : variations et signe d'une fonction affine, vrai ou faux", N_VS, '2-352', 1, V_C8,
    S_C8,
    'Vrai ou faux : −3x + 5 croissante car 5 > 0, signe de 2x − 6, droite décroissante et axe des'
    ' abscisses, 4 − x décroissante, croissante ≠ positive'))

H_M5 = "Le sens de variation se lit sur m seul ; le signe demande aussi où f s'annule."
V_M5, S_M5 = serie_choix([
    (r"Pour trouver le sens de variation de $f(x)=mx+p$, que regarde-t-on ?",
     r"le signe de $m$ seulement",
     [r"le signe de $p$", r"les signes de $m$ et de $p$", r"le signe de $f(0)$"],
     [r"$m>0$ : croissante ; $m<0$ : décroissante. Le sens dépend " + PRIM_T('de m seul') + r".",
      r"$p=f(0)$ donne la hauteur de la droite en $0$, pas sa pente."],
     ('signe de m', ['signe de p', 'm et p', 'f(0)'])),
    (r"Pour trouver le signe de $f(x)=mx+p$, avec $m\neq 0$, que regarde-t-on ?",
     r"la valeur $-\dfrac{p}{m}$ où $f$ s'annule, et le signe de $m$",
     [r"le signe de $p$ seulement", r"la valeur $-\dfrac{m}{p}$ et le signe de $m$",
      r"le signe de $m$ seulement"],
     [r"$f(x)=0$ pour " + p(r"x=-\dfrac{p}{m}") + r" ; à droite, $f(x)$ a le signe de $m$, à"
      r" gauche le signe contraire.",
      r"$-\dfrac{m}{p}$ est le quotient inversé ; le signe de $m$ seul ne dit pas où $f$ change de"
      r" signe."],
     ('racine et signe de m', ['signe de p', '−m/p', 'signe de m seul'])),
    (r"$f(x)=5-2x$. Quel nombre donne le sens de variation de $f$ ?",
     r"$-2$ : $f$ est décroissante",
     [r"$5$ : $f$ est croissante", r"$2$ : $f$ est croissante",
      r"$5$ et $-2$ ont des signes contraires : on ne peut pas conclure"],
     [r"$f(x)=-2x+5$ : le coefficient de $x$ est " + p(r"m=-2") + r", négatif ; $f$ est"
      r" décroissante.",
      r"$5$ est le premier nombre écrit, mais c'est $p$ ; écrire $2$ oublie le signe."],
     ('m = −2', ['premier nombre', 'signe oublié', 'pas de conclusion'])),
    (r"Sur un graphique, que disent $m$ et $p$ de la droite qui représente $f(x)=mx+p$ ?",
     r"$m$ donne la pente (elle monte ou descend), $p$ la hauteur où elle coupe l'axe des"
     r" ordonnées",
     [r"$p$ donne la pente, $m$ la hauteur où elle coupe l'axe des ordonnées",
      r"$m$ donne l'endroit où elle coupe l'axe des abscisses",
      r"$m$ et $p$ donnent tous les deux la pente"],
     [r"$m$ est le " + PRIM_T('coefficient directeur') + r" : la pente ; $p=f(0)$ est l'ordonnée"
      r" à l'origine.",
      r"La droite coupe l'axe des abscisses en $-\dfrac{p}{m}$, qui dépend de $m$ et de $p$."],
     ('m pente, p hauteur', ['échangés', 'axe des abscisses', 'les deux'])),
    (r"$f(x)=-3x+4$. Comment comparer $f(1{,}2)$ et $f(1{,}7)$ ?",
     r"$f$ est décroissante ($m=-3$) et $1{,}2<1{,}7$, donc $f(1{,}2)>f(1{,}7)$",
     [r"$1{,}2<1{,}7$, donc $f(1{,}2)<f(1{,}7)$",
      r"$4>0$, donc $f$ est croissante et $f(1{,}2)<f(1{,}7)$",
      r"on ne peut pas comparer sans calculer les deux images"],
     [r"On utilise le " + PRIM_T('sens de variation') + r" : $m=-3<0$, $f$ est décroissante,"
      r" elle inverse l'ordre.",
      r"Pas besoin de calculer ; et le signe de $4$ ne dit rien du sens."],
     ('sens de variation', ['ordre gardé', 'signe de p', 'calcul nécessaire']))],
    H_M5)
ajouter('M5-methode-affine-que-regarder', modele(
    'Méthode : fonction affine, que regarder pour le sens et le signe ?', N_VS, '2-352', 2,
    V_M5, S_M5,
    'Choisir ce qu\'on regarde, sans calculer : signe de m, racine −p/m et signe de m, coefficient'
    ' de x, m pente et p hauteur, comparer par le sens (pièges : regarder p, prendre −m/p)',
    delay=45))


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
