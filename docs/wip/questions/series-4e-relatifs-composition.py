# Découpage et composition des séries de « Prévoir le signe : multiplier et diviser les relatifs » (4e)
# m = (id8, quantité[, variations]) ; « ecrire » = modèles à écrire (id provisoire, quantité) ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Sortie : l'introduction HTML de la page à cocher (python3 <ce fichier> > intro.html) ;
# `python3 <ce fichier> --total` : nombre de questions par série et total (jamais compté à la main).
import html
import sys

P1 = 'Multiplier et diviser'
P2 = 'Enchaîner des calculs'
S = [
 # ---------- Partie 1 : Multiplier et diviser ----------
 dict(p=P1, g='Multiplier', r='produit', t='Cours', m=[], ecrire=[
  ("C1. Carte « Multiplier et diviser des relatifs » : le produit (ou le quotient) de deux nombres de même signe est positif, de signes contraires est négatif ; on multiplie (divise) ensuite les distances à zéro ; (−3) × 4 = −12, (−3) × (−4) = 12, (−12) ÷ 4 = −3 ; un produit de plusieurs facteurs non nuls est positif si le nombre de facteurs négatifs est pair, négatif s'il est impair ; un produit qui a un facteur nul est nul — 4-001", 0),
  ("C2. Vrai ou faux, 4 var. : le produit de deux nombres négatifs est négatif (faux) ; (−5) × 3 et 5 × (−3) sont égaux (vrai) ; (−2) × (−3) × (−4) est positif (faux : trois facteurs négatifs) ; (−1) × a est l'opposé de a (vrai) ; nombres tirés — 4-001", 4)],
  note="1 carte + 4 questions."),
 dict(p=P1, g='Multiplier', r='produit', t='Méthodes', m=[], ecrire=[
  ("M1. Choix simple, 3 var. : « Pour trouver le signe de (−2) × 7 × (−5) × (−1) × 3, on… » → compte les facteurs négatifs (pièges : regarde le premier facteur ; compte tous les signes −, ceux des parenthèses compris, deux fois ; calcule le produit d'abord) ; « (−8) × 0 × (−3) : quel signe ? » → ni l'un ni l'autre, le produit est nul (piège : positif car deux facteurs négatifs) ; « (−4) × (−6) = ? : par quoi commencer ? » → le signe, puis 4 × 6 (pièges : −4 × −6 = −24 car « moins par moins » ; additionner les signes) — 4-001", 3)],
  note="3 questions, sans calcul."),
 dict(p=P1, g='Multiplier', r='produit', t='Démonstrations', m=[], ecrire=[
  ("D1. Étapes à ranger, 2 var. : pourquoi (−3) × (−4) = 12 : (−3) × 4 = −12 (un seul facteur négatif) ; (−3) × (4 + (−4)) = (−3) × 0 = 0 ; par distributivité, (−3) × 4 + (−3) × (−4) = 0 ; donc (−3) × (−4) est l'opposé de −12, soit 12 ; seconde variation avec (−1) × (−1) = 1, nombres tirés — 4-001 (le BO : « grâce à la distributivité, dans le cas où les deux facteurs sont négatifs »)", 2)],
  note="2 questions : la seule démonstration du BO de ces points."),
 dict(p=P1, g='Multiplier', r='produit', t='Applications', m=[('4bee24f9', 1), ('ace89247', 2, [0, 1, 2, 3, 4, 5, 6, 7]), ('74a31e06', 1), ('aa8d6e3b', 1), ('2da974f7', 3, [0, 1, 2])], ecrire=[],
  note="8 questions : signe d'un produit de 2, 3, 4 facteurs (4bee24f9, 74a31e06, aa8d6e3b), signe d'un facteur manquant (ace89247), puis calculer (−a) × b, (−a) × (−b), a × (−b) (2da974f7)."),
 dict(p=P1, g='Diviser', r='quotient', t='Cours', m=[], ecrire=[
  ("C3. Vrai ou faux, 3 var. : le quotient de deux nombres négatifs est positif (vrai) ; (−20) ÷ 4 = 5 (faux) ; la règle des signes du quotient est la même que celle du produit (vrai) ; nombres tirés — 4-002", 3)],
  note="3 questions (la règle est dans la carte C1)."),
 dict(p=P1, g='Diviser', r='quotient', t='Applications', m=[('4d13f5d6', 1), ('4b07cd65', 2, [0, 1]), ('995bd551', 3, [0, 1, 2])], ecrire=[],
  note="6 questions : signe d'un quotient (4d13f5d6), signe d'un terme manquant (4b07cd65), puis calculer (995bd551)."),
 dict(p=P1, g='Somme de deux opposés', r='sommes', t='Cours', m=[], ecrire=[
  ("C4. Vrai ou faux, 3 var. : −7,5 + 7,5 = 0 (vrai) ; l'opposé de −4 est 4 (vrai) ; −a est toujours un nombre négatif (faux) ; nombres tirés — 4-082", 3)],
  note="3 questions."),
 dict(p=P1, g='Somme de deux opposés', r='sommes', t='Applications', m=[('92be516e', 3, [0, 1, 2])], ecrire=[],
  note="3 questions : −x + x, −x + ? = 0, −x + b + x (automatisme du BO)."),
 dict(p=P1, g='Tester un signe', r='instructions conditionnelles', t='Algorithmes', m=[('6c9c9649', 3, [0, 1, 2]), ('c3db6174', 1, [2])], ecrire=[
  ("AL1. Choix simple, 2 var. : « Le programme doit dire « négatif » quand le produit nombre1 × nombre2 est négatif. Quelle condition ? » → nombre1 × nombre2 < 0 (pièges : > 0, nombre1 < 0, nombre1 < 0 et nombre2 < 0) ; même question pour le quotient positif — 4-065", 2)],
  note="6 questions : lire une condition, la choisir (6c9c9649), écrire « s'il gèle » (température < 0, c3db6174 v2), puis AL1 : la condition qui décide du signe."),
 dict(p=P1, g=None, r='Relatifs : calculs', t='Bilan',
  m=[('ace89247', 1, [0, 1, 2, 3, 4, 5, 6, 7]), ('74a31e06', 1), ('aa8d6e3b', 1), ('2da974f7', 2, [0, 1, 2]), ('4b07cd65', 1, [0, 1]), ('995bd551', 2, [0, 1, 2]), ('92be516e', 1, [1, 2])],
  ecrire=[("C2", 1), ("M1", 1), ("C3", 1), ("C4", 1)],
  note="9 de l'existant + 4 neufs → 13 questions ; au moins une par série de la partie, sans algorithme ni démonstration (D1 et AL1 exclus)."),
 # ---------- Partie 2 : Enchaîner des calculs ----------
 dict(p=P2, g='Enchaîner des opérations', r='Relatifs : calculs', t='Cours', m=[], ecrire=[
  ("C5. Carte « Enchaîner des opérations avec des relatifs » : les priorités ne changent pas : parenthèses, puis × et ÷, puis + et − ; à priorité égale, de gauche à droite ; à chaque opération, règle des signes ; (−2) + 3 × (−4) = (−2) + (−12) = −14 ; (−12) ÷ (−3) × 2 = 4 × 2 = 8 — 4-003", 0),
  ("C6. Vrai ou faux, 4 var. : dans (−2) + 3 × (−4), on commence par (−2) + 3 (faux) ; (−8) ÷ 2 × (−2) = 2 (faux : de gauche à droite, 8) ; (−5 − 3) × 2 = −16 (vrai) ; 4 − (−3) × 2 = 14 (faux : 10) ; nombres tirés — 4-003", 4)],
  note="1 carte + 4 questions."),
 dict(p=P2, g='Enchaîner des opérations', r='Relatifs : calculs', t='Méthodes', m=[], ecrire=[
  ("M2. Choix simple, 3 var. : « Pour calculer 7 − 4 × (−3), on commence par… » → 4 × (−3) (pièges : 7 − 4 ; le signe du résultat ; −3 × 7) ; « (−6 + 2) × (−5) » → la parenthèse (−6 + 2) ; « (−24) ÷ 4 × (−2) » → (−24) ÷ 4, de gauche à droite (piège : 4 × (−2) d'abord) — 4-003", 3)],
  note="3 questions, sans calcul."),
 dict(p=P2, g='Enchaîner des opérations', r='Relatifs : calculs', t='Applications', m=[], ecrire=[
  ("A1. Calculer, une case, 4 var. : a + b × c ; (a + b) × c ; a × b − c × d ; a ÷ b × c, avec des relatifs tirés (au moins un négatif dans chaque opération). Erreurs prévues : priorité oubliée (de gauche à droite), signe du produit faux, − (−) lu comme −, à priorité égale de droite à gauche — 4-003", 4)],
  note="4 questions."),
 dict(p=P2, g='Enchaîner des opérations', r='Relatifs : calculs', t='Problèmes', m=[], ecrire=[
  ("P1. Une case, 3 var. : la température baisse de b °C par heure pendant n heures depuis a °C (a − b × n, négative) ; un QCM de N questions : +3 par bonne réponse, −2 par mauvaise, k bonnes (score 3k − 2(N − k), parfois négatif) ; moyenne de températures relevées, négatives et positives (somme ÷ effectif, entière). Erreurs prévues : signe oublié, (a − b) × n, mauvais nombre de mauvaises réponses — 4-003", 3)],
  note="3 questions."),
 dict(p=P2, g='Lire et écrire un calcul', r="écriture d'une expression", t='Cours', m=[], ecrire=[
  ("C7. Vrai ou faux, 3 var. : (3 + 5) × 2 est un produit (vrai) ; 3 + 5 × 2 est un produit (faux : la dernière opération est l'addition) ; « le quotient de 12 par la somme de 2 et 4 » s'écrit 12 ÷ 2 + 4 (faux) ; nombres tirés — 4-004", 3)],
  note="3 questions."),
 dict(p=P2, g='Lire et écrire un calcul', r="écriture d'une expression", t='Méthodes', m=[], ecrire=[
  ("M3. Choix simple, 2 var. : « Pour nommer le calcul (a − b) ÷ c, on cherche d'abord… » → la dernière opération effectuée (pièges : la première de gauche à droite ; l'opération entre parenthèses ; le plus grand nombre) ; « Pour écrire « le produit de a par la différence de b et c », il faut… » → des parenthèses autour de b − c (pièges : aucune parenthèse ; des parenthèses autour de a × b) — 4-073", 2)],
  note="2 questions, sans calcul."),
 dict(p=P2, g='Lire et écrire un calcul', r="écriture d'une expression", t='Applications', m=[('25c02016', 4, [0, 1, 2, 3]), ('78feafed', 4, [0, 1, 2, 3])], ecrire=[],
  note="8 questions : lire un calcul (25c02016), puis l'écrire à partir de la phrase (78feafed)."),
 dict(p=P2, g=None, r='Nombres et calculs', t='Bilan',
  m=[('25c02016', 1, [0, 1, 2, 3]), ('78feafed', 2, [0, 1, 2, 3])],
  ecrire=[("C6", 1), ("M2", 1), ("A1", 2), ("P1", 2), ("C7", 1), ("M3", 1)],
  note="3 de l'existant + 8 neufs → 11 questions ; bilan rangé sous « Nombres et calculs », seul nœud commun à « Relatifs : calculs » et « écriture d'une expression » (sous « Entiers : priorités opératoires »)."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["5"]).
PREPARATION = [
 dict(titre="Additionner et soustraire des relatifs", m=[('32469cec', 2, [0, 1, 2]), ('1d41e370', 2, [0, 1, 2, 3]), ('8c7942e4', 1, [0, 1, 2, 3]), ('b92b4b51', 1, [0, 1])],
  note="6 questions de 5e : somme de deux relatifs, soustraire (cas général), simplifier les doubles signes, somme de plusieurs relatifs."),
 dict(titre="Priorités opératoires", m=[('8e571049', 2, [0, 1])],
  note="2 questions de 5e, sur des entiers : a + b × c, a − (b + c)."),
]

# Modèles publiés repris sans erreur prévue (variations retenues, numérotées depuis 0) : erreurs prévues ajoutées dans le lot.
COMPLETER = {
 '2da974f7': "variations 0 à 2 (signe oublié, a + b au lieu de a × b)",
 '995bd551': "variations 0 à 2 (signe oublié, produit au lieu du quotient)",
 '92be516e': "variations 0 à 2 (−2x, −x au lieu de x, b + 2x…)",
 '78feafed': "variations 0 à 3 (parenthèses oubliées ou mal placées, ordre des termes du quotient)",
 '32469cec, 1d41e370, 8c7942e4, b92b4b51, 8e571049': "Préparation (5e) : à compléter aussi ? Recommandation : oui, même lot",
}

ECARTES = {
 '5d515eb1 (Traduire une phrase, une opération)': "sans point, une seule opération : niveau 5e ; 78feafed fait la même chose avec deux opérations",
 '8b6f9e98, 81ab97a2 (instructions conditionnelles, 4-066)': "point 4-066 rangé au chapitre 7 (« si AB² + AC² = BC² alors… »)",
 '6c9c9649 v3 (au moins t ans)': "condition ⩾ écrite avec > et t − 1 : loin du signe ; v0 à v2 suffisent",
 'c3db6174 v0, v1 (multiple, âge)': "reste de la division, âge ⩾ : loin du signe ; v2 (gel, < 0) gardée",
 'modèles de 5e de sommes (6e44d741, 469f1c9d, droites graduées…)': "5e : seuls les plus utiles vont en Préparation",
 'tableaux de signes de 2de (6bb5ff09, 5c0ae49c…)': "niveau suivant, non repris",
}

PLUS_LOIN = "Pas d'approfondissement du BO pour ces points : pas de série « Pour aller plus loin »."


def total():
    n_tot = 0
    for s in S:
        n = sum(e[1] for e in s['m']) + sum(e[1] for e in s['ecrire'])
        n_tot += n
        print(f"{s['p'][:12]:12} {s['g'] or 'Bilan':26} {s['t']:15} {n}")
    for p in PREPARATION:
        n = sum(e[1] for e in p['m'])
        n_tot += n
        print(f"Préparation · {p['titre']:38} {n}")
    cartes = sum(1 for s in S for e in s['ecrire'] if e[1] == 0)
    print('Total', n_tot, 'questions, plus', cartes, 'cartes ;', len(S) + len(PREPARATION), 'séries')


def li(x):
    return f"<li>{html.escape(x)}</li>"


def mods(m):
    out = []
    for e in m:
        v = f", variations {', '.join(map(str, e[2]))}" if len(e) > 2 else ""
        out.append(f"<code>{e[0]}</code> ×{e[1]}{v}")
    return " · ".join(out)


if __name__ == '__main__':
    if '--total' in sys.argv:
        total()
        sys.exit(0)
    o = ["<h2>Découpage et composition</h2>",
         "<p>Chapitre 1 de 4e, 7 points : 4-001 (multiplier), 4-002 (diviser), 4-082 (somme des opposés, automatisme), 4-003 (enchaînement d'opérations), 4-004 et 4-073 (vocabulaire : lire et écrire un calcul), 4-065 (représenter des conditions simples). "
         "Deux parties : Multiplier et diviser (bilan rangé sous « Relatifs : calculs ») ; Enchaîner des calculs (bilan sous « Nombres et calculs », seul nœud commun à « Relatifs : calculs » et « écriture d'une expression »). Titres : <i>4e · &lt;groupe&gt; · &lt;type&gt;</i> ; bilans : <i>4e · Multiplier et diviser · Bilan</i>, <i>4e · Enchaîner des calculs · Bilan</i>.</p>",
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
