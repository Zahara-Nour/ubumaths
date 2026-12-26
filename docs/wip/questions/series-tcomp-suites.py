"""Écrit les 18 modèles neufs du chantier series-tcomp-suites (Terminale maths complémentaires,
« Suivre une évolution jusqu'à l'équilibre : les suites ») dans scripts/questions/tcomp-series-suites/.

Phase 0 validée par David le 2026-12-12 : docs/wip/series-tcomp-suites-progress.md, section « Lot des
modèles : phase 0 », groupes A à H.

Formes (comme le lot series-tspe-suites) :
- Cours (A, B, D, G) : marqueur « question de cours » (`options.courseQuestion`) ; case choix
  mélangée, la bonne proposition écrite en premier (index 0) ; vrai/faux en `melanger: non`
  (Vrai = 0, Faux = 1). Les cartes à retourner sont des modèles à part (`courseCard`).
- Méthodes (C, E, H) : choix simple de la démarche, sans calcul, ou étapes à ranger (```ranger,
  `signe: aucun`, ordre affiché relevé par scripts/questions/ranger-attendus.ts).
- Problèmes (F) : une case par variation, erreurs prévues, spec `incorrect` qui nomme chaque message.
Un coup de pouce par variation, qui ne donne jamais la réponse. Limites en mots (approche intuitive du
BO), raisons positives seulement.

Pièges : pas de variable `e` (Euler) ; messages d'erreurs prévues recopiés sous la forme que donne
`question:specs`.

Usage : python3 docs/wip/questions/series-tcomp-suites.py scripts/questions/tcomp-series-suites
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'

N_COMP = 'Suites > Limites de suites > comparaison et encadrement'
N_GEO = 'Suites > Limites de suites > suites géométriques'
N_OPS = 'Suites > Limites de suites > opérations'
N_AG = 'Suites > Suites arithmético-géométriques'
N_AG_CST = 'Suites > Suites arithmético-géométriques > solution constante'
N_AG_AUX = 'Suites > Suites arithmético-géométriques > suite auxiliaire'
N_MOD = 'Suites > Généralités sur les suites > explicite ou par récurrence'
N_REC = 'Suites > Suites récurrentes'
N_ESC = 'Suites > Suites récurrentes > escalier'

LIM = r'\displaystyle\lim_{n\to+\infty}'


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
           carte=False, shared=None, delay=30):
    options = {}
    if cours:
        options['courseQuestion'] = True
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['T_COMP'], 'level': level, 'delay': delay,
         'status': 'draft'}
    if options:
        m['options'] = options
    m.update({'shared': shared or {}, 'variations': variations, 'testSpecs': specs})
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
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None):
    c = {'expectedAnswer': attendue}
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def variation(enonce, blanks, steps, hint, variables=None, conditions=None):
    return {'statement': enonce, 'variables': variables or [], 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect', variables))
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




MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# Places dans l'ordre AFFICHÉ, relevées par scripts/questions/ranger-attendus.ts.
ORDRES = {'C2-0': ['4', '0', '1', '2', '3'], 'E1-0': ['4', '0', '1', '2', '3'],
          'E1-1': ['4', '0', '1', '2', '3'], 'H1-0': ['4', '0', '1', '2', '3']}

# =============================================================================================
# A. Inégalités et gendarmes · Cours
# =============================================================================================

# A1 — carte, TCOMP-205
VERSO_A1 = [
    r'**Passage à la limite dans une inégalité.** Si $(u_n)$ converge vers $\ell$ et si'
    r' $u_n\leqslant M$ pour tout $n$, alors $\ell\leqslant M$. Une inégalité stricte devient'
    r' large : $u_n<M$ donne seulement $\ell\leqslant M$.',
    r'**Théorème des gendarmes.** Si $v_n\leqslant u_n\leqslant w_n$ à partir d\'un certain rang,'
    r' et si $(v_n)$ et $(w_n)$ tendent toutes les deux vers le même réel $\ell$, alors $(u_n)$'
    r' tend vers $\ell$.']
ajouter('A1-cours-carte-inegalites-et-gendarmes', modele(
    'Cours : énoncer le passage à la limite et les gendarmes (complémentaires)', N_COMP,
    'TCOMP-205', 1,
    [carte_v('Énonce le passage à la limite dans une inégalité, puis le théorème des gendarmes.',
             VERSO_A1, 'Une inégalité vraie pour tous les termes passe à la limite, avec une'
             ' précaution ; une suite coincée suit ce qui la coince.'),
     carte_v(r'Une suite convergente vérifie $u_n<5$ pour tout $n$ : que dire de sa limite ? Et'
             ' une suite coincée entre deux suites qui ont la même limite ?', VERSO_A1,
             'Attention à l\'inégalité stricte.')],
    [], 'Carte de cours : passage à la limite dans une inégalité, théorème des gendarmes',
    cours=True, carte=True))

# =============================================================================================
# B. Suites géométriques · Cours
# =============================================================================================

# B1 — carte, TCOMP-206
VERSO_B1 = [
    r'Pour un réel $q\geqslant 0$ :' '\n\n'
    r'- si $q>1$, $q^n$ tend vers $+\infty$ ;' '\n'
    r'- si $q=1$, $q^n=1$ pour tout $n$ ;' '\n'
    r'- si $0\leqslant q<1$, $q^n$ tend vers $0$.',
    r'Si $0\leqslant q<1$, $1+q+q^2+\cdots+q^n=\dfrac{1-q^{n+1}}{1-q}$ tend vers'
    r' $\dfrac{1}{1-q}$.']
ajouter('B1-cours-carte-limite-geometrique-raison-positive', modele(
    'Cours : énoncer la limite de qⁿ et de 1 + q + … + qⁿ (q ⩾ 0)', N_GEO, 'TCOMP-206', 1,
    [carte_v(r'Énonce la limite de la suite $(q^n)$ selon le réel $q\geqslant 0$.', VERSO_B1,
             r'Compare $q$ à $1$.'),
     carte_v(r'Pour $0\leqslant q<1$, quelle est la limite de $1+q+q^2+\cdots+q^n$ ?', VERSO_B1,
             'Pense à la formule de la somme, puis à la limite de la puissance qui y figure.')],
    [], 'Carte de cours : limite de qⁿ (q ⩾ 0), limite de la somme 1 + q + … + qⁿ (0 ⩽ q < 1)',
    cours=True, carte=True))

# B2 — vrai ou faux sur qⁿ, TCOMP-206
H_B2 = r'Compare la raison à $1$ : seule sa position par rapport à $1$ compte.'
ajouter('B2-cours-vrai-faux-limite-de-q-puissance-n', modele(
    'Cours : vrai ou faux sur la limite de qⁿ (q ⩾ 0)', N_GEO, 'TCOMP-206', 1,
    [vrai_faux(r'La suite $(0{,}99^n)$ tend vers $0$.', True,
               [r' : $0\leqslant 0{,}99<1$, donc $0{,}99^n$ tend vers $0$, même si la raison est'
                r' proche de $1$ (lentement : $0{,}99^{500}\approx 0{,}007$).'], H_B2),
     vrai_faux(r'La suite $(1{,}01^n)$ reste proche de $1$ quand $n$ devient grand.', False,
               [r' : $1{,}01>1$, donc $1{,}01^n$ tend vers $+\infty$ (par exemple'
                r' $1{,}01^{1000}>20\,000$).'], H_B2),
     vrai_faux(r'La suite $(1^n)$ tend vers $+\infty$.', False,
               [r' : $1^n=1$ pour tout $n$ ; la suite est constante et tend vers $1$.'], H_B2)],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, False),
    'Question de cours : 0,99ⁿ tend vers 0, 1,01ⁿ vers +∞, 1ⁿ reste égal à 1', cours=True))

# B3 — vrai ou faux sur la somme, TCOMP-207
H_B3 = r'Écris la somme avec la formule de $1+q+\cdots+q^n$, puis regarde la puissance de $q$.'
ajouter('B3-cours-vrai-faux-limite-de-la-somme-geometrique', modele(
    'Cours : vrai ou faux sur la limite de 1 + q + … + qⁿ', N_GEO, 'TCOMP-207', 2,
    [vrai_faux('Une somme de termes positifs qui augmente chaque fois qu\'on ajoute un terme tend'
               r' forcément vers $+\infty$.', False,
               [r' : $1+0{,}5+0{,}5^2+\cdots+0{,}5^n=\dfrac{1-0{,}5^{n+1}}{1-0{,}5}$ augmente, mais'
                r' tend vers $\dfrac{1}{1-0{,}5}=2$.'], H_B3),
     vrai_faux(r'La somme $1+0{,}5+0{,}25+\cdots+0{,}5^n$ finit par dépasser $2$ quand $n$ devient'
               ' assez grand.', False,
               [r' : elle vaut $\dfrac{1-0{,}5^{n+1}}{1-0{,}5}=2-0{,}5^n$, toujours strictement'
                r' inférieure à $2$ ; elle s\'en approche sans jamais l\'atteindre.'], H_B3)],
    specs_vf(0, False) + specs_vf(1, False),
    'Question de cours : une somme de termes positifs qui augmente peut converger ; 1 + 0,5 + … reste'
    ' sous 2', cours=True))

# =============================================================================================
# C. Choisir une méthode · Méthodes
# =============================================================================================

# C1 — quelle démarche pour cette limite ?, TCOMP-204
H_C1 = ('Regarde la forme de l\'écriture : des termes dont on connaît la limite ? un terme qui'
        ' oscille ? une puissance ? une somme de puissances ?')
O_OPS = 'les opérations sur les limites, directement'
O_GEND = r'un encadrement et le théorème des gendarmes'
O_QN = r'la limite de $q^n$ (suite géométrique)'
O_SOM = r'la formule de la somme $1+q+\cdots+q^n$, puis la limite de $q^{n+1}$'
O_FI = 'forme indéterminée : on conjecture la limite avec des valeurs'
CONS_C1 = ' Sans faire de calcul : quelle démarche est la plus adaptée pour étudier sa limite ?'


def c1(enonce, bonne, autres, steps):
    return choix(enonce + CONS_C1, bonne, autres, steps, H_C1)


ajouter('C1-methode-quelle-demarche-pour-une-limite', modele(
    'Méthode : quelle démarche pour la limite d\'une suite (complémentaires) ?', N_OPS, 'TCOMP-204',
    2,
    [c1(r'Pour tout entier $n\geqslant 1$, $u_n=2+\dfrac{3}{n}$.', O_OPS, [O_GEND, O_QN, O_FI],
        [r'$\dfrac{3}{n}$ tend vers $0$ : la somme tend vers $2$, par les opérations.']),
     c1(r'Pour tout entier $n\geqslant 1$, $u_n=5+\dfrac{(-1)^n}{n}$.', O_GEND, [O_OPS, O_QN, O_FI],
        [r'$(-1)^n$ oscille, mais $5-\dfrac{1}{n}\leqslant u_n\leqslant 5+\dfrac{1}{n}$ : les deux'
         r' bornes tendent vers $5$, et les gendarmes concluent.']),
     c1(r'Pour tout entier naturel $n$, $u_n=4\times0{,}7^n+1$.', O_QN, [O_SOM, O_GEND, O_FI],
        [r'$0\leqslant 0{,}7<1$, donc $0{,}7^n$ tend vers $0$, et $u_n$ vers $1$.']),
     c1(r'Pour tout entier naturel $n$, $S_n=1+0{,}5+0{,}5^2+\cdots+0{,}5^n$.', O_SOM,
        [O_QN, O_OPS, O_FI],
        [r'$S_n=\dfrac{1-0{,}5^{n+1}}{1-0{,}5}$ et $0{,}5^{n+1}$ tend vers $0$ : $S_n$ tend vers'
         r' $2$.']),
     c1(r'Pour tout entier naturel $n$, $u_n=n-\sqrt{n}$.', O_FI, [O_OPS, O_GEND, O_QN],
        [r'$n$ et $\sqrt{n}$ tendent tous les deux vers $+\infty$ : « $+\infty-\infty$ » est une'
         ' forme indéterminée, les opérations ne concluent pas.',
         r'Des valeurs ($u_{100}=90$, $u_{10\,000}=9\,900$) font conjecturer $+\infty$.'])],
    specs_choix(0, 'opérations', ['gendarmes', 'qⁿ', 'indéterminée'])
    + specs_choix(1, 'gendarmes', ['opérations', 'qⁿ', 'indéterminée'])
    + specs_choix(2, 'qⁿ', ['somme', 'gendarmes', 'indéterminée'])
    + specs_choix(3, 'somme', ['qⁿ', 'opérations', 'indéterminée'])
    + specs_choix(4, 'indéterminée', ['opérations', 'gendarmes', 'qⁿ']),
    'Choisir la démarche sans calculer : opérations, gendarmes, limite de qⁿ, formule de la somme,'
    ' forme indéterminée', delay=60))

# C2 — limite d'une somme géométrique : étapes, TCOMP-210
ajouter('C2-methode-limite-d-une-somme-geometrique-etapes', modele(
    'Méthode : limite d\'une somme de termes géométriques (étapes)', N_GEO, 'TCOMP-210', 2,
    [ranger(r'$(u_n)$ est une suite géométrique de premier terme $u_0=3$ et de raison $0{,}4$. On'
            r' cherche la limite de $S_n=u_0+u_1+\cdots+u_n$. Remets les étapes dans l\'ordre.',
            [r'Repérer le premier terme $3$ et la raison $q=0{,}4$.',
             r'Vérifier que $0\leqslant q<1$.',
             r'Écrire $S_n=3\times\dfrac{1-0{,}4^{n+1}}{1-0{,}4}$.',
             r'Comme $0\leqslant 0{,}4<1$, $0{,}4^{n+1}$ tend vers $0$.',
             r'Conclure : $S_n$ tend vers $\dfrac{3}{1-0{,}4}=5$.'],
            ['On identifie la suite, on vérifie que la formule de la limite s\'applique, on écrit'
             ' la somme, puis on passe à la limite.'],
            'Avant d\'écrire la formule, il faut savoir de quelle suite on additionne les termes.')],
    specs_ranger(0, ORDRES['C2-0']),
    'Remettre dans l\'ordre le calcul de la limite d\'une somme géométrique de raison entre 0 et 1',
    delay=90))

# =============================================================================================
# D. Suites arithmético-géométriques · Cours
# =============================================================================================

# D1 — carte, TCOMP-208
VERSO_D1 = [
    r'Une suite **arithmético-géométrique** vérifie $u_{n+1}=a\,u_n+b$ pour tout $n$ ($a\neq 1$).',
    r'La **solution constante** $\ell$ vérifie $\ell=a\ell+b$, soit $\ell=\dfrac{b}{1-a}$.',
    r'La suite $v_n=u_n-\ell$ est **géométrique** de raison $a$ : $v_n=(u_0-\ell)\,a^n$, donc'
    r' $u_n=(u_0-\ell)\,a^n+\ell$.',
    r'Si $0<a<1$, $a^n$ tend vers $0$ : $(u_n)$ tend vers $\ell$, quel que soit $u_0$.']
ajouter('D1-cours-carte-suite-arithmetico-geometrique', modele(
    'Cours : énoncer la méthode des suites arithmético-géométriques', N_AG, 'TCOMP-208', 1,
    [carte_v(r'Que sait-on d\'une suite vérifiant $u_{n+1}=a\,u_n+b$ ($a\neq1$) ?', VERSO_D1,
             'Une suite constante, une suite auxiliaire, une forme explicite, une limite.'),
     carte_v(r'Comment exprimer $u_n$ en fonction de $n$ quand $u_{n+1}=a\,u_n+b$ ?', VERSO_D1,
             'On se ramène à une suite géométrique.')],
    [], 'Carte de cours : solution constante, suite auxiliaire géométrique, forme explicite, limite',
    cours=True, carte=True))

# D2 — vrai ou faux, TCOMP-208
H_D2 = r'Cherche d\'abord le réel $\ell$ tel que $\ell=0{,}5\ell+3$.'
ajouter('D2-cours-vrai-faux-suite-arithmetico-geometrique', modele(
    'Cours : vrai ou faux sur une suite arithmético-géométrique', N_AG, 'TCOMP-208', 2,
    [vrai_faux(r'Les suites qui vérifient $u_{n+1}=0{,}5u_n+3$ pour tout $n$ ont une limite qui'
               r' dépend de leur premier terme $u_0$.', False,
               [r' : $u_n=(u_0-6)\times0{,}5^n+6$ et $0{,}5^n$ tend vers $0$ : toutes tendent vers'
                r' $6$, quel que soit $u_0$.'], H_D2),
     vrai_faux(r'La suite définie par $u_0=6$ et $u_{n+1}=0{,}5u_n+3$ est constante.', True,
               [r' : $0{,}5\times6+3=6$ ; $6$ est la solution constante, donc tous les termes'
                r' valent $6$.'], H_D2),
     vrai_faux(r'Si $u_{n+1}=0{,}5u_n+3$ pour tout $n$, la suite $v_n=u_n-6$ est arithmétique.',
               False,
               [r' : $v_{n+1}=u_{n+1}-6=0{,}5u_n-3=0{,}5(u_n-6)=0{,}5v_n$ : $(v_n)$ est'
                r' **géométrique** de raison $0{,}5$.'], H_D2)],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, False),
    'Question de cours : limite indépendante de u₀, solution constante, suite auxiliaire géométrique',
    cours=True))

# =============================================================================================
# E. Suites arithmético-géométriques · Méthodes
# =============================================================================================

# E1 — exprimer uₙ en fonction de n : étapes, TCOMP-214
H_E1 = 'On se ramène à une suite géométrique, dont on connaît la forme explicite.'
ajouter('E1-methode-forme-explicite-arithmetico-geometrique-etapes', modele(
    'Méthode : exprimer uₙ quand uₙ₊₁ = a·uₙ + b (étapes)', N_AG_AUX, 'TCOMP-214', 2,
    [ranger(r'La suite $(u_n)$ est définie par $u_0=10$ et $u_{n+1}=0{,}8u_n+4$. On veut'
            r' exprimer $u_n$ en fonction de $n$. Remets les étapes dans l\'ordre.',
            [r'Résoudre $\ell=0{,}8\ell+4$ : $\ell=20$.',
             r'Poser $v_n=u_n-20$.',
             r'Montrer que $v_{n+1}=0{,}8v_n$ : $(v_n)$ est géométrique de raison $0{,}8$.',
             r'Écrire $v_n=v_0\times0{,}8^n=-10\times0{,}8^n$.',
             r'Revenir à $u_n$ : $u_n=v_n+20=20-10\times0{,}8^n$.'],
            ['La solution constante donne la suite auxiliaire, géométrique ; sa forme explicite'
             ' donne celle de $(u_n)$.'], H_E1),
     ranger(r'La suite $(u_n)$ est définie par $u_0=1$ et $u_{n+1}=\dfrac{1}{3}u_n+2$. On veut'
            r' exprimer $u_n$ en fonction de $n$. Remets les étapes dans l\'ordre.',
            [r'Résoudre $\ell=\dfrac{1}{3}\ell+2$ : $\ell=3$.',
             r'Poser $v_n=u_n-3$.',
             r'Montrer que $v_{n+1}=\dfrac{1}{3}v_n$ : $(v_n)$ est géométrique de raison'
             r' $\dfrac{1}{3}$.',
             r'Écrire $v_n=v_0\times\left(\dfrac{1}{3}\right)^n=-2\times\left(\dfrac{1}{3}\right)^n$.',
             r'Revenir à $u_n$ : $u_n=v_n+3=3-2\times\left(\dfrac{1}{3}\right)^n$.'],
            ['La solution constante donne la suite auxiliaire, géométrique ; sa forme explicite'
             ' donne celle de $(u_n)$.'], H_E1)],
    specs_ranger(0, ORDRES['E1-0']) + specs_ranger(1, ORDRES['E1-1']),
    'Remettre dans l\'ordre : solution constante, suite auxiliaire, raison, forme explicite de vₙ'
    ' puis de uₙ (a décimal, a fraction)', delay=90))

# E2 — la solution constante, TCOMP-213
H_E2 = r'Que devient la relation $u_{n+1}=0{,}6u_n+8$ si on retranche $\ell$ des deux côtés ?'
ajouter('E2-methode-solution-constante-et-suite-auxiliaire', modele(
    'Méthode : à quoi sert la solution constante ?', N_AG_CST, 'TCOMP-213', 2,
    [choix(r'La suite $(u_n)$ vérifie $u_{n+1}=0{,}6u_n+8$ pour tout $n$, et $\ell=20$ vérifie'
           r' $\ell=0{,}6\ell+8$. Pour exprimer $u_n$ en fonction de $n$, quelle suite étudier ?',
           r'$v_n=u_n-20$', [r'$v_n=u_n+20$', r'$v_n=u_n-8$', r'$v_n=\dfrac{u_n}{20}$'],
           [r'$v_{n+1}=u_{n+1}-20=0{,}6u_n+8-20=0{,}6(u_n-20)=0{,}6v_n$ : $(v_n)$ est géométrique'
            r' de raison $0{,}6$.'], H_E2),
     choix(r'La suite $(u_n)$ vérifie $u_{n+1}=0{,}6u_n+8$ pour tout $n$. Pourquoi cherche-t-on le'
           r' réel $\ell$ tel que $\ell=0{,}6\ell+8$ ?',
           r'la suite constante égale à $\ell$ vérifie la même relation, et $u_n-\ell$ est alors'
           r' géométrique de raison $0{,}6$',
           [r'$\ell$ est le premier terme de la suite $(u_n)$',
            r'$\ell$ est la raison de la suite $(u_n)$',
            r'$\ell$ est la valeur de $u_1$'],
           [r'En retranchant $\ell=0{,}6\ell+8$ à $u_{n+1}=0{,}6u_n+8$ :'
            r' $u_{n+1}-\ell=0{,}6(u_n-\ell)$. Ici $\ell=20$.'], H_E2)],
    specs_choix(0, 'uₙ − ℓ', ['uₙ + ℓ', 'uₙ − b', 'uₙ / ℓ'])
    + specs_choix(1, 'même relation', ['premier terme', 'raison', 'u₁']),
    'Choisir la suite auxiliaire vₙ = uₙ − ℓ et dire pourquoi on cherche la solution constante',
    delay=60))

# E3 — quelle famille, quelle méthode ?, TCOMP-208
H_E3 = r'Regarde si l\'on ajoute un nombre, si l\'on multiplie, ou les deux.'
F_ARI = r'arithmétique : $u_n=u_0+{{r}}n$'
F_GEO = r'géométrique : $u_n=u_0\times{{eval:k/100;d}}^n$'
F_AG = r'arithmético-géométrique : chercher $\ell$ tel que $\ell=a\ell+b$, puis poser $v_n=u_n-\ell$'
F_AUC = 'aucune de ces familles'
ajouter('E3-methode-arithmetique-geometrique-ou-arithmetico-geometrique', modele(
    'Méthode : arithmétique, géométrique ou arithmético-géométrique ?', N_AG, 'TCOMP-208', 1,
    [choix(r'La suite $(u_n)$ vérifie $u_{n+1}=u_n+{{r}}$ pour tout $n$. Quelle est sa nature, et'
           ' donc quelle méthode s\'applique ?', F_ARI, [r'géométrique : $u_n=u_0\times{{r}}^n$', F_AG, F_AUC],
           [r'On ajoute ${{r}}$ à chaque étape ($a=1$) : la suite est arithmétique de raison'
            r' ${{r}}$.'], H_E3, [var('r', '3..9')]),
     choix(r'La suite $(u_n)$ vérifie $u_{n+1}={{eval:k/100;d}}u_n$ pour tout $n$. Quelle est sa nature, et'
           ' donc quelle méthode s\'applique ?', F_GEO, [r'arithmétique : $u_n=u_0+{{eval:k/100;d}}n$', F_AG, F_AUC],
           [r'On multiplie par ${{eval:k/100;d}}$ à chaque étape ($b=0$) : la suite est géométrique de raison'
            r' ${{eval:k/100;d}}$.'], H_E3, [var('k', '105|120|80|90')]),
     choix(r'La suite $(u_n)$ vérifie $u_{n+1}={{eval:k/100;d}}u_n-{{b}}$ pour tout $n$. Quelle est sa'
           ' nature, et donc quelle méthode s\'applique ?', F_AG,
           [F_ARI.replace('{{r}}', '{{b}}'), F_GEO, F_AUC],
           [r'On multiplie par ${{eval:k/100;d}}$ puis on retranche ${{b}}$ : la suite est'
            ' arithmético-géométrique ; on passe par la solution constante.'], H_E3,
           [var('k', '105|120|80|90'), var('b', '10|20|40|50')])],
    specs_choix(0, 'arithmétique', ['géométrique', 'arithmético-géométrique', 'aucune'], {'r': 5})
    + specs_choix(1, 'géométrique', ['arithmétique', 'arithmético-géométrique', 'aucune'],
                  {'k': 105})
    + specs_choix(2, 'arithmético-géométrique', ['arithmétique', 'géométrique', 'aucune'],
                  {'k': 80, 'b': 20}),
    'Reconnaître la famille de uₙ₊₁ = a·uₙ + b (a = 1, b = 0, ou les deux) et la méthode qui va avec',
    delay=60))

# =============================================================================================
# F. Modéliser une évolution · Problèmes
# =============================================================================================

DEC = {'blankDefaults': {'acceptDecimal': True}}
K100 = '{{eval:k/100;d}}'
B_N = '{{eval:20*(1-k/100)}}'
CAFE = (r'Un café sort de la machine à ${{t0}}~\unit{°C}$ dans une pièce à $20~\unit{°C}$. On admet'
        r' que, chaque minute, l\'écart entre la température du café et celle de la pièce est'
        r' multiplié par $' + K100 + r'$ (loi de refroidissement de Newton). On note $T_n$ la'
        r' température du café, en degrés Celsius, au bout de $n$ minutes : $T_0={{t0}}$.')
REL = r'$T_{n+1}=' + K100 + r'\,T_n+' + B_N + '$'
V_NEWTON = [var('t0', '70|80|90'), var('k', '75|80|90')]

# F1 — refroidissement de Newton, TCOMP-377
M_F1_20 = (r'Seul l\'écart à $20$ est multiplié : écris $T_{n + 1} - 20$ en fonction de $T_n - 20$,'
           ' puis développe.')
M_F1_OUBLI = r'Après avoir développé, tu as oublié d\'ajouter $20$.'
M_F1_ZERO = r'C\'est l\'écart à $20$ qui tend vers $0$, pas la température.'
M_F1_T0 = 'C\'est la température de départ : le café refroidit.'
M_F1_B = r'C\'est le nombre ajouté dans la relation, pas la limite.'
M_F1_T1 = r'C\'est $T_1$ : applique la relation une deuxième fois.'
M_F1_SANSB = r'Tu as oublié le nombre ajouté à chaque étape.'
ajouter('F1-probleme-refroidissement-de-newton', modele(
    'Refroidissement d\'un café : loi de Newton, modèle discret', N_MOD, 'TCOMP-377', 2,
    [variation(CAFE + '\n\nComplète la relation de récurrence.\n\n$T_{n+1}=' + K100 + r'\,T_n+?$',
               [case(B_N, [erreur('20', M_F1_20, 'Écart non développé'),
                           erreur('-{{eval:20*k/100}}', M_F1_OUBLI, 'Oubli du + 20')])],
               [r'$T_{n+1}-20=' + K100 + r'(T_n-20)$, donc $T_{n+1}=' + K100 + r'\,T_n-'
                '{{eval:20*k/100}}+20=' + K100 + r'\,T_n+\textcolor{{{color:primary.0}}}{' + B_N
                + '}$.'],
               'Écris d\'abord l\'égalité sur les écarts à $20$, puis isole $T_{n+1}$.', V_NEWTON),
     variation(CAFE + ' On a ' + REL + '.\n\nVers quelle température le café tend-il ?\n\n$?$',
               [case('20', [erreur('0', M_F1_ZERO, 'Limite 0'),
                            erreur('{{t0}}', M_F1_T0, 'Température de départ'),
                            erreur(B_N, M_F1_B, 'Nombre ajouté')])],
               [r'La solution constante vérifie $\ell=' + K100 + r'\ell+' + B_N + r'$, soit'
                r' $\ell=20$.',
                r'$T_n=({{t0}}-20)\times' + K100 + r'^n+20$ et $0<' + K100 + r'<1$ : $T_n$ tend'
                r' vers $\textcolor{{{color:primary.0}}}{20}$, la température de la pièce.'],
               'Cherche la solution constante, ou pense à ce qui se passe physiquement.',
               V_NEWTON),
     variation(CAFE + ' On a ' + REL + '.\n\nCalcule $T_2$.\n\n$T_2=?$',
               [case('{{eval:k/100*(k/100*t0+20*(1-k/100))+20*(1-k/100)}}',
                     [erreur('{{eval:k/100*t0+20*(1-k/100)}}', M_F1_T1, 'T₁'),
                      erreur('{{eval:(k/100)^2*t0}}', M_F1_SANSB, 'Oubli du nombre ajouté')])],
               [r'$T_1=' + K100 + r'\times{{t0}}+' + B_N + '={{eval:k/100*t0+20*(1-k/100)}}$.',
                r'$T_2=' + K100 + r'\times{{eval:k/100*t0+20*(1-k/100)}}+' + B_N
                + r'=\textcolor{{{color:primary.0}}}{ {{eval:k/100*(k/100*t0+20*(1-k/100))+20*(1-k/100)}} }$.'],
               'Calcule d\'abord $T_1$ à partir de $T_0$.', V_NEWTON)],
    [spec('v0 : k = 0,8 → 4', 0, '4', 'correct', {'t0': 80, 'k': 80}),
     spec('Erreur : 20', 0, '20', 'incorrect', {'t0': 80, 'k': 80}, M_F1_20),
     spec('Erreur : −16', 0, '-16', 'incorrect', {'t0': 80, 'k': 80}, M_F1_OUBLI),
     spec('v1 : 20', 1, '20', 'correct', {'t0': 80, 'k': 80}),
     spec('Erreur : 0', 1, '0', 'incorrect', {'t0': 80, 'k': 80}, M_F1_ZERO),
     spec('Erreur : 80', 1, '80', 'incorrect', {'t0': 80, 'k': 80}, M_F1_T0),
     spec('Erreur : 4', 1, '4', 'incorrect', {'t0': 80, 'k': 80}, M_F1_B),
     spec('v2 : 58,4', 2, '58{,}4', 'correct', {'t0': 80, 'k': 80}),
     spec('v2 : 58.4', 2, '58.4', 'correct', {'t0': 80, 'k': 80}),
     spec('Erreur : T₁', 2, '68', 'incorrect', {'t0': 80, 'k': 80}, M_F1_T1),
     spec('Erreur : oubli du nombre ajouté', 2, '51{,}2', 'incorrect', {'t0': 80, 'k': 80},
          M_F1_SANSB)],
    'Loi de refroidissement de Newton, modèle discret : relation Tₙ₊₁ = a·Tₙ + b, température'
    ' d\'équilibre, calcul de T₂', shared=DEC, delay=90))

# F2 — remboursement d'un emprunt, TCOMP-377
DETTE = (r'Léo emprunte ${{d0}}~\unit{€}$. Chaque mois, la somme due augmente de ${{t}}~\%$'
         r' (intérêts), puis Léo rembourse ${{m}}~\unit{€}$. On note $D_n$ la somme due, en euros,'
         r' au bout de $n$ mois : $D_0={{d0}}$.')
A_D = '{{eval:1+t/100;d}}'
M_F2_T = r'Avec ce coefficient, on ne garde que les intérêts : la dette elle-même disparaît.'
M_F2_DIX = r'Un pourcentage se divise par $100$, pas par $10$.'
M_F2_SIGNE = r'Vérifie le signe : regroupe les termes en $\ell$ d\'un même côté.'
M_F2_CENT = r'Un pourcentage se divise par $100$, pas seulement par le nombre de pour cent.'
ajouter('F2-probleme-remboursement-d-un-emprunt', modele(
    'Remboursement d\'un emprunt : relation, solution constante, dette qui grandit', N_MOD,
    'TCOMP-377', 2,
    [variation(DETTE + '\n\nComplète la relation de récurrence.\n\n$D_{n+1}=?\\times D_n-{{m}}$',
               [case('{{eval:1+t/100}}', [erreur('{{eval:t/100}}', M_F2_T, 'Coefficient t/100'),
                                          erreur('{{eval:1+t/10}}', M_F2_DIX, 'Division par 10')])],
               [r'Augmenter de ${{t}}~\%$, c\'est multiplier par $1+\dfrac{ {{t}} }{100}=' + A_D
                + r'$ ; puis on retranche ${{m}}$ : $D_{n+1}=\textcolor{{{color:primary.0}}}{'
                + A_D + r'}\,D_n-{{m}}$.'],
               'Par quel nombre multiplie-t-on une somme qui augmente de quelques pour cent ?',
               [var('d0', '5000|8000|10000'), var('t', '1|2'), var('m', '100|150|200')]),
     variation(DETTE + r' On a $D_{n+1}=' + A_D + r'\,D_n-{{m}}$.'
               '\n\nQuelle est la solution constante $\\ell$, telle que $\\ell=' + A_D
               + r'\,\ell-{{m}}$ ?' '\n\n$\\ell=?$',
               [case('{{eval:m/(t/100)}}', [erreur('-{{eval:m/(t/100)}}', M_F2_SIGNE, 'Signe'),
                                            erreur('{{eval:m/t}}', M_F2_CENT, 'Division par t')])],
               [r'$\ell=' + A_D + r'\,\ell-{{m}}$ donne $' + '{{eval:t/100;d}}' + r'\,\ell={{m}}$,'
                r' soit $\ell=\textcolor{{{color:primary.0}}}{ {{eval:m/(t/100)}} }$.',
                r'Si la dette valait ${{eval:m/(t/100)}}~\unit{€}$, les intérêts du mois seraient'
                r' exactement égaux à la mensualité : elle ne bougerait plus.'],
               r'Regroupe les termes en $\ell$ d\'un même côté.',
               [var('d0', '5000|8000|10000'), var('t', '1|2'), var('m', '100|150|200')]),
     choix(r'Léo emprunte $20\,000~\unit{€}$. Chaque mois, la somme due augmente de $1~\%$, puis'
           r' Léo rembourse ${{m}}~\unit{€}$ : $D_{n+1}=1{,}01\,D_n-{{m}}$, $D_0=20\,000$. La'
           r' solution constante vaut $\ell={{eval:100*m}}$, et $D_n=(20\,000-{{eval:100*m}})'
           r'\times1{,}01^n+{{eval:100*m}}$. Que devient la dette ?',
           'elle augmente sans limite : la mensualité ne couvre même pas les intérêts',
           ['elle diminue et finit par être remboursée',
            r'elle se stabilise autour de ${{eval:100*m}}~\unit{€}$',
            'elle tend vers $0$'],
           [r'$20\,000-{{eval:100*m}}>0$ et $1{,}01>1$ : $1{,}01^n$ tend vers $+\infty$, et $D_n$'
            ' aussi.',
            r'Les intérêts du premier mois ($200~\unit{€}$) dépassent la mensualité'
            r' (${{m}}~\unit{€}$) : la dette grandit chaque mois.'],
           'Regarde le signe de $D_0-\\ell$, puis la limite de $1{,}01^n$.',
           [var('m', '120|150|180')])],
    [spec('v0 : t = 1 → 1,01', 0, '1{,}01', 'correct', {'d0': 10000, 't': 1, 'm': 150}),
     spec('v0 : 1.01', 0, '1.01', 'correct', {'d0': 10000, 't': 1, 'm': 150}),
     spec('Erreur : 0,01', 0, '0{,}01', 'incorrect', {'d0': 10000, 't': 1, 'm': 150}, M_F2_T),
     spec('Erreur : 1,1', 0, '1{,}1', 'incorrect', {'d0': 10000, 't': 1, 'm': 150}, M_F2_DIX),
     spec('v1 : t = 2, m = 150 → 7500', 1, '7500', 'correct', {'d0': 10000, 't': 2, 'm': 150}),
     spec('Erreur : signe', 1, '-7500', 'incorrect', {'d0': 10000, 't': 2, 'm': 150}, M_F2_SIGNE),
     spec('Erreur : division par t', 1, '75', 'incorrect', {'d0': 10000, 't': 2, 'm': 150},
          M_F2_CENT)]
    + specs_choix(2, 'augmente', ['remboursée', 'stable', 'tend vers 0'], {'m': 150}),
    'Emprunt à intérêts mensuels : relation Dₙ₊₁ = a·Dₙ − m, solution constante, dette qui grandit'
    ' si la mensualité est trop petite', shared=DEC, delay=90))

# F3 — modèle de Verhulst discret, TCOMP-212
VERHULST = (r'Sur une île, une population de lapins est modélisée par la relation'
            r' $N_{n+1}=N_n+0{,}001\,N_n(500-N_n)$ (modèle de Verhulst), où $N_n$ est l\'effectif'
            r' au bout de $n$ années.')


def tableau(lignes):
    return '\n\n| $n$ | $N_n$ |\n|---|---|\n' + ''.join(
        f'| ${n}$ | ${v}$ |\n' for n, v in lignes)


M_F3_DERNIER = 'C\'est un terme arrondi : les termes suivants s\'en rapprochent encore.'
M_F3_INF = 'Les termes augmentent, mais de moins en moins : ils ne dépassent pas une valeur.'
M_F3_N0 = 'C\'est l\'effectif de départ : la population change.'
M_F3_ZERO = 'La population diminue, mais les termes ne descendent pas en dessous d\'une valeur.'
M_F3_OUBLI = r'Tu as oublié le facteur $N_n$ dans $0{,}001\,N_n(500-N_n)$.'
M_F3_SEUL = r'C\'est seulement l\'accroissement : ajoute-le à $N_0$.'
ajouter('F3-probleme-modele-de-verhulst-discret', modele(
    'Population de lapins : modèle de Verhulst discret', N_REC, 'TCOMP-212', 2,
    [variation(VERHULST + r' On a $N_0=100$ ; un tableur donne les termes suivants, arrondis au'
               ' dixième.' + tableau([(0, 100), (1, 140), (2, '190{,}4'), (5, '311{,}8'),
                                      (10, '493{,}0'), (15, '499{,}8')])
               + '\nQuelle limite peut-on conjecturer pour $(N_n)$ ?\n\n$?$',
               [case('500', [erreur('499{,}8', M_F3_DERNIER, 'Dernier terme'),
                             erreur('+\\infty', M_F3_INF, 'Croissance sans limite'),
                             erreur('100', M_F3_N0, 'Effectif de départ')])],
               [r'Les termes augmentent de moins en moins et se rapprochent de'
                r' $\textcolor{{{color:primary.0}}}{500}$.',
                r'$500$ est l\'effectif d\'équilibre : si $N_n=500$, alors $500-N_n=0$ et'
                r' $N_{n+1}=500$.'],
               'De quel nombre les termes se rapprochent-ils ?'),
     variation(VERHULST + r' On a $N_0=700$ ; un tableur donne les termes suivants, arrondis au'
               ' dixième.' + tableau([(0, 700), (1, 560), (2, '526{,}4'), (4, '506{,}1'),
                                      (6, '501{,}5'), (8, '500{,}4')])
               + '\nQuelle limite peut-on conjecturer pour $(N_n)$ ?\n\n$?$',
               [case('500', [erreur('0', M_F3_ZERO, 'Limite 0'),
                             erreur('700', M_F3_N0, 'Effectif de départ'),
                             erreur('500{,}4', M_F3_DERNIER, 'Dernier terme')])],
               [r'Les termes diminuent de moins en moins et se rapprochent de'
                r' $\textcolor{{{color:primary.0}}}{500}$ : trop nombreux, les lapins manquent de'
                ' nourriture, et la population redescend vers l\'équilibre.'],
               'De quel nombre les termes se rapprochent-ils ?'),
     variation(VERHULST + r' On a $N_0={{p}}$.' '\n\nCalcule $N_1$.\n\n$N_1=?$',
               [case('{{eval:p+p*(500-p)/1000}}',
                     [erreur('{{eval:p+(500-p)/1000}}', M_F3_OUBLI, 'Oubli de N₀'),
                      erreur('{{eval:p*(500-p)/1000}}', M_F3_SEUL, 'Accroissement seul')])],
               [r'$N_1={{p}}+0{,}001\times{{p}}\times(500-{{p}})={{p}}+{{eval:p*(500-p)/1000}}'
                r'=\textcolor{{{color:primary.0}}}{ {{eval:p+p*(500-p)/1000}} }$.'],
               r'Remplace $N_n$ par $N_0$ partout dans la relation.', [var('p', '100|200|300')])],
    [spec('v0 : 500', 0, '500', 'correct'),
     spec('Erreur : dernier terme', 0, '499{,}8', 'incorrect', None, M_F3_DERNIER),
     spec('Erreur : +∞', 0, '+\\infty', 'incorrect', None, M_F3_INF),
     spec('Erreur : N₀', 0, '100', 'incorrect', None, M_F3_N0),
     spec('v1 : 500', 1, '500', 'correct'),
     spec('Erreur : 0', 1, '0', 'incorrect', None, M_F3_ZERO),
     spec('Erreur : N₀', 1, '700', 'incorrect', None, M_F3_N0),
     spec('Erreur : dernier terme', 1, '500{,}4', 'incorrect', None, M_F3_DERNIER),
     spec('v2 : p = 100 → 140', 2, '140', 'correct', {'p': 100}),
     spec('Erreur : oubli de N₀', 2, '100{,}4', 'incorrect', {'p': 100}, M_F3_OUBLI),
     spec('Erreur : accroissement seul', 2, '40', 'incorrect', {'p': 100}, M_F3_SEUL)],
    'Modèle de Verhulst discret : conjecturer l\'effectif d\'équilibre d\'après un tableau de'
    ' valeurs (départ sous ou au-dessus), calculer N₁', shared=DEC, delay=90))

# =============================================================================================
# G. Représenter et conjecturer · Cours
# =============================================================================================

# G1 — carte, TCOMP-211
VERSO_G1 = [
    r'Pour $u_{n+1}=f(u_n)$, on trace $\mathcal{C}_f$ et la droite d\'équation $y=x$.',
    r'- On place $u_0$ sur l\'axe des abscisses et on monte jusqu\'à $\mathcal{C}_f$ : l\'ordonnée'
    r' du point atteint est $u_1=f(u_0)$.' '\n'
    r'- On rejoint horizontalement la droite $y=x$, puis on redescend : on lit $u_1$ sur l\'axe'
    r' des abscisses.' '\n'
    r'- On recommence à partir de $u_1$.',
    r'Si les marches se resserrent vers un point, la limite conjecturée est l\'**abscisse d\'un'
    r' point d\'intersection** de $\mathcal{C}_f$ et de la droite $y=x$.']
ajouter('G1-cours-carte-construction-en-escalier', modele(
    'Cours : construire l\'escalier et conjecturer la limite', N_ESC, 'TCOMP-211', 1,
    [carte_v(r'Comment construit-on l\'escalier d\'une suite $u_{n+1}=f(u_n)$ ?', VERSO_G1,
             r'Deux tracés : la courbe de $f$ et une droite qui sert de miroir.'),
     carte_v(r'Sur l\'escalier d\'une suite $u_{n+1}=f(u_n)$, où lit-on la limite conjecturée ?',
             VERSO_G1, 'Là où les marches se resserrent.')],
    [], 'Carte de cours : construction en escalier, limite conjecturée sur la droite y = x',
    cours=True, carte=True))

# G2 — l'escalier, TCOMP-211
H_G2 = r'Sur l\'escalier, chaque terme se lit d\'abord en ordonnée, sur $\mathcal{C}_f$.'
ajouter('G2-cours-lire-la-construction-en-escalier', modele(
    'Cours : lire la construction en escalier', N_ESC, 'TCOMP-211', 1,
    [choix(r'Dans la construction en escalier d\'une suite $u_{n+1}=f(u_n)$, à quoi sert la droite'
           r' d\'équation $y=x$ ?',
           r'à reporter $u_{n+1}$, lu en ordonnée, sur l\'axe des abscisses',
           [r'à lire la limite de $f$', r'à tracer la courbe de $f$',
            'à vérifier que la suite est croissante'],
           [r'Le point de la droite $y=x$ d\'ordonnée $u_{n+1}$ a pour abscisse $u_{n+1}$ : on peut'
            ' repartir de l\'axe des abscisses.'], H_G2),
     choix(r'On place $u_0$ sur l\'axe des abscisses et on monte verticalement jusqu\'à'
           r' $\mathcal{C}_f$. Que vaut l\'ordonnée du point atteint ?',
           r'$u_1=f(u_0)$', [r'$u_0$', r'$u_2$', r'$f(u_1)$'],
           [r'Le point de $\mathcal{C}_f$ d\'abscisse $u_0$ a pour ordonnée $f(u_0)=u_1$.'], H_G2),
     choix(r'Sur l\'escalier d\'une suite $u_{n+1}=f(u_n)$, les marches se resserrent. Où chercher'
           ' la limite conjecturée ?',
           r'à l\'abscisse d\'un point d\'intersection de $\mathcal{C}_f$ et de la droite $y=x$',
           [r'à l\'ordonnée du point de $\mathcal{C}_f$ d\'abscisse $u_0$',
            r'à l\'abscisse du point le plus haut de $\mathcal{C}_f$',
            r'à l\'intersection de $\mathcal{C}_f$ avec l\'axe des abscisses'],
           [r'Les marches se resserrent vers un point où $f(x)=x$ : un point commun à'
            r' $\mathcal{C}_f$ et à la droite $y=x$.'], H_G2)],
    specs_choix(0, 'reporter', ['limite de f', 'tracer', 'croissante'])
    + specs_choix(1, 'u₁', ['u₀', 'u₂', 'f(u₁)'])
    + specs_choix(2, 'intersection avec y = x', ['ordonnée', 'maximum', 'axe des abscisses']),
    'Question de cours : rôle de la droite y = x, lecture de u₁, où se lit la limite conjecturée',
    cours=True))

# =============================================================================================
# H. Représenter et conjecturer · Méthodes
# =============================================================================================

# H1 — construire l'escalier : étapes, TCOMP-211
ajouter('H1-methode-construire-l-escalier-etapes', modele(
    'Méthode : construire l\'escalier d\'une suite récurrente (étapes)', N_ESC, 'TCOMP-211', 1,
    [ranger(r'La suite $(u_n)$ est définie par $u_0$ et $u_{n+1}=f(u_n)$. On a tracé $\mathcal{C}_f$'
            r' et la droite d\'équation $y=x$. Remets dans l\'ordre les étapes pour placer $u_1$'
            r' puis $u_2$ sur l\'axe des abscisses.',
            [r'Placer $u_0$ sur l\'axe des abscisses.',
             r'Monter verticalement jusqu\'à $\mathcal{C}_f$ : l\'ordonnée du point atteint est'
             r' $u_1$.',
             r'Aller horizontalement jusqu\'à la droite $y=x$.',
             r'Redescendre verticalement sur l\'axe des abscisses : on y lit $u_1$.',
             r'Recommencer à partir de $u_1$ pour obtenir $u_2$.'],
            ['La courbe donne le terme suivant en ordonnée ; la droite $y=x$ le ramène en'
             ' abscisse.'],
            r'On lit chaque nouveau terme d\'abord sur $\mathcal{C}_f$.')],
    specs_ranger(0, ORDRES['H1-0']),
    'Remettre dans l\'ordre la construction de u₁ et u₂ sur l\'escalier', delay=60))

# H2 — conjecturer le comportement, TCOMP-212
H_H2 = r'Sans forme explicite de $u_n$, il reste les termes eux-mêmes, et le dessin.'
ajouter('H2-methode-conjecturer-le-comportement-d-une-suite-recurrente', modele(
    'Méthode : conjecturer le comportement d\'une suite uₙ₊₁ = f(uₙ)', N_REC, 'TCOMP-212', 1,
    [choix(r'La suite $(u_n)$ est définie par $u_0=1$ et $u_{n+1}=\sqrt{u_n+6}$. On n\'a pas'
           r' d\'expression de $u_n$ en fonction de $n$. Sans faire de calcul : comment conjecturer'
           ' sa limite ?',
           'calculer de nombreux termes (tableur, calculatrice, Python) ou tracer l\'escalier',
           [r'remplacer $n$ par un grand nombre dans $\sqrt{x+6}$',
            r'résoudre $\sqrt{x+6}=0$', r'calculer seulement $u_1$'],
           ['On observe les termes, au tableur ou sur l\'escalier : ils se rapprochent de $3$.'],
           H_H2),
     choix(r'On a tracé l\'escalier d\'une suite $u_{n+1}=f(u_n)$. Que peut-on y lire ?',
           'le sens de variation de la suite et sa limite éventuelle',
           [r'la valeur exacte de chaque terme', r'l\'expression de $u_n$ en fonction de $n$',
            r'la dérivée de $f$'],
           ['Les marches montent ou descendent (sens de variation) et se resserrent, ou non, vers'
            ' un point (limite). Les valeurs lues restent approchées.'], H_H2)],
    specs_choix(0, 'termes ou escalier', ['n grand dans f', 'f(x) = 0', 'u₁ seul'])
    + specs_choix(1, 'variation et limite', ['valeur exacte', 'forme explicite', 'dérivée']),
    'Conjecturer le comportement d\'une suite récurrente : calculer des termes ou tracer l\'escalier,'
    ' et ce qu\'on y lit', delay=60))


def sans_echappement(x):
    """Les chaînes brutes r'…\\'…' gardent la barre oblique devant l'apostrophe : on la retire."""
    if isinstance(x, str):
        return x.replace("\\'", "'")
    if isinstance(x, list):
        return [sans_echappement(v) for v in x]
    if isinstance(x, dict):
        return {k: sans_echappement(v) for k, v in x.items()}
    return x


def ecrire(nom, m):
    m = sans_echappement(m)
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
