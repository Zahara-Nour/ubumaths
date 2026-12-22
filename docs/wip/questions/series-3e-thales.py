"""Écrit les 14 modèles neufs du chantier series-3e-thales (3e, « Calculer une longueur
inaccessible : le théorème de Thalès ») dans scripts/questions/3-series-thales/.

Phase 0 validée par David le 2026-12-13 : docs/archive/wip/series-3e-thales-progress.md, section
« Lot des modèles : phase 0 », groupes A à F.

Formes (comme le lot series-3e-puissances) :
- Cours : marqueur « question de cours » (`options.courseQuestion`) ; vrai/faux en `melanger: non`
  (Vrai = 0, Faux = 1). Les cartes à retourner sont des modèles à part (`courseCard`).
- Méthodes : choix simple de la démarche (bonne proposition écrite en premier, index 0), jamais de
  calcul, ou étapes à ranger (```ranger, `signe: aucun`, ordre affiché relevé par
  scripts/questions/ranger-attendus.ts).
- Application (A1) : choix.
- Problèmes : case avec unité, figure (bloc `figure`), trois erreurs prévues par case.
Un coup de pouce par variation, qui ne donne jamais la réponse.

Figures : celles de `16478dab` / `f55d07b0` (fenêtre 0 ; 10 ; 0 ; 6.6), à coordonnées fixes ;
les figures des problèmes ne sont pas à l'échelle (l'énoncé le dit).

Rangement = nœud du point (arbre en prod, 2026-12-13) : 3-022, 3-059, 3-060 → « calcul de
longueurs » ; 3-055 → « réciproque ».

Pièges : pas de variable `e` (Euler) ; messages d'erreurs prévues recopiés sous la forme que donne
`question:specs`.

Usage : python3 docs/wip/questions/series-3e-thales.py scripts/questions/3-series-thales
"""
import json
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


def vrai_faux(affirmation, vrai, steps, hint, variables=None, conditions=None):
    return {'statement': affirmation + VRAI_FAUX, 'variables': variables or [],
            'conditions': conditions or [],
            'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
            'hint': hint}


def ranger(enonce, etapes, steps, hint):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def variation(enonce, blanks, steps, hint, variables=None, conditions=None):
    return {'statement': enonce, 'variables': variables or [], 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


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


def figure(description, lignes):
    return ('\n\n```figure\nfenetre: 0 ; 10 ; 0 ; 6.6\ndescription: ' + description + '\n---\n'
            + '\n'.join(lignes) + '\n```')


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# Ordre affiché des étapes à ranger, relevé par ranger-attendus.ts (None = pas encore relevé)
ORDRES = {
    'M3': ['4', '0', '1', '2', '3'],
    'M6': ['4', '0', '1', '2', '3'],
}

N_LONG = 'Géométrie > Théorème de Thalès > calcul de longueurs'
N_REC = 'Géométrie > Théorème de Thalès > réciproque'
PRIM = r'\textcolor{{{color:primary.0}}}'
PAS_A_L_ECHELLE = ' La figure n\'est pas à l\'échelle.'

# Figures fixes (celles de 16478dab, rapport 0,6)
FIG_EMBOITES = figure(
    'Triangle ABC, M sur [AB], N sur [AC], segment [MN].',
    ['A = point(1, 1, etiquette="gauche")',
     'B = point(9, 1.6, etiquette="droite")',
     'C = point(6.2, 5.6, etiquette="haut")',
     'M = point(5.8, 1.36, etiquette="bas")',
     'N = point(4.12, 3.76, etiquette="haut-gauche")',
     'segment(A, B)', 'segment(A, C)', 'segment(B, C)', 'segment(M, N)'])
FIG_PAPILLON = figure(
    'Papillon : droites (BM) et (CN) sécantes en A, segments [BC] et [MN].',
    ['A = point(5, 3.3, etiquette="haut")',
     'B = point(9.2, 1.2, etiquette="bas")',
     'C = point(8.4, 5.8, etiquette="haut")',
     'M = point(2.48, 4.56, etiquette="haut")',
     'N = point(2.96, 1.8, etiquette="bas")',
     'segment(B, M)', 'segment(C, N)', 'segment(B, C)', 'segment(M, N)'])
# N au rapport 0,4 : (MN) n'est pas parallèle à (BC)
FIG_NON_PARALLELES = figure(
    'Triangle ABC, M sur [AB], N sur [AC], segment [MN] non parallèle à [BC].',
    ['A = point(1, 1, etiquette="gauche")',
     'B = point(9, 1.6, etiquette="droite")',
     'C = point(6.2, 5.6, etiquette="haut")',
     'M = point(5.8, 1.36, etiquette="bas")',
     'N = point(3.08, 2.84, etiquette="haut-gauche")',
     'segment(A, B)', 'segment(A, C)', 'segment(B, C)', 'segment(M, N)'])

EGALITE = r'\dfrac{AM}{AB}=\dfrac{AN}{AC}=\dfrac{MN}{BC}'


# =============================================================================================
# A. Configurations de Thalès · Cours, 3-022 et 3-059
# =============================================================================================

# C1 — carte « Le théorème de Thalès »
VERSO_C1 = [
    r'Si les droites $(BM)$ et $(CN)$ sont sécantes en $A$, et si les droites $(MN)$ et $(BC)$'
    r' sont **parallèles**, alors :',
    r'$$' + EGALITE + r'$$',
    r'Cela vaut pour les deux configurations : les **triangles emboîtés** ($M$ sur $[AB]$, $N$ sur'
    r' $[AC]$) et le **papillon** ($A$ entre $M$ et $B$, et entre $N$ et $C$).',
    r'Les longueurs du **petit triangle** $AMN$ vont au numérateur, celles du grand triangle $ABC$'
    r' au dénominateur, en gardant le même ordre dans les trois rapports.']
ajouter('C1-cours-carte-theoreme-de-thales', modele(
    'Cours : énoncer le théorème de Thalès', N_LONG, '3-022', 1,
    [carte_v('Les droites $(MN)$ et $(BC)$ sont parallèles. Que dit le théorème de Thalès pour'
             ' ces triangles emboîtés ?' + FIG_EMBOITES, VERSO_C1,
             'Les trois rapports comparent le petit triangle au grand.'),
     carte_v('Les droites $(MN)$ et $(BC)$ sont parallèles. Que dit le théorème de Thalès pour'
             ' ce papillon ?' + FIG_PAPILLON, VERSO_C1,
             'Les trois rapports comparent le petit triangle au grand.')],
    [], 'Carte de cours : hypothèses et égalité de Thalès, triangles emboîtés et papillon, petit'
    ' triangle au numérateur', cours=True, carte=True))

# C2 — vrai ou faux sur l'égalité
H_C2 = 'Il faut deux droites sécantes en $A$ et deux droites parallèles ; les rapports comparent le petit triangle $AMN$ au grand $ABC$.'
ajouter('C2-cours-vrai-faux-egalite-de-thales', modele(
    'Cours : vrai ou faux sur l\'égalité de Thalès', N_LONG, '3-059', 1,
    [vrai_faux(r'Sur la figure, $M$ est sur $[AB]$ et $N$ est sur $[AC]$, et on ne sait rien de'
               r' plus. Alors $\dfrac{AM}{AB}=\dfrac{AN}{AC}$.' + FIG_NON_PARALLELES, False,
               [r'Le théorème de Thalès demande que les droites $(MN)$ et $(BC)$ soient'
                r' **parallèles**.',
                r'Ici on ne le sait pas (et elles ne le sont pas) : on ne peut rien écrire.'], H_C2),
     vrai_faux(r'Sur la figure, les droites $(MN)$ et $(BC)$ sont parallèles. Alors'
               r' $\dfrac{AM}{MB}=\dfrac{MN}{BC}$.' + FIG_EMBOITES, False,
               [r'Le théorème compare les côtés du petit triangle $AMN$ à ceux du grand triangle'
                r' $ABC$ : c\'est $AB$ qu\'il faut, pas $MB$.',
                r'$\dfrac{AM}{AB}=\dfrac{MN}{BC}$ ; $MB$ n\'est pas un côté du triangle $ABC$.'],
               H_C2),
     vrai_faux(r'Sur la figure, les points $M$, $A$, $B$ sont alignés dans cet ordre, ainsi que'
               r' $N$, $A$, $C$, et les droites $(MN)$ et $(BC)$ sont parallèles. Alors $'
               + EGALITE + r'$.' + FIG_PAPILLON, True,
               [r'Les droites $(BM)$ et $(CN)$ sont sécantes en $A$ et $(MN)$ est parallèle à'
                r' $(BC)$ : le théorème de Thalès s\'applique.',
                r'Il vaut aussi pour le papillon, quand $A$ est entre $M$ et $B$.'], H_C2),
     vrai_faux(r'Sur la figure, les droites $(MN)$ et $(BC)$ sont parallèles. Alors $'
               + EGALITE + r'$.' + FIG_EMBOITES, True,
               [r'Les droites $(BM)$ et $(CN)$ sont sécantes en $A$ et $(MN)$ est parallèle à'
                r' $(BC)$ : le théorème de Thalès s\'applique.',
                r'Le troisième rapport $\dfrac{MN}{BC}$ compare les côtés parallèles.'], H_C2)],
    specs_vf(0, False) + specs_vf(1, False) + specs_vf(2, True) + specs_vf(3, True),
    'Vrai ou faux : sans parallèles pas d\'égalité, AM/MB ≠ MN/BC, le papillon, le rapport MN/BC',
    cours=True, delay=30))


# =============================================================================================
# B. Calculer une longueur · Méthodes, 3-060 (M4 : 3-022)
# =============================================================================================

# M1 — quelle égalité
H_M1 = 'Garde le rapport qui contient la longueur cherchée, et un rapport dont tu connais les deux longueurs.'


def m1(connu, cherche, bonne, autres, steps):
    return choix(r'Les droites $(MN)$ et $(BC)$ sont parallèles. On connaît ' + connu
                 + r' ; on cherche ' + cherche + r'. Quelle égalité faut-il écrire ?'
                 + FIG_EMBOITES, bonne, autres, steps, H_M1)


ajouter('M1-methode-quelle-egalite-ecrire', modele(
    'Méthode : choisir l\'égalité de Thalès qui donne la longueur cherchée', N_LONG, '3-060', 2,
    [m1(r'$AM$, $AB$ et $BC$', r'$MN$', r'$\dfrac{AM}{AB}=\dfrac{MN}{BC}$',
        [r'$\dfrac{AM}{AB}=\dfrac{AN}{AC}$', r'$\dfrac{AM}{MB}=\dfrac{MN}{BC}$',
         r'$\dfrac{AB}{AM}=\dfrac{MN}{BC}$'],
        [r'$MN$ est dans le rapport $\dfrac{MN}{BC}$ ; on connaît les deux longueurs du rapport'
         r' $\dfrac{AM}{AB}$.',
         r'On écrit $' + PRIM + r'{\dfrac{AM}{AB}=\dfrac{MN}{BC}}$, petit triangle en haut,'
         r' grand triangle en bas des deux côtés.']),
     m1(r'$AM$, $AB$ et $AC$', r'$AN$', r'$\dfrac{AM}{AB}=\dfrac{AN}{AC}$',
        [r'$\dfrac{AM}{AB}=\dfrac{MN}{BC}$', r'$\dfrac{AM}{MB}=\dfrac{AN}{AC}$',
         r'$\dfrac{AB}{AM}=\dfrac{AN}{AC}$'],
        [r'$AN$ est dans le rapport $\dfrac{AN}{AC}$ ; on connaît les deux longueurs du rapport'
         r' $\dfrac{AM}{AB}$.',
         r'On écrit $' + PRIM + r'{\dfrac{AM}{AB}=\dfrac{AN}{AC}}$.']),
     m1(r'$AM$, $AN$ et $AC$', r'$AB$', r'$\dfrac{AM}{AB}=\dfrac{AN}{AC}$',
        [r'$\dfrac{AM}{AB}=\dfrac{MN}{BC}$', r'$\dfrac{AB}{AM}=\dfrac{AN}{AC}$',
         r'$\dfrac{AM}{MB}=\dfrac{AN}{AC}$'],
        [r'$AB$ est dans le rapport $\dfrac{AM}{AB}$ ; on connaît les deux longueurs du rapport'
         r' $\dfrac{AN}{AC}$.',
         r'On écrit $' + PRIM + r'{\dfrac{AM}{AB}=\dfrac{AN}{AC}}$.'])],
    specs_choix(0, 'AM/AB = MN/BC', ['sans MN', 'MB au lieu de AB', 'rapport renversé'])
    + specs_choix(1, 'AM/AB = AN/AC', ['sans AN', 'MB au lieu de AB', 'rapport renversé'])
    + specs_choix(2, 'AM/AB = AN/AC', ['sans AB', 'rapport renversé', 'MB au lieu de AB']),
    'Choisir l\'égalité : le rapport de la longueur cherchée et un rapport connu (pièges : MB au'
    ' lieu de AB, rapport renversé)', cours=True, delay=45))

# M2 — AB à calculer d'abord
H_M2 = 'Les rapports de Thalès utilisent $AB$, un côté du grand triangle.'
ajouter('M2-methode-calculer-ab-d-abord', modele(
    'Méthode : la longueur AB n\'est pas donnée, par quoi commencer', N_LONG, '3-060', 2,
    [choix(r'Les droites $(MN)$ et $(BC)$ sont parallèles. On connaît $AM$, $MB$ et $BC$, et on'
           r' cherche $MN$. Par quoi commencer ?' + FIG_EMBOITES,
           r'calculer $AB=AM+MB$',
           [r'écrire $\dfrac{AM}{MB}=\dfrac{MN}{BC}$', r'calculer $AB=MB-AM$',
            r'rien : le théorème de Thalès ne s\'applique pas'],
           [r'$M$ est sur $[AB]$ : $AB=AM+MB$.',
            r'On calcule $' + PRIM + r'{AB}$ avant d\'écrire'
            r' $\dfrac{AM}{AB}=\dfrac{MN}{BC}$.'], H_M2),
     choix(r'Les points $M$, $A$, $B$ sont alignés dans cet ordre, ainsi que $N$, $A$, $C$, et'
           r' les droites $(MN)$ et $(BC)$ sont parallèles. On connaît $AM$, $BM$ et $BC$, et on'
           r' cherche $MN$. Par quoi commencer ?' + FIG_PAPILLON,
           r'calculer $AB=BM-AM$',
           [r'écrire $\dfrac{AM}{BM}=\dfrac{MN}{BC}$', r'calculer $AB=AM+BM$',
            r'rien : le théorème de Thalès ne s\'applique pas'],
           [r'$A$ est entre $M$ et $B$ : $BM=AM+AB$, donc $AB=BM-AM$.',
            r'On calcule $' + PRIM + r'{AB}$ avant d\'écrire'
            r' $\dfrac{AM}{AB}=\dfrac{MN}{BC}$.'], H_M2)],
    specs_choix(0, 'AB = AM + MB', ['MB au lieu de AB', 'différence', 'ne s\'applique pas'])
    + specs_choix(1, 'AB = BM − AM', ['BM au lieu de AB', 'somme', 'ne s\'applique pas']),
    'AB non donnée : la calculer d\'abord, AM + MB (emboîtés) ou BM − AM (papillon)', cours=True,
    delay=45))

# M3 — étapes à ranger
ETAPES_M3 = [r'Les droites $(BM)$ et $(CN)$ sont sécantes en $A$, et $(MN)$ est parallèle à $(BC)$.',
             r'D\'après le théorème de Thalès : $' + EGALITE + r'$.',
             r'On remplace par les longueurs connues : $\dfrac{3}{5}=\dfrac{MN}{7}$.',
             r'Produit en croix : $MN=\dfrac{3\times7}{5}$.',
             r'Conclusion : $MN=4{,}2$ cm.']
ajouter('M3-methode-ranger-calcul-de-mn', modele(
    'Méthode : calculer une longueur avec Thalès, étape par étape', N_LONG, '3-060', 2,
    [ranger(r'Les droites $(MN)$ et $(BC)$ sont parallèles, $AM=3$ cm, $AB=5$ cm et $BC=7$ cm.'
            r' On veut calculer $MN$. Remets les étapes dans l\'ordre.', ETAPES_M3,
            [r'On écrit d\'abord les hypothèses, puis l\'égalité de Thalès.',
             r'On remplace, on fait le produit en croix et on conclut : $MN=' + PRIM
             + r'{4{,}2}$ cm.'],
            'Une démonstration commence toujours par ce que l\'on sait.')],
    specs_ranger(0, ORDRES['M3']) if ORDRES['M3'] else [],
    'Étapes à ranger : hypothèses, égalité, remplacer, produit en croix, conclure', cours=True,
    delay=60))

# M4 — que faut-il savoir
H_M4 = 'Relis les hypothèses du théorème de Thalès.'
ajouter('M4-methode-hypotheses-de-thales', modele(
    'Méthode : ce qu\'il faut savoir avant d\'écrire l\'égalité de Thalès', N_LONG, '3-022', 2,
    [choix(r'Sur la figure, $M$ est sur $[AB]$ et $N$ est sur $[AC]$. Avant d\'écrire l\'égalité'
           r' de Thalès, que faut-il savoir ?' + FIG_EMBOITES,
           r'que les droites $(MN)$ et $(BC)$ sont parallèles',
           [r'que le triangle $ABC$ est rectangle',
            r'que $M$ et $N$ sont les milieux de $[AB]$ et $[AC]$',
            r'que $AM=AN$'],
           [r'Le théorème demande deux droites sécantes en $A$ (ici $(AB)$ et $(AC)$) et deux'
            r' droites **parallèles**.',
            r'Il faut donc savoir que $' + PRIM + r'{(MN)\parallel(BC)}$ ; le triangle n\'a pas'
            r' besoin d\'être rectangle.'],
           H_M4)],
    specs_choix(0, 'parallèles', ['rectangle', 'milieux', 'AM = AN']),
    'Hypothèse à vérifier avant Thalès : les droites parallèles (pièges : triangle rectangle,'
    ' milieux, AM = AN)', cours=True, delay=30))


# =============================================================================================
# C. Calculer une longueur · Problèmes, 3-060
# =============================================================================================

def arr(x):
    """Valeur arrondie au centième, écrite avec la virgule."""
    return '{{eval:round(100*(' + x + '))/100;d}}'


def toutes_distinctes(exprs):
    """Conditions : les valeurs arrondies au centième sont deux à deux différentes."""
    out = []
    for i in range(len(exprs)):
        for j in range(i + 1, len(exprs)):
            out.append('round(100*(' + exprs[i] + ')) != round(100*(' + exprs[j] + '))')
    return out


# P1 — hauteur par l'ombre
FIG_OMBRE = figure(
    'Sol (AD) ; bâton [BC] et arbre [DE] verticaux ; rayon de soleil (AE) passant par C.',
    ['A = point(0.6, 1, etiquette="bas")',
     'B = point(3.4, 1, etiquette="bas")',
     'D = point(9, 1, etiquette="bas")',
     'C = point(3.4, 2.53, etiquette="haut-gauche")',
     'E = point(9, 5.6, etiquette="haut")',
     'segment(A, D)', 'segment(A, E)', 'segment(B, C)', 'segment(D, E)',
     'angle(A, B, C, marque="carre")', 'angle(A, D, E, marque="carre")'])
M_P1_RENV = ('Tu as renversé le rapport : DE est la hauteur du grand objet, elle est plus grande'
             ' que celle du bâton.')
M_P1_ADD = ('Dans une configuration de Thalès, les longueurs sont proportionnelles : on les'
            ' multiplie par un même rapport, on n\'ajoute pas la même différence.')
M_P1_DIV = 'Tu as oublié de diviser par AB, l\'ombre du bâton.'
P1_JUSTE_0 = 'hb*d/(10*b)'
P1_ERR_0 = ['hb*b/(10*d)', 'hb/10+d-b', 'hb*d/10']
P1_JUSTE_1 = 'h*d/s'
P1_ERR_1 = ['h*s/d', 'h+d-s', 'h*d']
ajouter('P1-probleme-hauteur-par-l-ombre', modele(
    'Problème : mesurer une hauteur grâce à son ombre', N_LONG, '3-060', 3,
    [variation(r'Pour mesurer la hauteur d\'un arbre, Lina plante un bâton vertical de'
               r' ${{eval:hb/10;d}}$ m, de façon que le bout de son ombre soit au même endroit $A$'
               r' que le bout de l\'ombre de l\'arbre. L\'ombre du bâton mesure $AB={{b}}$ m et'
               r' celle de l\'arbre $AD={{d}}$ m. Le bâton et l\'arbre sont verticaux.'
               + PAS_A_L_ECHELLE + FIG_OMBRE + '\n\nQuelle est la hauteur $DE$ de l\'arbre ?'
               '\n\n$DE=?~\\unit{m}$',
               [{'expectedAnswer': '{{eval:' + P1_JUSTE_0 + ';d}}',
                 'expectedErrors': [
                     erreur(arr(P1_ERR_0[0]), M_P1_RENV, 'Rapport renversé'),
                     erreur(arr(P1_ERR_0[1]), M_P1_ADD, 'Même différence ajoutée'),
                     erreur(arr(P1_ERR_0[2]), M_P1_DIV, 'Division oubliée')]}],
               [r'Le bâton et l\'arbre sont verticaux, donc $(BC)$ et $(DE)$ sont parallèles ;'
                r' les droites $(BD)$ et $(CE)$ sont sécantes en $A$. D\'après le théorème de'
                r' Thalès : $\dfrac{AB}{AD}=\dfrac{BC}{DE}$.',
                r'$\dfrac{ {{b}} }{ {{d}} }=\dfrac{ {{eval:hb/10;d}} }{DE}$, donc'
                r' $DE=\dfrac{ {{eval:hb/10;d}}\times{{d}} }{ {{b}} }=' + PRIM
                + r'{ {{eval:' + P1_JUSTE_0 + r';d}} }$ m.'],
               'Le bâton et l\'arbre sont-ils parallèles ? Cherche le petit et le grand triangle.',
               [var('hb', '10..20'), var('b', '2..4'), var('d', '8..20')],
               ['b < d', 'round(100*(' + P1_JUSTE_0 + ')) == 100*(' + P1_JUSTE_0 + ')']
               + toutes_distinctes([P1_JUSTE_0] + P1_ERR_0)),
     variation(r'Selon la légende, Thalès a mesuré la hauteur de la pyramide de Khéops avec un'
               r' bâton vertical de ${{h}}$ m, planté de façon que le bout de son ombre soit au même'
               r' endroit $A$ que le bout de l\'ombre de la pyramide. L\'ombre du bâton mesure'
               r' $AB={{s}}$ m, et la distance du bout des ombres au centre $D$ de la base de la'
               r' pyramide est $AD={{d}}$ m.' + PAS_A_L_ECHELLE + FIG_OMBRE
               + '\n\nQuelle est la hauteur $DE$ de la pyramide ?\n\n$DE=?~\\unit{m}$',
               [{'expectedAnswer': '{{eval:' + P1_JUSTE_1 + ';d}}',
                 'expectedErrors': [
                     erreur(arr(P1_ERR_1[0]), M_P1_RENV, 'Rapport renversé'),
                     erreur(arr(P1_ERR_1[1]), M_P1_ADD, 'Même différence ajoutée'),
                     erreur(arr(P1_ERR_1[2]), M_P1_DIV, 'Division oubliée')]}],
               [r'Le bâton et la hauteur de la pyramide sont verticaux, donc $(BC)$ et $(DE)$ sont'
                r' parallèles ; les droites $(BD)$ et $(CE)$ sont sécantes en $A$. D\'après le'
                r' théorème de Thalès : $\dfrac{AB}{AD}=\dfrac{BC}{DE}$.',
                r'$\dfrac{ {{s}} }{ {{d}} }=\dfrac{ {{h}} }{DE}$, donc'
                r' $DE=\dfrac{ {{h}}\times{{d}} }{ {{s}} }=' + PRIM
                + r'{ {{eval:' + P1_JUSTE_1 + r';d}} }$ m.'],
               'Le bâton et la hauteur de la pyramide sont-ils parallèles ?',
               [var('h', '1..2'), var('s', '2..4'), var('d', '180..260')],
               ['h < s', 'round(10*(' + P1_JUSTE_1 + ')) == 10*(' + P1_JUSTE_1 + ')',
                P1_JUSTE_1 + ' >= 120', P1_JUSTE_1 + ' <= 170']
               + toutes_distinctes([P1_JUSTE_1] + P1_ERR_1))],
    [spec('v0 : bâton 1,5 m, ombres 3 m et 12 m', 0, '6', 'correct',
          {'hb': 15, 'b': 3, 'd': 12}),
     spec('Erreur : rapport renversé', 0, '0{,}38', 'incorrect', {'hb': 15, 'b': 3, 'd': 12},
          M_P1_RENV),
     spec('Erreur : même différence ajoutée', 0, '10{,}5', 'incorrect',
          {'hb': 15, 'b': 3, 'd': 12}, M_P1_ADD),
     spec('Erreur : division oubliée', 0, '18', 'incorrect', {'hb': 15, 'b': 3, 'd': 12},
          M_P1_DIV),
     spec('v1 : bâton 2 m, ombre 3 m, AD = 219 m', 1, '146', 'correct',
          {'h': 2, 's': 3, 'd': 219}),
     spec('Erreur : rapport renversé', 1, '0{,}03', 'incorrect', {'h': 2, 's': 3, 'd': 219},
          M_P1_RENV),
     spec('Erreur : même différence ajoutée', 1, '218', 'incorrect', {'h': 2, 's': 3, 'd': 219},
          M_P1_ADD),
     spec('Erreur : division oubliée', 1, '438', 'incorrect', {'h': 2, 's': 3, 'd': 219},
          M_P1_DIV)],
    'Hauteur d\'un arbre ou de la pyramide de Khéops par l\'ombre d\'un bâton (erreurs : rapport'
    ' renversé, différence ajoutée, division oubliée)', delay=120))

# P2 — largeur d'une rivière (papillon)
FIG_RIVIERE = figure(
    'Rivière entre deux rives horizontales ; O, C, N sur la rive du bas ; B sur l\'autre rive,'
    ' en face de O ; M derrière O ; segments [BM], [CN], [BC], [MN].',
    ['R1 = point(0.2, 3, visible=faux)', 'R2 = point(9.8, 3, visible=faux)',
     'R3 = point(0.2, 5.6, visible=faux)', 'R4 = point(9.8, 5.6, visible=faux)',
     'segment(R1, R2)', 'segment(R3, R4)',
     'texte(1.2, 4.3, "rivière")',
     'O = point(4, 3, etiquette="bas-droite")',
     'B = point(4, 5.6, etiquette="haut")',
     'M = point(4, 1.2, etiquette="bas")',
     'C = point(9, 3, etiquette="bas")',
     'N = point(0.54, 3, etiquette="haut")',
     'segment(B, M)', 'segment(B, C)', 'segment(M, N)'])
M_P2_RENV = ('Tu as renversé le rapport : OB est un côté du grand triangle OBC, il est plus long'
             ' que OM.')
M_P2_ADD = M_P1_ADD
M_P2_DIV = 'Tu as oublié de diviser par ON.'
M_P2_CN = 'ON n\'est pas donnée : les piquets C et N sont de part et d\'autre de O, donc ON = CN − OC.'
P2_JUSTE_0 = 'om*oc/on'
P2_ERR_0 = ['om*on/oc', 'om+oc-on', 'om*oc']
P2_JUSTE_1 = 'om*oc/(cn-oc)'
P2_ERR_1 = ['om*oc/cn', 'om*(cn-oc)/oc', 'om*oc']
ENONCE_P2 = (r'Pour mesurer la largeur $OB$ d\'une rivière, Malo repère un arbre $B$ sur l\'autre'
             r' rive, plante un piquet $O$ en face sur sa rive, puis un piquet $C$ et un piquet $N$'
             r' sur sa rive, de part et d\'autre de $O$. Il recule ensuite jusqu\'au point $M$,'
             r' aligné avec $B$ et $O$, d\'où il voit le piquet $N$ dans une direction parallèle à'
             r' $(BC)$ : les droites $(MN)$ et $(BC)$ sont parallèles. ')
ajouter('P2-probleme-largeur-d-une-riviere', modele(
    'Problème : mesurer la largeur d\'une rivière avec Thalès', N_LONG, '3-060', 3,
    [variation(ENONCE_P2 + r'Il mesure $OC={{oc}}$ m, $ON={{on}}$ m et $OM={{om}}$ m.'
               + PAS_A_L_ECHELLE + FIG_RIVIERE
               + '\n\nQuelle est la largeur $OB$ de la rivière ?\n\n$OB=?~\\unit{m}$',
               [{'expectedAnswer': '{{eval:' + P2_JUSTE_0 + ';d}}',
                 'expectedErrors': [
                     erreur(arr(P2_ERR_0[0]), M_P2_RENV, 'Rapport renversé'),
                     erreur(arr(P2_ERR_0[1]), M_P2_ADD, 'Même différence ajoutée'),
                     erreur(arr(P2_ERR_0[2]), M_P2_DIV, 'Division oubliée')]}],
               [r'Les droites $(BM)$ et $(CN)$ sont sécantes en $O$ et $(MN)$ est parallèle à'
                r' $(BC)$. D\'après le théorème de Thalès : $\dfrac{OM}{OB}=\dfrac{ON}{OC}$.',
                r'$\dfrac{ {{om}} }{OB}=\dfrac{ {{on}} }{ {{oc}} }$, donc'
                r' $OB=\dfrac{ {{om}}\times{{oc}} }{ {{on}} }=' + PRIM
                + r'{ {{eval:' + P2_JUSTE_0 + r';d}} }$ m.'],
               'C\'est un papillon : cherche les deux triangles opposés par le sommet $O$.',
               [var('oc', '20..40'), var('on', '4..10'), var('om', '3..8')],
               ['on/oc <= 0.5', 'round(10*(' + P2_JUSTE_0 + ')) == 10*(' + P2_JUSTE_0 + ')']
               + toutes_distinctes([P2_JUSTE_0] + P2_ERR_0)),
     variation(ENONCE_P2 + r'Il mesure $OC={{oc}}$ m, $OM={{om}}$ m, et la distance entre les'
               r' deux piquets : $CN={{cn}}$ m.' + PAS_A_L_ECHELLE + FIG_RIVIERE
               + '\n\nQuelle est la largeur $OB$ de la rivière ?\n\n$OB=?~\\unit{m}$',
               [{'expectedAnswer': '{{eval:' + P2_JUSTE_1 + ';d}}',
                 'expectedErrors': [
                     erreur(arr(P2_ERR_1[0]), M_P2_CN, 'CN au lieu de ON'),
                     erreur(arr(P2_ERR_1[1]), M_P2_RENV, 'Rapport renversé'),
                     erreur(arr(P2_ERR_1[2]), M_P2_DIV, 'Division oubliée')]}],
               [r'$O$ est entre $C$ et $N$ : $ON=CN-OC={{cn}}-{{oc}}={{eval:cn-oc}}$ m.',
                r'Les droites $(BM)$ et $(CN)$ sont sécantes en $O$ et $(MN)$ est parallèle à'
                r' $(BC)$. D\'après le théorème de Thalès : $\dfrac{OM}{OB}=\dfrac{ON}{OC}$.',
                r'$OB=\dfrac{ {{om}}\times{{oc}} }{ {{eval:cn-oc}} }=' + PRIM
                + r'{ {{eval:' + P2_JUSTE_1 + r';d}} }$ m.'],
               'Commence par calculer $ON$.',
               [var('oc', '20..40'), var('cn', '24..50'), var('om', '3..8')],
               ['cn > oc', '(cn-oc)/oc <= 0.5',
                'round(10*(' + P2_JUSTE_1 + ')) == 10*(' + P2_JUSTE_1 + ')']
               + toutes_distinctes([P2_JUSTE_1] + P2_ERR_1))],
    [spec('v0 : OC = 30, ON = 6, OM = 4', 0, '20', 'correct', {'oc': 30, 'on': 6, 'om': 4}),
     spec('Erreur : rapport renversé', 0, '0{,}8', 'incorrect', {'oc': 30, 'on': 6, 'om': 4},
          M_P2_RENV),
     spec('Erreur : même différence ajoutée', 0, '28', 'incorrect', {'oc': 30, 'on': 6, 'om': 4},
          M_P2_ADD),
     spec('Erreur : division oubliée', 0, '120', 'incorrect', {'oc': 30, 'on': 6, 'om': 4},
          M_P2_DIV),
     spec('v1 : OC = 30, CN = 36, OM = 4', 1, '20', 'correct', {'oc': 30, 'cn': 36, 'om': 4}),
     spec('Erreur : CN au lieu de ON', 1, '3{,}33', 'incorrect', {'oc': 30, 'cn': 36, 'om': 4},
          M_P2_CN),
     spec('Erreur : rapport renversé', 1, '0{,}8', 'incorrect', {'oc': 30, 'cn': 36, 'om': 4},
          M_P2_RENV),
     spec('Erreur : division oubliée', 1, '120', 'incorrect', {'oc': 30, 'cn': 36, 'om': 4},
          M_P2_DIV)],
    'Largeur d\'une rivière, configuration en papillon ; v1 : ON à calculer d\'abord (erreurs :'
    ' rapport renversé, CN au lieu de ON, division oubliée)', delay=120))

# P3 — charpente, toboggan : la longueur donnée est MB (ou NC)
FIG_CHARPENTE = figure(
    'Ferme de charpente : triangle ABC, entrait [BC] horizontal, M sur [AB], N sur [AC], barre'
    ' [MN] parallèle à [BC].',
    ['A = point(5, 5.8, etiquette="haut")',
     'B = point(1, 1, etiquette="bas")',
     'C = point(9, 1, etiquette="bas")',
     'M = point(2.6, 2.92, etiquette="gauche")',
     'N = point(7.4, 2.92, etiquette="droite")',
     'segment(A, B)', 'segment(A, C)', 'segment(B, C)', 'segment(M, N)'])
FIG_TOBOGGAN = figure(
    'Toboggan : échelle [AB] verticale, sol [BC], glissière [AC], barre [MN] parallèle au sol,'
    ' M sur [AB], N sur [AC].',
    ['A = point(2, 5.8, etiquette="haut")',
     'B = point(2, 1, etiquette="bas")',
     'C = point(9.4, 1, etiquette="bas")',
     'M = point(2, 3.16, etiquette="gauche")',
     'N = point(6.07, 3.16, etiquette="haut-droite")',
     'segment(A, B)', 'segment(A, C)', 'segment(B, C)', 'segment(M, N)',
     'angle(A, B, C, marque="carre")'])
M_P3_MB = ('MB n\'est pas un côté du grand triangle : calcule d\'abord AB = AM + MB.')
M_P3_NC = ('NC n\'est pas un côté du grand triangle : calcule d\'abord AC = AN + NC.')
M_P3_RENV = ('Tu as renversé le rapport : MN est un côté du petit triangle, elle est plus courte'
             ' que BC.')
M_P3_MAUV = ('Le petit triangle est AMN : c\'est AM qu\'il faut au numérateur, pas MB.')
M_P3_MAUV_N = ('Le petit triangle est AMN : c\'est AN qu\'il faut au numérateur, pas NC.')
P3_JUSTE_0 = 'bc*am/(am+mb)'
P3_ERR_0 = ['bc*am/mb', 'bc*(am+mb)/am', 'bc*mb/(am+mb)']
P3_JUSTE_1 = 'bc*an/(an+nc)'
P3_ERR_1 = ['bc*an/nc', 'bc*(an+nc)/an', 'bc*nc/(an+nc)']
ajouter('P3-probleme-charpente-et-toboggan', modele(
    'Problème : une barre parallèle, charpente et toboggan', N_LONG, '3-060', 3,
    [variation(r'Une ferme de charpente a la forme d\'un triangle $ABC$. Une barre $[MN]$, avec'
               r' $M$ sur $[AB]$ et $N$ sur $[AC]$, est parallèle à la poutre $[BC]$. On mesure'
               r' $AM={{am}}$ m, $MB={{mb}}$ m et $BC={{bc}}$ m.' + PAS_A_L_ECHELLE
               + FIG_CHARPENTE + '\n\nQuelle est la longueur de la barre $MN$ ?'
               '\n\n$MN=?~\\unit{m}$',
               [{'expectedAnswer': '{{eval:' + P3_JUSTE_0 + ';d}}',
                 'expectedErrors': [
                     erreur(arr(P3_ERR_0[0]), M_P3_MB, 'MB au lieu de AB'),
                     erreur(arr(P3_ERR_0[1]), M_P3_RENV, 'Rapport renversé'),
                     erreur(arr(P3_ERR_0[2]), M_P3_MAUV, 'MB au numérateur')]}],
               [r'$M$ est sur $[AB]$ : $AB=AM+MB={{am}}+{{mb}}={{eval:am+mb}}$ m.',
                r'Les droites $(BM)$ et $(CN)$ sont sécantes en $A$ et $(MN)$ est parallèle à'
                r' $(BC)$. D\'après le théorème de Thalès : $\dfrac{AM}{AB}=\dfrac{MN}{BC}$.',
                r'$MN=\dfrac{ {{am}}\times{{bc}} }{ {{eval:am+mb}} }=' + PRIM
                + r'{ {{eval:' + P3_JUSTE_0 + r';d}} }$ m.'],
               'Quelle longueur du grand triangle n\'est pas donnée ?',
               [var('am', '2..5'), var('mb', '1..4'), var('bc', '6..14')],
               ['round(100*(' + P3_JUSTE_0 + ')) == 100*(' + P3_JUSTE_0 + ')']
               + toutes_distinctes([P3_JUSTE_0] + P3_ERR_0)),
     variation(r'Sur ce toboggan, l\'échelle $[AB]$ est verticale et la glissière va de $A$ à $C$,'
               r' au sol. Une barre de renfort $[MN]$, avec $M$ sur $[AB]$ et $N$ sur $[AC]$, est'
               r' parallèle au sol $(BC)$. On mesure $AN={{an}}$ m, $NC={{nc}}$ m et'
               r' $BC={{bc}}$ m.' + PAS_A_L_ECHELLE + FIG_TOBOGGAN
               + '\n\nQuelle est la longueur de la barre $MN$ ?\n\n$MN=?~\\unit{m}$',
               [{'expectedAnswer': '{{eval:' + P3_JUSTE_1 + ';d}}',
                 'expectedErrors': [
                     erreur(arr(P3_ERR_1[0]), M_P3_NC, 'NC au lieu de AC'),
                     erreur(arr(P3_ERR_1[1]), M_P3_RENV, 'Rapport renversé'),
                     erreur(arr(P3_ERR_1[2]), M_P3_MAUV_N, 'NC au numérateur')]}],
               [r'$N$ est sur $[AC]$ : $AC=AN+NC={{an}}+{{nc}}={{eval:an+nc}}$ m.',
                r'Les droites $(BM)$ et $(CN)$ sont sécantes en $A$ et $(MN)$ est parallèle à'
                r' $(BC)$. D\'après le théorème de Thalès : $\dfrac{AN}{AC}=\dfrac{MN}{BC}$.',
                r'$MN=\dfrac{ {{an}}\times{{bc}} }{ {{eval:an+nc}} }=' + PRIM
                + r'{ {{eval:' + P3_JUSTE_1 + r';d}} }$ m.'],
               'Quelle longueur du grand triangle n\'est pas donnée ?',
               [var('an', '1..3'), var('nc', '1..3'), var('bc', '3..6')],
               ['round(100*(' + P3_JUSTE_1 + ')) == 100*(' + P3_JUSTE_1 + ')']
               + toutes_distinctes([P3_JUSTE_1] + P3_ERR_1))],
    [spec('v0 : AM = 3, MB = 2, BC = 10', 0, '6', 'correct', {'am': 3, 'mb': 2, 'bc': 10}),
     spec('Erreur : MB au lieu de AB', 0, '15', 'incorrect', {'am': 3, 'mb': 2, 'bc': 10},
          M_P3_MB),
     spec('Erreur : rapport renversé', 0, '16{,}67', 'incorrect', {'am': 3, 'mb': 2, 'bc': 10},
          M_P3_RENV),
     spec('Erreur : MB au numérateur', 0, '4', 'incorrect', {'am': 3, 'mb': 2, 'bc': 10},
          M_P3_MAUV),
     spec('v1 : AN = 3, NC = 1, BC = 4', 1, '3', 'correct', {'an': 3, 'nc': 1, 'bc': 4}),
     spec('Erreur : NC au lieu de AC', 1, '12', 'incorrect', {'an': 3, 'nc': 1, 'bc': 4},
          M_P3_NC),
     spec('Erreur : rapport renversé', 1, '5{,}33', 'incorrect', {'an': 3, 'nc': 1, 'bc': 4},
          M_P3_RENV),
     spec('Erreur : NC au numérateur', 1, '1', 'incorrect', {'an': 3, 'nc': 1, 'bc': 4},
          M_P3_MAUV_N)],
    'Barre parallèle d\'une charpente ou d\'un toboggan, la longueur donnée est MB ou NC'
    ' (erreurs : MB pris pour AB, rapport renversé, MB au numérateur)', delay=120))


# =============================================================================================
# D. Réciproque et contraposée · Cours, 3-055
# =============================================================================================

VERSO_C3 = [
    r'**Réciproque** : si les points $A$, $M$, $B$ et $A$, $N$, $C$ sont alignés **dans le même'
    r' ordre**, et si $\dfrac{AM}{AB}=\dfrac{AN}{AC}$, alors les droites $(MN)$ et $(BC)$ sont'
    r' **parallèles**.',
    r'**Contraposée** : si $\dfrac{AM}{AB}\neq\dfrac{AN}{AC}$, alors les droites $(MN)$ et $(BC)$'
    r' ne sont **pas parallèles**.',
    r'Le théorème sert à **calculer une longueur** ; la réciproque à **prouver** que deux droites'
    r' sont parallèles ; la contraposée à prouver qu\'elles ne le sont pas.',
    r'Pour comparer deux quotients, on compare les **produits en croix** (ou on calcule les'
    r' quotients exactement).']
ajouter('C3-cours-carte-reciproque-et-contraposee', modele(
    'Cours : réciproque et contraposée du théorème de Thalès', N_REC, '3-055', 1,
    [carte_v('Énonce la réciproque du théorème de Thalès. À quoi sert-elle ?' + FIG_EMBOITES,
             VERSO_C3, 'Que veut-on démontrer avec une réciproque ?'),
     carte_v('Énonce la contraposée du théorème de Thalès. Que permet-elle de prouver ?'
             + FIG_EMBOITES, VERSO_C3, 'Que se passe-t-il quand les rapports sont différents ?')],
    [], 'Carte de cours : énoncés de la réciproque et de la contraposée, ordre des points, à quoi'
    ' sert chacune', cours=True, carte=True))

# C4 — vrai ou faux
H_C4 = 'Le théorème calcule une longueur, la réciproque prouve un parallélisme, la contraposée un non-parallélisme.'
ajouter('C4-cours-vrai-faux-reciproque', modele(
    'Cours : vrai ou faux sur la réciproque et la contraposée de Thalès', N_REC, '3-055', 1,
    [vrai_faux(r'Si $A$, $M$, $B$ et $A$, $N$, $C$ sont alignés dans le même ordre et si'
               r' $\dfrac{AM}{AB}=\dfrac{AN}{AC}$, alors les droites $(MN)$ et $(BC)$ sont'
               r' parallèles.', True,
               [r'C\'est la **réciproque** du théorème de Thalès.',
                r'Elle sert à prouver que deux droites sont parallèles.'], H_C4),
     vrai_faux(r'Si $\dfrac{AM}{AB}\neq\dfrac{AN}{AC}$, alors les droites $(MN)$ et $(BC)$ ne sont'
               r' pas parallèles.', True,
               [r'C\'est la **contraposée** du théorème de Thalès : si les droites étaient'
                r' parallèles, les rapports seraient égaux.',
                r'Elle sert à prouver que deux droites ne sont pas parallèles.'], H_C4),
     vrai_faux(r'La réciproque du théorème de Thalès sert à calculer une longueur.', False,
               [r'C\'est le **théorème** de Thalès qui sert à calculer une longueur.',
                r'La réciproque sert à prouver que deux droites sont **parallèles**.'], H_C4),
     vrai_faux(r'Pour appliquer la réciproque du théorème de Thalès, l\'ordre des points sur les'
               r' deux droites ne compte pas : il suffit que $\dfrac{AM}{AB}=\dfrac{AN}{AC}$.',
               False,
               [r'Les points $A$, $M$, $B$ et $A$, $N$, $C$ doivent être alignés **dans le même'
                r' ordre**.',
                r'Si $M$ est sur $[AB]$ et $N$ de l\'autre côté de $A$, les rapports peuvent être'
                r' égaux sans que les droites soient parallèles.'], H_C4)],
    specs_vf(0, True) + specs_vf(1, True) + specs_vf(2, False) + specs_vf(3, False),
    'Vrai ou faux : énoncés de la réciproque et de la contraposée, à quoi sert la réciproque,'
    ' l\'ordre des points compte', cours=True, delay=30))


# =============================================================================================
# E. Réciproque et contraposée · Méthodes, 3-055
# =============================================================================================

P_REC = 'la réciproque du théorème de Thalès'
P_THM = 'le théorème de Thalès'
P_CON = 'la contraposée du théorème de Thalès'
P_PYT = 'le théorème de Pythagore'
H_M5 = 'Demande-toi ce que l\'on veut obtenir : une longueur, un parallélisme ou un non-parallélisme ?'
ajouter('M5-methode-quelle-propriete-de-thales', modele(
    'Méthode : théorème, réciproque ou contraposée de Thalès', N_REC, '3-055', 2,
    [choix(r'Les points $A$, $M$, $B$ et $A$, $N$, $C$ sont alignés dans le même ordre. On connaît'
           r' $AM$, $AB$, $AN$ et $AC$, et on veut démontrer que les droites $(MN)$ et $(BC)$ sont'
           r' parallèles. Quelle propriété utiliser ?', P_REC, [P_THM, P_CON, P_PYT],
           [r'On veut **prouver un parallélisme** à partir de rapports : c\'est la réciproque.',
            r'Le théorème, lui, demande de savoir déjà que les droites sont parallèles.'], H_M5),
     choix(r'Les points $A$, $M$, $B$ et $A$, $N$, $C$ sont alignés dans le même ordre, et on a'
           r' trouvé $\dfrac{AM}{AB}\neq\dfrac{AN}{AC}$. On veut démontrer que les droites $(MN)$'
           r' et $(BC)$ ne sont pas parallèles. Quelle propriété utiliser ?', P_CON,
           [P_REC, P_THM, P_PYT],
           [r'On veut **prouver que les droites ne sont pas parallèles** : c\'est la'
            r' contraposée.',
            r'Si elles étaient parallèles, les rapports seraient égaux d\'après le théorème.'],
           H_M5),
     choix(r'Les droites $(BM)$ et $(CN)$ sont sécantes en $A$ et les droites $(MN)$ et $(BC)$'
           r' sont parallèles. On connaît $AM$, $AB$ et $BC$, et on veut calculer $MN$. Quelle'
           r' propriété utiliser ?', P_THM, [P_REC, P_CON, P_PYT],
           [r'On sait que les droites sont parallèles et on veut **une longueur** : c\'est le'
            r' théorème.',
            r'$\dfrac{AM}{AB}=\dfrac{MN}{BC}$ donne $MN$.'], H_M5)],
    specs_choix(0, 'réciproque', ['théorème', 'contraposée', 'Pythagore'])
    + specs_choix(1, 'contraposée', ['réciproque', 'théorème', 'Pythagore'])
    + specs_choix(2, 'théorème', ['réciproque', 'contraposée', 'Pythagore']),
    'Choisir : réciproque (parallèles), contraposée (non parallèles), théorème (longueur) ; piège'
    ' Pythagore', cours=True, delay=45))

# M6 — étapes à ranger
ETAPES_M6 = [r'On écrit les deux rapports : $\dfrac{AM}{AB}=\dfrac{3}{7{,}5}$ et'
             r' $\dfrac{AN}{AC}=\dfrac{2}{5}$.',
             r'On les calcule : $\dfrac{AM}{AB}=0{,}4$ et $\dfrac{AN}{AC}=0{,}4$.',
             r'Les deux rapports sont égaux.',
             r'De plus, les points $A$, $M$, $B$ et $A$, $N$, $C$ sont alignés dans le même ordre.',
             r'D\'après la réciproque du théorème de Thalès, les droites $(MN)$ et $(BC)$ sont'
             r' parallèles.']
ajouter('M6-methode-ranger-prouver-parallelisme', modele(
    'Méthode : prouver que deux droites sont parallèles avec Thalès, étape par étape', N_REC,
    '3-055', 2,
    [ranger(r'$M$ est sur $[AB]$ et $N$ sur $[AC]$, avec $AM=3$ cm, $AB=7{,}5$ cm, $AN=2$ cm et'
            r' $AC=5$ cm. On veut prouver que les droites $(MN)$ et $(BC)$ sont parallèles.'
            r' Remets les étapes dans l\'ordre.', ETAPES_M6,
            [r'On compare d\'abord les deux rapports, puis on vérifie l\'ordre des points.',
             r'La réciproque du théorème de Thalès conclut : $' + PRIM
             + r'{(MN)\parallel(BC)}$.'],
            'On ne peut conclure qu\'à la fin : commence par les rapports.')],
    specs_ranger(0, ORDRES['M6']) if ORDRES['M6'] else [],
    'Étapes à ranger : écrire les rapports, les calculer, égaux, ordre des points, réciproque',
    cours=True, delay=60))

# M7 — comparer deux quotients
H_M7 = 'Deux quotients $\\dfrac{a}{b}$ et $\\dfrac{c}{d}$ sont égaux quand $a\\times d=b\\times c$.'
ajouter('M7-methode-comparer-deux-rapports', modele(
    'Méthode : comparer deux rapports de longueurs', N_REC, '3-055', 2,
    [choix(r'Pour appliquer la réciproque du théorème de Thalès, on doit savoir si'
           r' $\dfrac{3}{7}$ et $\dfrac{4{,}5}{10{,}5}$ sont égaux. Comment faire ?',
           r'comparer les produits en croix $3\times10{,}5$ et $7\times4{,}5$',
           [r'arrondir les deux quotients au dixième et comparer les arrondis',
            r'comparer les numérateurs $3$ et $4{,}5$',
            r'comparer les différences $7-3$ et $10{,}5-4{,}5$'],
           [r'$3\times10{,}5=31{,}5$ et $7\times4{,}5=31{,}5$ : les produits en croix sont égaux.',
            r'Donc $' + PRIM + r'{\dfrac{3}{7}=\dfrac{4{,}5}{10{,}5}}$. Des arrondis égaux ne'
            r' prouvent pas que deux quotients sont égaux.'], H_M7)],
    specs_choix(0, 'produits en croix', ['arrondis', 'numérateurs', 'différences']),
    'Comparer deux quotients par les produits en croix (pièges : arrondis, numérateurs,'
    ' différences)', cours=True, delay=45))


# =============================================================================================
# F. Réciproque et contraposée · Application, 3-055
# =============================================================================================

FIG_A1_0 = figure(
    'M sur [AB] ; N, A, C alignés dans cet ordre ; segments [NC], [AB], [BC], [MN].',
    ['A = point(3, 3, etiquette="haut")',
     'B = point(9, 1.5, etiquette="droite")',
     'C = point(8, 5.8, etiquette="haut")',
     'M = point(6, 2.25, etiquette="bas")',
     'N = point(0.5, 1.6, etiquette="gauche")',
     'segment(A, B)', 'segment(N, C)', 'segment(B, C)', 'segment(M, N)'])
FIG_A1_1 = figure(
    'M, A, B alignés dans cet ordre ; N sur [AC] ; segments [MB], [AC], [BC], [MN].',
    ['A = point(3.5, 3, etiquette="bas")',
     'B = point(9, 1.5, etiquette="droite")',
     'C = point(8, 5.8, etiquette="haut")',
     'M = point(0.75, 3.75, etiquette="gauche")',
     'N = point(5.75, 4.4, etiquette="haut")',
     'segment(M, B)', 'segment(A, C)', 'segment(B, C)', 'segment(M, N)'])
R_NON = r'Non : les points ne sont pas alignés dans le même ordre, la réciproque ne s\'applique pas'
R_OUI_REC = r'Oui, d\'après la réciproque du théorème de Thalès'
R_NON_CON = r'Non, d\'après la contraposée du théorème de Thalès'
R_OUI_THM = r'Oui, d\'après le théorème de Thalès'
H_A1 = 'Regarde où sont $M$ et $N$ par rapport au point $A$.'
ajouter('A1-reciproque-ordre-des-points', modele(
    'Réciproque de Thalès : des rapports égaux, mais l\'ordre des points', N_REC, '3-055', 2,
    [choix(r'$M$ est sur $[AB]$, et les points $N$, $A$, $C$ sont alignés dans cet ordre. On a'
           r' $AM=3$ cm, $AB=6$ cm, $AN=2{,}5$ cm et $AC=5$ cm. Les droites $(MN)$ et $(BC)$'
           r' sont-elles parallèles ?' + FIG_A1_0, R_NON, [R_OUI_REC, R_NON_CON, R_OUI_THM],
           [r'$\dfrac{AM}{AB}=\dfrac{3}{6}=0{,}5$ et $\dfrac{AN}{AC}=\dfrac{2{,}5}{5}=0{,}5$ : les'
            r' rapports sont égaux, la contraposée ne s\'applique pas.',
            r'Mais $M$ est du côté de $B$ et $N$ de l\'autre côté de $A$ : les points ne sont pas'
            r' dans le même ordre. La réciproque **ne s\'applique pas**, et la figure montre que $(MN)$ et $(BC)$ ne sont pas parallèles.'], H_A1),
     choix(r'Les points $M$, $A$, $B$ sont alignés dans cet ordre, et $N$ est sur $[AC]$. On a'
           r' $AM=2{,}75$ cm, $AB=5{,}5$ cm, $AN=2{,}5$ cm et $AC=5$ cm. Les droites $(MN)$ et'
           r' $(BC)$ sont-elles parallèles ?' + FIG_A1_1, R_NON, [R_OUI_REC, R_NON_CON, R_OUI_THM],
           [r'$\dfrac{AM}{AB}=\dfrac{2{,}75}{5{,}5}=0{,}5$ et $\dfrac{AN}{AC}=\dfrac{2{,}5}{5}=0{,}5$'
            r' : les rapports sont égaux, la contraposée ne s\'applique pas.',
            r'Mais $M$ est de l\'autre côté de $A$ et $N$ du côté de $C$ : les points ne sont pas'
            r' dans le même ordre. La réciproque **ne s\'applique pas**, et la figure montre que'
            r' $(MN)$ et $(BC)$ ne sont pas parallèles.'], H_A1)],
    specs_choix(0, 'non, ordre', ['oui réciproque', 'non contraposée', 'oui théorème'])
    + specs_choix(1, 'non, ordre', ['oui réciproque', 'non contraposée', 'oui théorème']),
    'Rapports égaux mais points dans un ordre différent : la réciproque ne s\'applique pas'
    ' (pièges : réciproque, contraposée, théorème)', delay=60))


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
