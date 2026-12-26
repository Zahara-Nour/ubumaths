"""Écrit les 13 modèles neufs du chantier series-4e-pythagore (4e, « Calculer une longueur dans un triangle
rectangle : le théorème de Pythagore ») dans scripts/questions/4e-series-pythagore/.

Phase 0 validée par David le 2026-12-20 : docs/wip/series-4e-pythagore-progress.md, section
« Lot des modèles : phase 0 ».

Formes (comme les lots series-4e-programmes et series-4e-puissances) :
- Cours : cartes à retourner (C1, C3, C5 : `courseCard`, modèles à part, non évaluables) et vrai/faux
  (`melanger: non`, Vrai = 0, Faux = 1). Intention `course`.
- Méthodes : choix SIMPLE de la démarche, sans calcul (bonne proposition écrite en premier, index 0,
  options mélangées). Intention `method`.
- P1 (problèmes en situation) et R1 (tester un triangle) : cases numériques, trois erreurs prévues par case,
  vérifiées sur tous les tirages par `verifier()` (ni la bonne réponse, ni deux erreurs égales).
- A1 : choix sur un programme, intention `algorithm`.
Un coup de pouce par variation, qui ne donne jamais la réponse. Variables sans `e` ni `i`.

Rangement = nœud du point (lu en base) : 4-019, 4-020 « définition » ; 4-034 « calcul de longueurs » ;
4-072 « réciproque » ; 4-066 « instructions conditionnelles ».

Usage : python3 docs/wip/questions/series-4e-pythagore.py scripts/questions/4e-series-pythagore
        python3 docs/wip/questions/series-4e-pythagore.py --verifier
"""
import json
import math
import os
import sys

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
N_RAC = 'Nombres et calculs > Racines carrées : sens et écritures > définition'
N_LONG = 'Géométrie > Théorème de Pythagore > calcul de longueurs'
N_REC = 'Géométrie > Théorème de Pythagore > réciproque'
N_COND = 'Algorithmique > Variables et instructions > instructions conditionnelles'


def spec(desc, vi, answers, status, variables=None, message=None):
    expected = {'status': status}
    if message:
        expected['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def modele(title, noeud, point, variations, specs, description, intent=None, carte=False, delay=20):
    options = {}
    if intent:
        options['intent'] = intent
    if carte:
        options['courseCard'] = True
    return {'rangement': {'noeud': noeud, 'point': point}, 'title': title, 'description': description,
            'grades': ['4'], 'level': 1, 'delay': delay, 'status': 'draft', 'options': options,
            'shared': {}, 'variations': variations, 'testSpecs': specs}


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


def vrai_faux(affirmation, vrai, steps, hint, variables=None, conditions=None):
    return tirage({'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
                   'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
                   'hint': hint}, variables, conditions)


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai, variables=None):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct', variables),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect', variables)]


def tape(x):
    """Nombre tel que l'élève le tape (virgule décimale)."""
    s = ('%.2f' % x).rstrip('0').rstrip('.') if isinstance(x, float) else str(x)
    return s.replace('.', '{,}')


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# =============================================================================================
# 1. Racine carrée d'un nombre (4-019, 4-020)
# =============================================================================================

ajouter('01-C1-carte-racine-carree', modele(
    "Cours : la racine carrée d'un nombre (carte)", N_RAC, '4-019',
    [carte_v(r"Qu'est-ce que la racine carrée d'un nombre positif $a$ ? Comment l'encadrer entre deux entiers ?",
             [r"Pour $a$ positif, $\sqrt{a}$ est le nombre **positif** dont le carré vaut $a$ : $\sqrt{25} = 5$,"
              r" car $5^2 = 25$ et $5$ est positif.",
              r"La racine carrée d'un nombre **négatif** n'existe pas : aucun carré n'est négatif.",
              r"Pour $a$ positif : $(\sqrt{a})^2 = a$ et $\sqrt{a^2} = a$.",
              r"Le côté d'un carré d'aire $a$ mesure $\sqrt{a}$. La calculatrice en donne une valeur approchée,"
              r" qu'on arrondit.",
              r"Pour encadrer $\sqrt{30}$, on cherche les deux carrés qui entourent $30$ : $25 < 30 < 36$, donc"
              r" $5 < \sqrt{30} < 6$."],
             r"Quel nombre positif a pour carré $49$ ?")],
    [], "Carte de cours : définition de la racine carrée (positive, de carré a), pas de racine d'un négatif,"
    " (√a)² = a et √(a²) = a, côté d'un carré, encadrement par les carrés voisins", 'course', carte=True, delay=30))

ajouter('02-C2-vrai-faux-racine-carree', modele(
    'Cours : vrai ou faux sur la racine carrée', N_RAC, '4-019',
    [vrai_faux(r"Le nombre $\sqrt{-{{a}}}$ n'existe pas.", True,
               [r"Un carré n'est jamais négatif : aucun nombre n'a pour carré $-{{a}}$.",
                r"La racine carrée d'un nombre négatif n'existe pas."],
               r"Peut-on trouver un nombre dont le carré vaut $-{{a}}$ ?",
               [('a', '2..20')]),
     vrai_faux(r"$\sqrt{ {{eval:k^2}} }$ vaut ${{k}}$ ou $-{{k}}$.", False,
               [r"$\sqrt{ {{eval:k^2}} }$ est le nombre **positif** dont le carré vaut ${{eval:k^2}}$ : c'est ${{k}}$.",
                r"$-{{k}}$ a bien pour carré ${{eval:k^2}}$, mais une racine carrée est toujours positive."],
               r"Une racine carrée peut-elle être négative ?",
               [('k', '2..12')]),
     vrai_faux(r"$\sqrt{ {{eval:2*k}} } = {{k}}$.", False,
               [r"${{k}}^2 = {{eval:k^2}}$, et non ${{eval:2*k}}$ : ${{k}}$ n'est pas la racine carrée de"
                r" ${{eval:2*k}}$.",
                r"La racine carrée n'est pas la moitié : on cherche le nombre dont le **carré** vaut"
                r" ${{eval:2*k}}$."],
               r"Calcule ${{k}}^2$.",
               [('k', '3..12')]),
     vrai_faux(r"$(\sqrt{ {{a}} })^2 = {{a}}$.", True,
               [r"$\sqrt{ {{a}} }$ est le nombre positif dont le carré vaut ${{a}}$ : son carré est donc ${{a}}$.",
                r"Pour tout nombre $a$ positif, $(\sqrt{a})^2 = a$."],
               r"Que vaut le carré de $\sqrt{ {{a}} }$, par définition ?",
               [('a', '2|3|5|6|7|10|11|13|15|17')])],
    specs_vf(0, True, {'a': 9}) + specs_vf(1, False, {'k': 7}) + specs_vf(2, False, {'k': 8})
    + specs_vf(3, True, {'a': 7}),
    "Vrai ou faux : racine d'un nombre négatif, racine toujours positive, la racine n'est pas la moitié,"
    " (√a)² = a", 'course'))

ajouter('03-M1-methode-racine-carree', modele(
    'Méthode : calculer avec une racine carrée', N_RAC, '4-019',
    [choix(r"Pour calculer $\sqrt{(-{{k}})^2}$, on…",
           r"calcule d'abord $(-{{k}})^2 = {{eval:k^2}}$, puis sa racine carrée : on trouve ${{k}}$",
           [r"écrit $-{{k}}$ : la racine carrée et le carré s'annulent",
            r"dit que ce nombre n'existe pas, car il contient un nombre négatif",
            r"calcule d'abord $\sqrt{-{{k}}}$, puis son carré"],
           [r"Sous la racine, il y a $(-{{k}})^2 = {{eval:k^2}}$, un nombre positif : on calcule d'abord ce carré,"
            r" puis $\sqrt{ {{eval:k^2}} } = {{k}}$.",
            r"Une racine carrée est toujours positive : $-{{k}}$ ne convient pas. Le nombre sous la racine est"
            r" positif, donc la racine existe. Et $\sqrt{-{{k}}}$ n'existe pas."],
           r"Le nombre sous la racine est-il positif ou négatif ?",
           [('k', '2..12')]),
     choix(r"Pour savoir si le nombre $\sqrt{ {{a}} - {{b}} }$ existe, on regarde…",
           r"le signe du nombre sous la racine, ${{a}} - {{b}}$",
           [r"le signe du résultat de la racine carrée",
            r"si ${{a}} - {{b}}$ est un carré parfait",
            r"si ${{a}}$ et ${{b}}$ sont des nombres entiers"],
           [r"La racine carrée existe si, et seulement si, le nombre sous la racine est positif : on regarde le"
            r" signe de ${{a}} - {{b}}$.",
            r"Une racine carrée, quand elle existe, est toujours positive. Un nombre qui n'est pas un carré parfait"
            r" a quand même une racine (une valeur approchée)."],
           r"De quels nombres la racine carrée n'existe-t-elle pas ?",
           [('a', '2..20'), ('b', '2..20')], ['a!=b']),
     choix(r"Un carré a une aire de ${{a}}~\unit{cm^2}$. Pour trouver la longueur de son côté, on calcule…",
           r"$\sqrt{ {{a}} }$",
           [r"${{a}} \div 4$", r"${{a}} \div 2$", r"${{a}}^2$"],
           [r"L'aire d'un carré de côté $c$ vaut $c^2$ : on cherche le nombre positif dont le carré vaut ${{a}}$,"
            r" c'est $\sqrt{ {{a}} }$.",
            r"Diviser par $4$ donne le côté à partir du **périmètre**, pas de l'aire ; diviser par $2$ ne donne pas"
            r" le côté ; ${{a}}^2$ élève au carré au lieu de prendre la racine."],
           r"Comment calcule-t-on l'aire d'un carré à partir de son côté ?",
           [('a', '10..90')])],
    specs_choix(0, 'Carré puis racine', ['−k', "n'existe pas", '√(−k) d\'abord'], {'k': 5})
    + specs_choix(1, 'Signe sous la racine', ['signe du résultat', 'carré parfait', 'entiers'], {'a': 3, 'b': 8})
    + specs_choix(2, 'Racine carrée', ['÷ 4', '÷ 2', 'carré'], {'a': 30}),
    "Choisir sans calculer : carré d'abord sous la racine, existence par le signe, côté d'un carré d'aire donnée",
    'method'))

ajouter('04-M2-methode-encadrer', modele(
    'Méthode : encadrer une racine carrée', N_RAC, '4-020',
    [choix(r"Pour encadrer $\sqrt{ {{n}} }$ entre deux nombres entiers consécutifs, on…",
           r"cherche les deux carrés parfaits consécutifs qui entourent ${{n}}$",
           [r"divise ${{n}}$ par $2$", r"prend ${{eval:n-1}}$ et ${{eval:n+1}}$",
            r"arrondit ${{n}}$ à la dizaine"],
           [r"Les carrés parfaits $1, 4, 9, 16, 25, 36\ldots$ ont des racines entières : on cherche les deux qui"
            r" entourent ${{n}}$, ici ${{eval:m^2}} < {{n}} < {{eval:(m+1)^2}}$.",
            r"Diviser par $2$ ne donne pas une racine ; ${{eval:n-1}}$ et ${{eval:n+1}}$ entourent ${{n}}$, pas sa"
            r" racine ; arrondir ${{n}}$ ne dit rien de $\sqrt{ {{n}} }$."],
           r"Quels nombres ont une racine carrée entière ?",
           [('m', '2..9'), ('r', '1..{{eval:2*m}}'), ('n', 'eval:m*m+r')]),
     choix(r"On sait que ${{eval:m^2}} < {{n}} < {{eval:(m+1)^2}}$. On en déduit que…",
           r"${{m}} < \sqrt{ {{n}} } < {{eval:m+1}}$",
           [r"${{eval:m^2}} < \sqrt{ {{n}} } < {{eval:(m+1)^2}}$",
            r"${{eval:n-1}} < \sqrt{ {{n}} } < {{eval:n+1}}$",
            r"$\sqrt{ {{n}} } = {{m}}$"],
           [r"${{eval:m^2}} = {{m}}^2$ et ${{eval:(m+1)^2}} = {{eval:m+1}}^2$ : $\sqrt{ {{n}} }$ est entre les racines"
            r" de ces deux carrés, ${{m}}$ et ${{eval:m+1}}$.",
            r"L'encadrement porte sur ${{n}}$, pas sur sa racine ; $\sqrt{ {{n}} }$ n'est pas entier, puisque"
            r" ${{n}}$ n'est pas un carré parfait."],
           r"De quels nombres ${{eval:m^2}}$ et ${{eval:(m+1)^2}}$ sont-ils les carrés ?",
           [('m', '2..9'), ('r', '1..{{eval:2*m}}'), ('n', 'eval:m*m+r')])],
    specs_choix(0, 'Carrés qui entourent', ['moitié', 'n − 1 et n + 1', 'dizaine'], {'m': 5, 'r': 5, 'n': 30})
    + specs_choix(1, 'Racines des carrés', ['les carrés', 'n − 1 et n + 1', 'égal à m'], {'m': 5, 'r': 5, 'n': 30}),
    "Choisir sans calculer : chercher les carrés parfaits qui entourent n, puis en déduire l'encadrement de √n",
    'method'))

# =============================================================================================
# 2. Calculer une longueur avec Pythagore (4-034)
# =============================================================================================

ajouter('05-C3-carte-pythagore', modele(
    'Cours : le théorème de Pythagore (carte)', N_LONG, '4-034',
    [carte_v(r"Que dit le théorème de Pythagore ? Comment s'en sert-on pour calculer une longueur ?",
             [r"Dans un triangle rectangle, l'**hypoténuse** est le côté opposé à l'angle droit : c'est le plus"
              r" long côté.",
              r"**Théorème de Pythagore** : si le triangle $ABC$ est rectangle en $A$, alors"
              r" $BC^2 = AB^2 + AC^2$.",
              r"Pour l'hypoténuse, on **ajoute** les carrés des deux autres côtés, puis on prend la racine"
              r" carrée : $BC = \sqrt{AB^2 + AC^2}$.",
              r"Pour un autre côté, on **soustrait** : $AB^2 = BC^2 - AC^2$, donc $AB = \sqrt{BC^2 - AC^2}$.",
              r"La valeur exacte s'écrit avec une racine carrée, comme $\sqrt{65}$ ; la valeur approchée se donne"
              r" arrondie : $\sqrt{65} \approx 8{,}1$."],
             r"Dans un triangle rectangle en $A$, quel côté est en face de l'angle droit ?")],
    [], "Carte de cours : hypoténuse, égalité de Pythagore, ajouter pour l'hypoténuse, soustraire pour un autre"
    " côté, valeur exacte ou arrondie", 'course', carte=True, delay=30))

HYP = r"{{if:s==0|[BC]|}}{{if:s==1|[AC]|}}{{if:s==2|[AB]|}}"
SOM = r"{{if:s==0|A|}}{{if:s==1|B|}}{{if:s==2|C|}}"

ajouter('06-C4-vrai-faux-pythagore', modele(
    'Cours : vrai ou faux sur le théorème de Pythagore', N_LONG, '4-034',
    [vrai_faux(r"Le triangle $ABC$ est rectangle en $" + SOM + r"$. Son hypoténuse est le côté $" + HYP + r"$.",
               True,
               [r"L'hypoténuse est le côté **opposé** à l'angle droit, ici l'angle de sommet $" + SOM + r"$ : c'est"
                r" $" + HYP + r"$.",
                r"C'est le seul côté qui ne passe pas par $" + SOM + r"$."],
               r"Quel côté ne passe pas par le sommet de l'angle droit ?",
               [('s', '0..2')]),
     vrai_faux(r"Si le triangle $ABC$ est rectangle en $A$, alors $BC = AB + AC$.", False,
               [r"Le théorème de Pythagore porte sur les **carrés** des longueurs : $BC^2 = AB^2 + AC^2$.",
                r"D'ailleurs, dans un triangle, un côté est toujours plus court que la somme des deux autres."],
               r"Que dit exactement le théorème de Pythagore ?"),
     vrai_faux(r"Dans un triangle rectangle, l'hypoténuse est le plus long des trois côtés.", True,
               [r"$BC^2 = AB^2 + AC^2$ : $BC^2$ est plus grand que $AB^2$ et que $AC^2$, donc $BC$ est le plus"
                r" long côté.",
                r"L'hypoténuse, opposée à l'angle droit, est toujours le plus long côté."],
               r"Compare $BC^2$ à $AB^2$ dans l'égalité de Pythagore."),
     vrai_faux(r"Dans n'importe quel triangle $ABC$, on a $BC^2 = AB^2 + AC^2$.", False,
               [r"Le théorème de Pythagore ne s'applique qu'à un triangle **rectangle** en $A$.",
                r"Dans un triangle équilatéral de côté $2$, par exemple, $BC^2 = 4$ alors que $AB^2 + AC^2 = 8$."],
               r"Quelle condition le théorème de Pythagore demande-t-il ?")],
    specs_vf(0, True, {'s': 1}) + specs_vf(1, False) + specs_vf(2, True) + specs_vf(3, False),
    "Vrai ou faux : l'hypoténuse opposée à l'angle droit, les carrés et non les longueurs, l'hypoténuse plus long"
    " côté, le théorème seulement dans un triangle rectangle", 'course'))

ajouter('07-M3-methode-pythagore', modele(
    'Méthode : quel calcul pour une longueur avec Pythagore ?', N_LONG, '4-034',
    [choix(r"Le triangle $ABC$ est rectangle en $A$ ; on connaît $AB$ et $AC$. Pour calculer $BC$, on calcule…",
           r"$\sqrt{AB^2 + AC^2}$",
           [r"$AB + AC$", r"$\sqrt{AB^2 - AC^2}$", r"$AB^2 + AC^2$"],
           [r"$[BC]$ est l'hypoténuse : $BC^2 = AB^2 + AC^2$, donc $BC = \sqrt{AB^2 + AC^2}$.",
            r"On n'ajoute pas les longueurs, mais leurs carrés ; on ajoute pour l'hypoténuse, on ne soustrait"
            r" pas ; et $AB^2 + AC^2$ est $BC^2$ : il reste à prendre la racine."],
           r"$[BC]$ est-il l'hypoténuse ?"),
     choix(r"Le triangle $ABC$ est rectangle en $A$ ; on connaît $BC$ et $AB$. Pour calculer $AC$, on calcule…",
           r"$\sqrt{BC^2 - AB^2}$",
           [r"$\sqrt{BC^2 + AB^2}$", r"$BC - AB$", r"$\sqrt{AB^2 - BC^2}$"],
           [r"$BC^2 = AB^2 + AC^2$, donc $AC^2 = BC^2 - AB^2$ et $AC = \sqrt{BC^2 - AB^2}$.",
            r"$AC$ n'est pas l'hypoténuse : on soustrait, on n'ajoute pas ; on soustrait les carrés, pas les"
            r" longueurs ; et $AB^2 - BC^2$ est négatif, puisque $BC$ est le plus long côté."],
           r"Quel est le plus long côté ? Faut-il ajouter ou soustraire ?"),
     choix(r"Avant d'écrire l'égalité de Pythagore dans un triangle rectangle, on repère…",
           r"l'hypoténuse, le côté opposé à l'angle droit",
           [r"le plus petit côté", r"le côté dont on cherche la longueur", r"le côté horizontal de la figure"],
           [r"L'égalité met à part le carré de l'**hypoténuse** : on la repère d'abord, en face de l'angle droit.",
            r"Le côté cherché n'est pas toujours l'hypoténuse ; la position de la figure ne compte pas."],
           r"Quel côté est seul dans l'égalité de Pythagore ?")],
    specs_choix(0, 'Somme des carrés puis racine', ['longueurs ajoutées', 'différence', 'racine oubliée'])
    + specs_choix(1, 'Différence des carrés puis racine', ['somme', 'longueurs soustraites', 'ordre inversé'])
    + specs_choix(2, "L'hypoténuse", ['plus petit côté', 'côté cherché', 'côté horizontal']),
    "Choisir sans calculer : somme des carrés pour l'hypoténuse, différence pour un autre côté, repérer"
    " l'hypoténuse d'abord", 'method'))


# --- P1 : problèmes en situation (une case, arrondie au dixième, trois erreurs prévues) ---------------------

def r10(x):
    return round(10 * x) / 10


def arrondi_net(x):
    """Comme les conditions de 22d947f4 v3 : pas entier, dixième sans ambiguïté."""
    return abs(x - round(x)) > 0.01 and abs(10 * x - round(10 * x)) < 0.4


SIT = {
    0: dict(dom=dict(L=range(3, 9), d=range(1, 4)), cond=lambda t: t['d'] < t['L'] - 1,
            juste=lambda t: r10(math.sqrt(t['L'] ** 2 - t['d'] ** 2)),
            errs=[lambda t: t['L'] - t['d'], lambda t: r10(math.sqrt(t['L'] ** 2 + t['d'] ** 2)),
                  lambda t: t['L'] ** 2 - t['d'] ** 2],
            racine=lambda t: math.sqrt(t['L'] ** 2 - t['d'] ** 2)),
    1: dict(dom=dict(a=range(20, 61), b=range(10, 41)), cond=lambda t: t['b'] < t['a'],
            juste=lambda t: r10(math.sqrt(t['a'] ** 2 + t['b'] ** 2)),
            errs=[lambda t: t['a'] + t['b'], lambda t: r10(math.sqrt(t['a'] ** 2 - t['b'] ** 2)),
                  lambda t: t['a'] ** 2 + t['b'] ** 2],
            racine=lambda t: math.sqrt(t['a'] ** 2 + t['b'] ** 2)),
    2: dict(dom=dict(h=range(5, 16), d=range(2, 9)), cond=lambda t: t['d'] < t['h'],
            juste=lambda t: r10(math.sqrt(t['h'] ** 2 + t['d'] ** 2)),
            errs=[lambda t: t['h'] + t['d'], lambda t: r10(math.sqrt(t['h'] ** 2 - t['d'] ** 2)),
                  lambda t: t['h'] ** 2 + t['d'] ** 2],
            racine=lambda t: math.sqrt(t['h'] ** 2 + t['d'] ** 2)),
}

COND_NET = lambda x: [f'abs(({x}) - round({x})) > 0.01', f'abs(10*({x}) - round(10*({x}))) < 0.4']

P1_V = [
    tirage({'statement': r"Une échelle de ${{L}}~\unit{m}$ est appuyée contre un mur vertical. Son pied est posé sur"
                         r" le sol horizontal, à ${{d}}~\unit{m}$ du pied du mur. Le haut de l'échelle touche le mur à"
                         r" une hauteur $h$.\n\n$h \approx ?~\unit{m}$ (arrondie au dixième)",
            'blanks': [{'expectedAnswer': '{{eval:round(10*sqrt(L^2-d^2))/10;d}}', 'expectedErrors': [
                {'label': 'Longueurs soustraites', 'answer': '{{eval:L-d}}',
                 'message': "On ne soustrait pas les longueurs : ce sont leurs **carrés** qui se soustraient"
                            " (théorème de Pythagore), puis on prend la racine carrée."},
                {'label': 'Carrés ajoutés', 'answer': '{{eval:round(10*sqrt(L^2+d^2))/10;d}}',
                 'message': "L'échelle est l'hypoténuse, le plus long côté : la hauteur se trouve en"
                            " **soustrayant** les carrés, pas en les ajoutant."},
                {'label': 'Racine oubliée', 'answer': '{{eval:L^2-d^2}}',
                 'message': "Tu as calculé le **carré** de la hauteur : il reste à prendre sa racine carrée."}]}],
            'correction': {'steps': [
                r"Le mur, le sol et l'échelle forment un triangle rectangle (le mur est vertical, le sol horizontal) ;"
                r" son hypoténuse est l'échelle, de longueur ${{L}}~\unit{m}$.",
                r"D'après le théorème de Pythagore : $h^2 + {{d}}^2 = {{L}}^2$, donc"
                r" $h^2 = {{eval:L^2}} - {{eval:d^2}} = {{eval:L^2-d^2}}$.",
                r"$h = \sqrt{ {{eval:L^2-d^2}} } \approx \textcolor{{{color:primary}}}{ {{eval:round(10*sqrt(L^2-d^2))/10;d}} }~\unit{m}$."]},
            'hint': r"Dans le triangle rectangle formé par le mur, le sol et l'échelle, quel est le plus long côté ?"},
           [('L', '3..8'), ('d', '1..3')], ['d < L - 1'] + COND_NET('sqrt(L^2-d^2)')),
    tirage({'statement': r"Un terrain rectangulaire mesure ${{a}}~\unit{m}$ sur ${{b}}~\unit{m}$. Un chemin le traverse"
                         r" en ligne droite, d'un coin au coin opposé. Sa longueur est $\ell$.\n\n"
                         r"$\ell \approx ?~\unit{m}$ (arrondie au dixième)",
            'blanks': [{'expectedAnswer': '{{eval:round(10*sqrt(a^2+b^2))/10;d}}', 'expectedErrors': [
                {'label': 'Longueurs ajoutées', 'answer': '{{eval:a+b}}',
                 'message': "On n'ajoute pas les longueurs : ce sont leurs **carrés** qui s'ajoutent (théorème de"
                            " Pythagore), puis on prend la racine carrée."},
                {'label': 'Carrés soustraits', 'answer': '{{eval:round(10*sqrt(a^2-b^2))/10;d}}',
                 'message': "Le chemin est l'hypoténuse, le plus long côté : son carré est la **somme** des carrés"
                            " des deux côtés du terrain, pas leur différence."},
                {'label': 'Racine oubliée', 'answer': '{{eval:a^2+b^2}}',
                 'message': "Tu as calculé le **carré** de la longueur du chemin : il reste à prendre sa racine"
                            " carrée."}]}],
            'correction': {'steps': [
                r"Le chemin et deux côtés du terrain forment un triangle rectangle (les angles d'un rectangle sont"
                r" droits) ; son hypoténuse est le chemin.",
                r"D'après le théorème de Pythagore : $\ell^2 = {{a}}^2 + {{b}}^2 = {{eval:a^2}} + {{eval:b^2}}"
                r" = {{eval:a^2+b^2}}$.",
                r"$\ell = \sqrt{ {{eval:a^2+b^2}} } \approx \textcolor{{{color:primary}}}{ {{eval:round(10*sqrt(a^2+b^2))/10;d}} }~\unit{m}$."]},
            'hint': r"Le chemin et deux côtés du terrain forment un triangle : lequel de ses angles est droit ?"},
           [('a', '20..60'), ('b', '10..40')], ['b < a'] + COND_NET('sqrt(a^2+b^2)')),
    tirage({'statement': r"Un mât vertical de ${{h}}~\unit{m}$ est planté sur un sol horizontal. Un câble tendu relie"
                         r" le haut du mât à un piquet planté à ${{d}}~\unit{m}$ du pied du mât. Sa longueur est"
                         r" $c$.\n\n$c \approx ?~\unit{m}$ (arrondie au dixième)",
            'blanks': [{'expectedAnswer': '{{eval:round(10*sqrt(h^2+d^2))/10;d}}', 'expectedErrors': [
                {'label': 'Longueurs ajoutées', 'answer': '{{eval:h+d}}',
                 'message': "On n'ajoute pas les longueurs : ce sont leurs **carrés** qui s'ajoutent (théorème de"
                            " Pythagore), puis on prend la racine carrée."},
                {'label': 'Carrés soustraits', 'answer': '{{eval:round(10*sqrt(h^2-d^2))/10;d}}',
                 'message': "Le câble est l'hypoténuse, le plus long côté : son carré est la **somme** des carrés"
                            " des deux autres côtés, pas leur différence."},
                {'label': 'Racine oubliée', 'answer': '{{eval:h^2+d^2}}',
                 'message': "Tu as calculé le **carré** de la longueur du câble : il reste à prendre sa racine"
                            " carrée."}]}],
            'correction': {'steps': [
                r"Le mât, le sol et le câble forment un triangle rectangle au pied du mât ; son hypoténuse est le"
                r" câble.",
                r"D'après le théorème de Pythagore : $c^2 = {{h}}^2 + {{d}}^2 = {{eval:h^2}} + {{eval:d^2}}"
                r" = {{eval:h^2+d^2}}$.",
                r"$c = \sqrt{ {{eval:h^2+d^2}} } \approx \textcolor{{{color:primary}}}{ {{eval:round(10*sqrt(h^2+d^2))/10;d}} }~\unit{m}$."]},
            'hint': r"Où est l'angle droit du triangle formé par le mât, le sol et le câble ?"},
           [('h', '5..15'), ('d', '2..8')], ['d < h'] + COND_NET('sqrt(h^2+d^2)')),
]


def specs_num(vi, t, juste, errs_val, errs_msg, labels, n_cases=1, ci=0, autres=None):
    """Spec juste + une spec par erreur prévue (réponses des autres cases : justes)."""
    def ans(x):
        a = list(autres) if autres else [None] * n_cases
        a[ci] = x
        return a
    out = [spec('Juste : ' + tape(juste), vi, ans(tape(juste)), 'correct', t)]
    for v, m, l in zip(errs_val, errs_msg, labels):
        out.append(spec('Erreur prévue : ' + l.lower(), vi, ans(tape(v)), 'incorrect', t, m))
    return out


P1_SPECS = []
for vi, t in [(0, {'L': 5, 'd': 2}), (1, {'a': 40, 'b': 25}), (2, {'h': 8, 'd': 3})]:
    S = SIT[vi]
    blank = P1_V[vi]['blanks'][0]
    P1_SPECS += specs_num(vi, t, S['juste'](t), [f(t) for f in S['errs']],
                          [e['message'] for e in blank['expectedErrors']],
                          [e['label'] for e in blank['expectedErrors']])

ajouter('08-P1-probleme-pythagore', modele(
    'Problème : Pythagore en situation', N_LONG, '4-034', P1_V, P1_SPECS,
    "Problèmes en situation : échelle contre un mur, chemin en diagonale d'un terrain, câble d'un mât ; longueur"
    " arrondie au dixième", delay=60))

# =============================================================================================
# 3. Réciproque et contraposée (4-072)
# =============================================================================================

ajouter('09-C5-carte-reciproque', modele(
    'Cours : réciproque et contraposée de Pythagore (carte)', N_REC, '4-072',
    [carte_v(r"Comment prouver qu'un triangle est rectangle, ou qu'il ne l'est pas ?",
             [r"On repère le **plus long côté**, par exemple $[BC]$. On calcule **séparément** $BC^2$ et"
              r" $AB^2 + AC^2$, puis on compare.",
              r"**Réciproque** du théorème de Pythagore : si $BC^2 = AB^2 + AC^2$, alors le triangle $ABC$ est"
              r" rectangle en $A$, le sommet opposé au plus long côté.",
              r"**Contraposée** : si $BC^2 \neq AB^2 + AC^2$, alors le triangle $ABC$ n'est pas rectangle.",
              r"La contraposée d'une propriété vraie est toujours vraie ; sa réciproque, pas forcément (ici, elle"
              r" l'est)."],
             r"Quel côté met-on à part dans l'égalité ?")],
    [], "Carte de cours : plus long côté, calcul séparé, réciproque (égalité → rectangle), contraposée (inégalité →"
    " pas rectangle), réciproque et contraposée en logique", 'course', carte=True, delay=30))

TRIPLE = [('t', '0..3'), ('k', '1..3'),
          ('p', '{{if:t==0|3|}}{{if:t==1|5|}}{{if:t==2|8|}}{{if:t==3|6|}}'),
          ('q', '{{if:t==0|4|}}{{if:t==1|12|}}{{if:t==2|15|}}{{if:t==3|8|}}'),
          ('hy', '{{if:t==0|5|}}{{if:t==1|13|}}{{if:t==2|17|}}{{if:t==3|10|}}'),
          ('u', 'eval:k*p'), ('v', 'eval:k*q'), ('w', 'eval:k*hy')]

ajouter('10-C6-vrai-faux-reciproque', modele(
    'Cours : vrai ou faux sur la réciproque de Pythagore', N_REC, '4-072',
    [vrai_faux(r"Dans le triangle $ABC$, $[BC]$ est le plus long côté, et on a calculé $BC^2 = {{eval:w^2}}$ et"
               r" $AB^2 + AC^2 = {{eval:w^2}}$. Le triangle $ABC$ est rectangle en $A$.", True,
               [r"$BC^2 = AB^2 + AC^2$ : d'après la **réciproque** du théorème de Pythagore, le triangle est"
                r" rectangle.",
                r"L'angle droit est en $A$, le sommet opposé au plus long côté $[BC]$."],
               r"Les deux nombres calculés sont-ils égaux ?",
               TRIPLE),
     vrai_faux(r"Dans le triangle $ABC$, $[BC]$ est le plus long côté, et on a calculé $BC^2 = {{eval:w^2+1}}$ et"
               r" $AB^2 + AC^2 = {{eval:w^2}}$. Le triangle $ABC$ peut quand même être rectangle.", False,
               [r"$BC^2 \neq AB^2 + AC^2$ : d'après la **contraposée** du théorème de Pythagore, le triangle n'est"
                r" pas rectangle.",
                r"S'il était rectangle, ce serait en $A$, et on aurait $BC^2 = AB^2 + AC^2$."],
               r"S'il était rectangle, quelle égalité serait vraie ?",
               TRIPLE),
     vrai_faux(r"Dans un triangle rectangle, l'angle droit est en face du plus long côté.", True,
               [r"Le plus long côté d'un triangle rectangle est l'hypoténuse, opposée à l'angle droit.",
                r"Pour tester un triangle, on met donc à part le carré du plus long côté."],
               r"Comment s'appelle le plus long côté d'un triangle rectangle ?")],
    specs_vf(0, True, {'t': 0, 'k': 2, 'p': 3, 'q': 4, 'hy': 5, 'u': 6, 'v': 8, 'w': 10})
    + specs_vf(1, False, {'t': 0, 'k': 2, 'p': 3, 'q': 4, 'hy': 5, 'u': 6, 'v': 8, 'w': 10})
    + specs_vf(2, True),
    "Vrai ou faux : égalité → rectangle (réciproque), inégalité → pas rectangle (contraposée), angle droit opposé"
    " au plus long côté", 'course'))

ajouter('11-M4-methode-reciproque', modele(
    "Méthode : prouver qu'un triangle est rectangle ou non", N_REC, '4-072',
    [choix(r"Les côtés d'un triangle mesurent ${{u}}$, ${{v}}$ et ${{w}}$. Pour savoir s'il est rectangle, on compare…",
           r"le carré du plus long côté et la somme des carrés des deux autres",
           [r"le plus long côté et la somme des deux autres",
            r"les carrés de deux côtés pris au hasard",
            r"les trois carrés entre eux, deux à deux"],
           [r"Si le triangle est rectangle, son plus long côté est l'hypoténuse, et son carré égale la somme des"
            r" carrés des deux autres : on compare ${{w}}^2$ et ${{u}}^2 + {{v}}^2$.",
            r"On compare des carrés, pas des longueurs ; et le carré à mettre à part est celui du **plus long**"
            r" côté."],
           r"Quel côté serait l'hypoténuse si le triangle était rectangle ?",
           TRIPLE),
     choix(r"Le triangle $ABC$ est rectangle en $A$, et on veut calculer la longueur $BC$. On utilise…",
           r"le théorème de Pythagore",
           [r"la réciproque du théorème de Pythagore", r"la contraposée du théorème de Pythagore",
            r"un encadrement de racine carrée"],
           [r"On **sait** que le triangle est rectangle et on cherche une longueur : c'est le théorème de"
            r" Pythagore, $BC^2 = AB^2 + AC^2$.",
            r"La réciproque sert à prouver qu'un triangle est rectangle ; la contraposée, qu'il ne l'est pas."],
           r"Que sait-on déjà du triangle ? Que cherche-t-on ?"),
     choix(r"On veut prouver que le triangle $ABC$ n'est **pas** rectangle. On utilise…",
           r"la contraposée du théorème de Pythagore",
           [r"la réciproque du théorème de Pythagore", r"le théorème de Pythagore",
            r"une mesure de l'angle au rapporteur"],
           [r"Si le carré du plus long côté n'égale pas la somme des carrés des deux autres, la **contraposée** du"
            r" théorème de Pythagore dit que le triangle n'est pas rectangle.",
            r"La réciproque prouve qu'un triangle **est** rectangle ; le théorème suppose qu'il l'est déjà ; une"
            r" mesure ne prouve rien."],
           r"Lequel des trois énoncés a pour conclusion « n'est pas rectangle » ?")],
    specs_choix(0, 'Carré du plus long côté', ['longueurs', 'au hasard', 'deux à deux'],
                {'t': 0, 'k': 1, 'p': 3, 'q': 4, 'hy': 5, 'u': 3, 'v': 4, 'w': 5})
    + specs_choix(1, 'Théorème', ['réciproque', 'contraposée', 'encadrement'])
    + specs_choix(2, 'Contraposée', ['réciproque', 'théorème', 'rapporteur']),
    "Choisir sans calculer : quoi comparer pour tester un triangle, quel énoncé selon ce qu'on sait et ce qu'on"
    " cherche", 'method'))


# --- R1 : tester un triangle (deux cases numériques + choix) --------------------------------------------------

R1_CHOIX = ('\n\n```choix\nmelanger: non\n- Le triangle $ABC$ est rectangle en $A$.\n'
            '- Le triangle $ABC$ est rectangle en $B$.\n- Le triangle $ABC$ est rectangle en $C$.\n'
            "- Le triangle $ABC$ n'est pas rectangle.\n```")
R1_TEXTE = (r"Le carré du plus long côté vaut $?$.\n\nLa somme des carrés des deux autres côtés vaut $?$.\n\n"
            r"On en conclut :")


def r1_errs(L, x, y, Ls, xs, ys):
    """L = plus long côté, x et y les deux autres (gabarits) ; Ls, xs, ys = leur écriture dans les messages."""
    c1 = [{'label': 'Carré pris pour le double', 'answer': '{{eval:2*' + L + ';d}}',
           'message': "Le carré d'un nombre, c'est ce nombre multiplié par **lui-même**, pas par 2."},
          {'label': "Carré d'un autre côté", 'answer': '{{eval:' + x + '^2;d}}',
           'message': "Ce n'est pas le plus long côté : repère d'abord la plus grande des trois longueurs."},
          {'label': 'Carré oublié', 'answer': '{{eval:' + L + ';d}}',
           'message': "Tu as donné la longueur du plus long côté : il faut son **carré**."}]
    c2 = [{'label': 'Longueurs ajoutées', 'answer': '{{eval:' + x + '+' + y + ';d}}',
           'message': "On ajoute les **carrés** des deux autres côtés, pas leurs longueurs."},
          {'label': 'Doubles ajoutés', 'answer': '{{eval:2*' + x + '+2*' + y + ';d}}',
           'message': "Le carré d'un nombre, c'est ce nombre multiplié par **lui-même**, pas par 2."},
          {'label': 'Trois carrés ajoutés', 'answer': '{{eval:' + L + '^2+' + x + '^2+' + y + '^2;d}}',
           'message': "On n'ajoute que les carrés des **deux autres** côtés, sans celui du plus long côté."}]
    return c1, c2


def r1_variation(enonce, L, x, y, choix_juste, steps, hint, variables, conditions):
    c1, c2 = r1_errs(L, x, y, None, None, None)
    return tirage({'statement': enonce + '\n\n' + R1_TEXTE + R1_CHOIX,
                   'blanks': [{'expectedAnswer': '{{eval:' + L + '^2;d}}', 'expectedErrors': c1},
                              {'expectedAnswer': '{{eval:' + x + '^2+' + y + '^2;d}}', 'expectedErrors': c2},
                              {'expectedAnswer': choix_juste}],
                   'correction': {'steps': steps}, 'hint': hint}, variables, conditions)


R1_STEPS = [
    r"Le plus long côté est $[{{PL}}]$ : ${{PL}}^2 = {{LL}}^2 = \textcolor{{{color:primary}}}{ {{eval:LL^2;d}} }$.",
    r"Les deux autres : ${{PX}}^2 + {{PY}}^2 = {{XX}}^2 + {{YY}}^2 = \textcolor{{{color:primary}}}{ {{eval:XX^2+YY^2;d}} }$.",
    r"{{if:nr==0|Les deux nombres sont égaux : d'après la **réciproque** du théorème de Pythagore, le triangle est"
    r" rectangle en ${{SO}}$, le sommet opposé au plus long côté.|Les deux nombres sont différents : d'après la"
    r" **contraposée** du théorème de Pythagore, le triangle n'est pas rectangle.}}"]

# v0 : entiers, [BC] le plus long ; v1 : décimaux (moitiés), [BC] le plus long ; v2 : plus long côté [AB] ou [AC].
R1_BASE = [('t', '0..3'),
           ('p', '{{if:t==0|3|}}{{if:t==1|5|}}{{if:t==2|8|}}{{if:t==3|7|}}'),
           ('q', '{{if:t==0|4|}}{{if:t==1|12|}}{{if:t==2|15|}}{{if:t==3|24|}}'),
           ('hy', '{{if:t==0|5|}}{{if:t==1|13|}}{{if:t==2|17|}}{{if:t==3|25|}}'),
           ('nr', '0..1')]

R1_DOM = {
    0: dict(k=[1, 2, 3], f=1, plus=1),
    1: dict(k=[1, 3], f=0.5, plus=0.5),
    2: dict(k=[1, 2, 3], f=1, plus=1),
}
TRIPLES = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25)]


def r1_tirages(vi):
    D = R1_DOM[vi]
    out = []
    for p, q, hy in TRIPLES:
        for k in D['k']:
            for nr in (0, 1):
                for s in ((0, 1) if vi == 2 else (0,)):
                    u, v = k * p * D['f'], k * q * D['f']
                    w = k * hy * D['f'] + nr * D['plus']
                    out.append(dict(u=u, v=v, w=w, nr=nr, s=s))
    return out


R1_V = [
    r1_variation(r"Dans le triangle $ABC$ : $AB = {{u}}~\unit{cm}$, $AC = {{v}}~\unit{cm}$ et $BC = {{w}}~\unit{cm}$.",
                 'w', 'u', 'v', '{{eval:3*nr}}',
                 [s.replace('{{PL}}', 'BC').replace('{{LL}}', '{{w}}').replace('{{PX}}', 'AB').replace('{{PY}}', 'AC')
                  .replace('{{XX}}', '{{u}}').replace('{{YY}}', '{{v}}').replace('{{SO}}', 'A')
                  .replace('LL^2', 'w^2').replace('XX^2+YY^2', 'u^2+v^2') for s in R1_STEPS],
                 r"Quel est le plus long des trois côtés ?",
                 R1_BASE + [('k', '1..3'), ('u', 'eval:k*p'), ('v', 'eval:k*q'), ('w', 'eval:k*hy+nr')], []),
    r1_variation(r"Dans le triangle $ABC$ : $AB = {{eval:u;d}}~\unit{cm}$, $AC = {{eval:v;d}}~\unit{cm}$ et"
                 r" $BC = {{eval:w;d}}~\unit{cm}$.",
                 'w', 'u', 'v', '{{eval:3*nr}}',
                 [s.replace('{{PL}}', 'BC').replace('{{LL}}', '{{eval:w;d}}').replace('{{PX}}', 'AB').replace('{{PY}}', 'AC')
                  .replace('{{XX}}', '{{eval:u;d}}').replace('{{YY}}', '{{eval:v;d}}').replace('{{SO}}', 'A')
                  .replace('LL^2', 'w^2').replace('XX^2+YY^2', 'u^2+v^2') for s in R1_STEPS],
                 r"Quel est le plus long des trois côtés ? Pose le calcul de chaque carré.",
                 R1_BASE + [('k', '1|3'), ('u', 'eval:k*p/2'), ('v', 'eval:k*q/2'), ('w', 'eval:k*hy/2+nr/2')], []),
    r1_variation(r"Dans le triangle $ABC$ : $AB = {{if:s==0|{{w}}|{{u}}}}~\unit{cm}$,"
                 r" $AC = {{if:s==0|{{u}}|{{w}}}}~\unit{cm}$ et $BC = {{v}}~\unit{cm}$.",
                 'w', 'u', 'v', '{{eval:3*nr+(1-nr)*(2-s)}}',
                 [s.replace('{{PL}}', '{{if:s==0|AB|AC}}').replace('{{LL}}', '{{w}}')
                  .replace('{{PX}}', '{{if:s==0|AC|AB}}').replace('{{PY}}', 'BC')
                  .replace('{{XX}}', '{{u}}').replace('{{YY}}', '{{v}}').replace('{{SO}}', '{{if:s==0|C|B}}')
                  .replace('LL^2', 'w^2').replace('XX^2+YY^2', 'u^2+v^2') for s in R1_STEPS],
                 r"Le plus long côté n'est pas forcément $[BC]$ : lequel est-ce ?",
                 R1_BASE + [('s', '0..1'), ('k', '1..3'), ('u', 'eval:k*p'), ('v', 'eval:k*q'), ('w', 'eval:k*hy+nr')],
                 []),
]


def r1_valeurs(t):
    u, v, w = t['u'], t['v'], t['w']
    j1, j2 = w * w, u * u + v * v
    e1 = [2 * w, u * u, w]
    e2 = [u + v, 2 * u + 2 * v, w * w + u * u + v * v]
    return j1, j2, e1, e2


R1_SPECS = []
for vi, t, var in [(0, dict(u=6, v=8, w=10, nr=0, s=0), {'t': 0, 'k': 2, 'p': 3, 'q': 4, 'hy': 5, 'nr': 0, 'u': 6, 'v': 8, 'w': 10}),
                   (1, dict(u=2.5, v=6, w=7, nr=1, s=0), {'t': 1, 'k': 1, 'p': 5, 'q': 12, 'hy': 13, 'nr': 1, 'u': 2.5, 'v': 6, 'w': 7}),
                   (2, dict(u=5, v=12, w=13, nr=0, s=1), {'t': 1, 'k': 1, 'p': 5, 'q': 12, 'hy': 13, 'nr': 0, 's': 1, 'u': 5, 'v': 12, 'w': 13})]:
    j1, j2, e1, e2 = r1_valeurs(t)
    juste_choix = str(3 * t['nr'] + (1 - t['nr']) * (2 - t['s'])) if vi == 2 else str(3 * t['nr'])
    faux_choix = '3' if juste_choix != '3' else '0'
    bl = R1_V[vi]['blanks']
    R1_SPECS.append(spec('Juste', vi, [tape(j1), tape(j2), juste_choix], 'correct', var))
    R1_SPECS.append(spec('Conclusion fausse', vi, [tape(j1), tape(j2), faux_choix], 'incorrect', var))
    R1_SPECS += specs_num(vi, var, j1, e1, [e['message'] for e in bl[0]['expectedErrors']],
                          [e['label'] for e in bl[0]['expectedErrors']], ci=0,
                          autres=[None, tape(j2), juste_choix])[1:]
    R1_SPECS += specs_num(vi, var, j2, e2, [e['message'] for e in bl[1]['expectedErrors']],
                          [e['label'] for e in bl[1]['expectedErrors']], ci=1,
                          autres=[tape(j1), None, juste_choix])[1:]

ajouter('12-R1-tester-un-triangle', modele(
    'Tester si un triangle est rectangle', N_REC, '4-072', R1_V, R1_SPECS,
    "Trois longueurs données (entières, décimales, plus long côté ailleurs qu'en [BC]) : carré du plus long côté,"
    " somme des deux autres carrés, puis conclure (réciproque ou contraposée)", delay=60))

# =============================================================================================
# 4. Algorithmes (4-066)
# =============================================================================================

PROG_A1 = r"""Voici un programme ($c$ est le plus long des trois côtés) :

```
demander a, b et c
si {{COND}} alors
    dire « rectangle »
sinon
    dire « pas rectangle »
fin si
```"""

ajouter('13-A1-programme-triangle', modele(
    'Programme qui teste un triangle rectangle', N_COND, '4-066',
    [tirage({'statement': PROG_A1.replace('{{COND}}', 'a × a + b × b = c × c')
             + "\n\nOn saisit $a = {{u}}$, $b = {{v}}$ et $c = {{w}}$. Le lutin dit…"
             + '\n\n```choix\nmelanger: non\n- « rectangle »\n- « pas rectangle »\n- rien\n```',
             'blanks': [{'expectedAnswer': '{{nr}}'}],
             'correction': {'steps': [
                 r"On calcule $a \times a + b \times b = {{eval:u^2}} + {{eval:v^2}} = {{eval:u^2+v^2}}$ et"
                 r" $c \times c = {{eval:w^2}}$.",
                 r"{{if:nr==0|Les deux nombres sont égaux : la condition est vraie, le lutin dit **« rectangle »**.|"
                 r"Les deux nombres sont différents : la condition est fausse, le lutin dit **« pas rectangle »**.}}",
                 r"Le programme applique la réciproque et la contraposée du théorème de Pythagore."]},
             'hint': r"Calcule $a \times a + b \times b$, puis $c \times c$ : sont-ils égaux ?"},
            TRIPLE[:5] + [('nr', '0..1'), ('u', 'eval:k*p'), ('v', 'eval:k*q'), ('w', 'eval:k*hy+nr')], []),
     choix(PROG_A1.replace('{{COND}}', '???') + "\n\nQuelle condition faut-il écrire à la place de `???` ?",
           '`a × a + b × b = c × c`',
           ['`a + b = c`', '`a × a + b × b = c`', '`c × c + a × a = b × b`'],
           [r"Le triangle est rectangle si le carré du plus long côté $c$ égale la somme des carrés des deux autres :"
            r" **`a × a + b × b = c × c`**.",
            r"`a + b = c` compare des longueurs, pas des carrés ; `a × a + b × b = c` oublie le carré de $c$ ;"
            r" `c × c + a × a = b × b` met à part $b$, qui n'est pas le plus long côté."],
           r"Quel côté met-on à part dans la réciproque du théorème de Pythagore ?")],
    [spec('Triangle rectangle : « rectangle »', 0, '0', 'correct',
          {'t': 0, 'k': 1, 'p': 3, 'q': 4, 'hy': 5, 'nr': 0, 'u': 3, 'v': 4, 'w': 5}),
     spec('Erreur : « pas rectangle »', 0, '1', 'incorrect',
          {'t': 0, 'k': 1, 'p': 3, 'q': 4, 'hy': 5, 'nr': 0, 'u': 3, 'v': 4, 'w': 5}),
     spec('Triangle non rectangle : « pas rectangle »', 0, '1', 'correct',
          {'t': 0, 'k': 1, 'p': 3, 'q': 4, 'hy': 5, 'nr': 1, 'u': 3, 'v': 4, 'w': 6}),
     spec('Erreur : rien', 0, '2', 'incorrect',
          {'t': 0, 'k': 1, 'p': 3, 'q': 4, 'hy': 5, 'nr': 1, 'u': 3, 'v': 4, 'w': 6})]
    + specs_choix(1, 'Carrés', ['longueurs', 'carré de c oublié', 'mauvais côté à part']),
    "Programme avec « si … sinon » qui applique la réciproque de Pythagore : ce qu'il dit pour trois longueurs, la"
    " condition à écrire", 'algorithm'))


# =============================================================================================
# Vérification des erreurs prévues sur tous les tirages
# =============================================================================================

def tirages(dom, cond):
    out = [{}]
    for k, vals in dom.items():
        out = [{**t, k: v} for t in out for v in vals]
    return [t for t in out if cond(t)]


def verifier():
    soucis = 0
    for vi, S in SIT.items():
        ts = [t for t in tirages(S['dom'], S['cond']) if arrondi_net(S['racine'](t))]
        for t in ts:
            j = S['juste'](t)
            vals = [f(t) for f in S['errs']]
            if j in vals or len(set(vals)) < len(vals):
                soucis += 1
                print('SOUCI P1', vi, t, j, vals)
        print(f'  P1 v{vi} : {len(ts)} tirages')
    for vi in R1_DOM:
        ts = r1_tirages(vi)
        for t in ts:
            j1, j2, e1, e2 = r1_valeurs(t)
            for j, e in ((j1, e1), (j2, e2)):
                if any(abs(x - j) < 1e-9 for x in e) or len({round(x, 6) for x in e}) < len(e):
                    soucis += 1
                    print('SOUCI R1', vi, t, j, e)
            if max(j1, j2) >= 10000:
                soucis += 1
                print('SOUCI R1 (≥ 10 000)', vi, t)
        print(f'  R1 v{vi} : {len(ts)} tirages')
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
    for nom, m in MODELES:
        ecrire(sys.argv[1], nom, m)
    print(len(MODELES), 'modèles écrits dans', sys.argv[1])
