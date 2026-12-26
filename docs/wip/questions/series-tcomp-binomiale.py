"""Écrit les 12 modèles neufs du chantier series-tcomp-binomiale (Terminale maths complémentaires,
« Prévoir le nombre de succès sur plusieurs essais : la loi binomiale ») dans
scripts/questions/tcomp-series-binomiale/.

Phase 0 validée par David le 2026-12-13 : docs/archive/wip/series-tcomp-binomiale-progress.md, section « Lot des
modèles : phase 0 », groupes A à G.

Formes : Cours = cartes (`courseCard`) et choix ; Méthodes = choix simple de la démarche, sans calcul, ou
étapes à ranger ; Applications et Problèmes = cases, trois erreurs prévues par case. Un coup de pouce par
variation.

Usage : python3 docs/wip/questions/series-tcomp-binomiale.py scripts/questions/tcomp-series-binomiale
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





N_BER = 'Probabilités > Loi binomiale > schéma de Bernoulli'
N_UNI = 'Probabilités > Autres lois > loi uniforme discrète'
N_COEF = 'Dénombrement > Combinaisons > coefficients binomiaux'
N_BIN = 'Probabilités > Loi binomiale'
N_EXPR = 'Probabilités > Loi binomiale > expression de la loi'
N_ESP = 'Probabilités > Variables aléatoires > espérance'
N_IF = 'Probabilités > Loi binomiale > intervalle de fluctuation'
N_PC = 'Probabilités > Probabilités conditionnelles'

MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


P0 = r'\textcolor{{{color:primary.0}}}{'

# Places dans l'ordre AFFICHÉ, relevées par scripts/questions/ranger-attendus.ts.
ORDRES = {'D2-0': ['3', '0', '1', '2'], 'D2-1': ['3', '0', '1', '2'],
          'F1-0': ['3', '0', '1', '2'], 'F1-1': ['3', '0', '1', '2']}

# =============================================================================================
# A. Loi de Bernoulli
# =============================================================================================

VERSO_A1 = [
    r'Une **épreuve de Bernoulli** a deux issues : le succès $S$, de probabilité $p$, et l\'échec'
    r' $\overline{S}$, de probabilité $1-p$.',
    r'La variable $X$ qui vaut $1$ en cas de succès et $0$ en cas d\'échec suit la **loi de'
    r' Bernoulli de paramètre $p$** : $P(X=1)=p$ et $P(X=0)=1-p$.',
    r'Espérance : $E(X)=p$. Écart type : $\sigma(X)=\sqrt{p(1-p)}$.',
    r'Exemple : on lance un dé équilibré, succès « obtenir $6$ » : $p=\dfrac{1}{6}$,'
    r' $E(X)=\dfrac{1}{6}$, $\sigma(X)=\sqrt{\dfrac{1}{6}\times\dfrac{5}{6}}=\dfrac{\sqrt{5}}{6}$.']
ajouter('A1-cours-carte-loi-de-bernoulli', modele(
    'Cours : la loi de Bernoulli (complémentaires)', N_BER, 'TCOMP-286', 1,
    [carte_v('Qu\'est-ce qu\'une épreuve de Bernoulli ? Que vaut la loi de Bernoulli de paramètre'
             ' p, son espérance, son écart type ?', VERSO_A1,
             'Deux issues seulement : succès ou échec.'),
     carte_v(r'On lance un dé équilibré ; $X$ vaut $1$ si on obtient $6$, $0$ sinon. Quelle est la'
             r' loi de $X$ ? Son espérance ? Son écart type ?', VERSO_A1,
             r'Le paramètre est la probabilité du succès.')],
    [], 'Carte de cours : épreuve de Bernoulli, loi de Bernoulli de paramètre p, E(X) = p,'
    ' σ(X) = √(p(1 − p)), exemple du dé', cours=True, carte=True))

H_A2 = r'Pour une loi de Bernoulli de paramètre $p$ : $\sigma(X)=\sqrt{p(1-p)}$.'
E_VAR = r'C\'est la variance $p \left( 1 - p \right)$ : l\'écart type est sa racine carrée.'
E_ESP = r'C\'est l\'espérance $E \left( X \right) = p$ : l\'écart type est $\sqrt{p(1-p)}$.'
E_1MP = r'C\'est $1 - p$, la probabilité de l\'échec : l\'écart type est $\sqrt{p(1-p)}$.'
ajouter('A2-application-ecart-type-bernoulli', modele(
    'Écart type d\'une loi de Bernoulli', N_BER, 'TCOMP-359', 2,
    [variation(r'La variable aléatoire $X$ suit la loi de Bernoulli de paramètre $p={{p}}$.'
               '\n\nCalcule son écart type.\n\n$\\sigma(X)=?$',
               [case('{{s}}', [erreur('{{v}}', E_VAR, 'Variance'),
                               erreur('{{p}}', E_ESP, 'Espérance'),
                               erreur('{{q}}', E_1MP, '1 − p')])],
               [r'$\sigma(X)=\sqrt{p(1-p)}=\sqrt{ {{p}}\times{{q}} }=\sqrt{ {{v}} }='
                + P0 + r'{{s}} }$.'], H_A2,
               [var('j', '1..4'), var('p', '{{if:j==1|0.1|{{if:j==2|0.2|{{if:j==3|0.8|0.9}}}}}}'),
                var('q', '{{if:j==1|0.9|{{if:j==2|0.8|{{if:j==3|0.2|0.1}}}}}}'),
                var('v', '{{if:j==1|0.09|{{if:j==2|0.16|{{if:j==3|0.16|0.09}}}}}}'),
                var('s', '{{if:j==1|0.3|{{if:j==2|0.4|{{if:j==3|0.4|0.3}}}}}}')]),
     variation(r'La variable aléatoire $X$ suit la loi de Bernoulli de paramètre'
               r' $p=\dfrac{1}{ {{q}} }$.' '\n\nDonne la valeur exacte de son écart type.'
               '\n\n$\\sigma(X)=?$',
               [case(r'\frac{\sqrt{ {{eval:q-1}} }}{ {{q}} }',
                     [erreur(r'\frac{ {{eval:q-1}} }{ {{eval:q*q}} }', E_VAR, 'Variance'),
                      erreur(r'\frac{1}{ {{q}} }', E_ESP, 'Espérance'),
                      erreur(r'\frac{ {{eval:q-1}} }{ {{q}} }', E_1MP, '1 − p')])],
               [r'$\sigma(X)=\sqrt{\dfrac{1}{ {{q}} }\times\dfrac{ {{eval:q-1}} }{ {{q}} }}='
                r'\sqrt{\dfrac{ {{eval:q-1}} }{ {{eval:q*q}} }}=' + P0
                + r'\dfrac{\sqrt{ {{eval:q-1}} }}{ {{q}} } }$.'], H_A2,
               [var('q', '3|4|6|7|8')]),
     variation(r'On lance un dé équilibré à six faces. $X$ vaut $1$ si on obtient un nombre'
               r' inférieur ou égal à ${{m}}$, et $0$ sinon.' '\n\nDonne la valeur exacte de'
               r' l\'écart type de $X$.' '\n\n$\\sigma(X)=?$',
               [case('{{s}}', [erreur('{{v}}', E_VAR, 'Variance'),
                               erreur('{{p}}', E_ESP, 'Espérance'),
                               erreur('{{w}}', E_1MP, '1 − p')])],
               [r'$X$ suit la loi de Bernoulli de paramètre $p=\dfrac{ {{m}} }{6}$ (${{m}}$ faces'
                r' favorables sur $6$).',
                r'$\sigma(X)=\sqrt{p(1-p)}=\sqrt{\dfrac{ {{m}} }{6}\times\dfrac{ {{eval:6-m}} }{6}}='
                + P0 + r'{{s}} }$.'],
               r'Commence par le paramètre $p$ : combien de faces donnent le succès ?',
               [var('m', '1..3'), var('p', r'{{if:m==1|\frac{1}{6}|{{if:m==2|\frac{1}{3}|\frac{1}{2}}}}}'),
                var('w', r'{{if:m==1|\frac{5}{6}|{{if:m==2|\frac{2}{3}|\frac{1}{2}}}}}'),
                var('v', r'{{if:m==1|\frac{5}{36}|{{if:m==2|\frac{2}{9}|\frac{1}{4}}}}}'),
                var('s', r'{{if:m==1|\frac{\sqrt{5}}{6}|{{if:m==2|\frac{\sqrt{2}}{3}|\frac{1}{2}}}}}')])],
    [spec('p = 0,2 → 0,4', 0, ['0{,}4'], 'correct', {'j': 2}),
     spec('Variance 0,16', 0, ['0{,}16'], 'incorrect', {'j': 2}, message=E_VAR),
     spec('Espérance 0,2', 0, ['0{,}2'], 'incorrect', {'j': 2}, message=E_ESP),
     spec('1 − p = 0,8', 0, ['0{,}8'], 'incorrect', {'j': 2}, message=E_1MP),
     spec('p = 1/4 → √3/4', 1, ['\\frac{\\sqrt{3}}{4}'], 'correct', {'q': 4}),
     spec('Variance 3/16', 1, ['\\frac{3}{16}'], 'incorrect', {'q': 4}, message=E_VAR),
     spec('Espérance 1/4', 1, ['\\frac{1}{4}'], 'incorrect', {'q': 4}, message=E_ESP),
     spec('1 − p = 3/4', 1, ['\\frac{3}{4}'], 'incorrect', {'q': 4}, message=E_1MP),
     spec('m = 1 → √5/6', 2, ['\\frac{\\sqrt{5}}{6}'], 'correct', {'m': 1}),
     spec('Variance 5/36', 2, ['\\frac{5}{36}'], 'incorrect', {'m': 1}, message=E_VAR),
     spec('Espérance 1/6', 2, ['\\frac{1}{6}'], 'incorrect', {'m': 1}, message=E_ESP),
     spec('m = 3 → 1/2', 2, ['\\frac{1}{2}'], 'correct', {'m': 3})],
    'Écart type σ(X) = √(p(1 − p)) d\'une loi de Bernoulli : p décimal, p = 1/q en valeur exacte,'
    ' dé en contexte (erreurs : variance, espérance, 1 − p)', delay=60,
    shared={'blankDefaults': {'acceptDecimal': True}}))

# =============================================================================================
# B. Loi uniforme
# =============================================================================================

VERSO_B1 = [
    r'$X$ suit la **loi uniforme sur $\{1, 2, \ldots, n\}$** quand elle prend les valeurs $1$,'
    r' $2$, …, $n$, toutes avec la même probabilité : $P(X=k)=\dfrac{1}{n}$.',
    r'Espérance : $E(X)=\dfrac{n+1}{2}$, le milieu de $1$ et $n$.',
    r'Exemple : le numéro obtenu avec un dé équilibré à $6$ faces : $P(X=k)=\dfrac{1}{6}$ et'
    r' $E(X)=\dfrac{7}{2}=3{,}5$.']
ajouter('B1-cours-carte-loi-uniforme', modele(
    'Cours : la loi uniforme sur {1, …, n}', N_UNI, 'TCOMP-285', 1,
    [carte_v(r'Qu\'est-ce que la loi uniforme sur $\{1, 2, \ldots, n\}$ ? Que vaut son espérance ?',
             VERSO_B1, 'Toutes les valeurs ont la même chance.'),
     carte_v(r'On lance un dé équilibré à $6$ faces et on note $X$ le numéro obtenu. Quelle est la'
             r' loi de $X$ ? Son espérance ?', VERSO_B1, r'Six valeurs, la même probabilité pour'
             r' chacune.')],
    [], 'Carte de cours : loi uniforme sur {1, …, n}, P(X = k) = 1/n, E(X) = (n + 1)/2, exemple du'
    ' dé', cours=True, carte=True))

U_OUI = r'Oui : $X$ suit la loi uniforme sur $\{1, 2, \ldots, n\}$.'
U_NON = 'Non : les valeurs n\'ont pas toutes la même probabilité.'
U_NON_VAL = r'Non : $X$ ne prend pas les valeurs $1$, $2$, …, $n$.'
U_BER = 'Non : c\'est une loi de Bernoulli.'
H_B2 = 'Deux conditions : les valeurs sont 1, 2, …, n, et elles ont toutes la même probabilité.'
Q_B2 = 'La variable $X$ suit-elle une loi uniforme sur un ensemble $\\{1, 2, \\ldots, n\\}$ ?'
ajouter('B2-cours-loi-uniforme-ou-non', modele(
    'Loi uniforme ou non ?', N_UNI, 'TCOMP-285', 1,
    [choix(r'On lance un dé équilibré à ${{n}}$ faces numérotées de $1$ à ${{n}}$, et $X$ est le'
           r' numéro obtenu.' '\n\n' + Q_B2, U_OUI, [U_NON, U_NON_VAL, U_BER],
           [r'Les ${{n}}$ faces sont équiprobables : $P(X=k)=\dfrac{1}{ {{n}} }$ pour $k$ de $1$ à'
            r' ${{n}}$. C\'est la loi uniforme sur $\{1, \ldots, {{n}}\}$.'], H_B2,
           [var('n', '4|6|8|10|12|20')]),
     choix(r'On lance deux dés équilibrés à six faces, et $X$ est la somme des deux numéros.'
           '\n\n' + Q_B2, U_NON, [U_OUI, U_NON_VAL, U_BER],
           [r'$X$ prend les valeurs $2$ à $12$, mais pas avec la même probabilité : $P(X=7)='
            r'\dfrac{6}{36}$ alors que $P(X=2)=\dfrac{1}{36}$.'], H_B2),
     choix(r'On lance un dé à six faces **truqué**, qui donne $6$ une fois sur deux, et $X$ est le'
           r' numéro obtenu.' '\n\n' + Q_B2, U_NON, [U_OUI, U_NON_VAL, U_BER],
           [r'$P(X=6)=\dfrac{1}{2}$ et les cinq autres faces se partagent l\'autre moitié : les'
            r' probabilités ne sont pas égales.'], H_B2),
     choix(r'Un sac contient ${{n}}$ jetons numérotés de $1$ à ${{n}}$. On en tire un au hasard, et'
           r' $X$ est son numéro.' '\n\n' + Q_B2, U_OUI, [U_NON, U_NON_VAL, U_BER],
           [r'Chaque jeton a la même chance d\'être tiré : $P(X=k)=\dfrac{1}{ {{n}} }$ pour $k$'
            r' de $1$ à ${{n}}$.'], H_B2, [var('n', '10..30')])],
    specs_choix(0, 'dé équilibré : oui', ['non', 'valeurs', 'Bernoulli'], {'n': 6})
    + specs_choix(1, 'somme : non', ['oui', 'valeurs', 'Bernoulli'])
    + specs_choix(2, 'truqué : non', ['oui', 'valeurs', 'Bernoulli'])
    + specs_choix(3, 'jetons : oui', ['non', 'valeurs', 'Bernoulli'], {'n': 20}),
    'Reconnaître une loi uniforme sur {1, …, n} : dé équilibré, jetons numérotés (oui) ; somme de'
    ' deux dés, dé truqué (non)', cours=True, delay=45))

# =============================================================================================
# C. Coefficients binomiaux
# =============================================================================================

VERSO_C1 = [
    r'$\dbinom{n}{k}$ (« $k$ parmi $n$ ») est le **nombre de chemins de l\'arbre d\'un schéma de'
    r' Bernoulli de taille $n$ qui comportent exactement $k$ succès**.',
    r'$\dbinom{n}{0}=\dbinom{n}{n}=1$ (un seul chemin sans succès, un seul tout en succès) et'
    r' $\dbinom{n}{1}=n$ (le succès peut tomber à chacune des $n$ épreuves).',
    r'Symétrie : $\dbinom{n}{k}=\dbinom{n}{n-k}$ (choisir les succès, c\'est choisir les échecs).',
    r'Triangle de Pascal : la ligne $n$ donne $\dbinom{n}{0}$, …, $\dbinom{n}{n}$ ; chaque nombre'
    r' est la somme des deux nombres au-dessus de lui : $\dbinom{n}{k}+\dbinom{n}{k+1}='
    r'\dbinom{n+1}{k+1}$.']
ajouter('C1-cours-carte-coefficients-binomiaux', modele(
    'Cours : les coefficients binomiaux et le triangle de Pascal (complémentaires)', N_COEF,
    'TCOMP-288', 1,
    [carte_v(r'Que compte le coefficient binomial $\dbinom{n}{k}$ ? Que valent $\dbinom{n}{0}$,'
             r' $\dbinom{n}{1}$, $\dbinom{n}{n}$ ?', VERSO_C1,
             'Pense à l\'arbre d\'un schéma de Bernoulli.'),
     carte_v('Comment construit-on le triangle de Pascal ? Quelle symétrie y voit-on ?',
             VERSO_C1, 'Chaque ligne se déduit de la précédente.')],
    [], 'Carte de cours : (n k) = nombre de chemins à k succès, valeurs particulières, symétrie,'
    ' triangle de Pascal', cours=True, carte=True))

# =============================================================================================
# D. Loi binomiale
# =============================================================================================

VERSO_D1 = [
    r'On répète $n$ fois, de façon identique et indépendante, une épreuve de Bernoulli de'
    r' succès $p$ (un schéma de Bernoulli). Le **nombre de succès** $X$ suit la **loi binomiale'
    r' $\mathcal{B}(n\,;p)$** : il prend les valeurs $0$, $1$, …, $n$.',
    r'Pour $k$ de $0$ à $n$ : $P(X=k)=\dbinom{n}{k}p^k(1-p)^{n-k}$ ($\dbinom{n}{k}$ chemins, chacun'
    r' de probabilité $p^k(1-p)^{n-k}$).',
    r'Espérance : $E(X)=np$. Écart type : $\sigma(X)=\sqrt{np(1-p)}$.']
ajouter('D1-cours-carte-loi-binomiale', modele(
    'Cours : la loi binomiale B(n ; p) (complémentaires)', N_BIN, 'TCOMP-289', 1,
    [carte_v(r'Que compte une variable aléatoire de loi binomiale $\mathcal{B}(n\,;p)$ ? Que vaut'
             r' $P(X=k)$ ? Son espérance, son écart type ?', VERSO_D1,
             'Elle compte des succès.'),
     carte_v(r'Pourquoi $P(X=k)=\dbinom{n}{k}p^k(1-p)^{n-k}$ quand $X$ suit la loi'
             r' $\mathcal{B}(n\,;p)$ ?', VERSO_D1,
             r'Compte les chemins à $k$ succès, puis la probabilité d\'un de ces chemins.')],
    [], 'Carte de cours : X ~ B(n ; p) compte les succès, P(X = k) = (n k) p^k (1 − p)^(n − k),'
    ' E(X) = np, σ(X) = √(np(1 − p))', cours=True, carte=True))

H_D2 = 'On décrit d\'abord une seule épreuve, puis sa répétition, puis ce que compte X.'
ajouter('D2-methode-justifier-loi-binomiale', modele(
    'Méthode : justifier qu\'une variable suit une loi binomiale (étapes)', N_BIN, 'TCOMP-367', 2,
    [ranger(r'Une urne contient $3$ boules rouges et $7$ boules noires. On tire une boule, on note'
            r' sa couleur et on la remet ; on fait ainsi $5$ tirages. $X$ est le nombre de boules'
            r' rouges. Pour justifier la loi de $X$, remets les étapes dans l\'ordre.',
            [r'Un tirage est une épreuve à deux issues : succès « rouge », échec « noire ».',
             r'La probabilité du succès est $p=\dfrac{3}{10}=0{,}3$.',
             r'Les $5$ tirages sont identiques et indépendants (avec remise) : c\'est un schéma de'
             r' Bernoulli de taille $5$.',
             r'$X$ compte les succès, donc $X$ suit la loi binomiale $\mathcal{B}(5\,;0{,}3)$.'],
            [r'Une épreuve à deux issues, de succès $0{,}3$, répétée $5$ fois de façon identique et'
             r' indépendante : $X\sim\mathcal{B}(5\,;0{,}3)$.'], H_D2),
     ranger(r'Une usine produit $4\,\%$ de pièces défectueuses. On prélève $50$ pièces ; le stock'
            r' est assez grand pour assimiler ce prélèvement à des tirages avec remise. $X$ est le'
            r' nombre de pièces défectueuses. Pour justifier la loi de $X$, remets les étapes dans'
            r' l\'ordre.',
            [r'Prélever une pièce est une épreuve à deux issues : succès « défectueuse », échec'
             r' « conforme ».',
             r'La probabilité du succès est $p=0{,}04$.',
             r'Les $50$ prélèvements sont assimilés à des tirages avec remise : identiques et'
             r' indépendants, c\'est un schéma de Bernoulli de taille $50$.',
             r'$X$ compte les succès, donc $X$ suit la loi binomiale $\mathcal{B}(50\,;0{,}04)$.'],
            [r'$X\sim\mathcal{B}(50\,;0{,}04)$ : le « succès » est ici la pièce défectueuse, celle'
             r' que $X$ compte.'], H_D2)],
    specs_ranger(0, ORDRES['D2-0']) + specs_ranger(1, ORDRES['D2-1']),
    'Ranger les étapes : épreuve à deux issues, probabilité du succès, répétition identique et'
    ' indépendante (schéma de Bernoulli), X compte les succès donc X ~ B(n ; p)', delay=60))

O_FORM = r'la formule $\dbinom{n}{k}p^k(1-p)^{n-k}$, calculée à la main'
O_CALC = r'la calculatrice : probabilité $P(X=k)$ de la loi binomiale'
O_CUM = r'la calculatrice : probabilité cumulée $P(X\leqslant k)$'
O_COMP = r'l\'événement contraire : $1-P(X\leqslant k-1)$'
O_ZERO = r'l\'événement contraire : $1-P(X=0)=1-(1-p)^n$'
H_D3 = 'Regarde la taille de n et la forme de l\'événement : « = », « ⩽ », « ⩾ », « au moins un ».'
Q_D3 = 'Sans faire le calcul, quelle démarche est la plus adaptée pour calculer '
ajouter('D3-methode-quel-calcul-loi-binomiale', modele(
    'Méthode : quel calcul pour cette probabilité binomiale ?', N_EXPR, 'TCOMP-297', 2,
    [choix(r'$X$ suit la loi $\mathcal{B}(4\,;0{,}3)$. ' + Q_D3 + r'$P(X=2)$ ?', O_FORM,
           [O_CUM, O_COMP, O_ZERO],
           [r'$n=4$ est petit : $P(X=2)=\dbinom{4}{2}\times0{,}3^2\times0{,}7^2$ se calcule à la'
            r' main.'], H_D3),
     choix(r'$X$ suit la loi $\mathcal{B}(50\,;0{,}3)$. ' + Q_D3 + r'$P(X=17)$ ?', O_CALC,
           [O_CUM, O_COMP, O_ZERO],
           [r'$\dbinom{50}{17}$ est énorme : la calculatrice donne directement $P(X=17)$.'], H_D3),
     choix(r'$X$ suit la loi $\mathcal{B}(50\,;0{,}3)$. ' + Q_D3 + r'$P(X\leqslant 12)$ ?', O_CUM,
           [O_FORM, O_COMP, O_ZERO],
           [r'$P(X\leqslant 12)$ additionne treize probabilités : la calculatrice donne la'
            r' probabilité cumulée d\'un coup.'], H_D3),
     choix(r'$X$ suit la loi $\mathcal{B}(50\,;0{,}3)$. ' + Q_D3 + r'$P(X\geqslant 20)$ ?', O_COMP,
           [O_CUM, O_FORM, O_ZERO],
           [r'$P(X\geqslant 20)=1-P(X\leqslant 19)$ : attention, c\'est $19$ et non $20$ qu\'il'
            r' faut retirer.'], H_D3),
     choix(r'$X$ suit la loi $\mathcal{B}(10\,;0{,}1)$. ' + Q_D3 + r'la probabilité d\'obtenir'
           r' **au moins un** succès ?', O_ZERO, [O_FORM, O_CALC, O_CUM],
           [r'« Au moins un » a pour contraire « aucun » : $P(X\geqslant1)=1-P(X=0)=1-0{,}9^{10}$.'],
           H_D3)],
    specs_choix(0, 'formule', ['cumulée', 'contraire k − 1', 'contraire 0'])
    + specs_choix(1, 'calculatrice', ['cumulée', 'contraire k − 1', 'contraire 0'])
    + specs_choix(2, 'cumulée', ['formule', 'contraire k − 1', 'contraire 0'])
    + specs_choix(3, 'contraire k − 1', ['cumulée', 'formule', 'contraire 0'])
    + specs_choix(4, 'contraire 0', ['formule', 'calculatrice', 'cumulée']),
    'Choisir le calcul sans le faire : formule (n petit), calculatrice (P(X = k), P(X ⩽ k)),'
    ' 1 − P(X ⩽ k − 1), 1 − P(X = 0)', delay=45))

# =============================================================================================
# E. Espérance · Problèmes
# =============================================================================================

H_E1 = r'Identifie la loi binomiale $\mathcal{B}(n\,;p)$, puis utilise $E(X)=np$.'
E_E_VAR = r'C\'est la variance $n p \left( 1 - p \right)$ : l\'espérance vaut $n p$.'
ajouter('E1-probleme-decider-avec-esperance', modele(
    'Problème : décider avec l\'espérance d\'une loi binomiale', N_ESP, 'TCOMP-300', 2,
    [variation(r'Une usine produit des pièces, dont ${{t}}\,\%$ sont défectueuses. Un client reçoit un'
               r' lot de ${{n}}$ pièces (assimilé à ${{n}}$ tirages avec remise) et renvoie chaque'
               r' pièce défectueuse ; chaque retour coûte ${{c}}$ € à l\'usine. On note $X$ le nombre'
               r' de pièces défectueuses du lot.'
               '\n\nNombre moyen de pièces défectueuses par lot : $?$\n\nCoût moyen des retours'
               ' par lot, en euros : $?$',
               [case('{{eval:n*t/100}}', [erreur('{{eval:n*t*(100-t)/10000}}', E_E_VAR, 'Variance'),
                                         erreur('{{eval:n*(100-t)/100}}', r'C\'est le nombre moyen'
                                                r' de pièces **conformes** : $X$ compte les'
                                                r' défectueuses, $p={{eval:t/100;d}}$.', '1 − p'),
                                         erreur('{{eval:t/100}}', r'C\'est $p$, pour une seule'
                                                r' pièce : sur ${{n}}$ pièces, $E(X)=np$.', 'p seul')]),
                case('{{eval:c*n*t/100}}', [erreur('{{eval:n*t/100}}', r'C\'est le nombre moyen'
                                                    r' de retours : multiplie par le coût'
                                                    r' ${{c}}$ € d\'un retour.', 'Coût oublié'),
                                             erreur('{{c}}', r'C\'est le coût d\'un seul retour :'
                                                    r' il y en a ${{eval:n*t/100;d}}$ en moyenne.',
                                                    'Un seul retour'),
                                             erreur('{{eval:c*n}}', r'Toutes les pièces ne sont pas'
                                                    r' renvoyées : seulement les défectueuses.',
                                                    'Toutes les pièces')])],
               [r'$X$ suit la loi $\mathcal{B}\left({{n}}\,;{{eval:t/100;d}}\right)$, donc'
                r' $E(X)={{n}}\times{{eval:t/100;d}}=' + P0 + r'{{eval:n*t/100;d}} }$.',
                r'Le coût est $C={{c}}X$, donc $E(C)={{c}}\times E(X)=' + P0
                + r'{{eval:c*n*t/100;d}} }$ € par lot en moyenne.'], H_E1,
               [var('n', '50|100|200'), var('t', '2|4|5|10'), var('c', '3..12')]),
     variation(r'Un avion a ${{n}}$ places ; la compagnie vend ${{n}}$ billets. Chaque passager se'
               r' présente avec la probabilité ${{eval:t/100;d}}$, indépendamment des autres. On note'
               r' $X$ le nombre de passagers qui se présentent.'
               '\n\nNombre moyen de passagers présents : $?$\n\nNombre moyen de places vides : $?$',
               [case('{{eval:n*t/100}}', [erreur('{{eval:n*t*(100-t)/10000}}', E_E_VAR, 'Variance'),
                                         erreur('{{eval:n*(100-t)/100}}', r'C\'est le nombre moyen'
                                                r' d\'**absents** : un présent a la probabilité'
                                                r' ${{eval:t/100;d}}$.', '1 − p'),
                                         erreur('{{n}}', r'Tous ne se présentent pas : en moyenne,'
                                                r' $E(X)=np$.', 'n')]),
                case('{{eval:n*(100-t)/100}}', [erreur('{{eval:n*t/100}}', r'C\'est le nombre moyen'
                                                        r' de présents : les places vides sont'
                                                        r' ${{n}}-X$.', 'Présents'),
                                                 erreur('0', r'En moyenne, des passagers manquent :'
                                                        r' $E({{n}}-X)={{n}}-E(X)$.', 'Zéro'),
                                                 erreur('{{eval:n*t*(100-t)/10000}}', E_E_VAR,
                                                        'Variance')])],
               [r'$X$ suit la loi $\mathcal{B}\left({{n}}\,;{{eval:t/100;d}}\right)$ : $E(X)='
                r'{{n}}\times{{eval:t/100;d}}=' + P0 + r'{{eval:n*t/100;d}} }$.',
                r'Places vides : ${{n}}-X$, donc en moyenne ${{n}}-{{eval:n*t/100;d}}=' + P0
                + r'{{eval:n*(100-t)/100;d}} }$. D\'où l\'idée de vendre plus de billets que de'
                r' places (la surréservation).'], H_E1,
               [var('n', '100|150|200'), var('t', '88|90|92|95')]),
     variation(r'Un QCM a ${{n}}$ questions, chacune avec ${{q}}$ réponses dont une seule juste. Un élève'
               r' répond au hasard à chaque question. Une bonne réponse rapporte $1$ point, une'
               r' mauvaise en retire ${{eval:r/2;d}}$. On note $X$ le nombre de bonnes réponses ; la'
               r' note est $N=X-{{eval:r/2;d}}\left({{n}}-X\right)$.'
               '\n\nNombre moyen de bonnes réponses : $?$\n\nNote moyenne : $?$',
               [case('{{eval:n/q}}', [erreur('{{eval:n*(q-1)/q}}', r'C\'est le nombre moyen de'
                                             r' **mauvaises** réponses : $p=\dfrac{1}{ {{q}} }$.',
                                             '1 − p'),
                                      erreur('{{eval:n*(q-1)/q^2}}', E_E_VAR, 'Variance'),
                                      erreur('{{eval:1/q}}', r'C\'est $p$, pour une seule question :'
                                             r' sur ${{n}}$ questions, $E(X)=np$.', 'p seul')]),
                case('{{eval:n/q-r/2*(n-n/q)}}',
                     [erreur('{{eval:n/q}}', r'C\'est $E(X)$ : les mauvaises réponses retirent des'
                             r' points.', 'Pénalité oubliée'),
                      erreur('{{eval:n/q-r/2*n}}', r'On ne retire des points que sur les'
                             r' ${{n}}-X$ mauvaises réponses, pas sur toutes.', 'Toutes pénalisées'),
                      erreur('{{eval:n/q+r/2*(n-n/q)}}', r'Une mauvaise réponse **retire** des'
                             r' points.', 'Signe')])],
               [r'$X\sim\mathcal{B}\left({{n}}\,;\dfrac{1}{ {{q}} }\right)$ : $E(X)=\dfrac{ {{n}} }'
                r'{ {{q}} }=' + P0 + r'{{eval:n/q;d}} }$.',
                r'$E(N)=E(X)-{{eval:r/2;d}}\left({{n}}-E(X)\right)={{eval:n/q;d}}-{{eval:r/2;d}}'
                r'\times{{eval:n-n/q;d}}=' + P0 + r'{{eval:n/q-r/2*(n-n/q);d}} }$.',
                r'La note moyenne est négative : répondre au hasard fait perdre des points en'
                r' moyenne, c\'est le but du point retiré.'],
               H_E1, [var('n', '20|40'), var('q', '4|5'), var('r', '1|2')])],
    [spec('n = 100, 5 %, 8 €', 0, ['5', '40'], 'correct', {'n': 100, 't': 5, 'c': 8}),
     spec('Variance', 0, ['4{,}75', '40'], 'incorrect', {'n': 100, 't': 5, 'c': 8}, message=E_E_VAR),
     spec('Coût oublié', 0, ['5', '5'], 'incorrect', {'n': 100, 't': 5, 'c': 8}),
     spec('150 billets, 0,9', 1, ['135', '15'], 'correct', {'n': 150, 't': 90}),
     spec('Absents', 1, ['15', '15'], 'incorrect', {'n': 150, 't': 90}),
     spec('Zéro place vide', 1, ['135', '0'], 'incorrect', {'n': 150, 't': 90}),
     spec('20 questions, 4 réponses, −0,5', 2, ['5', '-2{,}5'], 'correct',
          {'n': 20, 'q': 4, 'r': 1}),
     spec('Pénalité oubliée', 2, ['5', '5'], 'incorrect', {'n': 20, 'q': 4, 'r': 1}),
     spec('Toutes pénalisées', 2, ['5', '-5'], 'incorrect', {'n': 20, 'q': 4, 'r': 1})],
    'Espérance d\'une loi binomiale en situation : défauts et coût moyen des retours, passagers'
    ' présents et places vides, QCM au hasard et note moyenne avec pénalité', delay=150,
    shared={'blankDefaults': {'acceptDecimal': True}}))

# =============================================================================================
# F. Intervalle de fluctuation
# =============================================================================================

H_F1 = 'Les probabilités cumulées P(X ⩽ k) augmentent avec k : on les parcourt dans l\'ordre.'
ajouter('F1-methode-intervalle-binomiale', modele(
    'Méthode : un intervalle pour X avec la table des probabilités cumulées (étapes)', N_IF,
    'TCOMP-299', 2,
    [ranger(r'Une compagnie vend $100$ billets ; le nombre $X$ de passagers présents suit la loi'
            r' $\mathcal{B}(100\,;0{,}9)$. Elle cherche le plus petit nombre $k$ de places tel que'
            r' $P(X\leqslant k)\geqslant0{,}95$. Remets les étapes dans l\'ordre.',
            [r'Identifier la loi de $X$ : $\mathcal{B}(100\,;0{,}9)$.',
             r'Afficher (ou lire) la table des $P(X\leqslant k)$, pour $k$ croissant.',
             r'S\'arrêter au premier $k$ tel que $P(X\leqslant k)\geqslant0{,}95$.',
             r'Conclure : avec $k$ places, $P(X\in[0\,;k])\geqslant0{,}95$, et $k$ est le plus'
             r' petit possible.'],
            [r'Le premier $k$ qui convient est le plus petit, car $P(X\leqslant k)$ augmente avec'
             r' $k$ : ici $k=95$.'], H_F1),
     ranger(r'On veut tester si une pièce est équilibrée en la lançant $100$ fois ; $X$ est le'
            r' nombre de « pile ». Remets les étapes du test dans l\'ordre.',
            [r'Supposer la pièce équilibrée : $X$ suit alors la loi $\mathcal{B}(100\,;0{,}5)$.',
             r'Avec la table des $P(X\leqslant k)$, chercher $a$ et $b$ tels que'
             r' $P(X<a)\leqslant0{,}025$ et $P(X>b)\leqslant0{,}025$ : $P(a\leqslant X\leqslant b)'
             r'\geqslant0{,}95$.',
             r'Lancer la pièce $100$ fois et compter le nombre $x$ de « pile ».',
             r'Si $x$ n\'est pas dans $[a\,;b]$, rejeter l\'hypothèse « la pièce est équilibrée » ;'
             r' sinon, ne pas la rejeter.'],
            [r'On fixe la règle de décision **avant** de regarder les résultats ; ici $[a\,;b]='
             r'[40\,;60]$.'], H_F1)],
    specs_ranger(0, ORDRES['F1-0']) + specs_ranger(1, ORDRES['F1-1']),
    'Ranger les étapes : loi de X, table des probabilités cumulées, premier k tel que P(X ⩽ k) ⩾'
    ' 1 − α (ou a et b), conclure ou décider', delay=60))

TAB_F2_0 = ('\n\n| $k$ | $P(X\\leqslant k)$ |\n|---|---|\n| $88$ | $0{,}2970$ |\n| $89$ | $0{,}4168$ |\n'
            '| $90$ | $0{,}5487$ |\n| $91$ | $0{,}6791$ |\n| $92$ | $0{,}7939$ |\n| $93$ | $0{,}8828$ |\n'
            '| $94$ | $0{,}9424$ |\n| $95$ | $0{,}9763$ |\n| $96$ | $0{,}9922$ |\n| $97$ | $0{,}9981$ |\n\n')
TAB_F2_1 = ('\n\n| $k$ | $P(X\\leqslant k)$ |\n|---|---|\n| $38$ | $0{,}0105$ |\n| $39$ | $0{,}0176$ |\n'
            '| $40$ | $0{,}0284$ |\n| $41$ | $0{,}0443$ |\n| $\\ldots$ | $\\ldots$ |\n| $58$ | $0{,}9557$ |\n'
            '| $59$ | $0{,}9716$ |\n| $60$ | $0{,}9824$ |\n| $61$ | $0{,}9895$ |\n\n')
TAB_F2_2 = ('\n\n| $k$ | $P(X\\leqslant k)$ |\n|---|---|\n| $18$ | $0{,}5632$ |\n| $19$ | $0{,}6692$ |\n'
            '| $20$ | $0{,}7622$ |\n| $21$ | $0{,}8382$ |\n| $22$ | $0{,}8959$ |\n| $23$ | $0{,}9368$ |\n'
            '| $24$ | $0{,}9638$ |\n| $25$ | $0{,}9804$ |\n\n')
H_F2 = 'Cherche dans la table la première valeur qui atteint le seuil.'
E_AVANT = r'À ce rang, $P(X\leqslant k)$ n\'atteint pas encore le seuil : il faut le rang suivant.'
E_APRES = r'Ce rang convient, mais ce n\'est pas le plus petit : regarde la ligne d\'avant.'
ajouter('F2-probleme-surreservation-test-piece', modele(
    'Problème : surréservation, stock, test d\'une pièce avec une table', N_IF, 'TCOMP-299', 2,
    [variation(r'Une compagnie vend $100$ billets pour un vol. Chaque passager se présente avec la'
               r' probabilité $0{,}9$, indépendamment des autres : le nombre $X$ de passagers'
               r' présents suit la loi $\mathcal{B}(100\,;0{,}9)$. Voici un extrait de la table de'
               r' ses probabilités cumulées.' + TAB_F2_0 + r'Combien de places l\'avion doit-il'
               r' avoir, au minimum, pour que tous les passagers présents aient une place avec une'
               r' probabilité d\'au moins ${{s}}$ ?' '\n\nNombre de places : $?$',
               [case('{{r}}', [erreur('{{eval:r-1}}', E_AVANT, 'Rang d\'avant'),
                               erreur('{{eval:r+1}}', E_APRES, 'Rang d\'après'),
                               erreur('90', r'$90$ est le nombre **moyen** de présents : avec $90$'
                                      r' places, $P(X\leqslant 90)\approx0{,}55$ seulement.',
                                      'Espérance')])],
               [r'On cherche le plus petit $k$ tel que $P(X\leqslant k)\geqslant{{s}}$.',
                r'$P(X\leqslant{{eval:r-1}})<{{s}}\leqslant P(X\leqslant{{r}})$, donc il faut $'
                + P0 + r'{{r}} }$ places.'], H_F2,
               [var('j', '1..3'), var('s', '{{if:j==1|0.9|{{if:j==2|0.95|0.99}}}}'),
                var('r', '{{if:j==1|94|{{if:j==2|95|96}}}}')]),
     variation(r'Pour tester une pièce, on la lance $100$ fois. Si elle est équilibrée, le nombre'
               r' $X$ de « pile » suit la loi $\mathcal{B}(100\,;0{,}5)$. Voici un extrait de la'
               r' table de ses probabilités cumulées.' + TAB_F2_1 + r'On cherche l\'intervalle'
               r' $[a\,;b]$ où $a$ est le plus petit entier tel que $P(X\leqslant a)>0{,}025$ et $b$'
               r' le plus petit entier tel que $P(X\leqslant b)\geqslant0{,}975$.'
               '\n\n$a=?$ et $b=?$',
               [case('40', [erreur('39', r'$P(X\leqslant39)\approx0{,}0176$ ne dépasse pas'
                                         r' $0{,}025$ : il faut le rang suivant.', 'a trop petit'),
                            erreur('41', r'$P(X\leqslant40)\approx0{,}0284$ dépasse déjà $0{,}025$ :'
                                         r' $a=40$ suffit.', 'a trop grand'),
                            erreur('38', r'$P(X\leqslant38)\approx0{,}0105$ ne dépasse pas'
                                         r' $0{,}025$.', 'Première ligne')]),
                case('60', [erreur('59', r'$P(X\leqslant59)\approx0{,}9716$ n\'atteint pas'
                                         r' $0{,}975$ : il faut le rang suivant.', 'b trop petit'),
                            erreur('61', r'$P(X\leqslant60)\approx0{,}9824$ atteint déjà $0{,}975$ :'
                                         r' $b=60$ suffit.', 'b trop grand'),
                            erreur('50', r'$50$ est l\'espérance : l\'intervalle cherché l\'entoure,'
                                         r' de $a$ à $b$.', 'Espérance')])],
               [r'$P(X\leqslant39)\approx0{,}0176\leqslant0{,}025<P(X\leqslant40)$, donc $a=' + P0
                + r'40}$.',
                r'$P(X\leqslant59)\approx0{,}9716<0{,}975\leqslant P(X\leqslant60)$, donc $b=' + P0
                + r'60}$.',
                r'$P(40\leqslant X\leqslant60)\geqslant0{,}95$ : si on obtient moins de $40$ ou plus'
                r' de $60$ « pile », on juge la pièce truquée (avec un risque d\'erreur d\'environ'
                r' $5\,\%$).'], H_F2),
     variation(r'Chaque jour, $60$ clients entrent dans une boutique ; chacun achète un certain'
               r' article avec la probabilité $0{,}3$, indépendamment des autres. Le nombre $X$'
               r' d\'articles demandés suit la loi $\mathcal{B}(60\,;0{,}3)$. Voici un extrait de la'
               r' table de ses probabilités cumulées.' + TAB_F2_2 + r'Quel stock minimal faut-il'
               r' prévoir pour satisfaire toute la demande du jour avec une probabilité d\'au moins'
               r' ${{s}}$ ?' '\n\nStock minimal : $?$',
               [case('{{r}}', [erreur('{{eval:r-1}}', E_AVANT, 'Rang d\'avant'),
                               erreur('{{eval:r+1}}', E_APRES, 'Rang d\'après'),
                               erreur('18', r'$18$ est la demande **moyenne** : avec $18$ articles,'
                                      r' $P(X\leqslant18)\approx0{,}56$ seulement.', 'Espérance')])],
               [r'On cherche le plus petit $k$ tel que $P(X\leqslant k)\geqslant{{s}}$.',
                r'$P(X\leqslant{{eval:r-1}})<{{s}}\leqslant P(X\leqslant{{r}})$ : il faut un stock de $'
                + P0 + r'{{r}} }$ articles.'], H_F2,
               [var('j', '1..2'), var('s', '{{if:j==1|0.9|0.95}}'),
                var('r', '{{if:j==1|23|24}}')])],
    [spec('0,95 → 95', 0, ['95'], 'correct', {'j': 2}),
     spec('Rang d\'avant', 0, ['94'], 'incorrect', {'j': 2}, message=E_AVANT),
     spec('Espérance', 0, ['90'], 'incorrect', {'j': 2}),
     spec('0,99 → 96', 0, ['96'], 'correct', {'j': 3}),
     spec('[40 ; 60]', 1, ['40', '60'], 'correct'),
     spec('a = 39', 1, ['39', '60'], 'incorrect'),
     spec('b = 59', 1, ['40', '59'], 'incorrect'),
     spec('0,9 → 23', 2, ['23'], 'correct', {'j': 1}),
     spec('Espérance 18', 2, ['18'], 'incorrect', {'j': 1})],
    'Plus petit k tel que P(X ⩽ k) ⩾ s avec une table (surréservation B(100 ; 0,9), stock'
    ' B(60 ; 0,3)) ; intervalle [a ; b] du test d\'une pièce B(100 ; 0,5)', delay=120))

# =============================================================================================
# G. Inverser le conditionnement · Cours
# =============================================================================================

VERSO_G1 = [
    r'**Formule de Bayes** : si $P(A)\neq0$ et $P(B)\neq0$, $P_B(A)=\dfrac{P_A(B)\times P(A)}{P(B)}$,'
    r' où $P(B)$ se calcule par la formule des probabilités totales :'
    r' $P(B)=P(A)P_A(B)+P(\overline{A})P_{\overline{A}}(B)$.',
    r'$P_B(A)$ et $P_A(B)$ ne sont pas égales en général : l\'arbre donne $P_A(B)$, la formule'
    r' de Bayes « retourne » le conditionnement.',
    r'Exemple : un test détecte $99\,\%$ des malades ($P_M(T)=0{,}99$), mais si la maladie est'
    r' rare, la probabilité d\'être malade quand le test est positif, $P_T(M)$, peut être faible.']
ajouter('G1-cours-carte-formule-de-bayes', modele(
    'Cours : la formule de Bayes, inverser le conditionnement', N_PC, 'TCOMP-302', 1,
    [carte_v(r'Comment calcule-t-on $P_B(A)$ quand on connaît $P(A)$, $P_A(B)$ et'
             r' $P_{\overline{A}}(B)$ ?', VERSO_G1,
             'Commence par P(B), puis divise.'),
     carte_v(r'Un test de dépistage est positif chez $99\,\%$ des malades. La probabilité d\'être'
             r' malade quand le test est positif vaut-elle $0{,}99$ ?', VERSO_G1,
             r'$P_M(T)$ et $P_T(M)$ ne sont pas la même probabilité.')],
    [], 'Carte de cours : formule de Bayes P_B(A) = P_A(B) P(A) / P(B), probabilités totales,'
    ' P_B(A) ≠ P_A(B), exemple du dépistage', cours=True, carte=True))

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
