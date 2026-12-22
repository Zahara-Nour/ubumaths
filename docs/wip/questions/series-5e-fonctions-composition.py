# Découpage et composition des séries de « Relier deux grandeurs : la notion de fonction » (5e)
# m = (id8, quantité[, variations retenues]) ; « ecrire » = modèles à écrire (id provisoire, quantité, texte) ;
# « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Lancer : python3 docs/wip/questions/series-5e-fonctions-composition.py [--html <sortie>] → totaux (et intro HTML).
import html
import sys

P1, P2 = 'Tableaux de valeurs et formules', 'Graphiques'
G1, G2, G3, G4, G5 = ('En fonction de', 'Lire un tableau de valeurs', 'Produire un tableau de valeurs',
                      "Formule d'une dépendance", "Entrées et sorties d'un programme")
G6, G7, G8 = 'Lire un graphique cartésien', 'Interpréter un graphique cartésien', 'Reconnaître la proportionnalité sur un graphique'
GEN, VAR, CAR = 'Généralités sur les fonctions', 'Variables et instructions', 'caractérisation'
CARTES = {'a3422df8', '7be2717d', '8435e844'}
S = [
 # ── Partie 1 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P1, g=G1, r=GEN, t='Cours', m=[], ecrire=[
  ('C1', 1, "Carte « En fonction de » : deux grandeurs liées (le prix et le nombre de places) ; « le prix en fonction du nombre de places » : on part du nombre de places, on obtient le prix ; la grandeur « en fonction de » laquelle on exprime est celle qu’on connaît ; exemple p = 8n — 5-092"),
  ('C2', 2, "Vrai ou faux, 3 var. : « la distance parcourue dépend de la durée du trajet » (vrai) ; « dans p = 8n, n est exprimé en fonction de p » (faux) ; « l’âge d’une personne est fonction de sa taille » (faux : pas de lien qui donne l’un à partir de l’autre) — 5-092")],
  note="1 carte + 2 questions : le sens de « en fonction de » (de quoi part-on, qu’obtient-on)."),
 dict(p=P1, g=G1, r=GEN, t='Applications', m=[('fa0c8afd', 3)], ecrire=[],
  note="3 questions (les 3 variations) : lire « en fonction de » dans une formule, choisir la formule d’une situation, dire ce qu’on calcule à partir de quoi."),
 dict(p=P1, g=G2, r=GEN, t='Cours', m=[], ecrire=[
  ('C3', 1, "Carte « Lire un tableau de valeurs » : la première ligne donne les valeurs de la grandeur dont on part, la seconde celles qui leur correspondent ; « quelle valeur correspond à 3 ? » : chercher 3 sur la première ligne, lire dessous ; lire dans l’autre sens ; la grandeur augmente si les valeurs du dessous grandissent de gauche à droite — 5-094, 5-142"),
  ('C4', 2, "Vrai ou faux, 3 var. (tableau tiré) : « à 3 correspond 12 » (vrai ou faux, tiré) ; « la grandeur augmente quand x augmente » (tableau qui monte puis descend : faux) ; « la valeur qui correspond à 5 se lit dans la colonne de 5 » (vrai) — 5-094, 5-142")],
  note="1 carte + 2 questions : lire dans les deux sens, et la question « augmente-t-elle ? »."),
 dict(p=P1, g=G2, r=GEN, t='Méthodes', m=[], ecrire=[
  ('M1', 2, "« Méthode : où lire dans un tableau de valeurs ? », choix simple, 3 var. sans lecture : on connaît la valeur de départ (chercher sur la 1re ligne, lire dessous) ; on connaît la valeur obtenue (chercher sur la 2e ligne, lire au-dessus) ; savoir si la grandeur augmente (comparer chaque valeur du dessous à la précédente, de gauche à droite) — 5-094, 5-142")],
  note="2 questions sans calcul : choisir le sens de lecture, et la façon de juger une évolution."),
 dict(p=P1, g=G2, r=GEN, t='Applications', m=[('87e396e4', 3), ('c3d20985', 2)], ecrire=[],
  note="5 questions : lire dans les deux sens (87e396e4, 3 variations, erreurs prévues), puis dire si la grandeur augmente, diminue ou ni l’un ni l’autre (c3d20985)."),
 dict(p=P1, g=G3, r=GEN, t='Cours', m=[], ecrire=[
  ('C5', 1, "Carte « Produire un tableau de valeurs » : à partir d’une formule (A = c × c) ou d’un programme de calcul, on choisit des valeurs de départ, on les écrit sur la 1re ligne, on calcule pour chacune, on écrit le résultat dessous ; exemple p = 3n + 2 pour n = 0, 1, 2, 5 — 5-093, 5-097"),
  ('C6', 2, "Vrai ou faux, 3 var. : « pour p = 3n + 2 et n = 4, on écrit 14 sous 4 » (vrai, tiré) ; « on peut choisir les valeurs de la 1re ligne » (vrai) ; « pour A = c × c et c = 5, on écrit 10 » (faux : 5 × 5 = 25) — 5-093, 5-097")],
  note="1 carte + 2 questions : remplacer la lettre par chaque valeur, et le piège c × c ≠ 2c."),
 dict(p=P1, g=G3, r=GEN, t='Méthodes', m=[], ecrire=[
  ('M2', 2, "« Méthode : compléter un tableau de valeurs à partir d’une formule », 2 var. : étapes à ranger (lire la valeur de la 1re ligne, la mettre à la place de la lettre, calculer en respectant les priorités, écrire le résultat dessous) ; choix simple du calcul de la case sous 4 pour p = 3n + 2 (3 × 4 + 2, pièges 34 + 2, 3 × (4 + 2), 3 + 4 × 2) — 5-097")],
  note="2 questions sans calcul : l’ordre des gestes, puis le bon calcul (priorités du ch. 1)."),
 dict(p=P1, g=G3, r=GEN, t='Applications', m=[('ef117fcd', 2), ('5e4f9ecf', 3)], ecrire=[],
  note="5 questions : un tableau à partir d’une situation ou d’un programme de calcul (ef117fcd, erreurs prévues à ajouter), puis à partir d’une formule (5e4f9ecf : carré, distance de freinage, périmètre)."),
 dict(p=P1, g=G4, r=GEN, t='Cours', m=[('7be2717d', 1)], ecrire=[
  ('C7', 2, "Vrai ou faux, 3 var. : « p = 4 + 2n : on paie 4 € une fois, puis 2 € par film » (vrai) ; « 5 € par cahier : p = n + 5 » (faux) ; « une formule permet de calculer toutes les valeurs d’un tableau » (vrai) — 5-098")],
  note="La carte « écrire une formule avec une lettre » du ch. 11 (7be2717d), reprise, puis 2 questions : ce qui est payé une fois s’ajoute, ce qui se répète se multiplie."),
 dict(p=P1, g=G4, r=GEN, t='Méthodes', m=[], ecrire=[
  ('M3', 2, "« Méthode : quelle forme pour la formule ? », choix simple, 3 var. sans calcul : un prix par objet (p = an), un prix fixe plus un prix par objet (p = b + an), une vitesse constante (d = vt) ; pièges : a + n, n + b, an + bn — 5-098")],
  note="2 questions sans calcul : reconnaître la forme de la dépendance avant d’écrire la formule."),
 dict(p=P1, g=G4, r=GEN, t='Applications', m=[('2cc9db57', 4)], ecrire=[],
  note="4 questions (les 4 variations, erreurs prévues) : écrire la formule d’une dépendance (cahiers, médiathèque, voiture, crêpes)."),
 dict(p=P1, g=G4, r=GEN, t='Problèmes', m=[], ecrire=[
  ('P1', 2, "« Problème : une formule pour comparer deux tarifs », saisie, 3 var. (cinéma avec ou sans carte, location de vélo, abonnement de piscine) : la formule de chaque tarif (deux cases), puis le prix des deux tarifs pour une valeur tirée (deux cases). Erreurs : a + n, an + b au lieu de b + an mal lu, oubli du prix fixe, prix fixe multiplié — 5-098, 5-097")],
  note="2 questions : écrire deux formules, puis s’en servir pour comparer (formule et tableau réunis)."),
 dict(p=P1, g=G5, r=VAR, t='Algorithmes', m=[('b9e88a6e', 3)], ecrire=[
  ('AL1', 2, "« Programme : entrée, sortie et tableau de valeurs », Scratch, 2 var. (un programme de calcul, le prix d’une commande) : on tape successivement trois nombres ; compléter le tableau entrée → sortie (trois cases). Erreurs : opérations faites dans le mauvais ordre, entrée recopiée, une seule instruction appliquée — 5-101")],
  note="5 questions : entrée et sortie d’un programme (b9e88a6e, 3 variations ; erreurs prévues à ajouter à la v2), puis le lien avec le chapitre : la sortie est fonction de l’entrée (AL1). Hors bilan."),
 dict(p=P1, g=None, r=GEN, t='Bilan', m=[('fa0c8afd', 1), ('87e396e4', 1), ('c3d20985', 1), ('ef117fcd', 1), ('5e4f9ecf', 1), ('2cc9db57', 1)], ecrire=[
  ('C2', 1, ''), ('C4', 1, ''), ('M1', 1, ''), ('C6', 1, ''), ('M2', 1, ''), ('C7', 1, ''), ('M3', 1, ''), ('P1', 1, '')],
  note="14 questions, une par geste, sans programme (b9e88a6e et AL1 restent hors bilan). Notion : « Généralités sur les fonctions »."),
 # ── Partie 2 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P2, g=G6, r=GEN, t='Cours', m=[], ecrire=[
  ('C8', 1, "Carte « Graphique cartésien » : la grandeur dont on part sur l’axe horizontal (abscisse), celle qui en dépend sur l’axe vertical (ordonnée) ; chaque colonne d’un tableau donne un point (x ; y) ; « l’ordonnée du point d’abscisse 2 » : partir de 2 sur l’axe horizontal, monter jusqu’à la courbe, lire sur l’axe vertical — 5-095, 5-096"),
  ('C9', 2, "Vrai ou faux, 3 var. : « le point (3 ; 7) est à 3 sur l’axe horizontal » (vrai) ; « l’ordonnée se lit sur l’axe horizontal » (faux) ; « la colonne 4 | 10 d’un tableau donne le point (10 ; 4) » (faux) — 5-095, 5-096")],
  note="1 carte + 2 questions : quel axe pour quelle grandeur, et l’ordre (abscisse ; ordonnée)."),
 dict(p=P2, g=G6, r=GEN, t='Méthodes', m=[], ecrire=[
  ('M4', 2, "« Méthode : lire un graphique cartésien », choix simple, 3 var. sans lecture : trouver l’ordonnée du point d’abscisse a (partir de a sur l’axe horizontal, monter, lire à gauche) ; trouver les abscisses des points d’ordonnée b (partir de b sur l’axe vertical, aller à l’horizontale jusqu’à la courbe, descendre) ; placer le point d’une colonne (abscisse d’abord) — 5-095, 5-096")],
  note="2 questions sans calcul : le chemin de lecture, dans les deux sens."),
 dict(p=P2, g=G6, r=GEN, t='Applications', m=[('2b3be6d7', 2), ('6f3c6c5f', 3)], ecrire=[],
  note="5 questions : placer les points d’un tableau (2b3be6d7), lire une ordonnée, une abscisse, une amplitude (6f3c6c5f, erreurs prévues)."),
 dict(p=P2, g=G7, r=GEN, t='Cours', m=[], ecrire=[
  ('C10', 1, "Carte « Interpréter un graphique » : quand la courbe monte de gauche à droite, la grandeur augmente ; quand elle descend, elle diminue ; « pour quelles valeurs la grandeur dépasse-t-elle 10 ? » : tracer la droite horizontale d’ordonnée 10, regarder la partie de la courbe au-dessus, lire ses abscisses — 5-143"),
  ('C11', 2, "Vrai ou faux, 3 var. (courbe tirée) : « la grandeur augmente entre 0 et 3 » (tiré) ; « pour savoir quand elle dépasse 10, on lit les points au-dessus de la droite d’ordonnée 10 » (vrai) ; « le point le plus haut donne la plus grande abscisse » (faux) — 5-143")],
  note="1 carte + 2 questions : monter, descendre, dépasser un seuil."),
 dict(p=P2, g=G7, r=GEN, t='Méthodes', m=[], ecrire=[
  ('M5', 2, "« Méthode : répondre à une question sur un graphique », choix simple, 3 var. sans lecture : « quand dépasse-t-elle k ? » (droite horizontale d’ordonnée k, partie au-dessus, abscisses) ; « quand est-elle la plus grande ? » (point le plus haut, son abscisse) ; « augmente-t-elle entre a et b ? » (la courbe monte-t-elle de a à b) — 5-143")],
  note="2 questions sans calcul : quelle partie du graphique regarder pour chaque question."),
 dict(p=P2, g=G7, r=GEN, t='Applications', m=[('832df844', 2)], ecrire=[],
  note="2 questions (les 2 variations ; erreurs prévues à ajouter) : à partir de quand la température dépasse un seuil, pendant quelle période la fusée dépasse une hauteur."),
 dict(p=P2, g=G7, r=GEN, t='Problèmes', m=[], ecrire=[
  ('P2', 2, "« Problème : lire et interpréter une courbe en situation », saisie, 3 var. (remplissage d’un réservoir, trajet à vélo, croissance d’une plante) : une lecture (valeur à une abscisse donnée), puis une interprétation (durée pendant laquelle la grandeur dépasse k, ou moment où elle est la plus grande). Erreurs : abscisse et ordonnée échangées, lecture décalée d’une graduation, borne de la période oubliée — 5-096, 5-143")],
  note="2 questions : lire puis interpréter la même courbe, en situation."),
 dict(p=P2, g=G8, r=CAR, t='Cours', m=[('a3422df8', 1), ('18f9ad8a', 2)], ecrire=[],
  note="Reprise du ch. 8 : la carte « proportionnalité et graphique » et 2 vrai/faux (points alignés avec l’origine). Rien à écrire."),
 dict(p=P2, g=G8, r=CAR, t='Applications', m=[('40a9edf0', 2), ('6191801f', 1), ('9567cb1d', 1)], ecrire=[],
  note="4 questions : laquelle des quatre lignes représente une proportionnalité (40a9edf0, le modèle du point 5-099, inutilisé jusqu’ici), puis un nuage de points et des points en situation (repris du ch. 8)."),
 dict(p=P2, g=None, r=GEN, t='Bilan', m=[('2b3be6d7', 1), ('6f3c6c5f', 1), ('832df844', 1), ('18f9ad8a', 1), ('40a9edf0', 1), ('6191801f', 1)], ecrire=[
  ('C9', 1, ''), ('M4', 1, ''), ('C11', 1, ''), ('M5', 1, ''), ('P2', 1, '')],
  note="11 questions. Notion : voir la question 2 (« Généralités sur les fonctions » et « caractérisation » n’ont pas de nœud commun dans l’arbre)."),
]

PREPARATION = [
 dict(titre='5e · Préparation · Lire un tableau, une courbe et appliquer une formule avant la 5e',
      m=[('8435e844', 1), ('c382e240', 1), ('4e196673', 1), ('d88cabf0', 1), ('a434bd68', 1), ('98f54315', 1), ('6aef6255', 1)],
      note="7 items de CM et de 6e : la carte « lire un tableau, un diagramme, une courbe », lire un tableau, lire une courbe et dire ce qu’elle montre, placer les points d’un relevé, exécuter un programme de calcul, appliquer la formule de l’aire du rectangle. Tous publiés."),
]

ECARTES = {
 'Modèles de 4e (cartes 2a739ed3, b7d93332 ; vrai/faux c1f7b7ab, 3c733c7f ; méthodes 2c7c2bc1, 7be3e611)': "d’un niveau postérieur (formule, tableau et graphique en 4e) ; on écrit des modèles de 5e",
 'Modèles de 3e et de 2de (image, antécédent, courbe représentative)': "notation f(x) et vocabulaire image/antécédent : hors programme de 5e",
 '498651cb, 3838457d, 5ae1954a, b93aef10 (5e, ch. 8)': "lire ou représenter une proportionnalité : déjà au ch. 8 ; ici on ne garde que la caractérisation (5-099)",
 '6bf5ca7e, 57bf8629, 4cf28652 (5e)': "programmes de calcul en blocs (5-103, 5-105) : rangés au ch. 11 et 6 ; b9e88a6e et AL1 suffisent pour 5-101",
 'Écrire une formule (ch. 11 : 9815bed5, 61ffb696, 17dee233)': "déjà dans la série « Écrire une formule » du ch. 11 ; ici 2cc9db57 (5-098), inutilisé jusqu’ici",
}

# Modèles publiés repris sans erreur prévue (à compléter dans le lot) : variations à saisie retenues.
SANS_ERREUR = {'ef117fcd': 'v0, v1 (4 cases chacune)', '832df844': 'v0 (1 case), v1 (2 cases)', 'b9e88a6e': 'v2 (2 cases)'}


def total(series):
    q = cartes = 0
    for s in series:
        for it in s['m']:
            if it[0] in CARTES:
                cartes += it[1]
            else:
                q += it[1]
        for (_, n, txt) in s['ecrire']:
            if s['t'] == 'Cours' and txt.startswith('Carte'):
                cartes += n
            else:
                q += n
    return q, cartes


def a_ecrire():
    vus = {}
    for s in S:
        for (i, n, txt) in s['ecrire']:
            if txt:
                vus[i] = (s, txt)
    return vus


if __name__ == '__main__':
    q, c = total(S)
    prep = sum(it[1] for p in PREPARATION for it in p['m'])
    print(f'{len(S)} séries typées + {len(PREPARATION)} de Préparation ; {q} questions + {c} cartes dans le bloc ;'
          f' {len(a_ecrire())} modèles à écrire ; Préparation : {prep} items')
    for s in S:
        qs, cs = total([s])
        print(f"  {s['p'][:12]:12} · {(s['g'] or '—')[:40]:40} · {s['t']:14} {qs:3} q {cs} c")
    if '--html' in sys.argv:
        sortie = sys.argv[sys.argv.index('--html') + 1]
        e = html.escape
        h = [f'<p><b>{len(S)} séries typées + {len(PREPARATION)} de Préparation</b> ; {q} questions + {c} cartes dans le bloc ; '
             f'<b>{len(a_ecrire())} modèles à écrire</b> (<code>grades: [\'5\']</code>) ; Préparation : {prep} items. '
             f'<b>{len(SANS_ERREUR)} modèles publiés à compléter</b> (erreurs prévues) : '
             + ', '.join(f'{k} ({v})' for k, v in SANS_ERREUR.items()) + '. Les fiches des modèles existants sont plus bas.</p>']
        partie = None
        for s in S:
            if s['p'] != partie:
                partie = s['p']
                h.append(f'<h2>{e(partie)}</h2>')
            qs, cs = total([s])
            titre = f"{s['g'] or partie} · {s['t']}"
            h.append(f'<h3>{e(titre)} <small>({qs} questions{f" + {cs} carte" if cs else ""} · notion : {e(s["r"])})</small></h3><ul>')
            for it in s['m']:
                v = f" (variations {', '.join(str(x) for x in it[2])})" if len(it) > 2 else ''
                h.append(f'<li><code>{it[0]}</code> ×{it[1]}{v} — fiche plus bas</li>')
            for (i, n, txt) in s['ecrire']:
                h.append(f'<li><b>À écrire {i}</b> ×{n}' + (f' : {e(txt)}' if txt else ' (voir plus haut)') + '</li>')
            h.append(f'</ul><p><i>Recommandation :</i> {e(s["note"])}</p>')
        h.append('<h2>Préparation</h2>')
        for p in PREPARATION:
            h.append(f'<h3>{e(p["titre"])}</h3><ul>')
            for it in p['m']:
                v = f" (variations {', '.join(str(x) for x in it[2])})" if len(it) > 2 else ''
                h.append(f'<li><code>{it[0]}</code> ×{it[1]}{v}</li>')
            h.append(f'</ul><p><i>Recommandation :</i> {e(p["note"])}</p>')
        h.append('<h2>Écartés</h2><ul>' + ''.join(f'<li><code>{e(k)}</code> : {e(v)}</li>' for k, v in ECARTES.items()) + '</ul>')
        open(sortie, 'w').write('\n'.join(h))
