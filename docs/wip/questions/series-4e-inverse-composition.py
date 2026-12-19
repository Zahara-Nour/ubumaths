# Découpage et composition des séries de « Diviser par une fraction : l'inverse » (4e)
# m = (id8, quantité[, variations]) ; « ecrire » = modèles à écrire (id provisoire, quantité ; 0 = carte) ;
# « note » = recommandation. Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Sortie : l'introduction HTML de la page à cocher (python3 <ce fichier> > intro.html) ;
# `python3 <ce fichier> --total` : nombre de questions par série et total (jamais compté à la main).
import html
import sys

P1 = "L'inverse et la division"
P2 = 'Calculer et résoudre avec des fractions'
S = [
 # ---------- Partie 1 : L'inverse et la division ----------
 dict(p=P1, g="Inverse d'un nombre", r='inverse', t='Cours', m=[('62eae788', 1, [2])], ecrire=[
  ("C1. Carte « l'inverse d'un nombre » : deux nombres sont inverses quand leur produit vaut 1 ; l'inverse de a (a ≠ 0) se note 1/a ; l'inverse de a/b est b/a ; 0 n'a pas d'inverse ; ne pas confondre avec l'opposé (opposé de 4 : −4 ; inverse de 4 : 1/4 = 0,25) ; un nombre et son inverse ont le même signe (inverse de −2/3 : −3/2) — 4-010", 0),
  ("C2. Vrai ou faux, 4 var. : 4 et 0,25 sont inverses (vrai : 4 × 0,25 = 1) ; l'inverse de 5 est −5 (faux : c'est l'opposé) ; l'inverse de −2/3 est 3/2 (faux : −3/2) ; 0 a un inverse (faux) ; nombres tirés — 4-010", 4)],
  note="1 carte + 5 questions : 62eae788 v2 (« l'inverse de a est… », choix) est un « à savoir » : il va en Cours."),
 dict(p=P1, g="Inverse d'un nombre", r='inverse', t='Méthodes', m=[], ecrire=[
  ("M1. Choix simple, 3 var., sans calcul : « Pour trouver l'inverse de 0,4, on… » → écrit 0,4 = 4/10, puis renverse la fraction (pièges : change le signe ; écrit 4 ; écrit 0,04) ; « L'inverse de −3/5 : on… » → renverse la fraction et garde le signe (pièges : enlève le signe ; change le signe sans renverser ; renverse et change le signe) ; « Pour savoir si 2/7 et 3,5 sont inverses, on… » → calcule leur produit et regarde s'il vaut 1 (pièges : leur somme vaut 0 ; on compare les chiffres ; leur différence vaut 1) — 4-011", 3)],
  note="3 questions : un décimal à écrire en fraction, le signe, vérifier par le produit."),
 dict(p=P1, g="Inverse d'un nombre", r='inverse', t='Applications', m=[('62eae788', 2, [0, 1]), ('4115768c', 3, [0, 1, 2])], ecrire=[
  ("A1. Saisie, 3 var. : inverse d'un entier négatif (−n → −1/n) ; d'une fraction négative (−a/b → −b/a) ; d'un décimal négatif (−0,25 → −4 ; −0,4 → −5/2) ; nombres tirés — 4-011", 3)],
  note="8 questions : compléter a × ? = 1, inverse d'un décimal (62eae788 v0, v1) ; inverse d'un entier, de 1/a, de a/b (4115768c) ; puis les nombres négatifs (A1), que l'existant ne tire jamais."),
 dict(p=P1, g='Diviser des fractions', r='division', t='Cours', m=[], ecrire=[
  ("C3. Carte « diviser par une fraction » : diviser par un nombre non nul, c'est multiplier par son inverse ; a/b ÷ c/d = a/b × d/c ; une fraction « à étages » se lit comme une division ; a/b ÷ n = a/(b × n) ; le signe par la règle des signes ; exemple 2/3 ÷ 4/5 = 2/3 × 5/4 = 10/12 = 5/6 — 4-012", 0),
  ("C4. Vrai ou faux, 4 var. : a/b ÷ c/d = a/b × d/c (vrai) ; a/b ÷ c/d = b/a × c/d (faux : on renverse la seconde) ; diviser par 1/2, c'est multiplier par 2 (vrai) ; (−a/b) ÷ (−c/d) est négatif (faux) ; nombres tirés — 4-012", 4)],
  note="1 carte + 4 questions."),
 dict(p=P1, g='Diviser des fractions', r='division', t='Méthodes', m=[], ecrire=[
  ("M2. Choix simple, 3 var., sans calcul : « Pour calculer 2/3 ÷ 4/5, on… » → multiplie 2/3 par 5/4 (pièges : multiplie 3/2 par 4/5 ; divise 2 par 4 et 3 par 5 ; met au même dénominateur) ; « Pour calculer la fraction à étages (2/3)/(4/5), on… » → la lit 2/3 ÷ 4/5, puis multiplie par l'inverse (pièges : multiplie les quatre nombres ; divise 2 par 3 et 4 par 5 ; multiplie 2/3 par 4/5) ; « Pour calculer 3/4 ÷ 5, on… » → multiplie 3/4 par 1/5, donc le dénominateur par 5 (pièges : divise 3 et 4 par 5 ; multiplie le numérateur par 5 ; multiplie 3/4 par 5) — 4-012", 3)],
  note="3 questions, sans calcul : division de deux fractions, fraction à étages, fraction divisée par un entier."),
 dict(p=P1, g='Diviser des fractions', r='division', t='Applications', m=[('30a906e7', 1), ('2cefbf89', 1), ('3527eaae', 1), ('9c8d35a9', 1), ('a395f569', 1)], ecrire=[
  ("A2. Saisie, 3 var. : (−a/b) ÷ c/d ; a/b ÷ (−c/d) ; (−a/b) ÷ (−n) ; résultat simplifié ; nombres tirés — 4-012", 3)],
  note="8 questions : a/b ÷ c/d avec « ÷ » (30a906e7) et à étages (2cefbf89) ; a/b ÷ n (3527eaae, 9c8d35a9) ; n ÷ a/b (a395f569) ; puis les signes (A2) : l'existant ne divise que des positifs."),
 dict(p=P1, g=None, r='Fractions : calculs', t='Bilan',
  m=[('62eae788', 1, [0, 1, 2]), ('4115768c', 1, [0, 1, 2]), ('30a906e7', 1), ('2cefbf89', 1), ('a395f569', 1), ('3527eaae', 1)],
  ecrire=[("C2", 1), ("M1", 1), ("A1", 1), ("C4", 1), ("M2", 1), ("A2", 1)],
  note="6 de l'existant + 6 neufs → 12 questions ; au moins une par série de la partie ; bilan rangé sous « Fractions : calculs », nœud commun à « inverse » et « division »."),
 # ---------- Partie 2 : Calculer et résoudre avec des fractions ----------
 dict(p=P2, g='Calculs avec des fractions', r='Fractions : calculs', t='Cours', m=[], ecrire=[
  ("C5. Carte « calculer une expression avec des fractions » : mêmes priorités qu'avec les entiers (parenthèses, puis × et ÷, puis + et −) ; le même dénominateur ne sert qu'à additionner et soustraire ; simplifier à chaque étape ; exemples 1/2 + 3/4 × 2/3 = 1/2 + 1/2 = 1 et (1/2 + 1/3) ÷ 5/6 = 5/6 ÷ 5/6 = 1 — 4-013", 0),
  ("C6. Vrai ou faux, 3 var. : pour calculer a/b + c/d × e/f, on commence par l'addition (faux) ; dans (a/b + c/b) × e/f, on calcule d'abord la parenthèse (vrai) ; pour calculer a/b − c/d ÷ e/f, on met d'abord les trois fractions au même dénominateur (faux) ; nombres tirés — 4-013", 3)],
  note="1 carte + 3 questions."),
 dict(p=P2, g='Calculs avec des fractions', r='Fractions : calculs', t='Méthodes', m=[], ecrire=[
  ("M3. Choix simple, 3 var., sans calcul : « Pour calculer a/b − c/d × e/f, on commence par… » → le produit (pièges : la soustraction ; mettre les trois au même dénominateur ; de gauche à droite) ; « (a/b + c/d) ÷ e/f : par quoi commencer ? » → la somme, au même dénominateur (pièges : diviser chaque fraction par e/f sans parenthèse ; inverser a/b ; multiplier par e/f) ; « a/b ÷ c/d + e/f : par quoi commencer ? » → la division, en multipliant par d/c (pièges : l'addition c/d + e/f ; le même dénominateur pour les trois ; inverser e/f) — 4-013", 3)],
  note="3 questions, sans calcul : la priorité, la parenthèse, la division avant l'addition."),
 dict(p=P2, g='Calculs avec des fractions', r='Fractions : calculs', t='Applications', m=[('a270c7aa', 4, [0, 1, 2, 3])], ecrire=[
  ("A3. Saisie, 3 var. : a/b + c/d ÷ e/f ; (a/b − c/d) ÷ e/f ; a/b ÷ c/d − e/f ; résultat simplifié ; nombres tirés — 4-013", 3)],
  note="7 questions : a270c7aa (4 var., sommes, différences et produits, avec et sans parenthèses), puis A3, avec une division : l'existant n'en a pas."),
 dict(p=P2, g='Problèmes avec des fractions', r='Fractions : calculs', t='Méthodes', m=[('13c81b90', 3, [0, 1, 2]), ('845e4c44', 1, [0, 1]), ('92d75bb7', 1, [0, 1])], ecrire=[],
  note="5 questions de 3e, sans calcul : quelle opération (× ou ÷ par une fraction, 13c81b90) ; la fraction d'un reste (845e4c44) ; la fraction qui reste pour « les autres » (92d75bb7)."),
 dict(p=P2, g='Problèmes avec des fractions', r='Fractions : calculs', t='Problèmes', m=[('05818fa0', 3, [0, 1, 2]), ('93998734', 3, [0, 1, 2]), ('ac63bdae', 2, [0, 1, 2])], ecrire=[],
  note="8 questions : argent dépensé puis reste, verres remplis (÷ par une fraction), la longueur de la ficelle (÷) (05818fa0) ; les élèves de 3e, l'argent de départ, la capacité du réservoir (93998734, 3e) ; ce qui reste de la tarte (ac63bdae, 3e)."),
 dict(p=P2, g=None, r='Fractions : calculs', t='Bilan',
  m=[('a270c7aa', 1, [0, 1, 2, 3]), ('13c81b90', 1, [0, 1, 2]), ('845e4c44', 1, [0, 1]), ('92d75bb7', 1, [0, 1]), ('05818fa0', 2, [0, 1, 2]), ('93998734', 1, [0, 1, 2]), ('ac63bdae', 1, [0, 1, 2])],
  ecrire=[("C6", 1), ("M3", 1), ("A3", 1)],
  note="8 de l'existant + 3 neufs → 11 questions ; au moins une par série de la partie ; bilan rangé sous « Fractions : calculs »."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["5", "6"]).
PREPARATION = [
 dict(titre='Additionner et soustraire des fractions',
  m=[('eff1e5f7', 0), ('71ee6212', 1, [0, 1]), ('ae988cc8', 1), ('e100ea6c', 1), ('2af592ca', 1), ('176e619d', 1, [0, 1])],
  note="1 carte de cours de 6e (additionner et soustraire des fractions) puis 5 questions de 5e : même dénominateur, dénominateurs multiples, entier plus fraction. C'est ce que demandent les expressions (4-013) et les problèmes (4-014). La multiplication des fractions est au chapitre 2 de l'année, pas en Préparation."),
]

# Modèles publiés repris sans erreur prévue : erreurs prévues ajoutées dans le lot.
COMPLETER = {
 '4115768c': "v0 à v2 (l'opposé ; la fraction recopiée ; seul le numérateur ou le dénominateur renversé)",
 '62eae788': "v0, v1 (l'opposé ; le nombre recopié ; 1 − x) — v2 est un choix : pas d'erreur prévue",
 '30a906e7, 2cefbf89, 3527eaae, 9c8d35a9, a395f569': "quotients (première fraction renversée ; numérateurs et dénominateurs divisés terme à terme, ou produit sans renverser ; a/b ÷ n : numérateur et dénominateur divisés ou numérateur multiplié)",
 'a270c7aa': "v0 à v3 (de gauche à droite ; parenthèses ignorées ; même dénominateur pour le produit) — trois des erreurs sont déjà en specs, pas en erreurs prévues",
 '05818fa0': "v0 à v2 (somme sans le « reste » ; produit au lieu du quotient ; quotient renversé)",
 '93998734': "v0, v1 (3e : la somme au lieu du reste ; numérateurs et dénominateurs ajoutés ; le reste lui-même)",
}

ECARTES = {
 '65110463 (Calculer l’inverse, 3e)': "notation a^(−1) : puissances négatives de 3e",
 '7b4a0268 (Quotient de fractions, 2de)': "modèle de Seconde : l'existant de 4e couvre les mêmes calculs",
 'c8b439d7 (3e, une opération, résultat irréductible)': "une seule opération à la fois : déjà couvert par les Applications des deux chapitres",
 '1764d709, eede19fb (3e)': "une partie d'une partie : déjà dans les séries du chapitre 2",
 '5cd25c2b, c848b5a4, 8a1aa881 (6e)': "problèmes et méthodes de 6e : plus simples que les modèles de 3e retenus",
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
         "<p>Chapitre 4 de 4e, 5 points : 4-010 (définir l'inverse, sa notation), 4-011 (inverse d'une fraction), 4-012 (diviser des fractions), 4-013 (expressions à plusieurs opérations), 4-014 (problèmes avec toutes les opérations). "
         "Deux parties : L'inverse et la division ; Calculer et résoudre avec des fractions (bilans sous « Fractions : calculs »). Titres : <i>4e · &lt;groupe&gt; · &lt;type&gt;</i> ; bilans : <i>4e · &lt;partie&gt; · Bilan</i> (« Enchaîner des calculs » et « Diviser » sont déjà pris au chapitre 1). "
         "Le BO ne liste ni démonstration ni algorithme pour ces points.</p>",
         "<table><tr><th>Partie</th><th>Groupe</th><th>Notion</th><th>Type</th><th>Modèles publiés</th><th>À écrire</th><th>Recommandation</th></tr>"]
    for s in S:
        ecr = [e[0] + (f" ×{e[1]}" if e[1] and '.' not in e[0][:4] else '') for e in s['ecrire']]
        o.append("<tr>" + "".join(f"<td>{c}</td>" for c in [
            html.escape(s['p']), html.escape(s['g'] or '—'), html.escape(s['r']), s['t'], mods(s['m']) or '—',
            "<ul>" + "".join(li(x) for x in ecr) + "</ul>" if ecr else '—', html.escape(s['note'])]) + "</tr>")
    o.append("</table><h3>Préparation (niveaux 5 et 6)</h3><ul>")
    for p in PREPARATION:
        o.append(f"<li><b>{html.escape(p['titre'])}</b> : {mods(p['m'])} — {html.escape(p['note'])}</li>")
    o.append("</ul><h3>Publiés à compléter (erreurs prévues)</h3><ul>")
    o += [f"<li><code>{k}</code> : {html.escape(v)}</li>" for k, v in COMPLETER.items()]
    o.append("</ul><h3>Écartés</h3><ul>")
    o += [f"<li><code>{html.escape(k)}</code> : {html.escape(v)}</li>" for k, v in ECARTES.items()]
    o.append(f"</ul><p>{html.escape(PLUS_LOIN)}</p><h2>Les modèles publiés retenus</h2>")
    print("\n".join(o))
