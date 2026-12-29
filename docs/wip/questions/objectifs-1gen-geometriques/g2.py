"""Écrit les 12 modèles neufs du groupe « Modéliser une évolution exponentielle » (objectifs 8 à 14), 1re générale.

Bloc `associer` : la réponse attendue est la place AFFICHÉE de l'étiquette (PLACE), relevée par `question:specs --apercu`.

Usage : python3 docs/wip/questions/objectifs-1gen-geometriques/g2.py scripts/questions/1gen-objectifs-geometriques-modeliser
"""
import sys

from commun import EXPO, G, N, SEUIL, case, courbe, err, groupe, qcm, spec, var, variation

modele = groupe(sys.argv[1], EXPO, G)

# --- Objectif 8 : linéaire, exponentielle, ni l'une ni l'autre ------------------------------------------------
LI, EX, NI = 'linéaire', 'exponentielle', 'ni l\'une ni l\'autre'
PLACE = [{LI: '0', EX: '2', NI: '1'}, {LI: '2', EX: '1', NI: '0'}]


def associer(situations, variables, etapes):
    return variation('Associe chaque situation au type d\'évolution qui convient.\n\n```associer\ngeste: étiquettes\n'
                     + ''.join(f'- {s} -> {t}\n' for s, t in situations) + '```', variables, [], etapes,
                     'Ajoute-t-on toujours le même nombre ? Multiplie-t-on toujours par le même nombre ?')


S1 = [('Un glacier perd ${{t}}\\,\\%$ de son volume chaque année ; on note son volume.', EX), ('Un compteur d\'eau tourne de ${{m}}~\\unit{L}$ par heure ; on note le volume affiché.', LI),
      ('Chaque année, une forêt perd ${{t}}\\,\\%$ de ses arbres, puis on en plante ${{v}}$ ; on note le nombre d\'arbres.', NI), ('Une vidéo est vue trois fois plus chaque jour ; on note le nombre de vues du jour.', EX)]
S2 = [('Une bougie raccourcit de ${{m}}~\\unit{mm}$ par heure ; on note sa hauteur.', LI), ('L\'arête d\'un cube augmente de $1~\\unit{cm}$ par jour ; on note son volume.', NI),
      ('La masse d\'un produit radioactif est divisée par deux chaque jour ; on note cette masse.', EX), ('Un salaire augmente de ${{eval:10*m}}~\\unit{€}$ par an ; on note ce salaire.', LI)]
V8 = [var('m', '4..15'), var('t', '3..9'), var('v', '50|100|200')]
J8 = [{'m': 10, 't': 5, 'v': 100}, {'m': 10}]
modele('O8a-situations', 'Dire si une évolution est linéaire ou exponentielle : quatre situations', 'Linéaire, exponentielle, ni l\'une ni l\'autre.', '1GEN-038',
       [associer(S1, V8, ['Compteur : on ajoute toujours ${{m}}~\\unit{L}$, l\'évolution est linéaire.', 'Glacier et vidéo : on multiplie toujours par le même nombre, l\'évolution est exponentielle.', 'Forêt : on multiplie, puis on ajoute, donc ni l\'une ni l\'autre.']),
        associer(S2, V8[:1], ['Bougie et salaire : on retire ou on ajoute toujours le même nombre, l\'évolution est linéaire.', 'Produit radioactif : on divise toujours par deux, l\'évolution est exponentielle.', 'Volume du cube : $1$, $8$, $27$… ni l\'une ni l\'autre.'])],
       J8, [spec('juste', i, [PLACE[i][t] for _, t in s], 'correct', J8[i]) for i, s in enumerate((S1, S2))]
       + [spec('forêt prise pour une évolution exponentielle', 0, [PLACE[0][t] for t in (EX, LI, EX, EX)], 'incorrect', J8[0]),
          spec('volume pris pour une évolution linéaire', 1, [PLACE[1][t] for t in (LI, LI, EX, LI)], 'incorrect', J8[1])], delay=75)

M8 = {0: ('Linéaire', 'Calcule les trois écarts : ils ne sont pas égaux.'), 1: ('Exponentielle', 'Calcule les trois quotients : ils ne sont pas égaux.'), 2: ('Ni l\'une ni l\'autre', 'Calcule les trois écarts, puis les trois quotients.')}


def releves(quoi, ligne, valeurs, juste, variables, etapes):
    # Tableau en hauteur : en largeur, la quatrième valeur est cachée sur téléphone.
    t = f'{quoi}\n\n| Année | {ligne} |\n| --- | --- |\n' + '\n'.join(f'| {an} | ${v}$ |' for an, v in enumerate(valeurs, 2022))
    return qcm(t + '\n\nCette évolution peut être :', [LI, EX, 'ni linéaire, ni exponentielle'], juste, {i: e for i, e in M8.items() if i != juste}, variables, etapes, 'Compare les écarts entre deux années, puis les quotients.')


def fois(lettre, *facteurs):
    return ['{{eval:%d*%s}}' % (f, lettre) for f in facteurs]


K = var('k', '1..6')
modele('O8b-releves', 'Dire si une évolution est linéaire ou exponentielle : relevés', 'Linéaire, exponentielle, ni l\'une ni l\'autre.', '1GEN-038',
       [releves('On a relevé le nombre de livres d\'une bibliothèque.', 'Livres', ['{{a}}', '{{eval:a-r}}', '{{eval:a-2*r}}', '{{eval:a-3*r}}'], 0, [var('a', '400..900'), var('r', '15..60')], ['Le nombre de livres baisse de ${{r}}$ chaque année : l\'évolution peut être linéaire.']),
        releves('On a relevé le nombre d\'abonnés d\'une chaîne.', 'Abonnés', fois('k', 1000, 1200, 1440, 1728), 1, [K], ['Les trois quotients valent $1{,}2$ : l\'évolution peut être exponentielle.']),
        releves('On a relevé la valeur d\'une machine, en euros.', 'Valeur', fois('k', 1000, 900, 810, 729), 1, [K], ['Les trois quotients valent $0{,}9$ : l\'évolution peut être exponentielle.']),
        releves('On a relevé le nombre de cigognes d\'une réserve.', 'Cigognes', fois('a', 10, 12, 16, 22), 2, [var('a', '3..12')],
                ['Écarts : ${{eval:2*a}}$, ${{eval:4*a}}$, ${{eval:6*a}}$. Ils ne sont pas égaux.', 'Quotients : $\\dfrac{ {{eval:12*a}} }{ {{eval:10*a}} }=1{,}2$ et $\\dfrac{ {{eval:16*a}} }{ {{eval:12*a}} }\\approx1{,}33$. Ils ne sont pas égaux non plus.'])],
       [{'a': 500, 'r': 20}, {'k': 2}, {'k': 2}, {'a': 5}], delay=60)

# --- Objectif 10 : traduire une situation ---------------------------------------------------------------------------
H10 = 'Quelle est la valeur de départ ? Par combien multiplie-t-on pour passer d\'une étape à la suivante ?'


def traduire(contexte, variables, juste, fausses, etapes):
    options = ['$u(0)={{a}}$ et $u(n+1)=%s$' % f for f in [juste] + [f for f, _, _ in fausses]]
    return qcm(contexte + '\n\nLa suite $u$ est définie par :', options, 0, {i + 1: (nom, message) for i, (_, nom, message) in enumerate(fausses)}, variables, etapes, H10, melanger=True)


PART = 'C\'est seulement la part qui change : que devient la quantité entière ?'
AJOUT = 'Le pourcentage se prend sur la quantité du moment : ce n\'est pas un nombre fixe.'
modele('O10a-situation-recurrence', 'Traduire une situation par une suite géométrique : cas 1', 'Relation de récurrence.', '1GEN-056',
       [traduire('Une ville compte ${{a}}$ habitants. Sa population augmente de ${{t}}\\,\\%$ par an. On note $u(n)$ le nombre d\'habitants au bout de $n$ années.', [var('m', '20..90'), var('a', 'eval:100*m'), var('t', '2..9')],
                 '1{,}0{{t}}\\times u(n)', [('0{,}0{{t}}\\times u(n)', 'Taux pris pour la raison', PART), ('u(n)+{{t}}', 'Ajout du pourcentage', AJOUT), ('1{,}{{t}}\\times u(n)', 'Virgule mal placée', 'Écris le pourcentage sous la forme d\'un nombre décimal : il y a des centièmes.')],
                 ['Augmenter de ${{t}}\\,\\%$, c\'est multiplier par $1+\\dfrac{ {{t}} }{100}=1{,}0{{t}}$.', 'Donc $u(0)={{a}}$ et $u(n+1)=1{,}0{{t}}\\times u(n)$.']),
        traduire('Un médicament est injecté : le sang en contient ${{a}}~\\unit{mg}$. Cette quantité baisse de ${{t}}\\,\\%$ par heure. On note $u(n)$ la quantité, en milligrammes, au bout de $n$ heures.', [var('m', '10..50'), var('a', 'eval:10*m'), var('t', '12|15|18|22|25|30|35|40')],
                 '{{eval:1-t/100;d}}\\times u(n)', [('{{eval:t/100;d}}\\times u(n)', 'Taux pris pour la raison', PART), ('u(n)-{{t}}', 'Retrait du pourcentage', AJOUT), ('{{eval:1+t/100;d}}\\times u(n)', 'Hausse au lieu de baisse', 'La quantité diminue : le nombre par lequel on multiplie est plus petit que $1$.')],
                 ['Baisser de ${{t}}\\,\\%$, c\'est multiplier par $1-\\dfrac{ {{t}} }{100}={{eval:1-t/100;d}}$.', 'Donc $u(0)={{a}}$ et $u(n+1)={{eval:1-t/100;d}}\\times u(n)$.']),
        traduire('Une rumeur est lancée par ${{a}}$ personnes. Chaque jour, trois fois plus de personnes que la veille l\'apprennent. On note $u(n)$ le nombre de personnes qui l\'apprennent le jour $n$, avec $u(0)={{a}}$.', [var('a', '4..12')],
                 '3\\times u(n)', [('u(n)+3', 'Ajout', 'Trois fois plus, c\'est une multiplication.'), ('1{,}03\\times u(n)', 'Pourcentage', 'Trois fois plus, ce n\'est pas une hausse de $3$ pour cent.'), ('0{,}3\\times u(n)', 'Baisse', 'Le nombre de personnes augmente : on multiplie par un nombre plus grand que $1$.')],
                 ['Chaque jour, on multiplie par $3$ : $u(n+1)=3\\times u(n)$.'])],
       [{'m': 50, 't': 4}, {'m': 20, 't': 15}, {'a': 5}], delay=60)

LIN = 'Le pourcentage se prend sur la quantité du moment : on n\'ajoute pas toujours le même nombre.'
VERIF = 'Vérifie ta formule avec la valeur de départ.'


def formule(contexte, variables, signe, exposant='n'):
    q = '{{eval:1%st/100;d}}' % signe
    autre = {'n': ('n+1', 'Rang décalé', VERIF), 'n-1': ('n', 'Départ au rang 0', 'Le premier terme est de rang $1$ : vérifie ta formule avec lui.')}[exposant]
    mot = 'Augmenter' if signe == '+' else 'Baisser'
    puissance = '{%s}' % exposant if len(exposant) > 1 else exposant
    pas = '$n$ fois' if exposant == 'n' else '$n-1$ fois'
    lineaire = '{{a}}%s{{eval:a*t/100;d}}%s' % (signe, 'n' if exposant == 'n' else '(n-1)')
    return variation(contexte + N, variables,
                     [case('{{a}}\\times%s^%s' % (q, puissance), [err('{{a}}\\times{{eval:t/100;d}}^%s' % puissance, 'Taux pris pour la raison', PART), err(lineaire, 'Évolution linéaire', LIN), err('{{a}}\\times%s^{%s}' % (q, autre[0]), autre[1], autre[2])])],
                     ['%s de ${{t}}\\,\\%%$, c\'est multiplier par $%s$.' % (mot, q), 'De $u(%d)$ à $u(n)$, on multiplie %s : $u(n)={{a}}\\times%s^%s$.' % (0 if exposant == 'n' else 1, pas, q, puissance)], H10)


CENT = [var('m', '10..90'), var('a', 'eval:100*m')]
modele('O10b-situation-formule', 'Traduire une situation par une suite géométrique : cas 2', 'Formule explicite, départ au rang 0.', '1GEN-056',
       [formule('Un magazine compte ${{a}}$ abonnés. Leur nombre augmente de ${{t}}\\,\\%$ par an. On note $u(n)$ le nombre d\'abonnés au bout de $n$ années.', CENT + [var('t', '2..15')], '+'),
        formule('Une ruche compte ${{a}}$ abeilles. À cause d\'une maladie, leur nombre baisse de ${{t}}\\,\\%$ par semaine. On note $u(n)$ le nombre d\'abeilles au bout de $n$ semaines.', CENT + [var('t', '3..20')], '-'),
        variation('Un échantillon contient ${{a}}~\\unit{mg}$ d\'un produit radioactif. Cette masse est divisée par deux chaque jour. On note $u(n)$ la masse, en milligrammes, au bout de $n$ jours.' + N, [var('m', '5..40'), var('a', 'eval:10*m')],
                  [case('{{a}}\\times0.5^n', [err('{{a}}\\times2^n', 'Multiplication au lieu de division', 'La masse diminue : on divise par deux.'), err('\\dfrac{ {{a}} }{2n}', 'Division par 2n', 'On divise par deux chaque jour : c\'est une puissance de $2$.'), err('{{a}}-2n', 'Soustraction', 'On divise par deux, on ne retire pas deux.')])],
                  ['Diviser par $2$, c\'est multiplier par $0{,}5$.', 'De $u(0)$ à $u(n)$, on multiplie $n$ fois : $u(n)={{a}}\\times0{,}5^n$.'], H10)],
       [{'m': 20, 't': 5}, {'m': 20, 't': 8}, {'m': 8}], delay=75)
modele('O10c-situation-premier-rang', 'Traduire une situation par une suite géométrique : cas 3', 'Formule explicite, départ au rang 1.', '1GEN-056',
       [formule('La première semaine, Inès court ${{a}}~\\unit{km}$. Chaque semaine, sa distance augmente de ${{t}}\\,\\%$. On note $u(n)$ la distance, en kilomètres, de la $n$-ième semaine.', [var('a', '8..30'), var('t', '5|8|10|12|15|20')], '+', 'n-1'),
        formule('Le premier mois, un jeu est vendu à ${{a}}$ exemplaires. Chaque mois, les ventes baissent de ${{t}}\\,\\%$. On note $u(n)$ le nombre d\'exemplaires vendus le $n$-ième mois.', CENT + [var('t', '4..25')], '-', 'n-1')],
       [{'a': 20, 't': 10}, {'m': 20, 't': 8}], delay=75)

# --- Objectif 11 : motifs ------------------------------------------------------------------------------------------------
HAUT = 3.464


def figure(corps, description, fenetre='-0.5 ; 14.5 ; -1.3 ; 4'):
    return f'```figure\nfenetre: {fenetre}\ntaille: grande\ndescription: {description}\n---\n' + '\n'.join(corps) + '\n```'


def plein(nom, sommets, fond):
    lignes = ['%s%d = point(%g, %g, visible=faux)' % (nom, i, round(x, 3), round(y, 3)) for i, (x, y) in enumerate(sommets, 1)]
    points = ', '.join(f'{nom}{i}' for i in range(1, len(sommets) + 1))
    return lignes + [f'Z{nom} = polygone({points}, couleur="bleu", remplissage="bleu", opacite_fond={fond})']


def triangles(x, y, cote, etape):
    if etape == 0:
        return [((x, y), (x + cote, y), (x + cote / 2, y + cote * HAUT / 4))]
    c = cote / 2
    return triangles(x, y, c, etape - 1) + triangles(x + c, y, c, etape - 1) + triangles(x + c / 2, y + c * HAUT / 4, c, etape - 1)


def dessin(sorte, depart):
    corps = []
    for k in range(3):
        if sorte == 'triangle':
            formes, fond = triangles(5 * k, 0, 4, k), 0.85
        else:
            c = 3.4 / 2 ** k
            formes, fond = [((5 * k + 0.3 + i * c, j * c), (5 * k + 0.3 + (i + 1) * c, j * c), (5 * k + 0.3 + (i + 1) * c, (j + 1) * c), (5 * k + 0.3 + i * c, (j + 1) * c)) for i in range(2 ** k) for j in range(2 ** k)], 0.25
        for m, s in enumerate(formes):
            corps += plein('ABC'[k] + 'abcdfghjklmnopqr'[m], s, fond)
        corps.append('texte(%g, -0.8, "Étape %d")' % (5 * k + 2, depart + k))
    return corps


TRI = 'Trois étapes : un triangle plein, puis trois triangles pleins, puis neuf, disposés en un grand triangle.'
CAR = 'Trois étapes : un carré, puis le même coupé en quatre carrés, puis coupé en seize carrés.'
ENONCE = {'triangle': 'On part d\'un triangle bleu. À chaque étape, on retire le triangle du milieu de chaque triangle bleu : il en reste trois plus petits.', 'carre': 'On part d\'un carré. À chaque étape, on coupe chaque carré en quatre carrés égaux.'}


def motif(sorte, q, depart):
    juste = '%d^%s' % (q, 'n' if depart == 0 else '{n-1}')
    decale = err('%d^{n+1}' % q, 'Rang décalé', 'Vérifie ta formule sur la première étape dessinée.') if depart == 0 else err('%d^n' % q, 'Rang décalé', 'La première étape dessinée est l\'étape $1$ : vérifie ta formule avec elle.')
    ajout = '%dn+1' % (q - 1) if depart == 0 else '%d(n-1)+1' % (q - 1)
    nom = 'triangles bleus' if sorte == 'triangle' else 'carrés'
    return variation(ENONCE[sorte] + '\n\n' + figure(dessin(sorte, depart), TRI if sorte == 'triangle' else CAR) + '\n\nOn note $u(n)$ le nombre de %s à l\'étape $n$.' % nom + N, [],
                     [case(juste, [decale, err('%dn' % q, 'Produit au lieu d\'une puissance', 'On multiplie par $%d$ à chaque étape : c\'est une puissance.' % q), err(ajout, 'Suite arithmétique', 'Regarde la troisième étape : on n\'ajoute pas toujours le même nombre.')])],
                     ['Le nombre de %s vaut $1$, $%d$, $%d$… À chaque étape, il est multiplié par $%d$.' % (nom, q, q * q, q), 'La suite est géométrique de raison $%d$, avec $u(%d)=1$ : $u(n)=%s$.' % (q, depart, juste)],
                     'Compte les %s des trois étapes : par combien multiplie-t-on ? Vérifie ta formule sur la première étape dessinée.' % nom)


modele('O11a-motif-nombre', 'Trouver la formule d\'un motif : nombre d\'éléments', 'Triangle de Sierpinski, carrés partagés.', '1GEN-056',
       [motif('triangle', 3, 0), motif('carre', 4, 1), motif('triangle', 3, 1), motif('carre', 4, 0)], [{}] * 4, delay=90)

RETIRE = 'C\'est la part retirée : cherche la part qui reste.'
FIXE = 'La part retirée se prend sur ce qui reste : on ne retire pas toujours la même quantité.'


def cantor():
    corps, morceaux = [], [(0.0, 9.0)]
    for k in range(3):
        for m, (x, larg) in enumerate(morceaux):
            corps += plein('ABC'[k] + 'abcd'[m], ((x, 3 - 1.4 * k), (x + larg, 3 - 1.4 * k), (x + larg, 3.35 - 1.4 * k), (x, 3.35 - 1.4 * k)), 0.85)
        corps.append('texte(11, %g, "Étape %d")' % (3.17 - 1.4 * k, k))
        morceaux = [p for x, larg in morceaux for p in ((x, larg / 3), (x + 2 * larg / 3, larg / 3))]
    return corps


modele('O11b-motif-reste', 'Trouver la formule d\'un motif : ce qui reste', 'Aire du triangle de Sierpinski, longueur de l\'ensemble de Cantor.', '1GEN-056',
       [variation('Un triangle bleu a une aire de ${{a}}~\\unit{cm^2}$. À chaque étape, on retire le quart de l\'aire bleue qui reste.\n\n' + figure(dessin('triangle', 0), TRI) + '\n\nOn note $u(n)$ l\'aire bleue, en centimètres carrés, à l\'étape $n$.' + N, [var('m', '4..25'), var('a', 'eval:4*m')],
                  [case('{{a}}\\times0.75^n', [err('{{a}}\\times0.25^n', 'Part retirée', RETIRE), err('{{a}}-{{m}}n', 'Retrait constant', FIXE), err('{{a}}\\times3^n', 'Nombre de triangles', 'C\'est le nombre de triangles qui est multiplié par $3$, pas l\'aire.')])],
                  ['Retirer le quart, c\'est garder les trois quarts : on multiplie l\'aire par $0{,}75$.', 'La suite est géométrique, avec $u(0)={{a}}$ : $u(n)={{a}}\\times0{,}75^n$.'], 'Quelle part de l\'aire reste-t-il après chaque étape ?'),
        variation('Un trait mesure ${{a}}~\\unit{cm}$. À chaque étape, on efface le tiers du milieu de chaque morceau.\n\n' + figure(cantor(), 'Trois étapes : un trait, puis deux morceaux d\'un tiers, puis quatre morceaux d\'un neuvième.', '-0.5 ; 12.5 ; -0.4 ; 4') + '\n\nOn note $u(n)$ la longueur totale qui reste, en centimètres, à l\'étape $n$.' + N, [var('m', '3..30'), var('a', 'eval:3*m')],
                  [case('{{a}}\\times\\left(\\dfrac{2}{3}\\right)^n', [err('{{a}}\\times(\\dfrac{1}{3})^n', 'Part effacée', RETIRE), err('{{a}}-{{m}}n', 'Retrait constant', FIXE), err('{{a}}\\times2^n', 'Nombre de morceaux', 'C\'est le nombre de morceaux qui double, pas la longueur.')])],
                  ['Effacer un tiers, c\'est garder deux tiers : on multiplie la longueur par $\\dfrac{2}{3}$.', 'La suite est géométrique, avec $u(0)={{a}}$ : $u(n)={{a}}\\times\\left(\\dfrac{2}{3}\\right)^n$.'], 'Quelle part de la longueur reste-t-il après chaque étape ?')],
       [{'m': 10}, {'m': 9}], delay=90)

# --- Objectif 13 : seuil -----------------------------------------------------------------------------------------------------
AVANT, APRES = 'À ce moment-là, le seuil n\'est pas encore franchi : continue d\'une étape.', 'Le seuil est déjà franchi une étape plus tôt.'
SIMPLE = 'Le pourcentage se prend sur la valeur du moment, pas toujours sur la valeur de départ.'
H13 = 'Écris $u(n)$ en fonction de $n$, puis calcule les termes à la calculatrice jusqu\'à franchir le seuil.'


def seuil(contexte, signe, variables, annee, unite, conditions):
    """`annee` : la réponse est une année (2025 + N) ; sinon, une durée."""
    hausse = signe == '+'
    q = '{{eval:1%st/100;d}}' % signe
    u = lambda n: 'a*(1%st/100)^(%s)' % (signe, n)  # noqa: E731
    base = '2025+' if annee else ''
    lineaire = 'floor((s/a-1)*100/t)+1' if hausse else 'floor((1-s/a)*100/t)+1'
    erreurs = [err('{{eval:%sN-1}}' % base, 'Une étape trop tôt', AVANT), err('{{eval:%sN+1}}' % base, 'Une étape trop tard', APRES), err('{{eval:%sL}}' % base, 'Pourcentage sur la valeur de départ', SIMPLE)]
    if annee:
        erreurs.append(err('{{N}}', 'Durée au lieu de l\'année', 'C\'est le nombre d\'années écoulées : on demande l\'année.'))
    cmp1, cmp2 = ('\\leqslant', '>') if hausse else ('\\geqslant', '<')
    vrai = [u('N-1') + (' < s-2' if hausse else ' > s+2'), u('N') + (' > s+2' if hausse else ' < s-2'), 'L > N+1' if hausse else 'L < N-1']
    fin = 'La réponse est ' + ('l\'année $2025+{{N}}={{eval:2025+N}}$.' if annee else '${{N}}$ %s.' % unite)
    return variation(contexte, variables + [var('s', 'eval:10*round(%s*(2%st/100)/20)' % (u('N-1'), signe)), var('L', 'eval:' + lineaire)],
                     [case('{{eval:%sN}}' % base if annee else '{{N}}', erreurs)],
                     ['Au bout de $n$ %s : $u(n)={{a}}\\times%s^n$.' % (unite, q), 'À la calculatrice : $u({{eval:N-1}})\\approx{{eval:round(%s)}}$ et $u({{N}})\\approx{{eval:round(%s)}}$.' % (u('N-1'), u('N')),
                      'Donc $u({{eval:N-1}})%s {{s}}$ et $u({{N}})%s{{s}}$. ' % (cmp1, cmp2) + fin], H13, vrai + conditions)


T13 = 'Trouver quand une évolution exponentielle franchit un seuil : cas %d'
modele('O13a-seuil-hausse', T13 % 1, 'Situation qui augmente, sans la formule.', '1GEN-044',
       [seuil('On place ${{a}}~\\unit{€}$ à intérêts composés, au taux de ${{t}}\\,\\%$ par an.\n\nLe capital dépasse ${{s}}~\\unit{€}$ pour la première fois au bout de $?$ années.', '+', [var('m', '2..12'), var('a', 'eval:500*m'), var('t', '4..9'), var('N', '7..14')], False, 'années', []),
        seuil('En 2025, une ville compte ${{a}}$ habitants. Sa population augmente de ${{t}}\\,\\%$ par an.\n\nElle dépasse ${{s}}$ habitants pour la première fois en $?$.', '+', [var('m', '4..18'), var('a', 'eval:500*m'), var('t', '3..8'), var('N', '8..15')], True, 'années', [])],
       [{'m': 2, 't': 5, 'N': 10, 'L': 13}, {'m': 4, 't': 5, 'N': 10, 'L': 13}], noeud=SEUIL, delay=120)
modele('O13b-seuil-baisse', T13 % 2, 'Situation qui diminue, sans la formule.', '1GEN-044',
       [seuil('On injecte ${{a}}~\\unit{mg}$ d\'un médicament dans le sang. Cette quantité baisse de ${{t}}\\,\\%$ par heure.\n\nElle passe sous ${{s}}~\\unit{mg}$ pour la première fois au bout de $?$ heures.', '-', [var('m', '4..16'), var('a', 'eval:50*m'), var('t', '10|12|15|20|25'), var('N', '5..10')], False, 'heures', ['s >= 20']),
        seuil('En 2025, une voiture vaut ${{a}}~\\unit{€}$. Elle perd ${{t}}\\,\\%$ de sa valeur chaque année.\n\nElle vaut moins de ${{s}}~\\unit{€}$ pour la première fois en $?$.', '-', [var('m', '10..30'), var('a', 'eval:1000*m'), var('t', '10|12|15|20'), var('N', '5..10')], True, 'années', [])],
       [{'m': 10, 't': 20, 'N': 7, 'L': 4}, {'m': 20, 't': 15, 'N': 8, 'L': 5}], noeud=SEUIL, delay=120)


def seuil_nuage(signe, variables, conditions):
    hausse = signe == '>'
    return variation('Le nuage de points représente une suite géométrique $u$ ; la droite rouge en pointillés est à la hauteur ${{s}}$.\n\n'
                     + courbe('-1 ; 7', '-1 ; 18', '1', 'u(n) = {{a}}*{{q}}^n pour n de 0 à 6   bleu\ng(x) = {{s}}   rouge   pointillé', 'Nuage de points %s, d\'abscisses 0 à 6, et droite horizontale à la hauteur {{s}}.' % ('croissant' if hausse else 'décroissant'))
                     + '\n\nLe plus petit entier $n$ tel que $u(n)%s{{s}}$ est $?$.' % signe, variables,
                     [case('{{N}}', [err('{{eval:N-1}}', 'Un point trop tôt', 'Ce point n\'a pas encore franchi la droite rouge.'), err('{{eval:N+1}}', 'Un point trop tard', 'Un point plus à gauche a déjà franchi la droite rouge.'), err('{{s}}', 'Seuil recopié', 'C\'est la hauteur de la droite : on demande l\'abscisse d\'un point.')])],
                     ['Les points d\'abscisses $0$ à ${{eval:N-1}}$ sont %s de la droite rouge, celui d\'abscisse ${{N}}$ est %s.' % (('au-dessous', 'au-dessus') if hausse else ('au-dessus', 'au-dessous')), 'Le plus petit entier est donc ${{N}}$.'],
                     'Cherche le premier point situé %s de la droite rouge.' % ('au-dessus' if hausse else 'au-dessous'), conditions)


modele('O13c-seuil-nuage', T13 % 3, 'Lu sur un nuage de points.', '1GEN-044',
       [seuil_nuage('>', [var('a', '2|2.5|3|3.5|4|5'), var('q', '1.2|1.25|1.3|1.4'), var('N', '2..5'), var('s', 'eval:floor(a*q^(N-1))+1')], ['a*q^N - s > 0.4', 's - a*q^(N-1) > 0.4', 'abs(s-N) > 1', 'a*q^6 < 17.5']),
        seuil_nuage('<', [var('a', '12|14|15|16'), var('q', '0.6|0.7|0.8'), var('N', '2..5'), var('s', 'eval:floor(a*q^N)+1')], ['s - a*q^N > 0.4', 'a*q^(N-1) - s > 0.4', 'abs(s-N) > 1'])],
       [{'a': 3, 'q': '1.3', 'N': 4, 's': 7}, {'a': 16, 'q': '0.8', 'N': 3, 's': 9}], noeud=SEUIL, delay=45)

# --- Objectif 14 : l'exponentielle dépasse la linéaire --------------------------------------------------------------------------
T14 = 'Trouver quand une évolution exponentielle dépasse une évolution linéaire : cas %d'


def depasse(contexte, nom_expo, nom_lin):
    e = lambda n: 'a*(1+t/100)^(%s)' % n  # noqa: E731
    return variation(contexte, [var('m', '4..10'), var('a', 'eval:500*m'), var('t', '4|5|6'), var('r', '20|30|40|50'), var('N', '8..14'), var('b', 'eval:10*floor((%s-r*N)/10)' % e('N'))],
                     [case('{{N}}', [err('{{eval:N-1}}', 'Une année trop tôt', 'À ce moment-là, ce n\'est pas encore dépassé : continue d\'une année.'), err('{{eval:N+1}}', 'Une année trop tard', 'C\'est déjà dépassé une année plus tôt.'),
                                     err('{{eval:round(%s)}}' % e('N'), 'Valeur au lieu de la durée', 'C\'est la quantité atteinte : on demande le nombre d\'années.')])],
                     ['Au bout de $n$ années : %s, $v(n)={{a}}\\times{{eval:1+t/100;d}}^n$ ; %s, $u(n)={{b}}+{{r}}n$.' % (nom_expo, nom_lin),
                      'À la calculatrice : $v({{eval:N-1}})\\approx{{eval:round(%s)}}$ et $u({{eval:N-1}})={{eval:b+r*(N-1)}}$, puis $v({{N}})\\approx{{eval:round(%s)}}$ et $u({{N}})={{eval:b+r*N}}$.' % (e('N-1'), e('N')),
                      'La réponse est ${{N}}$ années.'],
                     'Écris les deux quantités en fonction de $n$, puis compare-les année par année à la calculatrice.',
                     ['%s - (b+r*N) > 1' % e('N'), 'b+r*(N-1) - %s > 1' % e('N-1'), 'b > a+100'])


modele('O14a-depasse-par-le-calcul', T14 % 1, 'Par le calcul : population et ressources, deux livrets.', '1GEN-044',
       [depasse('Un village compte ${{a}}$ habitants ; sa population augmente de ${{t}}\\,\\%$ par an. Ses récoltes peuvent nourrir ${{b}}$ personnes, et ${{r}}$ personnes de plus chaque année.\n\nLes récoltes ne suffisent plus, pour la première fois, au bout de $?$ années.', 'la population', 'les récoltes'),
        depasse('Sofia place ${{a}}~\\unit{€}$ à intérêts composés, à ${{t}}\\,\\%$ par an. Hugo a ${{b}}~\\unit{€}$ dans une tirelire et y ajoute ${{r}}~\\unit{€}$ par an.\n\nSofia a plus d\'argent que Hugo, pour la première fois, au bout de $?$ années.', 'Sofia', 'Hugo')],
       [{'m': 4, 't': 5, 'r': 40, 'N': 10, 'b': 2850}, {'m': 6, 't': 4, 'r': 50, 'N': 12, 'b': 4200}], noeud=SEUIL, delay=150)
DEUX = courbe('-1 ; 6', '-1 ; 22', '2', 'u(n) = {{b}}+{{r}}*n pour n de 0 à 5   bleu\nv(n) = {{a}}*{{q}}^n pour n de 0 à 5   orange', 'Deux nuages de points d\'abscisses 0 à 5 : le bleu est aligné, l\'orange monte de plus en plus vite.')
V14 = [var('a', '1.5|2|2.5|3|4'), var('q', '1.3|1.4|1.5|1.6'), var('r', '0.5|1|1.5|2'), var('N', '2..5'), var('b', 'eval:floor(a*q^N-r*N)')]
modele('O14b-depasse-nuages', T14 % 2, 'Lu sur deux nuages de points.', '1GEN-044',
       [variation('Les points bleus représentent une suite arithmétique $u$ ; les points orange, une suite géométrique $v$.\n\n' + DEUX + '\n\nLe plus petit entier $n$ tel que $v(n)>u(n)$ est $?$.', V14,
                  [case('{{N}}', [err('{{eval:N-1}}', 'Un rang trop tôt', 'Pour ce rang, le point orange est encore au-dessous du point bleu.'), err('{{eval:N+1}}', 'Un rang trop tard', 'Le point orange est déjà au-dessus du point bleu au rang précédent.')])],
                  ['Pour chaque abscisse, on compare la hauteur des deux points.', 'Jusqu\'au rang ${{eval:N-1}}$, le point orange est au-dessous du point bleu. Au rang ${{N}}$, il est au-dessus : la réponse est ${{N}}$.'],
                  'Pour chaque abscisse, regarde lequel des deux points est le plus haut.', ['a*q^5 <= 21', 'b+5*r <= 21', 'a*q^N - b - r*N > 0.5', 'b+r*(N-1) - a*q^(N-1) > 0.5', 'b >= a+1'])],
       [{'a': 2, 'q': '1.5', 'r': '1.5', 'N': 5, 'b': 7}], noeud=SEUIL, delay=45)
