# Découpage et composition des séries de « Décrire une dépendance : la notion de fonction » (3e)
# m = (id8, quantité[, variations]) ; « ecrire » = modèles à écrire ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = pas de groupe).
# Sortie : l'introduction HTML de la page à cocher (python3 <ce fichier> > intro.html).
import html

P1, P2 = 'Notion de fonction', 'Structurer un programme'
S = [
 dict(p=P1, g='Image et antécédent', r='images et antécédents', t='Cours', m=[('6897aa8b', 3, [0, 1, 2])], ecrire=[
  "C1. Carte « Fonction, image, antécédent » : une fonction f associe à chaque nombre x un seul nombre f(x) ; f : x ↦ f(x) ; f(x) est l'image de x ; si f(a) = b, a est un antécédent de b ; un nombre a une seule image, mais peut avoir zéro, un ou plusieurs antécédents — 3-040",
  "C2. Vrai ou faux, 4 var. : un nombre peut avoir deux images (faux) ; un nombre peut avoir plusieurs antécédents (vrai) ; f(3) = 7 signifie que 3 est l'image de 7 (faux) ; si g(x) = 2x + 5, l'image de 0 est 5 (vrai) ×2 — 3-040"],
  note="1 carte + 5 questions : traduire f(a) = b en phrases (6897aa8b, variations 0 à 2 ; la 3 demande un calcul, elle reste aux Applications d'un autre chapitre)."),
 dict(p=P1, g='Avec une formule', r='Généralités sur les fonctions', t='Méthodes', m=[], ecrire=[
  "M1. « f(x) = 3x − 2. On cherche l'antécédent de 4 : que faire ? » choix simple, 3 var. (antécédent de 4 → résoudre 3x − 2 = 4 ; image de 4 → calculer f(4) ; « le nombre qui a pour image 4 » → résoudre) ; pièges : calculer f(4) ; résoudre 3x − 2 = 0 ; lire le coefficient ×2 — 3-040",
  "M2. Calculer l'image de −3 par f(x) = 2x² − x : 4 étapes à ranger (remplacer x par (−3), entre parenthèses ; calculer le carré ; calculer les produits ; calculer la somme) ×1 — 3-039"],
  note="3 questions, aucune ne fait le calcul."),
 dict(p=P1, g='Avec une formule', r='Généralités sur les fonctions', t='Applications',
  m=[('7c7b7593', 5, [0, 1, 2, 3, 4, 5]), ('6ad254b4', 2, [0, 1, 4, 5])], ecrire=[],
  note="7 questions : images par ax² + bx + c, par un produit, par −x² + c, puis antécédents par ax, ax + b, a(x + b) + c (7c7b7593, variations 0 à 5 ; la 6, antécédent fractionnaire, écartée) ; compléter un tableau de valeurs à partir de la formule (6ad254b4, variations 0, 1, 4, 5)."),
 dict(p=P1, g='Avec un tableau de valeurs', r='Généralités sur les fonctions', t='Méthodes', m=[], ecrire=[
  "M3. « Dans ce tableau de valeurs, où lire l'image de 3 ? » choix simple, 2 var. (image de 3 : chercher 3 dans la ligne de x, lire en dessous ; antécédents de 3 : chercher 3 dans la ligne de f(x), lire au-dessus, tous) ; pièges : la ligne inversée ; un seul antécédent alors qu'il y en a deux ×1 — 3-039"],
  note="1 question."),
 dict(p=P1, g='Avec un tableau de valeurs', r='Généralités sur les fonctions', t='Applications',
  m=[('d820232a', 4, [0, 1, 5, 6, 7]), ('6ad254b4', 1, [3])], ecrire=[],
  note="5 questions : image et antécédent dans un tableau, antécédents multiples ou aucun, deux fonctions de même image (d820232a, variations 0, 1, 5, 6, 7), quelle formule pour ce tableau (6ad254b4, variation 3)."),
 dict(p=P1, g='Avec une courbe', r='Généralités sur les fonctions', t='Cours', m=[], ecrire=[
  "C3. Carte « Trois façons de donner une fonction » : formule f(x) = …, tableau de valeurs (ligne x, ligne f(x)), courbe représentative : les points de coordonnées (x ; f(x)) ; le point A(a ; b) est sur la courbe si et seulement si f(a) = b — 3-039",
  "C4. Vrai ou faux, 3 var. : A(2 ; 5) est sur la courbe de f si et seulement si f(2) = 5 (vrai) ; sur la courbe, l'image se lit sur l'axe des abscisses (faux) ; une droite verticale peut couper la courbe d'une fonction en deux points (faux) ×2 — 3-039"],
  note="1 carte + 2 questions."),
 dict(p=P1, g='Avec une courbe', r='Généralités sur les fonctions', t='Méthodes', m=[], ecrire=[
  "M4. « Pour lire sur la courbe l'image de 2 (ou les antécédents de 2), par où partir ? » choix simple, 2 var. (image : de 2 sur l'axe des abscisses, verticale jusqu'à la courbe, lire l'ordonnée ; antécédents : de 2 sur l'axe des ordonnées, horizontale, lire les abscisses de tous les points rencontrés) ; pièges : l'axe inversé ; un seul point ×2 — 3-039"],
  note="2 questions."),
 dict(p=P1, g='Avec une courbe', r='Généralités sur les fonctions', t='Applications',
  m=[('d820232a', 4, [2, 3, 8, 10]), ('6ad254b4', 2, [2, 6]), ('4aaa75c0', 2)], ecrire=[],
  note="8 questions : lire une image, des antécédents (un, plusieurs, aucun) sur une courbe (d820232a, variations 2, 3, 8, 10 ; la 9, « résoudre graphiquement f(x) = k », est la même lecture sous un autre nom : elle viendra avec les équations), compléter un tableau en lisant la courbe (6ad254b4, variations 2 et 6), calculer des images puis placer les points (4aaa75c0)."),
 dict(p=P1, g='Une grandeur en fonction d\'une autre', r='Généralités sur les fonctions', t='Problèmes',
  m=[('cb545bd7', 3, [0, 1, 3, 5, 6]), ('e678f1d0', 2, [0, 1, 2, 4])], ecrire=[
  "P1. Aire d'un rectangle de périmètre 20 cm, de largeur x : A(x) = x(10 − x) ; calculer A(3) ; puis, avec le tableau de valeurs donné, les antécédents de 21 (3 et 7) ; 2 cases, 2 var. (périmètre 20 ou 24) ×1 — 3-039",
  "P2. Hauteur d'une balle en fonction du temps, lue sur sa courbe : hauteur au bout de 1 s (image) ; à quels instants la balle est-elle à 4 m ? (deux antécédents) ; 2 cases, 2 var. ×1 — 3-039"],
  note="7 questions : exprimer une grandeur en fonction d'une autre (cb545bd7, 4e, variations 0, 1, 3, 5, 6 ; la 2, périmètre, et la 4, à choix, écartées), passer d'une formule en contexte à un tableau ou à une courbe (e678f1d0, 4e), puis P1 et P2, qui emploient image et antécédent en contexte, ce qu'aucun modèle ne fait."),
 dict(p=P1, g=None, r='Généralités sur les fonctions', t='Bilan',
  m=[('6897aa8b', 1, [0, 1, 2]), ('7c7b7593', 2, [0, 1, 2, 3, 4, 5]), ('6ad254b4', 1, [0, 1, 4, 5]), ('d820232a', 3, [0, 1, 2, 3, 5, 6, 8, 10]),
     ('4aaa75c0', 1), ('cb545bd7', 1, [0, 1, 3, 5, 6])], ecrire=[],
  note="9 de l'existant + les 8 neufs évaluables de la partie (C2, M1, M2, M3, C4, M4, P1, P2 ; cartes exclues) → 17. d820232a ×3 sur ses variations tableau et courbe (un modèle ne peut figurer qu'une fois dans une série)."),
 dict(p=P2, g=None, r='blocs personnalisés', t='Algorithmes', m=[('0a470416', 4)], ecrire=[
  "G1. Un bloc qui calcule une image, 2 var. : « définir f (x) : mettre [résultat] à (x × x − 3) » puis « f (4) ; dire résultat » → 13 ; « définir prix (n) : mettre [p] à (2,5 × n + 4) », prix (6) → 19 ; case, erreurs prévues (priorités : (x × x) − 3 calculé x × (x − 3) ; x × x lu 2x ; bloc appliqué deux fois) ×2 — 3-050"],
  note="6 questions : le bloc personnalisé (0a470416, 4 variations : boucle, compte, longueur tracée, losange à compléter) et G1, qui relie le bloc à paramètre à la fonction (entrée → sortie). Partie à part : un bilan ne contient pas d'algorithme."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["4", "5"]).
PREPARATION = [
 dict(titre="Programmes de calcul", m=[('edcc194a', 2, [0, 1]), ('bd2aa548', 1, [0, 1])],
  note="3 questions de 4e : appliquer un programme à un nombre (l'image), le remonter (l'antécédent)."),
 dict(titre="Lire un tableau ou un graphique", m=[('87e396e4', 2), ('6f3c6c5f', 2, [0, 2])],
  note="4 questions de 5e : lire une valeur dans un tableau et sur un graphique, dans les deux sens."),
]

# Modèles publiés repris sans erreur prévue (variations retenues, numérotées depuis 0) : erreurs prévues ajoutées dans le lot.
COMPLETER = {
 'd820232a': "variations 0, 1, 2, 3, 5, 6, 8",
 '6ad254b4': "variations 0, 1, 2 et 4 (case 2)",
 '0a470416': "variations 0 à 3 (case 1 de la 3)",
 'cb545bd7': "variations 0, 1, 3",
 'e678f1d0': "variations 0 (cases 1, 2) et 1",
 'edcc194a': "variations 0, 1",
 'bd2aa548': "variations 0, 1",
 '87e396e4': "variations 0 à 2",
 '6f3c6c5f': "variations 0, 2",
}

ECARTES = {
 'b213f446': "représenter une fonction affine (3e) : chapitre 10 ; rangé sous 3-039, à déplacer sous le point des fonctions affines (3-044) à ce chapitre-là",
 '2cc9db57': "écrire une formule reliant deux grandeurs (5e) : cb545bd7 (4e) le fait en notation f",
 'fa0c8afd': "employer « en fonction de » (5e) : idem",
 '5e4f9ecf': "tableau de valeurs à partir d'une formule (5e) : 6ad254b4 (3e) le fait avec f(x)",
 '2b3be6d7': "placer les points d'un tableau (5e) : 4aaa75c0 (3e) le fait",
 '15dd2a0f': "programme de calcul et lettre (4e) : calcul littéral, chapitre 4",
 'Modèles de 2de': "cours, méthodes et lectures graphiques de 2de (e0462bd8, b56022e4, a5148699, 47574c36, cc88ebd3, 17809937…) : niveau suivant, non repris ; les modèles neufs de 3e les reprennent à la mesure du collège",
}

PLUS_LOIN = "Le prolongement du BO (« méthode de simple fausse position », problèmes du type y = ax) relève des fonctions linéaires (chapitre 7) : pas de série « Pour aller plus loin » ici."


def li(x):
    return f"<li>{html.escape(x)}</li>"


def mods(m):
    out = []
    for e in m:
        v = f", variations {', '.join(map(str, e[2]))}" if len(e) > 2 else ""
        out.append(f"<code>{e[0]}</code> ×{e[1]}{v}")
    return " · ".join(out)


if __name__ == '__main__':
    o = ["<h2>Découpage et composition</h2>",
         "<p>Chapitre 5 de 3e, 3 points : 3-039 (représentations : formule, tableau, courbe), 3-040 (image, antécédents), 3-050 (structurer des programmes). "
         "Titres : <i>3e · &lt;groupe&gt; · &lt;type&gt;</i> ; bilan : <i>3e · Notion de fonction · Bilan</i>.</p>",
         "<table><tr><th>Partie</th><th>Groupe</th><th>Notion</th><th>Type</th><th>Modèles publiés</th><th>À écrire</th><th>Recommandation</th></tr>"]
    for s in S:
        o.append("<tr>" + "".join(f"<td>{c}</td>" for c in [
            html.escape(s['p']), html.escape(s['g'] or '—'), html.escape(s['r']), s['t'], mods(s['m']) or '—',
            "<ul>" + "".join(li(x) for x in s['ecrire']) + "</ul>" if s['ecrire'] else '—', html.escape(s['note'])]) + "</tr>")
    o.append("</table><h3>Préparation (niveaux 4 et 5)</h3><ul>")
    for p in PREPARATION:
        o.append(f"<li><b>{html.escape(p['titre'])}</b> : {mods(p['m'])} — {html.escape(p['note'])}</li>")
    o.append("</ul><h3>Publiés à compléter (erreurs prévues)</h3><ul>")
    o += [f"<li><code>{k}</code> : {html.escape(v)}</li>" for k, v in COMPLETER.items()]
    o.append("</ul><h3>Écartés</h3><ul>")
    o += [f"<li><code>{html.escape(k)}</code> : {html.escape(v)}</li>" for k, v in ECARTES.items()]
    o.append(f"</ul><p>{html.escape(PLUS_LOIN)}</p><h2>Les modèles publiés retenus</h2>")
    print("\n".join(o))
