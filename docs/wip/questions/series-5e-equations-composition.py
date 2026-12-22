# Découpage et composition des séries de « Trouver le nombre inconnu : les équations » (5e)
# m = (id8, quantité[, variations retenues]) ; « ecrire » = modèles à écrire (id provisoire, quantité, texte) ;
# « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Lancer : python3 docs/wip/questions/series-5e-equations-composition.py [--html <sortie>] → totaux (et intro HTML).
import html
import sys

P1, P2 = 'Résoudre une équation', 'Mettre en équation'
G1, G2, G3, G4 = 'Inconnue et solution', 'Résoudre x + b = c', 'Résoudre ax = c', 'Traduire un problème par une équation'
# « mettre en équation » est archivé en prod (2026-10-10) : la partie 2 prend la notion (rangement, 2026-12-22)
EQ, AXBC, AXB, MEQ = 'Équations : premier degré', 'ax + b = c', 'ax = b', 'Équations : premier degré'
CARTES = set()
S = [
 # ── Partie 1 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P1, g=G1, r=EQ, t='Cours', m=[], ecrire=[
  ('C1', 1, "Carte « Équation, inconnue, solution » : une équation est une égalité où une lettre (x) désigne un nombre qu’on ne connaît pas encore, l’inconnue ; à gauche et à droite du signe =, les deux membres ; une solution est un nombre qui, mis à la place de x, rend l’égalité vraie (7 est solution de x + 5 = 12, car 7 + 5 = 12) ; pour tester un nombre, on le met à la place de x et on calcule — 5-043"),
  ('C2', 3, "Vrai ou faux, 4 var. : « dans x + 5 = 12, la lettre x désigne un nombre qu’on cherche » (vrai) ; « 4 est solution de 3x = 12 » (vrai, tiré) ; « 17 est solution de x + 5 = 12 » (faux, tiré : c + b au lieu de c − b) ; « dans 4x = 20, x vaut 4 » (faux : on confond le nombre devant x et la solution) — 5-043")],
  note="1 carte + 3 questions : donner à la lettre le statut d’inconnue (5-043, point sans modèle jusqu’ici)."),
 dict(p=P1, g=G1, r=EQ, t='Méthodes', m=[('462cc934', 1, [0])], ecrire=[],
  note="1 question de 5e (ch. 11, « Tester une égalité ») : pour savoir si un nombre est solution, on calcule chaque membre et on compare. C’est le même geste ; on ne le réécrit pas."),
 dict(p=P1, g=G1, r=EQ, t='Applications', m=[], ecrire=[
  ('A1', 3, "« Trouver la solution d’une équation parmi quatre nombres », choix simple, 3 var. : x + b = c (pièges : c + b, c, b) ; x − b = c (pièges : c − b, c, b − c) ; ax = c (pièges : c − a, c × a, a) — 5-043. Titre distinct du modèle de 4e « Choisir la solution d’une équation parmi quatre nombres »")],
  note="3 questions : tester des nombres pour trouver celui qui rend l’égalité vraie, avant toute méthode."),
 dict(p=P1, g=G2, r=AXBC, t='Cours', m=[], ecrire=[
  ('C3', 1, "Carte « Résoudre x + b = c » : on cherche le nombre auquel on ajoute b pour obtenir c ; l’opération inverse de « ajouter b » est « soustraire b » : x + 7 = 12, donc x = 12 − 7 = 5 ; de même x − 4 = 9, donc x = 9 + 4 = 13 ; on vérifie en remplaçant x (5 + 7 = 12) — 5-045"),
  ('C4', 2, "Vrai ou faux, 3 var. : « x + 8 = 15, donc x = 15 + 8 » (faux) ; « x − 6 = 10, donc x = 10 + 6 » (vrai) ; « 9 + x = 4 n’a pas de solution » (faux : x = −5, relatifs du ch. 4) — 5-045")],
  note="1 carte + 2 questions : l’opération inverse, et le piège du signe."),
 dict(p=P1, g=G2, r=AXBC, t='Méthodes', m=[], ecrire=[
  ('M1', 2, "« Méthode : quelle opération pour trouver x ? (x + b = c) », choix simple, 3 var. sans calcul : x + b = c → c − b (pièges : c + b, b − c, c ÷ b) ; x − b = c → c + b (pièges : c − b, b − c) ; b + x = c → c − b (piège : x est à droite, on ajoute) — 5-045")],
  note="2 questions sans calcul : choisir l’opération inverse."),
 dict(p=P1, g=G2, r=AXBC, t='Applications', m=[('b5fb27b0', 3), ('2c695c23', 1), ('60274461', 1), ('91d67722', 1), ('8ad66c77', 1)], ecrire=[],
  note="7 questions : x + a = b et a + x = b avec des relatifs (b5fb27b0, 4 variations, erreurs prévues), x − a = b (2c695c23, puis 60274461 où b est négatif), puis avec des fractions de même dénominateur (91d67722, 8ad66c77 : fractions du ch. 7)."),
 dict(p=P1, g=G3, r=AXB, t='Cours', m=[], ecrire=[
  ('C5', 1, "Carte « Résoudre ax = c » : 3x veut dire 3 × x ; on cherche le nombre qu’on multiplie par 3 pour obtenir 12 ; l’opération inverse de « multiplier par 3 » est « diviser par 3 » : 3x = 12, donc x = 12 ÷ 3 = 4 ; x ÷ 5 = 2, donc x = 2 × 5 = 10 ; quand la division ne tombe pas juste, la solution est un quotient : 3x = 7, donc x = 7/3 — 5-126"),
  ('C6', 2, "Vrai ou faux, 3 var. : « 4x = 20, donc x = 20 − 4 » (faux) ; « 3x = 7 a pour solution 7/3 » (vrai) ; « x ÷ 2 = 6, donc x = 3 » (faux : x = 12) — 5-126")],
  note="1 carte + 2 questions : l’opération inverse de la multiplication, et la solution en fraction (le « nombre quotient », automatisme du BO)."),
 dict(p=P1, g=G3, r=AXB, t='Méthodes', m=[('1863c349', 1)], ecrire=[
  ('M2', 2, "« Méthode : quelle opération pour trouver x ? (ax = c) », choix simple, 3 var. sans calcul : ax = c → c ÷ a (pièges : c − a, c × a, a ÷ c) ; x ÷ a = c → c × a (pièges : c ÷ a, c − a) ; x × a = c → c ÷ a (piège : a ÷ c) — 5-126")],
  note="3 questions sans calcul : M2, puis le facteur manquant quand c est plus petit que a (1863c349, de 6e : le quotient existe quand même)."),
 dict(p=P1, g=G3, r=AXB, t='Applications', m=[('aca32223', 2), ('1a6ff542', 1), ('59ac62a2', 1)], ecrire=[
  ('A2', 2, "« Résoudre ax = c quand la division ne tombe pas juste », saisie, 2 var. : ax = c et x × a = c, c non multiple de a ; réponse en fraction (une case). Erreurs : a/c (quotient renversé), c − a, la valeur approchée au dixième — 5-126")],
  note="6 questions : ax = c entier (aca32223, erreurs prévues), x ÷ a = b (1a6ff542), un facteur décimal (59ac62a2 : ? × 0,1), et la solution en fraction (A2)."),
 dict(p=P1, g=None, r=EQ, t='Bilan', m=[('462cc934', 1, [0]), ('b5fb27b0', 1), ('2c695c23', 1), ('91d67722', 1), ('aca32223', 1), ('1a6ff542', 1), ('1863c349', 1)], ecrire=[
  ('C2', 1, ''), ('A1', 1, ''), ('C4', 1, ''), ('M1', 1, ''), ('C6', 1, ''), ('M2', 1, ''), ('A2', 1, '')],
  note="14 questions, une par geste. Notion : « Équations : premier degré », nœud commun des trois groupes."),
 # ── Partie 2 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P2, g=G4, r=MEQ, t='Cours', m=[], ecrire=[
  ('C7', 1, "Carte « Mettre un problème en équation » : on choisit l’inconnue et on dit ce qu’elle représente (x : le prix d’un cahier) ; on écrit l’égalité que dit l’énoncé (une addition à trou donne x + b = c, une multiplication à trou donne ax = c) ; on la résout par l’opération inverse ; on vérifie dans l’énoncé ; on répond par une phrase — 5-044, 5-125"),
  ('C8', 2, "Vrai ou faux, 3 var. : « 5 cahiers identiques coûtent 12 € : l’équation est x + 5 = 12 » (faux) ; « on doit dire ce que représente x » (vrai) ; « l’équation d’un problème est le calcul qui donne la réponse (x = 12 − 5) » (faux : elle dit ce qui se passe) — 5-125")],
  note="1 carte + 2 questions : la démarche, et les deux pièges (addition ou multiplication, équation ou calcul)."),
 dict(p=P2, g=G4, r=MEQ, t='Méthodes', m=[('1cd9dc60', 1), ('d4668b2d', 1)], ecrire=[
  ('M3', 1, "« Méthode : résoudre un problème par une équation, les étapes », étapes à ranger, 2 var. (un âge, un prix) : choisir l’inconnue, écrire l’équation, la résoudre, vérifier dans l’énoncé, répondre par une phrase — 5-044")],
  note="3 questions sans calcul : choisir l’équation d’une addition à trou (1cd9dc60) et d’une multiplication à trou (d4668b2d), puis ranger les étapes (M3)."),
 dict(p=P2, g=G4, r=MEQ, t='Problèmes', m=[], ecrire=[
  ('P1', 2, "« Problème : une addition à trou mise en équation », saisie, 3 var. (billes gagnées, âge dans b ans, planche sciée) : l’équation est donnée en choix, puis la solution en saisie. Erreurs : c + b, c, b — 5-044"),
  ('P2', 2, "« Problème : une multiplication à trou mise en équation », saisie, 3 var. (cahiers identiques, aire d’un rectangle, paquet de sachets) : l’équation en choix, puis la solution. Erreurs : c × a, c − a, a ÷ c — 5-125")],
  note="4 questions : modéliser puis résoudre, les deux types du BO."),
 dict(p=P2, g=None, r=MEQ, t='Bilan', m=[('1cd9dc60', 1), ('d4668b2d', 1)], ecrire=[
  ('C8', 1, ''), ('M3', 1, ''), ('P1', 1, ''), ('P2', 1, '')],
  note="6 questions. Notion : « Équations : premier degré » (le sous-nœud « mettre en équation » est archivé)."),
]

PREPARATION = [
 dict(titre='5e · Préparation · Égalités à trou et choix du calcul avant la 5e',
      m=[('6661b9ae', 1), ('818d5e6b', 2, [0, 2]), ('9e0a8c36', 2, [0, 3])],
      note="5 items de CM2 et de 6e : une addition à trou, une égalité « un calcul de chaque côté » (deux membres), et choisir le calcul qui résout un problème (addition ou soustraction, partage). Tous publiés, erreurs prévues sur les cases à saisie."),
]

ECARTES = {
 '07de8610 (5e)': "doublon de b5fb27b0 v0, v1, sans erreur prévue",
 '24331791, 84755a7b, b1550840, 372d4f79 (5e)': "additions à trou de relatifs (avec droite graduée) : geste du ch. 4, pas une équation",
 '3af94d7d (5e, −x = a), a73f55ba (5e, b − x = c en fractions), c0c8920a (5e, a ÷ x = b)': "hors des deux types du BO (x + b = c, ax = c), et sans point",
 '6632e5c2, 9cc8cd82, c5607804, 99c4ab73, f9a3333d, def797c6 (5e)': "multiplications et divisions à trou par 0,5, 0,01… : on en garde une (59ac62a2) ; le reste est du calcul décimal",
 'Modèles de 4e (cartes, vrai/faux, méthodes d’équations en une étape)': "d’un niveau postérieur ; ils parlent de −ax = c (produit de relatifs, 4e)",
 '13d31ece, 8263693b (5e, ch. 11)': "tester ax + b = cx + d : déjà dans le calcul littéral ; ici on garde le seul geste (462cc934)",
 'Prolongement du BO : Al Khwarizmi, « al-jabr » et « al-hatt »': "mise en perspective culturelle, pas une question",
}

# Modèles publiés repris sans erreur prévue (à compléter dans le lot) : variations à saisie retenues.
SANS_ERREUR = {'2c695c23': 'v0', '60274461': 'v0', '91d67722': 'v0, v1', '8ad66c77': 'v0', '1a6ff542': 'v0',
               '59ac62a2': 'v0, v1'}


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
