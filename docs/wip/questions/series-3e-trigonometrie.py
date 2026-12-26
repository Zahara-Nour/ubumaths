"""Écrit les 13 modèles neufs du chantier series-3e-trigonometrie (3e, « Relier angles et longueurs :
la trigonométrie ») dans scripts/questions/3-series-trigonometrie/.

Phase 0 validée par David le 2026-12-15 : docs/wip/series-3e-trigonometrie-progress.md, section
« Lot des modèles : phase 0 », groupes A à G.

Formes (comme le lot series-3e-thales) :
- Cours : marqueur « question de cours » (`options.courseQuestion`) ; vrai/faux en `melanger: non`
  (Vrai = 0, Faux = 1). Les cartes à retourner sont des modèles à part (`courseCard`).
- Méthodes : choix simple de la démarche (bonne proposition écrite en premier, index 0), jamais de
  calcul, ou étapes à ranger (```ranger, `signe: aucun`, ordre affiché relevé par
  scripts/questions/ranger-attendus.ts).
- Problèmes : case avec unité, figure (bloc `figure`, pas à l'échelle), trois erreurs prévues par
  case, vérifiées sur tous les tirages par ce script (aucune ne vaut la bonne réponse, deux erreurs
  d'une case jamais égales).
Énoncés (enonces-redaction.md) : phrase à trou pour les cases ; aucune consigne commune (énoncés à
figure). Un coup de pouce par variation, qui ne donne jamais la réponse.

Rangement : les points 3-023 et 3-061 sont sur la notion « Trigonométrie du triangle rectangle » ;
un modèle va sur la notion (groupe « Cosinus, sinus et tangente ») ou sur sa sous-notion « calcul de
longueurs » / « calcul d'angles ».

Pièges : pas de variable `e` (Euler) ; messages d'erreurs prévues recopiés sous la forme que donne
`question:specs` ; arrondis comme Math.round (pas l'arrondi au pair de Python).

Usage : python3 docs/wip/questions/series-3e-trigonometrie.py scripts/questions/3-series-trigonometrie
"""
import itertools
import json
import math
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'


# ---------------------------------------------------------------------------------------------
# Briques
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


def vrai_faux(affirmation, vrai, steps, hint):
    return {'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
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


def figure(description, lignes, fenetre='0 ; 10 ; 0 ; 6.5'):
    return ('\n\n```figure\nfenetre: ' + fenetre + '\ndescription: ' + description + '\n---\n'
            + '\n'.join(lignes) + '\n```')


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# Ordre affiché des étapes à ranger, relevé par ranger-attendus.ts (None = pas encore relevé)
ORDRES = {
    'M1': ['3', '0', '1', '2'],
    'M4': ['4', '0', '1', '2', '3'],
    'M6': ['3', '0', '1', '2'],
}

N_NOTION = 'Géométrie > Trigonométrie du triangle rectangle'
N_LONG = N_NOTION + ' > calcul de longueurs'
N_ANG = N_NOTION + ' > calcul d\'angles'
PRIM = r'\textcolor{{{color:primary.0}}}'
PAS_A_L_ECHELLE = ' La figure n\'est pas à l\'échelle.'
RAD = r'\pi/180'

# Triangle ABC rectangle en A, à lettres fixes (angle droit en bas à gauche)
PTS_ABC = ['A = point(1, 1, etiquette="bas-gauche")',
           'B = point(8.5, 1, etiquette="bas-droite")',
           'C = point(1, 5.6, etiquette="haut-gauche")']


def fig_abc(angles=('B',), couleurs=None, textes=()):
    """Triangle ABC rectangle en A ; `angles` : sommets dont l'angle est marqué ; `couleurs` :
    {'AB': 'bleu', …} ; `textes` : lignes `texte(…)` en plus."""
    couleurs = couleurs or {}
    lignes = list(PTS_ABC)
    for seg in ('AB', 'BC', 'CA'):
        c = couleurs.get(seg)
        lignes.append('segment(' + seg[0] + ', ' + seg[1]
                      + (', couleur="' + c + '", epaisseur=3' if c else '') + ')')
    lignes.append('angle(B, A, C, marque="carre")')
    if 'B' in angles:
        lignes.append('angle(C, B, A)')
    if 'C' in angles:
        lignes.append('angle(A, C, B)')
    lignes += list(textes)
    marques = ' et '.join('l\'angle en ' + x for x in angles)
    return figure('Triangle ABC rectangle en A' + (', ' + marques + ' marqué' if angles else '')
                  + '.', lignes)


# Lettres tirées (comme les modèles publiés de trigonométrie) : s = 0, 1, 2 → ABC, RST, EFG ;
# o = 0 : angle droit à gauche, o = 1 : à droite.
JEUX = [('A', 'B', 'C'), ('R', 'S', 'T'), ('E', 'F', 'G')]


def lettre(k):
    return ''.join('{{if:s==%d|%s|}}' % (i, JEUX[i][k]) for i in range(3))


LA, LB, LC = lettre(0), lettre(1), lettre(2)


def fig_tiree(angle_marque):
    """Triangle LA LB LC rectangle en LA, tourné selon o ; `angle_marque` : 'B', 'C' ou None."""
    lignes = [
        LA + ' = point({{if:o==0|1|9}}, 1, etiquette="{{if:o==0|bas-gauche|bas-droite}}")',
        LB + ' = point({{if:o==0|8.5|1.5}}, 1, etiquette="{{if:o==0|bas-droite|bas-gauche}}")',
        LC + ' = point({{if:o==0|1|9}}, 5.6, etiquette="{{if:o==0|haut-gauche|haut-droite}}")',
        'segment(' + LA + ', ' + LB + ')', 'segment(' + LB + ', ' + LC + ')',
        'segment(' + LC + ', ' + LA + ')',
        'angle(' + LB + ', ' + LA + ', ' + LC + ', marque="carre")']
    if angle_marque == 'B':
        lignes.append('angle(' + LC + ', ' + LB + ', ' + LA + ')')
    if angle_marque == 'C':
        lignes.append('angle(' + LA + ', ' + LC + ', ' + LB + ')')
    desc = ('Triangle ' + LA + LB + LC + ' rectangle en ' + LA
            + ({'B': ', angle en ' + LB + ' marqué', 'C': ', angle en ' + LC + ' marqué'}
               .get(angle_marque, '')) + '.')
    return figure(desc, lignes)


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
    """Chaque erreur (valeur arrondie) ≠ bonne réponse, et deux erreurs jamais égales, sur TOUS les
    tirages retenus (ceux qui passent les conditions). Rend le nombre de tirages."""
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


def distinctes(exprs, facteur):
    """Conditions : les valeurs arrondies (× facteur) sont deux à deux différentes."""
    out = []
    for i in range(len(exprs)):
        for j in range(i + 1, len(exprs)):
            out.append('round(' + facteur + '*(' + exprs[i] + ')) != round(' + facteur + '*('
                       + exprs[j] + '))')
    return out


# =============================================================================================
# A. Cosinus, sinus et tangente · Cours, 3-023 (notion)
# =============================================================================================

# C1 — carte
COUL_B = {'AB': 'bleu', 'CA': 'rouge', 'BC': 'vert'}
TXT_B = ['texte(4.75, 0.45, "adjacent à B")', 'texte(2.4, 3.3, "opposé à B")',
         'texte(5.2, 3.8, "hypoténuse")']
COUL_C = {'CA': 'bleu', 'AB': 'rouge', 'BC': 'vert'}
TXT_C = ['texte(4.75, 0.45, "opposé à C")', 'texte(2.5, 3.3, "adjacent à C")',
         'texte(5.2, 3.8, "hypoténuse")']
VERSO_C1_B = [
    r'L\'**hypoténuse** est le côté en face de l\'angle droit : $[BC]$.',
    r'Le côté **adjacent** à $\widehat{ABC}$ touche l\'angle et n\'est pas l\'hypoténuse : $[AB]$.'
    r' Le côté **opposé** est en face de l\'angle : $[AC]$.',
    r'$$\cos\widehat{ABC}=\dfrac{AB}{BC}$$ $$\sin\widehat{ABC}=\dfrac{AC}{BC}$$ $$'
    r'\tan\widehat{ABC}=\dfrac{AC}{AB}$$',
    r'Pour retenir : **CAH SOH TOA** (Cosinus = Adjacent sur Hypoténuse, Sinus = Opposé sur'
    r' Hypoténuse, Tangente = Opposé sur Adjacent).',
    r'Pour l\'autre angle aigu, $\widehat{ACB}$, l\'adjacent et l\'opposé s\'échangent ;'
    r' l\'hypoténuse reste $[BC]$.']
VERSO_C1_C = [
    r'L\'**hypoténuse** est le côté en face de l\'angle droit : $[BC]$.',
    r'Le côté **adjacent** à $\widehat{ACB}$ touche l\'angle et n\'est pas l\'hypoténuse : $[AC]$.'
    r' Le côté **opposé** est en face de l\'angle : $[AB]$.',
    r'$$\cos\widehat{ACB}=\dfrac{AC}{BC}$$ $$\sin\widehat{ACB}=\dfrac{AB}{BC}$$ $$'
    r'\tan\widehat{ACB}=\dfrac{AB}{AC}$$',
    r'Pour retenir : **CAH SOH TOA** (Cosinus = Adjacent sur Hypoténuse, Sinus = Opposé sur'
    r' Hypoténuse, Tangente = Opposé sur Adjacent).',
    r'Pour l\'autre angle aigu, $\widehat{ABC}$, l\'adjacent et l\'opposé s\'échangent ;'
    r' l\'hypoténuse reste $[BC]$.']
ajouter('C1-cours-carte-cosinus-sinus-tangente', modele(
    'Carte : cosinus, sinus et tangente dans le triangle rectangle', N_NOTION, '3-023', 1,
    [carte_v(r'Le triangle $ABC$ est rectangle en $A$. Écris $\cos\widehat{ABC}$,'
             r' $\sin\widehat{ABC}$ et $\tan\widehat{ABC}$.'
             + fig_abc(('B',), COUL_B, TXT_B), VERSO_C1_B,
             'Repère d\'abord l\'hypoténuse, en face de l\'angle droit.'),
     carte_v(r'Le triangle $ABC$ est rectangle en $A$. Écris $\cos\widehat{ACB}$,'
             r' $\sin\widehat{ACB}$ et $\tan\widehat{ACB}$.'
             + fig_abc(('C',), COUL_C, TXT_C), VERSO_C1_C,
             'Repère d\'abord l\'hypoténuse, en face de l\'angle droit.')],
    [], 'Carte de cours : hypoténuse, côté adjacent, côté opposé ; cosinus, sinus, tangente (CAH SOH'
    ' TOA) ; pour l\'autre angle, adjacent et opposé s\'échangent', cours=True, carte=True))

# C2 — nommer les côtés
H_C2 = 'L\'hypoténuse est en face de l\'angle droit ; le côté adjacent touche l\'angle, le côté opposé est en face.'
V_SO = [var('s', '0..2'), var('o', '0..1')]
SEG = lambda a, b: '$[' + a + b + ']$'
ajouter('C2-cours-hypotenuse-adjacent-oppose', modele(
    'Cours : hypoténuse, côté adjacent, côté opposé', N_NOTION, '3-023', 1,
    [choix(r'Le triangle $' + LA + LB + LC + r'$ est rectangle en $' + LA + r'$. Le côté adjacent'
           r' à l\'angle $\widehat{' + LA + LB + LC + r'}$ est :' + fig_tiree('B'),
           SEG(LA, LB), [SEG(LA, LC), SEG(LB, LC)],
           [r'$[' + LA + LB + r']$ touche l\'angle $\widehat{' + LA + LB + LC + r'}$ et ce n\'est'
            r' pas l\'hypoténuse : c\'est le côté $' + PRIM + r'{\text{adjacent}}$.',
            r'$[' + LB + LC + r']$ touche aussi l\'angle, mais c\'est l\'hypoténuse (en face de'
            r' l\'angle droit) ; $[' + LA + LC + r']$ est en face de l\'angle : c\'est le côté'
            r' opposé.'], H_C2, V_SO),
     choix(r'Le triangle $' + LA + LB + LC + r'$ est rectangle en $' + LA + r'$. Le côté opposé'
           r' à l\'angle $\widehat{' + LA + LC + LB + r'}$ est :' + fig_tiree('C'),
           SEG(LA, LB), [SEG(LA, LC), SEG(LB, LC)],
           [r'$[' + LA + LB + r']$ est en face de l\'angle $\widehat{' + LA + LC + LB + r'}$ :'
            r' c\'est le côté $' + PRIM + r'{\text{opposé}}$.',
            r'$[' + LA + LC + r']$ touche l\'angle : c\'est le côté adjacent ; $[' + LB + LC
            + r']$ est l\'hypoténuse, en face de l\'angle droit.'], H_C2, V_SO),
     choix(r'Le triangle $' + LA + LB + LC + r'$ est rectangle en $' + LA + r'$. Son hypoténuse'
           r' est :' + fig_tiree(None),
           SEG(LB, LC), [SEG(LA, LB), SEG(LA, LC)],
           [r'L\'hypoténuse est le côté en face de l\'angle droit, en $' + LA + r'$ : c\'est $'
            + PRIM + r'{[' + LB + LC + r']}$, le plus long côté.',
            r'$[' + LA + LB + r']$ et $[' + LA + LC + r']$ forment l\'angle droit : ce ne sont pas'
            r' l\'hypoténuse.'], H_C2, V_SO)],
    specs_choix(0, 'adjacent à B : [AB]', ['opposé [AC]', 'hypoténuse [BC]'], {'s': 0, 'o': 0})
    + specs_choix(1, 'opposé à C : [RS]', ['adjacent [RT]', 'hypoténuse [ST]'], {'s': 1, 'o': 1})
    + specs_choix(2, 'hypoténuse : [FG]', ['[EF]', '[EG]'], {'s': 2, 'o': 0}),
    'Nommer sur la figure le côté adjacent, le côté opposé, l\'hypoténuse (triangle tourné, lettres'
    ' tirées)', cours=True, delay=30))

# C3 — vrai ou faux
H_C3 = 'Compare les longueurs : l\'hypoténuse est le plus long côté ; reviens à CAH SOH TOA.'
ajouter('C3-cours-vrai-faux-cosinus-sinus-tangente', modele(
    'Cours : vrai ou faux sur cosinus, sinus et tangente', N_NOTION, '3-023', 1,
    [vrai_faux(r'Dans un triangle rectangle, le cosinus d\'un angle aigu est toujours plus petit'
               r' que $1$.', True,
               [r'$\cos=\dfrac{\text{adjacent}}{\text{hypoténuse}}$, et l\'hypoténuse est le plus'
                r' long côté : le quotient est plus petit que $1$.',
                r'Il en va de même du sinus.'], H_C3),
     vrai_faux(r'Dans un triangle rectangle, la tangente d\'un angle aigu est toujours plus petite'
               r' que $1$.', False,
               [r'$\tan=\dfrac{\text{opposé}}{\text{adjacent}}$ : aucun des deux n\'est'
                r' l\'hypoténuse, et l\'opposé peut être le plus long.',
                r'Par exemple, $\tan 60^\circ\approx1{,}73$.'], H_C3),
     vrai_faux(r'Le triangle $ABC$ est rectangle en $A$. Le côté adjacent à l\'angle'
               r' $\widehat{ABC}$ est aussi le côté opposé à l\'angle $\widehat{ACB}$.'
               + fig_abc(('B', 'C')), True,
               [r'Le côté adjacent à $\widehat{ABC}$ est $[AB]$ ; il est en face de l\'angle'
                r' $\widehat{ACB}$.',
                r'D\'un angle aigu à l\'autre, adjacent et opposé s\'échangent.'], H_C3),
     vrai_faux(r'Dans un triangle rectangle,'
               r' $\tan\widehat{B}=\dfrac{\text{côté adjacent}}{\text{côté opposé}}$.', False,
               [r'C\'est l\'inverse : $\tan\widehat{B}=\dfrac{\text{côté opposé}}'
                r'{\text{côté adjacent}}$ (TOA : Tangente = Opposé sur Adjacent).',
                r'Le quotient donné ici est renversé.'], H_C3)],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, True) + specs_vf(3, False),
    'Vrai ou faux : cosinus < 1, tangente pas forcément < 1, adjacent et opposé s\'échangent,'
    ' tangente renversée', cours=True, delay=30))


# =============================================================================================
# B. Cosinus, sinus et tangente · Méthodes (notion)
# =============================================================================================

# M1 — étapes pour écrire le cosinus
ETAPES_M1 = [r'L\'angle droit est en $A$ : l\'hypoténuse est $[BC]$, le côté en face.',
             r'Le côté adjacent à $\widehat{ABC}$ est $[AB]$ : il touche l\'angle et ce n\'est pas'
             r' l\'hypoténuse.',
             r'Le cosinus est le quotient du côté adjacent par l\'hypoténuse.',
             r'$\cos\widehat{ABC}=\dfrac{AB}{BC}$.']
ajouter('M1-methode-ranger-ecrire-un-cosinus', modele(
    'Méthode : les étapes pour écrire le cosinus d\'un angle', N_NOTION, '3-023', 2,
    [ranger(r'Le triangle $ABC$ est rectangle en $A$. On veut écrire $\cos\widehat{ABC}$. Remets'
            r' les étapes dans l\'ordre.' + fig_abc(('B',)), ETAPES_M1,
            [r'On repère d\'abord l\'hypoténuse, puis le côté adjacent à l\'angle.',
             r'On écrit enfin le quotient : $\cos\widehat{ABC}=' + PRIM
             + r'{\dfrac{AB}{BC}}$.'],
            'Avant d\'écrire un quotient, il faut savoir quels côtés y mettre.')],
    specs_ranger(0, ORDRES['M1']) if ORDRES['M1'] else [],
    'Étapes à ranger : hypoténuse, côté adjacent, choix du rapport, quotient', cours=True,
    delay=60))

# M2 — quel rapport relie ces deux côtés
P_COS = r'le cosinus de $\widehat{ABC}$'
P_SIN = r'le sinus de $\widehat{ABC}$'
P_TAN = r'la tangente de $\widehat{ABC}$'
P_PYT = r'le théorème de Pythagore'
H_M2 = 'Pour chaque côté, demande-toi : hypoténuse, adjacent ou opposé à l\'angle $\\widehat{ABC}$ ?'


def m2(c1, c2, bonne, autres, steps):
    return choix(r'Le triangle $ABC$ est rectangle en $A$. Les longueurs $' + c1 + r'$ et $' + c2
                 + r'$ sont reliées à l\'angle $\widehat{ABC}$ par :' + fig_abc(('B',)),
                 bonne, autres, steps, H_M2)


ajouter('M2-methode-quel-rapport-relie-deux-cotes', modele(
    'Méthode : quel rapport relie ces deux côtés ?', N_NOTION, '3-061', 2,
    [m2('AB', 'BC', P_COS, [P_SIN, P_TAN, P_PYT],
        [r'$[AB]$ est le côté adjacent à $\widehat{ABC}$ et $[BC]$ l\'hypoténuse : c\'est $'
         + PRIM + r'{\cos\widehat{ABC}=\dfrac{AB}{BC}}$.',
         r'Le sinus utiliserait le côté opposé $[AC]$ ; la tangente n\'utilise pas l\'hypoténuse ;'
         r' Pythagore relie les trois côtés, sans angle.']),
     m2('AC', 'BC', P_SIN, [P_COS, P_TAN, P_PYT],
        [r'$[AC]$ est le côté opposé à $\widehat{ABC}$ et $[BC]$ l\'hypoténuse : c\'est $'
         + PRIM + r'{\sin\widehat{ABC}=\dfrac{AC}{BC}}$.',
         r'Le cosinus utiliserait le côté adjacent $[AB]$ ; la tangente n\'utilise pas'
         r' l\'hypoténuse ; Pythagore relie les trois côtés, sans angle.']),
     m2('AB', 'AC', P_TAN, [P_COS, P_SIN, P_PYT],
        [r'$[AC]$ est le côté opposé à $\widehat{ABC}$ et $[AB]$ le côté adjacent : c\'est $'
         + PRIM + r'{\tan\widehat{ABC}=\dfrac{AC}{AB}}$.',
         r'Le cosinus et le sinus utilisent l\'hypoténuse $[BC]$ ; Pythagore relie les trois'
         r' côtés, sans angle.'])],
    specs_choix(0, 'adjacent et hypoténuse : cosinus', ['sinus', 'tangente', 'Pythagore'])
    + specs_choix(1, 'opposé et hypoténuse : sinus', ['cosinus', 'tangente', 'Pythagore'])
    + specs_choix(2, 'opposé et adjacent : tangente', ['cosinus', 'sinus', 'Pythagore']),
    'Choisir le rapport qui relie deux côtés à un angle : cosinus, sinus ou tangente (piège :'
    ' Pythagore)', cours=True, delay=45))


# =============================================================================================
# C. Longueur d'un côté · Méthodes, 3-061 (calcul de longueurs)
# =============================================================================================

# M3 — Pythagore ou trigonométrie
R_PYT = 'le théorème de Pythagore'
R_TRI = 'la trigonométrie (cosinus, sinus ou tangente)'
R_THA = 'le théorème de Thalès'
H_M3 = 'Regarde ce que l\'on connaît : un angle aigu intervient-il, dans les données ou dans ce que l\'on cherche ?'
ajouter('M3-methode-pythagore-ou-trigonometrie', modele(
    'Méthode : Pythagore ou trigonométrie ?', N_LONG, '3-061', 2,
    [choix(r'Le triangle $ABC$ est rectangle en $A$. On connaît $AB=6$ cm et $BC=10$ cm, et on'
           r' cherche $AC$. Pour la calculer, on utilise :' + fig_abc(()),
           R_PYT, [R_TRI, R_THA],
           [r'On connaît deux côtés et on cherche le troisième, sans angle aigu : c\'est $' + PRIM
            + r'{\text{le théorème de Pythagore}}$.',
            r'La trigonométrie demande un angle aigu ; Thalès demande deux droites parallèles.'],
           H_M3),
     choix(r'Le triangle $ABC$ est rectangle en $A$. On connaît $BC=8$ cm et'
           r' $\widehat{ABC}=35^\circ$, et on cherche $AB$. Pour la calculer, on utilise :'
           + fig_abc(('B',)),
           R_TRI, [R_PYT, R_THA],
           [r'On connaît un angle aigu et un côté : c\'est la $' + PRIM
            + r'{\text{trigonométrie}}$ ($\cos\widehat{ABC}=\dfrac{AB}{BC}$).',
            r'Pythagore demande deux côtés connus ; Thalès demande deux droites parallèles.'],
           H_M3),
     choix(r'Le triangle $ABC$ est rectangle en $A$. On connaît $AB=4$ cm et $AC=3$ cm, et on'
           r' cherche la mesure de l\'angle $\widehat{ABC}$. Pour la calculer, on utilise :'
           + fig_abc(('B',)),
           R_TRI, [R_PYT, R_THA],
           [r'On cherche un angle : c\'est la $' + PRIM + r'{\text{trigonométrie}}$'
            r' ($\tan\widehat{ABC}=\dfrac{AC}{AB}$, puis la touche $\tan^{-1}$).',
            r'Pythagore ne donne que des longueurs ; Thalès demande deux droites parallèles.'],
           H_M3)],
    specs_choix(0, 'deux côtés : Pythagore', ['trigonométrie', 'Thalès'])
    + specs_choix(1, 'angle et côté : trigonométrie', ['Pythagore', 'Thalès'])
    + specs_choix(2, 'angle cherché : trigonométrie', ['Pythagore', 'Thalès']),
    'Choisir l\'outil : Pythagore (deux côtés), trigonométrie (un angle connu ou cherché) ; piège'
    ' Thalès', cours=True, delay=45))

# M4 — étapes pour calculer une longueur
ETAPES_M4 = [r'Par rapport à l\'angle $\widehat{ABC}$ : $[BC]$ est l\'hypoténuse et $[AB]$ le côté'
             r' adjacent.',
             r'Le rapport qui relie le côté adjacent et l\'hypoténuse est le cosinus.',
             r'$\cos\widehat{ABC}=\dfrac{AB}{BC}$, donc $\cos(35^\circ)=\dfrac{AB}{8}$.',
             r'$AB=8\times\cos(35^\circ)$.',
             r'À la calculatrice, en degrés : $AB\approx6{,}6$ cm (arrondi au dixième).']
ajouter('M4-methode-ranger-calculer-une-longueur', modele(
    'Méthode : les étapes pour calculer une longueur par la trigonométrie', N_LONG, '3-061', 2,
    [ranger(r'Le triangle $ABC$ est rectangle en $A$, $BC=8$ cm et $\widehat{ABC}=35^\circ$. On veut'
            r' calculer $AB$. Remets les étapes dans l\'ordre.' + fig_abc(('B',)), ETAPES_M4,
            [r'On repère les côtés par rapport à l\'angle, on choisit le rapport, puis on'
             r' remplace.',
             r'On isole $AB$ et on calcule en degrés : $AB\approx' + PRIM + r'{6{,}6}$ cm.'],
            'Avant tout calcul, repère la place de chaque côté par rapport à l\'angle connu.')],
    specs_ranger(0, ORDRES['M4']) if ORDRES['M4'] else [],
    'Étapes à ranger : côtés repérés, choix du rapport, égalité, longueur isolée, calcul en degrés',
    cours=True, delay=60))


# =============================================================================================
# D. Longueur d'un côté · Problèmes, 3-061 (calcul de longueurs)
# =============================================================================================

FIG_ECHELLE = figure(
    'Mur vertical [SH] posé sur le sol horizontal ; échelle [PH] du point P du sol au point H du'
    ' mur ; angle droit en S, angle en P marqué.',
    ['P = point(2, 1, etiquette="bas")', 'S = point(7.5, 1, etiquette="bas")',
     'H = point(7.5, 5.8, etiquette="droite")',
     'G1 = point(0.5, 1, visible=faux)', 'G2 = point(9.5, 1, visible=faux)',
     'M1 = point(7.5, 6.3, visible=faux)',
     'segment(G1, G2, couleur="marron")', 'segment(S, M1, couleur="gris", epaisseur=3)',
     'segment(P, H, epaisseur=3)', 'texte(8.6, 3.4, "mur")', 'texte(4.2, 3.9, "échelle")',
     'angle(P, S, H, marque="carre")', 'angle(H, P, S)'])
FIG_TOBOGGAN = figure(
    'Échelle verticale [AB] du toboggan ; glissière [AC] du haut A de l\'échelle jusqu\'au point C'
    ' du sol ; angle droit en B, angle en C marqué.',
    ['A = point(2, 5.6, etiquette="haut")', 'B = point(2, 1, etiquette="bas")',
     'C = point(9, 1, etiquette="bas")',
     'G1 = point(0.5, 1, visible=faux)', 'G2 = point(9.6, 1, visible=faux)',
     'segment(G1, G2, couleur="marron")', 'segment(A, B, epaisseur=3)',
     'segment(A, C, couleur="bleu", epaisseur=3)', 'texte(6.3, 3.7, "glissière")',
     'angle(A, B, C, marque="carre")', 'angle(B, C, A)'])

M_P1_COS = ('Le cosinus relie le côté adjacent et l\'hypoténuse. Ici, la hauteur est le côté'
            ' **opposé** à l\'angle : c\'est le sinus.')
M_P1_DIV = ('La hauteur est au numérateur du sinus : on **multiplie** la longueur de l\'échelle'
            ' par le sinus, on ne divise pas.')
M_P1_MUL = ('La longueur de la glissière est l\'hypoténuse, au dénominateur du sinus : on'
            ' **divise** la hauteur par le sinus, on ne multiplie pas.')
M_P1_COS_1 = ('Le cosinus relie le côté adjacent et l\'hypoténuse. Ici, la hauteur de l\'échelle'
              ' est le côté **opposé** à l\'angle : c\'est le sinus.')
M_RAD = 'Ta calculatrice est en radians : règle-la en **degrés** avant de calculer.'

# v0 : échelle de lo m, angle a° avec le sol : SH = lo × sin a
P1_J0 = 'lo*sin(a*' + RAD + ')'
P1_E0 = ['lo*cos(a*' + RAD + ')', 'lo/sin(a*' + RAD + ')', 'lo*sin(a)']
# v1 : toboggan de hauteur hd/10 m, angle a° : AC = h ÷ sin a
P1_J1 = 'hd/10/sin(a*' + RAD + ')'
P1_E1 = ['hd/10/cos(a*' + RAD + ')', 'hd/10*sin(a*' + RAD + ')', 'hd/10/sin(a)']


def cent(x):
    return '{{eval:round(100*(' + x + '))/100;d}}'


ajouter('P1-probleme-echelle-et-toboggan', modele(
    'Problème : l\'échelle et le toboggan', N_LONG, '3-061', 3,
    [variation(r'Une échelle de ${{lo}}$ m est posée contre un mur vertical. Elle fait un angle de'
               r' ${{a}}^\circ$ avec le sol horizontal.' + PAS_A_L_ECHELLE + FIG_ECHELLE
               + '\n\nArrondie au centimètre, la hauteur atteinte par l\'échelle est'
               ' $SH\\approx ?~\\unit{m}$.',
               [{'expectedAnswer': cent(P1_J0),
                 'expectedErrors': [
                     erreur(cent(P1_E0[0]), M_P1_COS, 'Cosinus au lieu du sinus'),
                     erreur(cent(P1_E0[1]), M_P1_DIV, 'Division au lieu de multiplication'),
                     erreur(cent(P1_E0[2]), M_RAD, 'Calculatrice en radians')]}],
               [r'Dans le triangle $PSH$ rectangle en $S$, $[SH]$ est le côté opposé à l\'angle'
                r' $\widehat{SPH}$ et $[PH]$ l\'hypoténuse : $\sin\widehat{SPH}=\dfrac{SH}{PH}$.',
                r'$SH={{lo}}\times\sin({{a}}^\circ)\approx' + PRIM + r'{' + cent(P1_J0)
                + r'~\unit{m}}$ (calculatrice en degrés).'],
               'La hauteur est-elle le côté adjacent ou le côté opposé à l\'angle marqué ?',
               [var('lo', '3..7'), var('a', '60..80')],
               distinctes([P1_J0] + P1_E0, '100')),
     variation(r'L\'échelle $[AB]$ d\'un toboggan est verticale et mesure ${{eval:hd/10;d}}$ m. La'
               r' glissière va du haut $A$ de l\'échelle jusqu\'au point $C$ du sol, et fait un'
               r' angle de ${{a}}^\circ$ avec le sol horizontal.' + PAS_A_L_ECHELLE + FIG_TOBOGGAN
               + '\n\nArrondie au centimètre, la longueur de la glissière est'
               ' $AC\\approx ?~\\unit{m}$.',
               [{'expectedAnswer': cent(P1_J1),
                 'expectedErrors': [
                     erreur(cent(P1_E1[0]), M_P1_COS_1, 'Cosinus au lieu du sinus'),
                     erreur(cent(P1_E1[1]), M_P1_MUL, 'Multiplication au lieu de division'),
                     erreur(cent(P1_E1[2]), M_RAD, 'Calculatrice en radians')]}],
               [r'Dans le triangle $ABC$ rectangle en $B$, $[AB]$ est le côté opposé à l\'angle'
                r' $\widehat{ACB}$ et $[AC]$ l\'hypoténuse : $\sin\widehat{ACB}=\dfrac{AB}{AC}$.',
                r'$AC=\dfrac{ {{eval:hd/10;d}} }{\sin({{a}}^\circ)}\approx' + PRIM + r'{'
                + cent(P1_J1) + r'~\unit{m}}$ (calculatrice en degrés).'],
               'La glissière est l\'hypoténuse : quel rapport relie l\'hypoténuse et le côté'
               ' opposé à l\'angle marqué ?',
               [var('hd', '15..35'), var('a', '25..45')],
               distinctes([P1_J1] + P1_E1, '100'))],
    [],  # specs ajoutées plus bas, calculées
    'Hauteur atteinte par une échelle (L × sin a), longueur d\'une glissière (h ÷ sin a), au'
    ' centimètre (erreurs : cosinus, × et ÷ échangés, radians)', delay=120))


# =============================================================================================
# E. Mesure d'un angle · Cours, 3-061 (calcul d'angles)
# =============================================================================================

VERSO_C4 = [
    r'On choisit le rapport qui relie les deux côtés connus à l\'angle : ici le côté adjacent $[AB]$'
    r' et l\'hypoténuse $[BC]$, donc le **cosinus**.',
    r'$$\cos\widehat{ABC}=\dfrac{AB}{BC}=\dfrac{3}{5}=0{,}6$$',
    r'On utilise la touche **inverse** $\cos^{-1}$ (souvent « seconde » ou « shift » puis $\cos$),'
    r' calculatrice en **degrés** : $\widehat{ABC}=\cos^{-1}(0{,}6)\approx53^\circ$.',
    r'De même, $\sin^{-1}$ donne l\'angle à partir de son sinus, $\tan^{-1}$ à partir de sa'
    r' tangente.',
    r'Les deux angles aigus d\'un triangle rectangle ont pour somme $90^\circ$ :'
    r' $\widehat{ACB}\approx90^\circ-53^\circ=37^\circ$.']
FIG_C4 = fig_abc(('B',))
ajouter('C4-cours-carte-angle-a-la-calculatrice', modele(
    'Carte : calculer un angle avec la calculatrice', N_ANG, '3-061', 1,
    [carte_v(r'Le triangle $ABC$ est rectangle en $A$, avec $AB=3$ cm et $BC=5$ cm. Comment'
             r' obtenir la mesure de l\'angle $\widehat{ABC}$ à la calculatrice ?' + FIG_C4,
             VERSO_C4, 'Quel rapport relie les deux côtés connus à l\'angle ?'),
     carte_v(r'Le triangle $ABC$ est rectangle en $A$, et $\cos\widehat{ABC}=0{,}6$. Quelle touche'
             r' donne $\widehat{ABC}$, et que vaut alors $\widehat{ACB}$ ?' + FIG_C4,
             VERSO_C4, 'On cherche l\'angle dont le cosinus vaut 0,6.')],
    [], 'Carte de cours : rapport des côtés connus, touches cos⁻¹, sin⁻¹, tan⁻¹ en degrés, somme des'
    ' angles aigus 90°', cours=True, carte=True))

# C5 — vrai ou faux
H_C5 = 'Le cosinus d\'un angle aigu est compris entre 0 et 1 ; les deux angles aigus d\'un triangle rectangle ont pour somme 90°.'
ajouter('C5-cours-vrai-faux-calcul-d-un-angle', modele(
    'Cours : vrai ou faux sur le calcul d\'un angle', N_ANG, '3-061', 1,
    [vrai_faux(r'Dans un triangle rectangle, si $\cos\widehat{B}=0{,}5$, alors'
               r' $\widehat{B}=60^\circ$.', True,
               [r'À la calculatrice, en degrés : $\cos^{-1}(0{,}5)=60^\circ$.',
                r'C\'est une valeur exacte : $\cos60^\circ=0{,}5$.'], H_C5),
     vrai_faux(r'Dans un triangle rectangle, un angle aigu peut avoir un cosinus égal à $1{,}2$.',
               False,
               [r'Le cosinus est le quotient du côté adjacent par l\'hypoténuse, le plus long côté :'
                r' il est toujours plus petit que $1$.',
                r'La calculatrice affiche d\'ailleurs une erreur pour $\cos^{-1}(1{,}2)$.'], H_C5),
     vrai_faux(r'Le triangle $ABC$ est rectangle en $A$ et $\widehat{ABC}=35^\circ$. Alors'
               r' $\widehat{ACB}=55^\circ$.', True,
               [r'La somme des angles d\'un triangle est $180^\circ$, et l\'angle droit en prend'
                r' $90^\circ$.',
                r'$\widehat{ACB}=90^\circ-35^\circ=55^\circ$.'], H_C5),
     vrai_faux(r'Plus un angle aigu est grand, plus son cosinus est grand.', False,
               [r'C\'est l\'inverse : $\cos30^\circ\approx0{,}87$ et $\cos60^\circ=0{,}5$.',
                r'Quand l\'angle grandit, le côté adjacent raccourcit par rapport à'
                r' l\'hypoténuse : le cosinus diminue.'], H_C5)],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, True) + specs_vf(3, False),
    'Vrai ou faux : cos B = 0,5 donne 60°, pas de cosinus 1,2, angles aigus complémentaires, le'
    ' cosinus diminue quand l\'angle grandit', cours=True, delay=30))


# =============================================================================================
# F. Mesure d'un angle · Méthodes, 3-061 (calcul d'angles)
# =============================================================================================

H_M5 = 'On connaît la valeur du rapport et on cherche l\'angle : il faut la touche qui fait le chemin inverse.'
ajouter('M5-methode-de-la-valeur-du-rapport-a-l-angle', modele(
    'Méthode : de la valeur du cosinus à l\'angle', N_ANG, '3-061', 2,
    [choix(r'Dans un triangle rectangle, on a trouvé $\cos\widehat{B}=0{,}6$. Pour obtenir la'
           r' mesure de $\widehat{B}$, on calcule :',
           r'$\cos^{-1}(0{,}6)$, calculatrice en degrés',
           [r'$\cos(0{,}6)$', r'$0{,}6\times90$', r'rien : $\widehat{B}=0{,}6^\circ$'],
           [r'On cherche l\'angle dont le cosinus vaut $0{,}6$ : c\'est la touche inverse, $'
            + PRIM + r'{\cos^{-1}(0{,}6)}\approx53^\circ$.',
            r'$\cos(0{,}6)$ est le cosinus d\'un angle de $0{,}6^\circ$ ; $0{,}6$ n\'est pas une'
            r' fraction de $90^\circ$, ni une mesure d\'angle.'], H_M5),
     choix(r'Dans un triangle rectangle, on a trouvé $\tan\widehat{B}=1{,}5$. Pour obtenir la'
           r' mesure de $\widehat{B}$, on calcule :',
           r'$\tan^{-1}(1{,}5)$, calculatrice en degrés',
           [r'$\tan(1{,}5)$', r'$\cos^{-1}(1{,}5)$', r'$1{,}5\times90$'],
           [r'On cherche l\'angle dont la tangente vaut $1{,}5$ : c\'est la touche inverse de la'
            r' tangente, $' + PRIM + r'{\tan^{-1}(1{,}5)}\approx56^\circ$.',
            r'$\tan(1{,}5)$ est la tangente d\'un angle de $1{,}5^\circ$ ; $\cos^{-1}$ ne va pas'
            r' avec une tangente (et un cosinus ne vaut jamais $1{,}5$).'], H_M5)],
    specs_choix(0, 'cos⁻¹(0,6)', ['cos(0,6)', '0,6 × 90', '0,6°'])
    + specs_choix(1, 'tan⁻¹(1,5)', ['tan(1,5)', 'cos⁻¹(1,5)', '1,5 × 90']),
    'Passer de la valeur du rapport à l\'angle : touche inverse en degrés (pièges : cos(0,6),'
    ' × 90, mauvaise touche)', cours=True, delay=45))

# M6 — étapes pour calculer un angle
ETAPES_M6 = [r'Par rapport à l\'angle $\widehat{ABC}$ : $[AB]$ est le côté adjacent et $[BC]$'
             r' l\'hypoténuse.',
             r'Le rapport qui les relie est le cosinus : $\cos\widehat{ABC}=\dfrac{AB}{BC}$.',
             r'$\cos\widehat{ABC}=\dfrac{3}{5}=0{,}6$.',
             r'Touche $\cos^{-1}$, calculatrice en degrés : $\widehat{ABC}\approx53^\circ$.']
ajouter('M6-methode-ranger-calculer-un-angle', modele(
    'Méthode : les étapes pour calculer un angle par la trigonométrie', N_ANG, '3-061', 2,
    [ranger(r'Le triangle $ABC$ est rectangle en $A$, $AB=3$ cm et $BC=5$ cm. On veut calculer'
            r' la mesure de l\'angle $\widehat{ABC}$. Remets les étapes dans l\'ordre.'
            + fig_abc(('B',)), ETAPES_M6,
            [r'On repère les côtés, on choisit le rapport, on calcule sa valeur.',
             r'La touche inverse donne l\'angle : $\widehat{ABC}\approx' + PRIM
             + r'{53^\circ}$.'],
            'La touche inverse vient en dernier : il faut d\'abord la valeur du rapport.')],
    specs_ranger(0, ORDRES['M6']) if ORDRES['M6'] else [],
    'Étapes à ranger : côtés repérés, rapport, sa valeur, touche inverse en degrés', cours=True,
    delay=60))


# =============================================================================================
# G. Mesure d'un angle · Problèmes, 3-061 (calcul d'angles)
# =============================================================================================

FIG_ROUTE = figure(
    'Triangle DKM rectangle en K : [DK] horizontal, [KM] vertical, [DM] la route ; angle en D'
    ' marqué.',
    ['D = point(1, 1, etiquette="bas-gauche")', 'K = point(9, 1, etiquette="bas-droite")',
     'M = point(9, 4.2, etiquette="haut-droite")',
     'segment(D, K, trait="tirets")', 'segment(K, M, trait="tirets")',
     'segment(D, M, couleur="gris", epaisseur=3)', 'texte(4.6, 3.3, "route")',
     'angle(D, K, M, marque="carre")', 'angle(K, D, M)'])
FIG_RAMPE = figure(
    'Triangle DKM rectangle en K : [DK] le sol horizontal, [KM] la hauteur, [DM] la rampe ; angle'
    ' en D marqué.',
    ['D = point(1, 1, etiquette="bas-gauche")', 'K = point(9, 1, etiquette="bas-droite")',
     'M = point(9, 3.2, etiquette="haut-droite")',
     'segment(D, K, couleur="marron")', 'segment(K, M, trait="tirets")',
     'segment(D, M, couleur="gris", epaisseur=3)', 'texte(4.6, 2.9, "rampe")',
     'angle(D, K, M, marque="carre")', 'angle(K, D, M)'])

DEG = '*180/\\pi'
# v0 : pente p % → angle = tan⁻¹(p/100)
P2_J0 = 'atan(p/100)' + DEG
P2_E0 = ['acos(p/100)' + DEG, 'p', 'atan(p/100)']
M_P2_COS = ('Le cosinus relie le côté adjacent et l\'hypoténuse ; on connaît ici les deux côtés de'
            ' l\'angle droit (la montée et la distance à l\'horizontale) : c\'est la **tangente**,'
            ' touche $\\tan^{-1}$.')
M_P2_P = ('Une pente de $p~\\%$ n\'est pas un angle de $p$ degrés : c\'est le rapport de la montée'
          ' par la distance horizontale, qu\'il faut passer par la touche $\\tan^{-1}$.')
# v1 : rampe de lo m qui monte de hc cm → angle = sin⁻¹(h/lo)
P2_J1 = 'asin(hc/(100*lo))' + DEG
P2_E1 = ['acos(hc/(100*lo))' + DEG, 'atan(hc/(100*lo))' + DEG, 'asin(hc/(100*lo))']
M_P2_COS_1 = ('Le cosinus relie le côté adjacent et l\'hypoténuse ; on connaît ici la hauteur, le'
              ' côté **opposé** à l\'angle, et la rampe, l\'hypoténuse : c\'est le **sinus**,'
              ' touche $\\sin^{-1}$.')
M_P2_TAN = ('La tangente relie les deux côtés de l\'angle droit ; la longueur de la rampe est'
            ' l\'hypoténuse : c\'est le **sinus**, touche $\\sin^{-1}$.')


def dixieme(x):
    return '{{eval:round(10*(' + x + '))/10;d}}'


OUI_NON = '\n\n```choix\nmelanger: non\n- Oui\n- Non\n```'
ajouter('P2-probleme-pente-et-rampe-d-acces', modele(
    'Problème : pente d\'une route et rampe d\'accès', N_ANG, '3-061', 3,
    [variation(r'Un panneau indique qu\'une route a une pente de ${{p}}~\%$ : elle monte de'
               r' ${{p}}$ m pour $100$ m parcourus à l\'horizontale.' + PAS_A_L_ECHELLE
               + FIG_ROUTE
               + '\n\nArrondi au dixième de degré, l\'angle de la route avec l\'horizontale est'
               ' $\\widehat{KDM}\\approx ?^{\\circ}$.',
               [{'expectedAnswer': dixieme(P2_J0),
                 'expectedErrors': [
                     erreur(dixieme(P2_E0[0]), M_P2_COS, 'cos⁻¹ au lieu de tan⁻¹'),
                     erreur(dixieme(P2_E0[1]), M_P2_P, 'Pourcentage pris pour l\'angle'),
                     erreur(dixieme(P2_E0[2]), M_RAD, 'Calculatrice en radians')]}],
               [r'Dans le triangle $DKM$ rectangle en $K$, $DK=100$ m et $KM={{p}}$ m sont les'
                r' deux côtés de l\'angle droit : $\tan\widehat{KDM}=\dfrac{KM}{DK}'
                r'=\dfrac{ {{p}} }{100}$.',
                r'Touche $\tan^{-1}$, en degrés : $\widehat{KDM}\approx' + PRIM + r'{'
                + dixieme(P2_J0) + r'^{\circ}}$.'],
               'La montée et la distance horizontale sont les deux côtés de l\'angle droit :'
               ' quel rapport les relie ?',
               [var('p', '4..20')],
               distinctes([P2_J0] + P2_E0, '10')),
     variation(r'Une rampe d\'accès pour fauteuil roulant mesure ${{lo}}$ m de long et permet de'
               r' monter de ${{eval:hc/100;d}}$ m. La norme demande que la rampe fasse un angle'
               r' d\'au plus $5^\circ$ avec l\'horizontale.' + PAS_A_L_ECHELLE + FIG_RAMPE
               + '\n\nArrondi au dixième de degré, l\'angle de la rampe avec l\'horizontale est'
               ' $\\widehat{KDM}\\approx ?^{\\circ}$.\n\nLa norme est-elle respectée ?' + OUI_NON,
               [{'expectedAnswer': dixieme(P2_J1),
                 'expectedErrors': [
                     erreur(dixieme(P2_E1[0]), M_P2_COS_1, 'cos⁻¹ au lieu de sin⁻¹'),
                     erreur(dixieme(P2_E1[1]), M_P2_TAN, 'tan⁻¹ au lieu de sin⁻¹'),
                     erreur(dixieme(P2_E1[2]), M_RAD, 'Calculatrice en radians')]},
                {'expectedAnswer': '{{if:ang<=5|0|1}}'}],
               [r'Dans le triangle $DKM$ rectangle en $K$, $[KM]$ est le côté opposé à l\'angle'
                r' $\widehat{KDM}$ et la rampe $[DM]$ l\'hypoténuse :'
                r' $\sin\widehat{KDM}=\dfrac{KM}{DM}=\dfrac{ {{eval:hc/100;d}} }{ {{lo}} }$.',
                r'Touche $\sin^{-1}$, en degrés : $\widehat{KDM}\approx' + PRIM + r'{'
                + dixieme(P2_J1) + r'^{\circ}}$.',
                r'{{if:ang<=5|L\'angle ne dépasse pas $5^\circ$ : la norme est $' + PRIM
                + r'{\text{respectée}}$.|L\'angle dépasse $5^\circ$ : la norme $' + PRIM
                + r'{\text{n\'est pas respectée}}$.}}'],
               'La longueur de la rampe est l\'hypoténuse du triangle : quel rapport la relie à la'
               ' hauteur ?',
               [var('lo', '5..12'), var('hc', '30..90'), var('ang', 'eval:' + P2_J1)],
               ['hc/(100*lo) >= 0.05', 'abs(ang - 5) >= 0.3']
               + distinctes([P2_J1] + P2_E1, '10'))],
    [],  # specs ajoutées plus bas, calculées
    'Angle d\'une route de pente p % (tan⁻¹) et d\'une rampe d\'accès (sin⁻¹), norme de 5° ;'
    ' erreurs : mauvaise touche inverse, pourcentage pris pour l\'angle, radians', delay=150))


# =============================================================================================
# Vérification des erreurs prévues sur TOUS les tirages, et specs calculées
# =============================================================================================

def d2r(x):
    return x * math.pi / 180


def passe(vals, n):
    """Les valeurs arrondies (n décimales) sont deux à deux différentes (conditions du modèle)."""
    r = [js_round(v * 10 ** n) for v in vals]
    return len(set(r)) == len(r)


# P1 v0
T = [{'lo': lo, 'a': a} for lo in range(3, 8) for a in range(60, 81)]
F0 = lambda t: t['lo'] * math.sin(d2r(t['a']))
G0 = [('cos', lambda t: t['lo'] * math.cos(d2r(t['a']))),
      ('div', lambda t: t['lo'] / math.sin(d2r(t['a']))),
      ('rad', lambda t: t['lo'] * math.sin(t['a']))]
T = [t for t in T if passe([F0(t)] + [g(t) for _, g in G0], 2)]
n0 = verifier('P1 v0', T, lambda t: arrondi(F0(t), 2), [(l, lambda t, g=g: arrondi(g(t), 2))
                                                       for l, g in G0])
# P1 v1
T1 = [{'hd': hd, 'a': a} for hd in range(15, 36) for a in range(25, 46)]
F1 = lambda t: t['hd'] / 10 / math.sin(d2r(t['a']))
G1 = [('cos', lambda t: t['hd'] / 10 / math.cos(d2r(t['a']))),
      ('mul', lambda t: t['hd'] / 10 * math.sin(d2r(t['a']))),
      ('rad', lambda t: t['hd'] / 10 / math.sin(t['a']))]
T1 = [t for t in T1 if passe([F1(t)] + [g(t) for _, g in G1], 2)]
n1 = verifier('P1 v1', T1, lambda t: arrondi(F1(t), 2), [(l, lambda t, g=g: arrondi(g(t), 2))
                                                        for l, g in G1])
print('P1 :', n0, 'et', n1, 'tirages vérifiés')

V0 = {'lo': 5, 'a': 70}
V1 = {'hd': 25, 'a': 30}
P1 = dict(MODELES)['P1-probleme-echelle-et-toboggan']
P1['testSpecs'] = [
    spec('v0 : échelle 5 m, 70°', 0, ecrit(arrondi(F0(V0), 2)), 'correct', V0),
    spec('Erreur : cosinus', 0, ecrit(arrondi(G0[0][1](V0), 2)), 'incorrect', V0, M_P1_COS),
    spec('Erreur : division', 0, ecrit(arrondi(G0[1][1](V0), 2)), 'incorrect', V0, M_P1_DIV),
    spec('Erreur : radians', 0, ecrit(arrondi(G0[2][1](V0), 2)), 'incorrect', V0, M_RAD),
    spec('v1 : toboggan 2,5 m, 30°', 1, ecrit(arrondi(F1(V1), 2)), 'correct', V1),
    spec('Erreur : cosinus', 1, ecrit(arrondi(G1[0][1](V1), 2)), 'incorrect', V1, M_P1_COS_1),
    spec('Erreur : multiplication', 1, ecrit(arrondi(G1[1][1](V1), 2)), 'incorrect', V1,
         M_P1_MUL),
    spec('Erreur : radians', 1, ecrit(arrondi(G1[2][1](V1), 2)), 'incorrect', V1, M_RAD)]

# P2 v0
D = 180 / math.pi
T = [{'p': p} for p in range(4, 21)]
F0 = lambda t: math.atan(t['p'] / 100) * D
G0 = [('cos', lambda t: math.acos(t['p'] / 100) * D), ('p', lambda t: t['p']),
      ('rad', lambda t: math.atan(t['p'] / 100))]
T = [t for t in T if passe([F0(t)] + [g(t) for _, g in G0], 1)]
n0 = verifier('P2 v0', T, lambda t: arrondi(F0(t), 1), [(l, lambda t, g=g: arrondi(g(t), 1))
                                                       for l, g in G0])
# P2 v1
T1 = [{'lo': lo, 'hc': hc} for lo in range(5, 13) for hc in range(30, 91)]
F1 = lambda t: math.asin(t['hc'] / (100 * t['lo'])) * D
G1 = [('cos', lambda t: math.acos(t['hc'] / (100 * t['lo'])) * D),
      ('tan', lambda t: math.atan(t['hc'] / (100 * t['lo'])) * D),
      ('rad', lambda t: math.asin(t['hc'] / (100 * t['lo'])))]
T1 = [t for t in T1 if t['hc'] / (100 * t['lo']) >= 0.05 and abs(F1(t) - 5) >= 0.3
      and passe([F1(t)] + [g(t) for _, g in G1], 1)]
n1 = verifier('P2 v1', T1, lambda t: arrondi(F1(t), 1), [(l, lambda t, g=g: arrondi(g(t), 1))
                                                        for l, g in G1])
oui = sum(1 for t in T1 if F1(t) <= 5)
print('P2 :', n0, 'et', n1, 'tirages vérifiés (v1 :', oui, 'norme respectée,', n1 - oui, 'non)')

W0 = {'p': 10}
P2 = dict(MODELES)['P2-probleme-pente-et-rampe-d-acces']
specs_p2 = [
    spec('v0 : pente 10 %', 0, ecrit(arrondi(F0(W0), 1)), 'correct', W0),
    spec('Erreur : cos⁻¹', 0, ecrit(arrondi(G0[0][1](W0), 1)), 'incorrect', W0, M_P2_COS),
    spec('Erreur : pourcentage pris pour l\'angle', 0, '10', 'incorrect', W0, M_P2_P),
    spec('Erreur : radians', 0, ecrit(arrondi(G0[2][1](W0), 1)), 'incorrect', W0, M_RAD)]
for W, choix_juste in (({'lo': 8, 'hc': 60}, '0'), ({'lo': 6, 'hc': 72}, '1')):
    W = dict(W, ang='%.6f' % F1(W))
    juste = ecrit(arrondi(F1(W), 1))
    desc = 'v1 : rampe ' + str(W['lo']) + ' m, ' + str(W['hc']) + ' cm'
    specs_p2 += [
        spec(desc, 1, [juste, choix_juste], 'correct', W),
        spec(desc + ', erreur : norme', 1, [juste, '1' if choix_juste == '0' else '0'],
             'incorrect', W),
        spec(desc + ', erreur : cos⁻¹', 1, [ecrit(arrondi(G1[0][1](W), 1)), choix_juste],
             'incorrect', W, M_P2_COS_1),
        spec(desc + ', erreur : radians', 1, [ecrit(arrondi(G1[2][1](W), 1)), choix_juste],
             'incorrect', W, M_RAD)]
    if arrondi(G1[1][1](W), 1) != arrondi(F1(W), 1):
        specs_p2.append(spec(desc + ', erreur : tan⁻¹', 1, [ecrit(arrondi(G1[1][1](W), 1)),
                                                           choix_juste], 'incorrect', W,
                             M_P2_TAN))
P2['testSpecs'] = specs_p2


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
