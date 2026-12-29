"""Modèles neufs des objectifs 9 et 14 de « Répéter une expérience : l'indépendance » (1re générale).

Usage, depuis la racine : python3 docs/wip/questions/objectifs-1gen-independance.py
Outils communs : objectifs_hasard_commun.py (relancé, un script garde l'`id` déjà écrit dans un fichier).

- O9 : le programme définit l'indépendance par « B sachant A a la même probabilité que B » ; l'élève lit les deux
  nombres dans l'énoncé avant de conclure, sinon le choix se devine une fois sur deux.
- O14 : la probabilité du succès n'est jamais donnée, à la différence des modèles de l'objectif 13.
"""
from objectifs_hasard_commun import FORME, case, dossier, err, var, variation

ecrire = dossier('scripts/questions/1gen-objectifs-independance')
INDEPENDANCE = 'Probabilités > Probabilités conditionnelles > indépendance'
EPREUVES = 'Probabilités > Probabilités conditionnelles > épreuves indépendantes successives'
G = ('1_GEN',)

# --- 9. Deux évènements sont-ils indépendants -------------------------------------------------------------------

MEDIATHEQUE = ('${{x}}\\,\\%%$ des adhérents d\'une médiathèque empruntent des films. Parmi les adhérents de moins de $25$ ans, '
               '${{%s}}\\,\\%%$ empruntent des films.\n\nOn choisit un adhérent au hasard. On note $J$ l\'évènement « il a moins '
               'de $25$ ans » et $F$ l\'évènement « il emprunte des films ». ' + FORME.replace('%', '%%') +
               '\n\n$P(F)=?$\n\n$P_J(F)=?$\n\nLes évènements $J$ et $F$ :\n\n```choix\nmelanger: non\n- sont indépendants\n'
               '- ne sont pas indépendants\n```')
INDICE_9 = 'Le fait de savoir que l\'adhérent a moins de $25$ ans change-t-il la probabilité qu\'il emprunte des films ?'
CONTRAIRE = 'C\'est la probabilité qu\'il n\'emprunte pas de films.'
PRODUIT = 'Tu as multiplié : le second pourcentage est déjà pris parmi les moins de 25 ans.'

ecrire('O9e-independants-4', 'Deux évènements sont-ils indépendants : cas 4',
       'Énoncé en pourcentages : comparer P(B) et la probabilité de B sachant A.', INDEPENDANCE, '1GEN-047',
       [variation(MEDIATHEQUE % 'y', [var('x', '20..60'), var('y', '20..60')],
                  [case('{{eval:x/100}}', [
                      err('{{eval:y/100}}', 'Probabilité conditionnelle',
                          'Ce pourcentage est pris parmi les moins de 25 ans, pas parmi tous les adhérents.'),
                      err('{{eval:(100-x)/100}}', 'Contraire', CONTRAIRE)]),
                   case('{{eval:y/100}}', [
                       err('{{eval:x/100}}', 'Probabilité sans condition',
                           'Ce pourcentage est pris parmi tous les adhérents : on se limite ici aux moins de 25 ans.'),
                       err('{{eval:x*y/10000}}', 'Produit', PRODUIT)]),
                   case('1', [err('0', 'Mauvaise conclusion',
                                  'Les deux probabilités sont différentes : savoir que l\'adhérent a moins de 25 ans change '
                                  'la probabilité qu\'il emprunte des films.')])],
                  ['Parmi tous les adhérents : $P(F)={{eval:x/100;d}}$. Parmi les moins de $25$ ans : $P_J(F)={{eval:y/100;d}}$.',
                   '$P_J(F)\\neq P(F)$ : les évènements $J$ et $F$ ne sont pas indépendants.'],
                  INDICE_9, ['abs(x-y) > 3', 'abs(x-y) < 16', 'x+y != 100']),
        variation(MEDIATHEQUE % 'x', [var('x', '20..60')],
                  [case('{{eval:x/100}}', [
                      err('{{eval:(100-x)/100}}', 'Contraire', CONTRAIRE),
                      err('{{eval:x*x/10000}}', 'Produit',
                          'Tu as multiplié : cette probabilité est donnée directement par l\'énoncé.')]),
                   case('{{eval:x/100}}', [
                       err('{{eval:(100-x)/100}}', 'Contraire', CONTRAIRE),
                       err('{{eval:x*x/10000}}', 'Produit', PRODUIT)]),
                   case('0', [err('1', 'Mauvaise conclusion',
                                  'Les deux probabilités sont égales : savoir que l\'adhérent a moins de 25 ans ne change pas '
                                  'la probabilité qu\'il emprunte des films.')])],
                  ['Parmi tous les adhérents : $P(F)={{eval:x/100;d}}$. Parmi les moins de $25$ ans : $P_J(F)={{eval:x/100;d}}$.',
                   '$P_J(F)=P(F)$ : les évènements $J$ et $F$ sont indépendants.'],
                  INDICE_9, ['x != 50'])],
       [{'x': 35, 'y': 45}, {'x': 35}], level=2, delay=90, grades=G)

# --- 14. Problème concret où une épreuve se répète ---------------------------------------------------------------

PARTIE = ('Anne et Basile jouent à pile ou face avec une pièce équilibrée : pile, Anne marque un point ; face, Basile marque un '
          'point. Le premier qui a trois points gagne la partie. Ils doivent s\'arrêter alors qu\'Anne mène par %s.\n\n')
GAGNE = PARTIE + FORME + '\n\nSi la partie avait continué, la probabilité qu\'Anne la gagne aurait été $?$.'
INDICE_14 = 'Que doit-il se passer aux lancers suivants pour que Basile gagne ?'

ecrire('O14a-partie-interrompue', 'Problème : la partie interrompue',
       'Le problème des partis (lettres de Pascal et Fermat, 1654) : probabilité de gagner une partie arrêtée, puis partage '
       'des mises.', EPREUVES, '1GEN-046',
       [variation(GAGNE % '$2$ points à $1$', [],
                  [case('{{eval:3/4}}', [
                      err('{{eval:2/3}}', 'Points déjà marqués',
                          'Tu as compté les points déjà marqués : ce sont les lancers qui restent à jouer qui comptent.'),
                      err('{{eval:1/2}}', 'Un seul lancer',
                          'C\'est la probabilité qu\'Anne gagne dès le lancer suivant : elle peut aussi gagner au lancer d\'après.'),
                      err('{{eval:1/4}}', 'Contraire', 'C\'est la probabilité que Basile gagne : prends le contraire.')])],
                  ['Basile ne gagne que s\'il marque les deux points suivants : $\\dfrac{1}{2}\\times\\dfrac{1}{2}=\\dfrac{1}{4}$.',
                   'Anne gagne dans tous les autres cas : $1-\\dfrac{1}{4}=\\dfrac{3}{4}$.'], INDICE_14),
        variation(GAGNE % '$2$ points à $0$', [],
                  [case('{{eval:7/8}}', [
                      err('{{eval:1/8}}', 'Contraire', 'C\'est la probabilité que Basile gagne : prends le contraire.'),
                      err('{{eval:1/2}}', 'Un seul lancer',
                          'C\'est la probabilité qu\'Anne gagne dès le lancer suivant : elle peut aussi gagner plus tard.'),
                      err('{{eval:3/4}}', 'Un lancer oublié', 'Basile a zéro point : il doit en marquer trois de suite, pas deux.')])],
                  ['Basile ne gagne que s\'il marque les trois points suivants : $\\left(\\dfrac{1}{2}\\right)^3=\\dfrac{1}{8}$.',
                   'Anne gagne dans tous les autres cas : $1-\\dfrac{1}{8}=\\dfrac{7}{8}$.'], INDICE_14),
        variation(PARTIE % '$2$ points à $1$' + 'Chacun avait misé ${{m}}$ pistoles, et le gagnant devait tout prendre. Au '
                  'XVIIᵉ siècle, Pascal et Fermat proposent de partager la somme en proportion de la probabilité que chacun avait '
                  'de gagner la partie.\n\nAnne doit recevoir $?$ pistoles.', [var('m', '12|24|36|48|60')],
                  [case('{{eval:3*m/2}}', [
                      err('{{eval:4*m/3}}', 'Points déjà marqués',
                          'Tu as partagé selon les points déjà marqués : partage selon la probabilité de gagner.'),
                      err('{{m}}', 'Moitié pour chacun', 'Tu as partagé en deux parts égales, mais Anne avait plus de chances de gagner.'),
                      err('{{eval:m/2}}', 'Part de Basile', 'C\'est la part de Basile.')])],
                  ['Basile ne gagne que s\'il marque les deux points suivants : $\\dfrac{1}{2}\\times\\dfrac{1}{2}=\\dfrac{1}{4}$. '
                   'Anne gagne donc avec la probabilité $\\dfrac{3}{4}$.',
                   'La somme est $2\\times{{m}}={{eval:2*m}}$ pistoles : Anne reçoit '
                   '$\\dfrac{3}{4}\\times{{eval:2*m}}={{eval:3*m/2}}$ pistoles.'], INDICE_14)],
       [{}, {}, {'m': 24}], level=3, delay=150, grades=G)

UN_CHEMIN = 'Tu n\'as compté qu\'un chemin de l\'arbre : plusieurs ordres conviennent.'
DE = ('On lance %s un dé équilibré à six faces. ' + FORME + '\n\nLa probabilité %s est $?$.')
SAC = ('Un sac contient ${{r}}$ jetons rouges et ${{v}}$ jetons verts. On tire un jeton au hasard, on note sa couleur et on le remet '
       'dans le sac ; on fait cela %s. ' + FORME + '\n\nLa probabilité %s est $?$.')
SAC_VARS = [var('r', '2..5'), var('v', '2..5')]
SAC_COND = ['r != v', 'r+v <= 7']
INDICE_P = 'Cherche d\'abord la probabilité du succès pour une seule épreuve, puis pense à l\'arbre.'

ecrire('O14b-repetition-tous', 'Problème où une épreuve se répète : cas 1',
       'Que des succès, ou aucun ; la probabilité du succès est à trouver.', EPREUVES, '1GEN-046',
       [variation(DE % ('trois fois', 'd\'obtenir à chaque lancer un nombre supérieur ou égal à ${{t}}$'), [var('t', '3..5')],
                  [case('{{eval:((7-t)/6)^3}}', [
                      err('{{eval:(7-t)/6}}', 'Un seul lancer', 'C\'est la probabilité pour un seul lancer : il y en a trois.'),
                      err('{{eval:3*(7-t)/6}}', 'Somme', 'Tu as additionné : le long d\'un chemin de l\'arbre, on multiplie.'),
                      err('{{eval:((6-t)/6)^3}}', 'Inégalité stricte',
                          '« Supérieur ou égal » : le nombre donné fait partie des faces qui conviennent.')])],
                  ['À chaque lancer, ${{eval:7-t}}$ faces sur $6$ conviennent : la probabilité est ${{eval:(7-t)/6}}$.',
                   'Un seul chemin convient, trois succès de suite : '
                   '$\\left({{eval:(7-t)/6}}\\right)^3={{eval:((7-t)/6)^3}}$.'], INDICE_P),
        variation(SAC % ('quatre fois', 'de ne tirer aucun jeton rouge'), SAC_VARS,
                  [case('{{eval:(v/(r+v))^4}}', [
                      err('{{eval:(r/(r+v))^4}}', 'Que des rouges',
                          'C\'est la probabilité de ne tirer que des jetons rouges : on demande de n\'en tirer aucun.'),
                      err('{{eval:1-(v/(r+v))^4}}', 'Au moins un rouge', 'C\'est la probabilité de tirer au moins un jeton rouge.'),
                      err('{{eval:4*v/(r+v)}}', 'Somme', 'Tu as additionné : le long d\'un chemin de l\'arbre, on multiplie.')])],
                  ['Ne tirer aucun rouge, c\'est tirer quatre verts. À chaque tirage, la probabilité de tirer un vert est '
                   '${{eval:v/(r+v)}}$.',
                   'Un seul chemin convient : $\\left({{eval:v/(r+v)}}\\right)^4={{eval:(v/(r+v))^4}}$.'], INDICE_P, SAC_COND)],
       [{'t': 5}, {'r': 3, 'v': 2}], level=2, delay=90, grades=G)

INDICE_C = 'Quel est l\'évènement contraire de « au moins une fois » ? Trouve d\'abord sa probabilité pour une seule épreuve.'
FAUX_CONTRAIRE = 'Le contraire de « au moins une fois » est « jamais », pas « à chaque fois ».'
FOIS_N = 'On ne multiplie pas la probabilité par le nombre d\'épreuves : passe par l\'évènement contraire.'

ecrire('O14c-repetition-au-moins', 'Problème où une épreuve se répète : cas 2',
       'Au moins un succès ; la probabilité du succès est à trouver.', EPREUVES, '1GEN-046',
       [variation('Une canette sur ${{k}}$ est gagnante, au hasard et indépendamment des autres. Lou achète trois canettes. ' + FORME +
                  '\n\nLa probabilité que Lou ait au moins une canette gagnante est $?$.', [var('k', '4|5|6|8')],
                  [case('{{eval:1-((k-1)/k)^3}}', [
                      err('{{eval:((k-1)/k)^3}}', 'Contraire', 'C\'est la probabilité de n\'avoir aucune canette gagnante : prends le contraire.'),
                      err('{{eval:3/k}}', 'Somme des probabilités', FOIS_N),
                      err('{{eval:1-(1/k)^3}}', 'Mauvais contraire', FAUX_CONTRAIRE)])],
                  ['Une canette est perdante avec la probabilité $1-\\dfrac{1}{ {{k}} }={{eval:(k-1)/k}}$.',
                   'Trois perdantes : $\\left({{eval:(k-1)/k}}\\right)^3={{eval:((k-1)/k)^3}}$.',
                   'Au moins une gagnante : $1-{{eval:((k-1)/k)^3}}={{eval:1-((k-1)/k)^3}}$.'], INDICE_C),
        variation(DE % ('quatre fois', 'd\'obtenir au moins une fois un nombre supérieur ou égal à ${{t}}$'), [var('t', '3|5')],
                  [case('{{eval:1-((t-1)/6)^4}}', [
                      err('{{eval:((t-1)/6)^4}}', 'Contraire', 'C\'est la probabilité de ne jamais y arriver : prends le contraire.'),
                      err('{{eval:4*(7-t)/6}}', 'Somme des probabilités', FOIS_N),
                      err('{{eval:1-((7-t)/6)^4}}', 'Mauvais contraire', FAUX_CONTRAIRE)])],
                  ['À un lancer, ${{eval:t-1}}$ faces sur $6$ ne conviennent pas : la probabilité d\'un échec est ${{eval:(t-1)/6}}$.',
                   'Quatre échecs : $\\left({{eval:(t-1)/6}}\\right)^4={{eval:((t-1)/6)^4}}$.',
                   'Au moins un succès : $1-{{eval:((t-1)/6)^4}}={{eval:1-((t-1)/6)^4}}$.'], INDICE_C)],
       [{'k': 5}, {'t': 5}], level=2, delay=120, grades=G)

INDICE_K = 'Combien de chemins de l\'arbre conviennent ? Ont-ils la même probabilité ?'

ecrire('O14d-repetition-exactement', 'Problème où une épreuve se répète : cas 3',
       'Exactement k succès ; la probabilité du succès est à trouver.', EPREUVES, '1GEN-046',
       [variation('Un QCM compte quatre questions, chacune à ${{m}}$ réponses dont une seule est juste. Tom répond à chaque question '
                  'au hasard, de façon indépendante. ' + FORME +
                  '\n\nLa probabilité que Tom ait exactement une réponse juste est $?$.', [var('m', '3..5')],
                  [case('{{eval:4*(m-1)^3/m^4}}', [
                      err('{{eval:(m-1)^3/m^4}}', 'Un seul chemin', UN_CHEMIN),
                      err('{{eval:4/m}}', 'Échecs oubliés', 'Les trois réponses fausses comptent aussi dans la probabilité du chemin.'),
                      err('{{eval:1-((m-1)/m)^4}}', 'Au moins une', 'C\'est la probabilité d\'avoir au moins une réponse juste.')])],
                  ['Une réponse est juste avec la probabilité $\\dfrac{1}{ {{m}} }$, fausse avec la probabilité ${{eval:(m-1)/m}}$.',
                   'La réponse juste peut être la première, la deuxième, la troisième ou la quatrième : $4$ chemins, chacun de '
                   'probabilité $\\dfrac{1}{ {{m}} }\\times\\left({{eval:(m-1)/m}}\\right)^3={{eval:(m-1)^3/m^4}}$.',
                   '$4\\times{{eval:(m-1)^3/m^4}}={{eval:4*(m-1)^3/m^4}}$.'], INDICE_K),
        variation(SAC % ('trois fois', 'de tirer exactement deux jetons rouges'), SAC_VARS,
                  [case('{{eval:3*r*r*v/(r+v)^3}}', [
                      err('{{eval:r*r*v/(r+v)^3}}', 'Un seul chemin', UN_CHEMIN),
                      err('{{eval:3*r*v*v/(r+v)^3}}', 'Exactement un rouge',
                          'C\'est la probabilité de tirer exactement un jeton rouge.'),
                      err('{{eval:(r/(r+v))^2}}', 'Troisième tirage oublié', 'Le troisième jeton est vert : ce tirage compte aussi.')])],
                  ['À chaque tirage, on tire un rouge avec la probabilité ${{eval:r/(r+v)}}$, un vert avec la probabilité '
                   '${{eval:v/(r+v)}}$.',
                   'Le jeton vert peut être le premier, le deuxième ou le troisième : $3$ chemins, chacun de probabilité '
                   '$\\left({{eval:r/(r+v)}}\\right)^2\\times{{eval:v/(r+v)}}={{eval:r*r*v/(r+v)^3}}$.',
                   '$3\\times{{eval:r*r*v/(r+v)^3}}={{eval:3*r*r*v/(r+v)^3}}$.'], INDICE_K, SAC_COND + ['3*v != r+v'])],
       [{'m': 5}, {'r': 3, 'v': 2}], level=3, delay=120, grades=G)
