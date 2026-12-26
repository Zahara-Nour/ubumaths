# Découpage et composition des séries de « Modéliser la proportionnalité : les fonctions linéaires » (3e)
# m = (id8, quantité[, variations]) ; « ecrire » = modèles à écrire (id provisoire, quantité) ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Sortie : l'introduction HTML de la page à cocher (python3 <ce fichier> > intro.html) ;
# `python3 <ce fichier> --total` : nombre de questions par série et total (jamais compté à la main).
import html
import sys

P1 = 'Fonctions linéaires'
P2 = 'Proportionnalité et pourcentages'
S = [
 # ---------- Partie 1 : Fonctions linéaires (nœud « fonction linéaire ») ----------
 dict(p=P1, g='Définition et image', r='fonction linéaire', t='Cours', m=[], ecrire=[
  ("C1. Carte « La fonction linéaire » : f(x) = ax, a est le coefficient ; notation x ↦ ax ; l'image d'un nombre : le multiplier par a ; un tableau de valeurs de f est un tableau de proportionnalité de coefficient a ; f(0) = 0 ; représentation : une droite qui passe par l'origine ; exemple f(x) = 3x : f(2) = 6, f(−1) = −3 — 3-041", 0),
  ("C2. Vrai ou faux, 4 var. : f(x) = x/4 est linéaire (vrai, a = 1/4) ; f(x) = 2x + 1 est linéaire (faux) ; f(x) = x² est linéaire (faux) ; l'image de 0 par une fonction linéaire est toujours 0 (vrai) — 3-041", 4)],
  note="1 carte + 4 questions."),
 dict(p=P1, g='Définition et image', r='fonction linéaire', t='Applications', m=[('0612be84', 2, [0, 1]), ('81dda1bd', 4)], ecrire=[],
  note="6 questions : reconnaître une expression linéaire parmi quatre (0612be84, variations 0 et 1), calculer une image, a entier ou décimal, x positif ou négatif (81dda1bd, ses 4 variations)."),
 dict(p=P1, g='Coefficient et proportionnalité', r='fonction linéaire', t='Méthodes', m=[], ecrire=[
  ("M1. « f est linéaire et f(4) = 12 (ou un tableau de valeurs). Pour trouver a… » choix simple, 2 var. : diviser f(4) par 4 ; pièges : multiplier 12 par 4, soustraire 12 − 4, diviser 4 par 12 — 3-043", 2),
  ("M2. « f(x) = ax, a connu. Quel nombre a pour image k ? Que faire ? » choix simple, 2 var. (a = 5, k = 30 ; a = −3, k = 12) : diviser k par a ; pièges : multiplier k par a (l'image de k), soustraire, « on ne peut pas savoir » — 3-043", 2)],
  note="4 questions, aucune ne fait le calcul."),
 dict(p=P1, g='Coefficient et proportionnalité', r='fonction linéaire', t='Applications', m=[('45247528', 5, [0, 1, 4, 5, 6])], ecrire=[],
  note="5 questions : le coefficient a depuis un tableau de valeurs ou depuis f(n), l'expression de f, une image, un antécédent (45247528, variations 0, 1, 4, 5, 6)."),
 dict(p=P1, g='Coefficient et proportionnalité', r='fonction linéaire', t='Problèmes', m=[('45247528', 2, [2, 3])], ecrire=[
  ("P1. Une grandeur proportionnelle à une autre, modélisée par f(x) = ax : (a) image dans le contexte, (b) antécédent dans le contexte ; 2 var. (robinet : 12 L par minute, volume en 5 min, durée pour 90 L ; impression : 0,15 € la page, prix de 40 pages, nombre de pages pour 9 €) — 3-043", 2)],
  note="4 questions : l'expression de f dans deux contextes (45247528, variations 2 et 3), puis P1 (image et antécédent en contexte)."),
 dict(p=P1, g='Représentation graphique', r='fonction linéaire', t='Cours', m=[], ecrire=[
  ("C3. Vrai ou faux, 3 var. : la droite qui représente une fonction linéaire passe par l'origine (vrai) ; la droite de f(x) = ax passe par le point (1 ; a) (vrai) ; la droite de f(x) = −2x monte de gauche à droite (faux) — 3-041", 3)],
  note="3 questions (la carte C1 dit déjà la représentation graphique)."),
 dict(p=P1, g='Représentation graphique', r='fonction linéaire', t='Méthodes', m=[], ecrire=[
  ("M3. « Pour tracer la droite de f(x) = 3x (ou f(x) = 2/3 x), quels points placer ? » choix simple, 2 var. : l'origine et (1 ; 3) (l'origine et (3 ; 2)) ; pièges : (0 ; 3), (3 ; 1), (1 ; 0) — 3-041", 2),
  ("M4. Résoudre graphiquement, 2 var. : f(x) = 6, 3 étapes à ranger (repérer 6 sur l'axe des ordonnées ; tracer l'horizontale jusqu'à la droite ; lire l'abscisse du point) ; f(x) ⩽ 6, choix simple (les abscisses des points de la droite situés sous l'horizontale y = 6, ou sur elle ; pièges : au-dessus, les ordonnées, le seul point d'intersection) — 3-042, 3-065", 2)],
  note="4 questions, sans calcul."),
 dict(p=P1, g='Représentation graphique', r='fonction linéaire', t='Applications',
  m=[('0612be84', 1, [2]), ('eb04ebf7', 2), ('77500c81', 2)], ecrire=[
  ("T1. Tracer la droite d'une fonction linéaire (placer deux points, comme b213f446), 2 var. (a entier : 2, 3, −1, −2 ; a fraction : 1/2, −2/3) — 3-041", 2),
  ("A1. Lire le coefficient d'une fonction linéaire sur sa droite, 2 var. (a entier, ±1 à ±3 ; a fraction, ±1/2, ±2/3, ±3/2), grille au pas 1 ; erreurs : l'inverse (1/a), le signe oublié, la graduation voisine — 3-043", 2)],
  note="9 questions : la droite d'une fonction linéaire parmi quatre tracés (0612be84, variation 2), tracer (T1), lire a (A1), résoudre f(x) = k et f(x) ⩽ k sur la droite (eb04ebf7, 77500c81, a positif ou négatif)."),
 dict(p=P1, g=None, r='fonction linéaire', t='Bilan',
  m=[('0612be84', 1, [0, 1, 2]), ('81dda1bd', 1), ('45247528', 2, [0, 1, 4, 5, 6]), ('eb04ebf7', 1), ('77500c81', 1)],
  ecrire=[("C2", 1), ("M1", 1), ("M2", 1), ("P1", 1), ("C3", 1), ("M3", 1), ("M4", 1), ("T1", 1), ("A1", 1)],
  note="6 de l'existant + 9 neufs évaluables (cartes exclues) → 15 questions ; une au moins par groupe (définition, image, coefficient, contexte, droite, résolution graphique)."),
 dict(p=P1, g='Pour aller plus loin', r='fonction linéaire', t='Problèmes', m=[], ecrire=[
  ("F1. Méthode de simple fausse position (prolongement du BO, problèmes y = ax) : « un nombre augmenté de son quart donne 35 ; on essaie 4 → 5 ; 35 = 7 × 5 ; donc le nombre est 7 × 4 = 28 », une case par étape (résultat de l'essai, facteur, nombre cherché), 2 var. (son quart / son tiers) ; erreurs : 35 − 5, le facteur appliqué à 5, l'essai recopié — 3-043", 2)],
  note="2 questions, hors bilan, en fin de partie (titre « 3e · Fonctions linéaires · Pour aller plus loin · Problèmes »)."),
 # ---------- Partie 2 : Proportionnalité et pourcentages ----------
 dict(p=P2, g='Proportionnalité et Thalès', r='caractérisation', t='Applications', m=[('19889310', 2)], ecrire=[],
  note="2 questions : l'égalité de Thalès sur la droite d'une situation de proportionnalité, puis une ordonnée calculée par Thalès (19889310, ses 2 variations). Petite série : rien d'autre ne vérifie ce point sans meubler."),
 dict(p=P2, g='Pourcentages', r='variations en pourcentage', t='Cours', m=[('d727be44', 1, [2])], ecrire=[
  ("C4. Carte « Augmenter ou diminuer de t % » : augmenter de t %, c'est ajouter t % de la valeur, ou multiplier par 1 + t/100 ; diminuer de t %, retrancher t %, ou multiplier par 1 − t/100 ; 120 € augmenté de 20 % : 120 + 24 = 144 = 120 × 1,2 ; diminué de 20 % : 120 − 24 = 96 = 120 × 0,8 ; coefficient > 1 : augmentation, < 1 : diminution ; appliquer un pourcentage, c'est appliquer la fonction linéaire x ↦ (1 + t/100)x — 3-036", 0),
  ("C5. Vrai ou faux, 4 var. : multiplier par 0,8, c'est diminuer de 80 % (faux) ; multiplier par 1,05, c'est augmenter de 5 % (vrai) ; augmenter de 100 %, c'est doubler (vrai) ; multiplier par 1,5, c'est augmenter de 1,5 % (faux) — 3-036, 3-063", 4)],
  note="1 carte + 5 questions : C5 et « multiplier par x : augmentation ou diminution ? » (d727be44, 4e, variation 2)."),
 dict(p=P2, g='Pourcentages', r='variations en pourcentage', t='Méthodes', m=[], ecrire=[
  ("M5. « Quel calcul ? » choix simple, 3 var. : nouveau prix après une hausse de 15 % (× 1,15 ; pièges × 0,15, + 15, × 15) ; après une baisse de 15 % (× 0,85 ; pièges × 0,15, × 1,15, − 15) ; « le prix passe de 80 € à 92 € : de quel pourcentage a-t-il augmenté ? » (92 ÷ 80 = 1,15, donc 15 % ; pièges 92 − 80 = 12 %, 80 ÷ 92, 92 % ) — 3-036, 3-063", 3)],
  note="3 questions, sans calcul."),
 dict(p=P2, g='Pourcentages', r='variations en pourcentage', t='Applications',
  m=[('290dcf6f', 2), ('24f7a007', 2), ('ccb51039', 3, [0, 1, 2]), ('76f5f143', 3, [0, 1, 2])], ecrire=[],
  note="10 questions : appliquer +10, +20, +50, +100 % sans coefficient (290dcf6f, 3-068) et −10… % (24f7a007, 3-069) ; coefficient d'une hausse, d'une baisse, nouveau prix par le coefficient, taux lu sur le coefficient (ccb51039 et 76f5f143, 4e et 3e, variations 0, 1, 2)."),
 dict(p=P2, g='Pourcentages', r='variations en pourcentage', t='Problèmes',
  m=[('ccb51039', 2, [3, 4]), ('76f5f143', 2, [3, 4])], ecrire=[],
  note="4 questions en contexte : effectif d'un collège, population, facture, prix (taux d'une évolution, valeur après évolution ; variations 3 et 4 de ccb51039 et 76f5f143)."),
 dict(p=P2, g=None, r='Proportionnalité', t='Bilan',
  m=[('19889310', 1), ('290dcf6f', 1), ('24f7a007', 1), ('ccb51039', 2, [0, 1, 2, 3, 4]), ('76f5f143', 2, [0, 1, 2, 3, 4])],
  ecrire=[("C5", 1), ("M5", 1)],
  note="7 de l'existant + 2 neufs → 9 questions ; Thalès et pourcentages (avec et sans coefficient, en contexte)."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["4", "5", "6"]).
PREPARATION = [
 dict(titre="Reconnaître et utiliser la proportionnalité", m=[('73f8782c', 1), ('5465dec6', 1), ('570a6e6b', 1), ('ae7a332e', 1), ('44a3062b', 2, [0, 1, 2, 3, 5]), ('40a9edf0', 1, [0])],
  note="2 cartes de Cours de 6e (reconnaître une situation de proportionnalité, le tableau de proportionnalité ; ajoutées le 2026-12-14, validé par David), puis 5 questions de 5e et 4e : proportionnalité par les quotients, coefficient d'un tableau, quatrième proportionnelle, la droite par l'origine parmi quatre."),
 dict(titre="Pourcentages", m=[('4f599434', 1, [1]), ('ef08a256', 1), ('d727be44', 1, [0, 1])],
  note="3 questions de 5e et 4e : t % d'une quantité, une réduction de 10, 25 ou 50 %, le coefficient qui fait passer d'un prix à l'autre."),
]

# Modèles publiés repris sans erreur prévue (variations retenues, numérotées depuis 0) : erreurs prévues ajoutées dans le lot.
COMPLETER = {
 '81dda1bd': "variations 0 à 3",
 '45247528': "variations 0 à 3",
 'eb04ebf7': "variations 0, 1",
 '77500c81': "variations 0, 1",
 '19889310': "variation 1",
 '290dcf6f': "variations 0 à 3",
 '24f7a007': "variations 0 à 3",
 'ccb51039': "variations 0, 1, 2",
 '76f5f143': "variations 0, 1, 2",
 'd727be44': "variations 0, 1 (Préparation)",
 'ae7a332e': "variation 0 (Préparation)",
 '44a3062b': "variations 0 à 3 (Préparation)",
 '570a6e6b': "variations 0, 1, trois cases (Préparation)",
 '4f599434': "variation 1 (Préparation)",
 'ef08a256': "variations 0 à 2, deux cases (Préparation)",
}

ECARTES = {
 'b213f446': "tracer une fonction affine (variation 1 = f(x) = ax, mais dite « fonction affine ») : rangé au chapitre 10 ; T1 l'écrit pour les linéaires",
 '0d0e88f5 · b9771108 · 51a8db37': "coefficient directeur d'une fonction affine : chapitre 10 ; A1 le fait pour une droite par l'origine",
 '0612be84 v3': "la droite d'une fonction constante : relève des affines (chapitre 10)",
 'ccb51039 v5–v7 · 76f5f143 v5, v6': "mêmes questions que v0, v2 avec des taux rares (1 %, 110 %, 0,58…) : les variations 0 à 2 suffisent en 3e",
 'pourcentages de 2de (2132870c, 1c443c35, 60fbf773…)': "niveau suivant (taux d'évolution, valeur initiale, évolutions successives)",
 '06df72fd · 6191801f · 9567cb1d · d01e97d6…': "reconnaître la proportionnalité (6e, 5e) : en Préparation par 570a6e6b et 40a9edf0, pas plus",
}

PLUS_LOIN = "Prolongement du BO : « méthode de simple fausse position (pour les problèmes du type y = ax) » → série « Pour aller plus loin » de la partie 1 (F1), hors bilan."


def total():
    neufs = {}
    for s in S:
        for e in s['ecrire']:
            if isinstance(e[0], str) and '.' in e[0][:4]:
                neufs[e[0].split('.')[0]] = e[1]
    n_tot = 0
    for s in S:
        n = sum(e[1] for e in s['m']) + sum(e[1] for e in s['ecrire'])
        n_tot += n
        print(f"{s['g'] or 'Bilan':22} {s['t']:13} {n}")
    for p in PREPARATION:
        n = sum(e[1] for e in p['m'])
        n_tot += n
        print(f"Préparation · {p['titre']:30} {n}")
    print('Total', n_tot)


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
         "<p>Chapitre 7 de 3e, 10 points : 3-041 (reconnaître une fonction linéaire), 3-064 (image), 3-042 et 3-065 (résoudre graphiquement f(x) = k, f(x) ⩽ k), 3-043 (fonctions linéaires et proportionnalité), 3-037 (droite de proportionnalité et Thalès), 3-036 et 3-063 (traduire une augmentation, une diminution), 3-068 et 3-069 (automatismes : augmenter, diminuer sans coefficient). "
         "Deux parties, car « fonction linéaire » (Fonctions) et les pourcentages et Thalès (Proportionnalité) n'ont pas de nœud commun : un bilan chacune. Titres : <i>3e · &lt;groupe&gt; · &lt;type&gt;</i> ; bilans : <i>3e · Fonctions linéaires · Bilan</i>, <i>3e · Proportionnalité et pourcentages · Bilan</i>.</p>",
         "<table><tr><th>Partie</th><th>Groupe</th><th>Notion</th><th>Type</th><th>Modèles publiés</th><th>À écrire</th><th>Recommandation</th></tr>"]
    for s in S:
        ecr = [e[0] + (f" ×{e[1]}" if e[1] and '.' not in e[0][:4] else '') for e in s['ecrire']]
        o.append("<tr>" + "".join(f"<td>{c}</td>" for c in [
            html.escape(s['p']), html.escape(s['g'] or '—'), html.escape(s['r']), s['t'], mods(s['m']) or '—',
            "<ul>" + "".join(li(x) for x in ecr) + "</ul>" if ecr else '—', html.escape(s['note'])]) + "</tr>")
    o.append("</table><h3>Préparation (niveaux 4, 5 et 6)</h3><ul>")
    for p in PREPARATION:
        o.append(f"<li><b>{html.escape(p['titre'])}</b> : {mods(p['m'])} — {html.escape(p['note'])}</li>")
    o.append("</ul><h3>Publiés à compléter (erreurs prévues)</h3><ul>")
    o += [f"<li><code>{k}</code> : {html.escape(v)}</li>" for k, v in COMPLETER.items()]
    o.append("</ul><h3>Écartés</h3><ul>")
    o += [f"<li><code>{html.escape(k)}</code> : {html.escape(v)}</li>" for k, v in ECARTES.items()]
    o.append(f"</ul><p>{html.escape(PLUS_LOIN)}</p><h2>Les modèles publiés retenus</h2>")
    print("\n".join(o))
