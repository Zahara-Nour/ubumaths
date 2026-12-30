"""Objectifs 29 et 30 de « Raisonner sur les entiers » (2de) : conditions en Python. 4 modèles.

Usage, depuis la racine : python3 docs/wip/questions/objectifs-2de-multiples-python.py
- O30 : programme jugé dans le navigateur, donc sans specs ; les solutions sont essayées en bas de ce script.
- Pas de test « a est multiple de b » : c'est l'algorithme 2-241, un approfondissement.
"""
from objectifs_multiples_commun import ev, lot, poser, rep, variation
from objectifs_multiples_commun import var

modele = lot('python', 'Algorithmique > Variables et instructions > instructions conditionnelles')

# --- 29. Résultat d'un programme ---------------------------------------------------------------------------------------------
Q29 = 'On exécute le programme Python suivant.\n\n```python\n%s\n```\n\nÀ la fin, $\\mathtt{%s}=?$'
AUTRE = 'Tu as pris l\'autre branche : compare d\'abord la variable au seuil.'
SEUIL = 'Regarde bien le signe de la condition : la valeur est égale au seuil.'
BR = ('Mauvaise branche', AUTRE)


def si_sinon(signe, dx, vrai, message=BR):
    """x = s + dx ; `vrai` : la condition est vérifiée."""
    prog = f'x = {ev("s+(%s)" % dx)}\nif x {signe} {{{{s}}}}:\n    y = {{{{a}}}} * x\nelse:\n    y = x + {{{{b}}}}'
    oui, non = f'a*(s+({dx}))', f's+({dx})+b'
    j, f = (oui, non) if vrai else (non, oui)
    x = ev(f's+({dx})')
    return poser(Q29 % (prog, 'y'), [('s', '6..20'), ('a', '2..5'), ('b', '2..9'), *([('d', '1..4')] if 'd' in dx else [])], [rep(j, (f, *message))],
                 [f'`x` vaut ${x}$ : la condition `x {signe} {{{{s}}}}` est **{"vraie" if vrai else "fausse"}**.',
                  f'On exécute donc {"la ligne qui suit `if`" if vrai else "la ligne qui suit `else`"} : `y` vaut $' + (f'{{{{a}}}}\\times{x}' if vrai else f'{x}+{{{{b}}}}') + f'={ev(j)}$.'],
                 'Remplace `x` par sa valeur dans la condition : est-elle vraie ou fausse ?')


EGAL = ('Cas d\'égalité', SEUIL)
modele('O29a-si-sinon', 'Trouver le résultat d\'un programme avec if : cas 1', 'if / else, valeur égale au seuil comprise.', '2-221',
       [si_sinon('<', '-d', True), si_sinon('<', 'd', False), si_sinon('<', '0', False, EGAL), si_sinon('>=', '0', True, EGAL), si_sinon('>', '0', False, EGAL)], combien=1, delay=60)


def trois(prog, variable, valeur, res, juste, etape):
    """Trois branches ; `res` : les trois variables de résultat ; `juste` : rang de la bonne."""
    messages = ['Ce résultat est celui de la première branche : relis la première condition.', 'Ce résultat est celui de la deuxième branche : relis les conditions dans l\'ordre.', 'Ce résultat est celui de `else` : on n\'y arrive que si toutes les conditions sont fausses.']
    if juste == 0:
        messages[1] = 'Dès qu\'une condition est vraie, Python ne regarde plus les suivantes.'
    return [rep(res[juste], *[(res[i], ['Première branche', 'Deuxième branche', 'Branche else'][i], messages[i].replace('`', '')) for i in range(3) if i != juste])], etape


def prix(valeur, juste, etape):
    prog = f'age = {ev(valeur)}\nif age < {{{{s}}}}:\n    prix = {{{{p}}}}\nelif age < {{{{t}}}}:\n    prix = {{{{q}}}}\nelse:\n    prix = {{{{r}}}}'
    cases, e = trois(prog, 'prix', valeur, 'pqr', juste, etape)
    return poser(Q29 % (prog, 'prix'), [('s', '10|11|12'), ('t', '18|25|26'), ('p', '3..5'), ('q', '6..8'), ('r', '9..14'), ('d', '1..4')], cases, e, 'Lis les conditions dans l\'ordre, et arrête-toi à la première qui est vraie.')


def remise(valeur, juste, etape):
    prog = f'n = {ev(valeur)}\nif n >= {{{{t}}}}:\n    remise = {{{{r}}}}\nelif n >= {{{{s}}}}:\n    remise = {{{{q}}}}\nelse:\n    remise = 0'
    cases, e = trois(prog, 'remise', valeur, ('r', 'q', '0'), juste, etape)
    return poser(Q29 % (prog, 'remise'), [('s', '10|15|20'), ('t', '50|60|80'), ('q', '5|8|10'), ('r', '15|20|25'), ('d', '1..9')], cases, e, 'Lis les conditions dans l\'ordre, et arrête-toi à la première qui est vraie.')


modele('O29b-si-sinon-si', 'Trouver le résultat d\'un programme avec if : cas 2', 'if / elif / else.', '2-221',
       [prix('s+d', 1, ['$' + ev('s+d') + '$ n\'est pas plus petit que ${{s}}$ : la première condition est fausse.', '$' + ev('s+d') + '$ est plus petit que ${{t}}$ : la deuxième est vraie. `prix` vaut ${{q}}$.']),
        prix('t', 2, ['${{t}}$ n\'est plus petit ni que ${{s}}$, ni que ${{t}}$ : les deux conditions sont fausses.', 'On exécute la ligne qui suit `else` : `prix` vaut ${{r}}$.']),
        remise('t+d', 0, ['$' + ev('t+d') + '$ est plus grand que ${{t}}$ : la première condition est vraie, `remise` vaut ${{r}}$.', 'Python ne regarde pas la condition suivante, même si elle est vraie aussi.']),
        remise('s', 1, ['${{s}}$ est plus petit que ${{t}}$ : la première condition est fausse.', '${{s}}$ est égal à ${{s}}$, donc la condition `n >= {{s}}` est vraie. `remise` vaut ${{q}}$.'])], combien=1, delay=75)

# --- 30. Écrire une fonction ------------------------------------------------------------------------------------------------------
PROGRAMMES = []


def fonction(consigne, entete, solution, essais, variables, etapes, hint, jeu):
    nom = entete.split('(')[0]
    PROGRAMMES.append((entete, solution, essais, jeu))
    corps = '\n'.join('      ' + x for x in solution)
    return variation(f'{consigne}\n\nÉcris la fonction `{entete}`.\n\n```python-a-ecrire\nfonction: {nom}\ndepart: |\n  def {entete}:\n      ...\nsolution: |\n  def {entete}:\n{corps}\nessais: {" ; ".join(essais)}\n```',
                     [var(*v) for v in variables], [], etapes, hint)


OPT = {'intent': 'algorithm'}
modele('O30a-un-seuil', 'Écrire une fonction avec if et else : cas 1', 'Un seul seuil.', '2-415',
       [fonction('Au cinéma, le tarif réduit est réservé aux personnes de **moins de** ${{s}}$ ans : il est de ${{p}}~\\unit{€}$. Pour les autres, le tarif est de ${{r}}~\\unit{€}$. La fonction renvoie le tarif d\'une personne de `age` ans.',
                 'tarif(age)', ['if age < {{s}}:', '    return {{p}}', 'else:', '    return {{r}}'], ['tarif(' + ev('s-5') + ')', 'tarif(' + ev('s-1') + ')', 'tarif({{s}})', 'tarif(' + ev('s+20') + ')'],
                 [('s', '14|16|18|25'), ('p', '4..6'), ('r', '8..12')], ['« Moins de ${{s}}$ ans » se traduit par `age < {{s}}` : à ${{s}}$ ans exactement, on paie le plein tarif.'], 'Quel tarif paie une personne qui a exactement ${{s}}$ ans ?', {'s': 18, 'p': 5, 'r': 9}),
        fonction('Une boutique en ligne offre la livraison à partir de ${{s}}~\\unit{€}$ d\'achats (${{s}}~\\unit{€}$ **compris**). Sinon, la livraison coûte ${{p}}~\\unit{€}$. La fonction renvoie le prix de la livraison pour un montant d\'achats de `montant` euros.',
                 'livraison(montant)', ['if montant >= {{s}}:', '    return 0', 'else:', '    return {{p}}'], ['livraison(' + ev('s-20') + ')', 'livraison(' + ev('s-1') + ')', 'livraison({{s}})', 'livraison(' + ev('s+15') + ')'],
                 [('s', '30|40|50|60'), ('p', '3..7')], ['« À partir de ${{s}}$ euros » se traduit par `montant >= {{s}}`.'], 'Combien coûte la livraison pour exactement ${{s}}$ euros d\'achats ?', {'s': 40, 'p': 5})], options=OPT, delay=240, level=2)
modele('O30b-deux-seuils', 'Écrire une fonction avec if et else : cas 2', 'Deux seuils.', '2-415',
       [fonction('Dans un musée, l\'entrée coûte ${{p}}~\\unit{€}$ pour les personnes de **moins de** ${{s}}$ ans, ${{q}}~\\unit{€}$ de ${{s}}$ ans à **moins de** ${{t}}$ ans, et ${{r}}~\\unit{€}$ à partir de ${{t}}$ ans. La fonction renvoie le prix pour une personne de `age` ans.',
                 'prix(age)', ['if age < {{s}}:', '    return {{p}}', 'elif age < {{t}}:', '    return {{q}}', 'else:', '    return {{r}}'],
                 ['prix(' + ev('s-4') + ')', 'prix({{s}})', 'prix(' + ev('t-1') + ')', 'prix({{t}})', 'prix(' + ev('t+30') + ')'], [('s', '10|11|12'), ('t', '18|25|26'), ('p', '2..4'), ('q', '5..7'), ('r', '9..13')],
                 ['On teste d\'abord `age < {{s}}`, puis `elif age < {{t}}`.', 'Le dernier cas ne demande pas de condition : `else` suffit.'], 'Teste d\'abord le plus petit âge, puis utilise `elif`.', {'s': 12, 't': 18, 'p': 3, 'q': 6, 'r': 10}),
        fonction('Un magasin accorde une remise de ${{r}}~\\unit{€}$ à partir de ${{t}}$ articles achetés, de ${{q}}~\\unit{€}$ de ${{s}}$ à $' + ev('t-1') + '$ articles, et aucune remise en dessous de ${{s}}$ articles. La fonction renvoie la remise, en euros, pour `n` articles.',
                 'remise(n)', ['if n >= {{t}}:', '    return {{r}}', 'elif n >= {{s}}:', '    return {{q}}', 'else:', '    return 0'],
                 ['remise(' + ev('s-1') + ')', 'remise({{s}})', 'remise(' + ev('t-1') + ')', 'remise({{t}})', 'remise(' + ev('t+9') + ')'], [('s', '5|6|8'), ('t', '15|20|30'), ('q', '2..4'), ('r', '6..10')],
                 ['On teste d\'abord `n >= {{t}}`, puis `elif n >= {{s}}`.', 'Dans l\'autre ordre, `n >= {{s}}` serait vraie aussi pour ${{t}}$ articles, et la remise serait fausse.'], 'Si tu commences par tester ${{s}}$ articles, que se passe-t-il pour ${{t}}$ articles ?', {'s': 6, 't': 20, 'q': 3, 'r': 8})], options=OPT, delay=300, level=2)

if __name__ == '__main__':
    from objectifs_suites_commun import rendre
    for entete, solution, essais, jeu in PROGRAMMES:
        espace = {}
        exec(f'def {entete}:\n' + '\n'.join('    ' + rendre(x, jeu) for x in solution), espace)
        print(entete, [eval(rendre(x, jeu), espace) for x in essais])
