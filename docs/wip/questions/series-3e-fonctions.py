"""Écrit les 11 modèles neufs du chantier series-3e-fonctions (3e, « Décrire une dépendance : la
notion de fonction ») dans scripts/questions/3-series-fonctions/.

Phase 0 validée par David le 2026-12-13 : docs/wip/series-3e-fonctions-progress.md, section
« Lot des modèles : phase 0 », groupes A à F.

Formes (comme le lot series-3e-calcul-litteral) :
- Cours : marqueur « question de cours » (`options.courseQuestion`) ; vrai/faux en `melanger: non`
  (Vrai = 0, Faux = 1). Les cartes à retourner sont des modèles à part (`courseCard`).
- Méthodes : choix simple de la démarche (bonne proposition écrite en premier, index 0), jamais de
  calcul, ou étapes à ranger (```ranger, `signe: aucun`, ordre affiché relevé par
  scripts/questions/ranger-attendus.ts).
- Cases : nombre ou ensemble (`answerKind: intervalles`), trois erreurs prévues par case.
Un coup de pouce par variation, qui ne donne jamais la réponse.

Rangement = nœud du point (arbre en prod, 2026-12-13) : 3-039 → « Généralités sur les fonctions » ;
3-040 → « images et antécédents » ; 3-050 → « blocs personnalisés ».

Pièges : pas de variable `e` (Euler) ; messages d'erreurs prévues recopiés sous la forme que donne
`question:specs` (REECRITURES) ; `\\'` des chaînes brutes retiré à l'écriture (`sans_barre`) ;
tableau de valeurs long écrit en vertical (petit téléphone).

Usage : python3 docs/wip/questions/series-3e-fonctions.py scripts/questions/3-series-fonctions
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
PRIM = r'\textcolor{{{color:primary.0}}}'

# Le message est réécrit à la résolution (couvrir-un-niveau.md § 5) : la spec le nomme sous sa
# forme réécrite ; le modèle garde l'écriture lisible. Les plus longues d'abord.
REECRITURES = [('$A(x)$', '$A \\left( x \\right)$')]


def rw(texte):
    for avant, apres in REECRITURES:
        texte = texte.replace(avant, apres)
    return texte


def spec(desc, vi, answers, status, variables=None, message=None, violations=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = rw(message)
    if violations:
        expected['constraintViolations'] = violations
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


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


def choix(enonce, bonne, autres, steps, hint):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps}, 'hint': hint}


def vrai_faux(affirmation, vrai, steps, hint):
    return {'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
            'hint': hint}


def ranger(enonce, etapes, steps, hint):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None, ensemble=False):
    c = {'expectedAnswer': attendue}
    if ensemble:
        c = {'answerKind': 'intervalles', **c}
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def variation(enonce, blanks, steps, hint):
    return {'statement': enonce, 'variables': [], 'conditions': [], 'blanks': blanks,
            'correction': {'steps': steps}, 'hint': hint}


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


def specs_cases(vi, justes, i, erreurs):
    """Une spec `incorrect` par erreur prévue de la case i ; `justes` = réponses justes de toutes
    les cases ; erreurs = liste de `erreur(…)`."""
    out = []
    for e in erreurs:
        reponses = list(justes)
        reponses[i] = e['answer']
        out.append(spec('Erreur : ' + e['label'], vi, reponses, 'incorrect',
                        message=e['message']))
    return out


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# Ordre affiché des étapes à ranger, relevé par ranger-attendus.ts (None = pas encore relevé)
ORDRES = {
    'M2': [['3', '0', '1', '2'], ['3', '0', '1', '2']],
}

N_IMG = 'Fonctions > Généralités sur les fonctions > images et antécédents'
N_GEN = 'Fonctions > Généralités sur les fonctions'
N_BLOC = 'Algorithmique > Variables et instructions > blocs personnalisés'


def c(contenu):
    return PRIM + '{' + contenu + '}'


# =============================================================================================
# A. Image et antécédent · Cours (3-040)
# =============================================================================================

ajouter('C1-cours-carte-image-et-antecedents', modele(
    'Cours : image et antécédents par une fonction', N_IMG, '3-040', 1,
    [carte_v('Qu\'est-ce qu\'une **fonction** ? Que signifient **image** et **antécédent** ?',
             [r'Une **fonction** $f$ associe à chaque nombre $x$ **un seul** nombre, noté $f(x)$.'
              r' On écrit $f : x \mapsto f(x)$.',
              r'$f(x)$ est l\'**image** de $x$ par $f$.',
              r'Si $f(a)=b$, on dit que $a$ est **un antécédent** de $b$ par $f$.',
              r'Un nombre a **une seule image**, mais il peut avoir **zéro, un ou plusieurs'
              r' antécédents**.',
              r'Exemple : avec $f(x)=x^2$, $f(3)=9$ et $f(-3)=9$ : $9$ a deux antécédents,'
              r' $3$ et $-3$.'],
             'L\'image se calcule à partir de $x$ ; l\'antécédent, on le cherche à partir du'
             ' résultat.')],
    [], 'Carte de cours : fonction, notation f : x ↦ f(x), image, antécédent ; une seule image,'
    ' 0, 1 ou plusieurs antécédents', cours=True, carte=True))

H_C2 = ('Retiens : « $f(a)=b$ » se lit « l\'image de $a$ est $b$ » et « $a$ est un antécédent de'
        ' $b$ ».')
ajouter('C2-cours-vrai-faux-image-et-antecedents', modele(
    'Cours : vrai ou faux sur image et antécédents', N_IMG, '3-040', 1,
    [vrai_faux('Par une fonction, un nombre peut avoir deux images.', False,
               [r'Une fonction associe à chaque nombre **une seule** image.',
                r'C\'est un antécédent qui peut être partagé : deux nombres peuvent avoir la'
                r' même image.'], H_C2),
     vrai_faux('Par une fonction, un nombre peut avoir plusieurs antécédents.', True,
               [r'Plusieurs nombres peuvent avoir la même image.',
                r'Exemple : avec $f(x)=x^2$, $f(2)=f(-2)=4$ : $4$ a deux antécédents.'], H_C2),
     vrai_faux(r'$f(3)=7$ signifie que $3$ est l\'image de $7$ par $f$.', False,
               [r'$f(3)=7$ signifie que $7$ est l\'image de $3$.',
                r'Et $3$ est un antécédent de $7$.'], H_C2),
     vrai_faux(r'Si $g(x)=2x+5$, l\'image de $0$ par $g$ est $5$.', True,
               [r'$g(0)=2\times 0+5=5$.',
                r'L\'image de $0$ est donc $5$.'], H_C2)],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, False) + specs_vf(3, True),
    'Vrai ou faux : deux images (faux), plusieurs antécédents (vrai), f(3) = 7 lu à l\'envers,'
    ' image de 0 par 2x + 5', cours=True))


# =============================================================================================
# B. Avec une formule · Méthodes (3-040, 3-039)
# =============================================================================================

H_M1 = ('Image : on part de $x$ et on calcule. Antécédent : on connaît le résultat, on cherche'
        ' $x$.')
R_ANT = r'Résoudre l\'équation $3x-2=4$'
R_IMG = r'Calculer $f(4)=3\times 4-2$'
R_ZERO = r'Résoudre l\'équation $3x-2=0$'
R_COEF = r'Lire le nombre $3$ devant $x$'
ENONCE_M1 = r'On considère la fonction $f$ définie par $f(x)=3x-2$.' + '\n\n'
ajouter('M1-methode-image-ou-antecedent', modele(
    'Méthode : image ou antécédent, quel calcul ?', N_IMG, '3-040', 1,
    [choix(ENONCE_M1 + r'On cherche l\'**antécédent** de $4$. Que faut-il faire ?',
           R_ANT, [R_IMG, R_ZERO, R_COEF],
           [r'Un antécédent de $4$ est un nombre $x$ tel que $f(x)=4$.',
            r'On résout donc l\'équation $3x-2=4$.'], H_M1),
     choix(ENONCE_M1 + r'On cherche l\'**image** de $4$. Que faut-il faire ?',
           R_IMG, [R_ANT, R_ZERO, R_COEF],
           [r'L\'image de $4$ est $f(4)$ : on remplace $x$ par $4$ dans la formule.',
            r'On calcule $f(4)=3\times 4-2$.'], H_M1),
     choix(ENONCE_M1 + r'On cherche le nombre qui a pour **image** $4$. Que faut-il faire ?',
           R_ANT, [R_IMG, R_ZERO, R_COEF],
           [r'Le nombre qui a pour image $4$ est un antécédent de $4$ : $f(x)=4$.',
            r'On résout donc l\'équation $3x-2=4$.'], H_M1)],
    specs_choix(0, 'résoudre f(x) = 4', ['calculer f(4)', 'résoudre f(x) = 0', 'coefficient'])
    + specs_choix(1, 'calculer f(4)', ['résoudre f(x) = 4', 'résoudre f(x) = 0', 'coefficient'])
    + specs_choix(2, 'résoudre f(x) = 4', ['calculer f(4)', 'résoudre f(x) = 0', 'coefficient']),
    'Choisir la démarche sans calculer : antécédent → résoudre f(x) = k, image → calculer f(k)'
    ' (pièges : l\'autre démarche, f(x) = 0, le coefficient)'))

H_M2 = ('Le nombre négatif s\'écrit entre parenthèses ; puis les priorités : les carrés, les'
        ' produits, et la somme en dernier.')


def m2(enonce, etapes, steps):
    return ranger(enonce + '\n\nRange les étapes dans l\'ordre.', etapes, steps, H_M2)


ajouter('M2-methode-calculer-une-image-etapes', modele(
    'Méthode : calculer une image, les étapes', N_GEN, '3-039', 1,
    [m2(r'On veut calculer l\'image de $-3$ par la fonction $f$ définie par $f(x)=2x^2-x$.',
        [r'Remplacer $x$ par $(-3)$ : $f(-3)=2\times(-3)^2-(-3)$',
         r'Calculer le carré : $(-3)^2=9$',
         r'Calculer le produit : $2\times 9=18$',
         r'Calculer la somme : $18-(-3)=18+3=21$'],
        [r'On remplace $x$ par $-3$, **entre parenthèses** : $f(-3)=2\times(-3)^2-(-3)$.',
         r'Le carré d\'abord : $(-3)^2=9$ ; puis le produit : $2\times 9=18$.',
         r'Enfin la somme : $f(-3)=18+3=' + c('21') + r'$.']),
     m2(r'On veut calculer l\'image de $-2$ par la fonction $f$ définie par $f(x)=3x^2+2x$.',
        [r'Remplacer $x$ par $(-2)$ : $f(-2)=3\times(-2)^2+2\times(-2)$',
         r'Calculer le carré : $(-2)^2=4$',
         r'Calculer les produits : $3\times 4=12$ et $2\times(-2)=-4$',
         r'Calculer la somme : $12+(-4)=8$'],
        [r'On remplace $x$ par $-2$, **entre parenthèses** : $f(-2)=3\times(-2)^2+2\times(-2)$.',
         r'Le carré d\'abord : $(-2)^2=4$ ; puis les produits : $12$ et $-4$.',
         r'Enfin la somme : $f(-2)=12-4=' + c('8') + r'$.'])],
    [],  # specs posées après le relevé de l'ordre affiché (ORDRES)
    'Ranger les étapes du calcul de f(−3) pour 2x² − x, de f(−2) pour 3x² + 2x : remplacer entre'
    ' parenthèses, carré, produits, somme', delay=60))


# =============================================================================================
# C. Avec un tableau de valeurs · Méthode (3-039)
# =============================================================================================

TABLEAU_M3 = ('Voici un tableau de valeurs d\'une fonction $f$ :\n\n'
              r'$\begin{array}{|l|c|c|c|c|c|c|} x & -2 & -1 & 0 & 1 & 2 & 3 \\'
              r' f(x) & 7 & 2 & -1 & 2 & 7 & 14 \end{array}$' + '\n\n')
H_M3 = 'La première ligne donne les nombres $x$, la seconde leurs images $f(x)$.'
ajouter('M3-methode-lire-dans-un-tableau-de-valeurs', modele(
    'Méthode : lire une image ou des antécédents dans un tableau de valeurs', N_GEN, '3-039', 1,
    [choix(TABLEAU_M3 + r'Comment lire l\'**image** de $2$ ?',
           r'Chercher $2$ dans la ligne de $x$ et lire le nombre en dessous',
           [r'Chercher $2$ dans la ligne de $f(x)$ et lire le nombre au-dessus',
            r'Chercher $2$ dans la ligne de $f(x)$ et lire le premier nombre au-dessus seulement',
            'On ne peut pas le savoir sans la formule de $f$'],
           [r'L\'image de $2$ est $f(2)$ : on cherche $2$ dans la ligne de $x$.',
            r'On lit en dessous : $f(2)=7$.'], H_M3),
     choix(TABLEAU_M3 + r'Comment lire les **antécédents** de $2$ ?',
           r'Chercher $2$ dans la ligne de $f(x)$ et lire **tous** les nombres au-dessus',
           [r'Chercher $2$ dans la ligne de $x$ et lire le nombre en dessous',
            r'Chercher $2$ dans la ligne de $f(x)$ et lire le premier nombre au-dessus seulement',
            'On ne peut pas le savoir sans la formule de $f$'],
           [r'Les antécédents de $2$ sont les nombres $x$ tels que $f(x)=2$ : on cherche $2$ dans'
            r' la ligne de $f(x)$.',
            r'Il apparaît deux fois : $-1$ et $1$ sont deux antécédents de $2$.'], H_M3)],
    specs_choix(0, 'ligne de x', ['ligne inversée', 'premier seulement', 'impossible'])
    + specs_choix(1, 'ligne de f(x), tous', ['ligne inversée', 'premier seulement', 'impossible']),
    'Où lire dans un tableau de valeurs : l\'image (ligne de x), les antécédents (ligne de f(x),'
    ' tous) ; pièges : ligne inversée, un seul antécédent'))


# =============================================================================================
# D. Avec une courbe · Cours et Méthode (3-039)
# =============================================================================================

ajouter('C3-cours-carte-trois-facons-de-donner-une-fonction', modele(
    'Cours : trois façons de donner une fonction', N_GEN, '3-039', 1,
    [carte_v('Quelles sont les trois façons de donner une fonction $f$ ? Comment lit-on une image'
             ' et des antécédents sur une courbe ?',
             [r'Par une **formule** : $f(x)=\ldots$ ; on calcule une image en remplaçant $x$.',
              r'Par un **tableau de valeurs** : une ligne pour $x$, une ligne pour $f(x)$.',
              r'Par une **courbe** : la courbe représentative de $f$ est formée des points de'
              r' coordonnées $(x\,;\,f(x))$. Le point $A(a\,;\,b)$ est sur la courbe si et'
              r' seulement si $f(a)=b$.',
              r'Lire l\'**image** de $a$ : partir de $a$ sur l\'axe des abscisses, aller'
              r' verticalement jusqu\'à la courbe, lire l\'ordonnée.',
              r'Lire les **antécédents** de $b$ : partir de $b$ sur l\'axe des ordonnées, aller'
              r' horizontalement, lire l\'abscisse de **chaque** point rencontré.'],
             'Formule, tableau, courbe : trois écritures de la même fonction.')],
    [], 'Carte de cours : formule, tableau de valeurs, courbe ; point (x ; f(x)) ; lire une image,'
    ' des antécédents sur une courbe', cours=True, carte=True))

H_C4 = ('Sur la courbe de $f$, chaque point a pour coordonnées $(x\\,;\\,f(x))$ : l\'abscisse est'
        ' le nombre, l\'ordonnée son image.')
ajouter('C4-cours-vrai-faux-courbe-d-une-fonction', modele(
    'Cours : vrai ou faux sur la courbe d\'une fonction', N_GEN, '3-039', 1,
    [vrai_faux(r'Le point $A(2\,;\,5)$ est sur la courbe de $f$ si et seulement si $f(2)=5$.',
               True,
               [r'La courbe de $f$ est formée des points $(x\,;\,f(x))$.',
                r'$A(2\,;\,5)$ en fait partie exactement quand $f(2)=5$.'], H_C4),
     vrai_faux('Sur la courbe d\'une fonction, l\'image d\'un nombre se lit sur l\'axe des'
               ' abscisses.', False,
               [r'Le nombre $x$ se place sur l\'axe des abscisses.',
                r'Son image $f(x)$ se lit sur l\'axe des **ordonnées**.'], H_C4),
     vrai_faux('Une droite verticale peut couper la courbe d\'une fonction en deux points.',
               False,
               [r'Deux points sur une même verticale ont la même abscisse $x$.',
                r'Ils donneraient deux images à $x$ : impossible, $x$ n\'a qu\'une image.'], H_C4)],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, False),
    'Vrai ou faux : A(2 ; 5) sur la courbe ⇔ f(2) = 5, image lue sur l\'axe des abscisses (faux),'
    ' verticale qui coupe deux fois (faux)', cours=True))

H_M4 = 'Le nombre $x$ est en abscisse (axe horizontal), son image $f(x)$ en ordonnée (axe vertical).'
R_IMG_C = (r'Partir de $2$ sur l\'axe des abscisses, aller verticalement jusqu\'à la courbe, lire'
           r' l\'ordonnée du point')
R_ANT_C = (r'Partir de $2$ sur l\'axe des ordonnées, aller horizontalement, lire l\'abscisse de'
           r' **chaque** point de la courbe rencontré')
R_PREMIER = (r'Partir de $2$ sur l\'axe des ordonnées, aller horizontalement, lire l\'abscisse du'
             r' premier point rencontré seulement')
R_GRAD = r'Lire la graduation $2$ sur l\'axe des ordonnées'
ajouter('M4-methode-lire-sur-une-courbe', modele(
    'Méthode : lire une image ou des antécédents sur une courbe (3e)', N_GEN, '3-039', 1,
    [choix(r'On a tracé la courbe d\'une fonction $f$. Pour lire l\'**image** de $2$, que faut-il'
           r' faire ?', R_IMG_C, [R_ANT_C, R_PREMIER, R_GRAD],
           [r'L\'image de $2$ est l\'ordonnée du point de la courbe d\'abscisse $2$.',
            r'On part de $2$ sur l\'axe des abscisses, on monte (ou descend) jusqu\'à la courbe,'
            r' on lit l\'ordonnée.'], H_M4),
     choix(r'On a tracé la courbe d\'une fonction $f$. Pour lire les **antécédents** de $2$, que'
           r' faut-il faire ?', R_ANT_C, [R_IMG_C, R_PREMIER, R_GRAD],
           [r'Les antécédents de $2$ sont les abscisses des points de la courbe d\'ordonnée $2$.',
            r'On part de $2$ sur l\'axe des ordonnées, on trace l\'horizontale, et on lit'
            r' l\'abscisse de **tous** les points rencontrés.'], H_M4)],
    specs_choix(0, 'verticale depuis l\'abscisse', ['axe inversé', 'premier point',
                                                     'graduation'])
    + specs_choix(1, 'horizontale, tous les points', ['axe inversé', 'premier point',
                                                       'graduation']),
    'Lire sur une courbe sans calculer : image (de l\'axe des abscisses, verticale), antécédents'
    ' (de l\'axe des ordonnées, horizontale, tous les points)'))


# =============================================================================================
# E. Une grandeur en fonction d'une autre · Problèmes (3-039)
# =============================================================================================

H_P1 = ('Remplace $x$ par sa valeur dans la formule ; pour les antécédents, cherche le nombre dans'
        ' la ligne des aires, sans oublier ta réponse précédente.')
M_P1_PRIO = 'La formule est un produit : $x$ multiplie toute la parenthèse.'
M_P1_X = 'Tu as calculé la longueur seulement : l\'aire est largeur × longueur.'
M_P1_PER = 'Tu as calculé le périmètre du rectangle : on demande son aire.'
M_P1_OUBLI_CALC = 'Ton calcul de la première question donne aussi un antécédent : il y en a deux.'
M_P1_OUBLI_TAB = 'Le tableau donne un antécédent ; ta réponse à la première question en donne un autre.'
M_P1_LIGNE = 'Les antécédents se cherchent dans la ligne des aires $A(x)$, pas dans celle de $x$.'


def tableau_vertical(xs, f):
    lignes = ['| $x$ | $A(x)$ |', '|---|---|']
    lignes += ['| $' + str(x) + '$ | $' + str(f(x)) + '$ |' for x in xs]
    return '\n'.join(lignes)


def p1(per, x0, ys_sans):
    demi = per // 2
    aire = x0 * (demi - x0)
    autre = demi - x0
    xs = [x for x in range(1, demi) if x != x0]
    enonce = (r'Un rectangle a un périmètre de $' + str(per) + r'$ cm. On note $x$ sa largeur, en'
              r' cm. Son aire, en cm², est alors $A(x)=x(' + str(demi) + r'-x)$.' + '\n\n'
              r'Calcule $A(' + str(x0) + r')$.' + '\n\n$A(' + str(x0) + r')=?$' + '\n\n'
              'Voici un tableau de valeurs de $A$ :\n\n'
              + tableau_vertical(xs, lambda x: x * (demi - x)) + '\n\n'
              r'Avec ta réponse et le tableau, donne **tous** les antécédents de $' + str(aire)
              + r'$ par $A$.' + '\n\nL\'ensemble des antécédents est $?$.')
    blanks = [
        case(str(aire), [erreur(str(x0 * demi - x0), M_P1_PRIO, 'Priorités'),
                         erreur(str(demi - x0), M_P1_X, 'Facteur x oublié'),
                         erreur(str(per), M_P1_PER, 'Périmètre')]),
        case('\\{ ' + str(x0) + ' ; ' + str(autre) + ' \\}',
             [erreur('\\{' + str(autre) + '\\}', M_P1_OUBLI_CALC, 'Antécédent calculé oublié'),
              erreur('\\{' + str(x0) + '\\}', M_P1_OUBLI_TAB, 'Antécédent du tableau oublié'),
              erreur('\\varnothing', M_P1_LIGNE, 'Ligne de x')], ensemble=True)]
    steps = [r'$A(' + str(x0) + r')=' + str(x0) + r'\times(' + str(demi) + '-' + str(x0) + r')='
             + str(x0) + r'\times ' + str(demi - x0) + '=' + c(str(aire)) + r'$.',
             r'Dans la ligne des aires, $' + str(aire) + r'$ apparaît pour $x=' + str(autre)
             + r'$ ; et $A(' + str(x0) + r')=' + str(aire) + r'$ d\'après le calcul.',
             r'Les antécédents de $' + str(aire) + r'$ sont $' + c('\\{' + str(x0) + '\\,;\\,'
                                                                    + str(autre) + '\\}') + r'$.']
    justes = [str(aire), '\\{' + str(x0) + ';' + str(autre) + '\\}']
    return variation(enonce, blanks, steps, H_P1), justes, blanks


V_P1 = [p1(20, 3, None), p1(24, 4, None)]
S_P1 = []
for vi, (v, justes, blanks) in enumerate(V_P1):
    S_P1.append(spec('v' + str(vi) + ' : juste', vi, justes, 'correct'))
    S_P1.append(spec('v' + str(vi) + ' : ordre inverse', vi,
                     [justes[0], '\\{' + justes[1][2:-2].split(';')[1] + ';'
                      + justes[1][2:-2].split(';')[0] + '\\}'], 'correct'))
    S_P1 += specs_cases(vi, justes, 0, blanks[0]['expectedErrors'])
    S_P1 += specs_cases(vi, justes, 1, blanks[1]['expectedErrors'])
ajouter('P1-probleme-aire-d-un-rectangle', modele(
    'Problème : aire d\'un rectangle de périmètre fixé', N_GEN, '3-039', 2,
    [v for v, _, _ in V_P1], S_P1,
    'Rectangle de périmètre 20 (ou 24) : A(x) = x(10 − x) ; calculer A(3), puis les deux'
    ' antécédents de 21 avec le tableau (erreurs : priorités, périmètre, antécédent oublié)',
    delay=120))

H_P2 = ('Le temps est en abscisse, la hauteur en ordonnée. Image : verticale depuis le temps ;'
        ' instants : horizontale depuis la hauteur, tous les points.')
M_P2_DESSOUS = 'Relis la graduation : le point est sur la ligne juste au-dessus.'
M_P2_DESSUS = 'Relis la graduation : le point est sur la ligne juste en dessous.'
M_P2_ABS = 'Tu as recopié le temps : la hauteur se lit sur l\'axe des ordonnées.'
M_P2_UN = 'La balle passe deux fois à cette hauteur : en montant, puis en descendant.'
M_P2_SOMMET = 'C\'est l\'instant où la balle est la plus haute, pas celui où elle est à cette hauteur.'


def p2(sommet_t, sommet_h, fin, t1, hauteur, ants):
    h1 = sommet_h - (t1 - sommet_t) ** 2
    enonce = ('On lance une balle vers le haut. La courbe ci-dessous donne sa hauteur $h(t)$, en'
              ' mètres, en fonction du temps $t$, en secondes.\n\n```courbe\n'
              'x: -1 ; ' + str(fin + 1) + '\ny: -1 ; ' + str(sommet_h + 1) + '\ngrille: 1 ; 1\n'
              'axes: x = Temps (s) ; y = Hauteur (m)\n'
              'f(x) = ' + str(sommet_h) + '-(x-' + str(sommet_t) + ')^2 sur [0 ; ' + str(fin)
              + ']   bleu   nom=C_h\ntaille: moyenne\n'
              'description: Courbe en forme d\'arche : la balle monte, atteint son point le plus'
              ' haut, puis redescend.\n```\n\n'
              r'Quelle est la hauteur de la balle au bout de $' + str(t1) + r'$ s ?' + '\n\n'
              r'$h(' + str(t1) + r')=?$ m' + '\n\n'
              r'À quels instants la balle est-elle à $' + str(hauteur) + r'$ m de haut ?' + '\n\n'
              'L\'ensemble des instants est $?$.')
    erreurs1 = [erreur(str(h1 - 1), M_P2_DESSOUS, 'Graduation au-dessous'),
                erreur(str(h1 + 1), M_P2_DESSUS, 'Graduation au-dessus'),
                erreur(str(t1), M_P2_ABS, 'Temps recopié')]
    erreurs2 = [erreur('\\{' + str(ants[0]) + '\\}', M_P2_UN, 'Premier instant seulement'),
                erreur('\\{' + str(ants[1]) + '\\}', M_P2_UN, 'Second instant seulement'),
                erreur('\\{' + str(sommet_t) + '\\}', M_P2_SOMMET, 'Instant du sommet')]
    blanks = [case(str(h1), erreurs1),
              case('\\{ ' + str(ants[0]) + ' ; ' + str(ants[1]) + ' \\}', erreurs2, ensemble=True)]
    steps = [r'On part de $' + str(t1) + r'$ sur l\'axe du temps, on monte jusqu\'à la courbe, on'
             r' lit la hauteur : $h(' + str(t1) + ')=' + c(str(h1)) + r'$ m.',
             r'On part de $' + str(hauteur) + r'$ sur l\'axe des hauteurs, on trace l\'horizontale :'
             r' elle coupe la courbe en deux points.',
             r'La balle est à $' + str(hauteur) + r'$ m aux instants $' + c(
                 '\\{' + str(ants[0]) + '\\,;\\,' + str(ants[1]) + '\\}') + r'$ (en montant, puis'
             r' en descendant).']
    justes = [str(h1), '\\{' + str(ants[0]) + ';' + str(ants[1]) + '\\}']
    return variation(enonce, blanks, steps, H_P2), justes, blanks


V_P2 = [p2(3, 9, 6, 1, 8, [2, 4]), p2(2, 8, 4, 1, 4, [0, 4])]
S_P2 = []
for vi, (v, justes, blanks) in enumerate(V_P2):
    S_P2.append(spec('v' + str(vi) + ' : juste', vi, justes, 'correct'))
    S_P2 += specs_cases(vi, justes, 0, blanks[0]['expectedErrors'])
    S_P2 += specs_cases(vi, justes, 1, blanks[1]['expectedErrors'])
ajouter('P2-probleme-hauteur-d-une-balle', modele(
    'Problème : hauteur d\'une balle lue sur sa courbe', N_GEN, '3-039', 2,
    [v for v, _, _ in V_P2], S_P2,
    'Hauteur d\'une balle en fonction du temps, lue sur sa courbe : une image, puis les deux'
    ' instants où elle est à une hauteur donnée (erreurs : graduation, temps recopié, un seul'
    ' instant, sommet)', delay=120))


# =============================================================================================
# F. Structurer un programme · Algorithme (3-050)
# =============================================================================================

H_G1 = ('Quand le programme appelle le bloc, la valeur entre parenthèses remplace le paramètre'
        ' dans la définition du bloc.')
M_G1_PRIO = 'Le bloc calcule d\'abord le produit, puis la soustraction ou l\'addition.'
M_G1_2X = '$x\\times x$ n\'est pas $2\\times x$ : c\'est le carré de $x$.'
M_G1_DEUX = 'Le bloc n\'est appelé qu\'une fois : on ne l\'applique pas à son propre résultat.'
M_G1_OUBLI = 'Le bloc ajoute aussi $4$ après la multiplication.'
M_G1_RIEN = 'Le lutin dit la valeur calculée par le bloc, pas le nombre qu\'on lui a donné.'
ENONCE_G1_0 = ('Le programme ci-dessous utilise un bloc personnalisé « f ».\n\n```scratch\n'
               'définir f (x)\nmettre [résultat v] à (((x) * (x)) - (3))\n\n'
               'quand le drapeau vert pressé\nf (4)\ndire (résultat)\n```\n\n'
               'Quel nombre le lutin dit-il ?\n\n$?$')
ENONCE_G1_1 = ('Le programme ci-dessous utilise un bloc personnalisé « prix ».\n\n```scratch\n'
               'définir prix (n)\nmettre [p v] à (((3) * (n)) + (4))\n\n'
               'quand le drapeau vert pressé\nprix (6)\ndire (p)\n```\n\n'
               'Quel nombre le lutin dit-il ?\n\n$?$')
V_G1 = [
    variation(ENONCE_G1_0, [case('13', [erreur('4', M_G1_PRIO, 'Priorités'),
                                        erreur('5', M_G1_2X, 'x × x lu 2x'),
                                        erreur('166', M_G1_DEUX, 'Bloc appliqué deux fois')])],
              [r'L\'appel `f (4)` remplace $x$ par $4$ dans la définition du bloc.',
               r'Le bloc range $4\times 4-3=16-3=13$ dans la variable résultat.',
               r'Le lutin dit $' + c('13') + r'$ : c\'est l\'image de $4$ par la fonction'
               r' $x\mapsto x^2-3$.'], H_G1),
    variation(ENONCE_G1_1, [case('22', [erreur('30', M_G1_PRIO, 'Priorités'),
                                        erreur('18', M_G1_OUBLI, '+ 4 oublié'),
                                        erreur('6', M_G1_RIEN, 'Bloc non appliqué')])],
              [r'L\'appel `prix (6)` remplace $n$ par $6$ dans la définition du bloc.',
               r'Le bloc range $3\times 6+4=18+4=22$ dans la variable p.',
               r'Le lutin dit $' + c('22') + r'$ : c\'est l\'image de $6$ par la fonction'
               r' $n\mapsto 3n+4$.'], H_G1)]
S_G1 = [spec('v0 : 13', 0, '13', 'correct')]
S_G1 += specs_cases(0, ['13'], 0, V_G1[0]['blanks'][0]['expectedErrors'])
S_G1 += [spec('v1 : 22', 1, '22', 'correct')]
S_G1 += specs_cases(1, ['22'], 0, V_G1[1]['blanks'][0]['expectedErrors'])
ajouter('G1-bloc-personnalise-qui-calcule-une-image', modele(
    'Bloc personnalisé qui calcule une image', N_BLOC, '3-050', 2, V_G1, S_G1,
    'Bloc Scratch à paramètre qui calcule une image : f (x) = x × x − 3 appelé avec 4, prix (n) ='
    ' 3n + 4 appelé avec 6 (erreurs : priorités, x × x lu 2x, bloc appliqué deux fois ou pas)',
    delay=60))


# Specs des étapes à ranger, une fois l'ordre affiché relevé
for nom, m in MODELES:
    cle = nom.split('-')[0]
    if cle in ORDRES:
        for vi, ordre in enumerate(ORDRES[cle]):
            if ordre is not None:
                m['testSpecs'] += specs_ranger(vi, ordre)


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
