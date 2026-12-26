# Découpage et composition des séries de « Tester une division sans la poser : multiples et diviseurs » (5e)
# m = (id8, quantité[, variations retenues]) ; « ecrire » = modèles à écrire (id provisoire, quantité, texte) ;
# « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Lancer : python3 docs/wip/questions/series-5e-multiples-composition.py [--html <sortie>] → totaux (et intro HTML).
import html
import sys

P1, P2 = 'Multiples et diviseurs', 'Critères de divisibilité'
G1, G2, G3, G4, G5 = ('Multiple, diviseur, divisible', 'Lister des diviseurs et des multiples',
                      'Problèmes de multiples et de diviseurs', 'Multiples et diviseurs avec un programme',
                      'Critères de divisibilité par 3 et par 9')
MD, CR = 'multiples et diviseurs', 'critères de divisibilité'
S = [
 # ── Partie 1 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P1, g=G1, r=MD, t='Cours', m=[('7048083d', 1, [2])], ecrire=[
  ('C1', 1, "Carte « Multiple, diviseur, divisible » : si $a = b \\times k$ (entiers), alors a est un multiple de b, b est un diviseur de a, b divise a, a est divisible par b ; c'est aussi « le reste de la division euclidienne de a par b est 0 » ; exemple $42 = 6 \\times 7$ ; 0 est multiple de tout nombre, 1 divise tout nombre — 5-009"),
  ('C2', 3, "Vrai ou faux, 5 var. : « dire que 7 divise 35, c'est dire que 35 est divisible par 7 » (vrai) ; « 6 est un multiple de 18 » (faux, ordre inversé, nombres tirés) ; « 0 est un multiple de 5 » (vrai) ; « tout entier a pour diviseurs 1 et lui-même » (vrai) ; « le reste de la division de N par d est 3, donc d divise N » (faux, nombres tirés) — 5-009")],
  note="1 carte + 4 questions : les quatre façons de dire la même chose, le piège de l'ordre (« multiple de » / « diviseur de »), et le lien avec le reste nul (7048083d v2, 6e, qui le dit déjà)."),
 dict(p=P1, g=G1, r=MD, t='Méthodes', m=[], ecrire=[
  ('M1', 2, "« Pour savoir si 7 divise 161, que fait-on ? » choix simple, 3 var. (nombre dans les tables ; nombre à trois chiffres ; diviseur à deux chiffres) : chercher k tel que 7 × k = 161, ou faire la division euclidienne et regarder si le reste est 0 (pièges : regarder si 161 se termine par 7 ; diviser 7 par 161 ; regarder si 161 est pair), nombres tirés — 5-009"),
  ('M2', 2, "« Comment prouver que 60 n'est pas un multiple de 7 ? » choix simple, 2 var. : l'encadrer entre deux multiples qui se suivent ($7 \\times 8 = 56 < 60 < 63 = 7 \\times 9$), ou un reste qui n'est pas 0 (pièges : « 60 n'est pas dans la table de 7 jusqu'à 7 × 10 » pour un nombre plus grand que 70 ; « 60 est pair » ; « 60 ne se termine pas par 7 ») — 5-009")],
  note="4 questions sans calcul : prouver qu'un nombre est, ou n'est pas, un multiple. Le geste qui manque à tout l'existant (oui/non sans justification)."),
 dict(p=P1, g=G1, r=MD, t='Applications', m=[('faf57d3b', 3), ('9c69a637', 1, [2])], ecrire=[
  ('A1', 2, "« Écrire un multiple comme un produit », saisie, 2 var. : $N = d \\times ?$ avec N ≤ 100 (tables) ; N à trois chiffres et d entre 11 et 25 (156 = 12 × ?). Erreurs prévues : k − 1, k + 1 (multiple voisin), N − d — 5-009 ; aussi l'automatisme du BO « 21 = 3 × 7 »"),
  ('A2', 2, "« Le multiple juste avant, le multiple juste après », saisie, 2 var. : le plus grand multiple de d inférieur à N ; le plus petit multiple de d supérieur à N (N non multiple, ≤ 200). Erreurs prévues : N lui-même ; le multiple de l'autre côté ; d × (k + 1) au lieu de d × k (quotient arrondi) — 5-009")],
  note="8 questions : multiple ou non, diviseur parmi quatre, « d divise-t-il n » (faf57d3b, les trois variations), cocher les multiples (9c69a637 v2, CM2), puis écrire n = d × k et encadrer entre deux multiples (A1, A2, qui manquent : la justification de la Méthode M2)."),
 dict(p=P1, g=G2, r=MD, t='Méthodes', m=[], ecrire=[
  ('M3', 1, "« Les étapes pour écrire tous les diviseurs de 36 » : 4 étapes à ranger (tester 1, 2, 3… dans l'ordre ; à chaque diviseur d, écrire la paire d × k = 36 ; s'arrêter quand d dépasse k ; écrire la liste dans l'ordre), 2 var. (36, 48) — 5-009"),
  ('M4', 1, "« Pour trouver un multiple commun à 6 et 8, que fait-on ? » choix simple, 2 var. : écrire les multiples du plus grand jusqu'à en trouver un qui est multiple de l'autre (pièges : additionner 6 et 8 ; chercher les diviseurs communs ; prendre le plus grand des deux), nombres tirés — 5-009")],
  note="2 questions : chercher méthodiquement (par paires, sans en oublier) et chercher un multiple commun."),
 dict(p=P1, g=G2, r=MD, t='Applications', m=[('d2be01f6', 1, [0]), ('2c8eb424', 1), ('84749b7b', 2, [0, 2])], ecrire=[
  ('A3', 3, "« Combien de diviseurs ? », saisie, 3 var. : n ≤ 100 à 6, 8 ou 9 diviseurs (un carré parmi eux : 36, 100). Erreurs prévues : D − 2 (1 et n oubliés), D − 1 (n oublié), D + 1 (la racine d'un carré comptée deux fois) — 5-009")],
  note="7 questions : cocher les diviseurs (d2be01f6 v0, CM2), les diviseurs communs (2c8eb424, CM2), le plus petit multiple commun et cocher les multiples communs (84749b7b v0 et v2, CM2 ; v1 écartée, sans erreur prévue), puis tous les diviseurs d'un nombre jusqu'à 100 (A3, qui manque : le CM2 s'arrête à 30)."),
 dict(p=P1, g=G3, r=MD, t='Problèmes', m=[], ecrire=[
  ('P1', 2, "« Problème : partager sans reste », saisie, 2 var. : N élèves en équipes égales, d par équipe → combien d'équipes, ou « peut-on ? » puis combien ; N chaises en rangées égales de plus de 2 chaises : combien de façons ? Erreurs prévues : N × d ; le reste pris pour la réponse ; 1 et N comptés — 5-009"),
  ('P2', 2, "« Problème : quand se retrouvent-ils ? », saisie, 2 var. : deux bus partent ensemble toutes les a et b minutes, dans combien de minutes repartent-ils ensemble (plus petit multiple commun, a, b ≤ 15) ; le plus grand nombre de lots identiques avec x billes et y calots (plus grand diviseur commun, ≤ 30). Erreurs prévues : a × b (quand ce n'est pas le plus petit) ; a + b ; le plus petit des deux nombres — 5-009")],
  note="4 questions en contexte : partager sans reste, multiples communs, diviseurs communs. Rien n'existe en 5e (les problèmes de 3e, f4a88e1a et 49a3d8ad, sont du niveau suivant)."),
 dict(p=P1, g=G4, r=MD, t='Algorithmes', m=[('d01396e6', 5)], ecrire=[],
  note="5 questions, les cinq variations de d01396e6 (5e, Scratch, modulo) : la condition « a modulo b = 0 », pour quels nombres le lutin dit « multiple », combien de diviseurs il dit, lesquels, ce que fait le programme. Point 5-011 (« mobiliser un algorithme dans le calcul numérique »), relié au ch. 1, mais le modèle est sur les multiples ; aucune série du ch. 1 ne le prend."),
 dict(p=P1, g=None, r=MD, t='Bilan', m=[('faf57d3b', 2)], ecrire=[
  ('C2', 1, ''), ('M1', 1, ''), ('M2', 1, ''), ('A1', 1, ''), ('A2', 1, ''), ('M4', 1, ''), ('A3', 1, ''), ('P1', 1, ''), ('P2', 1, '')],
  note="11 questions, une par geste ; aucun programme (d01396e6 reste en Algorithmes) ; 84749b7b écarté (A3 et P2 couvrent). Notion : « multiples et diviseurs » (tous les groupes de la partie)."),
 # ── Partie 2 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P2, g=G5, r=CR, t='Cours', m=[], ecrire=[
  ('C3', 1, "Carte « Critères de divisibilité » : par 2 (chiffre des unités 0, 2, 4, 6, 8), par 5 (0 ou 5), par 10 (0) ; par 3 : la somme des chiffres est divisible par 3 ; par 9 : la somme des chiffres est divisible par 9 ; exemple 4 518 : 4 + 5 + 1 + 8 = 18, divisible par 3 et par 9 — 5-010, 5-119"),
  ('C4', 3, "Vrai ou faux, 4 var. : « un nombre divisible par 9 est divisible par 3 » (vrai) ; « un nombre divisible par 3 est divisible par 9 » (faux, contre-exemple tiré) ; « N se termine par 3, donc N est divisible par 3 » (faux, N tiré) ; « la somme des chiffres de N est 27, donc N est divisible par 9 » (vrai) — 5-010, 5-119")],
  note="1 carte + 3 questions : les deux critères, leur lien (par 9 ⇒ par 3, pas l'inverse) et le piège du dernier chiffre (vrai pour 2, 5, 10, faux pour 3 et 9)."),
 dict(p=P2, g=G5, r=CR, t='Méthodes', m=[], ecrire=[
  ('M5', 2, "« Pour savoir si 4 518 est divisible par 3, que regarde-t-on ? » choix simple, 3 var. (par 3 ; par 9 ; par 5) : la somme des chiffres (ou le chiffre des unités pour 5) (pièges : le dernier chiffre ; le premier chiffre ; le nombre de chiffres), nombres tirés — 5-010, 5-119"),
  ('M6', 1, "« Les étapes pour savoir si 78 921 est divisible par 9 » : 3 étapes à ranger (additionner les chiffres ; regarder si la somme est divisible par 9, en recommençant si elle est grande ; conclure pour le nombre), 2 var. (par 3, par 9) — 5-010, 5-119")],
  note="3 questions : quel critère pour quel diviseur, et l'ordre des gestes."),
 dict(p=P2, g=G5, r=CR, t='Applications', m=[('e81493f7', 2), ('9c03423a', 2)], ecrire=[
  ('A4', 2, "« Le chiffre manquant », saisie, 2 var. : « quel chiffre mettre à la place de ? pour que 4?8 soit divisible par 9 » (un seul possible, tirage sans 0/9 ambigu) ; « le plus petit chiffre pour que 5?7 soit divisible par 3 ». Erreurs prévues : un chiffre qui rend la somme divisible par 3 mais pas par 9 ; le chiffre qui rend le nombre pair ; la somme des chiffres elle-même — 5-010, 5-119"),
  ('A5', 2, "« Par quels nombres est-il divisible ? », choix multiple parmi 2, 3, 5, 9, 10, 2 var. (nombre à trois ou quatre chiffres tiré, divisible par 3 sans l'être par 9, ou par 9 et 2) — 5-010, 5-119")],
  note="8 questions : par 3 (e81493f7), par 9 (9c03423a), puis deux gestes qui manquent : retrouver un chiffre (A4) et tous les critères d'un coup, avec 2, 5 et 10 (A5, l'automatisme du BO)."),
 dict(p=P2, g=None, r=CR, t='Bilan', m=[('e81493f7', 1), ('9c03423a', 1)], ecrire=[
  ('C4', 1, ''), ('M5', 1, ''), ('M6', 1, ''), ('A4', 1, ''), ('A5', 1, '')],
  note="7 questions. Notion : « critères de divisibilité » (un seul groupe). Pas de Problèmes dans cette partie : un contexte n'ajoute rien au critère (« partager 4 518 cartes en 9 » se ramène à A5) ; à ajouter si tu en veux."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["6", "CM2", "CM1"]).
PREPARATION = [
 dict(titre='Multiples, diviseurs et division euclidienne en CM et en 6e',
  m=[('5dbcc8dd', 1, [0]), ('6dbea912', 1, [0]), ('16056d25', 1), ('d6e49340', 1), ('58cf29a1', 1), ('c04b78f8', 2, [0, 1])],
  note="7 questions : multiple ou diviseur (CM1), critères par 2, 5 et 10 (CM1, automatisme du BO de 5e), égalité de la division euclidienne (6e, automatisme « 17 = 3 × 5 + 2 »)."),
]

ECARTES = {
 'f7d51551, 49a3d8ad, f4a88e1a': "modèles de 3e (niveau suivant) : chiffre manquant, partage en lots, engrenages ; A4, P1, P2 les remplacent au niveau de la 5e",
 '5e7c28a2, d3657544, 6ca8d5f8, fa65910d, 943033bf, 5e6ce5a3 (2de)': "modèles de 2de (définitions avec k entier relatif, Méthodes de démonstration)",
 '9adccef3 (CM2)': "tous les diviseurs jusqu'à 30, cases sans erreur prévue ; A3 va jusqu'à 100",
 '71621ba5, d2be01f6 v1, 84749b7b v1 (CM2)': "saisies sans erreur prévue, couvertes par A1, A3, P1",
 '0842eebd, 3c9284c5, 3f4bacc6 (6e)': "division euclidienne : déjà dans les séries de 6e ; la Préparation reprend son égalité (c04b78f8)",
 '73bceb97 (2de), crible': "nombres premiers : prolongement historique et culturel du BO, pas un approfondissement (question 3)",
}

SANS_ERREUR = {}


def total(series):
    q = cartes = 0
    for s in series:
        for it in s['m']:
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
          f' {len(a_ecrire())} modèles à écrire ; Préparation : {prep} questions')
    for s in S:
        qs, cs = total([s])
        print(f"  {s['p'][:12]:12} · {(s['g'] or '—')[:40]:40} · {s['t']:12} {qs:3} q {cs} c")
    if '--html' in sys.argv:
        sortie = sys.argv[sys.argv.index('--html') + 1]
        e = html.escape
        h = [f'<p><b>{len(S)} séries typées + {len(PREPARATION)} de Préparation</b> ; {q} questions + {c} cartes dans le bloc ; '
             f'<b>{len(a_ecrire())} modèles à écrire</b> (<code>grades: [\'5\']</code>) ; Préparation : {prep} questions. '
             'Les fiches des modèles existants sont plus bas.</p>']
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
