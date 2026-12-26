# Découpage et composition des séries de « Évoluer en continu au même taux : les fonctions exponentielles »
# (1re générale). m = (id8, quantité[, variations retenues, numérotées depuis 0]) ; « ecrire » = modèles à
# écrire ; « note » = recommandation ; dans les notes, les variations sont numérotées depuis 1, comme dans l'appli.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = bilan).
# Arbre (prod, 2026-12-18) : 11 points reliés au modèle de chapitre 3962d3c0.
#   Fonctions (b138aafc) › Fonction exponentielle (ea762fa7) › fonctions x ↦ aˣ (c185c955) : 032 à 036, 042, 059 ;
#   › croissance et décroissance exponentielles (9e567f65) : 043 ;
#   Proportionnalité (57453fce) › Évolutions (704c7760) › taux d'évolution moyen (2872ee83) : 037, 040 ;
#   Suites (bfe69202) › Modèles d'évolution (2e8fffa8) › seuil (a751dbea) : 060.
# BO 1re générale, « Variation exponentielle », partie continue : x ↦ a^x pour a > 0 et x ⩾ 0 (prolongement des
# suites géométriques), propriétés algébriques admises, variations, courbe, exposant 1/n, taux moyen ; ordres de
# grandeur ; seuil sur la courbe. Ni e, ni exposant négatif, ni logarithme, ni démonstration, ni algorithme.
import json
import sys

P1, P2 = 'Les fonctions x ↦ aˣ', 'Modéliser une évolution continue'
COURT = {P1: 'Fonctions aˣ', P2: 'Évolution continue'}
NIVEAU = '1ère G'
AX, CROISS = 'fonctions x ↦ aˣ', 'croissance et décroissance exponentielles'
S = [
 # ── Partie 1 : Les fonctions x ↦ aˣ ──────────────────────────────────────────────────────────────────
 dict(p=P1, g='Définition et propriétés algébriques', r=AX, t='Cours',
  m=[], ecrire=[
  "K1 · « Carte : la fonction x ↦ aˣ (1re G) » (carte : prolongement de la suite géométrique u(n) = aⁿ aux réels "
  "x ⩾ 0, a⁰ = 1, a¹ = a, aˣ > 0 ; règles aˣ × aʸ, aˣ ÷ aʸ, (aˣ)ʸ, aˣ × bˣ ; sens de variation selon a ; courbe par "
  "(0 ; 1) et (1 ; a)) ×1 — 1GEN-032",
  "C1 · « Cours : la fonction x ↦ aˣ, vrai ou faux » (vrai/faux à vérité fixe, 7 var. : a⁰ = 1 (V) ; aˣ prolonge "
  "la suite aⁿ (V) ; aˣ > 0 (V) ; aˣ × aʸ = aˣ⁺ʸ (V) ; aˣ + aʸ = aˣ⁺ʸ (F) ; (aˣ)ʸ = aˣ⁺ʸ (F) ; 2^1,5 = 3 (F)) ×4 "
  "— 1GEN-033"],
  note="Aucun Cours de 1re G sur aˣ ; 5e810e16 (Tle techno) parle de « tous réels » et de a⁻ˣ, hors BO. "
       "4 questions + 1 carte."),
 dict(p=P1, g='Définition et propriétés algébriques', r=AX, t='Méthodes',
  m=[], ecrire=[
  "M1 · « Méthode : quelle règle pour écrire sous une seule puissance (exposants réels) ? » (choix simple, 5 var. : "
  "1,5^2,5 × 1,5^0,5 → ajouter les exposants ; 3^4,5 ÷ 3^1,5 → soustraire ; (2^1,5)³ → multiplier ; 2^0,5 × 5^0,5 "
  "→ multiplier les bases ; 2^1,5 + 2^0,5 → aucune règle) ×3 — 1GEN-033"],
  note="Le pendant de 78029184 (3e, exposants entiers, gardé en Préparation) avec des exposants décimaux : la règle "
       "s'étend telle quelle (BO : « par extension »). 3 questions."),
 dict(p=P1, g='Définition et propriétés algébriques', r=AX, t='Applications',
  m=[('e4e65a69', 1, [0]), ('60971c9a', 4)], ecrire=[],
  note="Calculer aˣ à la calculatrice (1re G, v1 ; v2, v3 en contexte vont en Problèmes de la partie 2) ; une seule "
       "puissance, exposants positifs (1re G, 4 var.). 5 questions."),
 dict(p=P1, g='Sens de variation et courbe', r=AX, t='Cours',
  m=[], ecrire=[
  "C2 · « Cours : sens de variation et courbe de x ↦ aˣ » (choix et vrai/faux, 6 var. : a > 1 → croissante ; "
  "0 < a < 1 → décroissante ; a = 1 → constante ; la courbe passe par (0 ; 1) ; par (1 ; a) ; même sens de variation "
  "que la suite géométrique aⁿ) ×4 — 1GEN-034"],
  note="Les sens de variation, la courbe et le parallèle avec les suites géométriques (BO). 4 questions."),
 dict(p=P1, g='Sens de variation et courbe', r=AX, t='Méthodes',
  m=[], ecrire=[
  "M2 · « Méthode : que lire sur la courbe de x ↦ aˣ ? » (choix simple, 3 var. : trouver a → lire l'ordonnée du point "
  "d'abscisse 1 ; savoir si f est croissante → comparer a à 1 ; placer la courbe → calculer a⁰, a¹, a², … et relier "
  "sans angle ; pièges : point d'abscisse 0, pente, alignement) ×2 — 1GEN-059"],
  note="Choisir ce qu'on lit avant de lire. 2 questions."),
 dict(p=P1, g='Sens de variation et courbe', r=AX, t='Applications',
  m=[('2a9c316a', 4), ('065eea60', 2), ('9ead685c', 2), ('fc27769e', 2, [0, 2])], ecrire=[],
  note="Sens de variation et comparaison sans calcul (1re G, 5 var.) ; associer courbes et fonctions (1re G) ; placer "
       "des points de la courbe (1re G) ; lire f(x) et a sur la courbe (1re G, v1, v3 ; v2, résoudre sur la courbe, "
       "va au Seuil). 10 questions."),
 dict(p=P1, g='Exposant 1/n', r=AX, t='Cours',
  m=[], ecrire=[
  "C3 · « Cours : l'exposant 1/n, vrai ou faux » (vrai/faux, 5 var. : a^(1/n) est le nombre positif dont la puissance "
  "n vaut a (V) ; a^(1/2) = √a (V) ; 8^(1/3) = 2 (V) ; a^(1/n) = a/n (F) ; (a^(1/n))ⁿ = a (V)) ×3 — 1GEN-036"],
  note="3 questions."),
 dict(p=P1, g='Exposant 1/n', r=AX, t='Applications',
  m=[('3a8ef5f7', 3)], ecrire=[],
  note="Calculer b^(1/n), résoudre xⁿ = b, (a^(1/n))ⁿ (1re G). 3 questions."),
 dict(p=P1, g="Taux d'évolution moyen", r=AX, t='Cours',
  m=[], ecrire=[
  "C4 · « Cours : taux d'évolution moyen, vrai ou faux » (vrai/faux, 5 var. : le taux moyen t vérifie (1 + t)ⁿ = "
  "coefficient global (V) ; c'est la moyenne des taux (F) ; +10 % puis −10 % → taux moyen nul (F) ; +21 % en 2 ans "
  "→ 10 % par an (V) ; +50 % en 5 ans → 10 % par an (F)) ×3 — 1GEN-037"],
  note="Rangée sous « fonctions x ↦ aˣ » (question 4) : le BO met le taux moyen dans les fonctions exponentielles. "
       "3 questions."),
 dict(p=P1, g="Taux d'évolution moyen", r=AX, t='Méthodes',
  m=[], ecrire=[
  "M3 · « Méthode : quel calcul pour un taux d'évolution moyen ? » (choix simple, 3 var. : n évolutions de coefficient "
  "global C → C^(1/n) − 1 ; deux taux t₁, t₂ → ((1 + t₁)(1 + t₂))^(1/2) − 1 ; de V₀ à V₁ en n ans → (V₁/V₀)^(1/n) − 1 ; "
  "pièges : (t₁ + t₂)/2, (C − 1)/n, Cⁿ − 1) ×3 — 1GEN-040"],
  note="3 questions."),
 dict(p=P1, g="Taux d'évolution moyen", r=AX, t='Applications',
  m=[('f84e23a3', 4), ('a439df84', 3)], ecrire=[],
  note="Taux moyen d'une population, d'un prix, taux mensuel équivalent, taux par minute (1re G, 040) ; taux moyen de "
       "plusieurs évolutions successives (1re G, 037). 7 questions."),
 dict(p=P1, g=None, r=AX, t='Bilan',
  m=[('e4e65a69', 1, [0]), ('60971c9a', 1), ('2a9c316a', 1), ('065eea60', 1), ('9ead685c', 1),
     ('fc27769e', 1, [0, 2]), ('3a8ef5f7', 1), ('f84e23a3', 1, [0, 1]), ('a439df84', 1)], ecrire=[],
  note="Une question par notion, plus C1, M1, C2, M2, C3, C4, M3 (neufs). Ni carte, ni programme."),
 # ── Partie 2 : Modéliser une évolution continue ──────────────────────────────────────────────────────
 dict(p=P2, g='Reconnaître et modéliser', r=CROISS, t='Cours',
  m=[('ea9bf0ea', 3)], ecrire=[
  "C5 · « Cours : croissance exponentielle, discret ou continu » (choix, 4 var. : relevé à chaque heure entière → "
  "suite géométrique u(n) = u(0) × qⁿ ; à tout instant → fonction x ↦ k × aˣ ; même nombre a = q pour les deux ; "
  "valeur au bout d'une demi-année → fonction, pas suite) ×3 — 1GEN-056"],
  note="Croissance exponentielle, vrai ou faux (1re G, ch. 4, repris : le lien discret → continu) ; C5 neuf : discret "
       "ou continu, sans e (364eecd8 de 1re spé passe par e^(kt)). 6 questions."),
 dict(p=P2, g='Reconnaître et modéliser', r=CROISS, t='Méthodes',
  m=[], ecrire=[
  "M4 · « Méthode : suite géométrique ou fonction x ↦ k × aˣ ? » (choix simple, 4 var. : abonnés relevés chaque "
  "1er janvier → suite ; médicament à tout instant → fonction ; capital au bout de 2,5 ans → fonction ; triangle de "
  "Sierpinski à l'étape n → suite ; pièges : suite arithmétique, fonction affine) ×3 — 1GEN-038"],
  note="Le pendant 1re G de 8135e1b0 (1re spé, e^(kt)). 3 questions."),
 dict(p=P2, g='Reconnaître et modéliser', r=CROISS, t='Applications',
  m=[('6c83bcee', 2, [6, 7])], ecrire=[],
  note="Croissance ou décroissance selon le coefficient ; suite ou fonction selon les instants (1re G, v7, v8 ; v1 à v7 sont "
       "au ch. 4, v7 reprise ici). 2 questions."),
 dict(p=P2, g='Reconnaître et modéliser', r=CROISS, t='Problèmes',
  m=[('4de7638a', 4), ('e4e65a69', 2, [1, 2])], ecrire=[],
  note="Modéliser par f(x) = k × aˣ : médicament, population, noyaux, rumeur (1re G) ; capital au bout d'une "
       "fraction d'année, noyaux au bout d'une fraction de demi-vie (1re G, v2, v3 : deux situations du BO). "
       "6 questions."),
 dict(p=P2, g='Ordres de grandeur', r=CROISS, t='Applications',
  m=[('33098914', 3)], ecrire=[],
  note="Bactéries, demi-vies, vidéo : 2¹⁰ ≈ 10³ (1re G, 043). 3 questions : une série courte, rien d'autre à vérifier."),
 dict(p=P2, g='Seuil sur la courbe', r=CROISS, t='Méthodes',
  m=[], ecrire=[
  "M5 · « Méthode : seuil sur la courbe d'une fonction exponentielle (étapes) » (étapes à ranger, 2 var., croissance "
  "et décroissance : tracer la droite y = S ; repérer le point d'intersection avec la courbe ; lire son abscisse ; "
  "conclure dans le contexte) ×2 — 1GEN-060"],
  note="Rangée sous « croissance et décroissance exponentielles » (question 5), comme le groupe. 2 questions."),
 dict(p=P2, g='Seuil sur la courbe', r=CROISS, t='Applications',
  m=[('1a82af47', 2, [0, 1]), ('fc27769e', 1, [1])], ecrire=[],
  note="Seuil sur la courbe, croissance et médicament (1re G, v1, v2 ; v3, le nuage d'une suite, est au ch. 4) ; "
       "résoudre f(x) = k sur la courbe (1re G, v2). 3 questions."),
 dict(p=P2, g=None, r=CROISS, t='Bilan',
  m=[('ea9bf0ea', 1), ('6c83bcee', 1, [6, 7]), ('4de7638a', 1), ('e4e65a69', 1, [1, 2]), ('33098914', 1),
     ('1a82af47', 1, [0, 1]), ('fc27769e', 1, [1])], ecrire=[],
  note="Une question par notion, plus C5, M4, M5 (neufs). Ni carte, ni programme."),
]

PREPARATION = [
 dict(titre=f'{NIVEAU} · Préparation · Puissances et évolutions répétées',
  m=[('3ec2075b', 1), ('50c3bc2f', 2, [0, 1]), ('31f959ed', 2), ('78029184', 1), ('a1ae1558', 1),
     ('8b59ca4b', 2, [0, 1])],
  note="Carte des règles de calcul sur les puissances ; produit et quotient de puissances, vrai/faux, quelle règle, "
       "(3e), puissance d'une puissance (2de) ; coefficient d'une évolution répétée (1,05ⁿ) (2de). niveauxPreparation : 3, 2."),
]

ECARTES = {
 '364eecd8, 22141fa4, 23ba48a4, 8135e1b0 et les modèles de exp (1re spé, Tle)': "exponentielle e^(kt) : 1re spé",
 '94b1dbf6, 5d8a7865, f6805041, 069c1a53, b14f7169, a5b2c4fa, e52d93b4, ebefd0a9, 5e810e16 (Tle techno)':
  "x ↦ aˣ sur ℝ, exposants négatifs, k négatif : hors BO de 1re G (x ⩾ 0)",
 '7a37a3e1 (Tle techno)': "points intercalés par moyenne géométrique : approche facultative du BO, abscisses "
  "négatives tirées, une variation en Python",
 '1a82af47 v3, 6c83bcee v1 à v6, 0b686e01, d626833d, 7314d829, 8ece36da': "suites géométriques, seuil discret : ch. 4",
 'a9e704c1, f1963ef2, 4f1e938f': "seuil par le logarithme : Terminale",
}

NEUFS = {'K1': 0, 'C1': 4, 'M1': 3, 'C2': 4, 'M2': 2, 'C3': 3, 'C4': 3, 'M3': 3, 'C5': 3, 'M4': 3, 'M5': 2}
BILAN_NEUFS = {P1: ['C1', 'M1', 'C2', 'M2', 'C3', 'C4', 'M3'], P2: ['C5', 'M4', 'M5']}
CARTES = {'3ec2075b'}


def neufs_de(s):
    return [e.split(' ·')[0] for e in s['ecrire']]


def total_serie(s):
    existants = sum(q for i, q, *_ in s['m'] if i not in CARTES)
    if s['t'] == 'Bilan':
        return existants + len(BILAN_NEUFS[s['p']])
    return existants + sum(NEUFS[n] for n in neufs_de(s))


def titre(s):
    if s['t'] == 'Bilan':
        return f"{NIVEAU} · {s['p']} · Bilan"
    return f"{NIVEAU} · {COURT[s['p']]} · {s['g']} · {s['t']}"


def pour_la_page():
    series = [dict(s, n=total_serie(s), titre=titre(s)) for s in S]
    for p in PREPARATION:
        series.append(dict(p='Préparation', g=p['titre'].split(' · ')[-1], r=None, t='Préparation', m=p['m'],
                           ecrire=[], note=p['note'], titre=p['titre'],
                           n=sum(q for i, q, *_ in p['m'] if i not in CARTES)))
    return series


if __name__ == '__main__':
    if len(sys.argv) > 1:
        json.dump({'series': pour_la_page(), 'ecartes': ECARTES}, open(sys.argv[1], 'w'),
                  ensure_ascii=False, indent=1)
    tot = 0
    for s in S:
        k = total_serie(s)
        tot += k
        cartes = 1 if 'K1' in neufs_de(s) else 0
        print(f"{titre(s):80} {k:3}" + (f" (+{cartes} carte)" if cartes else ''))
    prep = sum(q for p in PREPARATION for i, q, *_ in p['m'] if i not in CARTES)
    print('Préparation', prep, '(+1 carte) — total', tot + prep, '— séries', len(S) + len(PREPARATION),
          '— à écrire', sum(len(s['ecrire']) for s in S))
