"""Écrit les 3 modèles neufs du chantier series-tspe-logarithme (Terminale spécialité,
« Ramener l'immense à l'échelle humaine : la fonction logarithme ») dans scripts/questions/tspe-series-logarithme/.

Phase 0 validée par David le 2026-12-13 : docs/wip/series-tspe-logarithme-progress.md, section
« Lot des modèles : phase 0 », N1 à N3 (croissances comparées, TSPE-443).

Formes (comme le lot series-tspe-convexite) : carte = modèle à part (`courseCard`) ; Cours = choix mélangé
avec marqueur `courseQuestion`, bonne proposition écrite en premier (index 0) ; Méthode = choix simple de
l'outil, sans calcul. Un coup de pouce par variation, qui ne donne jamais la réponse.

Usage : python3 docs/wip/questions/series-tspe-logarithme.py scripts/questions/tspe-series-logarithme
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

PRIM = r'\textcolor{{{color:primary.0}}}'
N_CC = 'Fonctions > Limites de fonctions > croissances comparées'


# ---------------------------------------------------------------------------------------------
# Briques (celles du lot series-tspe-vecteurs)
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


def modele(title, noeud, point, level, variations, specs, description, cours=False,
           carte=False, delay=30, forme_libre=False):
    options = {}
    if forme_libre:
        options['constraints'] = {'form': 'off'}
    if cours:
        options['courseQuestion'] = True
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['T_SPE'], 'level': level, 'delay': delay,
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


def case(attendue, erreurs=None):
    c = {'expectedAnswer': attendue}
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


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


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))



# =============================================================================================
# N1 — carte, TSPE-443
# =============================================================================================

VERSO_N1 = [
    r'Pour tout entier $n\geqslant 1$ : $\displaystyle\lim_{x\to+\infty}\dfrac{\ln x}{x^{n}}=0$ et'
    r' $\displaystyle\lim_{x\to 0^{+}}x^{n}\ln x=0$.',
    r'En $+\infty$ comme en $0$, **la puissance l\'emporte sur le logarithme**. Conséquence :'
    r' $\displaystyle\lim_{x\to+\infty}\dfrac{x^{n}}{\ln x}=+\infty$.',
    r'Exemple : en $+\infty$, $\ln x-x=x\left(\dfrac{\ln x}{x}-1\right)$ ; $\dfrac{\ln x}{x}\to 0$, donc'
    r' la parenthèse tend vers $-1$ et $\ln x-x\to-\infty$.']
ajouter('N1-cours-carte-croissances-comparees-ln', modele(
    'Cours : croissances comparées du logarithme et des puissances (carte)', N_CC, 'TSPE-443', 1,
    [carte_v(r'Quelles sont les limites de $\dfrac{\ln x}{x^{n}}$ en $+\infty$ et de $x^{n}\ln x$ en $0$ ?',
             VERSO_N1, 'Qui l\'emporte, la puissance ou le logarithme ?'),
     carte_v(r'Comment trouver la limite de $\ln x-x$ en $+\infty$ ?', VERSO_N1,
             'Factorise par $x$.')],
    [], 'Carte de cours : ln x / xⁿ → 0 en +∞, xⁿ ln x → 0 en 0, la puissance l\'emporte ; exemple ln x − x',
    cours=True, carte=True))

# =============================================================================================
# N2 — Cours, choix, TSPE-443
# =============================================================================================

FI = 'C\'est une forme indéterminée : pas de limite.'
H_N2 = 'En $+\\infty$ comme en $0$, la puissance l\'emporte sur le logarithme.'
ajouter('N2-cours-limite-croissances-comparees-ln', modele(
    'Cours : limite par croissances comparées avec ln', N_CC, 'TSPE-443', 1,
    [choix(r'Quelle est la limite de $\dfrac{\ln x}{x^{2}}$ en $+\infty$ ?', '$0$',
           [FI, r'$+\infty$', '$1$'],
           [r'Forme « $\dfrac{\infty}{\infty}$ », levée par croissance comparée : la puissance l\'emporte.',
            r'$\displaystyle\lim_{x\to+\infty}\dfrac{\ln x}{x^{2}}=' + PRIM + r'{0}$.'], H_N2),
     choix(r'Quelle est la limite de $x^{3}\ln x$ en $0$ (avec $x>0$) ?', '$0$',
           [FI, r'$-\infty$', '$1$'],
           [r'Forme « $0\times(-\infty)$ », levée par croissance comparée : la puissance l\'emporte.',
            r'$\displaystyle\lim_{x\to 0^{+}}x^{3}\ln x=' + PRIM + r'{0}$.'], H_N2),
     choix(r'Quelle est la limite de $\dfrac{x}{\ln x}$ en $+\infty$ ?', r'$+\infty$',
           [FI, '$0$', '$1$'],
           [r'$\dfrac{x}{\ln x}=\dfrac{1}{\frac{\ln x}{x}}$, et $\dfrac{\ln x}{x}\to 0^{+}$ (croissance comparée,'
            r' quotient positif pour $x>1$).',
            r'L\'inverse d\'une quantité qui tend vers $0^{+}$ tend vers $+\infty$ : la limite est $'
            + PRIM + r'{+\infty}$.'], H_N2),
     choix(r'Quelle est la limite de $\dfrac{\ln x}{x}$ en $0$ (avec $x>0$) ?', r'$-\infty$',
           [FI, '$0$', r'$+\infty$'],
           [r'Ce n\'est pas une forme indéterminée : $\ln x\to-\infty$ et $\dfrac{1}{x}\to+\infty$.',
            r'Produit de limites : $\ln x\times\dfrac{1}{x}\to' + PRIM + r'{-\infty}$. Pas besoin de'
            r' croissance comparée.'],
           'Regarde d\'abord si c\'est vraiment une forme indéterminée.')],
    specs_choix(0, '0', ['forme indéterminée', '+∞', '1'])
    + specs_choix(1, '0', ['forme indéterminée', '−∞', '1'])
    + specs_choix(2, '+∞', ['forme indéterminée', '0', '1'])
    + specs_choix(3, '−∞', ['forme indéterminée', '0', '+∞']),
    'Choix : limites de ln x / x², x³ ln x en 0, x / ln x, et ln x / x en 0 (pas une forme indéterminée)',
    cours=True, delay=30))

# =============================================================================================
# N3 — Méthode, choix, TSPE-443
# =============================================================================================

O_OP = 'Les opérations sur les limites, directement'
O_FACT = 'Factoriser par le terme dominant, puis une croissance comparée'
O_CC = 'Une croissance comparée, directement'
O_COMP = 'La composition de limites'
H_N3 = 'Cherche d\'abord s\'il y a une forme indéterminée.'
ajouter('N3-methode-limite-avec-ln-quel-outil', modele(
    'Méthode : limite avec ln, quel outil ?', N_CC, 'TSPE-443', 1,
    [choix(r'On cherche la limite de $\ln x+x^{2}$ en $+\infty$. Quel outil utiliser ?', O_OP,
           [O_FACT, O_CC, O_COMP],
           [r'$\ln x\to+\infty$ et $x^{2}\to+\infty$ : la somme n\'est pas une forme indéterminée.',
            r'Les **opérations sur les limites** suffisent.'], H_N3),
     choix(r'On cherche la limite de $\ln x-x$ en $+\infty$. Quel outil utiliser ?', O_FACT,
           [O_OP, O_CC, O_COMP],
           [r'Forme « $\infty-\infty$ » : les opérations ne concluent pas.',
            r'On **factorise par $x$** : $\ln x-x=x\left(\dfrac{\ln x}{x}-1\right)$, puis $\dfrac{\ln x}{x}\to 0$'
            r' par croissance comparée.'], H_N3),
     choix(r'On cherche la limite de $x\ln x$ en $0$ (avec $x>0$). Quel outil utiliser ?', O_CC,
           [O_OP, O_FACT, O_COMP],
           [r'Forme « $0\times(-\infty)$ » : les opérations ne concluent pas.',
            r'C\'est exactement une **croissance comparée** du cours : $x\ln x\to 0$.'], H_N3),
     choix(r'On cherche la limite de $\ln\left(x^{2}+1\right)$ en $+\infty$. Quel outil utiliser ?', O_COMP,
           [O_OP, O_FACT, O_CC],
           [r'On calcule $\ln$ d\'une expression : $x^{2}+1\to+\infty$, puis $\ln X\to+\infty$ quand'
            r' $X\to+\infty$.', r'C\'est une **composition de limites**.'],
           'Regarde la dernière opération : on prend le logarithme de quoi ?')],
    specs_choix(0, 'opérations', ['factoriser', 'croissance comparée', 'composition'])
    + specs_choix(1, 'factoriser', ['opérations', 'croissance comparée', 'composition'])
    + specs_choix(2, 'croissance comparée', ['opérations', 'factoriser', 'composition'])
    + specs_choix(3, 'composition', ['opérations', 'factoriser', 'croissance comparée']),
    'Choix de l\'outil, sans calcul : opérations, factorisation, croissance comparée, composition', delay=40))

def sans_barre(x):
    """`\\'` des chaînes brutes → apostrophe simple (la page de relecture montrait la barre)."""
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
