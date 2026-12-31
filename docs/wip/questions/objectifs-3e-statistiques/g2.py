"""Écrit les 9 modèles neufs du groupe « Boîtes à moustaches » (objectifs 6 à 9), 3e.

« On est sûr que » (O9b) : une médiane sous 12 n'interdit pas que la moitié exacte des élèves aient 12 ou plus.

Usage : python3 docs/wip/questions/objectifs-3e-statistiques/g2.py scripts/questions/3e-objectifs-statistiques-boites
"""
import sys

from commun import BOITE, G, case, coller, cumuls, distinctes, effectifs, err, ev, groupe, qcm, rang, spec, val, var, variation

modele = groupe(sys.argv[1], BOITE, G)
CINQ = ['lo', 'qa', 'me', 'qc', 'hi']


def boite(axe, titre, lignes, fin='description: Boîte à moustaches, de gauche à droite : minimum, premier quartile, médiane, troisième quartile, maximum.'):
    """`lignes` : [(nom, préfixe des cinq variables)]."""
    return ('```boite-a-moustaches\naxe: %s\ntitre: %s\n' % (axe, titre) + ''.join('%s = %s\n' % (nom, ' ; '.join('{{%s%s}}' % (p, c) for c in CINQ)) for nom, p in lignes)
            + fin + '\n```')


def cinq(depart, pas, p='', ecart='1..4'):
    """Minimum, quartiles, médiane, maximum sur les graduations ; `depart` : graduations sautées, `pas` : valeur d'une graduation."""
    base, n = depart
    return [var(p + 'u', n)] + [var(f'{p}g{i}', ecart) for i in range(1, 5)] + [
        var(p + 'lo', f'eval:{base}+{pas}*{p}u'), var(p + 'qa', f'eval:{p}lo+{pas}*{p}g1'), var(p + 'me', f'eval:{p}qa+{pas}*{p}g2'),
        var(p + 'qc', f'eval:{p}me+{pas}*{p}g3'), var(p + 'hi', f'eval:{p}qc+{pas}*{p}g4')]


CONTEXTES = {
    'trajet': ('La boîte à moustaches résume la durée du trajet, en minutes, des élèves d\'une classe.', '0 à 50, de 2 en 2', 'Durée du trajet (min)', 'Trajet', (0, '1..6'), 2),
    'notes': ('La boîte à moustaches résume les notes sur $20$ d\'une classe à un contrôle.', '0 à 20', 'Note sur 20', 'Notes', (0, '1..4'), 1),
    'taille': ('La boîte à moustaches résume la taille, en centimètres, des élèves d\'un collège.', '130 à 190, de 5 en 5', 'Taille (cm)', 'Tailles', (130, '0..2'), 5),
}


def de(contexte, ecart='1..4'):
    texte, axe, titre, nom, depart, pas = CONTEXTES[contexte]
    return texte + '\n\n' + boite(axe, titre, [(nom, '')]), cinq(depart, pas, ecart=ecart if contexte != 'taille' else '1..2')


JEU = {'u': 2, 'g1': 3, 'g2': 2, 'g3': 4, 'g4': 1}
JEU_T = {'u': 1, 'g1': 2, 'g2': 1, 'g3': 2, 'g4': 2}

# --- Objectif 6 : lire une boîte ------------------------------------------------------------------------------------
H6 = 'La boîte va d\'un quartile à l\'autre, et un trait la partage. Les moustaches vont jusqu\'à la plus petite et la plus grande valeur.'
BOUT = 'C\'est le bout d\'une moustache : le quartile est au bord de la boîte.'
TRAIT = 'C\'est le trait à l\'intérieur de la boîte, donc la médiane.'
BORD = 'C\'est un bord de la boîte, donc un quartile : la médiane est le trait à l\'intérieur.'
INVERSE = 'Tu as échangé les deux quartiles : le premier est le plus petit.'


def lire(contexte):
    texte, variables = de(contexte)
    return variation(f'{texte}\n\nLa médiane est $?$. Le premier quartile est $Q_1=?$ et le troisième quartile est $Q_3=?$.', variables,
                     [case('{{me}}', [err('{{qa}}', 'Premier quartile', BORD), err('{{qc}}', 'Troisième quartile', BORD), err('{{lo}}', 'Minimum', 'C\'est le bout d\'une moustache : la médiane est le trait à l\'intérieur de la boîte.')]),
                      case('{{qa}}', [err('{{lo}}', 'Minimum', BOUT), err('{{me}}', 'Médiane', TRAIT), err('{{qc}}', 'Quartiles échangés', INVERSE)]),
                      case('{{qc}}', [err('{{hi}}', 'Maximum', BOUT), err('{{me}}', 'Médiane', TRAIT), err('{{qa}}', 'Quartiles échangés', INVERSE)])],
                     ['Le trait à l\'intérieur de la boîte donne la médiane : ${{me}}$.', 'Le bord gauche de la boîte donne $Q_1={{qa}}$, le bord droit donne $Q_3={{qc}}$.'], H6)


modele('O6a-mediane-quartiles', 'Lire une boîte à moustaches : cas 1', 'Médiane, premier et troisième quartiles.', '3-062',
       [lire('trajet'), lire('notes'), lire('taille')], [JEU, JEU, JEU_T], delay=60)


def etendue(contexte, phrase):
    texte, variables = de(contexte)
    return variation(f'{texte}\n\n{phrase}', variables,
                     [case(ev('hi-lo'), [err(ev('qc-qa'), 'Longueur de la boîte', 'C\'est la longueur de la boîte : l\'étendue va du bout d\'une moustache au bout de l\'autre.'),
                                        err('{{hi}}', 'Maximum', 'C\'est la plus grande valeur : l\'étendue est un écart, il faut lui retirer la plus petite.'),
                                        err(ev('hi-qa'), 'Début de la boîte', 'Tu es parti du bord de la boîte : pars du bout de la moustache.')])],
                     ['Les bouts des moustaches donnent la plus petite valeur, ${{lo}}$, et la plus grande, ${{hi}}$.', '${{hi}}-{{lo}}=%s$' % ev('hi-lo')],
                     'L\'étendue est l\'écart entre la plus petite et la plus grande valeur. Où les lit-on sur ce dessin ?', distinctes('hi-lo', 'qc-qa', 'hi', 'hi-qa'))


modele('O6b-etendue', 'Lire une boîte à moustaches : cas 2', 'L\'étendue.', '3-062',
       [etendue('trajet', 'L\'étendue de ces durées est de $?$ minutes.'), etendue('notes', 'L\'étendue de ces notes est $?$.'), etendue('taille', 'L\'étendue de ces tailles est de $?~\\unit{cm}$.')],
       [JEU, JEU, JEU_T], delay=60)

# --- Objectif 7 : part des valeurs entre deux repères ----------------------------------------------------------------
H7 = 'Les cinq repères partagent la série en quatre parties. Chacune contient environ un quart des valeurs, qu\'elle soit longue ou courte.'
LONGUEUR = 'Tu as comparé des longueurs : une partie longue contient autant de valeurs qu\'une partie courte, environ un quart.'
RESTE = 'C\'est la part des autres élèves, ceux qui ne sont pas entre ces deux valeurs.'
TROP = 'Tu as compté une partie de trop : compte les parties entre les deux valeurs, pas les repères.'
MOINS = 'Il manque une partie : compte toutes celles qui sont entre les deux valeurs.'
NOMS = {'lo': 'le minimum', 'qa': '$Q_1$', 'me': 'la médiane', 'qc': '$Q_3$', 'hi': 'le maximum'}


def part(contexte, phrase, i, j, nombre=False):
    """Part des valeurs entre les repères i et j. `nombre` : en élèves, sur N."""
    texte, variables = de(contexte)
    a, b, n = CINQ[i], CINQ[j], j - i
    f = (lambda x: 'N*(%s)/100' % x) if nombre else (lambda x: x)
    juste, plus, moins, reste = f(str(25 * n)), f(str(25 * n + 25)), f(str(25 * n - 25)), f(str(100 - 25 * n))
    longueur = f'round(100*({b}-{a})/(hi-lo))'
    erreurs = []
    if n < 3:
        erreurs.append(err(ev(plus), 'Une partie de trop', TROP))
    if n == 3:
        erreurs.append(err(ev(reste), 'Les autres élèves', RESTE))
    if n > 1:
        erreurs.append(err(ev(moins), 'Une partie oubliée', MOINS))
    conditions = distinctes(*[e['answer'][7:-2] for e in erreurs], juste, *([] if nombre else [longueur]))
    if nombre:
        # Une classe : 20 à 32 élèves ; un collège : 160 à 600
        variables = [var('k', '40..150' if contexte == 'taille' else '5..8'), var('N', 'eval:4*k')] + variables
        erreurs.append(err(ev(str(25 * n)), 'Pourcentage', 'C\'est le pourcentage : calcule ce qu\'il représente parmi ces élèves.'))
        conditions += ['N != 100'] + [f'({e["answer"][7:-2]}) - ({25 * n}) != 0' for e in erreurs[:-1]]
    else:
        erreurs.append(err(ev(longueur), 'Longueurs comparées', LONGUEUR))
    etapes = ['${{%s}}$ est %s et ${{%s}}$ est %s.' % (a, NOMS[a], b, NOMS[b]),
              ('Entre les deux, il y a %s de la boîte à moustaches : environ $%d\\,\\%%$ des valeurs.' % ({1: 'une seule partie', 2: 'deux parties', 3: 'trois parties'}[n], 25 * n))]
    if nombre:
        etapes.append('$\\dfrac{ %d }{100}\\times {{N}}=%s$' % (25 * n, ev(juste)))
    return variation(f'{texte}\n\n{phrase % ("${{%s}}$" % a, "${{%s}}$" % b)}', variables, [case(ev(juste), erreurs)], etapes, H7, conditions)


P_TRAJET, P_NOTES, P_TAILLE = 'Environ $?\\,\\%%$ des élèves mettent entre %s et %s minutes.', 'Environ $?\\,\\%%$ des élèves ont entre %s et %s.', 'Environ $?\\,\\%%$ des élèves mesurent entre %s et %s centimètres.'
modele('O7a-pourcentage', 'Dire quelle part des valeurs est entre deux repères : cas 1', 'En pourcentage.', '3-062',
       [part('trajet', P_TRAJET, 1, 4), part('notes', P_NOTES, 1, 3), part('trajet', P_TRAJET, 2, 3), part('taille', P_TAILLE, 0, 2)],
       [JEU, JEU, JEU, {'u': 1, 'g1': 2, 'g2': 2, 'g3': 1, 'g4': 1}], delay=60)
N_TRAJET, N_NOTES, N_TAILLE = 'Il y a ${{N}}$ élèves. Environ $?$ d\'entre eux mettent entre %s et %s minutes.', 'Il y a ${{N}}$ élèves. Environ $?$ d\'entre eux ont entre %s et %s.', 'Il y a ${{N}}$ élèves. Environ $?$ d\'entre eux mesurent entre %s et %s centimètres.'
modele('O7b-nombre-d-eleves', 'Dire quelle part des valeurs est entre deux repères : cas 2', 'En nombre d\'élèves, l\'effectif total étant donné.', '3-062',
       [part('notes', N_NOTES, 1, 3, True), part('trajet', N_TRAJET, 0, 3, True), part('taille', N_TAILLE, 0, 1, True), part('trajet', N_TRAJET, 2, 4, True)],
       [{'k': 7, **JEU}, {'k': 7, **JEU}, {'k': 90, **JEU_T}, {'k': 7, **JEU}], delay=75)

# --- Objectif 8 : construire une boîte ------------------------------------------------------------------------------
H8 = 'Place d\'abord la plus petite et la plus grande valeur, puis la médiane et les deux quartiles.'
DESSIN = 'La boîte va de $Q_1$ à $Q_3$, avec un trait à la médiane. Les moustaches vont jusqu\'au minimum et au maximum.'


def a_construire(axe, titre, nom):
    return boite(axe, titre, [(nom, '')], 'placer: ' + nom)


def geste(vi, jeu, justes, fausses):
    """Specs d'une boîte à construire : la bonne, puis des erreurs [(nom, cinq valeurs)]."""
    t = lambda v: [str(x) for x in v]  # noqa: E731
    return [spec('juste', vi, t(justes), 'correct', jeu)] + [spec('Erreur : ' + n, vi, t(f), 'incorrect', jeu) for n, f in fausses]


def donnes(texte, ordre, axe, titre, nom, depart, pas):
    noms = {'lo': 'le minimum est ${{lo}}$', 'qa': 'le premier quartile est ${{qa}}$', 'me': 'la médiane est ${{me}}$', 'qc': 'le troisième quartile est ${{qc}}$', 'hi': 'le maximum est ${{hi}}$'}
    return variation(texte + '\n\n' + '\n'.join('- ' + noms[c] + (' ;' if c != ordre[-1] else '.') for c in ordre) + '\n\nConstruis la boîte à moustaches de cette série.\n\n' + a_construire(axe, titre, nom),
                     cinq(depart, pas), [], [DESSIN, 'De gauche à droite : ${{lo}}$, ${{qa}}$, ${{me}}$, ${{qc}}$ et ${{hi}}$.'], H8)


modele('O8a-indicateurs', 'Construire la boîte à moustaches d\'une série : cas 1', 'Les cinq indicateurs sont donnés, dans le désordre.', '3-030',
       [donnes('On a relevé la durée du trajet, en minutes, des élèves d\'une classe :', ['me', 'hi', 'qa', 'lo', 'qc'], '0 à 50, de 2 en 2', 'Durée du trajet (min)', 'Trajet', (0, '1..6'), 2),
        donnes('Voici un résumé des notes sur $20$ d\'une classe :', ['qc', 'lo', 'me', 'qa', 'hi'], '0 à 20', 'Note sur 20', 'Notes', (0, '1..4'), 1)],
       [JEU, JEU], en_plus=geste(0, JEU, [4, 10, 14, 22, 24], [('Q1 et Q3 échangés', [4, 22, 14, 10, 24]), ('moustaches oubliées', [10, 10, 14, 22, 22])])
       + geste(1, JEU, [2, 5, 7, 11, 12], [('Q1 et Q3 échangés', [2, 11, 7, 5, 12]), ('ordre de l\'énoncé', [11, 2, 7, 5, 12])]), delay=120)

PERMUTATIONS = {8: [5, 2, 8, 1, 6, 3, 7, 4], 9: [6, 3, 9, 1, 7, 4, 8, 2, 5], 11: [7, 3, 10, 1, 6, 11, 4, 8, 2, 9, 5]}


def liste(texte, n, axe, titre, nom, x1, saut, pas=1):
    """n valeurs écrites en désordre ; x1 < … < xn (égalités permises par `saut`), sur les graduations."""
    v = [var('x1', x1)]
    for i in range(2, n + 1):
        v += [var(f'd{i}', saut), var(f'x{i}', f'eval:x{i - 1}+{pas}*d{i}')]
    r1, r3 = (n + 3) // 4, (3 * n + 3) // 4
    milieu = f'x{(n + 1) // 2}' if n % 2 else f'(x{n // 2}+x{n // 2 + 1})/2'
    v += [var('lo', 'eval:x1'), var('qa', f'eval:x{r1}'), var('me', f'eval:{milieu}'), var('qc', f'eval:x{r3}'), var('hi', f'eval:x{n}')]
    rangee = coller(' ; '.join('${{x%d}}$' % i for i in range(1, n + 1)))
    mediane = (f'La médiane, valeur de rang ${(n + 1) // 2}$, est ${{{{me}}}}$.' if n % 2 else f'La médiane, au milieu des valeurs de rangs ${n // 2}$ et ${n // 2 + 1}$, est ${{{{me}}}}$.')
    return variation(f'{texte}\n\n' + coller(' ; '.join('${{x%d}}$' % i for i in PERMUTATIONS[n])) + '\n\nConstruis la boîte à moustaches de cette série.\n\n' + a_construire(axe, titre, nom), v, [],
                     [f'On range les ${n}$ valeurs : {rangee}.', mediane, f'La valeur de rang ${r1}$ donne $Q_1={{{{qa}}}}$. La valeur de rang ${r3}$ donne $Q_3={{{{qc}}}}$.', DESSIN],
                     'Range d\'abord les valeurs dans l\'ordre croissant. Cherche ensuite la médiane et les quartiles par leurs rangs.',
                     ['qa < me', 'me < qc'] + ([] if n % 2 else [f'mod(x{n // 2}+x{n // 2 + 1},{2 * pas}) == 0']))


L9 = {'x1': 3, **dict(zip([f'd{i}' for i in range(2, 10)], [2, 2, 1, 2, 1, 1, 2, 2]))}  # 3 5 7 8 10 11 12 14 16
L11 = {'x1': 2, **dict(zip([f'd{i}' for i in range(2, 12)], [1, 2, 1, 2, 1, 2, 1, 2, 1, 2]))}  # 2 3 5 6 8 9 11 12 14 15 17
L8 = {'x1': 6, **dict(zip([f'd{i}' for i in range(2, 9)], [1, 2, 1, 2, 1, 3, 1]))}  # ×2 : 6 8 12 14 18 20 26 28
modele('O8b-liste-de-valeurs', 'Construire la boîte à moustaches d\'une série : cas 2', 'La série est écrite, non rangée.', '3-030',
       [liste('Voici les notes sur $20$ de $9$ élèves.', 9, '0 à 20', 'Note sur 20', 'Notes', '1..4', '0..2'),
        liste('Voici les notes sur $20$ de $11$ élèves.', 11, '0 à 20', 'Note sur 20', 'Notes', '1..3', '0|1|1|2'),
        liste('Voici la durée du trajet, en minutes, de $8$ élèves.', 8, '0 à 50, de 2 en 2', 'Durée du trajet (min)', 'Trajet', '2|4|6|8', '1..3', 2)],
       [L9, L11, L8], en_plus=geste(0, L9, [3, 7, 10, 12, 16], [('liste non rangée', [3, 7, 7, 14, 16]), ('minimum oublié', [7, 7, 10, 12, 16])])
       + geste(1, L11, [2, 5, 9, 14, 17], [('Q1 trop tôt', [2, 3, 9, 14, 17])]) + geste(2, L8, [6, 8, 16, 20, 28], [('une seule valeur centrale', [6, 8, 14, 20, 28])]), delay=240)


def tableau_(texte, entete, axe, titre, nom, x0):
    v = [var('x0', x0), var('s', '1|1')] + [var(f'n{i}', '1..6') for i in range(1, 6)] + [var('h', '1..3'), var('n6', 'eval:2*h-mod(n1+n2+n3+n4+n5+1,2)')] + cumuls(6)
    v += [var('ra', 'eval:floor((c6+3)/4)'), var('rb', 'eval:(c6+1)/2'), var('rc', 'eval:floor((3*c6+3)/4)'), var('lo', 'eval:x0'), var('qa', 'eval:x0+' + rang('ra', 6)), var('me', 'eval:x0+' + rang('rb', 6)),
          var('qc', 'eval:x0+' + rang('rc', 6)), var('hi', 'eval:x0+5')]
    return variation(f'{texte}\n\n{effectifs(entete, 6)}\n\nConstruis la boîte à moustaches de cette série.\n\n{a_construire(axe, titre, nom)}', v, [],
                     ['L\'effectif total est ${{c6}}$. Effectifs cumulés : ' + coller(' ; '.join('${{c%d}}$' % i for i in range(1, 7))) + '.', 'La médiane, valeur de rang ${{rb}}$, est ${{me}}$.',
                      'La valeur de rang ${{ra}}$ donne $Q_1={{qa}}$. La valeur de rang ${{rc}}$ donne $Q_3={{qc}}$.', 'Le minimum est ${{lo}}$ et le maximum est ${{hi}}$.', DESSIN],
                     'Calcule les effectifs cumulés. Ils aident à trouver la médiane et les quartiles ; le minimum et le maximum se lisent dans le tableau.', ['qa < me', 'me < qc'])


T1 = {'x0': 37, 's': 1, 'n1': 2, 'n2': 5, 'n3': 4, 'n4': 3, 'n5': 4, 'h': 1}  # N = 19 : rangs 5, 10, 15
modele('O8c-tableau-d-effectifs', 'Construire la boîte à moustaches d\'une série : cas 3', 'La série est donnée par un tableau d\'effectifs.', '3-030',
       [tableau_('Voici les pointures des adhérents d\'un club de basket.', 'Pointure', '32 à 46', 'Pointure', 'Pointures', '34..39'),
        tableau_('On a demandé à des élèves combien de livres ils ont lus cet été.', 'Livres lus', '0 à 12', 'Livres lus', 'Livres', '0..4')],
       [T1, {**T1, 'x0': 1}], en_plus=geste(0, T1, [37, 38, 39, 41, 42], [('médiane du tableau, sans les effectifs', [37, 38, 40, 41, 42]), ('minimum et maximum oubliés', [38, 38, 39, 41, 41])])
       + geste(1, {**T1, 'x0': 1}, [1, 2, 3, 5, 6], [('Q1 et Q3 échangés', [1, 5, 3, 2, 6])]), delay=240)

# --- Objectif 9 : comparer deux séries -------------------------------------------------------------------------------
NIVEAU = 'Pour comparer les médianes, compare les traits à l\'intérieur des boîtes.'
ETENDUE = 'L\'étendue va du bout d\'une moustache au bout de l\'autre : ne compare pas les longueurs des boîtes.'
DEUX = 'description: Deux boîtes à moustaches, une pour chaque série.'


def comparer(texte, axe, titre, a, b, art, pas, depart, piege):
    """`piege` : la série à la plus longue boîte (ou deux boîtes égales) n'a pas la plus grande étendue."""
    noms = [a, b]
    options = [coller(f'Plus grande médiane : {art}{noms[i]} ; plus grande étendue : {art}{noms[j]}') for i in (0, 1) for j in (0, 1)]
    return qcm(f'{texte}\n\n{boite(axe, titre, [(a[0].upper() + a[1:], "a"), (b[0].upper() + b[1:], "b")], DEUX)}\n\nQuelle réponse est juste ?', options, '{{eval:2*u+r}}',
               {'{{eval:2*u+1-r}}': ('Étendues échangées', ETENDUE), '{{eval:2*(1-u)+r}}': ('Médianes échangées', NIVEAU), '{{eval:2*(1-u)+1-r}}': ('Tout échangé', NIVEAU)},
               cinq(depart, pas, 'a') + cinq(depart, pas, 'b') + [var('u', 'eval:min(max(bme-ame,0),1)'), var('r', 'eval:min(max((bhi-blo)-(ahi-alo),0),1)')],
               [f'Médianes : ${{{{ame}}}}$ pour {art}{a} et ${{{{bme}}}}$ pour {art}{b}.', f'Étendues : ${{{{ahi}}}}-{{{{alo}}}}={{{{eval:ahi-alo}}}}$ pour {art}{a} et ${{{{bhi}}}}-{{{{blo}}}}={{{{eval:bhi-blo}}}}$ pour {art}{b}.'],
               'La médiane est le trait dans la boîte. L\'étendue se lit d\'un bout à l\'autre des moustaches.',
               ['ame != bme', 'ahi - alo != bhi - blo'] + (['((ahi-alo)-(bhi-blo))*((aqc-aqa)-(bqc-bqa)) <= 0'] if piege else []), melanger=False)


CMP = {'au': 2, 'ag1': 4, 'ag2': 1, 'ag3': 1, 'ag4': 4, 'bu': 3, 'bg1': 1, 'bg2': 2, 'bg3': 3, 'bg4': 1}
modele('O9a-mediane-et-etendue', 'Comparer deux séries avec leurs boîtes à moustaches : cas 1', 'La plus grande médiane et la plus grande étendue.', '3-062',
       [comparer('Ces boîtes à moustaches résument les notes sur $20$ de deux classes au même contrôle.', '0 à 20', 'Note sur 20', '3e A', '3e B', 'la ', 1, (0, '1..4'), True),
        comparer('Ces boîtes à moustaches résument la durée du trajet, en minutes, des élèves de deux collèges.', '0 à 50, de 2 en 2', 'Durée du trajet (min)', 'collège A', 'collège B', 'le ', 2, (0, '1..6'), False)],
       [CMP, CMP], delay=75)


def seuil(quoi, mot):
    """La classe juste (g = 0 : A, g = 1 : B) a son repère `quoi` au seuil t ; l'autre l'a au-dessous, mais monte plus haut."""
    if quoi == 'me':  # classe juste : médiane t ; l'autre : médiane sous t, troisième quartile au moins t, maximum plus grand
        x = {'lo': 't-e1-e2', 'qa': 't-e1', 'me': 't', 'qc': 't+e3', 'hi': 't+e3+1'}
        y = {'lo': 't-w-f1-f2', 'qa': 't-w-f1', 'me': 't-w', 'qc': 't+f3', 'hi': 't+e3+1+f4'}
    else:
        x = {'lo': 't-e1', 'qa': 't', 'me': 't+e2', 'qc': 't+e2+e3', 'hi': 't+e2+e3+1'}
        y = {'lo': 't-w-f1', 'qa': 't-w', 'me': 't+f2-1', 'qc': 't+f2+f3', 'hi': 't+max(e2+e3,f2+f3)+1+f4'}
    v = [var('g', '0..1'), var('t', '10..12')] + [var(f'e{i}', '1..2') for i in range(1, 4)] + [var('w', '1..2')] + [var(f'f{i}', '1..2') for i in range(1, 5)]
    v += [var('a' + c, f'eval:(1-g)*({x[c]})+g*({y[c]})') for c in CINQ] + [var('b' + c, f'eval:g*({x[c]})+(1-g)*({y[c]})') for c in CINQ]
    repere = 'la médiane' if quoi == 'me' else 'le premier quartile'
    autre = 'Compare %s de chaque classe à la note donnée, pas les plus grandes notes.' % repere
    return qcm(f'Ces boîtes à moustaches résument les notes sur $20$ de deux classes au même contrôle.\n\n{boite("0 à 20", "Note sur 20", [("3e A", "a"), ("3e B", "b")], DEUX)}\n\nOn est sûr qu\'au moins {mot} des élèves ont ${{{{t}}}}$ ou plus :',
               ['dans la 3e A seulement', 'dans la 3e B seulement', 'dans les deux classes', 'dans aucune des deux classes'], '{{g}}',
               {'{{eval:1-g}}': ('L\'autre classe', autre), '2': ('Les deux', autre), '3': ('Aucune', 'Regarde %s de chaque classe : dans l\'une des deux, il atteint cette note.' % repere if quoi != 'me' else 'Regarde la médiane de chaque classe : dans l\'une des deux, elle atteint cette note.')},
               v, [('Au moins la moitié des valeurs sont supérieures ou égales à la médiane.' if quoi == 'me' else 'Au moins les trois quarts des valeurs sont supérieures ou égales au premier quartile.'),
                   ('Médiane' if quoi == 'me' else 'Premier quartile') + ' : ${{a%s}}$ pour la 3e A et ${{b%s}}$ pour la 3e B.' % (quoi, quoi), 'Seule la {{if:g==0|3e A|3e B}} atteint ${{t}}$.'],
               'Quel repère de la boîte laisse au moins %s des valeurs à sa droite ? Compare-le à la note donnée.' % mot, melanger=False)


S = {'g': 0, 't': 12, 'e1': 1, 'e2': 2, 'e3': 1, 'w': 2, 'f1': 1, 'f2': 2, 'f3': 2, 'f4': 1}
modele('O9b-au-moins-la-moitie', 'Comparer deux séries avec leurs boîtes à moustaches : cas 2', 'Dans quelle classe au moins la moitié, ou les trois quarts, des élèves atteignent une note.', '3-062',
       [seuil('me', 'la moitié'), seuil('qa', 'les trois quarts')], [[S, {**S, 'g': 1}], [S, {**S, 'g': 1}]], delay=75)
