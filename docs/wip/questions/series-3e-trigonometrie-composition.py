# Découpage et composition des séries de « Relier angles et longueurs : la trigonométrie » (3e)
# m = (id8, quantité[, variations]) ; « ecrire » = modèles à écrire (id provisoire, quantité) ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Sortie : l'introduction HTML de la page à cocher (python3 <ce fichier> > intro.html) ;
# `python3 <ce fichier> --total` : nombre de questions par série et total (jamais compté à la main).
import html
import sys

P = 'Trigonométrie'
G1 = 'Cosinus, sinus et tangente'
G2 = "Longueur d'un côté"
G3 = "Mesure d'un angle"
R0 = 'Trigonométrie du triangle rectangle'
R2 = 'calcul de longueurs'
R3 = "calcul d'angles"
S = [
 # ---------- Groupe 1 : les trois rapports ----------
 dict(p=P, g=G1, r=R0, t='Cours', m=[], ecrire=[
  ("C1. Carte « Cosinus, sinus et tangente » : dans un triangle rectangle, l'hypoténuse est en face de l'angle droit ; pour un angle aigu, le côté adjacent le touche (sans être l'hypoténuse), le côté opposé est en face ; cos = adjacent ÷ hypoténuse, sin = opposé ÷ hypoténuse, tan = opposé ÷ adjacent (« CAH SOH TOA ») ; figure ABC rectangle en A, angle en B ; pour l'angle en C, adjacent et opposé s'échangent — 3-023", 0),
  ("C2. Nommer un côté, choix simple sur la figure, 3 var. : « le côté adjacent à l'angle ABC est… » (pièges : l'hypoténuse, le côté opposé) ; « le côté opposé à l'angle ACB est… » ; « l'hypoténuse est… » (piège : le plus long des côtés de l'angle marqué) — 3-023", 2),
  ("C3. Vrai ou faux, 4 var. : le cosinus d'un angle aigu est toujours inférieur à 1 (vrai, l'hypoténuse est le plus grand côté) ; la tangente d'un angle aigu est toujours inférieure à 1 (faux) ; le côté adjacent à l'angle B est le côté opposé à l'angle C (vrai) ; tan = adjacent ÷ opposé (faux) — 3-023", 2)],
  note="1 carte + 4 questions : le vocabulaire (hypoténuse, adjacent, opposé), puis les trois définitions."),
 dict(p=P, g=G1, r=R0, t='Méthodes', m=[], ecrire=[
  ("M1. Écrire cos ABC : 4 étapes à ranger (repérer l'angle droit et l'hypoténuse ; repérer l'angle et son côté adjacent ; choisir le rapport ; écrire le quotient avec les noms des côtés) — 3-023", 1),
  ("M2. Choix simple, 3 var., sans calcul : « On connaît (ou on cherche) le côté adjacent à l'angle et l'hypoténuse : quel rapport les relie ? » → cosinus ; opposé et hypoténuse → sinus ; opposé et adjacent → tangente (pièges : les deux autres rapports, « Pythagore ») — 3-061", 2)],
  note="3 questions : M2 est la démarche-clé du chapitre (le rapport qui contient les deux côtés en jeu) ; elle sert aux longueurs et aux angles."),
 dict(p=P, g=G1, r=R0, t='Applications', m=[('dbd5debf', 6, [0, 1, 2, 3, 4, 5, 6])], ecrire=[],
  note="6 questions, toutes publiées (erreurs prévues sur les cases à écrire) : cos, sin, tan de l'angle B puis de l'angle C (choix, v0 à v3), écrire le quotient (v4), dans deux triangles avec une hauteur (v5), fraction irréductible avec les longueurs (v6). v7, double de v6, écartée."),
 # ---------- Groupe 2 : calculer une longueur ----------
 dict(p=P, g=G2, r=R2, t='Méthodes', m=[('1e018c93', 2)], ecrire=[
  ("M3. Choix simple, 3 var. : « Pythagore ou trigonométrie ? » : deux côtés connus, on cherche le troisième → Pythagore ; un angle aigu et un côté, on cherche un côté → trigonométrie ; deux côtés, on cherche un angle → trigonométrie (piège : Thalès) — 3-061", 2),
  ("M4. Calculer AB connaissant BC et l'angle B : 5 étapes à ranger (repérer les côtés par rapport à l'angle ; choisir le rapport qui contient AB et BC ; écrire cos B = AB/BC ; isoler AB = BC × cos B ; calculer en degrés et arrondir) — 3-061", 1)],
  note="5 questions : choisir l'outil (M3), puis le calcul (1e018c93 : on multiplie si la longueur est en haut, on divise si elle est en bas), puis l'ordre des étapes (M4)."),
 dict(p=P, g=G2, r=R2, t='Applications', m=[('57c73be1', 3, [4, 5, 6]), ('4484919e', 2, [0, 1])], ecrire=[],
  note="5 questions, publiées, toutes avec erreurs prévues : la longueur au numérateur (sin), au dénominateur (cos, tan) ; 57c73be1 v0 à v2, doubles sans erreur prévue de v4 à v6, écartées ; 4484919e : l'équation cos(b) = AC/k ou k/AC."),
 dict(p=P, g=G2, r=R2, t='Problèmes', m=[('2fd12448', 3, [0, 1, 2, 3])], ecrire=[
  ("P1. Case avec unité, figure, 2 var. : échelle de L m posée contre un mur, angle de a° avec le sol : hauteur atteinte (sin) ; toboggan : hauteur h et angle a° avec le sol, longueur de la glissière (h ÷ sin). Erreurs : cos au lieu de sin ; × au lieu de ÷ ; calculatrice en radians — 3-061", 2)],
  note="5 questions : rivière, latitude, hauteur d'un arbre, falaise (publiés) et P1 (l'échelle, le toboggan : le classique du brevet, absent)."),
 # ---------- Groupe 3 : calculer un angle ----------
 dict(p=P, g=G3, r=R3, t='Cours', m=[], ecrire=[
  ("C4. Carte « Calculer un angle » : on écrit le rapport qui contient les deux côtés connus, on calcule sa valeur, puis la touche inverse cos⁻¹, sin⁻¹ ou tan⁻¹ (souvent seconde ou shift), calculatrice en degrés ; les deux angles aigus d'un triangle rectangle ont pour somme 90° ; exemple : cos B = 3/5 = 0,6, B ≈ 53° — 3-061", 0),
  ("C5. Vrai ou faux, 4 var. : si cos B = 0,5, alors B = 60° (vrai) ; on peut avoir cos B = 1,2 (faux) ; si B = 35° dans un triangle rectangle en A, alors C = 55° (vrai) ; plus un angle aigu est grand, plus son cosinus est grand (faux) — 3-061", 2)],
  note="1 carte + 2 questions."),
 dict(p=P, g=G3, r=R3, t='Méthodes', m=[], ecrire=[
  ("M5. Choix simple, 2 var. : « On a trouvé cos B = 0,6. Pour obtenir l'angle B, on… » → utilise la touche cos⁻¹ (pièges : calcule cos(0,6) ; multiplie 0,6 par 90 ; B = 0,6°) ; « tan B = 1,5 » → tan⁻¹ (mêmes pièges) — 3-061", 1),
  ("M6. Calculer l'angle B connaissant AB et BC : 4 étapes à ranger (repérer les côtés par rapport à l'angle ; choisir le rapport ; calculer sa valeur ; touche inverse en degrés et arrondir) — 3-061", 1)],
  note="2 questions ; le choix du rapport (M2) est au groupe 1."),
 dict(p=P, g=G3, r=R3, t='Applications', m=[('57c73be1', 2, [7, 8]), ('4484919e', 1, [2])], ecrire=[],
  note="3 questions, publiées, avec erreurs prévues : deux côtés connus (v7), les trois côtés connus, au choix du rapport (v8) ; l'angle d'après la valeur du rapport (4484919e v2). 57c73be1 v3, double sans erreur prévue de v7, écartée."),
 dict(p=P, g=G3, r=R3, t='Problèmes', m=[('ed662be1', 1), ('2fd12448', 2, [4, 5])], ecrire=[
  ("P2. Case, 2 var. : route de pente p % (on monte de p m pour 100 m à l'horizontale) : angle avec l'horizontale (tan⁻¹), arrondi au dixième ; rampe d'accès de longueur L le long de la pente pour une hauteur h : angle (sin⁻¹), et la norme de 5° est-elle respectée ? (choix). Erreurs : cos⁻¹ ou sin⁻¹ au lieu de tan⁻¹ ; p pris pour l'angle ; rapport renversé — 3-061", 2)],
  note="5 questions : triangles accolés (ed662be1), angle puis longueur (2fd12448 v4), terrain en pente (v5), P2 (la pente d'une route en %, la rampe d'accès)."),
 # ---------- Bilan ----------
 dict(p=P, g=None, r=R0, t='Bilan',
  m=[('dbd5debf', 2, [0, 1, 2, 3, 4, 5, 6]), ('1e018c93', 1), ('57c73be1', 2, [4, 5, 6, 7, 8]), ('4484919e', 1), ('2fd12448', 1, [0, 1, 2, 4, 5]), ('ed662be1', 1)],
  ecrire=[("C2", 1), ("C3", 1), ("M2", 1), ("M3", 1), ("P1", 1), ("C5", 1), ("M5", 1), ("P2", 1)],
  note="8 de l'existant + 8 neufs évaluables → 16 questions ; au moins une par série. Aucun programme ni démonstration. Étapes à ranger (M1, M4, M6) laissées aux séries ; 2fd12448 v3 (falaise, mise en équation) laissée aux Problèmes."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["4", "6"]).
PREPARATION = [
 dict(titre="Le triangle rectangle", m=[('22d947f4', 3, [0, 3, 4]), ('4e98c2d6', 1, [0])],
  note="4 questions : l'hypoténuse dans l'égalité de Pythagore (4e, v0), une longueur arrondie au dixième (v3, v4), la somme des angles (6e). Sert à repérer l'hypoténuse et à trouver l'autre angle aigu."),
 dict(titre="Calculer avec un quotient", m=[('44a3062b', 1, [4]), ('e75cb1a3', 2, [1, 3])],
  note="3 questions : x/a = c/b ou a/x = b/c (4e), arrondir au dixième (6e). C'est la forme des équations cos B = AB/BC."),
]

# Modèles publiés repris sans erreur prévue (variations retenues, numérotées depuis 0) : erreurs prévues ajoutées dans le lot.
COMPLETER = {
 '22d947f4': "variations 3 et 4 (Préparation, Pythagore arrondi au dixième) : racine oubliée ; somme au lieu de différence (ou l'inverse) ; AB + AC",
}

ECARTES = {
 '57c73be1 v0 à v3': "doubles sans erreur prévue de v4 à v7",
 'dbd5debf v7': "double de v6 (même question, « = ? » en plus)",
 'b30c4428 (2de, angles remarquables, valeurs exactes)': "hors BO de 3e (la 3e calcule à la calculatrice)",
 'c86a9989, 5a89b292 (1re spé)': "cercle trigonométrique, radians : hors BO de 3e",
 '21c79ea0 (4e, égalités de rapports)': "déjà dans la Préparation de Thalès ; 44a3062b v4 dit la même chose sous la forme des équations du chapitre",
}

PLUS_LOIN = ("Les prolongements du BO (« Triangles ») portent sur Thalès et les polygones réguliers, pas sur la trigonométrie : "
             "pas de série « Pour aller plus loin ».")

RANGEMENT = ("Aucun modèle de trigonométrie rangé ailleurs. Les 13 neufs sont de 3e (grades ['3']) : 3-023 (C1, C2, C3, M1) "
             "sur le nœud « Trigonométrie du triangle rectangle » (le point y est) ; 3-061 (M2 à M6, C4, C5, P1, P2) : nœud du point "
             "= la notion aussi, donc rangement sur la notion, ou sur ses sous-notions « calcul de longueurs » / « calcul d'angles » "
             "si `migration-rangement.ts` l'accepte (point sur la notion du nœud).")


def total():
    n_tot = 0
    for s in S:
        n = sum(e[1] for e in s['m']) + sum(e[1] for e in s['ecrire'])
        n_tot += n
        print(f"{s['g'] or '—':34} {s['t']:13} {n}")
    for p in PREPARATION:
        n = sum(e[1] for e in p['m'])
        n_tot += n
        print(f"Préparation · {p['titre']:30} {n}")
    cartes = sum(1 for s in S for e in s['ecrire'] if e[1] == 0)
    neufs = sum(1 for s in S if s['t'] != 'Bilan' for e in s['ecrire'])
    print('Total', n_tot, 'questions, plus', cartes, 'cartes ;', neufs, 'modèles à écrire ;', len(S), 'séries du bloc')


def li(x):
    return f"<li>{html.escape(x)}</li>"


def mods(m):
    out = []
    for e in m:
        v = f", variations {', '.join(map(str, e[2]))}" if len(e) > 2 else ""
        out.append(f"<code>{e[0]}</code> ×{e[1]}{v}")
    return " · ".join(out)


QUESTIONS = [
 "Une seule partie « Trigonométrie », trois groupes : « Cosinus, sinus et tangente » (notion « Trigonométrie du triangle rectangle »), « Longueur d'un côté » (« calcul de longueurs »), « Mesure d'un angle » (« calcul d'angles ») ; un bilan rangé sous la notion ? Recommandation : oui.",
 "Noms de groupe « Longueur d'un côté » et « Mesure d'un angle » : « Calculer une longueur » est déjà un groupe du chapitre de Thalès (le script refuserait les titres) ? Recommandation : oui.",
 "Couper 57c73be1 par ses variations (v4 à v6 : longueurs ; v7, v8 : angles ; v0 à v3, doubles sans erreur prévue, écartées) et dbd5debf (v7 écartée) ? Recommandation : oui.",
 "Préparation en deux séries, « Le triangle rectangle » (4 q.) et « Calculer avec un quotient » (3 q.), niveauxPreparation = [\"4\", \"6\"] ; erreurs prévues ajoutées à 22d947f4 v3, v4 ; aucun modèle d'un autre niveau dans le bloc (niveauxAcceptes vide) ? Recommandation : oui.",
 "Pas de série « Pour aller plus loin » (aucun prolongement du BO sur la trigonométrie) ? Recommandation : oui.",
]

if __name__ == '__main__':
    if '--total' in sys.argv:
        total()
        sys.exit(0)
    o = ["<h2>Découpage et composition</h2>",
         "<p>Chapitre 11 de 3e, 2 points : 3-023 (écrire cosinus, sinus et tangente d'un angle), 3-061 (calculer une longueur ou un angle). "
         "Les Applications et les Problèmes existent (6 modèles de 3e publiés, avec erreurs prévues) ; aucun Cours ni Méthode. "
         "Titres : <i>3e · &lt;groupe&gt; · &lt;type&gt;</i> ; bilan : <i>3e · Trigonométrie · Bilan</i>.</p>",
         "<h3>Questions</h3><ol>" + "".join(li(q) for q in QUESTIONS) + "</ol>",
         "<table><tr><th>Partie</th><th>Groupe</th><th>Notion</th><th>Type</th><th>Modèles publiés</th><th>À écrire</th><th>Recommandation</th></tr>"]
    for s in S:
        ecr = [e[0] + (f" ×{e[1]}" if s['t'] == 'Bilan' else '') for e in s['ecrire']]
        o.append("<tr>" + "".join(f"<td>{c}</td>" for c in [
            html.escape(s['p']), html.escape(s['g'] or '—'), html.escape(s['r']), s['t'], mods(s['m']) or '—',
            "<ul>" + "".join(li(x) for x in ecr) + "</ul>" if ecr else '—', html.escape(s['note'])]) + "</tr>")
    o.append("</table><h3>Préparation (niveaux 4 et 6)</h3><ul>")
    for p in PREPARATION:
        o.append(f"<li><b>{html.escape(p['titre'])}</b> : {mods(p['m'])} — {html.escape(p['note'])}</li>")
    o.append("</ul><h3>Publiés à compléter (erreurs prévues)</h3><ul>")
    o += [f"<li><code>{k}</code> : {html.escape(v)}</li>" for k, v in COMPLETER.items()]
    o.append("</ul><h3>Écartés</h3><ul>")
    o += [f"<li><code>{html.escape(k)}</code> : {html.escape(v)}</li>" for k, v in ECARTES.items()]
    o.append(f"</ul><p>{html.escape(PLUS_LOIN)}</p><p>{html.escape(RANGEMENT)}</p><h2>Les modèles publiés retenus</h2>")
    print("\n".join(o))
