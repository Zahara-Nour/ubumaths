# Découpage et composition des séries de « Trouver une fonction à partir de sa vitesse de variation : les équations
# différentielles » (Tle spé, chapitre 12).
# Point de départ : la composition de Tle comp. (series-tcomp-equa-diff-composition.py), complétée de ce que le BO de
# Tle spé ajoute : primitives de sinus et cosinus, formes (v′∘u)×u′ générales (u′uⁿ, u′/u², u′ cos u…), existence
# des primitives, y′ = ay + f, autres équations (approfondissement).
# m = (id8, quantité) ou (id8, quantité, [variations retenues, numérotées depuis 0]) ;
# « ecrire » = modèles à écrire (N1…N7, décrits dans ECRIRE, une question chacun sauf mention « ×n ») ;
# « note » = recommandation. Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# t = 'Bilan' : un exemplaire de chaque modèle évaluable des séries de la partie (ni carte, ni programme, ni
# démonstration, ni modèle de la série Algorithmes, ni « Pour aller plus loin »).
P1 = 'Primitives'
P2 = 'Équations différentielles'
S = [
 # --- Partie 1 : Primitives (y′ = f) ---
 dict(p=P1, g='Notion de primitive', r='primitives : notion', t='Cours',
  m=[('ef817d24', 1), ('2a4f9a7d', 4), ('31defbfe', 2)], ecrire=[],
  note="7 questions : la carte et le Cours de Tle comp. (définition, F + 5, G − F constante, une seule primitive avec F(1) = 2), puis l'existence des primitives d'une fonction continue (admise au BO de Tle spé, 2 var.)."),
 dict(p=P1, g='Notion de primitive', r='primitives : notion', t='Applications',
  m=[('4329e837', 3), ('3dbc5a7b', 4), ('b822359e', 2), ('e6f2aed3', 2)], ecrire=[],
  note="11 questions : F est-elle une primitive de f ? ; deux primitives diffèrent d'une constante (calculs) ; résoudre y′ = f (polynôme, a/x, cos, sin, a/x²) ; lire sur la courbe de f où F croît, où F est convexe. Une de plus qu'une dizaine : chacun des quatre modèles vérifie une chose différente."),
 dict(p=P1, g='Notion de primitive', r='primitives : notion', t='Démonstrations',
  m=[('eaf0f7f5', 4)], ecrire=[],
  note="4 questions, démonstration du BO : deux primitives diffèrent d'une constante."),
 dict(p=P1, g='Primitives des fonctions de référence', r='primitives des fonctions de référence', t='Cours',
  m=[('1ba6d957', 1), ('9f47bf89', 3), ('10c6d48e', 2), ('b46ed512', 2), ('e002fdd3', 1), ('31789847', 1)], ecrire=['N1'],
  note="11 questions : la carte de Tle comp. (a, xⁿ, 1/x², 1/√x, 1/x, eˣ), la carte neuve N1 (sinus, cosinus, sin(ax + b), cos(ax + b)), puis les « à savoir » en choix : xⁿ (n entier relatif), 1/√x, eˣ, sinus, cosinus."),
 dict(p=P1, g='Primitives des fonctions de référence', r='primitives des fonctions de référence', t='Applications',
  m=[('fe25be0a', 4, [0, 4, 5, 6]), ('d0930e8c', 4, [0, 1, 2, 7]), ('23402520', 2)], ecrire=[],
  note="10 questions : primitive de xⁿ, d'un polynôme, avec ou sans condition ; de a/x, a eˣ, 1/x² avec condition, de 1/√x ; de a cos x, a sin x (2 parmi 4 var.). Mêmes variations qu'en Tle comp."),
 dict(p=P1, g='Forme (v′∘u)×u′', r='forme (v′∘u)×u′', t='Cours',
  m=[('28a3d016', 1)], ecrire=['N2'],
  note="2 questions : la carte de Tle comp. (2uu′, u′eᵘ, u′/u), puis la carte neuve N2 (règle générale (v′∘u)×u′ → v∘u : u′uⁿ, u′/u², u′/√u, u′ cos u, u′ sin u)."),
 dict(p=P1, g='Forme (v′∘u)×u′', r='forme (v′∘u)×u′', t='Méthodes',
  m=[('9a165e2a', 4, [0, 1, 2, 4])], ecrire=[('N3', 4)],
  note="8 questions, sans calcul : quelle forme reconnaître. Tle comp. (u′eᵘ, 2uu′, u′/u, à un facteur près), sans sa v3 : « (x + 1)², on développe » est juste en Tle comp., mais en Tle spé c'est u′u² ; puis N3 (u′uⁿ, u′/u², u′ cos u, cos(ax + b))."),
 dict(p=P1, g='Forme (v′∘u)×u′', r='forme (v′∘u)×u′', t='Applications',
  m=[('5439aae4', 1), ('11eac96b', 1), ('f01270c2', 1), ('0cbbbe91', 1, [0]), ('2d480f3d', 2, [1, 3]), ('194a7c10', 1),
     ('e332140f', 3), ('264b9c11', 2)], ecrire=[],
  note="12 questions : le coefficient k (2uu′, u′/u, u′eᵘ, puis (ax + b)ⁿ, x(x² + m)ⁿ, x cos(x²), 1/(ax + b)²), puis la primitive (2uu′ avec condition, e^(ax + b), u′/u, cos(ωx), sin(ωx)). Plus longue qu'une dizaine : les formes de Tle spé s'ajoutent à celles de Tle comp. ; à couper en « Coefficient » et « Primitive » si David le préfère."),
 dict(p=P1, g=None, r='y′ = f', t='Bilan',
  m=[('2a4f9a7d', 1), ('31defbfe', 1), ('4329e837', 1), ('3dbc5a7b', 1), ('b822359e', 1), ('e6f2aed3', 1),
     ('9f47bf89', 1), ('10c6d48e', 1), ('b46ed512', 1), ('e002fdd3', 1), ('31789847', 1),
     ('fe25be0a', 1, [0, 4, 5, 6]), ('d0930e8c', 1, [0, 1, 2, 7]), ('23402520', 1),
     ('9a165e2a', 1, [0, 1, 2, 4]), ('5439aae4', 1), ('11eac96b', 1), ('f01270c2', 1), ('0cbbbe91', 1, [0]),
     ('2d480f3d', 1, [1, 3]), ('194a7c10', 1), ('e332140f', 1), ('264b9c11', 1)],
  ecrire=['N3'],
  note="24 questions : un exemplaire de chaque modèle évaluable de la partie. Ni carte, ni démonstration (eaf0f7f5)."),
 # --- Partie 2 : Équations différentielles ---
 dict(p=P2, g='Notion de solution', r='notion de solution', t='Cours',
  m=[('7acb2bab', 1), ('399689df', 5)], ecrire=[],
  note="6 questions : comme en Tle comp. (carte, une solution est une fonction, une infinité de solutions, une seule avec f(0) donné, courbes, y′ = 0)."),
 dict(p=P2, g='Notion de solution', r='notion de solution', t='Applications',
  m=[('efb12f4b', 3), ('233f68c0', 3)], ecrire=[],
  note="6 questions : reconnaître une solution ; trouver le paramètre qui fait d'une fonction une solution."),
 dict(p=P2, g='y′ = ay', r='y′ = ay', t='Cours',
  m=[('d8e0a5e0', 1), ('25638771', 3)], ecrire=[],
  note="4 questions : la carte, puis les solutions de y′ = ay en choix."),
 dict(p=P2, g='y′ = ay', r='y′ = ay', t='Applications',
  m=[('968f4295', 4, [0, 1, 2, 4])], ecrire=[],
  note="4 questions : solution avec f(0) donné (y′ = ay, y′ + ay = 0, py′ = qy), toutes les solutions."),
 dict(p=P2, g='y′ = ay', r='y′ = ay', t='Démonstrations',
  m=[('3885e298', 4)], ecrire=[],
  note="4 questions, démonstration du BO : résolution de y′ = ay."),
 dict(p=P2, g='y′ = ay + b', r='y′ = ay + b', t='Cours',
  m=[('08c6f887', 1), ('c79a1c43', 3)], ecrire=[],
  note="4 questions : la carte, la forme des solutions, la solution constante −b/a, un exemple."),
 dict(p=P2, g='y′ = ay + b', r='y′ = ay + b', t='Méthodes',
  m=[('91ec014d', 2), ('325e984a', 4)], ecrire=[],
  note="6 questions, sans calcul : ranger les étapes de la résolution ; quel type d'équation, quelle démarche."),
 dict(p=P2, g='y′ = ay + b', r='y′ = ay + b', t='Applications',
  m=[('32bb4b83', 3), ('2a1413ff', 4, [0, 1, 2, 3])], ecrire=[],
  note="7 questions : la solution constante, la solution avec f(0) donné, toutes les solutions."),
 dict(p=P2, g='y′ = ay + f', r='y′ = ay + f', t='Cours',
  m=[], ecrire=['N4', ('N5', 3)],
  note="4 questions : la carte (g solution particulière ⇒ solutions x ↦ C e^(ax) + g(x)), puis le Cours en choix."),
 dict(p=P2, g='y′ = ay + f', r='y′ = ay + f', t='Méthodes',
  m=[], ecrire=[('N6', 3)],
  note="3 questions, sans calcul : ranger les étapes (×2), que faire d'une solution particulière donnée (×1)."),
 dict(p=P2, g='y′ = ay + f', r='y′ = ay + f', t='Applications',
  m=[('e02fb162', 2)], ecrire=[('N7', 3)],
  note="5 questions : trouver la solution particulière de forme donnée (affine, A e^(kx), x e^(ax)), puis la solution qui vérifie h(0) = y₀ (polynôme, x e^(ax))."),
 dict(p=P2, g='Allure des courbes', r='allure des courbes', t='Applications',
  m=[('16974687', 2), ('624bf511', 2)], ecrire=[],
  note="4 questions : allure des solutions de y′ = ay puis de y′ = ay + b. Courte : rien d'autre à vérifier."),
 dict(p=P2, g="Méthode d'Euler", r="méthode d'Euler", t='Algorithmes',
  m=[('a422a3b9', 2), ('848e62ff', 3), ('5dfda1d8', 3)], ecrire=[],
  note="8 questions, « Exemple d'algorithme » du BO (y′ = f et y′ = ay + b) : deux pas à la main, lire un programme, l'écrire."),
 dict(p=P2, g='Modéliser une évolution', r='Équations différentielles', t='Problèmes',
  m=[('2595443d', 4)], ecrire=[],
  note="4 questions : refroidissement, condensateur, perfusion, Malthus (problème écrit pour la Tle comp.)."),
 dict(p=P2, g='Pour aller plus loin', r='Équations différentielles', t='Problèmes',
  m=[('90ddb100', 4)], ecrire=[],
  note="4 questions, approfondissement du BO (hors bilan) : y′ = y², y″ + ω²y = 0, équation logistique (changement g = 1/f, valeur initiale et limite)."),
 dict(p=P2, g=None, r='Équations différentielles', t='Bilan',
  m=[('399689df', 1), ('efb12f4b', 1), ('233f68c0', 1), ('25638771', 1), ('968f4295', 1, [0, 1, 2, 4]),
     ('c79a1c43', 1), ('91ec014d', 1), ('325e984a', 1), ('32bb4b83', 1), ('2a1413ff', 1, [0, 1, 2, 3]),
     ('e02fb162', 1), ('16974687', 1), ('624bf511', 1), ('2595443d', 1)],
  ecrire=['N5', 'N6', 'N7'],
  note="17 questions : un exemplaire de chaque modèle évaluable de la partie. Ni carte, ni démonstration (3885e298), ni modèle de la série Algorithmes (a422a3b9, 848e62ff, 5dfda1d8), ni « Pour aller plus loin » (90ddb100)."),
]

# Préparation (section « Préparation » ; niveauxPreparation : ["1_SPE"]) : la même qu'en Tle comp., modèles publiés de
# 1re spé (les dérivées de sinus et cosinus sont de Tle spé, chapitre 11, pas d'un niveau antérieur).
PREPARATION = [
 dict(titre='Dériver pour reconnaître une primitive (rappels de 1re)',
  m=[('f22234af', 1), ('0433a959', 1), ('6c51aaaa', 2, [0, 1]), ('1666b8e9', 2, [0, 3]), ('227f2c9c', 2, [0, 3]),
     ('75b2aa08', 2, [0, 2])],
  note="10 questions, Cours en tête : dérivées usuelles, de exp et de e^(at), d'un polynôme, de e^(ax + b), de a e^(kx) + b ; une fonction de dérivée nulle est constante."),
]

# Niveaux empruntés : T_COMP, pour 15 modèles écrits au chapitre 8 de Tle comp. (cartes, Cours, Méthodes, Euler à la
# main, paramètre d'une solution, problème), tous `T_COMP` seul.
NIVEAUX_ACCEPTES = ['T_COMP']
EMPRUNTES_TCOMP = ['ef817d24', '2a4f9a7d', '1ba6d957', '28a3d016', '9a165e2a', '7acb2bab', '399689df', '233f68c0',
                   'd8e0a5e0', '25638771', '08c6f887', '91ec014d', '325e984a', 'a422a3b9', '2595443d']

# Modèles retenus sans erreur prévue (question:specs, 2026-12-14) : à compléter dans le lot.
SANS_ERREUR = ['e332140f', '264b9c11', '23402520', '90ddb100', 'e02fb162']

ECRIRE = {
 'N1': "Carte « primitives de sinus et cosinus » : sin → −cos, cos → sin, cos(ax + b) → (1/a) sin(ax + b), sin(ax + b) → −(1/a) cos(ax + b) — TSPE-605",
 'N2': "Carte « forme (v′∘u)×u′ » : une primitive de (v′∘u)×u′ est v∘u ; d'où u′uⁿ → uⁿ⁺¹/(n + 1) (n ≠ −1), u′/u² → −1/u, u′/√u → 2√u, u′ cos u → sin u, u′ sin u → −cos u ; ajuster un facteur constant — TSPE-468",
 'N3': "Méthode « quelle forme (v′∘u)×u′ ? » (choix simple, 4 var.) : x(x² + 1)³ → u′uⁿ à un facteur près ; 2x/(x² + 1)² → u′/u² ; x cos(x²) → u′ cos u à un facteur près ; cos(3x + 1) → u′ cos u avec u′ = 3 constant — TSPE-468",
 'N4': "Carte « y′ = ay + f » : si g est une solution particulière, les solutions sont x ↦ C e^(ax) + g(x), C réel ; h est solution ⇔ h − g est solution de y′ = ay ; avec une condition initiale, une seule — TSPE-470",
 'N5': "Cours « solutions de y′ = ay + f » (choix simple, 3 var.) : forme des solutions connaissant g ; h − g solution de quelle équation ; exemple y′ = 2y + x avec g donnée — TSPE-470",
 'N6': "Méthode « résoudre y′ = ay + f avec une solution particulière » (3 var. : étapes à ranger ×2 — vérifier que g est solution, h − g solution de y′ = ay, h = C e^(ax) + g, condition initiale — ; choix : que faire d'une solution particulière donnée) — TSPE-470",
 'N7': "Trouver une solution particulière de forme donnée (saisie, 3 var.) : g(x) = px + q solution de y′ = ay + mx + n → p et q ; g(x) = A e^(kx) solution de y′ = ay + e^(kx) (k ≠ a) → A ; g(x) = (αx) e^(ax) solution de y′ = ay + c e^(ax) → α ; erreurs : signe de q (oubli de p/a), A = 1/(k + a) au lieu de 1/(k − a), dérivée de x e^(ax) prise égale à a x e^(ax) — TSPE-470",
}


def total(series):
    return sum(sum(it[1] for it in s['m']) + sum(e[1] if isinstance(e, tuple) else 1 for e in s['ecrire']) for s in series)


if __name__ == '__main__':
    for s in S:
        n = total([s])
        print(f"{s['p'][:12]:12} · {(s['g'] or 'Bilan'):38} · {s['t']:14} {n:3}")
    print('Séries du bloc :', len(S), '— questions :', total(S))
    print('Préparation :', len(PREPARATION), '— questions :', total([dict(m=p['m'], ecrire=[]) for p in PREPARATION]))
