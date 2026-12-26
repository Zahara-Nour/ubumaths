# Découpage et composition des séries de « Abréger un produit répété : les puissances » (4e)
# m = (id8, quantité[, variations]) ; « ecrire » = modèles à écrire (id provisoire, quantité ; 0 = carte) ;
# « note » = recommandation. Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Sortie : l'introduction HTML de la page à cocher (python3 <ce fichier> > intro.html) ;
# `python3 <ce fichier> --total` : nombre de questions par série et total (jamais compté à la main).
import html
import sys

P1 = 'Écrire et lire une puissance'
P2 = 'Calculer avec des puissances'
S = [
 # ---------- Partie 1 : Écrire et lire une puissance ----------
 dict(p=P1, g="Définition d'une puissance", r='définition', t='Cours', m=[('dfe8ca79', 2, [0, 1])], ecrire=[
  ("C1. Carte « la définition d'une puissance » : pour n ≥ 1, aⁿ = a × a × … × a (n facteurs) ; a est la base, n l'exposant ; a¹ = a et, par convention, a⁰ = 1 (a ≠ 0) ; a² se lit « a au carré », a³ « a au cube » ; aⁿ n'est pas a × n (2⁵ = 32, 2 × 5 = 10) ; (−3)² = 9 mais −3² = −9 ; une puissance d'un nombre négatif est positive si l'exposant est pair, négative s'il est impair — 4-015", 0),
  ("C2. Vrai ou faux, 4 var. : 2⁵ = 2 × 5 (faux) ; (−2)⁴ est positif (vrai) ; −3² = 9 (faux : −9) ; 7⁰ = 0 (faux : 1) ; nombres tirés — 4-015", 4)],
  note="1 carte + 6 questions : « Lire une puissance » (dfe8ca79, étiquettes : « 5 exposant 3 », « 4 au cube ») va en Cours (phrase ↔ notation), puis C2."),
 dict(p=P1, g="Définition d'une puissance", r='définition', t='Méthodes', m=[], ecrire=[
  ("M1. Choix simple, 3 var., sans calcul : « Pour calculer (−3)⁴, on… » → multiplie −3 quatre fois par lui-même : le résultat est positif (pièges : calcule 3⁴ puis met un signe moins ; calcule −3 × 4 ; calcule 4 × 4 × 4) ; « Pour calculer −3⁴, on… » → calcule 3⁴, puis prend l'opposé (pièges : calcule (−3) × (−3) × (−3) × (−3) ; calcule −3 × 4 ; calcule 3 × 4, puis prend l'opposé) ; « Pour calculer 2 × 3², on… » → calcule d'abord 3², puis multiplie par 2 (pièges : calcule 2 × 3, puis met au carré ; calcule 2 × 3 × 2 ; calcule 2 × 3 + 2) ; nombres tirés — 4-015", 3)],
  note="3 questions, sans calcul : la base négative entre parenthèses, l'opposé d'une puissance, la puissance prioritaire sur le produit."),
 dict(p=P1, g="Définition d'une puissance", r='définition', t='Applications', m=[('3fe98dd9', 3, [0, 1, 2, 3, 4, 5, 6, 7]), ('d9f2003b', 2, [0, 1, 2, 3, 4, 5]), ('9f660581', 2, [0, 1])], ecrire=[
  ("A1. Saisie, 2 var. : valeur d'une puissance (2⁵, 3⁴, 4³, 5³, 10 exclu ; aⁿ ≤ 1 000) ; puissance d'un négatif d'exposant 3, 4 ou 5 ((−2)⁵ = −32, (−3)⁴ = 81) ; nombres tirés — 4-015", 2)],
  note="9 questions : puissance → produit, y compris (−k)ⁿ et −kⁿ (3fe98dd9) ; produit → puissance (d9f2003b) ; (−a)² et −a² (9f660581) ; puis la valeur d'une puissance et le signe d'un exposant impair (A1) : l'existant ne fait jamais calculer 2⁵ ni (−2)³."),
 dict(p=P1, g='Puissances de 10', r='puissances de 10', t='Cours', m=[], ecrire=[
  ("C3. Carte « les puissances de 10 » : pour n ≥ 1, 10ⁿ s'écrit 1 suivi de n zéros (10³ = 1 000, 10⁶ = un million) ; 10¹ = 10 ; 10⁰ = 1 ; k × 10ⁿ s'écrit k suivi de n zéros (7 × 10⁴ = 70 000) ; ne pas confondre 10ⁿ et 10 × n — 4-015", 0),
  ("C4. Vrai ou faux, 3 var. : 10⁴ = 40 (faux) ; 10⁶ = un million (vrai) ; 10⁰ = 0 (faux : 1) ; nombres tirés — 4-015", 3)],
  note="1 carte + 3 questions."),
 dict(p=P1, g='Puissances de 10', r='puissances de 10', t='Applications', m=[('2d8e7948', 2), ('ac0e5b62', 2), ('ae8ad17a', 2)], ecrire=[],
  note="6 questions : 10ⁿ en écriture décimale (2d8e7948) ; k × 10ⁿ en entier (ac0e5b62) et l'inverse, un entier sous la forme k × 10ⁿ (ae8ad17a). Pas de Méthodes : compter les zéros n'est pas une démarche à choisir."),
 dict(p=P1, g=None, r='Puissances : sens et écritures', t='Bilan',
  m=[('dfe8ca79', 1, [0, 1]), ('3fe98dd9', 1, [0, 1, 2, 3, 4, 5, 6, 7]), ('d9f2003b', 1, [0, 1, 2, 3, 4, 5]), ('9f660581', 1, [0, 1]), ('2d8e7948', 1), ('ac0e5b62', 1), ('ae8ad17a', 1)],
  ecrire=[("C2", 1), ("M1", 1), ("A1", 1), ("C4", 1)],
  note="7 de l'existant + 4 neufs → 11 questions ; au moins une par série de la partie ; bilan rangé sous « Puissances : sens et écritures », nœud commun à « définition » et « puissances de 10 »."),
 # ---------- Partie 2 : Calculer avec des puissances ----------
 dict(p=P2, g='Produit de puissances', r='produit de puissances', t='Cours', m=[('50c3bc2f', 2, [0, 2]), ('31f959ed', 2, [0, 1]), ('2e9b26b0', 1, [3])], ecrire=[
  ("C5. Carte « multiplier des puissances » : aᵐ × aⁿ = aᵐ⁺ⁿ (on compte les facteurs : 2³ × 2² = 2⁵) ; aⁿ × bⁿ = (a × b)ⁿ (2³ × 5³ = 10³) ; a × aⁿ = aⁿ⁺¹ (a = a¹) ; aucune règle pour aᵐ + aⁿ ni pour aᵐ × bⁿ quand bases et exposants diffèrent : on calcule chaque puissance — 4-016, 4-017", 0)],
  note="1 carte + 5 questions : les deux règles en choix (50c3bc2f v0, v2, 3e), vrai ou faux sans règle (31f959ed v0 : 2³ × 3² ≠ 6⁵ ; v1 : 2³ + 2⁴ ≠ 2⁷, 3e), (a × b)ⁿ en choix (2e9b26b0 v3 : un « à savoir », il va en Cours). Écartés : les variations à quotient ou exposant négatif (3e)."),
 dict(p=P2, g='Produit de puissances', r='produit de puissances', t='Méthodes', m=[('78029184', 2, [2, 3]), ('58e55361', 2, [0, 1])], ecrire=[
  ("M2. Choix simple, 3 var., sans calcul : « Pour écrire 3⁴ × 3⁵ sous la forme d'une seule puissance, on… » → ajoute les exposants (pièges : multiplie les exposants ; multiplie les bases et ajoute les exposants ; ne peut pas, les exposants diffèrent) ; « Pour écrire a × a⁴ sous la forme d'une seule puissance, on… » → écrit a = a¹, puis ajoute les exposants (pièges : garde a⁴ ; écrit 4a ; multiplie les exposants 1 et 4) ; « Pour calculer (2 × 5)³, on… » → calcule 2 × 5 = 10, puis 10³ (pièges : calcule 2 × 5³ ; calcule 2³ × 5 ; calcule 2 × 5 × 3) ; nombres tirés — 4-016, 4-017", 3)],
  note="7 questions : quelle règle (78029184 v2 : aⁿ × bⁿ ; v3 : une somme, aucune règle, 3e) ; regrouper 2ⁿ × 5ⁿ pour calculer sans calculatrice (58e55361, 3e) ; puis M2 : les exposants à ajouter, le facteur sans exposant écrit, la puissance d'un produit. Écartées : 78029184 v0 (exposant négatif) et v1 (quotient)."),
 dict(p=P2, g='Produit de puissances', r='produit de puissances', t='Applications', m=[('27d0361f', 2), ('de2cd6a1', 2), ('2e9b26b0', 3, [0, 1, 2])], ecrire=[
  ("A2. Saisie, 2 var. : a × aⁿ et aᵐ × aⁿ × aᵖ sous la forme d'une seule puissance (base nombre ou lettre) ; nombres tirés — 4-016", 2)],
  note="9 questions : aᵐ × aⁿ (27d0361f, base nombre ou lettre) ; 10ᵐ × 10ⁿ (de2cd6a1) ; (a × b)ⁿ, aⁿ × bⁿ, 2ⁿ × 5ⁿ (2e9b26b0 v0–v2) ; puis A2 : le facteur sans exposant et trois facteurs, que l'existant ne tire jamais."),
 dict(p=P2, g='Problèmes avec des puissances', r='Puissances : calculs', t='Problèmes', m=[('0fe6015f', 5, [0, 1, 2, 3, 4])], ecrire=[],
  note="5 questions : bactéries qui doublent, message transféré, codes d'un cadenas, volume d'un cube d'arête 10ᵏ, pliages (choix de l'expression). Pas de Méthodes : la question « quelle puissance ? » est déjà dans chaque problème (2^?, 3^?, 10^?)."),
 dict(p=P2, g=None, r='Puissances : calculs', t='Bilan',
  m=[('50c3bc2f', 1, [0, 2]), ('31f959ed', 1, [0, 1]), ('78029184', 1, [2, 3]), ('58e55361', 1, [0, 1]), ('27d0361f', 1), ('de2cd6a1', 1), ('2e9b26b0', 1, [0, 1, 2]), ('0fe6015f', 2, [0, 1, 2, 3, 4])],
  ecrire=[("M2", 1), ("A2", 1)],
  note="9 de l'existant + 2 neufs → 11 questions ; au moins une par série de la partie ; bilan rangé sous « Puissances : calculs », parent de « produit de puissances »."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["5"]).
PREPARATION = [
 dict(titre='Carrés et cubes de 5e',
  m=[('3107454a', 2), ('7b08589b', 1, [0, 1]), ('5edc1514', 1), ('9d9b2301', 2, [0, 1, 2, 3])],
  note="6 questions de 5e : calculer un carré (3107454a), 10³ (7b08589b), le nombre positif de carré donné (5edc1514), carrés et cubes dans un calcul avec priorités (9d9b2301). Aucun Cours de 5e sur les puissances (chantier series-5e-puissances à faire) : à ajouter en tête quand il existera."),
]

# Modèles publiés repris sans erreur prévue : erreurs prévues ajoutées dans le lot.
COMPLETER = {
 '3fe98dd9': "v0 à v5 (a × n au lieu du produit ; un facteur de trop ou de moins ; a + a + … + a) — v6, v7 en ont déjà",
 'd9f2003b': "v0 à v5 (exposant faux d'une unité ; n × a ; a × n écrit comme puissance de n)",
 '9f660581': "v0 ((−a)² : −a², 2 × (−a), a² sans le signe… le résultat négatif) ; v1 (−a² : a², −2a, 2a)",
 '2d8e7948, ac0e5b62, ae8ad17a': "puissances de 10 (un zéro de trop ou de moins ; 10 × n ; k × 10ⁿ écrit k suivi de n − 1 zéros, ou exposant = nombre de chiffres)",
 '27d0361f, de2cd6a1': "produit de puissances (exposants multipliés ; exposant le plus grand ; base au carré)",
 '2e9b26b0': "v0 à v2 (un seul facteur élevé à la puissance ; exposants ajoutés ou doublés ; 2ⁿ × 5ⁿ = 10²ⁿ) — v3 est un choix",
 '0fe6015f': "v0 à v3 (exposant décalé d'une unité ; 2 × n au lieu de 2ⁿ ; volume = 10ᵏ × 3) — v4 est un choix",
}

ECARTES = {
 'bb9cff7b, 5b627bb7 (3e)': "aᵐ × aⁿ et 10ᵐ × 10ⁿ avec exposants négatifs : 3e ; les modèles de 4e font le même calcul",
 '3ec2075b (carte de 3e)': "règles avec le quotient : remplacée par la carte C5, aux seules règles de 4e",
 '69b33e85, dc68386c, 8b213d74… (3e)': "quotients et exposants négatifs : 3e",
 '8fb1a23a, f6d63dfa, fbb2d0da, 04b1cc7f… (2de)': "modèles de Seconde, plus loin que le BO de 4e ; A1 et M1 couvrent valeur, signe et priorités",
}

PLUS_LOIN = "Pas d'approfondissement du BO pour ces points, ni de démonstration ni d'algorithme : pas de série « Pour aller plus loin », ni Démonstrations, ni Algorithmes."


def total():
    n_tot = 0
    for s in S:
        n = sum(e[1] for e in s['m']) + sum(e[1] for e in s['ecrire'])
        n_tot += n
        print(f"{s['p'][:12]:12} {s['g'] or 'Bilan':30} {s['t']:13} {n}")
    for p in PREPARATION:
        n = sum(e[1] for e in p['m'])
        n_tot += n
        print(f"Préparation · {p['titre'][:40]:40} {n}")
    cartes = sum(1 for s in S for e in s['ecrire'] if e[1] == 0) + sum(1 for p in PREPARATION for e in p['m'] if e[1] == 0)
    neufs = sum(1 for s in S for e in s['ecrire'] if '.' in e[0][:4])
    print('Total', n_tot, 'questions, plus', cartes, 'cartes ;', len(S) + len(PREPARATION), 'séries ;', neufs, 'modèles à écrire')


def li(x):
    return f"<li>{html.escape(x)}</li>"


def mods(m):
    out = []
    for e in m:
        v = f", variations {', '.join(map(str, e[2]))}" if len(e) > 2 else ""
        q = "carte" if e[1] == 0 else f"×{e[1]}"
        out.append(f"<code>{e[0]}</code> {q}{v}")
    return " · ".join(out)


if __name__ == '__main__':
    if '--total' in sys.argv:
        total()
        sys.exit(0)
    o = ["<h2>Découpage et composition</h2>",
         "<p>Chapitre 5 de 4e, 4 points : 4-015 (définir les puissances d'exposant positif), 4-016 (multiplier des puissances d'un même nombre), 4-017 (multiplier des puissances d'un même exposant), 4-018 (problèmes avec des puissances). "
         "Deux parties : Écrire et lire une puissance (bilan sous « Puissances : sens et écritures ») ; Calculer avec des puissances (bilan sous « Puissances : calculs »). Titres : <i>4e · &lt;groupe&gt; · &lt;type&gt;</i> ; bilans : <i>4e · &lt;partie&gt; · Bilan</i>. "
         "Le BO ne liste ni démonstration ni algorithme pour ces points. Modèles de 3e (<code>50c3bc2f</code>, <code>31f959ed</code>, <code>78029184</code>, <code>58e55361</code>) : seulement leurs variations sans quotient ni exposant négatif.</p>",
         "<table><tr><th>Partie</th><th>Groupe</th><th>Notion</th><th>Type</th><th>Modèles publiés</th><th>À écrire</th><th>Recommandation</th></tr>"]
    for s in S:
        ecr = [e[0] + (f" ×{e[1]}" if e[1] and '.' not in e[0][:4] else '') for e in s['ecrire']]
        o.append("<tr>" + "".join(f"<td>{c}</td>" for c in [
            html.escape(s['p']), html.escape(s['g'] or '—'), html.escape(s['r']), s['t'], mods(s['m']) or '—',
            "<ul>" + "".join(li(x) for x in ecr) + "</ul>" if ecr else '—', html.escape(s['note'])]) + "</tr>")
    o.append("</table><h3>Préparation (niveau 5)</h3><ul>")
    for p in PREPARATION:
        o.append(f"<li><b>{html.escape(p['titre'])}</b> : {mods(p['m'])} — {html.escape(p['note'])}</li>")
    o.append("</ul><h3>Publiés à compléter (erreurs prévues)</h3><ul>")
    o += [f"<li><code>{k}</code> : {html.escape(v)}</li>" for k, v in COMPLETER.items()]
    o.append("</ul><h3>Écartés</h3><ul>")
    o += [f"<li><code>{html.escape(k)}</code> : {html.escape(v)}</li>" for k, v in ECARTES.items()]
    o.append(f"</ul><p>{html.escape(PLUS_LOIN)}</p><h2>Les modèles publiés retenus</h2>")
    print("\n".join(o))
