# Découpage et composition des séries de « Décrire un glissement : translations et vecteurs » (3e)
# m = (id8, quantité[, variations]) ; « ecrire » = modèles à écrire (id provisoire, quantité) ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Sortie : l'introduction HTML de la page à cocher (python3 <ce fichier> > intro.html) ;
# `python3 <ce fichier> --total` : nombre de questions par série et total (jamais compté à la main).
import html
import sys

P1 = 'Translation'
P2 = 'Vecteurs'
S = [
 # ---------- Partie 1 : Translation ----------
 dict(p=P1, g=None, r='Translations', t='Cours', m=[('e7ef2835', 2, [0, 4])], ecrire=[
  ("C1. Carte « Translation » : la translation qui transforme A en B transforme M en M' tel que ABM'M est un parallélogramme (aplati si M est sur (AB)) ; elle fait glisser chaque point dans la même direction, le même sens, de la même longueur ; elle conserve les longueurs, les angles, les aires et le parallélisme — 3-024", 0),
  ("C2. Vrai ou faux, 4 var. : M' image de M par la translation qui transforme A en B ⇒ ABM'M parallélogramme (vrai) ; ⇒ ABMM' parallélogramme (faux, ordre des sommets) ; la translation qui transforme A en B transforme B en A (faux) ; deux points distincts ont deux images distinctes, à la même distance l'une de l'autre (vrai) — 3-024", 4)],
  note="1 carte + 6 questions : C2, puis ce que conserve une translation et l'image d'une droite (e7ef2835 v0 et v4, 4e)."),
 dict(p=P1, g=None, r='Translations', t='Méthodes', m=[], ecrire=[
  ("M1. Choix simple, 3 var., sans construire : « Sur un quadrillage, pour placer l'image de M par la translation qui transforme A en B, on… » → applique à M le déplacement de A vers B, compté en carreaux (pièges : de B vers A ; symétrique de M par rapport à B) ; « Sans quadrillage, on… » → construit M' tel que ABM'M soit un parallélogramme (pièges : ABMM' ; M' milieu de [MB]) ; « Pour démontrer que ABDC est un parallélogramme, on peut montrer que… » → D est l'image de C par la translation qui transforme A en B (pièges : AB = CD seulement ; (AB) // (CD) seulement) — 3-024", 3)],
  note="3 questions, sans construction ni calcul."),
 dict(p=P1, g=None, r='Translations', t='Applications', m=[('c8306505', 3), ('0150ef82', 2, [0, 3]), ('e7ef2835', 3, [1, 2, 3])], ecrire=[
  ("A1. Image d'un point dans un repère, deux cases (abscisse, ordonnée), 2 var. : A, B, M lus sur un quadrillage repéré, coordonnées entières positives ; puis avec des négatives. Erreurs : déplacement de B vers A, coordonnées de M + coordonnées de B, M + A — 3-024", 2)],
  note="10 questions : nature de ABDC, image d'un point, frise (c8306505, 4e et 3e) ; image d'une figure, transformation à reconnaître : translation, symétrie, demi-tour (0150ef82 v0 et v3, 4e, automatisme du BO) ; longueur, angle, aire conservés (e7ef2835 v1 à v3, 4e) ; A1 (deux cases à nombre)."),
 dict(p=P1, g=None, r='Translations', t='Problèmes', m=[], ecrire=[
  ("P1. Pavage, choix, 2 var. : pavage de triangles équilatéraux (six forment un hexagone, prolongement du BO) : image du triangle 1 par la translation qui transforme A en B ; pavage de parallélogrammes : quelle translation transforme le motif 1 en motif k — 3-024", 2),
  ("P2. Courant, deux cases, 2 var. : « Un courant déplace tous les bateaux de la même façon ; le bateau parti de A arrive en B. Où arrive le bateau parti de M ? » (carte quadrillée repérée, coordonnées) ; même question avec un tapis roulant ou un vent sur une carte. Erreurs : déplacement inversé, M + B, M rejoint B — 3-024", 2)],
  note="4 questions : reconnaître une translation dans un pavage, la modéliser dans un déplacement."),
 dict(p=P1, g=None, r='Translations', t='Bilan',
  m=[('c8306505', 2, [0, 1]), ('0150ef82', 1, [3]), ('e7ef2835', 1, [1])],
  ecrire=[("C2", 1), ("M1", 1), ("A1", 1), ("P1", 1), ("P2", 1)],
  note="4 de l'existant + 5 neufs évaluables (carte exclue) → 9 questions ; au moins une par série."),
 # ---------- Partie 2 : Vecteurs ----------
 dict(p=P2, g='Vecteurs égaux, opposés, nul', r='égalité de vecteurs', t='Cours', m=[('ff3bd841', 1, [3])], ecrire=[
  ("C3. Carte « Vecteur » : la translation qui transforme A en B est la translation de vecteur AB ; un vecteur a une direction, un sens, une longueur ; AB = CD ⇔ ABDC est un parallélogramme (ordre des sommets) ; le vecteur nul AA = 0 ; l'opposé de AB est BA — 3-025", 0),
  ("C4. Vrai ou faux, 5 var. : AB = BA (faux) ; ABDC parallélogramme ⇒ AB = CD (vrai) ; AB = CD ⇒ ABCD parallélogramme (faux) ; AB = CD ⇒ les longueurs AB et CD sont égales (vrai) ; l'opposé de AB est BA (vrai) — 3-025", 5)],
  note="1 carte + 6 questions : C4, puis le vecteur nul (ff3bd841 v3)."),
 dict(p=P2, g='Vecteurs égaux, opposés, nul', r='égalité de vecteurs', t='Méthodes', m=[], ecrire=[
  ("M2. Choix simple, 2 var. : « Pour démontrer que AB = DC (vecteurs), on peut montrer que… » → ABCD est un parallélogramme (pièges : AB = DC en longueurs ; (AB) // (DC)) ; « Pour démontrer que I est le milieu de [AB] avec des vecteurs… » → AI = IB (pièges : AI = BI ; AI + IB = AB) — 3-025", 2)],
  note="2 questions, sans calcul."),
 dict(p=P2, g='Vecteurs égaux, opposés, nul', r='égalité de vecteurs', t='Applications', m=[('ff3bd841', 3, [0, 1, 2])], ecrire=[
  ("A2. Placer le point D, repère, deux cases, 2 var. : D tel que AB = CD ; D tel que AB = DC (l'ordre change tout). Erreurs : ordre inversé (l'autre variation), C + A, symétrique — 3-025", 2)],
  note="5 questions : vecteur égal, opposé, égal dans un parallélogramme (ff3bd841) ; A2 (deux cases à nombre)."),
 dict(p=P2, g='Somme de deux vecteurs', r='somme et relation de Chasles', t='Cours', m=[], ecrire=[
  ("C5. Carte « Somme de deux vecteurs » : enchaîner la translation de vecteur u puis celle de vecteur v revient à la translation de vecteur u + v ; on place v au bout de u ; si u et v ont la même origine A, u + v est la diagonale du parallélogramme construit sur eux ; la longueur de u + v n'est pas la somme des longueurs — 3-026", 0),
  ("C6. Vrai ou faux, 3 var. : enchaîner deux translations revient à une seule translation (vrai) ; la longueur de u + v est la somme des longueurs (faux) ; u + v = v + u (vrai) — 3-026", 3)],
  note="1 carte + 3 questions."),
 dict(p=P2, g='Somme de deux vecteurs', r='somme et relation de Chasles', t='Méthodes', m=[], ecrire=[
  ("M3. Choix simple, 2 var. : « Pour construire u + v, on… » → place l'origine de v à l'extrémité de u (pièges : ajoute les longueurs ; relie les extrémités de u et v tracés depuis le même point) ; « u et v ont la même origine A ; pour construire u + v, on… » → construit le parallélogramme sur u et v, u + v est la diagonale issue de A (pièges : l'autre diagonale ; le milieu) — 3-026", 2)],
  note="2 questions, sans construction."),
 dict(p=P2, g='Somme de deux vecteurs', r='somme et relation de Chasles', t='Applications', m=[('787cc937', 3)], ecrire=[
  ("A3. Deux translations à la suite, repère, deux cases, 2 var. : image de M par la translation de vecteur u puis celle de vecteur v (u et v dessinés sur le quadrillage), d'abord positifs, puis avec un déplacement vers la gauche ou le bas. Erreurs : une seule translation appliquée, v retranché, u + v appliqué deux fois — 3-026", 2)],
  note="5 questions : point obtenu, vecteur égal à u + v, une translation pour deux (787cc937) ; A3 (deux cases à nombre)."),
 dict(p=P2, g='Somme de deux vecteurs', r='somme et relation de Chasles', t='Problèmes', m=[], ecrire=[
  ("P3. Deux déplacements, une case, 2 var. : un bateau fait a km vers l'est puis b km vers le nord ; à quelle distance du port est-il ? (Pythagore, triplets entiers) ; un robot sur un quadrillage fait deux déplacements : combien de carreaux pour le déplacement unique qui les remplace (vers la droite, vers le haut) ? Erreurs : a + b (longueurs ajoutées), |a − b|, un seul déplacement — 3-026", 2)],
  note="2 questions : la somme de deux déplacements, et sa longueur qui n'est pas la somme des longueurs."),
 dict(p=P2, g='Relation de Chasles', r='somme et relation de Chasles', t='Cours', m=[], ecrire=[
  ("C7. Carte « Relation de Chasles » : AB + BC = AC ; l'extrémité du premier vecteur est l'origine du second ; AB + BA = 0 ; on peut changer l'ordre des termes : BC + AB = AB + BC = AC ; on peut « passer par » un point : AC = AM + MC — 3-027", 0),
  ("C8. Vrai ou faux, 4 var. : AB + BC = AC (vrai) ; AB + AC = BC (faux) ; AB + BA = 0 (vrai) ; AB + BC = AC donc AB + BC = AC en longueurs (faux, sauf si B est sur [AC]) — 3-027", 4)],
  note="1 carte + 4 questions."),
 dict(p=P2, g='Relation de Chasles', r='somme et relation de Chasles', t='Méthodes', m=[], ecrire=[
  ("M4. Choix simple, 2 var. : « Pour simplifier BC + AB, on commence par… » → changer l'ordre : AB + BC (pièges : on ne peut pas ; écrire BA) ; « Pour écrire AC comme une somme passant par M, on écrit… » → AM + MC (pièges : AM + CM ; MA + MC) — 3-027", 2)],
  note="2 questions, sans calcul."),
 dict(p=P2, g='Relation de Chasles', r='somme et relation de Chasles', t='Applications', m=[('d157dfb2', 4)], ecrire=[
  ("A4. Compléter, choix de la lettre, 3 var. : AM + M… = AC ; …B + BC = AC ; AB + BC + C… = AD — 3-027", 3)],
  note="7 questions : simplifier AB + BC, trois vecteurs, AB + BA, l'ordre à changer (d157dfb2) ; A4."),
 dict(p=P2, g=None, r='Vecteurs', t='Bilan',
  m=[('ff3bd841', 2, [0, 1]), ('787cc937', 1, [1]), ('d157dfb2', 2, [1, 3])],
  ecrire=[("C4", 1), ("M2", 1), ("A2", 1), ("C6", 1), ("M3", 1), ("A3", 1), ("P3", 1), ("C8", 1), ("M4", 1), ("A4", 1)],
  note="5 de l'existant + 10 neufs évaluables (cartes exclues) → 15 questions ; au moins une par série des trois groupes."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["5"]).
PREPARATION = [
 dict(titre="Parallélogramme", m=[('9920615f', 1, [0]), ('95bea43b', 2, [1, 2]), ('b23f88b2', 2), ('fc22e0ae', 1, [0])],
  note="6 questions de 5e : définition, diagonales qui se coupent en leur milieu, reconnaître un parallélogramme aux codages, placer le 4e sommet (au quadrillage)."),
]

# Modèles publiés repris sans erreur prévue (variations retenues, numérotées depuis 0) : erreurs prévues ajoutées dans le lot.
COMPLETER = {
 'e7ef2835': "variations 2 (angle) et 3 (aire) ; la 4 est un choix, sans erreur prévue possible",
 '95bea43b': "variation 1 (AO, moitié de AC) (Préparation) ; la 2 est un choix",
}

ECARTES = {
 '0150ef82 v1': "même question que v0 (image d'une figure) ; v0 et v3 suffisent",
 '0150ef82 v2 dans les Applications': "image d'un point : déjà dans c8306505 v1 ; gardée dans le bilan",
 'modèles de vecteurs de 2de (702c4f95, 7684d993, ac50c946, 43a219d3, 648716fb, 51192dc4, 2228d79e…)': "niveau suivant, non repris (coordonnées de vecteurs, colinéarité)",
 'symétrie centrale de 5e (017b381a, b05fcd29, 0d4760f8)': "le demi-tour est reconnu dans 0150ef82 v3 ; une Préparation de plus ne servirait pas le chapitre",
 'fc22e0ae v1': "construction aux instruments, sans réponse lue par l'appli",
}

PLUS_LOIN = ("Les prolongements du BO (hexagone fait de triangles équilatéraux, fractales de Koch et de Sierpinski) ne sont pas des "
             "points de l'arbre : pas de série « Pour aller plus loin ». L'hexagone entre dans P1 (pavage de triangles équilatéraux).")


def total():
    n_tot = 0
    for s in S:
        n = sum(e[1] for e in s['m']) + sum(e[1] for e in s['ecrire'])
        n_tot += n
        print(f"{s['p'][:12]:12} {s['g'] or '—':30} {s['t']:13} {n}")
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
 "Deux parties : « Translation » (sans nom de groupe, rangée sous « Translations ») et « Vecteurs » (trois groupes), un bilan chacune : « Translations » et « Vecteurs » ? Recommandation : oui.",
 "Groupe « Vecteurs égaux, opposés, nul » rangé sous la sous-notion « égalité de vecteurs » (le modèle de 3e ff3bd841 y est déjà) ; « Somme de deux vecteurs » et « Relation de Chasles » sous « somme et relation de Chasles » ? Recommandation : oui.",
 "Deux modèles de 4e sur la translation (0150ef82, e7ef2835) dans les séries de la partie 1 : niveauxAcceptes = [\"4\"] ? Recommandation : oui (la translation est vue en 4e, revue en 3e avec le parallélogramme).",
 "Préparation « Parallélogramme » (5e, 6 questions), niveauxPreparation = [\"5\"] ? Recommandation : oui : la définition de la translation de 3e passe par le parallélogramme.",
 "Réponses tapées en coordonnées de points dans un repère (A1, A2, A3, P2), et non en vecteurs : l'appli ne corrige pas une réponse « vecteur AC » tapée (aucun modèle publié ne le fait). Coordonnées de points : connues depuis la 5e ; coordonnées de vecteurs : 2de, non utilisées. Recommandation : oui.",
]

if __name__ == '__main__':
    if '--total' in sys.argv:
        total()
        sys.exit(0)
    o = ["<h2>Découpage et composition</h2>",
         "<p>Chapitre 9 de 3e, 4 points : 3-024 (translation, définition ponctuelle avec parallélogramme), 3-025 (vecteur, vecteurs égaux, vecteur nul, opposé), "
         "3-026 (somme de deux vecteurs par enchaînement de deux translations), 3-027 (relation de Chasles). Aucun Cours ni Méthode n'existe ; les quatre modèles de 3e "
         "sont tous à choix. Titres : <i>3e · &lt;groupe&gt; · &lt;type&gt;</i> ; partie 1 sans groupe : <i>3e · Translation · &lt;type&gt;</i> ; "
         "bilans : <i>3e · Translation · Bilan</i>, <i>3e · Vecteurs · Bilan</i>.</p>",
         "<h3>Questions</h3><ol>" + "".join(li(q) for q in QUESTIONS) + "</ol>",
         "<table><tr><th>Partie</th><th>Groupe</th><th>Notion</th><th>Type</th><th>Modèles publiés</th><th>À écrire</th><th>Recommandation</th></tr>"]
    for s in S:
        ecr = [e[0] + (f" ×{e[1]}" if s['t'] == 'Bilan' else '') for e in s['ecrire']]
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
