# Découpage et composition des séries de « Résoudre x² = a : racine carrée et fonction carré » (3e)
# m = (id8, quantité[, variations]) ; « ecrire » = modèles à écrire (id provisoire, quantité) ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Sortie : l'introduction HTML de la page à cocher (python3 <ce fichier> > intro.html) ;
# `python3 <ce fichier> --total` : nombre de questions par série et total (jamais compté à la main).
import html
import sys

P1 = 'Équation x² = a'
P2 = 'Fonction carré'
P3 = 'Boucle conditionnelle'
G1 = 'Résoudre x² = a'
G2 = 'Racine carrée en situation'
G3 = 'La fonction carré'
G4 = 'Résoudre graphiquement'
G5 = 'Approcher une racine carrée'
R1 = 'x² = a'
R2 = 'techniques de calcul'
R3 = 'définition et courbe'
R4 = 'x² = k, x² < k'
R34 = 'Fonction carré'
R5 = 'boucle non bornée'
S = [
 # ---------- Partie 1, groupe 1 : résoudre x² = a ----------
 dict(p=P1, g=G1, r=R1, t='Cours', m=[], ecrire=[
  ("C1. Carte « L'équation x² = a » : rappel, √a est le nombre positif dont le carré vaut a (a ⩾ 0) ; si a > 0, deux solutions, √a et −√a ; si a = 0, une seule, 0 ; si a < 0, aucune (un carré est positif ou nul) ; exemples x² = 49 → 7 ou −7, x² = 5 → √5 ou −√5, x² = −4 → aucune — 3-008", 0),
  ("C2. Vrai ou faux, 4 var. : x² = 9 a pour seule solution 3 (faux) ; x² = −4 n'a pas de solution (vrai) ; x² = 0 a deux solutions (faux) ; les solutions de x² = 7 sont √7 et −√7 (vrai) — 3-008", 2),
  ("C3. Choix simple, 3 var., sans calcul : « L'équation x² = a a… » deux solutions / une seule / aucune, avec a tiré positif, nul ou négatif, et sous la forme x² + c = 0 (piège : « x² + 5 = 0 a deux solutions ») — 3-008", 2)],
  note="1 carte + 4 questions : le nombre de solutions selon le signe de a, puis les solutions elles-mêmes."),
 dict(p=P1, g=G1, r=R1, t='Méthodes', m=[], ecrire=[
  ("M1. Choix simple, 3 var. : « Pour résoudre 3x² = 27, on commence par… » diviser les deux membres par 3 (pièges : prendre la racine de 27 ; diviser par 2 ; soustraire 3) ; x² − 5 = 11 → ajouter 5 ; x² + 4 = 0 → isoler x² : x² = −4, donc aucune solution — 3-008", 2),
  ("M2. Résoudre 2x² − 18 = 0 : 4 étapes à ranger (2x² = 18 ; x² = 9 ; 9 > 0, donc deux solutions ; x = 3 ou x = −3) — 3-008", 1)],
  note="3 questions : se ramener à x² = a (isoler x²), puis conclure selon le signe de a."),
 dict(p=P1, g=G1, r=R1, t='Applications', m=[('3806ee3d', 5, [0, 1, 2, 3, 4])], ecrire=[],
  note="5 questions, une par variation : carré parfait (v0), √a (v1), a nul ou négatif (v2), a fraction (v3), kx² − c = 0 (v4). Aucune erreur prévue aujourd'hui : à compléter dans le lot."),
 # ---------- Partie 1, groupe 2 : problèmes ----------
 dict(p=P1, g=G2, r=R2, t='Méthodes', m=[], ecrire=[
  ("M3. Choix simple, 3 var., sans calcul : « Quel calcul donne la longueur cherchée ? » côté d'un carré d'aire A → √A (pièges : A ÷ 4, A ÷ 2, A²) ; rayon d'un disque d'aire A → √(A ÷ π) (pièges : √A ÷ π, A ÷ π, A ÷ 2π) ; hauteur atteinte par une échelle (Pythagore) → √(L² − d²) (pièges : L − d, √(L² + d²), L² − d²) — 3-009", 2)],
  note="2 questions : reconnaître le calcul (une racine carrée) avant de le faire."),
 dict(p=P1, g=G2, r=R2, t='Problèmes', m=[('70449b92', 3, [1, 2, 3]), ('d9eb247d', 2, [0, 1, 2]), ('b14419e7', 1, [0, 1, 2]), ('9fa43ab4', 1, [1, 2])], ecrire=[
  ("P1. Case avec unité, 2 var. : chute d'un objet, d = 5t² (d en m, t en s) : durée de chute depuis h m, arrondie au dixième (on écarte la solution négative) ; périmètre d'un carré d'aire A (racine puis × 4), valeur exacte ou arrondie. Erreurs : h ÷ 5 sans racine ; √h ÷ 5 ; √(h ÷ 5) laissé négatif ou × 2 ; pour le périmètre : A ÷ 4, 4A, √A sans × 4 — 3-009", 2)],
  note="9 questions : côté d'un carré (valeur exacte, arrondie, même aire qu'un rectangle), aire agrandie, disque, échelle et écran (Pythagore), corde d'un cercle, puis P1 (la chute d'un objet : la solution négative à écarter, que l'existant ne demande pas). Un peu plus d'une dizaine : chaque problème change de figure ou de calcul."),
 dict(p=P1, g=None, r=R1, t='Bilan',
  m=[('3806ee3d', 2, [1, 2, 3, 4]), ('70449b92', 1, [1, 2]), ('d9eb247d', 1, [0, 1, 2]), ('b14419e7', 1, [0, 1, 2])],
  ecrire=[("C2", 1), ("C3", 1), ("M1", 1), ("M3", 1), ("P1", 1)],
  note="5 de l'existant + 5 neufs → 10 questions, au moins une par série. Aucun programme ni démonstration. M2 (étapes) laissée à sa série."),
 # ---------- Partie 2 : fonction carré ----------
 dict(p=P2, g=G3, r=R3, t='Cours', m=[], ecrire=[
  ("C4. Carte « La fonction carré » : f(x) = x² ; tableau de valeurs de −3 à 3 ; sa courbe est une parabole, symétrique par rapport à l'axe des ordonnées, de sommet l'origine ; deux nombres opposés ont la même image ; une image est toujours positive ou nulle — 3-046", 0),
  ("C5. Vrai ou faux, 4 var. : l'image de −3 est −9 (faux) ; la courbe passe par le point (2 ; 4) (vrai) ; −2 et 2 ont la même image (vrai) ; la courbe de la fonction carré est une droite (faux) — 3-046", 2)],
  note="1 carte + 2 questions."),
 dict(p=P2, g=G3, r=R3, t='Applications', m=[('7407f328', 3, [0, 1, 2])], ecrire=[],
  note="3 questions, une par variation : reconnaître la courbe parmi quatre (v0), compléter le tableau de valeurs (v1, erreurs prévues à ajouter : −n² pour n négatif, 2n), un point est-il sur la courbe (v2)."),
 dict(p=P2, g=G4, r=R4, t='Méthodes', m=[], ecrire=[
  ("M4. Choix simple, 2 var., sans calcul : « Pour résoudre graphiquement x² = 5, on… » trace la droite d'équation y = 5 et lit les abscisses des points d'intersection (pièges : on lit les ordonnées ; on trace la droite x = 5 ; on lit l'image de 5) ; « la droite y = −3 ne coupe pas la courbe : l'équation x² = −3… » n'a aucune solution — 3-053", 2)],
  note="2 questions."),
 dict(p=P2, g=G4, r=R4, t='Applications', m=[('8cb2cdfd', 3, [0, 1, 2])], ecrire=[
  ("A1. Choix simple sur la courbe, 2 var. : « Les solutions de x² = a sont environ… » (a non carré, entre 2 et 8) : −√a et √a au dixième (pièges : √a seul ; −a et a ; a² et −a²) — 3-053", 1)],
  note="4 questions : solutions entières (v0), une seule solution (v1, x² = 0), aucune (v2), et A1 (valeurs approchées : l'existant ne lit que des solutions entières)."),
 dict(p=P2, g=None, r=R34, t='Bilan',
  m=[('7407f328', 2, [0, 1, 2]), ('8cb2cdfd', 1, [0, 2])],
  ecrire=[("C5", 1), ("M4", 1), ("A1", 1)],
  note="3 de l'existant + 3 neufs → 6 questions, au moins une par série."),
 # ---------- Partie 3 : algorithmes ----------
 dict(p=P3, g=G5, r=R5, t='Algorithmes', m=[('4ce8eb3c', 2, [1, 2, 3]), ('ee87b7b1', 1, [1])], ecrire=[
  ("ALG1. Programme Scratch, case, 2 var. : « x prend 0 ; répéter jusqu'à ce que x × x > a : ajouter 1 à x ; dire x − 1 » : que dit le programme ? (la partie entière de √a) ; même boucle au pas de 0,1 avec un compteur n (x = n ÷ 10) : combien de fois la boucle tourne-t-elle ? (10 × la valeur approchée par excès au dixième). Erreurs : un tour de trop ou de moins ; a ÷ 2 ; √a arrondi au lieu de tronqué — 3-049", 2),
  ("ALG2. Choix simple : la condition d'arrêt du balayage « répéter jusqu'à ce que … » pour approcher √a : x × x > a (pièges : x > a ; x × x = a, qui ne s'arrête jamais si a n'est pas un carré ; x > √a, qui suppose √a connu) — 3-049", 1)],
  note="6 questions : faire tourner une boucle « répéter jusqu'à » (4ce8eb3c), l'écrire (ee87b7b1, doubler jusqu'à dépasser), puis le balayage de √a, prolongement « algorithmes d'extraction de racines carrées » du BO (ALG1, ALG2). Hors bilan."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["4", "5"]).
PREPARATION = [
 dict(titre="Carrés et racines carrées", m=[('be35cd63', 1, [0]), ('99f5a54a', 1, [0]), ('ce6c3465', 1, [0, 1]), ('ee4e4979', 2, [0, 2, 3, 5]), ('207d451a', 1, [0])],
  note="6 questions : les carrés de 0 à 12 (automatisme du BO de 3e, modèle de 5e), √ d'un carré parfait, (√a)², une racine existe-t-elle (a positif, négatif), encadrer √n entre deux entiers (4e)."),
]

# Modèles publiés repris sans erreur prévue (variations retenues, numérotées depuis 0) : erreurs prévues ajoutées dans le lot.
COMPLETER = {
 '3806ee3d': "v0 à v4 (aucune erreur prévue) : solution négative oubliée ; a ÷ 2 ; ±√a donné pour a négatif ; v4 : racine de c sans diviser par k",
 '70449b92': "v1 à v3 : A ÷ 4 (côté pris pour le quart de l'aire) ; A ÷ 2 ; arrondi au lieu de valeur exacte (v1)",
 'd9eb247d': "v2 (disque) : √A sans diviser par π ; A ÷ π sans racine ; A ÷ 2π",
 'b14419e7': "v1, v2 : somme des carrés au lieu de la différence ; racine oubliée ; différence des longueurs",
 '7407f328': "v1 (tableau de valeurs) : −n² pour n négatif ; 2n",
 '8cb2cdfd': "v0 (deux cases) : a et −a ; a² ; v1 (x² = 0) : à voir, peut-être aucune erreur d'élève à prévoir (raison au journal)",
 '4ce8eb3c': "v1 à v3 : un tour de trop ou de moins ; le dernier ajout oublié ; seuil donné tel quel",
 'be35cd63': "Préparation : 2a ; a + a ; a² d'un voisin",
 '99f5a54a': "Préparation : a² ; a ÷ 2",
 'ce6c3465': "Préparation : √a ; 2a ; a²",
 '207d451a': "Préparation, v0 (deux cases) : n ÷ 2 ; entiers non consécutifs ; m − 1 et m",
}

ECARTES = {
 '4df558f0, 8919c37b (4e)': "doubles de ce6c3465 (carré d'une racine) ; calculs de 4e sans lien avec x² = a",
 '207d451a v1, v2': "v1 = même encadrement en contexte d'aire, v2 en choix : une variation suffit en Préparation",
 'ee4e4979 v1, v4, v6, v7': "racines de décimaux et de π : la Préparation garde entiers positifs et négatifs",
 'f702d75c, 8def23f0 (3e)': "rangés aux chapitres 8 et 4 (équation du premier degré, identités remarquables), déjà dans leurs séries",
 '4ce8eb3c v0, v4 à v6': "v0 = v1 avec un demander ; v4 à v6 (lutin, Syracuse) : boucles sans lien avec la racine carrée",
 'Modèles de 2de (ac9579d6, 0d18da49, 37f39db3, 9c4f6b4f…)': "d'un niveau postérieur (S = {…}, inéquations x² < k)",
}

PLUS_LOIN = ("Prolongements du BO : la parabole et son foyer (antennes) n'a pas de point ni de modèle ; « algorithmes d'extraction "
             "de racines carrées » va dans la série Algorithmes (ALG1, ALG2), comme les « Exemples d'algorithme » des autres chapitres. "
             "Pas de série « Pour aller plus loin ».")

RANGEMENT = ("Aucun modèle de ces notions rangé sous un autre chapitre. Les 13 neufs sont de 3e (grades ['3']), chacun sur le nœud de son "
             "point : 3-008 → « x² = a » (C1, C2, C3, M1, M2) ; 3-009 → « techniques de calcul » (M3, P1) ; 3-046 → « définition et courbe » "
             "(C4, C5) ; 3-053 → « x² = k, x² < k » (M4, A1) ; 3-049 → « boucle non bornée » (ALG1, ALG2).")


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
 "Trois parties : « Équation x² = a » (groupes « Résoudre x² = a », rangé sous « x² = a », et « Racine carrée en situation », sous « techniques de calcul »), « Fonction carré » (« La fonction carré » sous « définition et courbe », « Résoudre graphiquement » sous « x² = k, x² < k »), « Boucle conditionnelle » (Algorithmes seuls, sous « boucle non bornée », sans bilan, comme « Conditions composées » au chapitre 8) ? Recommandation : oui.",
 "Bilan de la partie « Équation x² = a » : ses deux groupes n'ont aucun nœud commun en base (« x² = a » est sous Algèbre, « techniques de calcul » sous Nombres et calculs, deux racines de l'arbre). Le ranger sous « x² = a », la notion du chapitre (les problèmes reviennent à résoudre x² = a) ? Recommandation : oui. Bilan de « Fonction carré » sous « Fonction carré », nœud commun.",
 "3806ee3d (le modèle de 3e « Résoudre x² = a ») répond « S = {−3 ; 3} », la forme du lycée ; la règle du collège (« x = ? ») ne dit rien d'une équation qui a 0, 1 ou 2 solutions. Le garder tel quel ici, avec ses erreurs prévues écrites dans sa forme actuelle, et signaler la question au chantier corrections-modeles ? Recommandation : oui (aucun modèle neuf n'a de case d'équation).",
 "Préparation en une série « Carrés et racines carrées » (6 q.), niveauxPreparation = [\"4\", \"5\"], avec les erreurs prévues de ses modèles ajoutées dans le lot ; aucun modèle d'un autre niveau dans le bloc (niveauxAcceptes vide) ? Recommandation : oui.",
 "Pas de série « Pour aller plus loin » ; le balayage de √a (prolongement du BO) en Algorithmes ? Recommandation : oui.",
]

if __name__ == '__main__':
    if '--total' in sys.argv:
        total()
        sys.exit(0)
    o = ["<h2>Découpage et composition</h2>",
         "<p>Chapitre 12 de 3e, 5 points : 3-008 (résoudre x² = a par le calcul), 3-053 (graphiquement), 3-009 (problèmes utilisant "
         "la racine carrée), 3-046 (représenter la fonction carré), 3-049 (boucle conditionnelle). Huit modèles de 3e publiés ; "
         "aucun Cours ni Méthode ; le modèle central 3806ee3d n'a aucune erreur prévue. "
         "Titres : <i>3e · &lt;groupe&gt; · &lt;type&gt;</i> ; bilans : <i>3e · &lt;partie&gt; · Bilan</i>.</p>",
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
