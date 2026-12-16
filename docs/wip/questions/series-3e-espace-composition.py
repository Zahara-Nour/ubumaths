# Découpage et composition des séries de « Couper un solide : la sphère et les sections » (3e)
# m = (id8, quantité[, variations]) ; « ecrire » = modèles à écrire (id provisoire, quantité) ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Sortie : l'introduction HTML de la page à cocher (python3 <ce fichier> > intro.html) ;
# `python3 <ce fichier> --total` : nombre de questions par série et total (jamais compté à la main).
import html
import sys

P1 = 'Sphère, boule et sections'
P2 = 'Volume d\'une boule'
G1 = 'Sphère et boule'
G2 = 'Sections du pavé et du cylindre'
G3 = 'Section d\'une boule'
G4 = 'Volume d\'une boule'
R1 = 'propriétés'
R2 = 'sections planes'
R3 = 'Solides'
R4 = 'boule'
S = [
 # ---------- Partie 1 : sphère, boule et sections (3-018, 3-019, 3-020) ----------
 dict(p=P1, g=G1, r=R1, t='Cours', m=[('6bcb3535', 1, [1])], ecrire=[
  ("C1. Carte « Sphère et boule » : la sphère de centre O et de rayon r = les points M tels que OM = r (la « peau ») ; la boule = les points tels que OM ⩽ r (la sphère et son intérieur) ; un diamètre = un segment qui joint deux points de la sphère en passant par O, de longueur 2r ; un grand cercle = un cercle de la sphère de centre O, de rayon r (l'équateur, un méridien et son opposé) — 3-018", 0),
  ("C2. Vrai ou faux, 4 var. : la sphère contient les points situés à l'intérieur (faux, c'est la boule) ; un grand cercle a le même rayon que la sphère (vrai) ; tout cercle tracé sur la sphère est un grand cercle (faux : les parallèles de la Terre) ; un diamètre de la sphère mesure le double de son rayon (vrai) — 3-019", 2)],
  note="1 carte + 3 questions : distinguer la sphère et la boule (dans les deux sens : 6bcb3535 v1, la définition par OM = r ou OM ⩽ r), le grand cercle, le diamètre."),
 dict(p=P1, g=G1, r=R1, t='Applications', m=[('6bcb3535', 2, [0]), ('cd756e21', 3, [0, 1, 2])], ecrire=[
  ("A1. Case, 2 var. : longueur d'un grand cercle d'une sphère de rayon r (valeur exacte 2πr) ; d'un ballon de diamètre d, arrondie au mm (π × d). Erreurs : πr (demi-tour) ; πr² (l'aire du disque) ; 2πd (diamètre pris pour le rayon) — 3-019", 1)],
  note="6 questions : où est le point M (sur la sphère, dans la boule, dehors : 6bcb3535 v0), diamètre ↔ rayon, rayon d'un grand cercle, grands cercles de la Terre (cd756e21), puis la longueur d'un grand cercle (A1). Pas de Méthodes : il n'y a pas de démarche à choisir. cd756e21 v0, v1 sans erreur prévue : à compléter dans le lot."),
 dict(p=P1, g=G2, r=R2, t='Cours', m=[], ecrire=[
  ("C3. Carte « Sections du pavé et du cylindre » : pavé coupé parallèlement à une face → un rectangle de mêmes dimensions que cette face ; cylindre coupé perpendiculairement à son axe → un disque de même rayon que la base (dessiné en ellipse en perspective) ; parallèlement à son axe → un rectangle dont un côté est la hauteur du cylindre — 3-020", 0),
  ("C4. Vrai ou faux, 4 var. : la section d'un pavé par un plan parallèle à une face est un rectangle superposable à cette face (vrai) ; la section d'un cylindre par un plan perpendiculaire à son axe est une ellipse (faux : un disque, vu en ellipse) ; la section d'un cylindre par un plan parallèle à son axe est un rectangle (vrai) ; elle a toujours pour largeur le diamètre de la base (faux : seulement quand le plan contient l'axe) — 3-020", 2)],
  note="1 carte + 2 questions : la nature et les dimensions des trois sections du BO."),
 dict(p=P1, g=G2, r=R2, t='Méthodes', m=[], ecrire=[
  ("M1. Choix simple, 2 var., sans calcul : « Le pavé ABCDEFGH est coupé par un plan parallèle à la face ABFE. Pour connaître les dimensions de la section, on regarde… » la face ABFE (pièges : la face EFGH, l'arête AD, la distance du plan à la face) ; « Un cylindre est coupé par un plan parallèle à son axe, à d cm de l'axe. Pour trouver la largeur de la section, on… » utilise le théorème de Pythagore dans le triangle formé par le centre de la base, le milieu de la corde et une extrémité (pièges : on prend le diamètre ; on fait r − d ; on ne peut pas) — 3-020", 2)],
  note="2 questions : savoir quelle face donne la section du pavé, et que la largeur de la section du cylindre demande Pythagore."),
 dict(p=P1, g=G2, r=R2, t='Applications', m=[('7bb95104', 3, [0, 1, 2])], ecrire=[
  ("A2. Case, 2 var. : un pavé de dimensions l, p, h coupé parallèlement à la face ABCD (puis à la face ABFE) : aire de la section (l × p ; l × h). Erreurs : l'aire d'une autre face ; le volume l × p × h ; le périmètre de la section — 3-020", 2),
  ("A3. Case, 1 var. (figure : base du cylindre vue de dessus) : un cylindre de rayon r est coupé parallèlement à son axe à d cm de l'axe (triplets 5-3-4, 10-6-8, 13-5-12, 17-8-15) : largeur de la section rectangulaire (2√(r² − d²)). Erreurs : √(r² − d²), la demi-largeur ; 2(r − d) ; le diamètre 2r — 3-020", 1)],
  note="6 questions : reconnaître la section (pavé, cylindre ⊥ et ∥ à l'axe : 7bb95104 v0 à v2), son aire (A2), la largeur d'une section de cylindre par Pythagore (A3)."),
 dict(p=P1, g=G3, r=R2, t='Cours', m=[], ecrire=[
  ("C5. Carte « Section d'une boule » : un plan à la distance d du centre O d'une boule de rayon R la coupe suivant un disque (la sphère suivant un cercle) si d < R ; son centre H est le pied de la perpendiculaire ; son rayon r vérifie R² = d² + r² (triangle OHM rectangle en H) ; d = 0 → grand cercle ; d = R → un point ; d > R → rien — 3-020", 0),
  ("C6. Vrai ou faux, 4 var. : la section d'une sphère par un plan est toujours un cercle (faux : un point, ou rien) ; plus le plan est proche du centre, plus la section est grande (vrai) ; dans le triangle OHM, l'hypoténuse est le rayon de la boule (vrai) ; un plan à 7 cm du centre d'une boule de rayon 5 cm la coupe suivant un petit disque (faux : il ne la coupe pas) — 3-020", 2)],
  note="1 carte + 2 questions : la nature de la section selon la distance, le triangle rectangle qui donne son rayon."),
 dict(p=P1, g=G3, r=R2, t='Méthodes', m=[], ecrire=[
  ("M2. Choix simple, 2 var., sans calcul : « Dans le triangle OHM (O centre de la boule, H centre de la section, M sur son bord), l'hypoténuse est… » [OM], le rayon de la boule (pièges : [HM], le rayon de la section ; [OH], la distance) ; « On connaît le rayon R de la boule et la distance d. Pour le rayon r de la section, on calcule… » r² = R² − d² (pièges : r² = R² + d² ; r = R − d ; r = R) — 3-020", 2),
  ("M3. Étapes à ranger (4) : calculer le rayon de la section d'une boule (placer H et M, dire que OHM est rectangle en H ; écrire OM² = OH² + HM² ; remplacer par les longueurs ; calculer HM² puis HM) — 3-020", 1)],
  note="3 questions : repérer l'hypoténuse, choisir la bonne égalité, l'ordre de la démarche."),
 dict(p=P1, g=G3, r=R2, t='Applications', m=[('7bb95104', 3, [3, 4])], ecrire=[
  ("A4. Case, 1 var. : une boule de rayon R est coupée suivant un disque de rayon r (triplets) : à quelle distance du centre est le plan ? (√(R² − r²)). Erreurs : R − r ; √(R² + r²) ; R² − r² sans racine — 3-020", 1)],
  note="4 questions : rayon de la section (7bb95104 v3, à compléter), rayon de la boule (v4), distance du plan (A4) : les trois longueurs du triangle OHM."),
 dict(p=P1, g=G3, r=R2, t='Problèmes', m=[], ecrire=[
  ("P1. Case, 2 var. : la Terre, sphère de rayon 6 371 km ; le parallèle de latitude 45° (puis 60°) Nord est un cercle : quel est son rayon, arrondi au km ? (R × cos(latitude), le triangle rectangle du chapitre de trigonométrie). Erreurs : R (grand cercle) ; R × sin(latitude) ; R ÷ 2 pour 45° — 3-020", 1),
  ("P2. Case, 2 var. : un bol en demi-boule de rayon R contient de l'eau sur une hauteur h : rayon de la surface de l'eau (√(R² − (R − h)²), triplets). Erreurs : √(R² − h²) (h prise pour la distance au centre) ; R − h ; R — 3-020", 2)],
  note="3 questions : deux situations où le triangle OHM n'est pas donné (la Terre et un parallèle, le bol d'eau). P1 se sert du cosinus (chapitre 11) : à garder ou à remplacer par un parallèle où la distance au plan de l'équateur est donnée (voir question 3)."),
 dict(p=P1, g=None, r=R3, t='Bilan',
  m=[('6bcb3535', 1, [0]), ('cd756e21', 1, [1, 2]), ('7bb95104', 2, [0, 1, 2, 3])],
  ecrire=[("C2", 1), ("A1", 1), ("C4", 1), ("M1", 1), ("A2", 1), ("C6", 1), ("M2", 1), ("A4", 1), ("P2", 1)],
  note="4 de l'existant + 9 neufs → 13 questions, au moins une par série. Rangé sous « Solides », le nœud commun à « propriétés » et « sections planes ». Aucun programme ni démonstration."),
 # ---------- Partie 2 : volume d'une boule (3-021) ----------
 dict(p=P2, g=G4, r=R4, t='Cours', m=[], ecrire=[
  ("C7. Carte « Volume d'une boule » : V = 4/3 × π × r³ (r le rayon, jamais le diamètre) ; valeur exacte (en fonction de π) ou arrondie (calculatrice) ; unité : cm³, m³, et 1 L = 1 dm³ = 1 000 cm³ ; Archimède : la boule occupe les 2/3 du cylindre qui la contient juste — 3-021", 0),
  ("C8. Choix ou vrai/faux, 4 var. : quelle formule donne le volume d'une boule (4/3 π r³ ; pièges : 4 π r², π r³, 4/3 π r²) ; si on double le rayon, le volume est multiplié par 8 (vrai) ; V = 4/3 π d³ avec d le diamètre (faux) ; la boule occupe les 2/3 du cylindre qui la contient juste (vrai) — 3-021", 2)],
  note="1 carte + 2 questions : la formule, le rayon et non le diamètre, l'effet d'un agrandissement, le résultat d'Archimède (prolongement historique du BO)."),
 dict(p=P2, g=G4, r=R4, t='Méthodes', m=[], ecrire=[
  ("M4. Choix simple, 3 var., sans calcul : « On connaît le diamètre d'une boule. Avant d'appliquer la formule, on… » divise le diamètre par 2 (pièges : on le met au cube ; on le multiplie par 2 ; rien) ; « Pour le volume d'une demi-boule, on… » divise le volume de la boule par 2 (pièges : on divise le rayon par 2 ; on prend 4/3 π r³ ; on divise par 4) ; « On demande le volume en litres d'une boule dont le rayon est en cm. On… » calcule en cm³ puis divise par 1 000 (pièges : multiplie par 1 000 ; divise par 100 ; rien à convertir) — 3-021", 2)],
  note="2 questions : ce qu'on fait avant ou après la formule (rayon, demi-boule, litres)."),
 dict(p=P2, g=G4, r=R4, t='Applications', m=[('87f79961', 4, [0, 1, 2, 3, 4])], ecrire=[
  ("A5. Case, 2 var. : volume d'une boule de rayon r cm en litres, arrondi au dixième (une boule de bowling, un ballon de basket) ; d'une bille de rayon r mm en cm³, au centième. Erreurs : le volume sans conversion ; × 1 000 au lieu de ÷ 1 000 ; 4 π r² (l'aire de la sphère) — 3-021", 1)],
  note="5 questions : valeur exacte depuis le rayon ou le diamètre, valeur arrondie, demi-boule (87f79961 v0 à v4, sans erreur prévue : à compléter), puis en litres (A5)."),
 dict(p=P2, g=G4, r=R4, t='Problèmes', m=[('87f79961', 1, [5])], ecrire=[
  ("P3. Case, 2 var. : combien de boules de glace de rayon r peut-on servir avec un bac en pavé (puis un pot cylindrique) ? (partie entière de V_bac ÷ V_boule). Erreurs : le quotient arrondi au-dessus ; le quotient des rayons ou des dimensions ; V_bac ÷ (4 π r²) — 3-021", 1),
  ("P4. Case, 2 var. : on plonge une bille de rayon r dans un verre cylindrique de rayon R rempli d'eau : de combien le niveau monte-t-il ? (4 r³ ÷ (3 R²), au dixième de cm). Erreurs : 4/3 π r³ (le volume, pas la hauteur) ; 4 r³ ÷ (3 R) ; le volume ÷ π R sans carré — 3-021", 1)],
  note="3 questions : la boule dans sa boîte cylindrique (87f79961 v5, l'idée d'Archimède), les boules de glace, l'eau qui monte."),
 dict(p=P2, g=None, r=R4, t='Bilan',
  m=[('87f79961', 3, [0, 1, 2, 3, 4, 5])],
  ecrire=[("C8", 1), ("M4", 1), ("A5", 1), ("P3", 1)],
  note="3 de l'existant + 4 neufs → 7 questions, au moins une par série. Aucun programme ni démonstration."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["4", "5"]).
PREPARATION = [
 dict(titre="Volumes du collège", m=[('0761124d', 1, [1]), ('47971d3d', 1, [0, 1]), ('6a770d04', 1, [1, 3]), ('35002b15', 1, [1, 3])],
  note="4 questions : pavé droit, cylindre (5e), pyramide, cône (4e), valeurs exactes. Aucune carte de Cours du collège sur les volumes."),
 dict(titre="Pythagore pour une longueur", m=[('22d947f4', 2, [0, 3, 4])],
  note="2 questions : l'égalité de Pythagore, l'hypoténuse puis un côté de l'angle droit (4e), pour le rayon d'une section de boule et la largeur d'une section de cylindre. Titre distinct de « Le triangle rectangle » (chapitre 11)."),
]

# Modèles publiés repris sans erreur prévue (variations retenues, numérotées depuis 0) : erreurs prévues ajoutées dans le lot.
COMPLETER = {
 'cd756e21': "v0 (diamètre ↔ rayon) : le rayon recopié ; d × 2 au lieu de d ÷ 2 et inversement ; v1 (grand cercle) : la moitié du rayon ; le diamètre",
 '7bb95104': "v3 (rayon de la section) : R − d ; √(R² + d²) ; R² − d² sans racine",
 '87f79961': "v0 à v4 : 4 π r² ; π r³ ; 4/3 π d³ (diamètre au cube, v3) ; la boule entière pour la demi-boule (v4) ; 4/3 × r³ sans π",
 '0761124d': "Préparation, v1 : la somme L + l + h ; L × l (l'aire de la base) ; 2(Ll + lh + Lh) (l'aire totale)",
 '47971d3d': "Préparation, v0, v1 : π r h (sans carré) ; 2 π r h ; π d² h (diamètre pris pour le rayon, v1)",
 '6a770d04': "Préparation, v1, v3 : aire de la base × hauteur, sans ÷ 3 ; ÷ 2 au lieu de ÷ 3 ; a² + h (v1)",
 '35002b15': "Préparation, v1, v3 : π r² h sans ÷ 3 ; π r h ÷ 3 ; π d² h ÷ 3 (v3)",
}

ECARTES = {
 '55b26d32, 9dea9199 (5e)': "cylindre avec π ≈ 3,14, prisme droit : la Préparation garde un modèle par solide",
 '235df57a, 0ea43bcd, e2419609, 9cc1336b, b4c9a2a1 (4e, 5e)': "patrons, reconnaître les solides, perspective : automatismes de 3e, pas des points du chapitre",
 '646b4cd3, 34b03dee… (Tle spé)': "sphère par son équation : hors de portée en 3e",
 '7bb95104 v4 dans le bilan': "gardé à sa série : le bilan prend v0 à v3 (reconnaître une section, rayon d'une section)",
}

PLUS_LOIN = ("Prolongements du BO : « la formule du volume, d'après une intuition d'Archimède comme étant 2/3 du cylindre qui contient "
             "la boule » et « les cinq polyèdres réguliers ». Ce sont des mises en perspective historiques, pas des approfondissements "
             "rangés dans l'arbre. Archimède est déjà dans 87f79961 v5 (la boule dans sa boîte) et dans la carte C7 ; les polyèdres "
             "réguliers n'ont pas de bloc de figure. Proposition : pas de série « Pour aller plus loin » (question 4).")

RANGEMENT = ("Aucun modèle de ces notions rangé sous un autre chapitre. Les 21 neufs sont de 3e (grades ['3']), chacun sur le nœud de "
             "son point : 3-018, 3-019 → « propriétés » (C1, C2, A1) ; 3-020 → « sections planes » (C3 à C6, M1 à M3, A2 à A4, P1, "
             "P2) ; 3-021 → « boule » (C7, C8, M4, A5, P3, P4). Les nœuds « propriétés », « sections planes » et « boule » sont des "
             "sous-notions de « Solides » et « Volumes » : chaque groupe porte un nom de groupe.")


def total():
    n_tot = 0
    for s in S:
        n = sum(e[1] for e in s['m']) + sum(e[1] for e in s['ecrire'])
        n_tot += n
        print(f"{s['g'] or s['p']:34} {s['t']:13} {n}")
    for p in PREPARATION:
        n = sum(e[1] for e in p['m'])
        n_tot += n
        print(f"Préparation · {p['titre']:30} {n}")
    cartes = sum(1 for s in S for e in s['ecrire'] if e[1] == 0)
    neufs = sum(1 for s in S if s['t'] != 'Bilan' for e in s['ecrire'])
    print('Total', n_tot, 'questions (cartes comptées 0),', cartes, 'cartes neuves ;', neufs, 'modèles à écrire ;',
          len(S), 'séries du bloc +', len(PREPARATION), 'de Préparation')


def li(x):
    return f"<li>{html.escape(x)}</li>"


def mods(m):
    out = []
    for e in m:
        v = f", variations {', '.join(map(str, e[2]))}" if len(e) > 2 else ""
        out.append(f"<code>{e[0]}</code> ×{e[1]}{v}")
    return " · ".join(out)


QUESTIONS = [
 "Deux parties : « Sphère, boule et sections » (trois groupes : « Sphère et boule » sous « propriétés », « Sections du pavé et du cylindre » et « Section d'une boule » sous « sections planes » ; bilan sous « Solides ») et « Volume d'une boule » (un groupe, sous « boule ») ? Recommandation : oui.",
 "Pas de Méthodes pour « Sphère et boule » (rien à choisir : on lit une définition), Méthodes partout ailleurs ; pas de Problèmes pour les sections du pavé et du cylindre (A3, la bûche, en a déjà le contexte) ? Recommandation : oui.",
 "P1 (rayon du parallèle 45° ou 60° de la Terre) se sert du cosinus du chapitre 11 : le garder ? Recommandation : oui, c'est le seul problème de 3e qui relie sphère et trigonométrie ; sinon, distance au plan de l'équateur donnée, Pythagore seul.",
 "Pas de série « Pour aller plus loin » : Archimède est dans 87f79961 v5 et la carte C7, les polyèdres réguliers n'ont pas de bloc de figure ? Recommandation : oui.",
 "Préparation en deux séries, « Volumes du collège » (4 q.) et « Pythagore pour une longueur » (2 q.), niveauxPreparation = [\"4\", \"5\"], aucun modèle d'une autre année dans le bloc (niveauxAcceptes vide) ; erreurs prévues des 7 publiés repris ajoutées dans le lot ? Recommandation : oui.",
]

if __name__ == '__main__':
    if '--total' in sys.argv:
        total()
        sys.exit(0)
    o = ["<h2>Découpage et composition</h2>",
         "<p>Chapitre 14 de 3e, « Couper un solide : la sphère et les sections », 4 points : 3-018 (définir la boule et la sphère), "
         "3-019 (grands cercles, diamètre), 3-020 (sections de pavé parallèlement à une face, de cylindre parallèlement ou "
         "perpendiculairement à son axe, d'une boule), 3-021 (volume d'une boule). Quatre modèles de 3e publiés ; aucun Cours ni "
         "Méthode. Titres : <i>3e · &lt;groupe&gt; · &lt;type&gt;</i> ; bilans : <i>3e · &lt;partie&gt; · Bilan</i>. "
         "Le groupe « Volume d'une boule » porte le nom de sa partie : ses séries s'appellent <i>3e · Volume d'une boule · Cours</i>…, "
         "le bilan <i>3e · Volume d'une boule · Bilan</i> (titres distincts).</p>",
         "<h3>Questions</h3><ol>" + "".join(li(q) for q in QUESTIONS) + "</ol>",
         "<table><tr><th>Partie</th><th>Groupe</th><th>Notion</th><th>Type</th><th>Modèles publiés</th><th>À écrire</th><th>Recommandation</th></tr>"]
    for s in S:
        ecr = [e[0] + (f" ×{e[1]}" if s['t'] == 'Bilan' else '') for e in s['ecrire']]
        o.append("<tr>" + "".join(f"<td>{c}</td>" for c in [
            html.escape(s['p']), html.escape(s['g'] or '—'), html.escape(s['r']), s['t'], mods(s['m']) or '—',
            "<ul>" + "".join(li(x) for x in ecr) + "</ul>" if ecr else '—', html.escape(s['note'])]) + "</tr>")
    o.append("</table><h3>Préparation (niveaux 4 et 5)</h3><ul>")
    for p in PREPARATION:
        o.append(f"<li><b>{html.escape(p['titre'])}</b> : {mods(p['m'])} — {html.escape(p['note'])}</li>")
    o.append("</ul><h3>Publiés à compléter (erreurs prévues)</h3><ul>")
    o += [f"<li><code>{k}</code> : {html.escape(v)}</li>" for k, v in COMPLETER.items()]
    o.append("</ul><h3>Écartés</h3><ul>")
    o += [f"<li><code>{html.escape(k)}</code> : {html.escape(v)}</li>" for k, v in ECARTES.items()]
    o.append(f"</ul><p>{html.escape(PLUS_LOIN)}</p><p>{html.escape(RANGEMENT)}</p><h2>Les modèles publiés retenus</h2>")
    print("\n".join(o))
