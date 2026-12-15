# Découpage et composition des séries de « Lire une droite : les fonctions affines » (3e)
# m = (id8, quantité[, variations]) ; « ecrire » = modèles à écrire (id provisoire, quantité) ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Sortie : l'introduction HTML de la page à cocher (python3 <ce fichier> > intro.html) ;
# `python3 <ce fichier> --total` : nombre de questions par série et total (jamais compté à la main).
import html
import sys

P = 'Fonctions affines'
G1 = "Expression d'une fonction affine"
G2 = "Droite d'une fonction affine"
G3 = 'Coefficients lus sur la droite'
R1 = 'expression et droite'
R3 = "coefficient directeur et ordonnée à l'origine"
S = [
 # ---------- Groupe 1 : l'expression ----------
 dict(p=P, g=G1, r=R1, t='Cours', m=[('2d29792b', 2)], ecrire=[
  ("C1. Carte « La fonction affine » : f(x) = ax + b ; a est le coefficient directeur, b l'ordonnée à l'origine ; b = 0 : fonction linéaire (ch. 7) ; a = 0 : fonction constante ; l'image d'un nombre : le multiplier par a, puis ajouter b ; exemple f(x) = 3x − 2 : f(4) = 10, f(0) = −2 ; sa représentation graphique est une droite — 3-044", 0),
  ("C2. Vrai ou faux, 4 var. : f(x) = 5 − 2x est affine (vrai, a = −2, b = 5) ; f(x) = x² + 1 est affine (faux) ; une fonction linéaire est une fonction affine (vrai, b = 0) ; f(x) = 3/x est affine (faux) — 3-044", 4)],
  note="1 carte + 6 questions : C2, puis le vocabulaire (2d29792b : a s'appelle le coefficient directeur, b l'ordonnée à l'origine, dans les deux ordres d'écriture)."),
 dict(p=P, g=G1, r=R1, t='Méthodes', m=[('c94c0a9d', 1, [1])], ecrire=[
  ("M1. Choix simple, 3 var., sans calcul : « f(x) = (x + 3)² − x² est-elle affine ? On… » → développe et réduit, puis regarde si on obtient ax + b (pièges : non, à cause du carré ; oui, car il y a des x) ; « Le point A(2 ; 7) est-il sur la droite de f(x) = 3x + 1 ? On… » → calcule f(2) et compare à 7 (pièges : calcule f(7) ; résout 3x + 1 = 2) ; « f(x) = 5 − 2x : son coefficient directeur est… » → −2, le nombre qui multiplie x, avec son signe (pièges : 5, le premier nombre écrit ; 2 ; −5) — 3-044", 3)],
  note="4 questions : M1, puis l'image par f(x) = 3x − 2, quel calcul (c94c0a9d v1, déjà au ch. 5 ; sa maîtrise compte dans les deux)."),
 dict(p=P, g=G1, r=R1, t='Applications', m=[('0d43f797', 2), ('9414e0a3', 3), ('15ddcc75', 3), ('7c07749c', 2)], ecrire=[],
  note="10 questions, toutes publiées : reconnaître une fonction affine sur son expression (0d43f797, 12 var.) ; lire a et b sur l'expression, réduite ou non (9414e0a3, 8 var.) ; calculer une image (15ddcc75, 6 var.) ; un point est-il sur la droite ? (7c07749c)."),
 dict(p=P, g=G1, r=R1, t='Problèmes', m=[], ecrire=[
  ("P1. Un tarif affine, deux cases (image, puis antécédent), 2 var. : salle de sport, abonnement b € puis a € la séance : prix de n séances ; nombre de séances pour p € ; taxi, prise en charge b € puis a € le km (a décimal) : prix de d km ; distance pour p €. Erreurs, case 1 : a × n (b oublié) ; (a + b) × n ; a + b × n. Case 2 : p ÷ a (b oublié) ; (p + b) ÷ a ; p − b — 3-066", 2),
  ("P2. Deux tarifs, deux cases, 2 var. : piscine, tarif A : a € l'entrée ; tarif B : abonnement b € puis c € l'entrée ; prix de n entrées avec A, avec B (case 2 : B, affine) ; puis, choix : quel tarif est le moins cher pour n entrées ? (v2 : location de vélo, à l'heure ou au forfait). Erreurs, case B : c × n ; (b + c) × n ; b + c — 3-066", 2)],
  note="4 questions : modéliser par une fonction affine et l'utiliser (image ; antécédent par une équation du ch. 8)."),
 # ---------- Groupe 2 : la droite ----------
 dict(p=P, g=G2, r=R1, t='Cours', m=[], ecrire=[
  ("C3. Vrai ou faux, 4 var. : la représentation graphique d'une fonction affine est une droite (vrai) ; toute droite représente une fonction affine (faux : une droite parallèle à l'axe des ordonnées) ; la droite de f(x) = 4 est parallèle à l'axe des abscisses (vrai) ; la droite de f(x) = 2x + 3 passe par l'origine (faux) — 3-044", 4)],
  note="4 questions ; la carte C1 dit déjà « une droite », la C4 dit comment la lire."),
 dict(p=P, g=G2, r=R1, t='Méthodes', m=[], ecrire=[
  ("M2. Choix simple, 2 var. : « Pour tracer la droite de f(x) = 2x − 1, on place… » → (0 ; −1) et (1 ; 1) (pièges : (0 ; 2) et (1 ; 1) ; (−1 ; 0) et (2 ; 0) ; (0 ; −1) et (1 ; 2)) ; « … de f(x) = −x/2 + 3 » → (0 ; 3) et (2 ; 2) (pièges : (0 ; −1/2) et (2 ; 3) ; (3 ; 0) et (0 ; 2) ; (0 ; 3) et (2 ; 4)) — 3-044", 2)],
  note="2 questions, sans tracé : quels points calculer (b d'abord, puis un point facile)."),
 dict(p=P, g=G2, r=R1, t='Applications', m=[('b213f446', 3, [0, 2, 3, 4]), ('1c5bce2c', 3)], ecrire=[],
  note="6 questions, publiées : tracer la droite (b213f446 ; la variation 1, linéaire, est au ch. 7, écartée) ; reconnaître une fonction affine sur sa courbe (1c5bce2c, 12 courbes)."),
 # ---------- Groupe 3 : coefficients lus sur la droite ----------
 dict(p=P, g=G3, r=R3, t='Cours', m=[], ecrire=[
  ("C4. Carte « Lire a et b sur la droite » : b est l'ordonnée du point où la droite coupe l'axe des ordonnées (f(0) = b) ; a : quand x augmente de 1, f(x) augmente de a ; entre deux points de la droite, a = (déplacement vertical) ÷ (déplacement horizontal) ; a > 0 : la droite monte ; a < 0 : elle descend ; a = 0 : elle est horizontale ; exemple sur une droite tracée — 3-045, 3-067", 0),
  ("C5. Vrai ou faux, 4 var. : b se lit où la droite coupe l'axe des ordonnées (vrai) ; b se lit où la droite coupe l'axe des abscisses (faux) ; si la droite descend, a est négatif (vrai) ; pour lire a, on avance de 1 vers le haut et on compte de combien on va vers la droite (faux) — 3-067", 4)],
  note="1 carte + 4 questions."),
 dict(p=P, g=G3, r=R3, t='Méthodes', m=[], ecrire=[
  ("M3. Choix simple, 3 var., sans lire de valeur : « Pour lire a sur la droite, on… » → part d'un point de la droite, avance de 1 vers la droite, compte de combien on monte ou on descend (pièges : lit où la droite coupe l'axe des ordonnées ; avance de 1 vers le haut ; lit où elle coupe l'axe des abscisses) ; « Pour lire b… » → ordonnée du point sur l'axe des ordonnées (pièges : abscisse du point sur l'axe des abscisses ; ordonnée du point d'abscisse 1) ; « Entre deux points de la droite, on avance de 3 et on monte de 2 : a vaut… » → 2/3 (pièges : 3/2 ; 2 ; 5) — 3-067", 3)],
  note="3 questions."),
 dict(p=P, g=G3, r=R3, t='Applications', m=[('c64028b0', 2), ('0d0e88f5', 2), ('b9771108', 2), ('51a8db37', 3), ('8725107f', 1, [0])], ecrire=[],
  note="10 questions, publiées : lire b (c64028b0) ; lire a entier (0d0e88f5), fractionnaire (b9771108) ; lire l'expression complète (51a8db37) ; l'expression par f(0) et une image (8725107f v0 seule : les v1 à v4, deux images quelconques, sont du calcul de 2de)."),
 dict(p=P, g=G3, r=R3, t='Problèmes', m=[], ecrire=[
  ("P3. Une droite en contexte, deux cases, 2 var. : coût d'une location de voiture en fonction des km (droite tracée, graduations de 50 en 50 km, 20 en 20 €) : le forfait (b) ; le prix d'un km (a) ; réservoir qui se vide : volume au départ (b) ; de combien il diminue chaque minute (−a, dit en mots). Erreurs, b : l'abscisse d'un point ; une ordonnée lue ailleurs ; a : l'inverse ; le prix total d'un point lu ; le signe — 3-045, 3-067", 2)],
  note="2 questions : interpréter b (valeur de départ) et a (ce qui s'ajoute par unité) dans une situation."),
 # ---------- Bilan ----------
 dict(p=P, g=None, r='Fonctions affines', t='Bilan',
  m=[('9414e0a3', 1), ('15ddcc75', 1), ('b213f446', 1, [0, 2, 3, 4]), ('1c5bce2c', 1), ('c64028b0', 1), ('51a8db37', 1), ('b9771108', 1)],
  ecrire=[("C2", 1), ("M1", 1), ("P1", 1), ("C3", 1), ("M2", 1), ("C5", 1), ("M3", 1), ("P3", 1)],
  note="7 de l'existant + 8 neufs évaluables (cartes exclues) → 15 questions ; au moins une par série des trois groupes. Aucun programme ni démonstration."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["5"]).
PREPARATION = [
 dict(titre="Repère et coordonnées", m=[('d4f38d30', 2, [0, 3]), ('d4d56c1b', 2)],
  note="4 questions de 5e : lire les coordonnées d'un point (relatives, puis graduations de 2 ou de 5), placer un point. Lire et placer des points sert à tracer une droite et à lire a et b."),
]

# Modèles publiés repris sans erreur prévue (variations retenues, numérotées depuis 0) : erreurs prévues ajoutées dans le lot.
COMPLETER = {
 '15ddcc75': "variation 0 (image de c par ax + b) : a + c + b ; a × c (b oublié) ; a × (c + b)",
 'd4f38d30': "variation 0 (Préparation, lire les coordonnées) : abscisse et ordonnée inversées ; signe oublié ; l'autre coordonnée recopiée",
 'b213f446': "pas d'erreur prévue (tracé) mais un défaut : variation 0, a = b = ±3, le point B(1 ; ±6) de la correction sort du repère (−5 à 5) ; B pris en x = −1 dans ce cas (relevé par la page à cocher)",
}

ECARTES = {
 'modèles de 2de (3d2b0f2b, 84509189, 912d267f, ddb2bf4e, 1354f768, d49de3f3…)': "notation f(x) = mx + p de 2de, et taux d'accroissement ; la 3e écrit ax + b : Cours et Méthodes neufs",
 'variations et signe (7c0ee046, 272665a9, a29a6928…)': "2de, hors BO de 3e",
 'cb545bd7, e678f1d0 (4e, formules et tarifs)': "déjà dans les Problèmes du ch. 5 (notion de fonction) ; P1 à P3 neufs pour le chapitre",
 '8725107f v1 à v4': "deux images quelconques, coefficient par le calcul : 2de (point 2-322) ; v0 gardée (b lu sur f(0))",
 'b213f446 v1': "fonction linéaire, déjà au ch. 7 (aa186981)",
 '27ac630c « Relier une droite à sa fonction affine »': "brouillon du chantier « associer », en attente de l'essai et de la publication par David ; à ajouter aux Applications du groupe 3 une fois publié",
 '2bdb3db6 (4e, racine)': "ax + b = 0 : vu au ch. 8 (équations)",
}

PLUS_LOIN = ("Le BO de 3e n'a pas de prolongement pour les fonctions affines : pas de série « Pour aller plus loin ».")

RANGEMENT = ("Déplacement validé le 2026-12-13 (chantier series-3e-fonctions) : b213f446 « Représenter graphiquement une fonction affine », "
             "rangé sous 3-039 (Généralités sur les fonctions, 10 modèles publiés), va sous 3-044 et le nœud « expression et droite » ; "
             "dans la migration de rangement du lot.")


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
 "Une seule partie « Fonctions affines », trois groupes : « Expression d'une fonction affine » et « Droite d'une fonction affine » rangés sous « expression et droite », « Coefficients lus sur la droite » sous « coefficient directeur et ordonnée à l'origine » ; un bilan rangé sous « Fonctions affines » ? Recommandation : oui.",
 "Noms de groupe distincts de ceux du ch. 7 (« Définition et image », « Représentation graphique » y sont déjà : le script refuserait les titres) ? Recommandation : oui.",
 "Pas de série « Pour aller plus loin » (le BO n'en propose pas), et 8725107f réduit à sa variation 0 ? Recommandation : oui.",
 "Préparation « Repère et coordonnées » (5e, 4 questions), niveauxPreparation = [\"5\"] ; aucun modèle d'un autre niveau dans le bloc (niveauxAcceptes vide) ? Recommandation : oui.",
 "Déplacer b213f446 sous 3-044 et « expression et droite » dans la migration de rangement du lot (déjà validé le 13/12) ? Recommandation : oui.",
]

if __name__ == '__main__':
    if '--total' in sys.argv:
        total()
        sys.exit(0)
    o = ["<h2>Découpage et composition</h2>",
         "<p>Chapitre 10 de 3e, 4 points : 3-044 (reconnaître une fonction affine, expression ou droite), 3-066 (calculer une image), "
         "3-045 (lire graphiquement l'ordonnée à l'origine), 3-067 (lire graphiquement le coefficient directeur). Les Applications existent "
         "(11 modèles de 3e publiés) ; aucun Cours ni Méthode de 3e, aucun Problème propre au chapitre. "
         "Titres : <i>3e · &lt;groupe&gt; · &lt;type&gt;</i> ; bilan : <i>3e · Fonctions affines · Bilan</i>.</p>",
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
    o.append(f"</ul><p>{html.escape(PLUS_LOIN)}</p><p>{html.escape(RANGEMENT)}</p><h2>Les modèles publiés retenus</h2>")
    print("\n".join(o))
