"""Écrit les 19 modèles neufs du chantier series-6e-volumes (6e, « Voir dans l'espace : cubes et
volumes ») dans scripts/questions/6e-series-volumes/.

Phase 0 validée par David le 2026-12-15 : docs/wip/series-6e-volumes-progress.md, section
« Lot des modèles : phase 0 », groupes A à F.

Formes (comme le lot series-6e-durees) :
- Cours : cartes à retourner (C1, C3, C5 : `courseCard`, modèles à part, non évaluables) et
  vrai/faux (C2, C4, C6, C7 : `melanger: non`, Vrai = 0, Faux = 1), marqueur `courseQuestion`.
- Méthodes : choix simple de la démarche, sans compter (bonne proposition écrite en premier,
  index 0), ou étapes à ranger (M2, M4 : ordre affiché relevé par scripts/questions/ranger-attendus.ts).
- Problèmes P1 à P6 : cases de nombre, 3 erreurs prévues par case, vérifiées sur tous les tirages
  (verifier_plages).
Un coup de pouce par variation, qui ne donne jamais la réponse.

Rangement : A à C sous « Géométrie > Solides » (6-181, 6-208, 6-209) ; D sous « Grandeurs et
mesures > Volumes > conversions » (6-153) ; E et F sous « Grandeurs et mesures > Volumes » (6-154,
6-155).

Usage : python3 docs/wip/questions/series-6e-volumes.py scripts/questions/6e-series-volumes
"""
import json
import os
import sys
from collections import Counter

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
N_SOL = 'Géométrie > Solides'
N_VOL = 'Grandeurs et mesures > Volumes'
N_CONV = 'Grandeurs et mesures > Volumes > conversions'


# ---------------------------------------------------------------------------------------------
# Briques (celles du lot series-6e-durees)
# ---------------------------------------------------------------------------------------------

def spec(desc, vi, answers, status, variables=None, message=None):
    s = {'description': desc, 'variationIndex': vi,
         'variables': {k: str(v) for k, v in (variables or {}).items()},
         'answers': answers if isinstance(answers, list) else [answers],
         'expected': {'status': status}}
    if message:
        s['expected']['expectedErrorMessage'] = message
    return s


def modele(title, point, noeud, variations, specs, description, cours=False, carte=False,
           delay=30):
    options = {}
    if cours:
        options['courseQuestion'] = True
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['6'], 'level': 1, 'delay': delay,
         'status': 'draft'}
    if options:
        m['options'] = options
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
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return tirage({'statement': enonce + bloc, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps},
                   'hint': hint}, variables, conditions)


def vrai_faux(affirmation, vrai, steps, hint, variables=None, conditions=None):
    return tirage({'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
                   'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
                   'hint': hint}, variables, conditions)


def ranger(enonce, etapes, steps, hint, variables=None, conditions=None):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return tirage({'statement': enonce + bloc, 'variables': [], 'conditions': [],
                   'correction': {'steps': steps}, 'hint': hint}, variables, conditions)


def saisies(enonce, cases, steps, hint, variables=None, conditions=None):
    """Cases à saisie : `cases` = [(réponse attendue, [erreurs prévues])]."""
    return tirage({'statement': enonce, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': a, 'expectedErrors': errs} for a, errs in cases],
                   'correction': {'steps': steps}, 'hint': hint}, variables, conditions)


def E(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai, variables=None):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct', variables),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect', variables)]


def specs_ranger(vi, juste, variables=None):
    """`juste` = places dans l'ordre affiché (ranger-attendus.ts)."""
    faux_un = list(juste)
    faux_un[1], faux_un[2] = faux_un[2], faux_un[1]
    out = [spec('Étapes dans l\'ordre', vi, juste, 'correct', variables),
           spec('Erreur : deuxième et troisième étapes échangées', vi, faux_un, 'incorrect',
                variables)]
    affiche = [str(k) for k in range(len(juste))]
    if affiche != juste:
        out.append(spec('Erreur : ordre affiché recopié', vi, affiche, 'incorrect', variables))
    return out


def resoudre(texte, variables):
    """Message tel que le juge le rend sous les variables de la spec : {{v}} et {{eval:…}}."""
    import re
    env = {k: int(v) for k, v in variables.items() if str(v).lstrip('-').isdigit()}

    def ev(m):
        r = eval(m.group(1).replace('^', '**'), {}, dict(env))
        return str(int(r)) if float(r).is_integer() else str(r)
    texte = re.sub(r'\{\{eval:([^}]*)\}\}', ev, texte)
    return re.sub(r'\{\{(\w+)\}\}', lambda m: str(variables[m.group(1)]), texte)


def specs_cases(vi, variables, justes, erreurs_par_case):
    """Une spec `incorrect` par erreur prévue : la case fautive, les autres justes."""
    out = [spec('Réponses justes : ' + ', '.join(str(j) for j in justes), vi,
                [str(j) for j in justes], 'correct', variables)]
    for i, erreurs in enumerate(erreurs_par_case):
        for valeur, message in erreurs:
            reponses = [str(j) for j in justes]
            reponses[i] = str(valeur)
            message = resoudre(message, variables)
            out.append(spec(f'Case {i + 1}, erreur prévue : ' + message, vi, reponses,
                            'incorrect', variables, message))
    return out


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


PRIM = r'\textcolor{{{color:primary.0}}}'


def P(x):
    """Mise en valeur dans une formule : P('35') → \\textcolor{…}{35}."""
    return PRIM + '{' + x + '}'


def cubes(hauteurs, vue=None, tourner=False):
    """Bloc ```cubes ; `tourner: oui` seulement en perspective sans geste."""
    lignes = ['hauteurs: ' + hauteurs]
    if vue:
        lignes.append('vue: ' + vue)
    elif tourner:
        lignes.append('tourner: oui')
    return '\n\n```cubes\n' + '\n'.join(lignes) + '\n```\n\n'


# Tirages repris des modèles publiés 650dcfc6 (pavé plein v2, pavé incomplet v3) et ce3c4e11.
PILES = [('a', '1..3'), ('b', '1..3'), ('c', '1..3'), ('d', '1..{{a}}'), ('f', '1..{{b}}'),
         ('g', '1..{{c}}')]
H_PILES = '{{a}} {{b}} {{c}} / {{d}} {{f}} {{g}}'
R_PAVE = '{{if:l==2|{{h}} {{h}}|{{if:l==3|{{h}} {{h}} {{h}}|{{h}} {{h}} {{h}} {{h}}}}}}'
PAVE = [('l', '2..4'), ('p', '2..3'), ('h', '2..3'), ('R', R_PAVE),
        ('H', '{{if:p==2|{{R}} / {{R}}|{{R}} / {{R}} / {{R}}}}')]
D_TROU = ('{{if:l==3|{{eval:h-1}} {{eval:h-1}} {{eval:h-1}}|'
          '{{eval:h-1}} {{eval:h-1}} {{eval:h-1}} {{eval:h-1}}}}')
PAVE_TROU = [('l', '3..4'), ('p', '2..3'), ('h', '2..3'), ('R', R_PAVE), ('D', D_TROU),
             ('H', '{{if:p==2|{{R}} / {{D}}|{{R}} / {{R}} / {{D}}}}')]
# Assemblage à compléter en grand cube (ce3c4e11 v4)
GRAND = [('a', '2..3'), ('b', '2..3'), ('c', '2..3'), ('d', '1..{{a}}'), ('f', '1..{{b}}'),
         ('g', '1..{{c}}'), ('m', '1..{{d}}'), ('n', '1..{{f}}'), ('q', '1..{{g}}')]
H_GRAND = '{{a}} {{b}} {{c}} / {{d}} {{f}} {{g}} / {{m}} {{n}} {{q}}'


# =============================================================================================
# A. Compter les cubes · Cours et Méthodes (6-209)
# =============================================================================================

VERSO_C1 = [
    r'Un cube est toujours posé sur le sol ou sur un autre cube : sous le dessus d\'une pile, il y a'
    r' **toute la pile**, même les cubes que l\'on ne voit pas.',
    r'On compte **pile par pile** (ou rangée par rangée), puis on ajoute.',
    r'Un **pavé plein** : on compte les cubes d\'un étage, puis on multiplie par le nombre d\'étages'
    r' ($3$ étages de $2 \times 4 = 8$ cubes : $3 \times 8 = 24$ cubes).',
    r'Un pavé auquel il **manque** des cubes : on compte le pavé complet, puis on retire les cubes'
    r' qui manquent.']
ajouter('A-C1-cours-carte-compter-les-cubes', modele(
    'Cours : compter les cubes d\'un assemblage', '6-209', N_SOL,
    [carte_v('Comment compter les cubes d\'un assemblage, même ceux que l\'on ne voit pas ?'
             + cubes('3 2 1 / 2 1 1').rstrip(), VERSO_C1,
             'Un cube ne flotte pas dans l\'air : qu\'y a-t-il dessous ?')],
    [], 'Carte de cours : cubes cachés sous les piles ; pile par pile ; pavé plein : étage × nombre'
    ' d\'étages ; pavé incomplet : complet moins manquants', cours=True, carte=True))

ajouter('A-C2-vrai-faux-compter-les-cubes', modele(
    'Vrai ou faux : compter les cubes d\'un assemblage', '6-209', N_SOL,
    [vrai_faux('Pour compter les cubes d\'un assemblage, on compte seulement les cubes que l\'on'
               ' voit.', False,
               [r'Des cubes sont cachés : derrière, et sous le dessus de chaque pile.',
                r'On compte pile par pile : une pile de $3$ compte $3$ cubes, même si on n\'en voit'
                r' qu\'un.'],
               'Un cube posé en haut d\'une pile repose sur quoi ?'),
     vrai_faux('Une pile compte $3$ cubes. Vue d\'en haut, on en voit $1$ : les $2$ autres sont'
               ' cachés dessous.', True,
               [r'D\'en haut, on ne voit que le cube du dessus.',
                r'Les $2$ autres sont dessous : ils comptent aussi.'],
               'Regarde la pile d\'en haut : que vois-tu ?'),
     vrai_faux('Un pavé plein a ${{h}}$ étages de ${{p}}$ rangées de ${{l}}$ cubes. Il compte'
               ' ${{eval:h*p*l}}$ cubes.', True,
               [r'Un étage : ${{p}} \times {{l}} = {{eval:p*l}}$ cubes.',
                r'${{h}}$ étages : ${{h}} \times {{eval:p*l}} = {{eval:h*p*l}}$ cubes.'],
               'Compte d\'abord les cubes d\'un étage.', [('h', '2..4'), ('p', '2..3'),
                                                           ('l', '3..5')]),
     vrai_faux('Un grand cube a $3$ petits cubes sur chaque arête. Il compte $9$ petits cubes.',
               False,
               [r'Un étage : $3 \times 3 = 9$ petits cubes. Mais il y a $3$ étages.',
                r'$3 \times 9 = 27$ petits cubes.'],
               'Combien d\'étages a ce grand cube ?')],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True, {'h': 3, 'p': 2, 'l': 4})
    + specs_vf(3, False),
    'Vrai ou faux : cubes cachés comptés, pile vue d\'en haut, pavé (étage × étages), grand cube'
    ' de 3 ≠ 9', cours=True))

ajouter('A-M1-methode-compter-les-cubes', modele(
    'Méthode : compter les cubes d\'un assemblage', '6-209', N_SOL,
    [choix('Pour compter les cubes de cet assemblage, que fait-on ?' + cubes(H_PILES).rstrip(),
           'On additionne les hauteurs des piles, pile par pile.',
           ['On compte les cubes que l\'on voit.',
            'On additionne la longueur, la largeur et la hauteur.',
            'On multiplie la longueur, la largeur et la hauteur.'],
           [r'Les piles n\'ont pas toutes la même hauteur : ce n\'est pas un pavé, on ne peut pas'
            r' multiplier.',
            r'Chaque pile compte autant de cubes que sa hauteur, même ceux qu\'on ne voit pas : on'
            r' additionne les hauteurs des piles.'],
           'Les piles ont-elles toutes la même hauteur ?', PILES, ['a+b+c>d+f+g']),
     choix('Ce pavé est plein. Pour compter ses cubes, que fait-on ?' + cubes('{{H}}').rstrip(),
           'On compte les cubes d\'un étage, puis on multiplie par le nombre d\'étages.',
           ['On compte les cubes que l\'on voit.',
            'On additionne la longueur, la largeur et la hauteur.',
            'On compte les cubes d\'un étage, et c\'est fini.'],
           [r'Tous les étages sont pareils : ${{p}}$ rangées de ${{l}}$ cubes.',
            r'On multiplie les cubes d\'un étage par le nombre d\'étages, ici ${{h}}$.'],
           'Les étages sont-ils tous pareils ?', PAVE),
     choix('Il manque quelques cubes à ce pavé. Pour compter ses cubes, que fait-on ?'
           + cubes('{{H}}').rstrip(),
           'On compte les cubes du pavé complet, puis on retire les cubes qui manquent.',
           ['On compte les cubes que l\'on voit.',
            'On additionne la longueur, la largeur et la hauteur.',
            'On multiplie la longueur, la largeur et la hauteur, et c\'est fini.'],
           [r'Le pavé complet se compte vite : étage × nombre d\'étages.',
            r'Il ne reste qu\'à retirer les cubes qui manquent, devant en haut.'],
           'Imagine le pavé sans trou : comment le compter ?', PAVE_TROU)],
    specs_choix(0, 'pile par pile', ['cubes visibles', 'somme des dimensions',
                                     'produit des dimensions'],
                {'a': 3, 'b': 2, 'c': 2, 'd': 1, 'f': 2, 'g': 1})
    + specs_choix(1, 'étage × étages', ['cubes visibles', 'somme des dimensions', 'un étage'],
                  {'l': 3, 'p': 2, 'h': 2})
    + specs_choix(2, 'complet − manquants', ['cubes visibles', 'somme des dimensions',
                                             'produit sans retirer'], {'l': 3, 'p': 2, 'h': 2}),
    'Choix de la façon de compter : piles (additionner), pavé plein (étage × étages), pavé'
    ' incomplet (complet − manquants) ; pièges : cubes visibles, somme ou produit des dimensions',
    delay=45))

# Ordre affiché des étapes à ranger : relevé par ranger-attendus.ts sous les variables des specs.
ORDRE_M2 = ['2', '0', '1']
ORDRE_M4 = ['3', '0', '1', '2']

ajouter('A-M2-methode-completer-en-grand-cube', modele(
    'Méthode : compléter un assemblage en grand cube', '6-209', N_SOL,
    [ranger('On veut savoir combien de cubes ajouter à cet assemblage pour obtenir un grand cube de'
            ' $3$ cubes sur chaque arête. Range les étapes dans l\'ordre.' + cubes(H_GRAND).rstrip(),
            ['Compter les cubes du grand cube : $3 \\times 3 \\times 3 = 27$.',
             'Compter les cubes déjà là, pile par pile.',
             'Soustraire : $27$ moins les cubes déjà là.'],
            [r'Le grand cube a $3$ étages de $3 \times 3 = 9$ cubes : $27$ cubes.',
             r'Les cubes déjà là : on additionne les hauteurs des piles.',
             r'Les cubes à ajouter : $27$ moins les cubes déjà là.'],
            'Combien de cubes compte le grand cube, une fois fini ?', GRAND,
            ['a+b+c+d+f+g+m+n+q<=24'])],
    [],  # specs ajoutées après relevé de l'ordre affiché (plus bas)
    'Étapes à ranger : cubes du grand cube (27), cubes déjà là, soustraction', delay=45))


# =============================================================================================
# B. Les vues d'un assemblage · Cours et Méthodes (C3, C4, M3 : 6-181 ; M4 : 6-208)
# =============================================================================================

H_C3 = '3 2 1 / 2 1 1 / 1 0 1'
VERSO_C3 = [
    r'**Vue de dessus** : un carré par pile, quelle que soit sa hauteur ; la rangée du fond est en'
    r' haut du dessin.' + cubes(H_C3, 'dessus').rstrip(),
    r'**Vue de face** : colonne par colonne, de gauche à droite, la pile **la plus haute**.'
    + cubes(H_C3, 'face').rstrip(),
    r'**Vue de droite** : rangée par rangée, la pile la plus haute ; le devant est à gauche du'
    r' dessin.' + cubes(H_C3, 'droite').rstrip(),
    r'Une vue seule ne suffit pas : des assemblages différents peuvent avoir la même vue.']
ajouter('B-C3-cours-carte-les-vues', modele(
    'Cours : les vues d\'un assemblage de cubes', '6-181', N_SOL,
    [carte_v('Que montrent la vue de dessus, la vue de face et la vue de droite de cet'
             ' assemblage ?' + cubes(H_C3).rstrip(), VERSO_C3,
             'Imagine-toi au-dessus de l\'assemblage, puis devant, puis à sa droite.')],
    [], 'Carte de cours : vues de dessus, de face, de droite d\'un assemblage dessiné ; une vue'
    ' seule ne suffit pas', cours=True, carte=True))

ajouter('B-C4-vrai-faux-les-vues', modele(
    'Vrai ou faux : les vues d\'un assemblage de cubes', '6-181', N_SOL,
    [vrai_faux('La vue de dessus d\'un assemblage montre la hauteur de chaque pile.', False,
               [r'D\'en haut, on voit un carré par pile, que la pile soit haute ou basse.',
                r'La vue de dessus montre **où** sont les piles, pas leur hauteur.'],
               'Une pile de $1$ cube et une pile de $3$ cubes : que voit-on d\'en haut ?'),
     vrai_faux('Ces deux assemblages sont différents, mais ils ont la même vue de face.\n\n'
               '**Assemblage A**' + cubes('{{a}} {{b}} {{c}} / 1 1 1').rstrip()
               + '\n\n**Assemblage B**' + cubes('1 1 1 / {{a}} {{b}} {{c}}').rstrip(), True,
               [r'De face, chaque colonne montre sa pile la plus haute : ${{a}}$, ${{b}}$ et'
                r' ${{c}}$ cubes, dans A comme dans B.',
                r'Les hautes piles sont au fond dans A, devant dans B : de face, on ne voit pas la'
                r' différence.'],
               'Dans chaque colonne, quelle est la pile la plus haute ?',
               [('a', '2..3'), ('b', '1..3'), ('c', '2..3')]),
     vrai_faux('La vue de face d\'un assemblage montre, pour chaque colonne, la pile la plus'
               ' haute.', True,
               [r'De face, les piles de derrière se cachent derrière celles de devant.',
                r'Dans chaque colonne, on voit donc la hauteur de la pile la plus haute.'],
               'Place-toi devant l\'assemblage : une petite pile derrière une grande se voit-elle ?'),
     vrai_faux('Avec la vue de face seule, on connaît le nombre de cubes d\'un assemblage.', False,
               [r'La vue de face ne montre ni les piles cachées derrière, ni combien il y a de'
                r' rangées.',
                r'Deux assemblages de même vue de face peuvent avoir un nombre de cubes différent.'],
               'Combien de rangées y a-t-il derrière ? La vue de face le dit-elle ?')],
    specs_vf(0, False) + specs_vf(1, True, {'a': 3, 'b': 1, 'c': 2}) + specs_vf(2, True)
    + specs_vf(3, False),
    'Vrai ou faux : dessus ≠ hauteurs, deux assemblages de même vue de face, la face montre la'
    ' pile la plus haute, la face seule ne donne pas le nombre de cubes', cours=True))

ajouter('B-M3-methode-quelle-vue-regarder', modele(
    'Méthode : quelle vue regarder ?', '6-181', N_SOL,
    [choix('On veut savoir quelles cases du sol sont occupées par une pile. Quelle vue regarde-t-on ?',
           'La vue de dessus.', ['La vue de face.', 'La vue de droite.',
                                 'Le dessin en perspective suffit toujours.'],
           [r'D\'en haut, on voit un carré par pile : la vue de dessus montre les cases occupées.',
            r'En perspective, une petite pile peut se cacher derrière une grande.'],
           'D\'où vois-tu toutes les piles, même les petites ?'),
     choix('On veut connaître, colonne par colonne de gauche à droite, la hauteur de la pile la plus'
           ' haute. Quelle vue regarde-t-on ?',
           'La vue de face.', ['La vue de dessus.', 'La vue de droite.',
                               'Le dessin en perspective suffit toujours.'],
           [r'De face, chaque colonne montre sa pile la plus haute.',
            r'La vue de dessus ne montre pas les hauteurs ; la vue de droite montre les rangées, du'
            r' devant au fond.'],
           'Où te places-tu pour voir les colonnes côte à côte ?'),
     choix('On veut connaître, rangée par rangée du devant au fond, la hauteur de la pile la plus'
           ' haute. Quelle vue regarde-t-on ?',
           'La vue de droite.', ['La vue de face.', 'La vue de dessus.',
                                 'Le dessin en perspective suffit toujours.'],
           [r'De droite, on voit les rangées côte à côte, le devant à gauche du dessin.',
            r'Chaque rangée montre sa pile la plus haute.'],
           'Où te places-tu pour voir les rangées côte à côte ?')],
    specs_choix(0, 'dessus', ['face', 'droite', 'perspective'])
    + specs_choix(1, 'face', ['dessus', 'droite', 'perspective'])
    + specs_choix(2, 'droite', ['face', 'dessus', 'perspective']),
    'Choix de la vue : cases occupées → dessus ; colonnes → face ; rangées → droite', delay=30))

ajouter('B-M4-methode-retrouver-d-apres-deux-vues', modele(
    'Méthode : retrouver un assemblage d\'après deux vues', '6-208', N_SOL,
    [ranger('On connaît la vue de dessus et la vue de face d\'un assemblage de cubes. Range les'
            ' étapes pour retrouver la hauteur de chaque pile.',
            ['Placer les piles d\'après la vue de dessus.',
             'Lire sur la vue de face la hauteur la plus grande de chaque colonne.',
             'Écrire ces hauteurs sur une pile de chaque colonne.',
             'Compléter les autres piles, sans dépasser la hauteur de leur colonne.'],
            [r'La vue de dessus dit **où** sont les piles.',
             r'La vue de face dit, colonne par colonne, la hauteur de la pile la plus haute.',
             r'On écrit d\'abord ces piles-là, puis on complète les autres sans les dépasser.'],
            'Que dit chaque vue : la place des piles, ou leur hauteur ?')],
    [],
    'Étapes à ranger : piles d\'après le dessus, hauteurs d\'après la face, puis compléter',
    delay=45))


# =============================================================================================
# C. Problèmes d'assemblages (P1, P2 : 6-208 ; P3, P4 : 6-209)
# =============================================================================================

# Tables fixes (hauteurs, rangée du fond en premier) ; vues, au plus, au moins calculés par
# vues() et vérifiés dans verifier_plages().
TABLES = ['3 2 2 / 1 1 2 / 3 2 1', '1 3 1 / 1 1 2 / 1 1 2', '1 3 2 / 1 1 1 / 2 3 2',
          '2 1 1 / 2 1 1 / 3 3 3', '2 2 1 / 1 1 3 / 1 2 3', '1 3 3 / 1 2 3 / 2 3 3']


def vues(t):
    H = [list(map(int, r.split())) for r in t.split('/')]
    F = [max(H[r][c] for r in range(3)) for c in range(3)]
    D = [max(H[r]) for r in range(3)]
    mx = sum(min(F[c], D[r]) for r in range(3) for c in range(3))
    cf, cd = Counter(F), Counter(D)
    mn = sum(h * max(cf[h], cd[h]) for h in set(F) | set(D))
    return H, F, D, mx, mn


def selon_k(valeurs):
    """{{if:k==1|v1|{{if:k==2|v2|…}}}} sur les 6 tables."""
    out = str(valeurs[-1])
    for i in range(len(valeurs) - 2, -1, -1):
        out = '{{if:k==' + str(i + 1) + '|' + str(valeurs[i]) + '|' + out + '}}'
    return out


INFO = [vues(t) for t in TABLES]
VAR_VUES = [('k', '1..6'), ('H', selon_k(TABLES)),
            ('X', selon_k([i[3] for i in INFO])), ('N', selon_k([i[4] for i in INFO])),
            ('S', selon_k([sum(i[1]) + sum(i[2]) for i in INFO])),
            ('T', selon_k([sum(i[1]) for i in INFO])),
            ('Z', selon_k([9 * max(i[1]) for i in INFO])),
            ('F', selon_k([' ; '.join(map(str, i[1])) for i in INFO])),
            ('G', selon_k([' ; '.join(map(str, i[2])) for i in INFO]))]
ENONCE_VUES = ('Voici la vue de face et la vue de droite d\'un assemblage de cubes posé sur un sol de'
               ' $3 \\times 3$ cases.\n\n**Vue de face**' + cubes('{{H}}', 'face').rstrip()
               + '\n\n**Vue de droite**' + cubes('{{H}}', 'droite').rstrip())

M_SOMME = ('Tu as ajouté les cubes des deux vues. Un même cube se voit de face et de droite : il ne'
           ' compte qu\'une fois.')
M_FACE = ('Tu as compté seulement les cubes de la vue de face. Derrière, d\'autres piles peuvent'
          ' être cachées.')
M_NEUF = ('Tu as mis partout des piles aussi hautes que la plus haute. La vue de droite limite aussi'
          ' chaque rangée.')
ajouter('C-P1-probleme-au-plus-combien-de-cubes', modele(
    'Problème : au plus combien de cubes ?', '6-208', N_SOL,
    [saisies(ENONCE_VUES + '\n\nCet assemblage compte au plus $?$ cubes.',
             [('{{X}}', [E('{{S}}', M_SOMME, 'somme des deux vues'),
                         E('{{T}}', M_FACE, 'vue de face seule'),
                         E('{{Z}}', M_NEUF, '9 × la plus haute')])],
             [r'Colonnes, de gauche à droite (vue de face) : ${{F}}$. Rangées, du devant au fond'
              r' (vue de droite) : ${{G}}$.',
              r'Pour avoir le plus de cubes, on met une pile sur chaque case, la plus haute'
              r' possible : la plus petite des deux limites, celle de sa colonne et celle de sa'
              r' rangée.',
              r'En ajoutant les $9$ piles : au plus $' + P('{{X}}') + '$ cubes.'],
             'Sur chaque case, une pile ne peut dépasser ni la hauteur de sa colonne, ni celle de'
             ' sa rangée.', VAR_VUES)],
    specs_cases(0, {'k': 1}, [INFO[0][3]], [[(sum(INFO[0][1]) + sum(INFO[0][2]), M_SOMME),
                                             (sum(INFO[0][1]), M_FACE),
                                             (9 * max(INFO[0][1]), M_NEUF)]]),
    'Problème : nombre maximal de cubes d\'après la vue de face et la vue de droite (erreurs'
    ' prévues : somme des deux vues, vue de face seule, 9 × la plus haute)', delay=150))

N_PLUS = ('Tu as trouvé le nombre **au plus**. Ici on cherche le moins de cubes possible : une'
          ' même pile peut servir à la fois pour la vue de face et pour la vue de droite.')
N_SOMME = ('Tu as ajouté les cubes des deux vues : une pile bien placée compte dans les deux vues à'
           ' la fois.')
N_NEUF = ('Tu as mis une pile sur chaque case. On n\'est pas obligé : une case peut rester vide si'
          ' les vues restent les mêmes.')
ajouter('C-P2-probleme-au-moins-combien-de-cubes', modele(
    'Problème : au moins combien de cubes ?', '6-208', N_SOL,
    [saisies(ENONCE_VUES + '\n\nCet assemblage compte au moins $?$ cubes.',
             [('{{N}}', [E('{{X}}', N_PLUS, 'le nombre au plus'),
                         E('{{S}}', N_SOMME, 'somme des deux vues'),
                         E('9', N_NEUF, 'une pile par case')])],
             [r'Colonnes, de gauche à droite (vue de face) : ${{F}}$. Rangées, du devant au fond'
              r' (vue de droite) : ${{G}}$.',
              r'Une pile placée au croisement d\'une colonne et d\'une rangée de même hauteur compte'
              r' pour les deux vues : pour chaque hauteur, on place autant de piles que le plus'
              r' grand des deux nombres de colonnes et de rangées de cette hauteur.',
              r'En ajoutant : au moins $' + P('{{N}}') + '$ cubes.'],
             'Une seule pile peut donner à la fois la hauteur d\'une colonne et celle d\'une'
             ' rangée.', VAR_VUES)],
    specs_cases(0, {'k': 1}, [INFO[0][4]], [[(INFO[0][3], N_PLUS),
                                             (sum(INFO[0][1]) + sum(INFO[0][2]), N_SOMME),
                                             (9, N_NEUF)]]),
    'Problème : nombre minimal de cubes d\'après la vue de face et la vue de droite (erreurs'
    ' prévues : le nombre au plus, somme des deux vues, une pile par case)', delay=180))

# P3 — cube peint : n = 3 ou 4.
H_PEINT = '{{if:n==3|3 3 3 / 3 3 3 / 3 3 3|4 4 4 4 / 4 4 4 4 / 4 4 4 4 / 4 4 4 4}}'
ENONCE_PEINT = ('On assemble des petits cubes blancs pour faire un grand cube de ${{n}}$ petits'
                ' cubes sur chaque arête. On peint en rouge tout l\'extérieur du grand cube, puis on'
                ' le démonte.' + cubes(H_PEINT, tourner=True).rstrip())
K_FACES = ('Tu as compté les faces du grand cube. Un petit cube à $3$ faces peintes est dans un'
           ' **coin**.')
K_QUATRE = 'Un grand cube a plus de $4$ coins : compte ceux du dessus et ceux du dessous.'
K_ARETES = ('$12$, ce sont les arêtes du grand cube. Les petits cubes à $3$ faces peintes sont aux'
            ' coins.')
A_TOUTES = ('Tu as compté tous les petits cubes des arêtes, coins compris. Les coins ont $3$ faces'
            ' peintes : retire-les.')
A_COINS = 'Tu as compté les coins. Les petits cubes à $2$ faces peintes sont sur les arêtes, entre deux coins.'
A_UN = ('Sur chaque arête, retire les $2$ coins : il reste ${{eval:n-2}}$ petit(s) cube(s) par'
        ' arête, pas ${{eval:n-1}}$.')
F_TOUTES = ('Tu as compté tous les petits cubes des faces. Seuls ceux du milieu de chaque face, loin'
            ' des arêtes, ont une seule face peinte.')
F_UNE = ('Tu as compté le milieu d\'une seule face. Le grand cube a $6$ faces.')
F_UN = ('Sur chaque face, retire le tour : il reste un carré de ${{eval:n-2}}$ sur ${{eval:n-2}}$'
        ' petits cubes, pas de ${{eval:n-1}}$ sur ${{eval:n-1}}$.')
Z_ZERO = 'Il reste des petits cubes cachés au cœur du grand cube : eux ne sont pas peints.'
Z_TROIS = ('Tu as pris un cube de ${{eval:n-1}}$ sur chaque arête. Le cœur non peint a ${{eval:n-2}}$'
           ' petits cubes sur chaque arête.')
Z_FACES = ('Tu as compté les petits cubes à une face peinte. Ceux qui n\'ont aucune face peinte'
           ' sont au cœur, cachés.')
ajouter('C-P3-probleme-le-grand-cube-peint', modele(
    'Problème : le grand cube peint', '6-209', N_SOL,
    [saisies(ENONCE_PEINT + '\n\nPetits cubes à $3$ faces peintes : $?$\n\nPetits cubes à $2$ faces'
             ' peintes : $?$',
             [('8', [E('6', K_FACES, 'les 6 faces'), E('4', K_QUATRE, '4 coins'),
                     E('12', K_ARETES, 'les 12 arêtes')]),
              ('{{eval:12*(n-2)}}', [E('{{eval:12*n}}', A_TOUTES, 'arêtes avec les coins'),
                                     E('8', A_COINS, 'les coins'),
                                     E('{{eval:12*(n-1)}}', A_UN, 'un coin retiré par arête')])],
             [r'**$3$ faces peintes** : les petits cubes des coins. Un cube a $' + P('8')
              + r'$ coins.',
              r'**$2$ faces peintes** : sur les $12$ arêtes, sans les coins : ${{n}} - 2 ='
              r' {{eval:n-2}}$ par arête, $12 \times {{eval:n-2}} = ' + P('{{eval:12*(n-2)}}') + '$.'],
             'Où est un petit cube qui touche trois faces du grand cube ? Et deux faces ?',
             [('n', '3..4')]),
     saisies(ENONCE_PEINT + '\n\nPetits cubes à $1$ face peinte : $?$\n\nPetits cubes sans face'
             ' peinte : $?$',
             [('{{eval:6*(n-2)^2}}', [E('{{eval:6*n^2}}', F_TOUTES, 'toutes les faces'),
                                      E('{{eval:(n-2)^2}}', F_UNE, 'une seule face'),
                                      E('{{eval:6*(n-1)^2}}', F_UN, 'un seul rang retiré')]),
              ('{{eval:(n-2)^3}}', [E('0', Z_ZERO, 'aucun'),
                                    E('{{eval:(n-1)^3}}', Z_TROIS, 'cœur trop grand'),
                                    E('{{eval:6*(n-2)^2}}', Z_FACES, 'une face peinte')])],
             [r'**$1$ face peinte** : au milieu de chaque face, un carré de ${{eval:n-2}}$ sur'
              r' ${{eval:n-2}}$ petits cubes ; $6$ faces : $6 \times {{eval:(n-2)^2}} = '
              + P('{{eval:6*(n-2)^2}}') + '$.',
              r'**Aucune face peinte** : le cœur, un cube de ${{eval:n-2}}$ petits cubes sur chaque'
              r' arête : $' + P('{{eval:(n-2)^3}}') + '$.'],
             'Où est un petit cube qui ne touche qu\'une face du grand cube ? Et un qui n\'en touche'
             ' aucune ?', [('n', '3..4')])],
    specs_cases(0, {'n': 4}, [8, 24], [[(6, K_FACES), (4, K_QUATRE), (12, K_ARETES)],
                                       [(48, A_TOUTES), (8, A_COINS), (36, A_UN)]])
    + specs_cases(1, {'n': 3}, [6, 1], [[(54, F_TOUTES), (1, F_UNE), (24, F_UN)],
                                        [(0, Z_ZERO), (8, Z_TROIS), (6, Z_FACES)]]),
    'Problème : grand cube de 3 ou 4 peint puis démonté ; petits cubes à 3, 2, 1, 0 faces peintes'
    ' (erreurs prévues : faces, arêtes, coins, cœur)', delay=150))

# P4 — escalier de n marches, w cubes de large. Hauteurs : rangées identiques « 1 2 … n ».
H_ESC = ('{{if:n==3|{{R3}}|{{if:n==4|{{R4}}|{{if:n==5|{{R5}}|{{R6}}}}}}}}')
VAR_ESC = [('n', '3..6'), ('w', '2..3')]
for _n in range(3, 7):
    _r = ' '.join(str(i) for i in range(1, _n + 1))
    VAR_ESC.append((f'R{_n}', '{{if:w==2|' + _r + ' / ' + _r + '|' + _r + ' / ' + _r + ' / '
                    + _r + '}}'))
VAR_ESC.append(('H', H_ESC))
S_NW = ('Tu as compté une seule pile par marche. La marche numéro $2$ a $2$ cubes de haut, la'
        ' marche numéro $3$ en a $3$…')
S_NNW = ('Tu as compté comme si toutes les marches avaient la hauteur de la plus haute. Les marches'
         ' montent une à une.')
S_LARGE = ('Tu as compté une seule rangée. L\'escalier a ${{w}}$ cubes de large : il y a ${{w}}$'
           ' rangées pareilles.')
ajouter('C-P4-probleme-l-escalier-de-cubes', modele(
    'Problème : l\'escalier de cubes', '6-209', N_SOL,
    [saisies('Cet escalier a ${{n}}$ marches et ${{w}}$ cubes de large. Chaque marche a un cube de'
             ' plus que la précédente.' + cubes('{{H}}', tourner=True).rstrip()
             + '\n\nL\'escalier compte $?$ cubes.',
             [('{{eval:w*n*(n+1)/2}}', [E('{{eval:n*w}}', S_NW, 'une pile par marche'),
                                        E('{{eval:n*n*w}}', S_NNW, 'toutes à la plus haute'),
                                        E('{{eval:n*(n+1)/2}}', S_LARGE, 'une seule rangée')])],
             [r'Une rangée : $1 + 2 + \cdots + {{n}} = {{eval:n*(n+1)/2}}$ cubes.',
              r'${{w}}$ rangées pareilles : ${{w}} \times {{eval:n*(n+1)/2}} = '
              + P('{{eval:w*n*(n+1)/2}}') + '$ cubes.'],
             'Compte d\'abord les cubes d\'une rangée, marche par marche.', VAR_ESC, ['2*w!=n+1'])],
    specs_cases(0, {'n': 4, 'w': 2}, [20], [[(8, S_NW), (32, S_NNW), (10, S_LARGE)]]),
    'Problème : escalier de n marches sur w de large (erreurs prévues : une pile par marche, toutes'
    ' à la plus haute, une seule rangée)', delay=90))


# =============================================================================================
# D. Le centimètre cube · Cours (6-153)
# =============================================================================================

VERSO_C5 = [
    r'Le **volume** d\'un solide, c\'est la place qu\'il occupe.',
    r'Le **centimètre cube**, $1~\unit{cm^3}$, est le volume d\'un cube de $1~\unit{cm}$ d\'arête.',
    r'$\unit{cm}$ pour une longueur, $\unit{cm^2}$ pour une aire, $\unit{cm^3}$ pour un volume.',
    r'Un assemblage de $12$ cubes de $1~\unit{cm}$ d\'arête a un volume de $12~\unit{cm^3}$.'
    + cubes('2 2 2 / 2 2 2').rstrip()]
ajouter('D-C5-cours-carte-le-centimetre-cube', modele(
    'Cours : le centimètre cube', '6-153', N_CONV,
    [carte_v('Qu\'est-ce que le volume d\'un solide ? Qu\'est-ce qu\'un centimètre cube ?', VERSO_C5,
             'Pense à un petit dé à jouer de $1~\\unit{cm}$ de côté.')],
    [], 'Carte de cours : volume = place occupée ; 1 cm³ = cube de 1 cm d\'arête ; cm, cm², cm³ ;'
    ' n cubes de 1 cm → n cm³', cours=True, carte=True))

ajouter('D-C6-vrai-faux-le-centimetre-cube', modele(
    'Vrai ou faux : le centimètre cube', '6-153', N_CONV,
    [vrai_faux('Un cube de $2~\\unit{cm}$ d\'arête a un volume de $2~\\unit{cm^3}$.', False,
               [r'Un cube de $2~\unit{cm}$ d\'arête se remplit de $2 \times 2 \times 2 = 8$ cubes de'
                r' $1~\unit{cm}$ d\'arête.' + cubes('2 2 / 2 2').rstrip(),
                r'Son volume est $8~\unit{cm^3}$, pas $2~\unit{cm^3}$.'],
               'Combien de cubes de $1~\\unit{cm}$ d\'arête faut-il pour le remplir ?'),
     vrai_faux('$1~\\unit{cm^3}$ est le volume d\'un cube de $1~\\unit{cm}$ d\'arête.', True,
               [r'C\'est la définition du centimètre cube.'],
               'Que veut dire « centimètre cube » ?'),
     vrai_faux('Le $\\unit{cm^2}$ sert à mesurer un volume.', False,
               [r'Le $\unit{cm^2}$ mesure une **aire** ; un volume se mesure en $\unit{cm^3}$.'],
               'Une surface ou un solide : que mesure le $\\unit{cm^2}$ ?'),
     vrai_faux('Un pavé formé de ${{n}}$ cubes de $1~\\unit{cm}$ d\'arête, sans trou, a un volume de'
               ' ${{n}}~\\unit{cm^3}$.', True,
               [r'Chaque cube a un volume de $1~\unit{cm^3}$.',
                r'${{n}}$ cubes font ${{n}}~\unit{cm^3}$.'],
               'Quel est le volume d\'un seul de ces cubes ?', [('n', '8|12|18|24|30')])],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, False) + specs_vf(3, True, {'n': 12}),
    'Vrai ou faux : cube de 2 cm ≠ 2 cm³, définition du cm³, cm² ≠ volume, n cubes → n cm³',
    cours=True))


# =============================================================================================
# E. Déterminer un volume · Méthodes et Problèmes (6-155)
# =============================================================================================

ajouter('E-M5-methode-trouver-un-volume', modele(
    'Méthode : trouver le volume d\'un assemblage de cubes', '6-155', N_VOL,
    [choix('Chaque cube a une arête de $1~\\unit{cm}$. Pour trouver le volume de cet assemblage en'
           ' $\\unit{cm^3}$, que fait-on ?' + cubes(H_PILES).rstrip(),
           'On compte ses cubes : chacun fait $1~\\unit{cm^3}$.',
           ['On mesure sa hauteur en $\\unit{cm}$.',
            'On additionne sa longueur, sa largeur et sa hauteur.',
            'On compte les faces de cubes que l\'on voit.'],
           [r'Un cube de $1~\unit{cm}$ d\'arête a un volume de $1~\unit{cm^3}$.',
            r'Le volume en $\unit{cm^3}$ est donc le nombre de cubes, comptés pile par pile.'],
           'Quel est le volume d\'un seul cube ?', PILES, ['a+b+c>d+f+g']),
     choix('Chaque cube a une arête de $1~\\unit{cm}$. Ce pavé plein a ${{p}}$ rangées de ${{l}}$'
           ' cubes sur ${{h}}$ étages. Quel calcul donne son volume en $\\unit{cm^3}$ ?'
           + cubes('{{H}}').rstrip(),
           '${{l}} \\times {{p}} \\times {{h}}$',
           ['${{l}} + {{p}} + {{h}}$', '${{l}} \\times {{p}}$',
            'On compte les cubes que l\'on voit.'],
           [r'Un étage : ${{p}}$ rangées de ${{l}}$ cubes, ${{l}} \times {{p}}$ cubes.',
            r'${{h}}$ étages : ${{l}} \times {{p}} \times {{h}}$ cubes, donc autant de'
            r' $\unit{cm^3}$.'],
           'Combien de cubes dans un étage ? Combien d\'étages ?', PAVE)],
    specs_choix(0, 'compter les cubes', ['hauteur', 'somme des dimensions', 'faces visibles'],
                {'a': 3, 'b': 2, 'c': 2, 'd': 1, 'f': 2, 'g': 1})
    + specs_choix(1, 'l × p × h', ['l + p + h', 'l × p', 'cubes visibles'],
                  {'l': 3, 'p': 2, 'h': 2}),
    'Choix de la démarche : volume en cm³ = nombre de cubes de 1 cm ; pavé : l × p × h (pièges :'
    ' hauteur, somme des dimensions, un étage, cubes visibles)', delay=45))

B_SOMME = ('Tu as additionné les trois dimensions. Le volume compte les cubes : ceux d\'un étage,'
           ' puis le nombre d\'étages.')
B_ETAGE = 'Tu as compté un seul étage. La boîte a ${{h}}$ étages de cubes.'
B_FACE = ('Tu as compté les cubes de la face de devant. Il y a ${{l}}$ rangées pareilles, de'
          ' l\'avant à l\'arrière.')
ajouter('E-P5-probleme-ranger-des-cubes-dans-une-boite', modele(
    'Problème : ranger des cubes dans une boîte', '6-155', N_VOL,
    [saisies('Une boîte en forme de pavé mesure ${{L}}~\\unit{cm}$ de long, ${{l}}~\\unit{cm}$ de'
             ' large et ${{h}}~\\unit{cm}$ de haut. On la remplit exactement de cubes de'
             ' $1~\\unit{cm}$ d\'arête.\n\nLe volume de la boîte est $?~\\unit{cm^3}$.',
             [('{{eval:L*l*h}}', [E('{{eval:L+l+h}}', B_SOMME, 'somme des dimensions'),
                                  E('{{eval:L*l}}', B_ETAGE, 'un seul étage'),
                                  E('{{eval:L*h}}', B_FACE, 'face de devant')])],
             [r'Au fond de la boîte, un étage : ${{l}}$ rangées de ${{L}}$ cubes,'
              r' ${{L}} \times {{l}} = {{eval:L*l}}$ cubes.',
              r'${{h}}$ étages : ${{eval:L*l}} \times {{h}} = {{eval:L*l*h}}$ cubes.',
              r'Chaque cube fait $1~\unit{cm^3}$ : le volume est $' + P('{{eval:L*l*h}}')
              + r'~\unit{cm^3}$.'],
             'Combien de cubes tiennent au fond de la boîte ? Combien d\'étages ?',
             [('L', '4..8'), ('l', '2..6'), ('h', '2..5')], ['L>l', 'l!=h', 'L!=h', 'L+l+h!=L*l', 'L+l+h!=L*h'])],
    specs_cases(0, {'L': 6, 'l': 3, 'h': 2}, [36], [[(11, B_SOMME), (18, B_ETAGE), (12, B_FACE)]]),
    'Problème : volume d\'une boîte L × l × h remplie de cubes de 1 cm (erreurs prévues : somme des'
    ' dimensions, un étage, face de devant)', delay=90))

U_OUBLI = 'Tu as trouvé le volume de la boîte pleine. On a déjà utilisé ${{n}}$ morceaux.'
U_COUCHE = 'Tu as compté une seule couche. La boîte en a $3$.'
U_PLUS = 'Les morceaux utilisés ne sont plus dans la boîte : on les retire, on ne les ajoute pas.'
ajouter('E-P6-probleme-la-boite-de-sucres', modele(
    'Problème : la boîte de sucres', '6-155', N_VOL,
    [saisies('Une boîte de sucres contient $3$ couches. Chaque couche a ${{a}}$ rangées de ${{b}}$'
             ' morceaux. Chaque morceau est un cube de $1~\\unit{cm^3}$. On a utilisé ${{n}}$'
             ' morceaux.\n\nIl reste $?~\\unit{cm^3}$ de sucre dans la boîte.',
             [('{{eval:3*a*b-n}}', [E('{{eval:3*a*b}}', U_OUBLI, 'morceaux utilisés oubliés'),
                                    E('{{eval:a*b-n}}', U_COUCHE, 'une seule couche'),
                                    E('{{eval:3*a*b+n}}', U_PLUS, 'morceaux ajoutés')])],
             [r'Une couche : ${{a}} \times {{b}} = {{eval:a*b}}$ morceaux. Trois couches :'
              r' $3 \times {{eval:a*b}} = {{eval:3*a*b}}$ morceaux.',
              r'Il en reste ${{eval:3*a*b}} - {{n}} = {{eval:3*a*b-n}}$, chacun de $1~\unit{cm^3}$ :'
              r' $' + P('{{eval:3*a*b-n}}') + r'~\unit{cm^3}$.'],
             'Combien de morceaux dans la boîte pleine ?',
             [('a', '3..6'), ('b', '3..6'), ('n', '5..15')], ['a*b>n'])],
    specs_cases(0, {'a': 4, 'b': 5, 'n': 7}, [53], [[(60, U_OUBLI), (13, U_COUCHE),
                                                       (67, U_PLUS)]]),
    'Problème : 3 couches de a × b sucres de 1 cm³, n utilisés ; volume restant (erreurs prévues :'
    ' n oublié, une couche, n ajouté)', delay=90))


# =============================================================================================
# F. Comparer des volumes · Cours et Méthode (6-154)
# =============================================================================================

ajouter('F-C7-vrai-faux-comparer-des-volumes', modele(
    'Vrai ou faux : comparer des volumes', '6-154', N_VOL,
    [vrai_faux('Les cubes sont tous identiques. L\'assemblage le plus haut a le plus grand volume.'
               '\n\n**Assemblage A**' + cubes('{{h}}').rstrip()
               + '\n\n**Assemblage B**' + cubes('{{R}} / {{R}}').rstrip(), False,
               [r'A compte ${{h}}$ cubes ; B compte ${{eval:2*l}}$ cubes.',
                r'Le plus haut n\'est pas le plus grand : on compare les volumes en comptant les'
                r' cubes.'],
               'Compte les cubes de chaque assemblage.',
               [('h', '3..4'), ('l', '3..4'),
                ('R', '{{if:l==3|1 1 1|1 1 1 1}}')]),
     vrai_faux('Deux assemblages de $8$ cubes identiques ont le même volume, même s\'ils n\'ont pas'
               ' la même forme.', True,
               [r'Le volume, c\'est la place occupée : $8$ cubes identiques occupent la même place,'
                r' quelle que soit leur disposition.'],
               'Si tu déplaces les cubes, la place qu\'ils occupent change-t-elle ?'),
     vrai_faux('Pour comparer les volumes de deux assemblages de cubes identiques, on compte leurs'
               ' cubes.', True,
               [r'Chaque cube a le même volume : celui qui a le plus de cubes a le plus grand'
                r' volume.'],
               'Les cubes sont identiques : que suffit-il de comparer ?'),
     vrai_faux('$10$ gros cubes et $10$ petits cubes ont le même volume.', False,
               [r'Un gros cube occupe plus de place qu\'un petit.',
                r'On ne compare en comptant les cubes que si les cubes sont **identiques**.'],
               'Un gros cube et un petit cube occupent-ils la même place ?')],
    specs_vf(0, False, {'h': 4, 'l': 3, 'R': '1 1 1'}) + specs_vf(1, True) + specs_vf(2, True)
    + specs_vf(3, False),
    'Vrai ou faux : le plus haut n\'est pas le plus grand, même nombre de cubes = même volume,'
    ' compter les cubes, cubes de tailles différentes', cours=True))

ajouter('F-M6-methode-comparer-deux-volumes', modele(
    'Méthode : comparer les volumes de deux assemblages', '6-154', N_VOL,
    [choix('Les cubes sont tous identiques. Pour savoir lequel de ces deux assemblages a le plus'
           ' grand volume, que fait-on ?\n\n**Assemblage A**' + cubes(H_PILES).rstrip()
           + '\n\n**Assemblage B**' + cubes('{{H}}').rstrip(),
           'On compte les cubes de chacun, puis on compare.',
           ['On compare leurs hauteurs.', 'On compare la place qu\'ils prennent au sol.',
            'On compare les cubes que l\'on voit.'],
           [r'Les cubes sont identiques : le volume d\'un assemblage dépend seulement de son nombre'
            r' de cubes.',
            r'Le plus haut, ou le plus large au sol, n\'a pas forcément le plus de cubes ; et des'
            r' cubes sont cachés.'],
           'Qu\'est-ce qui fait la place occupée par un assemblage ?', PILES + PAVE)],
    specs_choix(0, 'compter les cubes', ['hauteurs', 'place au sol', 'cubes visibles'],
                {'a': 3, 'b': 2, 'c': 2, 'd': 1, 'f': 2, 'g': 1, 'l': 3, 'p': 2, 'h': 2}),
    'Choix de la démarche : comparer deux volumes en comptant les cubes (pièges : hauteurs, place'
    ' au sol, cubes visibles)', delay=45))


# ---------------------------------------------------------------------------------------------
# Specs des étapes à ranger (ordre affiché relevé par ranger-attendus.ts)
# ---------------------------------------------------------------------------------------------

for _nom, _m in MODELES:
    if _nom.startswith('A-M2'):
        _m['testSpecs'] = specs_ranger(0, ORDRE_M2, {'a': 3, 'b': 2, 'c': 2, 'd': 2, 'f': 1,
                                                     'g': 1, 'm': 1, 'n': 1, 'q': 1})
    if _nom.startswith('B-M4'):
        _m['testSpecs'] = specs_ranger(0, ORDRE_M4)


# ---------------------------------------------------------------------------------------------
# Vérification des plages, sur tous les tirages : par case, réponse et erreurs distinctes et
# positives (les conditions des modèles sont recopiées ici).
# ---------------------------------------------------------------------------------------------


def controle(nom, cases, n):
    for i, cs in enumerate(cases):
        assert len(set(cs)) == len(cs), (nom, i, cs)
        assert min(cs) >= 0, (nom, 'négatif', i, cs)
    return n + 1


def verifier_plages():
    n = 0
    R = range
    for t, (H, F, D, mx, mn) in zip(TABLES, INFO):
        reel = sum(map(sum, H))
        assert mn <= reel <= mx and min(F + D) >= 1, t
        n = controle('P1', [[mx, sum(F) + sum(D), sum(F), 9 * max(F)]], n)
        n = controle('P2', [[mn, mx, sum(F) + sum(D), 9]], n)
    for k in (3, 4):
        n = controle('P3 v1', [[8, 6, 4, 12], [12 * (k - 2), 12 * k, 8, 12 * (k - 1)]], n)
        n = controle('P3 v2', [[6 * (k - 2) ** 2, 6 * k ** 2, (k - 2) ** 2, 6 * (k - 1) ** 2],
                               [(k - 2) ** 3, 0, (k - 1) ** 3, 6 * (k - 2) ** 2]], n)
    for k in R(3, 7):
        for w in R(2, 4):
            if 2 * w == k + 1:
                continue
            n = controle('P4', [[w * k * (k + 1) // 2, k * w, k * k * w, k * (k + 1) // 2]], n)
    for L in R(4, 9):
        for l in R(2, 7):
            for h in R(2, 6):
                if L > l and l != h and L != h and L + l + h not in (L * l, L * h):
                    n = controle('P5', [[L * l * h, L + l + h, L * l, L * h]], n)
    for a in R(3, 7):
        for b in R(3, 7):
            for m in R(5, 16):
                if a * b > m:
                    n = controle('P6', [[3 * a * b - m, 3 * a * b, a * b - m, 3 * a * b + m]], n)
    print('plages vérifiées :', n, 'tirages')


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


verifier_plages()
for nom, m in MODELES:
    ecrire(nom, m)
print(len(MODELES), 'modèles écrits dans', DOSSIER)
