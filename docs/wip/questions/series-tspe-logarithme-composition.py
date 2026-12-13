# Découpage et composition des séries de « Ramener l'immense à l'échelle humaine : la fonction logarithme » (Tle spé)
# m = (id8, quantité) ou (id8, quantité, [variations retenues, numérotées depuis 0]) ;
# « ecrire » = modèles à écrire (N1…N3, phase 0 du lot) ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# t = 'Bilan' : un exemplaire de chaque modèle évaluable des séries de la partie (ni carte, ni algorithme,
# ni démonstration, ni « Pour aller plus loin »), plus une question de chaque neuf évaluable.
# t = 'Préparation' : section « Préparation ».
# Base : la composition de Tle comp. (series-tcomp-logarithme-composition.py), dont les 15 modèles neufs (T_COMP)
# servent ici avec niveauxAcceptes ["T_COMP"].
import json
import sys

P1, P2, P3 = 'La fonction logarithme', 'Calculer avec ln', 'Dériver et étudier'
S = [
 # --- Partie 1 : La fonction logarithme --------------------------------------------------------------------
 dict(p=P1, g='Définition de ln', r="réciproque de l'exponentielle", t='Cours',
  m=[('76ff70eb', 1), ('b52763c5', 1, [2]), ('ff945873', 3)], ecrire=[],
  note="5 questions : la carte (ln réciproque de exp, ln 1, ln e, domaine), « la réciproque de exp est ln », puis ln x = a ⟺ x = eᵃ, ln 1, ln e, ensemble de définition."),
 dict(p=P1, g='Définition de ln', r="réciproque de l'exponentielle", t='Applications',
  m=[('1a57c0a4', 5), ('66f033c1', 1, [0]), ('a6e58402', 5)], ecrire=[],
  note="11 questions : ln(eᵏ), e^(ln k), e^(n ln b), ln(1/eᵏ), e^(−ln k) ; eˣ = b donne x = ln b ; ensemble de définition de ln(ax + b), ln(trinôme), ln(quotient), ln((x − r)²), ln(x² + c) (a6e58402, Tle spé). Une de plus que la dizaine : l'ensemble de définition est propre à la spé et chaque variation a son piège (signe du trinôme, carré nul en r)."),
 dict(p=P1, g='Courbe de ln', r='courbe', t='Cours',
  m=[('b9d07c7b', 1), ('9ad36217', 2), ('74b103a8', 1), ('86c59a05', 2, [0, 3])], ecrire=[],
  note="6 questions : la carte, symétrie avec exp par rapport à y = x, reconnaître la courbe, sens de variation."),
 dict(p=P1, g='Courbe de ln', r='courbe', t='Applications',
  m=[('86c59a05', 2, [1, 2]), ('04f3fc54', 1, [1])], ecrire=[],
  note="3 questions : comparer ln a et ln b, signe de ln a, nombre de solutions de ln x = k sur la courbe. Courte : rien d'autre à y vérifier."),
 dict(p=P1, g='Limites de ln', r='limites usuelles', t='Cours',
  m=[('0631932e', 1), ('e49adb14', 4, [0, 1, 2, 3])], ecrire=[],
  note="5 questions : la carte, limites en +∞ et en 0, « en −∞ n'a pas de sens », asymptote lue sur la courbe."),
 dict(p=P1, g='Limites de ln', r='limites usuelles', t='Applications',
  m=[('e49adb14', 1, [4]), ('a6b6db45', 1), ('99326dee', 6)], ecrire=[],
  note="8 questions, opérations et composition, sans forme indéterminée : a + b ln x, ln x + axⁿ, axⁿ ln x en +∞, a ln x / xⁿ en 0, ln(axⁿ + k), ln(k + a/xⁿ) (99326dee en entier : la composition est au programme de spé)."),
 dict(p=P1, g='Croissances comparées', r='croissances comparées', t='Cours',
  m=[], ecrire=[
  "N1 Carte : croissances comparées de ln et des puissances — lim ln x / xⁿ = 0 en +∞, lim xⁿ ln x = 0 en 0 (x > 0) ; « la puissance l'emporte » ; exemple ln x − x en +∞ — TSPE-443",
  "N2 Cours : limite par croissances comparées (choix simple, 4 var. : ln x / x en +∞, x ln x en 0, x / ln x en +∞, x² ln x en 0 ; pièges : forme indéterminée, 1, −∞) ×3 — TSPE-443"],
  note="4 questions. Aucune carte ni question de cours sur ln (6c0ffedf, e7e9472d : exponentielle, ch. 3)."),
 dict(p=P1, g='Croissances comparées', r='croissances comparées', t='Méthodes',
  m=[], ecrire=[
  "N3 Méthode : limite avec ln, quel outil ? (choix simple, 4 var. : ln x + x² en +∞ → opérations ; ln x − x en +∞ → factoriser par x, puis croissance comparée ; x ln x en 0 → croissance comparée ; ln(x² + 1) en +∞ → composition) ×3 — TSPE-443"],
  note="3 questions. Aucune méthode aujourd'hui."),
 dict(p=P1, g='Croissances comparées', r='croissances comparées', t='Applications',
  m=[('2cef3442', 4)], ecrire=[],
  note="4 questions : k ln x / xⁿ en +∞, k xⁿ ln x en 0, axⁿ / ln x en +∞, ln x − bxⁿ en +∞."),
 dict(p=P1, g='Croissances comparées', r='croissances comparées', t='Démonstrations',
  m=[('f68e6a98', 4)], ecrire=[],
  note="4 questions : la démonstration du BO, limite en 0 de x ln x (X = ln x, Xeˣ en −∞)."),
 dict(p=P1, g=None, r='Fonctions', t='Bilan', m='BILAN', ecrire=[]),

 # --- Partie 2 : Calculer avec ln --------------------------------------------------------------------------
 dict(p=P2, g='Propriétés algébriques', r='propriétés algébriques', t='Cours',
  m=[('353b4748', 1), ('7c8b341b', 5)], ecrire=[],
  note="6 questions : la carte, puis les cinq formules parmi les erreurs typiques."),
 dict(p=P2, g='Propriétés algébriques', r='propriétés algébriques', t='Méthodes',
  m=[('d895cd63', 3)], ecrire=[],
  note="3 questions : quelle propriété pour transformer cette écriture."),
 dict(p=P2, g='Propriétés algébriques', r='propriétés algébriques', t='Applications',
  m=[('ffd5c051', 7), ('560effd0', 3)], ecrire=[],
  note="10 questions : écrire en fonction de ln 2 et ln 3, regrouper, ln(1/aⁿ), ln √a, quotients ; et transformer une écriture exponentielle (factoriser par eᵏˣ, diviser par eˣ, (eˣ ± e⁻ˣ)²), le pendant exp de la même capacité (TSPE-626)."),
 dict(p=P2, g='Équations et inéquations', r='équations et inéquations', t='Méthodes',
  m=[('6db86c85', 2), ('80c48f6c', 3), ('043436d5', 2, [0, 1])], ecrire=[],
  note="7 questions : ranger les étapes de ln u = ln v et e^(ax + b) = k ; ln ou exp, le sens change-t-il ; raisonner par équivalence (P ⟺ Q ?, l'étape qui n'est pas une équivalence) — TSPE-303, que la répartition range ici ; sa variation sur les suites (v2) écartée."),
 dict(p=P2, g='Équations et inéquations', r='équations et inéquations', t='Applications',
  m=[('d3301f2d', 5, [0, 1, 2, 3, 5]), ('66f033c1', 1, [1]), ('14036c68', 5)], ecrire=[],
  note="11 questions, deux points du BO (équations, inéquations) : ln x = a, ln(ax + b) = c, 2 ln x = ln a, e^(ax) = b, ln u = ln v (avec ∅), e^(ax + b) = k ; ln x < a, ln x ⩾ a, ln(ax + b) ⩽ 0, e^(±ax) < b. f0a6ec4e (eˣ > b) doublon de 14036c68 v3 et v4."),
 dict(p=P2, g='Équations et inéquations', r='équations et inéquations', t='Problèmes',
  m=[('28ede1b8', 3), ('28359b03', 3)], ecrire=[],
  note="6 questions (TSPE-447) : demi-vie, doublement ; durée avant de passer un seuil (concentration, refroidissement, population)."),
 dict(p=P2, g='Seuils', r='Logarithmes', t='Méthodes',
  m=[('a9e704c1', 2)], ecrire=[],
  note="2 questions : plus petit n tel que qⁿ passe un seuil, étapes (0 < q < 1, q > 1)."),
 dict(p=P2, g='Seuils', r='Logarithmes', t='Applications',
  m=[('f1963ef2', 4)], ecrire=[],
  note="4 questions : qⁿ < 10⁻ᵗ, capital qui double, seuil d'une suite arithmético-géométrique. Le ch. 1 cherchait les seuils au tableau de valeurs ou par algorithme : ici par le calcul."),
 dict(p=P2, g='Seuils', r='Logarithmes', t='Problèmes',
  m=[('4f1e938f', 3)], ecrire=[],
  note="3 questions : dépréciation d'une voiture, population qui baisse, médicament éliminé. 4ee9a359 (seuil par la loi binomiale, pris en Tle comp.) écarté : la binomiale est au ch. 9."),
 dict(p=P2, g='Calculer un logarithme', r='propriétés algébriques', t='Algorithmes',
  m=[('f455700a', 3), ('a1d2cb60', 3)], ecrire=[],
  note="6 questions, l'exemple d'algorithme du BO : Briggs (faire tourner, compléter, la propriété utilisée, puis écrire). Brouncker (baf6dc34, 4f95bcc7) écarté : en Tle spé il est rangé avec la méthode des rectangles (TSPE-500, ch. 13)."),
 dict(p=P2, g=None, r='Logarithmes', t='Bilan', m='BILAN', ecrire=[]),

 # --- Partie 3 : Dériver et étudier ------------------------------------------------------------------------
 dict(p=P3, g='Dérivée de ln', r='dérivée', t='Cours',
  m=[('029e053c', 1), ('9de80159', 2)], ecrire=[],
  note="3 questions : la carte (ln′ = 1/x, (ln u)′ = u′/u), ln′(x) = 1/x dans les deux sens."),
 dict(p=P3, g='Dérivée de ln', r='dérivée', t='Applications',
  m=[('723779c8', 4)], ecrire=[],
  note="4 questions : a ln x + bx + c, x ln x, ln x / x, (ln x)²."),
 dict(p=P3, g='Dérivée de ln', r='dérivée', t='Démonstrations',
  m=[('2d8d1efd', 4)], ecrire=[],
  note="4 questions : la démonstration du BO (dérivée de ln, dérivabilité admise)."),
 dict(p=P3, g='Dérivée de ln u', r='fonctions composées', t='Méthodes',
  m=[('00290647', 3)], ecrire=[],
  note="3 questions : quelle formule pour dériver (ln u, produit, quotient, u²)."),
 dict(p=P3, g='Dérivée de ln u', r='fonctions composées', t='Applications',
  m=[('ae42147e', 5), ('50feeefd', 3, [1, 2, 7, 8])], ecrire=[],
  note="8 questions : ln(ax + b), ln(x² + c), ln(x² + bx + c), ln(eˣ + a), domaine de ln(ax + b) ; ln(xⁿ) (50feeefd : variations en ln seulement ; les autres sont au ch. 5). Pas de démonstration : celle de (ln u)′ n'est pas au BO de spé."),
 dict(p=P3, g='Étudier une fonction avec ln', r='Logarithmes', t='Méthodes',
  m=[('447167a7', 2)], ecrire=[],
  note="2 questions : variations d'une fonction avec ln, étapes à ranger."),
 dict(p=P3, g='Étudier une fonction avec ln', r='Logarithmes', t='Applications',
  m=[('7f13ca89', 5), ('2491dd75', 1, [3])], ecrire=[],
  note="6 questions : intervalle de croissance de x − a ln x, a ln x − bx, x ln x − ax, tableau complet ; nombre de solutions de x − a ln x = k (TVI, ch. 6)."),
 dict(p=P3, g='Étudier une fonction avec ln', r='Logarithmes', t='Problèmes',
  m=[('58845f60', 3)], ecrire=[],
  note="3 questions : optimiser un bénéfice, un coût moyen, un rendement avec ln."),
 dict(p=P3, g=None, r='Fonctions', t='Bilan', m='BILAN', ecrire=[]),
 dict(p=P3, g='Pour aller plus loin', r='Logarithmes', t='Problèmes',
  m=[('97309b20', 4), ('8a28feb1', 4)], ecrire=[],
  note="8 questions, les deux approfondissements du BO, hors bilan : x ↦ xᵃ = e^(a ln x) (valeur, dérivée, variations, x^(1/2) = √x) ; limite de (1 + x/n)ⁿ (n ln(1 + x/n), ln(1 + h)/h → 1, étapes)."),

 # --- Préparation -------------------------------------------------------------------------------------
 dict(p='Préparation', g="Calculer et résoudre avec l'exponentielle", r=None, t='Préparation',
  m=[('c24d21e1', 1), ('e6b429b4', 1), ('6137a555', 1), ('49e4a5eb', 1), ('d4c6df76', 1),
     ('6fe11613', 1), ('7179a3b5', 1), ('6a5e58da', 1)], ecrire=[],
  note="8 questions de 1re spé : eᵃ⁺ᵇ, produit et quotient d'exponentielles, sens de variation, comparer, eᵘ = eᶜ, eᵘ = eᵛ, eᵘ < eᶜ — ce que ln « renverse ». Distincte de la Préparation du ch. 3 (courbe, signe, e⁻ˣ, croissance selon k)."),
]

ECARTES = {
    'f0a6ec4e': 'eˣ > b, e⁻ˣ ⩾ k : doublon de 14036c68 v3 et v4',
    'd3301f2d#4': '(eˣ)ᵘ = eᵛ : sans ln',
    '043436d5#2': 'équivalence sur les suites : ch. 1',
    '50feeefd#0,3,4,5,6': 'eᵘ, u², (ax + b)eᵐˣ : ch. 5',
    '4ee9a359': 'seuil par la loi binomiale : ch. 9',
    'baf6dc34': 'Brouncker : TSPE-500, ch. 13',
    '4f95bcc7': 'Brouncker : TSPE-500, ch. 13',
    '8d478fb8': 'démonstration de ln(ab) : Tle comp. seule, hors BO de spé',
    '2fdb4844': 'démonstration de ln(1/a) : Tle comp. seule, hors BO de spé',
    '9b1aab7c': 'démonstration de (ln u)′ : Tle comp. seule, hors BO de spé',
    '6c0ffedf': 'croissances comparées de exp : ch. 3',
    'e7e9472d': 'croissances comparées de exp : ch. 3',
    'b97dabe1': 'croissances comparées de exp : ch. 3',
    'c8571d78': 'démonstration, exp : ch. 3',
    '2a86b496': 'démonstration, exp : ch. 3',
    '96b59ee9': 'valeurs approchées en Python : ch. 1',
    '4c1a5c19': 'valeurs approchées en Python, Tle comp.',
    '17f35a67': 'ajustement par z = ln y : Tle comp.',
    'ba9f0b21': 'tableau de variation sans ln, Tle comp.',
    '04f3fc54#0,2-5': 'allure des autres courbes de référence',
    '2491dd75#0-2,4': 'TVI : ch. 6',
    'b52763c5#0,1,3-5': 'réciproque : Tle comp. ch. 2',
    '52b884ee': 'logarithme décimal : Tle techno',
    '10bd7075': 'logarithme décimal : Tle techno',
    'becf24bc': 'logarithme décimal : Tle techno',
    '9834f4cd': 'logarithme décimal : Tle techno',
    'ceeba3f8': 'logarithme décimal : Tle techno',
    '22bbd82a': 'logarithme décimal : Tle techno',
    'dc269779': 'logarithme décimal : Tle techno',
    'fa2ade8a': 'logarithme décimal : Tle techno',
    'af24839d': 'logarithme décimal : Tle techno',
}

# Modèles non évaluables (cartes) : hors bilan
CARTES = {'76ff70eb', 'b9d07c7b', '0631932e', '353b4748', '029e053c'}
# Modèles sans erreur prévue sur une case (question:specs, 2026-12-13) : à compléter dans le lot
SANS_ERREUR = {
    '043436d5': 'v2 (index 1)',
    '2491dd75': 'v1, v2, v3 (index 0 à 2)',
    '2cef3442': 'v1, v2',
    '560effd0': 'v1 à v4 (v2 : deux cases)',
    '8a28feb1': 'v1, v3',
    '97309b20': 'v1, v2 (v2 : deux cases)',
    'f68e6a98': 'v1',
}


def bilans():
    """Remplit chaque bilan : un exemplaire de chaque modèle évaluable des séries de sa partie, plus les neufs."""
    for b in S:
        if b['m'] != 'BILAN':
            continue
        vus, items, neufs = set(), [], []
        for s in S:
            if s['p'] != b['p'] or s['m'] == 'BILAN' or s['t'] in ('Démonstrations', 'Algorithmes') \
                    or s['g'] == 'Pour aller plus loin':
                continue
            for m in s['m']:
                if m[0] in CARTES or m[0] in vus:
                    continue
                vus.add(m[0])
                items.append((m[0], 1, m[2]) if len(m) > 2 else (m[0], 1))
            neufs += [e.split(' ')[0] for e in s['ecrire'] if 'Carte' not in e.split(':')[0]]
        b['m'], b['neufs'] = items, neufs
        b['note'] = f"{len(items) + len(neufs)} questions : un exemplaire de chaque modèle évaluable de la partie" \
            + (f", plus {', '.join(neufs)}" if neufs else '') + '.'


bilans()
if __name__ == '__main__' and '--json' in sys.argv:
    json.dump(dict(series=S, ecartes=ECARTES, sans_erreur=SANS_ERREUR), sys.stdout, ensure_ascii=False, indent=1)
