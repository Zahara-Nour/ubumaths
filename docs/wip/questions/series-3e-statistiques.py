"""Écrit les 12 modèles neufs du chantier series-3e-statistiques (3e, « Résumer une série :
médiane et quartiles ») dans scripts/questions/3-series-statistiques/.

Phase 0 validée par David le 2026-12-14 : docs/archive/wip/series-3e-statistiques-progress.md, section
« Lot des modèles : phase 0 », groupes A à C.

Formes (comme le lot series-3e-fonctions) :
- Cours : marqueur « question de cours » (`options.courseQuestion`) ; vrai/faux en `melanger: non`
  (Vrai = 0, Faux = 1). Les cartes à retourner sont des modèles à part (`courseCard`).
- Méthodes : choix simple (bonne proposition écrite en premier, index 0), jamais de calcul, ou
  étapes à ranger (```ranger, `signe: aucun`, ordre affiché relevé par
  scripts/questions/ranger-attendus.ts).
- Cases : nombre, trois erreurs prévues par case.
Un coup de pouce par variation, qui ne donne jamais la réponse. Définitions de l'appli (96992ea8,
acaa7317) : médiane par le rang ; Q1 = plus petite valeur dont l'effectif cumulé atteint N/4.

Rangement = nœud du point (arbre en prod, 2026-12-14) : 3-056 → « médiane » ; 3-029 →
« quartiles » ; 3-030, 3-062 → « boîte à moustaches ».

Usage : python3 docs/wip/questions/series-3e-statistiques.py scripts/questions/3-series-statistiques
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
PRIM = r'\textcolor{{{color:primary.0}}}'

# Le message est réécrit à la résolution (couvrir-un-niveau.md § 5) : la spec le nomme sous sa
# forme réécrite ; le modèle garde l'écriture lisible. Les plus longues d'abord.
REECRITURES = []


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
    'M1': [['3', '0', '1', '2'], ['3', '0', '1', '2']],
    'M4': [['3', '0', '1', '2']],
}

N_MED = 'Statistiques > Indicateurs > médiane'
N_QUA = 'Statistiques > Indicateurs > quartiles'
N_BOI = 'Statistiques > Indicateurs > boîte à moustaches'


def c(contenu):
    return PRIM + '{' + contenu + '}'


def effectifs(titre, valeurs, effs):
    return ('```effectifs\ntitre: ' + titre + '\n'
            + ''.join(str(v) + ' = ' + str(n) + '\n' for v, n in zip(valeurs, effs))
            + 'lignes: effectifs\n```')


def barres(titre, axes, haut, valeurs, effs):
    return ('```barres\ntitre: ' + titre + '\naxes: ' + axes + '\naxe: 0 à ' + str(haut)
            + ', de 1 en 1\n'
            + ''.join(str(v) + ' = ' + str(n) + '\n' for v, n in zip(valeurs, effs))
            + 'description: Diagramme en barres des effectifs de chaque note, de '
            + str(valeurs[0]) + ' à ' + str(valeurs[-1]) + '.\n```')


def boite(axe, titre, nom, cinq):
    return ('```boite-a-moustaches\naxe: ' + axe + '\ntitre: ' + titre + '\n' + nom + ' = '
            + ' ; '.join(str(x) for x in cinq) + '\n```')


def virgule(x):
    """Nombre écrit à la française, en LaTeX (6.5 → 6{,}5)."""
    s = ('%g' % x)
    return s.replace('.', '{,}')


# =============================================================================================
# A. Médiane (3-056)
# =============================================================================================

ajouter('C1-cours-carte-la-mediane', modele(
    'Cours : la médiane d\'une série (carte)', N_MED, '3-056', 1,
    [carte_v('Qu\'est-ce que la **médiane** d\'une série statistique ? Comment la trouver ?',
             [r'La **médiane** partage la série **rangée** dans l\'ordre croissant en deux groupes'
              r' de **même effectif**.',
              r'Au moins la moitié des valeurs lui sont **inférieures ou égales**, au moins la'
              r' moitié lui sont **supérieures ou égales**.',
              r'Effectif total $N$ **impair** : la médiane est la valeur de rang'
              r' $\dfrac{N+1}{2}$. Exemple : $N=25$, c\'est la $13^{\text{e}}$ valeur.',
              r'Effectif total $N$ **pair** : c\'est la moyenne des valeurs de rangs'
              r' $\dfrac{N}{2}$ et $\dfrac{N}{2}+1$. Exemple : $N=30$, la moyenne des'
              r' $15^{\text{e}}$ et $16^{\text{e}}$ valeurs.',
              r'Avec un tableau d\'effectifs, on trouve la valeur de ce rang grâce aux **effectifs'
              r' cumulés croissants**.'],
             'Ranger, compter, puis chercher la valeur du milieu.')],
    [], 'Carte de cours : définition de la médiane, rang (N + 1)/2 ou moyenne des rangs N/2 et'
    ' N/2 + 1, lecture dans les effectifs cumulés', cours=True, carte=True))

H_C2 = ('La médiane est la valeur « du milieu » de la série rangée : elle dépend du rang des'
        ' valeurs, pas de leur taille.')
ajouter('C2-cours-vrai-faux-la-mediane', modele(
    'Cours : vrai ou faux sur la médiane', N_MED, '3-056', 1,
    [vrai_faux('Pour trouver la médiane d\'une série, il faut d\'abord ranger ses valeurs dans'
               ' l\'ordre croissant.', True,
               [r'La médiane est la valeur du milieu de la série **rangée**.',
                r'Sans ranger les valeurs, la valeur du milieu de la liste ne veut rien dire.'],
               H_C2),
     vrai_faux('La médiane d\'une série est toujours une des valeurs de la série.', False,
               [r'Avec un effectif pair, c\'est la moyenne de deux valeurs.',
                r'Exemple : $3\ ;\ 5\ ;\ 8\ ;\ 10$ a pour médiane $\dfrac{5+8}{2}=6{,}5$, qui'
                r' n\'est pas une valeur de la série.'], H_C2),
     vrai_faux('Si on remplace la plus grande valeur d\'une série par une valeur encore plus'
               ' grande, la médiane change.', False,
               [r'La plus grande valeur reste la dernière de la série rangée.',
                r'La valeur du milieu ne bouge pas : la médiane ne change pas (la moyenne, elle,'
                r' augmente).'], H_C2)],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, False),
    'Vrai ou faux : ranger d\'abord (vrai), toujours une valeur de la série (faux), une valeur'
    ' extrême change la médiane (faux)', cours=True))

H_M1 = ('Compter, trouver le rang du milieu, cumuler les effectifs, puis lire la valeur qui'
        ' atteint ce rang.')


def m1(n, rang_txt):
    return ranger('Une série est donnée par un tableau d\'effectifs ; son effectif total est $'
                  + str(n) + '$. On veut trouver sa médiane.\n\nRange les étapes dans l\'ordre.',
                  [r'Calculer l\'effectif total : $N=' + str(n) + '$',
                   r'Trouver le rang de la médiane : ' + rang_txt,
                   r'Calculer les effectifs cumulés croissants',
                   r'Lire la première valeur dont l\'effectif cumulé atteint ce rang'],
                  [r'On compte d\'abord toutes les valeurs : $N=' + str(n) + '$.',
                   r'On en déduit le rang du milieu : ' + rang_txt + '.',
                   r'Les effectifs cumulés croissants disent combien de valeurs sont inférieures'
                   r' ou égales à chaque valeur : la médiane est la première qui atteint ce rang.'],
                  H_M1)


ajouter('M1-methode-trouver-la-mediane-etapes', modele(
    'Méthode : trouver la médiane d\'un tableau d\'effectifs, les étapes', N_MED, '3-056', 1,
    [m1(25, r'$\dfrac{25+1}{2}=13$, la $13^{\text{e}}$ valeur'),
     m1(30, r'$\dfrac{30}{2}=15$, la moyenne des $15^{\text{e}}$ et $16^{\text{e}}$ valeurs')],
    [], 'Ranger les étapes pour trouver la médiane d\'une série à effectifs (N = 25, N = 30) :'
    ' effectif total, rang, effectifs cumulés, lecture', delay=60))

H_M2 = ('Effectif impair : une seule valeur au milieu. Effectif pair : deux valeurs au milieu, on'
        ' en fait la moyenne.')
MILIEU_LIGNE = 'La valeur écrite au milieu de la ligne des valeurs du tableau'
ajouter('M2-methode-rang-de-la-mediane', modele(
    'Méthode : le rang de la médiane', N_MED, '3-056', 1,
    [choix(r'Une série est donnée par un tableau d\'effectifs ; son effectif total est $30$.'
           '\n\nLa médiane de cette série est…',
           r'la moyenne de la $15^{\text{e}}$ et de la $16^{\text{e}}$ valeur',
           [r'la $15^{\text{e}}$ valeur', r'la $15{,}5^{\text{e}}$ valeur', MILIEU_LIGNE],
           [r'$30$ est pair : il y a deux valeurs au milieu, de rangs $\dfrac{30}{2}=15$ et $16$.',
            r'La médiane est la moyenne de la $15^{\text{e}}$ et de la $16^{\text{e}}$ valeur.'],
           H_M2),
     choix(r'Une série est donnée par un tableau d\'effectifs ; son effectif total est $25$.'
           '\n\nLa médiane de cette série est…',
           r'la $13^{\text{e}}$ valeur',
           [r'la $12^{\text{e}}$ valeur', r'la $12{,}5^{\text{e}}$ valeur', MILIEU_LIGNE],
           [r'$25$ est impair : la médiane est la valeur de rang $\dfrac{25+1}{2}=13$.',
            r'Il y a $12$ valeurs avant elle et $12$ après.'], H_M2)],
    specs_choix(0, 'moyenne des 15e et 16e', ['15e', '15,5e', 'milieu de la ligne'])
    + specs_choix(1, '13e', ['12e', '12,5e', 'milieu de la ligne']),
    'Choisir le rang de la médiane sans calculer : N = 30 → moyenne des 15e et 16e valeurs,'
    ' N = 25 → 13e (pièges : N/2, rang non entier, milieu du tableau)'))

H_P1 = ('Pour chaque classe : effectif total, rang du milieu, effectifs cumulés, puis la note qui'
        ' atteint ce rang.')
M_MILIEU = ('Tu as pris le milieu de la ligne des notes : il faut tenir compte des effectifs, en'
            ' comptant les élèves.')
M_MODE = ('C\'est la note la plus fréquente : la médiane partage les élèves en deux groupes de même'
          ' effectif.')
M_RANG = ('C\'est le rang de la médiane : cherche la note de l\'élève qui a ce rang, avec les'
          ' effectifs cumulés.')


def mediane_steps(nom, notes, effs):
    n = sum(effs)
    cumul, s = [], 0
    for e in effs:
        s += e
        cumul.append(s)
    if n % 2:
        r = (n + 1) // 2
        med = next(v for v, k in zip(notes, cumul) if k >= r)
        rang = r'$N=' + str(n) + r'$ est impair : la médiane est la $' + str(r) + r'^{\text{e}}$ note'
    else:
        r = n // 2
        med = next(v for v, k in zip(notes, cumul) if k >= r)
        med2 = next(v for v, k in zip(notes, cumul) if k >= r + 1)
        assert med == med2
        rang = (r'$N=' + str(n) + r'$ est pair : la médiane est la moyenne des $' + str(r)
                + r'^{\text{e}}$ et $' + str(r + 1) + r'^{\text{e}}$ notes')
    cum = ' ; '.join('$' + str(v) + r'$ → $' + str(k) + '$' for v, k in zip(notes, cumul))
    step = (nom + ' : ' + rang + '. Effectifs cumulés : ' + cum + '. Médiane : $'
            + c(str(med)) + '$.')
    return med, r, step


def p1(sur, notes, a_effs, b_effs, a_diag):
    med_a, r_a, st_a = mediane_steps('Classe A', notes, a_effs)
    med_b, r_b, st_b = mediane_steps('Classe B', notes, b_effs)
    haut = max(a_effs + b_effs) + 1
    tab = lambda effs: effectifs('Note sur ' + str(sur), notes, effs)
    dia = lambda nom, effs: barres('Notes de la classe ' + nom, 'Note ; Nombre d\'élèves', haut,
                                   notes, effs)
    if a_diag:
        bloc_a = 'Le diagramme donne les notes de la classe A :\n\n' + dia('A', a_effs)
        bloc_b = 'Voici les notes de la classe B :\n\n' + tab(b_effs)
    else:
        bloc_a = 'Voici les notes de la classe A :\n\n' + tab(a_effs)
        bloc_b = 'Le diagramme donne les notes de la classe B :\n\n' + dia('B', b_effs)
    enonce = ('Deux classes de 3e ont passé le même contrôle, noté sur $' + str(sur) + '$.\n\n'
              + bloc_a + '\n\n' + bloc_b + '\n\nDonne la note médiane de chaque classe.\n\n'
              'Classe A : $?$\n\nClasse B : $?$')
    milieu = (notes[len(notes) // 2 - 1] + notes[len(notes) // 2]) / 2

    def errs(effs, med, r):
        mode = notes[effs.index(max(effs))]
        out = [erreur(virgule(milieu), M_MILIEU, 'Milieu de la ligne des notes'),
               erreur(str(mode), M_MODE, 'Note de plus grand effectif'),
               erreur(str(r), M_RANG, 'Rang donné pour la médiane')]
        assert len({virgule(milieu), str(mode), str(r), str(med)}) == 4, (effs, med)
        return out

    blanks = [case(str(med_a), errs(a_effs, med_a, r_a)),
              case(str(med_b), errs(b_effs, med_b, r_b))]
    return (variation(enonce, blanks, [st_a, st_b], H_P1), [str(med_a), str(med_b)], blanks)


V_P1 = [p1(10, [4, 5, 6, 7, 8, 9], [2, 3, 5, 4, 6, 3], [2, 3, 4, 5, 7, 9], False),
        p1(20, [8, 9, 10, 11, 12, 13], [3, 4, 4, 5, 6, 3], [1, 2, 3, 3, 5, 6], True)]
S_P1 = []
for vi, (v, justes, blanks) in enumerate(V_P1):
    S_P1.append(spec('v' + str(vi) + ' : juste', vi, justes, 'correct'))
    S_P1 += specs_cases(vi, justes, 0, blanks[0]['expectedErrors'])
    S_P1 += specs_cases(vi, justes, 1, blanks[1]['expectedErrors'])
ajouter('P1-probleme-mediane-de-deux-classes', modele(
    'Problème : la note médiane de deux classes', N_MED, '3-056', 2,
    [v for v, _, _ in V_P1], S_P1,
    'Deux classes, un tableau d\'effectifs et un diagramme en barres : la médiane de chacune'
    ' (erreurs : milieu de la ligne des notes, note la plus fréquente, rang donné)', delay=120))


# =============================================================================================
# B. Quartiles (3-029)
# =============================================================================================

ajouter('C3-cours-carte-les-quartiles', modele(
    'Cours : les quartiles d\'une série (carte)', N_QUA, '3-029', 1,
    [carte_v('Que sont le **premier quartile** $Q_1$ et le **troisième quartile** $Q_3$ d\'une'
             ' série ? Comment les trouver ?',
             [r'$Q_1$ est la **plus petite valeur** de la série telle qu\'**au moins 25 %** des'
              r' valeurs lui sont inférieures ou égales.',
              r'$Q_3$ est la plus petite valeur de la série telle qu\'**au moins 75 %** des'
              r' valeurs lui sont inférieures ou égales.',
              r'Rang de $Q_1$ : $\dfrac{N}{4}$, **arrondi à l\'entier supérieur** ; rang de'
              r' $Q_3$ : $\dfrac{3N}{4}$, arrondi de même.',
              r'Exemple : $N=30$ ; $\dfrac{30}{4}=7{,}5$, donc $Q_1$ est la $8^{\text{e}}$'
              r' valeur ; $\dfrac{3\times 30}{4}=22{,}5$, donc $Q_3$ est la $23^{\text{e}}$.',
              r'$Q_1$ et $Q_3$ sont toujours des **valeurs de la série** ; on les lit, comme la'
              r' médiane, dans les effectifs cumulés.'],
             'Un quart des valeurs avant $Q_1$, trois quarts avant $Q_3$.')],
    [], 'Carte de cours : définition de Q1 et Q3, rangs N/4 et 3N/4 arrondis au-dessus, exemple'
    ' N = 30', cours=True, carte=True))

H_C4 = ('$Q_1$ : au moins un quart des valeurs lui sont inférieures ou égales ; $Q_3$ : au moins'
        ' trois quarts.')
ajouter('C4-cours-vrai-faux-les-quartiles', modele(
    'Cours : vrai ou faux sur les quartiles', N_QUA, '3-029', 1,
    [vrai_faux(r'Le premier quartile $Q_1$ d\'une série est toujours une des valeurs de la série.',
               True,
               [r'$Q_1$ est la plus petite **valeur de la série** telle qu\'au moins 25 % des'
                r' valeurs lui sont inférieures ou égales.',
                r'On le lit à un rang de la série rangée : c\'est donc une de ses valeurs.'], H_C4),
     vrai_faux(r'Environ la moitié des valeurs d\'une série sont comprises entre $Q_1$ et $Q_3$.',
               True,
               [r'Environ 25 % des valeurs sont avant $Q_1$, environ 25 % après $Q_3$.',
                r'Il en reste environ 50 % entre les deux.'], H_C4),
     vrai_faux(r'$Q_3-Q_1$ est l\'étendue de la série.', False,
               [r'L\'étendue est la différence entre la plus grande et la plus petite valeur.',
                r'$Q_3-Q_1$ est l\'**écart interquartile** : il ne tient pas compte des valeurs'
                r' extrêmes.'], H_C4)],
    specs_vf(0, True) + specs_vf(1, True) + specs_vf(2, False),
    'Vrai ou faux : Q1 valeur de la série (vrai), la moitié entre Q1 et Q3 (vrai), Q3 − Q1 étendue'
    ' (faux)', cours=True))

H_M3 = ('Rang de $Q_1$ : $\\dfrac{N}{4}$ ; rang de $Q_3$ : $\\dfrac{3N}{4}$ ; un rang non entier'
        ' s\'arrondit à l\'entier supérieur.')
ajouter('M3-methode-rang-d-un-quartile', modele(
    'Méthode : le rang d\'un quartile', N_QUA, '3-029', 1,
    [choix(r'Une série a pour effectif total $30$.' + '\n\nLe premier quartile $Q_1$ est…',
           r'la $8^{\text{e}}$ valeur',
           [r'la $7^{\text{e}}$ valeur', r'la moyenne de la $7^{\text{e}}$ et de la'
            r' $8^{\text{e}}$ valeur', r'la $15^{\text{e}}$ valeur'],
           [r'$\dfrac{30}{4}=7{,}5$ : ce rang n\'est pas entier.',
            r'On l\'arrondit à l\'entier **supérieur** : $Q_1$ est la $8^{\text{e}}$ valeur.'],
           H_M3),
     choix(r'Une série a pour effectif total $30$.' + '\n\nLe troisième quartile $Q_3$ est…',
           r'la $23^{\text{e}}$ valeur',
           [r'la $22^{\text{e}}$ valeur', r'la moyenne de la $22^{\text{e}}$ et de la'
            r' $23^{\text{e}}$ valeur', r'la $15^{\text{e}}$ valeur'],
           [r'$\dfrac{3\times 30}{4}=22{,}5$ : ce rang n\'est pas entier.',
            r'On l\'arrondit à l\'entier **supérieur** : $Q_3$ est la $23^{\text{e}}$ valeur.'],
           H_M3)],
    specs_choix(0, '8e', ['7e (arrondi au-dessous)', 'moyenne des 7e et 8e', '15e (médiane)'])
    + specs_choix(1, '23e', ['22e (arrondi au-dessous)', 'moyenne des 22e et 23e',
                             '15e (médiane)']),
    'Choisir le rang de Q1 ou Q3 sans calculer, N = 30 : 8e, 23e (pièges : arrondi au-dessous,'
    ' moyenne de deux valeurs, rang de la médiane)'))


# =============================================================================================
# C. Boîte à moustaches (3-030, 3-062)
# =============================================================================================

ajouter('C5-cours-carte-la-boite-a-moustaches', modele(
    'Cours : la boîte à moustaches (carte)', N_BOI, '3-030', 1,
    [carte_v('Que représente une **boîte à moustaches** ? Que lit-on dessus ?\n\n'
             + boite('0 à 20', 'Note sur 20', 'Notes', [3, 8, 11, 14, 19]),
             [r'Elle résume une série par **cinq valeurs**, placées sur un axe gradué : le'
              r' minimum, $Q_1$, la médiane, $Q_3$ et le maximum.',
              r'La **boîte** va de $Q_1$ à $Q_3$, avec un trait à la médiane ; les **moustaches**'
              r' vont jusqu\'au minimum et au maximum.',
              r'Chacune des quatre parties contient **environ un quart** des valeurs, qu\'elle soit'
              r' longue ou courte.',
              r'**Étendue** = maximum − minimum ; **écart interquartile** = $Q_3-Q_1$.',
              r'Ici : minimum $3$, $Q_1=8$, médiane $11$, $Q_3=14$, maximum $19$ ; étendue $16$,'
              r' écart interquartile $6$.'],
             'De gauche à droite : minimum, $Q_1$, médiane, $Q_3$, maximum.')],
    [], 'Carte de cours : les cinq valeurs de la boîte à moustaches, un quart des valeurs par'
    ' partie, étendue et écart interquartile, sur un exemple dessiné', cours=True, carte=True))

H_C6 = ('Une partie longue veut dire des valeurs écartées, pas des valeurs plus nombreuses : chaque'
        ' partie en contient environ un quart.')
BOITE_C6 = ('La boîte à moustaches résume les notes sur $20$ des élèves d\'une classe.\n\n'
            + boite('0 à 20', 'Note sur 20', 'Notes', [2, 8, 11, 13, 19]) + '\n\n')
ajouter('C6-cours-vrai-faux-lire-une-boite', modele(
    'Cours : vrai ou faux sur une boîte à moustaches', N_BOI, '3-062', 1,
    [vrai_faux(BOITE_C6 + 'Il y a plus de notes entre $2$ et $8$ qu\'entre $11$ et $13$, car la'
               ' première partie est plus longue.', False,
               [r'Chacune des quatre parties contient environ un quart des notes.',
                r'La partie de $2$ à $8$ est plus longue parce que ces notes sont plus'
                r' **écartées**, pas plus nombreuses.'], H_C6),
     vrai_faux(BOITE_C6 + 'Environ la moitié des notes sont comprises entre $8$ et $13$.', True,
               [r'La boîte va de $Q_1=8$ à $Q_3=13$.',
                r'Elle contient environ la moitié des notes : deux quarts.'], H_C6)],
    specs_vf(0, False) + specs_vf(1, True),
    'Vrai ou faux sur une boîte dessinée : la partie la plus longue contient le plus de valeurs'
    ' (faux), la moitié des valeurs dans la boîte (vrai)', cours=True))

H_M4 = ('Pour dessiner la boîte, il faut ses cinq valeurs ; les quartiles et la médiane se lisent'
        ' dans les effectifs cumulés.')
ajouter('M4-methode-construire-une-boite-etapes', modele(
    'Méthode : construire une boîte à moustaches, les étapes', N_BOI, '3-030', 1,
    [ranger('Une série est donnée par un tableau d\'effectifs. On veut construire sa boîte à'
            ' moustaches.\n\nRange les étapes dans l\'ordre.',
            [r'Repérer la plus petite et la plus grande valeur',
             r'Calculer les effectifs cumulés croissants',
             r'Trouver $Q_1$, la médiane et $Q_3$ par leurs rangs',
             r'Tracer l\'axe gradué, la boîte de $Q_1$ à $Q_3$, le trait de la médiane et les'
             r' moustaches'],
            [r'Le minimum et le maximum se lisent dans le tableau : ce sont les bouts des'
             r' moustaches.',
             r'Les effectifs cumulés donnent ensuite $Q_1$, la médiane et $Q_3$, par leurs rangs.',
             r'On dessine en dernier, une fois les cinq valeurs connues.'], H_M4)],
    [], 'Ranger les étapes de la construction d\'une boîte à moustaches : extrêmes, effectifs'
    ' cumulés, quartiles et médiane, tracé', delay=60))

H_P2 = ('$Q_1$ : au moins 25 % des valeurs lui sont inférieures ou égales. Calcule 25 % de'
        ' l\'effectif ; un nombre de nageurs est entier.')
M_P2_DESSOUS = ('Un quart de l\'effectif n\'est pas entier : « au moins » demande l\'entier'
                ' supérieur.')
M_P2_75 = 'C\'est au moins 75 % des nageurs qui ont un temps inférieur ou égal à $Q_3$, pas à $Q_1$.'
M_P2_MOITIE = 'La moitié des nageurs, c\'est pour la médiane : ici, on s\'arrête au premier quartile.'
M_P2_VALEUR = ('Tu as donné le temps $Q_1$, en minutes : on demande un nombre de nageurs.')


def p2(n, cinq, axe, erreurs, reponse):
    enonce = ('Un club de natation a chronométré ses $' + str(n) + '$ nageurs sur $1$ km. La boîte'
              ' à moustaches résume leurs temps, en minutes.\n\n'
              + boite(axe, 'Temps pour 1 km (min)', 'Nageurs', cinq) + '\n\n'
              'Le club sélectionne les nageurs dont le temps est inférieur ou égal au premier'
              ' quartile.\n\nAu moins combien de nageurs sont sélectionnés ?\n\n$?$ nageurs')
    q = n / 4
    calc = (r'$\dfrac{' + str(n) + '}{4}=' + virgule(q) + '$'
            + ('' if q == int(q) else r', arrondi à l\'entier supérieur'))
    steps = [r'Sur la boîte, $Q_1=' + str(cinq[1]) + r'$ min.',
             r'Au moins 25 % des nageurs ont un temps inférieur ou égal à $Q_1$ : ' + calc + '.',
             r'Au moins $' + c(str(reponse)) + r'$ nageurs sont sélectionnés.']
    return variation(enonce, [case(str(reponse), erreurs)], steps, H_P2), [str(reponse)]


V_P2 = [p2(40, [16, 22, 25, 29, 36], '10 à 40, de 2 en 2',
           [erreur('30', M_P2_75, '75 % de l\'effectif'),
            erreur('20', M_P2_MOITIE, 'La moitié'),
            erreur('22', M_P2_VALEUR, 'Valeur de Q1')], 10),
        p2(30, [15, 21, 24, 28, 34], '10 à 40, de 2 en 2',
           [erreur('7', M_P2_DESSOUS, 'Arrondi au-dessous'),
            erreur('15', M_P2_MOITIE, 'La moitié'),
            erreur('21', M_P2_VALEUR, 'Valeur de Q1')], 8)]
S_P2 = []
for vi, (v, justes) in enumerate(V_P2):
    S_P2.append(spec('v' + str(vi) + ' : juste', vi, justes, 'correct'))
    S_P2 += specs_cases(vi, justes, 0, v['blanks'][0]['expectedErrors'])
ajouter('P2-probleme-selection-par-le-premier-quartile', modele(
    'Problème : une sélection par le premier quartile', N_BOI, '3-062', 2,
    [v for v, _ in V_P2], S_P2,
    'Boîte à moustaches des temps de N nageurs : au moins combien ont un temps inférieur ou égal'
    ' à Q1 ? (N = 40 → 10, N = 30 → 8 ; erreurs : 75 %, la moitié, arrondi au-dessous, valeur de'
    ' Q1)', delay=90))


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
