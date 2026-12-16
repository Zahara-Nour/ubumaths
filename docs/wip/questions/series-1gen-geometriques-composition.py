# Découpage et composition des séries de « Évoluer au même taux : les suites géométriques » (1re générale)
# m = (id8, quantité[, variations retenues, numérotées depuis 0]) ; « ecrire » = modèles à écrire ;
# « note » = recommandation ; dans les notes, les variations sont numérotées depuis 1, comme dans l'appli.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = bilan).
# Arbre (prod, 2026-12-16) : 12 points reliés au modèle de chapitre c26b9e6b.
#   Suites (bfe69202) › Suites géométriques (c90700c5) : 030, 039, 057 ; › définition (4ed9009f) : 028 ;
#   › terme général (c89e6615) : 029 ; Suites › Généralités sur les suites › représentation graphique (320aaed2) :
#   031, 041, 058 ; Suites › Modèles d'évolution (2e8fffa8) › seuil (a751dbea) : 044, 061 ;
#   Fonctions › Fonction exponentielle › croissance et décroissance exponentielles (9e567f65) : 038, 056.
# BO 1re générale, « Variation exponentielle », partie discrète : suites géométriques à termes strictement
# positifs (récurrence, terme de rang n, sens de variation, représentation) ; ni démonstration ni algorithme ;
# seuil par le calcul (termes successifs : pas de logarithme) ou avec un outil numérique (tableur).
# Les fonctions x ↦ a^x, l'exposant 1/n et le taux moyen vont au ch. 6. Notation u(n) avant u_n (BO).
import json
import sys

P1, P2 = 'Suites géométriques', 'Modéliser une croissance exponentielle'
COURT = {P1: 'Géométriques', P2: 'Croissance exponentielle'}
NIVEAU = '1ère G'
S = [
 # ── Partie 1 : Suites géométriques ────────────────────────────────────────────────────────────────────
 dict(p=P1, g='Définition et sens de variation', r='Suites géométriques', t='Cours',
  m=[('20ecab00', 1), ('28d1c03e', 3), ('cd8ec0e7', 3), ('93f113af', 1, [1, 2])], ecrire=[],
  note="Carte de la définition (1re spé) ; sens de variation selon q comparé à 1, termes positifs, notation u(n) "
       "(1re techno, 4 variations) ; coefficient multiplicateur et raison (1re spé) ; vrai/faux u0 > 0 (1re spé, "
       "v2, v3 ; v1 et v4 parlent de raisons négatives, hors BO). 7 questions + 1 carte."),
 dict(p=P1, g='Définition et sens de variation', r='Suites géométriques', t='Méthodes',
  m=[('70ace26c', 1, [1]), ('e5bcf304', 2, [0, 1])], ecrire=[
  "M1 · « Méthode : trouver la raison d'une suite géométrique, quel calcul ? » (choix simple, 3 var. : deux termes "
  "consécutifs → le quotient u(n + 1) / u(n) ; une hausse de t % → 1 + t/100 ; une baisse de t % → 1 − t/100 ; "
  "pièges : la différence, t, 1 + t, t/100, 1 − t) ×3 — 1GEN-028"],
  note="Reconnaître une suite géométrique sur des relevés : les quotients (1re spé, v2) ; montrer qu'une suite n'est "
       "pas géométrique par deux quotients différents (1re spé, v1, v2 ; v3 parle de termes nuls). 6 questions."),
 dict(p=P1, g='Définition et sens de variation', r='Suites géométriques', t='Applications',
  m=[('0b5c3db6', 3), ('569e0140', 3), ('b6753dff', 1, [0, 1])], ecrire=[
  "A2 · « Reconnaître une suite géométrique à termes positifs » (choix oui/non, 6 var., premier terme et raison "
  "strictement positifs : récurrence u(n + 1) = q × u(n), u(n + 1) = u(n) / k, hausse de p % → oui ; "
  "u(n + 1) = u(n) + r, u(n + 1) = q × u(n) + b → non ; liste de termes positifs → oui ou non) ×3 — 1GEN-028"],
  note="Raison par deux termes ou un pourcentage (1re G) ; sens de variation (1re G) ; taux constant lu dans un "
       "tableau (1re spé, v1, v2 ; v3, v4 sont des évolutions successives, revues en Préparation) ; reconnaître une "
       "suite géométrique (A2, neuf : cea65372 et fcf1057e, de 1re spé, tirent des termes négatifs). 10 questions."),
 dict(p=P1, g='Terme de rang n', r='terme général', t='Cours',
  m=[('f39405e8', 1), ('5394f049', 2, [0, 1]), ('bce85a8f', 2)], ecrire=[],
  note="Carte du terme général ; compléter u(n) = u(0) × ? et u(1) × ? (1re spé, v1, v2 ; v3, u_p, gardée dans "
       "le vrai/faux) ; vrai/faux sur l'exposant (1re spé). 4 questions + 1 carte."),
 dict(p=P1, g='Terme de rang n', r='terme général', t='Méthodes',
  m=[], ecrire=[
  "M2 · « Méthode : quel calcul pour un terme de rang donné (suite géométrique) ? » (choix simple, 3 var. : u(0) et "
  "q connus → u(0) × q^20 ; u(1) et q connus → u(1) × q^19 ; récurrence u(n + 1) = q × u(n) → passer par la forme "
  "explicite, pas calculer vingt termes ; pièges : u(0) × 20q, u(0) + 20q, u(1) × q^20, u(0) × q^19) ×3 — 1GEN-029"],
  note="Le pendant géométrique de « Méthode : quel calcul pour un terme de rang donné ? » (ch. 1). 3 questions."),
 dict(p=P1, g='Terme de rang n', r='terme général', t='Applications',
  m=[('c4887e49', 3), ('f15045ec', 2), ('e0f3ac2f', 2)], ecrire=[],
  note="Terme général à partir de u(0), de u(1), d'un placement (1re G, 029) ; terme de rang donné par la forme "
       "explicite (1re G, 039) et par la récurrence (1re G, 057). 727fb88a, cf51cb93, e67b1cbd v3 et fc921674 v1 "
       "(1re spé) écartés après la validation : ils tirent des raisons ou des premiers termes négatifs. 7 questions."),
 dict(p=P1, g='Représentation graphique des termes', r='représentation graphique', t='Cours',
  m=[], ecrire=[
  "C1 · « Cours : représentation graphique d'une suite géométrique » (choix, 3 var. : les points (n ; u(n)) d'une "
  "suite géométrique de raison q > 1 ne sont pas alignés, ils montent de plus en plus vite ; 0 < q < 1 : ils "
  "descendent en se rapprochant de l'axe des abscisses, sans l'atteindre ; un nuage qui monte de plus en plus vite "
  "→ géométrique de raison > 1 ; pièges : alignés, sur une parabole, atteignent 0) ×3 — 1GEN-031"],
  note="Le pendant de b0992067 (« Cours : représentation graphique d'une suite arithmétique », ch. 1). 3 questions."),
 dict(p=P1, g='Représentation graphique des termes', r='représentation graphique', t='Applications',
  m=[('13388e8f', 2), ('e8f08a19', 3), ('d2067413', 2), ('4f8f420a', 1, [1, 2])], ecrire=[],
  note="Placer les premiers termes (1re G, 041) ; lire premier terme, raison, un terme, le sens (1re G, 058) ; "
       "arithmétique, géométrique ou ni l'un ni l'autre sur un nuage (1re G, 031) ; associer une formule à un nuage "
       "(1re spé, v2, v3 ; v1 est arithmétique). 8 questions."),
 dict(p=P1, g=None, r='Suites', t='Bilan',
  m=[('28d1c03e', 1), ('cd8ec0e7', 1), ('0b5c3db6', 1), ('569e0140', 1), ('b6753dff', 1, [0, 1]),
     ('5394f049', 1, [0, 1]), ('bce85a8f', 1), ('c4887e49', 1), ('f15045ec', 1), ('e0f3ac2f', 1),
     ('13388e8f', 1), ('e8f08a19', 1), ('d2067413', 1)], ecrire=[],
  note="Une question par notion, plus M1, M2, C1 et A2 (neufs). Ni carte ni démonstration. Notion : Suites (nœud commun "
       "de Suites géométriques et de Généralités sur les suites, lu en base)."),
 # ── Partie 2 : Modéliser une croissance exponentielle ────────────────────────────────────────────────
 dict(p=P2, g='Reconnaître et modéliser', r="Modèles d'évolution", t='Cours',
  m=[('01c36f90', 1), ('bb7ea1ae', 2, [2, 3]), ('5dadd081', 1)], ecrire=[
  "C2 · « Cours : croissance exponentielle, vrai ou faux » (vrai/faux, 6 var. à vérité fixe : multiplier par le "
  "même nombre à chaque étape, c'est une croissance ou décroissance exponentielle (V) ; +5 % par an pendant 10 ans, "
  "c'est +50 % (F) ; une quantité qui baisse de 10 % par an finit par s'annuler (F) ; une quantité divisée par 2 "
  "chaque heure suit une suite géométrique de raison 0,5 (V) ; doubler chaque année est une croissance linéaire (F) ; "
  "une croissance exponentielle finit par dépasser toute croissance linéaire (V)) ×3 — 1GEN-038"],
  note="Carte accroissement constant / taux constant (1re spé) ; même pourcentage → géométrique, croissance "
       "exponentielle (1re spé, v3, v4 ; v1, v2 sont au ch. 1) ; associer situation et type de suite (1re spé). "
       "6 questions + 1 carte."),
 dict(p=P2, g='Reconnaître et modéliser', r="Modèles d'évolution", t='Méthodes',
  m=[('70ace26c', 1, [2]), ('54a012bf', 1, [1]), ('6473806d', 1, [1])], ecrire=[
  "M3 · « Méthode : suite arithmétique ou suite géométrique, quelle raison ? » (choix simple, 3 var. : une "
  "situation → le modèle et sa raison ; +3 % par an → géométrique de raison 1,03 ; −20 % par an → géométrique de "
  "raison 0,8 ; +300 € par an → arithmétique de raison 300 ; pièges : raison 3, 0,03, 1,3, 0,2, géométrique de "
  "raison 300) ×3 — 1GEN-056"],
  note="Quel modèle d'après les écarts et les quotients (1re spé, v3) ; modéliser par une suite, étapes (1re spé, "
       "v2, géométrique) ; évolution à taux fixe, étapes (1re spé, v2). 6 questions."),
 dict(p=P2, g='Reconnaître et modéliser', r="Modèles d'évolution", t='Problèmes',
  m=[('6c83bcee', 2, [0, 1, 2, 3, 4, 5, 6]), ('aeb1389d', 2, [2, 3]), ('c90fa022', 1), ('27d77564', 1),
     ('4057b985', 2, [0, 1])], ecrire=[
  "P1 · « Problème : motifs, rumeur et épidémie » (saisie, 3 var., situations du BO : triangle de Sierpinski, "
  "nombre de triangles à l'étape n = 3^n ; rumeur transmise par chaque personne à k autres, nouvelles personnes à "
  "l'étape n = k^n ; épidémie de taux de reproduction R0, nouveaux cas à la génération n = c × R0^n ; erreurs : "
  "k × n, k^(n − 1), k^(n + 1)) ×3 — 1GEN-056"],
  note="Linéaire, exponentielle ou autre, sur un tableau ou une situation (1re G, v1 à v7 ; v8 parle de fonction "
       "t ↦ k × a^t, ch. 6) ; modéliser une évolution en pourcentage par u(n) (1re spé, v3, v4 ; v1, v2 doublent "
       "0b5c3db6) ; intérêts simples ou composés (1re G) ; intérêts composés (1re spé) ; linéaire contre "
       "exponentielle, salaire et population, Malthus (1re spé, v1, v2). 11 questions."),
 dict(p=P2, g='Seuil', r='seuil', t='Méthodes',
  m=[('8222c89c', 1, [1])], ecrire=[
  "M4 · « Méthode : seuil d'une suite géométrique (étapes) » (étapes à ranger, 2 var., croissance et décroissance : "
  "écrire u(n) = u(0) × q^n ; calculer les termes successifs (calculatrice ou tableur) ; repérer le premier qui "
  "dépasse le seuil (ou passe en dessous) ; conclure dans le contexte) ×2 — 1GEN-044"],
  note="Seuil d'une suite géométrique : calculer les termes successifs, pas d'inéquation (1re spé, v2). "
       "3 questions."),
 dict(p=P2, g='Seuil', r='seuil', t='Applications',
  m=[('0b686e01', 3), ('1a82af47', 1, [2])], ecrire=[
  "A1 · « Seuil d'une suite géométrique par les termes successifs » (saisie, 2 var. : u(n) = a × q^n, q > 1, plus "
  "petit n tel que u(n) > S ; 0 < q < 1, plus petit n tel que u(n) < S ; erreurs : N − 1, N + 1, S/a) ×2 — 1GEN-044"],
  note="Seuil lu dans un tableau de valeurs (1re G, 061) ; seuil lu sur un nuage (1re G, v3 ; v1, v2 sont des "
       "fonctions, ch. 6). 6 questions."),
 dict(p=P2, g='Seuil', r='seuil', t='Problèmes',
  m=[('7314d829', 3), ('92120570', 1, [1])], ecrire=[],
  note="Seuil en contexte : capital, médicament, population (1re G, 044) ; tableur : quand la suite géométrique "
       "dépasse la suite arithmétique (1re techno, v2 ; v1, v3 sont en Python, hors BO). 4 questions."),
 dict(p=P2, g=None, r="Modèles d'évolution", t='Bilan',
  m=[('bb7ea1ae', 1, [2, 3]), ('5dadd081', 1), ('70ace26c', 1, [2]), ('54a012bf', 1, [1]),
     ('6c83bcee', 1, [0, 1, 2, 3, 4, 5, 6]), ('aeb1389d', 1, [2, 3]), ('c90fa022', 1), ('4057b985', 1, [0, 1]),
     ('8222c89c', 1, [1]), ('0b686e01', 1), ('7314d829', 1)], ecrire=[],
  note="Une question par notion, plus C2, M3, P1, M4, A1 (neufs). Ni carte, ni programme (92120570 écarté)."),
]

PREPARATION = [
 dict(titre=f'{NIVEAU} · Préparation · Évolutions en pourcentage',
  m=[('c42c5055', 1), ('ab45b11e', 2), ('c4372fd8', 2, [0, 1]), ('8b59ca4b', 2, [0, 1]), ('8f3f3640', 1, [3]),
     ('36abc642', 1, [2, 4])],
  note="Carte variation absolue, coefficient, taux ; coefficient multiplicateur vrai/faux ; appliquer une hausse, "
       "une baisse ; coefficient d'une évolution répétée (1,05^n) ; évolutions successives = produit des "
       "coefficients (2de). niveauxPreparation : 2."),
]

ECARTES = {
 '364eecd8, 22141fa4, 23ba48a4, 8135e1b0, 5b1133d4, 05c03d0f, 5eba6a4c, 11b3ff17, ca8f40c2, 73da0dc4, 245b4eb1':
  "exponentielle e^(kt) : 1re spé",
 '4de7638a, 33098914, 1a82af47 v1, v2, f84e23a3, a439df84, 6c83bcee v8': "fonctions a^x, ordres de grandeur, taux moyen : ch. 6",
 'sommes de termes (53facec2, df2538e5, 7f63ea6b, b72fae4a, 81fd9797, e7cfe442)': "hors programme de 1re G",
 'démonstrations (6586e882, acaeb02a, b554a47f) et algorithmes (44196bc2, 19961e67, 92120570 v1, v3)':
  "le BO de 1re G n'en liste pas",
 'raison négative (2938b16b, 97088e3d, 84114cb2 v8, 93f113af v1, v4)': "termes strictement positifs (BO)",
 'termes négatifs tirés (cea65372, fcf1057e, 727fb88a, cf51cb93, e67b1cbd v3, fc921674 v1), écartés le 2026-12-16 '
 'après la validation': "termes strictement positifs (BO) ; remplacés par A2 (neuf)",
 'a9e704c1, f1963ef2, 4f1e938f': "seuil par le logarithme : Terminale",
 '5042401b, 85afd455, 349e1be5, 279cf28f, ab4d55f7, eca755e6, 95c38330, a43de156':
  "doublons des modèles 1re G retenus, ou u_p quelconque (1re spé)",
}

NEUFS = {'M1': 3, 'M2': 3, 'C1': 3, 'A2': 3, 'C2': 3, 'M3': 3, 'P1': 3, 'M4': 2, 'A1': 2}
BILAN_NEUFS = {P1: ['M1', 'M2', 'C1', 'A2'], P2: ['C2', 'M3', 'P1', 'M4', 'A1']}
CARTES = {'20ecab00', 'f39405e8', '01c36f90', 'c42c5055'}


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
        cartes = sum(q for i, q, *_ in s['m'] if i in CARTES)
        print(f"{titre(s):80} {k:3}" + (f" (+{cartes} carte)" if cartes else ''))
    prep = sum(q for p in PREPARATION for i, q, *_ in p['m'] if i not in CARTES)
    print('Préparation', prep, '(+1 carte) — total', tot + prep, '— séries', len(S) + len(PREPARATION),
          '— à écrire', sum(len(s['ecrire']) for s in S))
