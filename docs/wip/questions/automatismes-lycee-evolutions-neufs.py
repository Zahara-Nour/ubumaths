"""Écrit N1, N2 et N3 du chantier automatismes-lycee-evolutions dans
scripts/questions/automatismes-lycee-evolutions-neufs/ (brouillons, jamais publiés par ce script).

Fiches validées par le prof (docs/archive/wip/automatismes-lycee-evolutions/automatismes-lycee-evolutions-fiches.md, § Modèles neufs).
Les trois modèles : grades ["2"] (modèles de Seconde), niveau 1, ni theme, ni domain, ni subdomain,
ni id, ni `rangement` (ajouté plus tard, comme pour les proportions). Réglages fixés dès la création
(couvrir-un-niveau.md § 3 bis) : titre, description, grades, level, delay, status « draft ».

Règles suivies (couvrir-un-niveau.md § 5) : un coup de pouce par variation, qui ne donne jamais la
réponse ; chaque variation a ses `testSpecs` (juste sous plusieurs écritures, erreurs typiques refusées,
réponse partielle, réponse vide). Les trois modèles sont des cases choix : pas d'`expectedErrors`
(les mauvais choix SONT les erreurs prévues : chacun a sa spec `incorrect`).

Décisions, écarts à la fiche et pièges :
- N1 / N2 : cinq écritures, TROIS justes (indices d'origine 0, 1, 2, `plusieurs: oui`) et deux fausses
  tirées (variable `f`) dans une réserve de fausses ; les choix sont mélangés à l'affichage, la bonne
  réponse est toujours l'indice d'ORIGINE. Les paires qui réuniraient deux fausses de même valeur
  par construction sont écartées (N1 v1 / v2 : « P × 1,15 » avec « P × (1 + 15/100) »).
- Les fausses ne valent JAMAIS la bonne valeur : le script le vérifie, en fractions exactes, sur TOUS
  les tirages de chaque variation (fonction `verifier`) et s'arrête sinon. Collisions trouvées et
  écartées par condition : N1 v1 (baisse) « P × 0,5 » (taux seul) vaut le coefficient juste quand
  t = 50 : `t != 50` ; N2 v1 baisse de 50 % : « P × (0,5)² » (taux élevé au carré) vaut (0,5)² et la
  somme des taux donne P × 0 : `h == 1 or t != 50` ; N2 v2 : `a != b` (les signes inversés vaudraient
  le bon produit).
- Réserves de fausses (écart : la fiche en cite trois pour N1 v1 / v2, j'en ajoute une, « P − t » /
  « P + t », erreur vue en classe : t € au lieu de t %). N1 v3 / v4 : le piège « X + X × t/100 »
  (v3) ou « X − X × t/100 » (v4) a la même valeur que « X × 1,1 » (resp. « X × 0,8 ») : il n'apparaît
  jamais avec lui, et chaque paire contient « X × 0,9 » (v3) ou « X × 1,2 » (v4) (la réappliquée).
- N1 v1 / v2 : t de 2 à 70, P de 104 à 299 (fiche). N1 v3 / v4 : la fiche ne donne pas de plage : t
  parmi 5, 10, …, 60 (coefficients décimaux courts) et X de 104 à 299.
- N2 v1 : t parmi 10, 20, 25, 30, 40, 50 (fiche), hausses ET baisses (variable `h`). Écarts : la
  réserve de fausses ajoute « le coefficient du mauvais sens » (erreur prévue de la fiche), et les
  trois justes sont P × c², P × c × c, P × c² développé. Le « carré » s'écrit `1,2^2` comme dans la fiche.
- N2 v2 : a et b parmi 10, 20, 30, 40, 50, a != b (la fiche ne donne pas de plage). Justes : P × c1 × c2,
  P × c2 × c1 (ordre inversé) et P × (valeur du produit) ; fausses tirées parmi les signes inversés,
  les deux hausses, les taux seuls, la somme des taux (la fiche cite les trois premières).
- N3 : quatre propositions en ORDRE FIXE (`melanger: non`) : plus haut / égal / plus bas / on ne peut
  pas savoir. v1 : t de 10 à 90, toujours « plus bas ». v2 : la baisse de 20 % puis hausse de t %
  (20 à 30) ou la hausse de 25 % puis baisse de t % (15 à 25), réciproque rappelé ; « égal » tiré pour
  t = 25 (resp. 20). v3 : sans rappel, quatre couples (− 50 % / + 100 %, + 100 % / − 50 %, − 20 % /
  + 25 %, + 25 % / − 20 %), second taux = réciproque + d, d de − 5 à 5 (écart : la fiche dit « autour du
  réciproque » sans plage) ; « égal » tiré pour d = 0.
- Aucune variable `e` ni `i`. Décimaux à la française.

Usage : python3 docs/wip/questions/automatismes-lycee-evolutions-neufs.py [dossier]
"""
import json
import os
import sys
from fractions import Fraction as Fr
from itertools import product

DOSSIER = sys.argv[1] if len(sys.argv) > 1 else 'scripts/questions/automatismes-lycee-evolutions-neufs'


# =============================================================================================
# Outils
# =============================================================================================

def spec(desc, vi, variables_, status, answers):
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables_.items()},
            'expected': {'status': status}, 'answers': answers}


def modele(title, description, grades, delay, variations, specs):
    return {'title': title, 'description': description, 'grades': grades, 'level': 1,
            'delay': delay, 'status': 'draft', 'variations': variations, 'testSpecs': specs}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def variation(statement, variables, blanks, steps, hint, conditions=None):
    return {'statement': statement, 'variables': variables, 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def couleur(contenu):
    return '\\textcolor{{{color:primary.0}}}{' + contenu + '}'


def chaine(nom, table, defaut=None):
    """Chaîne de `{{if}}` : table = [(valeur, texte), …] ; la dernière sert de défaut si absent."""
    if defaut is None:
        defaut = table[-1][1]
        table = table[:-1]
    s = defaut
    for valeur, texte in reversed(table):
        s = '{{if:' + nom + '==' + str(valeur) + '|' + texte + '|' + s + '}}'
    return s


def bloc_choix(*items, plusieurs=False, melanger=True):
    lignes = ['```choix']
    if plusieurs:
        lignes.append('plusieurs: oui')
    if not melanger:
        lignes.append('melanger: non')
    lignes += ['- ' + i for i in items]
    lignes.append('```')
    return '\n'.join(lignes)


def ecrire(nom, m):
    os.makedirs(DOSSIER, exist_ok=True)
    chemin = os.path.join(DOSSIER, nom + '.json')
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
    print(f'{nom} : {len(m["variations"])} variations, {len(m["testSpecs"])} specs')


def paires(n, exclues=()):
    """Paires (i, j) de la réserve 0..n-1, numérotées à partir de 1, sauf les paires exclues."""
    return [(i, j) for i in range(n) for j in range(i + 1, n) if (i, j) not in exclues]


def deux_fausses(reserve, ps):
    """Items 3 et 4 : chaîne de `if` sur `f` (1..len(ps)) qui choisit la paire de fausses."""
    return (chaine('f', [(k + 1, reserve[i]) for k, (i, j) in enumerate(ps)]),
            chaine('f', [(k + 1, reserve[j]) for k, (i, j) in enumerate(ps)]))


def specs_choix(vi, v, nom, partielle=True):
    """Specs d'une case à 3 justes (0, 1, 2) et 2 fausses (3, 4)."""
    s = [spec(f'{nom} : les trois écritures justes', vi, v, 'correct', ['0;1;2']),
         spec(f'{nom} : les trois justes, cochées dans un autre ordre', vi, v, 'correct', ['2;0;1']),
         spec(f'{nom} : erreur, la première fausse cochée en plus', vi, v, 'incorrect', ['0;1;2;3']),
         spec(f'{nom} : erreur, la seconde fausse cochée en plus', vi, v, 'incorrect', ['0;1;2;4']),
         spec(f'{nom} : erreur, seulement les deux fausses', vi, v, 'incorrect', ['3;4']),
         spec(f'{nom} : erreur, tout coché', vi, v, 'incorrect', ['0;1;2;3;4']),
         spec(f'{nom} : réponse vide', vi, v, 'empty', [''])]
    if partielle:
        s.append(spec(f'{nom} : réponse partielle, deux justes sur trois', vi, v, 'unoptimal_form', ['0;1']))
    return s


def verifier(nom, justes, reserve, ps, tirages):
    """Sur chaque tirage : les justes ont une seule valeur, les fausses (toutes celles des paires
    retenues) n'ont jamais cette valeur, (deux fausses de même valeur sur un tirage rare, « P × 0,6 » et « P − 60 » pour P = 150,
    sont sans gravité : les deux sont fausses)."""
    for tir in tirages:
        j = {Fr(x) for x in justes(tir)}
        assert len(j) == 1, (nom, tir, j)
        r = [Fr(x) for x in reserve(tir)]
        for i, x in enumerate(r):
            assert x not in j, (nom, tir, 'fausse', i, x)


def fmt(x):
    """Décimal exact d'une fraction, sans zéros inutiles (comme `;d`)."""
    x = Fr(x)
    txt = format(float(x), '.10f').rstrip('0').rstrip('.')
    assert Fr(txt) == x, x
    return txt


def verifier_affiche(nom, disp, ps, tirages):
    """Sur chaque tirage ET chaque paire de fausses permise, les cinq écritures AFFICHÉES (nombres
    évalués) sont deux à deux distinctes, justes comprises. `tirages` rend (tirage, f) permis."""
    for tir, f in tirages:
        justes, reserve = disp(tir)
        i, j = ps[f - 1]
        cinq = justes + [reserve[i], reserve[j]]
        assert len(set(cinq)) == 5, (nom, tir, f, cinq)


# =============================================================================================
# N1 — Reconnaître les calculs d'une valeur finale ou initiale (4 variations)
# =============================================================================================

PRIX = '$ {{P}} $ €'


def n1_finale(hausse):
    """v1 (baisse) et v2 (hausse) : le prix après l'évolution."""
    if hausse:
        juste_c, autre_c = '{{eval:w/100;d}}', '{{eval:u/100;d}}'
        signe, mot, contr = '+', 'augmente', '-'
    else:
        juste_c, autre_c = '{{eval:u/100;d}}', '{{eval:w/100;d}}'
        signe, mot, contr = '-', 'baisse', '+'
    juste_n = '{{w}}' if hausse else '{{u}}'
    items_justes = ['$ {{P}}\\times' + juste_c + ' $',
                    '$ {{P}}\\times\\left(1' + signe + '\\dfrac{ {{t}} }{100}\\right) $',
                    '$ {{P}}\\times\\dfrac{ ' + juste_n + ' }{100} $']
    reserve = ['$ {{P}}\\times{{eval:t/100;d}} $',
               '$ {{P}}\\times' + autre_c + ' $',
               '$ {{P}}\\times\\left(1' + contr + '\\dfrac{ {{t}} }{100}\\right) $',
               '$ {{P}}' + signe.replace('+', '+').replace('-', '-') + '{{t}} $']
    ps = paires(4, exclues=[(1, 2)])
    f3, f4 = deux_fausses(reserve, ps)
    stmt = ('Un article coûte ' + PRIX + '. Son prix ' + mot + ' de $ {{t}}\\,\\% $.\n\n'
            'Quelles écritures donnent le nouveau prix ? Coche toutes les bonnes écritures '
            '(sans calculer le résultat).\n\n' +
            bloc_choix(*items_justes, f3, f4, plusieurs=True))
    variables = [var('P', '104..299'), var('t', '2..70'), var('u', 'eval:100-t'),
                 var('w', 'eval:100+t'), var('f', '1..' + str(len(ps)))]
    conditions = ['t != 50 or f != 1'] if hausse else ['t != 50']
    corrige = [
        ('Augmenter' if hausse else 'Baisser') + ' une quantité de $ {{t}}\\,\\% $, c\'est la multiplier '
        'par le coefficient $' + couleur('1' + signe + '\\dfrac{ {{t}} }{100}=' + juste_c) + '$.',
        'Sont donc justes : $ {{P}}\\times' + juste_c + ' $, $ {{P}}\\times\\left(1' + signe +
        '\\dfrac{ {{t}} }{100}\\right) $ et $ {{P}}\\times\\dfrac{ ' + juste_n + ' }{100} $ : trois '
        'écritures du même calcul.',
        'Les autres ne multiplient pas par ce coefficient : elles prennent le taux seul, le coefficient '
        'de l\'évolution contraire, ou ajoutent ou retirent $ {{t}} $ euros au lieu de $ {{t}}\\,\\% $.']
    hint = ('Baisser ou augmenter de $ {{t}}\\,\\% $, c\'est multiplier par un coefficient : écris-le '
            'd\'abord (en décimal), puis cherche les écritures qui multiplient le prix par lui.')
    return variation(stmt, variables, [{'expectedAnswer': '0;1;2'}], corrige, hint, conditions), (
        reserve, ps)


def n1_initiale(hausse):
    """v3 (avant une baisse) et v4 (avant une hausse) : le prix avant l'évolution."""
    if hausse:
        juste_c, ctr_c = '{{eval:w/100;d}}', '{{eval:u/100;d}}'
        signe, contr, mot = '+', '-', 'augmenté'
        juste_n = '{{w}}'
    else:
        juste_c, ctr_c = '{{eval:u/100;d}}', '{{eval:w/100;d}}'
        signe, contr, mot = '-', '+', 'baissé'
        juste_n = '{{u}}'
    items_justes = ['$ {{X}}\\div' + juste_c + ' $',
                    '$ {{X}}\\times\\dfrac{100}{ ' + juste_n + ' } $',
                    '$ {{X}}\\div\\left(1' + signe + '\\dfrac{ {{t}} }{100}\\right) $']
    # 0 : contraire appliquée ; 1 : piège (même valeur que 0) ; 2 : réappliquée
    reserve = ['$ {{X}}\\times' + ctr_c + ' $',
               '$ {{X}}' + contr + '{{X}}\\times\\dfrac{ {{t}} }{100} $',
               '$ {{X}}\\times' + juste_c + ' $']
    ps = [(0, 2), (1, 2)]
    f3, f4 = deux_fausses(reserve, ps)
    stmt = ('Après une ' + ('hausse' if hausse else 'baisse') + ' de $ {{t}}\\,\\% $, un article coûte '
            '$ {{X}} $ €.\n\nQuelles écritures donnent son prix avant ' +
            ('la hausse' if hausse else 'la baisse') + ' ? Coche toutes les bonnes écritures '
            '(sans calculer le résultat).\n\n' + bloc_choix(*items_justes, f3, f4, plusieurs=True))
    variables = [var('X', '104..299'), var('t', '5|10|15|20|25|30|35|40|45|50|55|60'),
                 var('u', 'eval:100-t'), var('w', 'eval:100+t'), var('f', '1..2')]
    corrige = [
        'Le prix de départ, multiplié par le coefficient $' + couleur('1' + signe + '\\dfrac{ {{t}} }{100}=' +
                                                                      juste_c) + '$, donne le prix après '
        'l\'évolution : pour revenir en arrière, on **divise** le prix final par ce coefficient.',
        'Sont donc justes : $ {{X}}\\div' + juste_c + ' $, $ {{X}}\\times\\dfrac{100}{ ' + juste_n +
        ' } $ et $ {{X}}\\div\\left(1' + signe + '\\dfrac{ {{t}} }{100}\\right) $.',
        'Les autres appliquent l\'évolution contraire (ou la même) au prix final, ou ' +
        ('retirent' if hausse else 'ajoutent') + ' $ {{t}}\\,\\% $ **du prix final** : ce n\'est pas '
        'un calcul de retour en arrière.']
    hint = ('Le prix de départ, multiplié par le coefficient de l\'évolution, a donné ' +
            'le prix final : demande-toi alors comment retrouver le prix de départ à partir du prix final.')
    return variation(stmt, variables, [{'expectedAnswer': '0;1;2'}], corrige, hint), (reserve, ps)


def n1():
    v1, _ = n1_finale(False)
    v2, _ = n1_finale(True)
    v3, _ = n1_initiale(False)
    v4, _ = n1_initiale(True)
    vs = [v1, v2, v3, v4]

    # Vérification exhaustive : fausses jamais égales à la bonne valeur
    for hausse, vi in ((False, 0), (True, 1)):
        def juste(tir, hausse=hausse):
            P, t = tir
            c = Fr(100 + t if hausse else 100 - t, 100)
            return [P * c, P * (1 + Fr(t, 100) if hausse else 1 - Fr(t, 100)), P * Fr(100 + t if hausse else 100 - t, 100)]

        def res(tir, hausse=hausse):
            P, t = tir
            u, w = Fr(100 - t, 100), Fr(100 + t, 100)
            return [P * Fr(t, 100), P * (u if hausse else w), P * (1 - Fr(t, 100) if hausse else 1 + Fr(t, 100)),
                    P + t if hausse else P - t]
        ts = [t for t in range(2, 71) if hausse or t != 50]
        verifier('N1 v%d' % (vi + 1), juste, res, paires(4, [(1, 2)]), product(range(104, 300), ts))
    for hausse, vi in ((False, 2), (True, 3)):
        def juste(tir, hausse=hausse):
            X, t = tir
            c = Fr(100 + t if hausse else 100 - t, 100)
            return [X / c, Fr(X * 100, 100 + t if hausse else 100 - t), X / (1 + Fr(t, 100) if hausse else 1 - Fr(t, 100))]

        def res(tir, hausse=hausse):
            X, t = tir
            u, w = Fr(100 - t, 100), Fr(100 + t, 100)
            ctr, jc = (u, w) if hausse else (w, u)
            return [X * ctr, X - X * Fr(t, 100) if hausse else X + X * Fr(t, 100), X * jc]
        verifier('N1 v%d' % (vi + 1), juste, res, [(0, 2), (1, 2)],
                 product(range(104, 300), range(5, 61, 5)))

    # Unicité des écritures affichées (justes comprises), toutes variations, toutes paires
    for hausse, vi in ((False, 0), (True, 1)):
        sg, ct = ('+', '-') if hausse else ('-', '+')

        def disp(tir, hausse=hausse, sg=sg, ct=ct):
            P, t = tir
            u, w = Fr(100 - t, 100), Fr(100 + t, 100)
            c, o = (w, u) if hausse else (u, w)
            n = 100 + t if hausse else 100 - t
            return ([f'P*{fmt(c)}', f'P*(1{sg}{t}/100)', f'P*{n}/100'],
                    [f'P*{fmt(Fr(t, 100))}', f'P*{fmt(o)}', f'P*(1{ct}{t}/100)', f'P{sg}{t}'])
        ps = paires(4, [(1, 2)])
        verifier_affiche('N1 v%d affiché' % (vi + 1), disp, ps,
                         [((P, t), f) for P in range(104, 300) for t in range(2, 71)
                          for f in range(1, len(ps) + 1)
                          if (t != 50 if not hausse else (t != 50 or f != 1))])
    for hausse, vi in ((False, 2), (True, 3)):
        sg, ct = ('+', '-') if hausse else ('-', '+')

        def disp(tir, hausse=hausse, sg=sg, ct=ct):
            X, t = tir
            u, w = Fr(100 - t, 100), Fr(100 + t, 100)
            c, o = (w, u) if hausse else (u, w)
            n = 100 + t if hausse else 100 - t
            return ([f'X/{fmt(c)}', f'X*100/{n}', f'X/(1{sg}{t}/100)'],
                    [f'X*{fmt(o)}', f'X{ct}X*{t}/100', f'X*{fmt(c)}'])
        verifier_affiche('N1 v%d affiché' % (vi + 1), disp, [(0, 2), (1, 2)],
                         [((X, t), f) for X in range(104, 300) for t in range(5, 61, 5) for f in (1, 2)])

    specs = []
    # v1 : 15 % de baisse sur 200 € ; deux paires de fausses
    for f, t, P in ((1, 15, 200), (4, 40, 120)):
        v = {'P': P, 't': t, 'u': 100 - t, 'w': 100 + t, 'f': f}
        specs += specs_choix(0, v, f'Baisse de {t} % sur {P} €')
    # v2 : hausse
    for f, t, P in ((2, 15, 200), (5, 6, 250)):
        v = {'P': P, 't': t, 'u': 100 - t, 'w': 100 + t, 'f': f}
        specs += specs_choix(1, v, f'Hausse de {t} % sur {P} €')
    # v3 / v4
    for f, t, X in ((1, 10, 180), (2, 25, 150)):
        v = {'X': X, 't': t, 'u': 100 - t, 'w': 100 + t, 'f': f}
        specs += specs_choix(2, v, f'Avant une baisse de {t} %, prix {X} €')
    for f, t, X in ((1, 20, 240), (2, 50, 105)):
        v = {'X': X, 't': t, 'u': 100 - t, 'w': 100 + t, 'f': f}
        specs += specs_choix(3, v, f'Avant une hausse de {t} %, prix {X} €')
    ecrire('n1-ecritures-evolution-pourcentage', modele(
        "Reconnaître les calculs d'une évolution en pourcentage",
        "Cocher toutes les écritures qui donnent la valeur finale (ou initiale) après une hausse ou une "
        "baisse en pourcentage, sans les effectuer : P × 0,85, P × (1 − 15/100), P × 85/100, X ÷ 0,9, "
        "X × 100/90, contre le taux seul, le coefficient du mauvais sens ou l'évolution contraire.",
        ['2'], 45, vs, specs))


# =============================================================================================
# N2 — Reconnaître le calcul de deux évolutions successives (2 variations)
# =============================================================================================

def n2_v1():
    c = '{{eval:cn/100;d}}'
    items_justes = ['$ {{P}}\\times' + c + '^2 $',
                    '$ {{P}}\\times' + c + '\\times' + c + ' $',
                    '$ {{P}}\\times{{eval:cn*cn/10000;d}} $']
    reserve = ['$ {{P}}\\times{{eval:(100+2*(2*h-1)*t)/100;d}} $',                      # taux additionnés
               '$ {{P}}\\times\\left(1' + chaine('h', [(1, '+'), (0, '-')]) + '{{eval:t/100;d}}^2\\right) $',
               '$ {{P}}\\times{{eval:t/100;d}}^2 $',                                    # taux au carré
               '$ {{P}}\\times{{eval:cm/100;d}}^2 $']                                   # mauvais sens
    ps = paires(4)
    f3, f4 = deux_fausses(reserve, ps)
    sens = chaine('h', [(1, 'augmente'), (0, 'baisse')])
    stmt = ('Un article coûte ' + PRIX + '. Son prix ' + sens + ' de $ {{t}}\\,\\% $, puis il ' +
            chaine('h', [(1, 'augmente'), (0, 'baisse')]) + ' encore de $ {{t}}\\,\\% $.\n\n'
            'Quelles écritures donnent le prix final ? Coche toutes les bonnes écritures '
            '(sans calculer le résultat).\n\n' + bloc_choix(*items_justes, f3, f4, plusieurs=True))
    variables = [var('P', '104..299'), var('t', '10|20|25|30|40|50'), var('h', '0..1'),
                 var('cn', 'eval:100+(2*h-1)*t'), var('cm', 'eval:100-(2*h-1)*t'),
                 var('f', '1..' + str(len(ps)))]
    corrige = [
        'Chaque évolution multiplie le prix par le coefficient $' + couleur(c) + '$. Deux évolutions '
        'de même taux multiplient donc deux fois : $ ' + c + '\\times' + c + '=' + c + '^2={{eval:cn*cn/10000;d}} $.',
        'Sont justes : $ {{P}}\\times' + c + '^2 $, $ {{P}}\\times' + c + '\\times' + c +
        ' $ et $ {{P}}\\times{{eval:cn*cn/10000;d}} $.',
        'Les autres additionnent les taux, élèvent le taux (au lieu du coefficient) au carré, ou '
        'utilisent le coefficient de l\'évolution contraire : le taux global n\'est pas la somme des taux.']
    hint = ('Chaque évolution multiplie le prix par un coefficient : écris-le, puis demande-toi par '
            'quoi on multiplie le prix de départ après les deux évolutions.')
    return variation(stmt, variables, [{'expectedAnswer': '0;1;2'}], corrige, hint,
                     ['h == 1 or t != 50', 't != 50 or f != 6']), (reserve, ps)


def n2_v2():
    c1, c2 = '{{eval:n1/100;d}}', '{{eval:n2/100;d}}'
    s1, s2 = '{{eval:s1/100;d}}', '{{eval:s2/100;d}}'
    items_justes = ['$ {{P}}\\times' + c1 + '\\times' + c2 + ' $',
                    '$ {{P}}\\times' + c2 + '\\times' + c1 + ' $',
                    '$ {{P}}\\times{{eval:n1*n2/10000;d}} $']
    reserve = ['$ {{P}}\\times' + s1 + '\\times' + s2 + ' $',                              # signes inversés
               '$ {{P}}\\times' + c1 + '\\times' + s2 + ' $',                              # deux fois le même sens
               '$ {{P}}\\times{{eval:a/100;d}}\\times{{eval:b/100;d}} $',                  # taux seuls
               '$ {{P}}\\times{{eval:(100+(2*h-1)*(a-b))/100;d}} $']                       # somme des taux
    ps = paires(4)
    f3, f4 = deux_fausses(reserve, ps)
    p1 = chaine('h', [(1, 'augmente de $ {{a}}\\,\\% $ puis baisse de $ {{b}}\\,\\% $'),
                      (0, 'baisse de $ {{a}}\\,\\% $ puis augmente de $ {{b}}\\,\\% $')])
    stmt = ('Un article coûte ' + PRIX + '. Son prix ' + p1 + '.\n\n'
            'Quelles écritures donnent le prix final ? Coche toutes les bonnes écritures '
            '(sans calculer le résultat).\n\n' + bloc_choix(*items_justes, f3, f4, plusieurs=True))
    variables = [var('P', '104..299'), var('a', '10|20|30|40|50'), var('b', '10|20|30|40|50'),
                 var('h', '0..1'),
                 var('n1', 'eval:100+(2*h-1)*a'), var('n2', 'eval:100-(2*h-1)*b'),
                 var('s1', 'eval:100-(2*h-1)*a'), var('s2', 'eval:100+(2*h-1)*b'),
                 var('f', '1..' + str(len(ps)))]
    corrige = [
        'Le premier taux donne le coefficient $' + couleur(c1) + '$, le second le coefficient $' +
        couleur(c2) + '$ : le prix final est $ {{P}}\\times' + c1 + '\\times' + c2 + ' $.',
        'Sont justes : $ {{P}}\\times' + c1 + '\\times' + c2 + ' $, la même chose dans l\'autre ordre, '
        'et $ {{P}}\\times{{eval:n1*n2/10000;d}} $ (valeur du produit $' + c1 + '\\times' + c2 + '$).',
        'Les autres échangent une hausse et une baisse, répètent le même sens, multiplient les taux '
        'seuls ou additionnent les taux.']
    hint = ('Écris le coefficient de chaque évolution (une hausse multiplie par plus de $1$, une baisse '
            'par moins de $1$), puis cherche les écritures qui multiplient le prix par les deux.')
    return variation(stmt, variables, [{'expectedAnswer': '0;1;2'}], corrige, hint,
                     ['a != b']), (reserve, ps)


def n2():
    v1, _ = n2_v1()
    v2, _ = n2_v2()

    # Vérification exhaustive
    def juste1(tir):
        P, t, h = tir
        cn = Fr(100 + (2 * h - 1) * t, 100)
        return [P * cn * cn, P * cn * cn, P * cn * cn]

    def res1(tir):
        P, t, h = tir
        s = 2 * h - 1
        tt = Fr(t, 100)
        cm = Fr(100 - s * t, 100)
        return [P * Fr(100 + 2 * s * t, 100), P * (1 + tt * tt if h else 1 - tt * tt), P * tt * tt, P * cm * cm]
    tirs = [(P, t, h) for P in range(104, 300) for t in (10, 20, 25, 30, 40, 50) for h in (0, 1)
            if h == 1 or t != 50]
    verifier('N2 v1', juste1, res1, paires(4), tirs)

    def juste2(tir):
        P, a, b, h = tir
        s = 2 * h - 1
        v = Fr(100 + s * a, 100) * Fr(100 - s * b, 100)
        return [P * v, P * v, P * v]

    def res2(tir):
        P, a, b, h = tir
        s = 2 * h - 1
        return [P * Fr(100 - s * a, 100) * Fr(100 + s * b, 100), P * Fr(100 + s * a, 100) * Fr(100 + s * b, 100),
                P * Fr(a, 100) * Fr(b, 100), P * Fr(100 + s * (a - b), 100)]
    tirs = [(P, a, b, h) for P in range(104, 300) for a in range(10, 51, 10) for b in range(10, 51, 10)
            for h in (0, 1) if a != b]
    verifier('N2 v2', juste2, res2, paires(4), tirs)

    # Unicité des écritures affichées (justes comprises), toutes paires
    def disp1(tir):
        P, t, h = tir
        sg = 2 * h - 1
        c = fmt(Fr(100 + sg * t, 100))
        return ([f'P*{c}^2', f'P*{c}*{c}', f'P*{fmt(Fr((100 + sg * t) ** 2, 10000))}'],
                [f'P*{fmt(Fr(100 + 2 * sg * t, 100))}', f'P*(1{"+" if h else "-"}{fmt(Fr(t, 100))}^2)',
                 f'P*{fmt(Fr(t, 100))}^2', f'P*{fmt(Fr(100 - sg * t, 100))}^2'])
    verifier_affiche('N2 v1 affiché', disp1, paires(4),
                     [((P, t, h), f) for P in range(104, 300) for t in (10, 20, 25, 30, 40, 50)
                      for h in (0, 1) for f in range(1, 7)
                      if (h == 1 or t != 50) and (t != 50 or f != 6)])

    def disp2(tir):
        P, a, b, h = tir
        sg = 2 * h - 1
        c1, c2 = fmt(Fr(100 + sg * a, 100)), fmt(Fr(100 - sg * b, 100))
        s1, s2 = fmt(Fr(100 - sg * a, 100)), fmt(Fr(100 + sg * b, 100))
        return ([f'P*{c1}*{c2}', f'P*{c2}*{c1}', f'P*{fmt(Fr((100 + sg * a) * (100 - sg * b), 10000))}'],
                [f'P*{s1}*{s2}', f'P*{c1}*{s2}', f'P*{fmt(Fr(a, 100))}*{fmt(Fr(b, 100))}',
                 f'P*{fmt(Fr(100 + sg * (a - b), 100))}'])
    verifier_affiche('N2 v2 affiché', disp2, paires(4),
                     [((P, a, b, h), f) for P in range(104, 300) for a in range(10, 51, 10)
                      for b in range(10, 51, 10) for h in (0, 1) for f in range(1, 7) if a != b])

    specs = []
    for f, t, h, P in ((1, 20, 1, 200), (6, 30, 0, 150), (3, 25, 1, 120)):
        s = 2 * h - 1
        v = {'P': P, 't': t, 'h': h, 'cn': 100 + s * t, 'cm': 100 - s * t, 'f': f}
        specs += specs_choix(0, v, f'{"Deux hausses" if h else "Deux baisses"} de {t} %')
    for f, a, b, h, P in ((1, 30, 20, 1, 200), (4, 20, 40, 0, 150), (6, 50, 10, 1, 240)):
        s = 2 * h - 1
        v = {'P': P, 'a': a, 'b': b, 'h': h, 'n1': 100 + s * a, 'n2': 100 - s * b,
             's1': 100 - s * a, 's2': 100 + s * b, 'f': f}
        specs += specs_choix(1, v, f'{"Hausse" if h else "Baisse"} de {a} % puis {"baisse" if h else "hausse"} de {b} %')
    ecrire('n2-ecritures-deux-evolutions', modele(
        'Reconnaître le calcul de deux évolutions successives',
        "Cocher toutes les écritures qui donnent le prix après deux évolutions successives : "
        "P × 1,2², P × 1,2 × 1,2, P × 1,44, contre les taux additionnés, le taux élevé au carré ou "
        "le coefficient du mauvais sens ; hausse puis baisse : P × 1,3 × 0,8 et sa valeur.",
        ['2'], 45, vs2(v1, v2), specs))


def vs2(a, b):
    return [a, b]


# =============================================================================================
# N3 — Plus haut, égal ou plus bas qu'au départ, sans calcul (3 variations)
# =============================================================================================

PROPOSITIONS = ['Le prix final est plus haut que le prix de départ.',
                'Le prix final est égal au prix de départ.',
                'Le prix final est plus bas que le prix de départ.',
                'On ne peut pas savoir sans connaître le prix de départ.']
BLOC_N3 = bloc_choix(*PROPOSITIONS, melanger=False)
VERDICT = [(1, 'plus grand que $1$ : le prix final est **plus haut** que le prix de départ'),
           (0, 'égal à $1$ : le prix final est **égal** au prix de départ'),
           ('-1', 'plus petit que $1$ : le prix final est **plus bas** que le prix de départ')]
REPONSE_SG = chaine('sg', [(1, '0'), (0, '1')], '2')
HINT_N3 = ('Chaque taux s\'applique à la valeur obtenue juste avant, pas au prix de départ. Pour t\'en '
           'convaincre, essaie avec un prix de départ de $100$ €, puis compare le coefficient total à $1$.')


def n3_v1():
    stmt = ('Le prix d\'un article ' + chaine('o', [(1, 'augmente de $ {{t}}\\,\\% $ puis baisse de $ {{t}}\\,\\% $'),
                                                    (0, 'baisse de $ {{t}}\\,\\% $ puis augmente de $ {{t}}\\,\\% $')]) +
            '.\n\nSans connaître le prix de départ, que peut-on dire du prix final ?\n\n' + BLOC_N3)
    variables = [var('t', '10..90'), var('o', '0..1'),
                 var('sg', 'eval:max(-1,min(1,(100+t)*(100-t)-10000))')]
    corrige = [
        'Une hausse de $ {{t}}\\,\\% $ multiplie par $ {{eval:(100+t)/100;d}} $ et une baisse de $ {{t}}\\,\\% $ par '
        '$ {{eval:(100-t)/100;d}} $, quel que soit l\'ordre.',
        'Le coefficient global est $ {{eval:(100+t)/100;d}}\\times{{eval:(100-t)/100;d}}=' +
        couleur('{{eval:(100+t)*(100-t)/10000;d}}') + ' $, ' + chaine('sg', VERDICT[:2], VERDICT[2][1]) +
        '. Les deux taux ne se compensent pas : ils ne s\'appliquent pas à la même valeur.']
    return variation(stmt, variables, [{'expectedAnswer': REPONSE_SG}], corrige, HINT_N3)


def n3_v2():
    rappel = chaine('g', [(0, 'une baisse de $20\\,\\%$ se compense par une hausse de $25\\,\\%$'),
                          (1, 'une hausse de $25\\,\\%$ se compense par une baisse de $20\\,\\%$')])
    stmt = ('Le prix d\'un article ' + chaine('g', [(0, 'baisse de $20\\,\\%$ puis augmente de $ {{t}}\\,\\% $'),
                                                    (1, 'augmente de $25\\,\\%$ puis baisse de $ {{t}}\\,\\% $')]) +
            '.\n\nRappel : ' + rappel + '.\n\nQue peut-on dire du prix final ?\n\n' + BLOC_N3)
    variables = [var('g', '0..1'), var('t1', '20..30'), var('t2', '15..25'),
                 var('t', 'eval:(1-g)*t1+g*t2'), var('fa', 'eval:-20+45*g'),
                 var('fb', 'eval:(1-g)*t1-g*t2'),
                 var('sg', 'eval:max(-1,min(1,(100+fa)*(100+fb)-10000))')]
    corrige = N3_CORRIGE
    return variation(stmt, variables, [{'expectedAnswer': REPONSE_SG}], corrige, HINT_N3)


N3_CORRIGE = [
    'Le coefficient de la première évolution est $ {{eval:(100+fa)/100;d}} $, celui de la seconde '
    '$ {{eval:(100+fb)/100;d}} $.',
    'Le coefficient global est $ {{eval:(100+fa)/100;d}}\\times{{eval:(100+fb)/100;d}}=' +
    couleur('{{eval:(100+fa)*(100+fb)/10000;d}}') + ' $, ' + chaine('sg', VERDICT[:2], VERDICT[2][1]) + '.']


def n3_v3():
    stmt = ('Le prix d\'un article ' +
            chaine('o', [(1, 'baisse de $ {{ta}}\\,\\% $ puis augmente de $ {{tb}}\\,\\% $'),
                         (0, 'augmente de $ {{ta}}\\,\\% $ puis baisse de $ {{tb}}\\,\\% $')]) +
            '.\n\nQue peut-on dire du prix final ?\n\n' + BLOC_N3)
    variables = [var('k', '1..2'), var('o', '0..1'), var('dd', '0..10'), var('d', 'eval:dd-5'),
                 var('mb', 'eval:50-30*(k-1)'), var('mh', 'eval:100-75*(k-1)'),
                 var('ta', 'eval:o*mb+(1-o)*mh'), var('tr', 'eval:o*mh+(1-o)*mb'),
                 var('tb', 'eval:tr+d'), var('fa', 'eval:o*(0-mb)+(1-o)*mh'),
                 var('fb', 'eval:o*tb-(1-o)*tb'),
                 var('sg', 'eval:max(-1,min(1,(100+fa)*(100+fb)-10000))')]
    return variation(stmt, variables, [{'expectedAnswer': REPONSE_SG}], N3_CORRIGE, HINT_N3)


def sg_de(fa, fb):
    d = (100 + fa) * (100 + fb) - 10000
    return max(-1, min(1, d))


def n3():
    vs = [n3_v1(), n3_v2(), n3_v3()]
    specs = []

    def bon(sg):
        return {1: '0', 0: '1', -1: '2'}[sg]

    def lib(sg):
        return {1: 'plus haut', 0: 'égal', -1: 'plus bas'}[sg]

    def erreurs(vi, v, sg):
        out = [spec(f'Réponse vide', vi, v, 'empty', [''])]
        for i, nom in enumerate(('plus haut', 'égal', 'plus bas', 'on ne peut pas savoir')):
            if str(i) != bon(sg):
                out.append(spec(f'Erreur : « {nom} » pour un résultat {lib(sg)}', vi, v, 'incorrect', [str(i)]))
        return out

    # v1
    for t, o in ((20, 1), (50, 0), (85, 1)):
        v = {'t': t, 'o': o, 'sg': -1}
        specs.append(spec(f'{"Hausse puis baisse" if o else "Baisse puis hausse"} de {t} % : plus bas', 0, v, 'correct', ['2']))
        if t == 20:
            specs += erreurs(0, v, -1)
    # v2 : g=0 (− 20 % puis + t) ; g=1 (+ 25 % puis − t)
    for g, t in ((0, 25), (0, 22), (0, 28), (1, 20), (1, 16), (1, 24)):
        fa = -20 + 45 * g
        fb = t if g == 0 else -t
        sg = sg_de(fa, fb)
        v = {'g': g, 't1': t if g == 0 else 25, 't2': t if g == 1 else 20, 't': t, 'fa': fa, 'fb': fb, 'sg': sg}
        txt = f'− 20 % puis + {t} %' if g == 0 else f'+ 25 % puis − {t} %'
        specs.append(spec(f'{txt} : {lib(sg)}', 1, v, 'correct', [bon(sg)]))
        if t in (25, 20, 22) and (g, t) != (1, 20) or (g, t) == (1, 20):
            specs += erreurs(1, v, sg)[1:3] if sg == 0 else erreurs(1, v, sg)[1:2]
    # v3 : les quatre couples, avec égal (dd = 5) et un tirage de chaque sens
    for k, o, dd in ((1, 1, 5), (1, 0, 5), (2, 1, 5), (2, 0, 5), (1, 1, 2), (1, 0, 8), (2, 1, 10), (2, 0, 0)):
        d = dd - 5
        mb, mh = 50 - 30 * (k - 1), 100 - 75 * (k - 1)
        ta, tr = (mb, mh) if o else (mh, mb)
        tb = tr + d
        fa = -mb if o else mh
        fb = tb if o else -tb
        sg = sg_de(fa, fb)
        v = {'k': k, 'o': o, 'dd': dd, 'd': d, 'mb': mb, 'mh': mh, 'ta': ta, 'tr': tr, 'tb': tb,
             'fa': fa, 'fb': fb, 'sg': sg}
        txt = (f'− {ta} % puis + {tb} %' if o else f'+ {ta} % puis − {tb} %')
        specs.append(spec(f'{txt} : {lib(sg)}', 2, v, 'correct', [bon(sg)]))
        if dd == 5 and k == 1 and o == 1:
            specs += erreurs(2, v, sg)
        if dd in (2, 8):
            specs += erreurs(2, v, sg)[1:3]
    ecrire('n3-plus-haut-egal-ou-plus-bas', modele(
        'Deux évolutions : plus haut, égal ou plus bas ?',
        "Deux évolutions successives en pourcentage : le prix final est-il plus haut, égal ou plus bas "
        "que le prix de départ, sans calcul du prix ? Hausse puis baisse du même taux, évolutions "
        "réciproques (− 20 % puis + 25 %), taux proches du réciproque.",
        ['2'], 30, vs, specs))


n1()
n2()
n3()
