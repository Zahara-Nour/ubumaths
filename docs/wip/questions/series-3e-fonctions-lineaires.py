"""Écrit les 14 modèles neufs du chantier series-3e-fonctions-lineaires (3e, « Modéliser la
proportionnalité : les fonctions linéaires ») dans scripts/questions/3-series-fonctions-lineaires/.

Phase 0 validée par David le 2026-12-14 : docs/archive/wip/series-3e-fonctions-lineaires-progress.md,
section « Lot des modèles : phase 0 », groupes A à E.

Formes (comme le lot series-3e-fonctions) :
- Cours : marqueur « question de cours » (`options.courseQuestion`) ; vrai/faux en `melanger: non`
  (Vrai = 0, Faux = 1). Les cartes à retourner sont des modèles à part (`courseCard`).
- Méthodes : choix simple de la démarche (bonne proposition écrite en premier, index 0), jamais de
  calcul, ou étapes à ranger (```ranger, `signe: aucun`, ordre affiché relevé par
  scripts/questions/ranger-attendus.ts).
- Cases : nombre, trois erreurs prévues par case. Tracé (T1) : `tracer:`, comme b213f446, sans case
  à écriture, donc sans erreur prévue.
Un coup de pouce par variation, qui ne donne jamais la réponse.

Rangement = nœud du point (arbre en prod, 2026-12-14) : 3-041, 3-042, 3-043 → « fonction
linéaire » ; 3-036, 3-063 → « variations en pourcentage ».

Usage : python3 docs/wip/questions/series-3e-fonctions-lineaires.py scripts/questions/3-series-fonctions-lineaires
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
PRIM = r'\textcolor{{{color:primary.0}}}'

# Le message est réécrit à la résolution (couvrir-un-niveau.md § 5) : la spec le nomme sous sa
# forme réécrite ; le modèle garde l'écriture lisible. Les plus longues d'abord.
REECRITURES = [('$A(x)$', '$A \\left( x \\right)$')]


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




def var(enonce, blanks, steps, hint, variables, conditions=None):
    """Variation à variables tirées : [(nom, expression)]."""
    return {'statement': enonce,
            'variables': [{'name': n, 'expression': e} for n, e in variables],
            'conditions': conditions or [], 'blanks': blanks,
            'correction': {'steps': steps}, 'hint': hint}


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# Ordre affiché des étapes à ranger, relevé par ranger-attendus.ts (None = pas encore relevé)
ORDRES = {
    'M4': [['2', '0', '1'], None],
}

N_LIN = 'Fonctions > Fonctions affines > fonction linéaire'
N_POUR = 'Proportionnalité > Évolutions > variations en pourcentage'


def c(contenu):
    return PRIM + '{' + contenu + '}'


# =============================================================================================
# A. Définition et image · Cours (3-041)
# =============================================================================================

ajouter('C1-cours-carte-fonction-lineaire', modele(
    'Cours : la fonction linéaire', N_LIN, '3-041', 1,
    [carte_v('Qu\'est-ce qu\'une **fonction linéaire** ? Comment se représente-t-elle ?',
             [r'Une fonction **linéaire** est une fonction $f$ définie par $f(x)=ax$, où $a$ est un'
              r' nombre fixé : le **coefficient** de $f$. On écrit $f : x \mapsto ax$.',
              r'Pour calculer l\'image d\'un nombre, on le **multiplie par $a$**. Exemple avec'
              r' $f(x)=3x$ : $f(2)=6$ et $f(-1)=-3$.',
              r'Un tableau de valeurs de $f$ est un **tableau de proportionnalité** de coefficient'
              r' $a$ : $f(x)$ est proportionnel à $x$. Et $f(0)=0$.',
              r'Sa représentation graphique est une **droite qui passe par l\'origine** du repère,'
              r' et par le point $(1\,;\,a)$.'],
             'Linéaire = proportionnel : on multiplie toujours par le même nombre $a$.')],
    [], 'Carte de cours : f(x) = ax, coefficient a, image = multiplier par a, tableau de'
    ' proportionnalité, droite par l\'origine et par (1 ; a)', cours=True, carte=True))

H_C2 = ('Une fonction est linéaire quand on peut l\'écrire $f(x)=ax$ : $x$ multiplié par un nombre'
        ' fixé, rien d\'autre.')
ajouter('C2-cours-vrai-faux-fonction-lineaire', modele(
    'Cours : vrai ou faux sur les fonctions linéaires', N_LIN, '3-041', 1,
    [vrai_faux(r'La fonction $f$ définie par $f(x)=\dfrac{x}{4}$ est linéaire.', True,
               [r'$\dfrac{x}{4}=\dfrac{1}{4}\times x$ : c\'est la forme $ax$ avec'
                r' $a=\dfrac{1}{4}$.',
                r'$f$ est donc linéaire, de coefficient $\dfrac{1}{4}$.'], H_C2),
     vrai_faux(r'La fonction $g$ définie par $g(x)=2x+1$ est linéaire.', False,
               [r'Le $+1$ empêche d\'écrire $g(x)=ax$ : par exemple $g(0)=1$, pas $0$.',
                r'$g$ n\'est pas linéaire (c\'est une fonction affine).'], H_C2),
     vrai_faux(r'La fonction $h$ définie par $h(x)=x^2$ est linéaire.', False,
               [r'$x^2=x\times x$ : on multiplie $x$ par lui-même, pas par un nombre fixé.',
                r'Par exemple $h(1)=1$ mais $h(2)=4$ : l\'image n\'est pas proportionnelle à $x$.'],
               H_C2),
     vrai_faux('Par une fonction linéaire, l\'image de $0$ est toujours $0$.', True,
               [r'$f(0)=a\times 0=0$, quel que soit le coefficient $a$.',
                r'C\'est pourquoi sa droite passe par l\'origine.'], H_C2)],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, False) + specs_vf(3, True),
    'Vrai ou faux : x/4 linéaire (vrai), 2x + 1 (faux), x² (faux), image de 0 toujours 0 (vrai)',
    cours=True))


# =============================================================================================
# B. Coefficient et proportionnalité · Méthodes et Problème (3-043)
# =============================================================================================

H_M1 = 'Pour une fonction linéaire, $f(x)=a\\times x$ : $a$ est le nombre par lequel on multiplie $x$.'
ajouter('M1-methode-trouver-le-coefficient', modele(
    'Méthode : trouver le coefficient d\'une fonction linéaire', N_LIN, '3-043', 1,
    [choix(r'La fonction $f$ est linéaire et $f(4)=12$. Pour trouver son coefficient $a$, que'
           r' faut-il calculer ?', r'$12\div 4$', [r'$12\times 4$', r'$12-4$', r'$4\div 12$'],
           [r'$f(4)=a\times 4=12$ : le coefficient est le nombre qui multiplie $4$ pour donner'
            r' $12$.',
            r'On calcule donc $a=12\div 4$ : on divise l\'image par le nombre.'], H_M1),
     choix('La fonction $f$ est linéaire. Voici un tableau de valeurs de $f$ :\n\n'
           r'$\begin{array}{|l|c|c|} x & 3 & 5 \\ f(x) & 21 & 35 \end{array}$' + '\n\n'
           'Pour trouver son coefficient $a$, que faut-il calculer ?',
           r'$21\div 3$', [r'$21\times 3$', r'$35-21$', r'$3\div 21$'],
           [r'Le tableau est un tableau de proportionnalité : on passe de la ligne de $x$ à la'
            r' ligne de $f(x)$ en multipliant par $a$.',
            r'On calcule donc $a=21\div 3$ (ou $35\div 5$) : une image divisée par son nombre.'],
           H_M1)],
    specs_choix(0, '12 ÷ 4', ['12 × 4', '12 − 4', '4 ÷ 12'])
    + specs_choix(1, '21 ÷ 3', ['21 × 3', '35 − 21', '3 ÷ 21']),
    'Choisir le calcul du coefficient a sans le faire : f(4) = 12 → 12 ÷ 4 ; tableau → image ÷'
    ' nombre (pièges : produit, différence, quotient renversé)'))

H_M2 = ('Le nombre cherché $x$ vérifie $a\\times x=k$ : quelle opération défait la multiplication'
        ' par $a$ ?')
ajouter('M2-methode-antecedent-par-une-fonction-lineaire', modele(
    'Méthode : antécédent par une fonction linéaire', N_LIN, '3-043', 1,
    [choix(r'La fonction $f$ est définie par $f(x)=5x$. On cherche le nombre qui a pour image'
           r' $30$. Que faut-il calculer ?', r'$30\div 5$',
           [r'$30\times 5$', r'$30-5$', 'On ne peut pas le savoir'],
           [r'On cherche $x$ tel que $5x=30$.',
            r'On divise $30$ par $5$. Calculer $30\times 5$ donnerait l\'**image** de $30$.'],
           H_M2),
     choix(r'La fonction $f$ est définie par $f(x)=-3x$. On cherche l\'antécédent de $12$. Que'
           r' faut-il calculer ?', r'$12\div(-3)$',
           [r'$12\times(-3)$', r'$12-(-3)$', 'On ne peut pas le savoir'],
           [r'On cherche $x$ tel que $-3x=12$.',
            r'On divise $12$ par $-3$. Calculer $12\times(-3)$ donnerait l\'**image** de $12$.'],
           H_M2)],
    specs_choix(0, '30 ÷ 5', ['30 × 5', '30 − 5', 'impossible'])
    + specs_choix(1, '12 ÷ (−3)', ['12 × (−3)', '12 − (−3)', 'impossible']),
    'Choisir le calcul d\'un antécédent par f(x) = ax sans le faire : diviser par a (pièges :'
    ' multiplier, c\'est l\'image ; soustraire ; « impossible »)'))

H_P1 = ('Image : on multiplie par le coefficient. Antécédent : on cherche le nombre qui, multiplié'
        ' par le coefficient, donne la valeur.')
M_P1_SOMME = 'Tu as additionné : avec une fonction linéaire, on **multiplie** par le coefficient.'
M_P1_DIV_IMG = 'Tu as divisé : pour une image, on multiplie par le coefficient.'
M_P1_RECOPIE = 'Tu as recopié une donnée : calcule l\'image avec la formule.'
M_P1_IMAGE = 'Tu as calculé une image : ici, on connaît le résultat et on cherche la durée.'
M_P1_DIFF = 'Tu as soustrait : cherche le nombre qui, multiplié par le coefficient, donne la valeur.'
M_P1_INV = 'Tu as divisé dans le mauvais sens : c\'est la valeur qu\'on divise par le coefficient.'
M_P1_VIRG = 'Le prix d\'une page est en euros : attention à la virgule.'
M_P1_PAGES_IMG = 'Tu as calculé une image : ici, on connaît le prix et on cherche le nombre de pages.'
M_P1_CENTIMES = 'Le coefficient est en euros, pas en centimes.'

ENONCE_P1_0 = (r'Un robinet débite ${{d}}$ L d\'eau par minute. Le volume d\'eau écoulé, en litres, est'
               r' une fonction linéaire $V$ de la durée $x$, en minutes : $V(x)={{d}}x$.' + '\n\n'
               r'Quel volume d\'eau s\'écoule en ${{m}}$ minutes ?' + '\n\n$?$ L\n\n'
               r'Combien de minutes faut-il pour remplir une cuve de ${{eval:d*t}}$ L ?'
               + '\n\n$?$ min')
V_P1_0 = var(ENONCE_P1_0,
             [case('{{eval:d*m}}', [erreur('{{eval:d+m}}', M_P1_SOMME, 'Somme'),
                                    erreur('{{eval:d/m}}', M_P1_DIV_IMG, 'Quotient'),
                                    erreur('{{d}}', M_P1_RECOPIE, 'Débit recopié')]),
              case('{{t}}', [erreur('{{eval:d*t*d}}', M_P1_IMAGE, 'Image de la valeur'),
                             erreur('{{eval:d*t-d}}', M_P1_DIFF, 'Différence'),
                             erreur('{{eval:d/(d*t)}}', M_P1_INV, 'Quotient renversé')])],
             [r'$V({{m}})={{d}}\times {{m}}=' + c('{{eval:d*m}}') + r'$ : en ${{m}}$ minutes,'
              r' il s\'écoule ${{eval:d*m}}$ L.',
              r'On cherche $x$ tel que ${{d}}x={{eval:d*t}}$ : $x={{eval:d*t}}\div {{d}}='
              + c('{{t}}') + r'$ minutes.'], H_P1,
             [('d', '8..15'), ('m', '3..9'), ('t', '4..12')], ['t != m'])
ENONCE_P1_1 = (r'Une imprimerie fait payer ${{eval:p/100;d}}$ € la page. Le prix payé, en euros, est'
               r' une fonction linéaire $P$ du nombre $x$ de pages : $P(x)={{eval:p/100;d}}x$.'
               + '\n\n' + r'Combien coûtent ${{n}}$ pages ?' + '\n\n$?$ €\n\n'
               r'Combien de pages peut-on imprimer pour ${{eval:p*q/100;d}}$ € ?' + '\n\n$?$ pages')
V_P1_1 = var(ENONCE_P1_1,
             [case('{{eval:p*n/100;d}}', [erreur('{{eval:p*n}}', M_P1_VIRG, 'Virgule oubliée'),
                                          erreur('{{eval:p/100+n;d}}', M_P1_SOMME, 'Somme'),
                                          erreur('{{n}}', M_P1_RECOPIE, 'Nombre de pages recopié')]),
              case('{{q}}', [erreur('{{eval:p*q*p/10000;d}}', M_P1_PAGES_IMG, 'Image de la valeur'),
                             erreur('{{eval:p*q/100-p/100;d}}', M_P1_DIFF, 'Différence'),
                             erreur('{{eval:q/100;d}}', M_P1_CENTIMES, 'Divisé par le prix en centimes')])],
             [r'$P({{n}})={{eval:p/100;d}}\times {{n}}=' + c('{{eval:p*n/100;d}}') + r'$ € pour'
              r' ${{n}}$ pages.',
              r'On cherche $x$ tel que ${{eval:p/100;d}}x={{eval:p*q/100;d}}$ :'
              r' $x={{eval:p*q/100;d}}\div {{eval:p/100;d}}=' + c('{{q}}') + r'$ pages.'], H_P1,
             [('p', '12|15|20|25'), ('n', '2..6'), ('q', '3..9')], ['q != n'])
V_P1_1['variables'][1]['expression'] = 'eval:10*k'
V_P1_1['variables'].insert(1, {'name': 'k', 'expression': '2..6'})
V_P1_1['variables'][3] = {'name': 'q', 'expression': 'eval:20*j'}
V_P1_1['variables'].insert(3, {'name': 'j', 'expression': '2..5'})
V_P1_1['conditions'] = ['2*j != k']
S_P1 = [spec('v0 : juste', 0, ['48', '7'], 'correct', {'d': 12, 'm': 4, 't': 7}),
        spec('v0 : somme', 0, ['16', '7'], 'incorrect', {'d': 12, 'm': 4, 't': 7}, M_P1_SOMME),
        spec('v0 : quotient', 0, ['3', '7'], 'incorrect', {'d': 12, 'm': 4, 't': 7}, M_P1_DIV_IMG),
        spec('v0 : débit recopié', 0, ['12', '7'], 'incorrect', {'d': 12, 'm': 4, 't': 7},
             M_P1_RECOPIE),
        spec('v0 : image de la valeur', 0, ['48', '1008'], 'incorrect', {'d': 12, 'm': 4, 't': 7},
             M_P1_IMAGE),
        spec('v0 : différence', 0, ['48', '72'], 'incorrect', {'d': 12, 'm': 4, 't': 7}, M_P1_DIFF),
        spec('v0 : quotient renversé', 0, ['48', '\\frac{1}{7}'], 'incorrect',
             {'d': 12, 'm': 4, 't': 7}, M_P1_INV),
        spec('v1 : juste', 1, ['6', '60'], 'correct',
             {'p': 15, 'k': 4, 'n': 40, 'j': 3, 'q': 60}),
        spec('v1 : virgule oubliée', 1, ['600', '60'], 'incorrect',
             {'p': 15, 'k': 4, 'n': 40, 'j': 3, 'q': 60}, M_P1_VIRG),
        spec('v1 : somme', 1, ['40{,}15', '60'], 'incorrect',
             {'p': 15, 'k': 4, 'n': 40, 'j': 3, 'q': 60}, M_P1_SOMME),
        spec('v1 : pages recopiées', 1, ['40', '60'], 'incorrect',
             {'p': 15, 'k': 4, 'n': 40, 'j': 3, 'q': 60}, M_P1_RECOPIE),
        spec('v1 : image de la valeur', 1, ['6', '1{,}35'], 'incorrect',
             {'p': 15, 'k': 4, 'n': 40, 'j': 3, 'q': 60}, M_P1_PAGES_IMG),
        spec('v1 : différence', 1, ['6', '8{,}85'], 'incorrect',
             {'p': 15, 'k': 4, 'n': 40, 'j': 3, 'q': 60}, M_P1_DIFF),
        spec('v1 : divisé par les centimes', 1, ['6', '0{,}6'], 'incorrect',
             {'p': 15, 'k': 4, 'n': 40, 'j': 3, 'q': 60}, M_P1_CENTIMES)]
ajouter('P1-probleme-grandeur-proportionnelle', modele(
    'Problème : une grandeur proportionnelle, image et antécédent', N_LIN, '3-043', 2,
    [V_P1_0, V_P1_1], S_P1,
    'Robinet (V(x) = dx) ou imprimerie (P(x) = 0,15x) : une image puis un antécédent en contexte'
    ' (erreurs : somme, quotient, donnée recopiée ; image de la valeur, différence, quotient'
    ' renversé, virgule)', delay=90))


# =============================================================================================
# C. Représentation graphique (3-041, 3-042, 3-043)
# =============================================================================================

H_C3 = 'La droite d\'une fonction linéaire $f(x)=ax$ passe par les points $(0\\,;\\,0)$ et $(1\\,;\\,a)$.'
ajouter('C3-cours-vrai-faux-droite-d-une-fonction-lineaire', modele(
    'Cours : vrai ou faux sur la droite d\'une fonction linéaire', N_LIN, '3-041', 1,
    [vrai_faux('La droite qui représente une fonction linéaire passe par l\'origine du repère.',
               True, [r'$f(0)=a\times 0=0$ : le point $(0\,;\,0)$ est sur la droite.',
                      r'C\'est l\'origine du repère.'], H_C3),
     vrai_faux(r'La droite qui représente la fonction $f(x)=ax$ passe par le point $(1\,;\,a)$.',
               True, [r'$f(1)=a\times 1=a$ : le point $(1\,;\,a)$ est sur la droite.',
                      r'Avec l\'origine, il suffit pour la tracer.'], H_C3),
     vrai_faux(r'La droite qui représente la fonction $f(x)=-2x$ monte de gauche à droite.',
               False, [r'$f(1)=-2$ : quand $x$ augmente de $1$, $f(x)$ **diminue** de $2$.',
                       r'Le coefficient est négatif : la droite descend de gauche à droite.'],
               H_C3)],
    specs_vf(0, True) + specs_vf(1, True) + specs_vf(2, False),
    'Vrai ou faux : droite par l\'origine (vrai), par (1 ; a) (vrai), f(x) = −2x monte (faux)',
    cours=True))

H_M3 = 'Calcule l\'image d\'un nombre bien choisi : le point $(x\\,;\\,f(x))$ est sur la droite.'


def pt(x, y):
    return r'L\'origine et le point $(' + x + r'\,;\,' + y + ')$'


ajouter('M3-methode-points-pour-tracer', modele(
    'Méthode : quels points pour tracer la droite d\'une fonction linéaire ?', N_LIN, '3-041', 1,
    [choix(r'Pour tracer la droite qui représente la fonction $f(x)=3x$, quels points placer ?',
           pt('1', '3'), [pt('0', '3'), pt('3', '1'), pt('1', '0')],
           [r'La droite passe par l\'origine, car $f(0)=0$.',
            r'$f(1)=3$ : le point $(1\,;\,3)$ est aussi sur la droite. Deux points suffisent.'],
           H_M3),
     choix(r'Pour tracer la droite qui représente la fonction $f(x)=\dfrac{2}{3}x$, quels points'
           r' placer ?', pt('3', '2'), [pt('2', '3'), pt(r'0', r'\dfrac{2}{3}'), pt('1', '2')],
           [r'La droite passe par l\'origine, car $f(0)=0$.',
            r'On choisit $x=3$ pour avoir une image entière : $f(3)=\dfrac{2}{3}\times 3=2$, donc'
            r' le point $(3\,;\,2)$.'], H_M3)],
    specs_choix(0, '(1 ; 3)', ['(0 ; 3)', '(3 ; 1)', '(1 ; 0)'])
    + specs_choix(1, '(3 ; 2)', ['(2 ; 3)', '(0 ; 2/3)', '(1 ; 2)']),
    'Choisir les deux points de la droite de f(x) = 3x, de f(x) = 2/3 x sans tracer (pièges :'
    ' coordonnées inversées, (0 ; a), (1 ; 0))'))

H_M4 = 'Les nombres $x$ se lisent sur l\'axe des abscisses, les images $f(x)$ sur l\'axe des ordonnées.'
ajouter('M4-methode-resoudre-graphiquement', modele(
    'Méthode : résoudre graphiquement avec une fonction linéaire', N_LIN, '3-042', 1,
    [ranger(r'La droite $\mathcal{D}$ représente une fonction linéaire $f$. Pour résoudre'
            r' graphiquement l\'équation $f(x)=6$, range les étapes dans l\'ordre.',
            [r'Repérer $6$ sur l\'axe des ordonnées',
             r'Tracer l\'horizontale qui passe par ce point, jusqu\'à la droite $\mathcal{D}$',
             r'Lire l\'abscisse du point d\'intersection : c\'est la solution'],
            [r'Résoudre $f(x)=6$, c\'est chercher les nombres $x$ dont l\'image est $6$.',
             r'On part de $6$ sur l\'axe des **ordonnées**, on va horizontalement jusqu\'à la'
             r' droite, et on lit l\'**abscisse** du point.'], H_M4),
     choix(r'La droite $\mathcal{D}$ représente une fonction linéaire $f$. Pour résoudre'
           r' graphiquement l\'inéquation $f(x)\leqslant 6$, que faut-il lire ?',
           r'Les abscisses des points de $\mathcal{D}$ situés sous la droite horizontale $y=6$'
           r' ou sur elle',
           [r'Les abscisses des points de $\mathcal{D}$ situés au-dessus de la droite'
            r' horizontale $y=6$',
            r'Les ordonnées des points de $\mathcal{D}$ situés sous la droite horizontale $y=6$',
            r'Seulement l\'abscisse du point où $\mathcal{D}$ coupe la droite horizontale $y=6$'],
           [r'Les solutions sont les nombres $x$ dont l\'image $f(x)$ est inférieure ou égale à'
            r' $6$.',
            r'Ce sont les abscisses des points de $\mathcal{D}$ situés sous l\'horizontale $y=6$,'
            r' ou sur elle (« $\leqslant$ » : le point d\'intersection compte).'], H_M4)],
    specs_choix(1, 'sous l\'horizontale, abscisses', ['au-dessus', 'ordonnées',
                                                       'intersection seule']),
    'Résoudre graphiquement sans lire : f(x) = 6, trois étapes à ranger ; f(x) ⩽ 6, quoi lire'
    ' (pièges : au-dessus, ordonnées, intersection seule)'))

H_T1 = ('La droite passe par l\'origine. Pour un second point, choisis $x$ pour que $f(x)$ soit'
        ' entier.')


def courbe_tracer(expr):
    return ('```courbe\nx: -5 ; 5\ny: -5 ; 5\ngrille: 1 ; 1\ntracer: y = ' + expr + '\n'
            'taille: moyenne\ndescription: Repère gradué de 1 en 1, de −5 à 5 sur les deux axes.'
            '\n```')


def courbe_corr(expr, points):
    return ('```courbe\nx: -5 ; 5\ny: -5 ; 5\ngrille: 1 ; 1\nf(x) = ' + expr
            + '   bleu   nom=\\mathcal{C}_f\npoints: ' + points + '\ntaille: moyenne\n'
            'description: Droite représentant f, qui passe par l\'origine O et par le point A.\n```')


V_T1 = [
    var(r'On considère la fonction linéaire $f$ définie par $f(x)={{a}}x$.' + '\n\n'
        'Trace la droite qui représente $f$ : place deux de ses points.\n\n'
        + courbe_tracer('({{a}})*x'),
        [],
        [r'La droite d\'une fonction linéaire passe par l\'origine $O(0\,;\,0)$.',
         courbe_corr('({{a}})*x', 'O(0 ; 0), A(1 ; {{a}})'),
         r'$f(1)={{a}}$ donne le point $A(1\,;\,{{a}})$.'], H_T1,
        [('a', '2|3|-1|-2|-3')]),
    var(r'On considère la fonction linéaire $f$ définie par $f(x)={{if:n<0|-}}\dfrac{'
        r' {{eval:abs(n)}} }{ {{q}} }x$.' + '\n\n'
        'Trace la droite qui représente $f$ : place deux de ses points.\n\n'
        + courbe_tracer('({{n}})/({{q}})*x'),
        [],
        [r'La droite d\'une fonction linéaire passe par l\'origine $O(0\,;\,0)$.',
         courbe_corr('({{n}})/({{q}})*x', 'O(0 ; 0), A({{q}} ; {{n}})'),
         r'Avec $x={{q}}$, l\'image est entière : $f({{q}})={{n}}$, d\'où le point'
         r' $A({{q}}\,;\,{{n}})$.'], H_T1,
        [('n', '1..3;±'), ('q', '2|3')], ['gcd(abs(n), q) == 1'])]
S_T1 = [spec('v0 : O et (1 ; 2)', 0, '0;0/1;2', 'correct', {'a': 2}),
        spec('v0 : (−1 ; −2) et (2 ; 4)', 0, '-1;-2/2;4', 'correct', {'a': 2}),
        spec('v0 : coordonnées inversées (pente 1/2)', 0, '0;0/2;1', 'incorrect', {'a': 2}),
        spec('v0 : signe de a', 0, '0;0/1;-2', 'incorrect', {'a': 2}),
        spec('v0 : droite qui ne passe pas par O', 0, '0;2/1;4', 'incorrect', {'a': 2}),
        spec('v1 : O et (3 ; −2)', 1, '0;0/3;-2', 'correct', {'n': -2, 'q': 3}),
        spec('v1 : pente renversée', 1, '0;0/2;-3', 'incorrect', {'n': -2, 'q': 3}),
        spec('v1 : signe de a', 1, '0;0/3;2', 'incorrect', {'n': -2, 'q': 3})]
ajouter('T1-tracer-la-droite-d-une-fonction-lineaire', modele(
    'Tracer la droite d\'une fonction linéaire', N_LIN, '3-041', 1, V_T1, S_T1,
    'Placer deux points de la droite de f(x) = ax, a entier (2, 3, −1, −2, −3) ou fraction'
    ' (±1/2, ±1/3, ±2/3, ±3/2)', delay=60))

H_A1 = ('Pars de l\'origine, avance de $1$ (ou de plusieurs carreaux) vers la droite et compte'
        ' de combien la droite monte ou descend.')
M_A1_INV = 'Tu as renversé le rapport : c\'est le déplacement vertical divisé par le déplacement horizontal.'
M_A1_SIGNE = 'Regarde le sens de la droite : elle {{if:a>0|monte|descend}} de gauche à droite.'
M_A1_SIGNE_F = 'Regarde le sens de la droite : elle {{if:n>0|monte|descend}} de gauche à droite.'
M_A1_DEUX = 'Tu as lu l\'image de $2$ : le coefficient est l\'image de $1$.'
M_A1_NUM = 'Tu as lu le déplacement vertical seulement : divise-le par le déplacement horizontal.'


def courbe_lire(expr, ymin, ymax, points=''):
    return ('```courbe\nx: -5 ; 5\ny: ' + ymin + ' ; ' + ymax + '\ngrille: 1 ; 1\nf(x) = ' + expr
            + '   bleu   nom=\\mathcal{D}\n' + points + 'taille: moyenne\n'
            'description: Droite D passant par l\'origine, représentant une fonction linéaire f.\n```')


V_A1 = [
    var(r'La droite $\mathcal{D}$ ci-dessous représente une fonction linéaire $f$.' + '\n\n'
        + courbe_lire('({{a}})*x', '{{eval:-3*abs(a)-1}}', '{{eval:3*abs(a)+1}}') + '\n\n'
        r'Quel est le coefficient de $f$ ?' + '\n\n$a=?$',
        [case('{{a}}', [erreur('{{eval:1/a}}', M_A1_INV, 'Rapport renversé'),
                        erreur('{{eval:-a}}', M_A1_SIGNE, 'Signe'),
                        erreur('{{eval:2*a}}', M_A1_DEUX, 'Image de 2')])],
        [r'La droite passe par l\'origine et par le point $(1\,;\,{{a}})$.',
         r'$f(1)={{a}}$, donc le coefficient est $a=' + c('{{a}}') + r'$.'], H_A1,
        [('a', '2..3;±')]),
    var(r'La droite $\mathcal{D}$ ci-dessous représente une fonction linéaire $f$. Le point $A$'
        r' est sur $\mathcal{D}$.' + '\n\n'
        + courbe_lire('({{n}})/({{q}})*x', '-4', '4', 'points: A({{q}} ; {{n}})\n') + '\n\n'
        r'Quel est le coefficient de $f$ ?' + '\n\n$a=?$',
        [case('{{eval:n/q}}', [erreur('{{eval:q/n}}', M_A1_INV, 'Rapport renversé'),
                               erreur('{{eval:-n/q}}', M_A1_SIGNE_F, 'Signe'),
                               erreur('{{n}}', M_A1_NUM, 'Déplacement vertical seul')])],
        [r'De l\'origine à $A({{q}}\,;\,{{n}})$ : on avance de ${{q}}$ et on {{if:n>0|monte|'
         r'descend}} de ${{eval:abs(n)}}$.',
         r'Le coefficient est $a=\dfrac{ {{n}} }{ {{q}} }=' + c('{{eval:n/q}}') + r'$.'], H_A1,
        [('n', '1..3;±'), ('q', '2|3')], ['gcd(abs(n), q) == 1'])]
S_A1 = [spec('v0 : a = −3', 0, '-3', 'correct', {'a': -3}),
        spec('v0 : renversé', 0, '-\\frac{1}{3}', 'incorrect', {'a': -3}, M_A1_INV),
        spec('v0 : signe', 0, '3', 'incorrect', {'a': -3},
             'Regarde le sens de la droite : elle descend de gauche à droite.'),
        spec('v0 : image de 2', 0, '-6', 'incorrect', {'a': -3}, M_A1_DEUX),
        spec('v1 : a = 2/3', 1, '\\frac{2}{3}', 'correct', {'n': 2, 'q': 3}),
        spec('v1 : renversé', 1, '\\frac{3}{2}', 'incorrect', {'n': 2, 'q': 3}, M_A1_INV),
        spec('v1 : signe', 1, '-\\frac{2}{3}', 'incorrect', {'n': 2, 'q': 3},
             'Regarde le sens de la droite : elle monte de gauche à droite.'),
        spec('v1 : vertical seul', 1, '2', 'incorrect', {'n': 2, 'q': 3}, M_A1_NUM)]
ajouter('A1-lire-le-coefficient-d-une-fonction-lineaire', modele(
    'Lire le coefficient d\'une fonction linéaire sur sa droite', N_LIN, '3-043', 1, V_A1, S_A1,
    'Lire a sur la droite de f(x) = ax : entier (±2, ±3), fraction (±1/2, ±1/3, ±2/3, ±3/2)'
    ' avec un point marqué (erreurs : rapport renversé, signe, image de 2, numérateur seul)',
    delay=45))


# =============================================================================================
# D. Pour aller plus loin · fausse position (3-043)
# =============================================================================================

H_F1 = ('« Augmenter de son quart » revient à multiplier par un même nombre : le résultat est'
        ' proportionnel au nombre de départ.')
M_F1_PART = 'C\'est seulement la part ajoutée : il faut ajouter l\'essai et sa part.'
M_F1_ESSAI = 'C\'est l\'essai lui-même : augmente-le de sa part.'
M_F1_DOUBLE = 'Tu as ajouté l\'essai à lui-même : on ajoute seulement sa part.'
M_F1_DIFF = 'Tu as soustrait : cherche par quel nombre multiplier le résultat de l\'essai.'
M_F1_PROD = 'Tu as multiplié : cherche par quel nombre multiplier le résultat de l\'essai.'
M_F1_TOTAL = 'Tu as recopié le résultat voulu : divise-le par le résultat de l\'essai.'
M_F1_RES = 'Le facteur s\'applique à l\'**essai**, pas au résultat de l\'essai.'
M_F1_SOMME = 'Tu as additionné : la proportionnalité demande de multiplier l\'essai par le facteur.'
M_F1_FACT = 'C\'est le facteur : multiplie l\'essai par ce facteur.'


def f1(part, essai, k_nom='k'):
    res = essai + 1
    tot = '{{eval:' + str(res) + '*k}}'
    enonce = (r'Un nombre augmenté de son ' + part + r' donne $' + tot + r'$. Quel est ce nombre ?'
              + '\n\n' + r'On utilise la **méthode de fausse position**. On essaie avec $' + str(essai)
              + r'$, dont le ' + part + r' est $1$.' + '\n\n'
              r'$' + str(essai) + r'$ augmenté de son ' + part + r' donne $?$.' + '\n\n'
              r'Le résultat voulu est $' + tot + r'=?\times ' + str(res) + r'$.' + '\n\n'
              r'Le nombre cherché est donc $?$.')
    blanks = [case(str(res), [erreur('1', M_F1_PART, 'Part seule'),
                              erreur(str(essai), M_F1_ESSAI, 'Essai recopié'),
                              erreur(str(2 * essai), M_F1_DOUBLE, 'Essai doublé')]),
              case('{{k}}', [erreur('{{eval:' + str(res) + '*k-' + str(res) + '}}', M_F1_DIFF,
                                    'Différence'),
                             erreur('{{eval:' + str(res * res) + '*k}}', M_F1_PROD, 'Produit'),
                             erreur(tot, M_F1_TOTAL, 'Résultat recopié')]),
              case('{{eval:' + str(essai) + '*k}}',
                   [erreur(tot, M_F1_RES, 'Facteur appliqué au résultat de l\'essai'),
                    erreur('{{eval:k+' + str(essai) + '}}', M_F1_SOMME, 'Somme'),
                    erreur('{{k}}', M_F1_FACT, 'Facteur recopié')])]
    steps = [r'$' + str(essai) + '+1=' + str(res) + r'$ : l\'essai donne $' + str(res) + '$.',
             r'Le résultat voulu, $' + tot + r'$, est $' + c('{{k}}') + r'$ fois plus grand :'
             r' $' + tot + '={{k}}\\times ' + str(res) + '$.',
             r'Tout est proportionnel : le nombre cherché est $' + c('{{k}}') + r'$ fois l\'essai,'
             r' soit ${{k}}\times ' + str(essai) + '=' + c('{{eval:' + str(essai) + '*k}}') + '$.',
             r'Vérification : $' + '{{eval:' + str(essai) + '*k}}' + r'$ augmenté de son ' + part
             + r', ${{k}}$, donne bien $' + tot + '$.']
    return var(enonce, blanks, steps, H_F1, [('k', '3..12')])


V_F1 = [f1('quart', 4), f1('tiers', 3)]
S_F1 = [spec('v0 : juste', 0, ['5', '7', '28'], 'correct', {'k': 7}),
        spec('v0 : part seule', 0, ['1', '7', '28'], 'incorrect', {'k': 7}, M_F1_PART),
        spec('v0 : essai doublé', 0, ['8', '7', '28'], 'incorrect', {'k': 7}, M_F1_DOUBLE),
        spec('v0 : différence', 0, ['5', '30', '28'], 'incorrect', {'k': 7}, M_F1_DIFF),
        spec('v0 : produit', 0, ['5', '175', '28'], 'incorrect', {'k': 7}, M_F1_PROD),
        spec('v0 : résultat recopié', 0, ['5', '35', '28'], 'incorrect', {'k': 7}, M_F1_TOTAL),
        spec('v0 : facteur sur le résultat', 0, ['5', '7', '35'], 'incorrect', {'k': 7}, M_F1_RES),
        spec('v0 : somme', 0, ['5', '7', '11'], 'incorrect', {'k': 7}, M_F1_SOMME),
        spec('v0 : facteur recopié', 0, ['5', '7', '7'], 'incorrect', {'k': 7}, M_F1_FACT),
        spec('v1 : juste', 1, ['4', '5', '15'], 'correct', {'k': 5}),
        spec('v1 : essai recopié', 1, ['3', '5', '15'], 'incorrect', {'k': 5}, M_F1_ESSAI),
        spec('v1 : facteur sur le résultat', 1, ['4', '5', '20'], 'incorrect', {'k': 5}, M_F1_RES)]
ajouter('F1-probleme-fausse-position', modele(
    'Problème : la méthode de fausse position', N_LIN, '3-043', 3, V_F1, S_F1,
    'Fausse position (prolongement du BO) : un nombre augmenté de son quart (tiers) donne 5k (4k) ;'
    ' essai 4 (3), facteur k, nombre 4k (3k)', delay=120))


# =============================================================================================
# E. Pourcentages · Cours et Méthode (3-036, 3-063)
# =============================================================================================

ajouter('C4-cours-carte-augmenter-diminuer-pourcentage', modele(
    'Cours : augmenter ou diminuer de t %', N_POUR, '3-036', 1,
    [carte_v('Comment **augmenter** ou **diminuer** une quantité de $t~\\%$ ?',
             [r'**Augmenter** de $t~\%$, c\'est ajouter $t~\%$ de la quantité, ou la **multiplier'
              r' par** $1+\dfrac{t}{100}$.',
              r'**Diminuer** de $t~\%$, c\'est retrancher $t~\%$ de la quantité, ou la **multiplier'
              r' par** $1-\dfrac{t}{100}$.',
              r'Exemple : $120$ € augmenté de $20~\%$ : $120+24=144$, et $120\times 1{,}2=144$.'
              r' Diminué de $20~\%$ : $120-24=96$, et $120\times 0{,}8=96$.',
              r'Ce nombre est le **coefficient multiplicateur** : plus grand que $1$, c\'est une'
              r' hausse ; plus petit que $1$, une baisse.',
              r'Augmenter de $t~\%$, c\'est appliquer la fonction linéaire'
              r' $x\mapsto\left(1+\dfrac{t}{100}\right)x$.'],
             'Un pourcentage d\'évolution se traduit par une multiplication.')],
    [], 'Carte de cours : augmenter ou diminuer de t %, coefficient multiplicateur 1 ± t/100,'
    ' exemple 120 € ± 20 %, lien avec la fonction linéaire', cours=True, carte=True))

H_C5 = ('Coefficient $1+\\dfrac{t}{100}$ pour une hausse de $t~\\%$, $1-\\dfrac{t}{100}$ pour une'
        ' baisse.')
ajouter('C5-cours-vrai-faux-coefficient-multiplicateur', modele(
    'Cours : vrai ou faux sur le coefficient multiplicateur (3e)', N_POUR, '3-063', 1,
    [vrai_faux(r'Multiplier une quantité par $0{,}8$, c\'est la diminuer de $80~\%$.', False,
               [r'$0{,}8=1-0{,}2=1-\dfrac{20}{100}$.',
                r'Multiplier par $0{,}8$, c\'est diminuer de $20~\%$.'], H_C5),
     vrai_faux(r'Multiplier une quantité par $1{,}05$, c\'est l\'augmenter de $5~\%$.', True,
               [r'$1{,}05=1+\dfrac{5}{100}$.',
                r'C\'est bien une hausse de $5~\%$.'], H_C5),
     vrai_faux(r'Augmenter une quantité de $100~\%$, c\'est la doubler.', True,
               [r'Le coefficient est $1+\dfrac{100}{100}=2$.',
                r'On multiplie par $2$ : on double.'], H_C5),
     vrai_faux(r'Multiplier une quantité par $1{,}5$, c\'est l\'augmenter de $1{,}5~\%$.', False,
               [r'$1{,}5=1+0{,}5=1+\dfrac{50}{100}$.',
                r'Multiplier par $1{,}5$, c\'est augmenter de $50~\%$.'], H_C5)],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True) + specs_vf(3, False),
    'Vrai ou faux : × 0,8 = −80 % (faux), × 1,05 = +5 % (vrai), +100 % = doubler (vrai),'
    ' × 1,5 = +1,5 % (faux)', cours=True))

H_M5 = 'Le coefficient multiplicateur d\'une évolution de $t~\\%$ est $1+\\dfrac{t}{100}$ ou $1-\\dfrac{t}{100}$.'
ajouter('M5-methode-pourcentage-quel-calcul', modele(
    'Méthode : évolution en pourcentage, quel calcul ? (3e)', N_POUR, '3-036', 1,
    [choix(r'Le prix d\'un article augmente de $15~\%$. Pour obtenir le nouveau prix, que faut-il'
           r' faire ?', r'Multiplier l\'ancien prix par $1{,}15$',
           [r'Multiplier l\'ancien prix par $0{,}15$', r'Ajouter $15$ à l\'ancien prix',
            r'Multiplier l\'ancien prix par $15$'],
           [r'Augmenter de $15~\%$, c\'est multiplier par $1+\dfrac{15}{100}=1{,}15$.',
            r'Multiplier par $0{,}15$ donnerait seulement le montant de la hausse.'], H_M5),
     choix(r'Le prix d\'un article baisse de $15~\%$. Pour obtenir le nouveau prix, que faut-il'
           r' faire ?', r'Multiplier l\'ancien prix par $0{,}85$',
           [r'Multiplier l\'ancien prix par $0{,}15$', r'Multiplier l\'ancien prix par $1{,}15$',
            r'Retrancher $15$ de l\'ancien prix'],
           [r'Diminuer de $15~\%$, c\'est multiplier par $1-\dfrac{15}{100}=0{,}85$.',
            r'Multiplier par $0{,}15$ donnerait seulement le montant de la baisse.'], H_M5),
     choix(r'Le prix d\'un article passe de $80$ € à $92$ €. Pour trouver de quel pourcentage il a'
           r' augmenté, que faut-il faire ?',
           r'Calculer $92\div 80=1{,}15$ : le prix a augmenté de $15~\%$',
           [r'Calculer $92-80=12$ : le prix a augmenté de $12~\%$',
            r'Calculer $80\div 92$ : c\'est le pourcentage cherché',
            r'Le prix a augmenté de $92~\%$'],
           [r'Le coefficient multiplicateur est $92\div 80=1{,}15=1+\dfrac{15}{100}$.',
            r'La hausse est de $15~\%$. L\'écart $12$ € est un montant, pas un pourcentage.'],
           H_M5)],
    specs_choix(0, '× 1,15', ['× 0,15', '+ 15', '× 15'])
    + specs_choix(1, '× 0,85', ['× 0,15', '× 1,15', '− 15'])
    + specs_choix(2, '92 ÷ 80', ['écart 12 %', '80 ÷ 92', '92 %']),
    'Choisir le calcul d\'une évolution sans le faire : hausse × 1,15, baisse × 0,85, taux par'
    ' 92 ÷ 80 (pièges : × 0,15, + 15, écart pris pour un pourcentage)'))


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
