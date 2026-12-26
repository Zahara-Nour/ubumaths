"""Écrit les 13 modèles neufs du chantier series-3e-racine-carree (3e, « Résoudre x² = a : racine
carrée et fonction carré ») dans scripts/questions/3-series-racine-carree/.

Phase 0 validée par David le 2026-12-15 : docs/wip/series-3e-racine-carree-progress.md, section
« Lot des modèles : phase 0 », groupes A à H.

Formes (comme les lots series-3e-thales et series-3e-trigonometrie) :
- Cours : marqueur « question de cours » (`options.courseQuestion`) ; vrai/faux en `melanger: non`
  (Vrai = 0, Faux = 1). Les cartes à retourner sont des modèles à part (`courseCard`).
- Méthodes : choix simple de la démarche (bonne proposition écrite en premier, index 0), jamais de
  calcul, ou étapes à ranger (```ranger, `signe: aucun`, ordre affiché relevé par
  scripts/questions/ranger-attendus.ts).
- Problèmes et Algorithmes : cases, trois erreurs prévues par case, vérifiées sur tous les tirages par
  ce script (aucune ne vaut la bonne réponse, deux erreurs d'une case jamais égales).
Énoncés (enonces-redaction.md) : phrase à trou pour les cases ; aucune consigne commune. Un coup de
pouce par variation, qui ne donne jamais la réponse.

Rangement : chaque modèle sur le nœud de son point (les cinq points sont sur leur nœud).

Pièges : pas de variable `e` (Euler) ; messages d'erreurs prévues recopiés sous la forme que donne
`question:specs` ; arrondis comme Math.round (pas l'arrondi au pair de Python).

Usage : python3 docs/wip/questions/series-3e-racine-carree.py scripts/questions/3-series-racine-carree
"""
import json
import math
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'


# ---------------------------------------------------------------------------------------------
# Briques (comme series-3e-trigonometrie.py)
# ---------------------------------------------------------------------------------------------


def spec(desc, vi, answers, status, variables=None, message=None, violations=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = message
    if violations:
        expected['constraintViolations'] = violations
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def modele(title, noeud, point, level, variations, specs, description, cours=False,
           carte=False, delay=30):
    options = {}
    if cours:
        options['courseQuestion'] = True
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['3'], 'level': level, 'delay': delay,
         'status': 'draft'}
    if options:
        m['options'] = options
    m.update({'shared': {}, 'variations': variations, 'testSpecs': specs})
    return m


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def choix(enonce, bonne, autres, steps, hint, variables=None, conditions=None):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': variables or [],
            'conditions': conditions or [], 'blanks': [{'expectedAnswer': '0'}],
            'correction': {'steps': steps}, 'hint': hint}


def vrai_faux(affirmation, vrai, steps, hint, variables=None):
    return {'statement': affirmation + VRAI_FAUX, 'variables': variables or [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
            'hint': hint}


def ranger(enonce, etapes, steps, hint):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + x + '\n' for x in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def variation(enonce, blanks, steps, hint, variables=None, conditions=None):
    return {'statement': enonce, 'variables': variables or [], 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, x in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + x, vi, str(k), 'incorrect', variables))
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


def js_round(x):
    """Math.round de JavaScript (demi vers +∞), pas l'arrondi au pair de Python."""
    return math.floor(x + 0.5)


def arrondi(x, n):
    return js_round(x * 10 ** n) / 10 ** n


def ecrit(x):
    """Nombre écrit comme l'élève le tape dans une spec : virgule `{,}`, sans zéro inutile."""
    t = ('%.6f' % x).rstrip('0').rstrip('.')
    if t == '-0':
        t = '0'
    return t.replace('.', '{,}')


def verifier(nom, tirages, juste, erreurs):
    """Chaque erreur ≠ bonne réponse, et deux erreurs jamais égales, sur TOUS les tirages retenus."""
    for t in tirages:
        j = juste(t)
        vus = []
        for label, f in erreurs:
            v = f(t)
            if v == j:
                sys.exit(f'⛔ {nom} : « {label} » vaut la bonne réponse sur {t}')
            if v in vus:
                sys.exit(f'⛔ {nom} : « {label} » vaut une autre erreur sur {t}')
            vus.append(v)
    if not tirages:
        sys.exit(f'⛔ {nom} : aucun tirage')
    return len(tirages)


def carre_parfait(n):
    return math.isqrt(n) ** 2 == n


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# Ordre affiché des étapes à ranger, relevé par ranger-attendus.ts (None = pas encore relevé)
ORDRES = {
    'M2': ['3', '0', '1', '2'],
}

N_X2A = 'Algèbre > Équations : produit et quotient > x² = a'
N_TECH = 'Nombres et calculs > Racines carrées : calculs > techniques de calcul'
N_COURBE = 'Fonctions > Fonction carré > définition et courbe'
N_GRAPH = 'Fonctions > Fonction carré > x² = k, x² < k'
N_BOUCLE = 'Algorithmique > Boucles > boucle non bornée'
PRIM = r'\textcolor{{{color:primary.0}}}'


def courbe(lignes, description, y='-2 ; 10', points=None):
    return ('\n\n```courbe\nx: -4 ; 4\ny: ' + y + '\ngrille: 1 ; 1\nf(x) = x^2   bleu   nom=C_f\n'
            + ''.join(l + '\n' for l in lignes)
            + ('points: ' + points + '\n' if points else '')
            + 'taille: moyenne\ndescription: ' + description + '\n```')


# =============================================================================================
# A. Résoudre x² = a · Cours, 3-008
# =============================================================================================

ajouter('C1-cours-carte-equation-x2-egal-a', modele(
    'Carte : l\'équation x² = a', N_X2A, '3-008', 1,
    [carte_v(r'Combien de solutions l\'équation $x^2=a$ a-t-elle, selon le nombre $a$ ? Lesquelles ?',
             [r'Si $a\geqslant0$, $\sqrt{a}$ est le nombre **positif** dont le carré vaut $a$ :'
              r' $\sqrt{49}=7$.',
              r'Si $a>0$ : $' + PRIM + r'{\text{deux solutions}}$, $\sqrt{a}$ et $-\sqrt{a}$.'
              r' $x^2=49\iff x=7$ ou $x=-7$ ; $x^2=5\iff x=\sqrt{5}$ ou $x=-\sqrt{5}$.',
              r'Si $a=0$ : $' + PRIM + r'{\text{une seule solution}}$, $0$.',
              r'Si $a<0$ : $' + PRIM + r'{\text{aucune solution}}$, car un carré est toujours'
              r' positif ou nul : $x^2=-4$ n\'a pas de solution.',
              r'Pour une équation comme $3x^2-12=0$, on isole d\'abord $x^2$ : $x^2=4$.'],
             'Pense à $3^2$ et à $(-3)^2$ : que valent-ils ?')],
    [], 'Carte de cours : √a, puis x² = a a deux solutions (a > 0), une (a = 0), aucune (a < 0) ;'
    ' isoler x² d\'abord', cours=True, carte=True))

H_C2 = 'Un nombre et son opposé ont le même carré, et un carré n\'est jamais négatif.'
ajouter('C2-cours-vrai-faux-equation-x2-egal-a', modele(
    'Cours : vrai ou faux sur l\'équation x² = a', N_X2A, '3-008', 1,
    [vrai_faux(r'L\'équation $x^2=9$ a pour seule solution $3$.', False,
               [r'$3^2=9$, mais aussi $(-3)^2=9$ : l\'équation a **deux** solutions, $3$ et $-3$.',
                r'On n\'oublie jamais la solution négative.'], H_C2),
     vrai_faux(r'L\'équation $x^2=-4$ n\'a pas de solution.', True,
               [r'Un carré est toujours positif ou nul : il ne peut pas valoir $-4$.',
                r'L\'équation n\'a **aucune** solution.'], H_C2),
     vrai_faux(r'L\'équation $x^2=0$ a deux solutions.', False,
               [r'Seul $0$ a pour carré $0$ : l\'équation a **une seule** solution, $0$.',
                r'$0$ et $-0$ sont le même nombre.'], H_C2),
     vrai_faux(r'Les solutions de l\'équation $x^2=7$ sont $\sqrt{7}$ et $-\sqrt{7}$.', True,
               [r'$7>0$ : l\'équation a deux solutions, $\sqrt{7}$ et $-\sqrt{7}$.',
                r'$\left(\sqrt{7}\right)^2=7$ et $\left(-\sqrt{7}\right)^2=7$.'], H_C2)],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, False) + specs_vf(3, True),
    'Vrai ou faux : solution négative oubliée, a < 0 sans solution, a = 0 une seule solution, √7 et'
    ' −√7', cours=True, delay=30))

DEUX, UNE, AUCUNE = 'deux solutions', 'une seule solution', 'aucune solution'
H_C3 = 'Isole $x^2$ si besoin, puis regarde le signe du nombre de l\'autre côté.'
ajouter('C3-cours-combien-de-solutions-x2-egal-a', modele(
    'Cours : combien de solutions pour x² = a ?', N_X2A, '3-008', 1,
    [choix(r'L\'équation $x^2={{a}}$ a :', DEUX, [UNE, AUCUNE],
           [r'${{a}}>0$ : l\'équation a $' + PRIM + r'{\text{deux solutions}}$, $\sqrt{ {{a}} }$ et'
            r' $-\sqrt{ {{a}} }$.',
            r'Un nombre et son opposé ont le même carré.'], H_C3, [var('a', '2..50')]),
     choix(r'L\'équation $x^2+{{c}}={{c}}$ a :', UNE, [DEUX, AUCUNE],
           [r'On isole $x^2$ : $x^2=0$.',
            r'Seul $0$ a pour carré $0$ : l\'équation a $' + PRIM + r'{\text{une seule solution}}$,'
            r' $0$.'], H_C3, [var('c', '2..20')]),
     choix(r'L\'équation $x^2+{{c}}=0$ a :', AUCUNE, [DEUX, UNE],
           [r'On isole $x^2$ : $x^2=-{{c}}$.',
            r'Un carré n\'est jamais négatif : l\'équation a $' + PRIM
            + r'{\text{aucune solution}}$.'], H_C3, [var('c', '1..20')])],
    specs_choix(0, 'x² = 10 : deux', ['une', 'aucune'], {'a': 10})
    + specs_choix(1, 'x² + 5 = 5 : une', ['deux', 'aucune'], {'c': 5})
    + specs_choix(2, 'x² + 3 = 0 : aucune', ['deux', 'une'], {'c': 3}),
    'Nombre de solutions de x² = a sans calcul : a > 0, x² + c = c, x² + c = 0', cours=True,
    delay=30))


# =============================================================================================
# B. Résoudre x² = a · Méthodes, 3-008
# =============================================================================================

H_M1 = 'Avant de prendre une racine carrée, il faut que $x^2$ soit seul d\'un côté.'
ajouter('M1-methode-par-quoi-commencer-x2', modele(
    'Méthode : par quoi commencer pour résoudre une équation avec x² ?', N_X2A, '3-008', 2,
    [choix(r'Pour résoudre l\'équation ${{k}}x^2={{eval:k*n*n}}$, on commence par :',
           r'diviser les deux membres par ${{k}}$',
           [r'prendre la racine carrée de ${{eval:k*n*n}}$',
            r'diviser les deux membres par $2$',
            r'soustraire ${{k}}$ aux deux membres'],
           [r'${{k}}x^2$ est le produit de ${{k}}$ par $x^2$ : on $' + PRIM
            + r'{\text{divise par } {{k}} }$ pour isoler $x^2$, d\'où $x^2={{eval:n*n}}$.',
            r'Diviser par $2$ « défait » un carré par erreur : le carré n\'est pas un double.'
            r' Prendre la racine tout de suite oublie le facteur ${{k}}$.'],
           H_M1, [var('k', '2..5'), var('n', '1..6')]),
     choix(r'Pour résoudre l\'équation $x^2-{{b}}={{c}}$, on commence par :',
           r'ajouter ${{b}}$ aux deux membres',
           [r'prendre la racine carrée de ${{c}}$',
            r'soustraire ${{b}}$ aux deux membres',
            r'diviser les deux membres par $2$'],
           [r'On $' + PRIM + r'{\text{ajoute } {{b}} }$ pour isoler $x^2$ :'
            r' $x^2={{eval:b+c}}$.',
            r'Soustraire ${{b}}$ donnerait $x^2-{{eval:2*b}}$ : $x^2$ ne serait toujours pas seul.'],
           H_M1, [var('b', '2..20'), var('c', '2..30')]),
     choix(r'Pour résoudre l\'équation $x^2+{{c}}=0$, on :',
           r'isole $x^2$ : $x^2=-{{c}}$, donc l\'équation n\'a aucune solution',
           [r'prend la racine carrée : $x=\sqrt{ {{c}} }$ ou $x=-\sqrt{ {{c}} }$',
            r'isole $x^2$ : $x^2=-{{c}}$, donc $x=\sqrt{-{{c}} }$ ou $x=-\sqrt{-{{c}} }$',
            r'divise par $2$ : $x=-\dfrac{ {{c}} }{2}$'],
           [r'On isole $x^2$ : $x^2=-{{c}}$.',
            r'Un carré n\'est jamais négatif : $' + PRIM + r'{\text{aucune solution}}$, et'
            r' $\sqrt{-{{c}} }$ n\'existe pas.'],
           H_M1, [var('c', '1..20')])],
    specs_choix(0, 'diviser par k', ['racine', 'diviser par 2', 'soustraire k'],
                {'k': 3, 'n': 2})
    + specs_choix(1, 'ajouter b', ['racine de c', 'soustraire b', 'diviser par 2'],
                  {'b': 5, 'c': 11})
    + specs_choix(2, 'aucune solution', ['±√c', '±√(−c)', '−c/2'], {'c': 4}),
    'Se ramener à x² = a : diviser par k, ajouter b, isoler x² puis conclure (pièges : racine tout'
    ' de suite, diviser par 2)', cours=True, delay=45))

ETAPES_M2 = [r'$2x^2=18$ (on ajoute $18$ aux deux membres).',
             r'$x^2=9$ (on divise les deux membres par $2$).',
             r'$9>0$ : l\'équation a deux solutions.',
             r'$x=3$ ou $x=-3$.']
ajouter('M2-methode-ranger-resoudre-equation-x2', modele(
    'Méthode : les étapes pour résoudre une équation avec x²', N_X2A, '3-008', 2,
    [ranger(r'On veut résoudre l\'équation $2x^2-18=0$. Remets les étapes dans l\'ordre.', ETAPES_M2,
            [r'On isole $x^2$ (d\'abord le terme $2x^2$, puis $x^2$), puis on regarde le signe :'
             r' $x^2=9$ et $9>0$.',
             r'Les solutions sont $' + PRIM + r'{3}$ et $' + PRIM + r'{-3}$.'],
            'On ne peut prendre la racine carrée que lorsque $x^2$ est seul.')],
    specs_ranger(0, ORDRES['M2']) if ORDRES['M2'] else [],
    'Étapes à ranger : isoler 2x², puis x², signe, solutions', cours=True, delay=60))


# =============================================================================================
# C. Racine carrée en situation · Méthodes, 3-009
# =============================================================================================

H_M3 = 'Écris la formule qui relie la grandeur connue à la longueur cherchée, puis « remonte-la ».'
ajouter('M3-methode-quel-calcul-donne-la-longueur', modele(
    'Méthode : quel calcul donne la longueur ?', N_TECH, '3-009', 2,
    [choix(r'Un carré a une aire de ${{a}}~\unit{cm^2}$. Pour trouver la longueur de son côté,'
           r' on calcule :',
           r'$\sqrt{ {{a}} }$', [r'${{a}}\div4$', r'${{a}}\div2$', r'${{a}}^2$'],
           [r'L\'aire d\'un carré de côté $c$ est $c^2$ : $c^2={{a}}$, et $c$ est positif, donc $'
            + PRIM + r'{c=\sqrt{ {{a}} } }$.',
            r'Diviser par $4$ donne le côté à partir du **périmètre**, pas de l\'aire.'],
           H_M3, [var('a', '10..99')], ['floor(sqrt(a))^2 != a']),
     choix(r'Un disque a une aire de ${{a}}~\unit{cm^2}$. Pour trouver son rayon, on calcule :',
           r'$\sqrt{ {{a}}\div\pi}$',
           [r'$\sqrt{ {{a}} }\div\pi$', r'${{a}}\div\pi$', r'${{a}}\div(2\pi)$'],
           [r'L\'aire d\'un disque de rayon $r$ est $\pi r^2$ : $r^2=\dfrac{ {{a}} }{\pi}$, donc $'
            + PRIM + r'{r=\sqrt{ {{a}}\div\pi} }$.',
            r'On divise d\'abord par $\pi$ pour isoler $r^2$, puis on prend la racine carrée ;'
            r' $2\pi r$ est le périmètre, pas l\'aire.'],
           H_M3, [var('a', '20..300')]),
     choix(r'Une échelle de ${{l}}$ m est posée contre un mur vertical ; son pied est à ${{d}}$ m'
           r' du mur. Pour trouver la hauteur atteinte, on calcule :',
           r'$\sqrt{ {{l}}^2-{{d}}^2}$',
           [r'${{l}}-{{d}}$', r'$\sqrt{ {{l}}^2+{{d}}^2}$', r'${{l}}^2-{{d}}^2$'],
           [r'Le mur, le sol et l\'échelle forment un triangle rectangle d\'hypoténuse l\'échelle :'
            r' $h^2+{{d}}^2={{l}}^2$ (Pythagore).',
            r'$h^2={{l}}^2-{{d}}^2$, et $h$ est positif : $' + PRIM
            + r'{h=\sqrt{ {{l}}^2-{{d}}^2} }$ ; sans la racine, on a $h^2$.'],
           H_M3, [var('l', '4..8'), var('d', '1..3')])],
    specs_choix(0, '√A', ['A ÷ 4', 'A ÷ 2', 'A²'], {'a': 50})
    + specs_choix(1, '√(A ÷ π)', ['√A ÷ π', 'A ÷ π', 'A ÷ 2π'], {'a': 100})
    + specs_choix(2, '√(L² − d²)', ['L − d', '√(L² + d²)', 'L² − d²'], {'l': 5, 'd': 2}),
    'Choisir le calcul d\'une longueur : côté d\'un carré (√A), rayon d\'un disque (√(A ÷ π)),'
    ' hauteur d\'une échelle (√(L² − d²))', cours=True, delay=45))


# =============================================================================================
# D. Racine carrée en situation · Problèmes, 3-009
# =============================================================================================

M_P1_T2 = 'Tu as trouvé $t^2$ : il reste à prendre sa racine carrée.'
M_P1_DIV = ('On isole d\'abord $t^2$ en divisant par $5$, puis on prend la racine carrée du'
            ' résultat : la racine se prend après la division.')
M_P1_SANS5 = 'Tu as oublié le $5$ de la formule : on isole d\'abord $t^2$ en divisant par $5$.'
M_P1_COTE = 'Tu as trouvé la longueur du côté : le périmètre en vaut quatre.'
M_P1_QUART = ('Diviser l\'aire par $4$ ne donne pas le côté : le côté est la racine carrée de'
              ' l\'aire.')
M_P1_AIRE = ('Le périmètre se calcule avec le côté, pas avec l\'aire : prends d\'abord la racine'
             ' carrée de l\'aire.')


def dix(x):
    return '{{eval:round(10*(' + x + '))/10;d}}'


ajouter('P1-probleme-chute-et-perimetre-carre', modele(
    'Problème : la chute d\'un objet et le périmètre d\'un carré', N_TECH, '3-009', 3,
    [variation(r'On lâche une pierre du haut d\'une falaise de ${{eval:5*m}}$ m. Pendant la chute,'
               r' la distance parcourue (en mètres) au bout de $t$ secondes est $d=5t^2$.'
               '\n\nArrondie au dixième, la durée de la chute est $t\\approx ?~\\unit{s}$.',
               [{'expectedAnswer': dix('sqrt(m)'),
                 'precision': {'type': 'decimal', 'digits': 1},
                 'expectedErrors': [
                     erreur('{{m}}', M_P1_T2, 'Racine oubliée'),
                     erreur(dix('sqrt(5*m)/5'), M_P1_DIV, 'Racine avant la division'),
                     erreur(dix('sqrt(5*m)'), M_P1_SANS5, 'Facteur 5 oublié')]}],
               [r'La pierre touche le sol quand $d={{eval:5*m}}$ : $5t^2={{eval:5*m}}$, donc'
                r' $t^2={{m}}$.',
                r'$t^2={{m}}$ a deux solutions, $\sqrt{ {{m}} }$ et $-\sqrt{ {{m}} }$ ; une durée'
                r' est positive : on écarte $-\sqrt{ {{m}} }$.',
                r'$t=\sqrt{ {{m}} }\approx' + PRIM + r'{' + dix('sqrt(m)') + r'~\unit{s}}$.'],
               'Écris l\'équation qui dit que la pierre a parcouru toute la hauteur, puis isole $t^2$.',
               [var('m', '2..40')], ['floor(sqrt(m))^2 != m', 'm != 5']),
     variation(r'Un carré a une aire de ${{eval:c*c}}~\unit{cm^2}$.'
               '\n\nSon périmètre est $?~\\unit{cm}$.',
               [{'expectedAnswer': '{{eval:4*c}}',
                 'expectedErrors': [
                     erreur('{{c}}', M_P1_COTE, 'Côté au lieu du périmètre'),
                     erreur('{{eval:c*c/4;d}}', M_P1_QUART, 'Aire divisée par 4'),
                     erreur('{{eval:4*c*c}}', M_P1_AIRE, 'Aire multipliée par 4')]}],
               [r'Le côté $c$ vérifie $c^2={{eval:c*c}}$, et $c$ est positif : $c=\sqrt{ {{eval:c*c}} }'
                r'={{c}}$ cm.',
                r'Le périmètre vaut $4\times{{c}}=' + PRIM + r'{ {{eval:4*c}}~\unit{cm} }$.'],
               'Trouve d\'abord la longueur du côté.',
               [var('c', '3..15')], ['c != 4'])],
    [],  # specs ajoutées plus bas, calculées
    'Durée de chute d = 5t² (solution négative écartée), périmètre d\'un carré d\'aire donnée',
    delay=120))


# =============================================================================================
# E. La fonction carré · Cours, 3-046
# =============================================================================================

ajouter('C4-cours-carte-fonction-carre', modele(
    'Carte : la fonction carré', N_COURBE, '3-046', 1,
    [carte_v(r'Qu\'est-ce que la fonction carré ? À quoi ressemble sa courbe ?',
             [r'La **fonction carré** associe à un nombre $x$ son carré : $' + PRIM
              + r'{f(x)=x^2}$.',
              r'Valeurs : $(-3)^2=9$, $(-2)^2=4$, $(-1)^2=1$, $0^2=0$, $1^2=1$, $2^2=4$, $3^2=9$.',
              r'Sa courbe est une $' + PRIM + r'{\text{parabole}}$, symétrique par rapport à l\'axe'
              r' des ordonnées, de sommet l\'origine.' + courbe(
                  [], 'Parabole tournée vers le haut, sommet à l\'origine, symétrique par rapport à'
                  ' l\'axe des ordonnées ; passe par (−2 ; 4), (−1 ; 1), (1 ; 1) et (2 ; 4).',
                  points='A(-2 ; 4), B(-1 ; 1), C(1 ; 1), D(2 ; 4)'),
              r'Deux nombres opposés ont la **même image** : $(-2)^2=2^2=4$.',
              r'Une image est toujours **positive ou nulle** : la courbe ne descend jamais sous'
              r' l\'axe des abscisses.'],
             'Calcule les carrés de $-2$, $-1$, $0$, $1$ et $2$ : que remarques-tu ?')],
    [], 'Carte de cours : f(x) = x², valeurs de −3 à 3, parabole symétrique, opposés de même image,'
    ' images positives', cours=True, carte=True))

H_C5 = 'Calcule l\'image demandée, ou revois la courbe de la fonction carré.'
ajouter('C5-cours-vrai-faux-fonction-carre', modele(
    'Cours : la fonction carré en 3e, vrai ou faux', N_COURBE, '3-046', 1,
    [vrai_faux(r'L\'image de $-{{n}}$ par la fonction carré est $-{{eval:n*n}}$.', False,
               [r'$(-{{n}})^2=(-{{n}})\times(-{{n}})={{eval:n*n}}$ : le produit de deux négatifs'
                r' est positif.',
                r'L\'image de $-{{n}}$ est ${{eval:n*n}}$ ; une image par la fonction carré n\'est'
                r' jamais négative.'], H_C5, [var('n', '2..9')]),
     vrai_faux(r'La courbe de la fonction carré passe par le point de coordonnées'
               r' $({{n}}\,;{{eval:n*n}})$.', True,
               [r'L\'image de ${{n}}$ est ${{n}}^2={{eval:n*n}}$ : le point'
                r' $({{n}}\,;{{eval:n*n}})$ est sur la courbe.',
                r'Un point est sur la courbe quand son ordonnée est l\'image de son abscisse.'],
               H_C5, [var('n', '2..9')]),
     vrai_faux(r'Par la fonction carré, $-{{n}}$ et ${{n}}$ ont la même image.', True,
               [r'$(-{{n}})^2={{n}}^2={{eval:n*n}}$.',
                r'Deux nombres opposés ont la même image : la courbe est symétrique par rapport à'
                r' l\'axe des ordonnées.'], H_C5, [var('n', '2..9')]),
     vrai_faux(r'La courbe de la fonction carré est une droite.', False,
               [r'Les points $(0\,;0)$, $(1\,;1)$ et $(2\,;4)$ ne sont pas alignés : de $0$ à $1$,'
                r' on monte de $1$ ; de $1$ à $2$, de $3$.',
                r'La courbe est une **parabole**.'], H_C5)],
    specs_vf(0, False, {'n': 3}) + specs_vf(1, True, {'n': 3}) + specs_vf(2, True, {'n': 3})
    + specs_vf(3, False),
    'Vrai ou faux : image d\'un négatif, point sur la courbe, opposés de même image, parabole',
    cours=True, delay=30))


# =============================================================================================
# F. Résoudre graphiquement · Méthodes, 3-053
# =============================================================================================

H_M4 = 'Les solutions de $x^2=a$ sont les nombres $x$ dont l\'image vaut $a$ : où lit-on les $x$ ?'
ajouter('M4-methode-resoudre-x2-avec-la-courbe', modele(
    'Méthode : résoudre x² = a avec la courbe', N_GRAPH, '3-053', 2,
    [choix(r'Pour résoudre graphiquement l\'équation $x^2={{a}}$ à l\'aide de la courbe de la'
           r' fonction carré, on :',
           r'trace la droite d\'équation $y={{a}}$ et lit les abscisses des points d\'intersection',
           [r'trace la droite d\'équation $y={{a}}$ et lit les ordonnées des points'
            r' d\'intersection',
            r'trace la droite d\'équation $x={{a}}$ et lit l\'ordonnée du point d\'intersection',
            r'lit l\'image de ${{a}}$ sur la courbe'],
           [r'On cherche les $x$ dont l\'image vaut ${{a}}$ : les points de la courbe d\'ordonnée'
            r' ${{a}}$, sur la droite $y={{a}}$.',
            r'Les solutions sont leurs $' + PRIM + r'{\text{abscisses}}$ ; leurs ordonnées valent'
            r' toutes ${{a}}$, et l\'image de ${{a}}$ est ${{a}}^2$, une autre question.'],
           H_M4, [var('a', '2..8')]),
     choix(r'La droite d\'équation $y=-{{a}}$ ne coupe pas la courbe de la fonction carré.'
           + courbe(['g(x) = -{{a}}   rouge   pointillé'],
                    'Courbe de la fonction carré et droite horizontale y = −{{a}}, sous l\'axe des'
                    ' abscisses, qui ne la coupe pas.', y='-10 ; 10')
           + '\n\nL\'équation $x^2=-{{a}}$ :',
           r'n\'a aucune solution',
           [r'a deux solutions, $-{{a}}$ et ${{a}}$', r'a une seule solution, $0$',
            r'a deux solutions, $-\sqrt{ {{a}} }$ et $\sqrt{ {{a}} }$'],
           [r'Pas de point d\'intersection : aucun nombre n\'a pour image $-{{a}}$.',
            r'L\'équation n\'a $' + PRIM + r'{\text{aucune solution}}$ : un carré n\'est jamais'
            r' négatif.'],
           H_M4, [var('a', '1..9')])],
    specs_choix(0, 'abscisses des intersections avec y = a', ['ordonnées', 'droite x = a',
                                                             'image de a'], {'a': 5})
    + specs_choix(1, 'aucune solution', ['−a et a', '0', '±√a'], {'a': 4}),
    'Résoudre x² = a avec la courbe : droite y = a, abscisses des intersections ; y = −a ne coupe'
    ' pas : aucune solution', cours=True, delay=45))


# =============================================================================================
# G. Résoudre graphiquement · Applications, 3-053
# =============================================================================================

A_VALS = '2|3|5|6|7|8'
RAC = '{{eval:round(10*sqrt(a))/10;d}}'
MRAC = '{{eval:-round(10*sqrt(a))/10;d}}'
H_A1 = 'Repère où la droite coupe la courbe, puis descends vers l\'axe des abscisses.'
FIG_A1 = courbe(['g(x) = {{a}}   rouge   pointillé'],
                'Courbe de la fonction carré et droite horizontale y = {{a}} en pointillé, qui la'
                ' coupe en deux points.')
FIG_A1_SOL = courbe(['g(x) = {{a}}   rouge   pointillé'],
                    'Courbe de la fonction carré et droite y = {{a}}, qui la coupe en A et B.',
                    points='A(' + MRAC + ' ; {{a}}), B(' + RAC + ' ; {{a}})')
A1_STEPS = [r'Les solutions sont les **abscisses** des points où la droite $y={{a}}$ coupe la'
            r' courbe.' + FIG_A1_SOL,
            r'On lit environ $' + PRIM + r'{' + MRAC + r'}$ et $' + PRIM + r'{' + RAC + r'}$ :'
            r' ce sont $-\sqrt{ {{a}} }$ et $\sqrt{ {{a}} }$.']
ajouter('A1-valeurs-approchees-solutions-x2-sur-la-courbe', modele(
    'Valeurs approchées des solutions de x² = a sur la courbe', N_GRAPH, '3-053', 2,
    [choix(r'On a tracé la courbe de la fonction carré et la droite d\'équation $y={{a}}$.' + FIG_A1
           + '\n\nLes solutions de l\'équation $x^2={{a}}$ sont environ :',
           r'$' + MRAC + r'$ et $' + RAC + r'$',
           [r'$' + RAC + r'$ seulement', r'$-{{a}}$ et ${{a}}$',
            r'$-{{eval:a*a}}$ et ${{eval:a*a}}$'],
           A1_STEPS, H_A1, [var('a', A_VALS)]),
     choix(r'On a tracé la courbe de la fonction carré et la droite d\'équation $y={{a}}$.' + FIG_A1
           + '\n\nLes antécédents de ${{a}}$ par la fonction carré sont environ :',
           r'$' + MRAC + r'$ et $' + RAC + r'$',
           [r'$' + RAC + r'$ seulement', r'${{eval:a*a}}$', r'$-{{a}}$ et ${{a}}$'],
           A1_STEPS, H_A1, [var('a', A_VALS)])],
    specs_choix(0, '±√5 ≈ ±2,2', ['√5 seul', '±5', '±25'], {'a': 5})
    + specs_choix(1, '±√7 ≈ ±2,6', ['√7 seul', '49', '±7'], {'a': 7}),
    'Lire sur la courbe des valeurs approchées des solutions de x² = a (pièges : solution négative'
    ' oubliée, ±a, ±a²)', delay=60))


# =============================================================================================
# H. Approcher une racine carrée · Algorithmes, 3-049
# =============================================================================================

M_ALG_X = ('À la fin de la boucle, $x\\times x$ dépasse le nombre : le programme dit $x - 1$, la'
           ' dernière valeur dont le carré ne dépasse pas.')
M_ALG_MOINS = ('Fais tourner la boucle tour par tour : elle s\'arrête au premier $x$ dont le carré'
               ' dépasse le nombre, pas avant.')
M_ALG_MOITIE = ('Le programme ne divise pas par $2$ : il essaie $0$, $1$, $2$… jusqu\'à ce que'
                ' $x\\times x$ dépasse le nombre.')
M_ALG_DEF = ('La boucle s\'arrête au premier $n$ dont le carré dépasse : c\'est la valeur'
             ' approchée **par excès**, pas celle juste en dessous.')
M_ALG_N = 'Le programme dit $n\\div10$, pas $n$ : n\'oublie pas la division.'

SCR_V0 = ('\n\n```scratch\nmettre [x v] à (0)\nrépéter jusqu\'à ce que <((x) * (x)) > [{{a}}]>\n'
          'ajouter (1) à [x v]\nfin\ndire ((x) - (1))\n```')
SCR_V1 = ('\n\n```scratch\nmettre [n v] à (0)\nrépéter jusqu\'à ce que <((n) * (n)) >'
          ' [{{eval:100*a}}]>\najouter (1) à [n v]\nfin\ndire ((n) / (10))\n```')
ajouter('ALG1-approcher-racine-carree-par-balayage', modele(
    'Approcher une racine carrée par balayage', N_BOUCLE, '3-049', 2,
    [variation(r'Ce programme cherche une valeur approchée de $\sqrt{ {{a}} }$.' + SCR_V0
               + '\n\nÀ la fin, le programme dit $?$.',
               [{'expectedAnswer': '{{eval:floor(sqrt(a))}}',
                 'expectedErrors': [
                     erreur('{{eval:floor(sqrt(a))+1}}', M_ALG_X, 'Le − 1 oublié'),
                     erreur('{{eval:floor(sqrt(a))-1}}', M_ALG_MOINS, 'Un tour de moins'),
                     erreur('{{eval:a/2;d}}', M_ALG_MOITIE, 'Moitié du nombre')]}],
               [r'La boucle essaie $x=0$, $1$, $2$… et s\'arrête au premier $x$ tel que'
                r' $x\times x>{{a}}$ : $x={{eval:floor(sqrt(a))+1}}$, car'
                r' ${{eval:floor(sqrt(a))}}^2={{eval:floor(sqrt(a))^2}}\leqslant{{a}}$ et'
                r' ${{eval:floor(sqrt(a))+1}}^2={{eval:(floor(sqrt(a))+1)^2}}>{{a}}$.',
                r'Le programme dit $x-1=' + PRIM + r'{ {{eval:floor(sqrt(a))}} }$ : la partie'
                r' entière de $\sqrt{ {{a}} }$, car ${{eval:floor(sqrt(a))}}\leqslant\sqrt{ {{a}} }<'
                r'{{eval:floor(sqrt(a))+1}}$.'],
               'Écris les carrés $0$, $1$, $4$, $9$, $16$… et repère le premier qui dépasse.',
               [var('a', '10..99')], ['floor(sqrt(a))^2 != a']),
     variation(r'Ce programme cherche une valeur approchée de $\sqrt{ {{a}} }$ au dixième.' + SCR_V1
               + '\n\nÀ la fin, le programme dit $?$.',
               [{'expectedAnswer': '{{eval:(floor(sqrt(100*a))+1)/10;d}}',
                 'expectedErrors': [
                     erreur('{{eval:floor(sqrt(100*a))/10;d}}', M_ALG_DEF, 'Valeur par défaut'),
                     erreur('{{eval:floor(sqrt(100*a))+1}}', M_ALG_N, 'Division par 10 oubliée'),
                     erreur('{{eval:a/2;d}}', M_ALG_MOITIE, 'Moitié du nombre')]}],
               [r'$n\times n>{{eval:100*a}}$ revient à $\left(\dfrac{n}{10}\right)^2>{{a}}$ : la'
                r' boucle s\'arrête au premier $n$ tel que $\dfrac{n}{10}$ dépasse $\sqrt{ {{a}} }$.',
                r'${{eval:floor(sqrt(100*a))}}^2={{eval:floor(sqrt(100*a))^2}}\leqslant'
                r'{{eval:100*a}}$ et ${{eval:floor(sqrt(100*a))+1}}^2='
                r'{{eval:(floor(sqrt(100*a))+1)^2}}>{{eval:100*a}}$ : la boucle s\'arrête à'
                r' $n={{eval:floor(sqrt(100*a))+1}}$.',
                r'Le programme dit $' + PRIM + r'{ {{eval:(floor(sqrt(100*a))+1)/10;d}} }$, valeur'
                r' approchée de $\sqrt{ {{a}} }$ par excès au dixième.'],
               'Compare $n\\times n$ et $100\\times{{a}}$ : c\'est comparer $\\dfrac{n}{10}$ et'
               ' $\\sqrt{ {{a}} }$.',
               [var('a', '5..30')], ['floor(sqrt(a))^2 != a'])],
    [],  # specs ajoutées plus bas, calculées
    'Balayage en Scratch : partie entière de √a (x − 1), valeur par excès au dixième (n ÷ 10)',
    delay=90))

H_ALG2 = 'Le programme doit s\'arrêter dans tous les cas, sans connaître $\\sqrt{a}$ à l\'avance.'
ajouter('ALG2-balayage-condition-d-arret', modele(
    'Balayage : la condition d\'arrêt de la boucle', N_BOUCLE, '3-049', 2,
    [choix(r'On veut un programme qui essaie $x=0$, $1$, $2$… et s\'arrête au premier entier $x$'
           r' dont le carré dépasse ${{a}}$ :'
           '\n\n```scratch\nmettre [x v] à (0)\nrépéter jusqu\'à ce que <…>\najouter (1) à [x v]'
           '\nfin\ndire ((x) - (1))\n```\n\nLa condition à écrire dans « répéter jusqu\'à ce que »'
           ' est :',
           r'$x\times x>{{a}}$',
           [r'$x>{{a}}$', r'$x\times x={{a}}$', r'$x>\sqrt{ {{a}} }$'],
           [r'On compare le **carré** de $x$ au nombre : $' + PRIM + r'{x\times x>{{a}} }$.',
            r'$x>{{a}}$ va bien trop loin ; $x\times x={{a}}$ n\'arrive jamais, car ${{a}}$ n\'est'
            r' pas un carré : la boucle ne s\'arrêterait pas ; $x>\sqrt{ {{a}} }$ suppose'
            r' $\sqrt{ {{a}} }$ déjà connu.'],
           H_ALG2, [var('a', '10..99')], ['floor(sqrt(a))^2 != a'])],
    specs_choix(0, 'x × x > a', ['x > a', 'x × x = a', 'x > √a'], {'a': 20}),
    'Condition d\'arrêt du balayage de √a (pièges : x > a, x × x = a qui ne s\'arrête pas,'
    ' x > √a)', cours=True, delay=45))


# =============================================================================================
# Vérification des erreurs prévues sur TOUS les tirages, et specs calculées
# =============================================================================================

# P1 v0 : m ∈ 2..40 non carré ; t = √m au dixième
T = [{'m': m} for m in range(2, 41) if not carre_parfait(m) and m != 5]
n0 = verifier('P1 v0', T, lambda t: arrondi(math.sqrt(t['m']), 1),
              [('racine', lambda t: t['m']),
               ('avant division', lambda t: arrondi(math.sqrt(5 * t['m']) / 5, 1)),
               ('sans 5', lambda t: arrondi(math.sqrt(5 * t['m']), 1))])
# P1 v1 : c ∈ 3..15, c ≠ 4 ; périmètre 4c
T1 = [{'c': c} for c in range(3, 16) if c != 4]
n1 = verifier('P1 v1', T1, lambda t: 4 * t['c'],
              [('côté', lambda t: t['c']), ('quart', lambda t: t['c'] ** 2 / 4),
               ('4 A', lambda t: 4 * t['c'] ** 2)])
print('P1 :', n0, 'et', n1, 'tirages vérifiés')

V0 = {'m': 10}
V1 = {'c': 6}
P1 = dict(MODELES)['P1-probleme-chute-et-perimetre-carre']
P1['testSpecs'] = [
    spec('v0 : 50 m', 0, ecrit(arrondi(math.sqrt(10), 1)), 'correct', V0),
    spec('Erreur : racine oubliée', 0, '10', 'incorrect', V0, M_P1_T2),
    spec('Erreur : racine avant la division', 0, ecrit(arrondi(math.sqrt(50) / 5, 1)), 'incorrect',
         V0, M_P1_DIV),
    spec('Erreur : facteur 5 oublié', 0, ecrit(arrondi(math.sqrt(50), 1)), 'incorrect', V0,
         M_P1_SANS5),
    spec('v1 : aire 36', 1, '24', 'correct', V1),
    spec('Erreur : côté', 1, '6', 'incorrect', V1, M_P1_COTE),
    spec('Erreur : aire ÷ 4', 1, '9', 'incorrect', V1, M_P1_QUART),
    spec('Erreur : 4 × aire', 1, '144', 'incorrect', V1, M_P1_AIRE)]

# ALG1 v0 : a ∈ 10..99 non carré
T = [{'a': a} for a in range(10, 100) if not carre_parfait(a)]
n0 = verifier('ALG1 v0', T, lambda t: math.isqrt(t['a']),
              [('− 1 oublié', lambda t: math.isqrt(t['a']) + 1),
               ('un tour de moins', lambda t: math.isqrt(t['a']) - 1),
               ('moitié', lambda t: t['a'] / 2)])
# ALG1 v1 : a ∈ 5..30 non carré ; n = ⌊√(100a)⌋ + 1
T1 = [{'a': a} for a in range(5, 31) if not carre_parfait(a)]
N = lambda t: math.isqrt(100 * t['a']) + 1
n1 = verifier('ALG1 v1', T1, lambda t: N(t) / 10,
              [('par défaut', lambda t: (N(t) - 1) / 10), ('sans ÷ 10', lambda t: N(t)),
               ('moitié', lambda t: t['a'] / 2)])
print('ALG1 :', n0, 'et', n1, 'tirages vérifiés')

ALG1 = dict(MODELES)['ALG1-approcher-racine-carree-par-balayage']
ALG1['testSpecs'] = [
    spec('v0 : a = 40', 0, '6', 'correct', {'a': 40}),
    spec('Erreur : − 1 oublié', 0, '7', 'incorrect', {'a': 40}, M_ALG_X),
    spec('Erreur : un tour de moins', 0, '5', 'incorrect', {'a': 40}, M_ALG_MOINS),
    spec('Erreur : moitié', 0, '20', 'incorrect', {'a': 40}, M_ALG_MOITIE),
    spec('v1 : a = 7', 1, '2{,}7', 'correct', {'a': 7}),
    spec('Erreur : par défaut', 1, '2{,}6', 'incorrect', {'a': 7}, M_ALG_DEF),
    spec('Erreur : sans ÷ 10', 1, '27', 'incorrect', {'a': 7}, M_ALG_N),
    spec('Erreur : moitié', 1, '3{,}5', 'incorrect', {'a': 7}, M_ALG_MOITIE)]

# A1 : les quatre propositions distinctes pour chaque a
for a in (2, 3, 5, 6, 7, 8):
    r = arrondi(math.sqrt(a), 1)
    props = [(-r, r), (r,), (-a, a), (-a * a, a * a)]
    assert len(set(props)) == 4, a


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


for nom, m in MODELES:
    ecrire(nom, m)
print(len(MODELES), 'modèles écrits dans', DOSSIER)
