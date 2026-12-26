# Découpage et composition des séries de « Écrire un produit répété : carrés et cubes » (5e)
# m = (id8, quantité[, variations retenues]) ; « ecrire » = modèles à écrire (id provisoire, quantité, texte) ;
# « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Lancer : python3 docs/wip/questions/series-5e-puissances-composition.py [--html <sortie>] → totaux (et intro HTML).
import html
import sys

P1, P2 = 'Carrés et cubes', 'Calculer avec des carrés et des cubes'
G1, G2, G3 = "Carré et cube d’un nombre", 'Les carrés de 0 à 12', 'Calculer avec des carrés et des cubes'
DEF, CAR, CAL, NC = 'définition', 'carrés', 'Puissances : calculs', 'Nombres et calculs'
CARTES = {'1cc0d48a'}
S = [
 # ── Partie 1 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P1, g=G1, r=DEF, t='Cours', m=[('dfe8ca79', 1, [1])], ecrire=[
  ('C1', 1, "Carte « Carré et cube d’un nombre » : a² = a × a se lit « a au carré » (l’aire d’un carré de côté a) ; a³ = a × a × a se lit « a au cube » (le volume d’un cube d’arête a) ; 10³ = 1 000 ; piège : 3² n’est pas 3 × 2 ; exemples 5² = 25, 2³ = 8 — 5-028, 5-030"),
  ('C2', 3, "Vrai ou faux, 4 var. : « 5² = 10 » (faux) ; « 4³ = 4 × 4 × 4 » (vrai) ; « 10³ = 30 » (faux : 1 000) ; « 1² = 2 » (faux : 1 × 1 = 1) ; nombres tirés — 5-028")],
  note="1 carte + 4 questions : lire « au carré », « au cube » (dfe8ca79 v1, 4e : bases 3 à 9, exposant 2 ou 3), puis les trois pièges (base × exposant, 10³, 1²) en vrai ou faux (C2)."),
 dict(p=P1, g=G1, r=DEF, t='Méthodes', m=[], ecrire=[
  ('M1', 2, "« Pour calculer 6³, on calcule… » choix simple, 2 var. (carré, cube) : 6 × 6 × 6 ; pièges : 6 × 3, 6 + 6 + 6, 3 × 3 × 3 (6 × 6, 6 × 2, 6 + 6, 2 × 2 × … pour le carré) — 5-028"),
  ('M2', 1, "« Pour écrire 125 comme un cube, on cherche… » choix simple, 2 var. (cube 125 ; carré 49) : le nombre qui, multiplié trois fois par lui-même (deux fois pour le carré), donne 125 ; pièges : 125 ÷ 3, 125 − 3, un nombre qui se termine par 3 — 5-031")],
  note="3 questions sans calcul : ce que veut dire l’exposant (M1), et la démarche inverse, chercher la base (M2). Rien n’existe."),
 dict(p=P1, g=G1, r=DEF, t='Applications', m=[('3fe98dd9', 2, [0, 1]), ('d9f2003b', 2, [0, 1]), ('7b08589b', 1, [0])], ecrire=[
  ('A1', 2, "« Calculer le cube d’un nombre », saisie, 3 var. : a³ (a de 2 à 6) ; « le cube de a » en mots ; (0,a)³ (a de 1 à 5, réponse 0,008…). Erreurs : 3 × a, a², a + a + a ; pour le décimal : 0,a × 3, 0,00a·a (virgule mal placée) — 5-028"),
  ('A2', 3, "« Écrire un nombre comme un carré ou un cube », saisie, 3 var. : n = ?³ (n cube de 2 à 5, ou 1 000) ; n = a^? (la base est donnée : 25 = 5^?, 27 = 3^?) ; 100 = 10^? et 1 000 = 10^?. Erreurs : n ÷ 3 (ou n ÷ 2), l’exposant d’un autre (3 au lieu de 2), le nombre de zéros + 1 — 5-031")],
  note="10 questions : d’une écriture à l’autre (3fe98dd9 v0, v1 : puissance → produit ; d9f2003b v0, v1 : produit → puissance ; 4e, bases entières, exposants 2 et 3 seulement), 10³ (7b08589b v0 ; sans erreur prévue, à compléter), calculer un cube (A1) et écrire un nombre comme un carré ou un cube (A2)."),
 dict(p=P1, g=G1, r=DEF, t='Problèmes', m=[], ecrire=[
  ('P1', 2, "« Problème : un cube de petits cubes », saisie, figure (bloc cubes) quand elle aide, 2 var. : grand cube de n petits cubes par arête (n de 2 à 5), combien de petits cubes (n³ ; erreurs : 3 × n, n², 6 × n) ; boîte cubique de 10 cm d’arête remplie de cubes de 1 cm, combien (1 000 ; erreurs : 30, 100, 60) — 5-028, 5-030")],
  note="2 questions en situation : le cube comme volume, et le cube de 10. Rien n’existe en 5e."),
 dict(p=P1, g=G2, r=CAR, t='Cours', m=[], ecrire=[
  ('C3', 1, "Carte « Les carrés de 0 à 12 » : le tableau 0, 1, 4, 9, …, 121, 144 ; ce sont les nombres de carreaux d’un carré de 0 à 12 carreaux de côté ; ces nombres s’appellent des carrés parfaits — 5-029"),
  ('C4', 2, "Vrai ou faux, 4 var. : « 7² = 49 » (vrai) ; « 12² = 124 » (faux : 144) ; « 9² = 18 » (faux : le double) ; « 11² = 121 » (vrai) — 5-029")],
  note="1 carte + 2 questions : la table à retenir et deux pièges (le double, 12² mal retenu)."),
 dict(p=P1, g=G2, r=CAR, t='Applications', m=[('be35cd63', 4), ('5edc1514', 3)], ecrire=[],
  note="7 questions : les carrés de 0 à 12 (be35cd63, 5e) et le chemin inverse, ?² = 81 (5edc1514, 5e ; sans erreur prévue, à compléter). 3107454a (carrés de 1 à 15) écarté : doublon de be35cd63."),
 dict(p=P1, g=G2, r=CAR, t='Problèmes', m=[], ecrire=[
  ('P2', 2, "« Problème : un carré de carreaux », saisie, 2 var. : sol carré de n carreaux de côté (n de 5 à 12), combien de carreaux (n² ; erreurs : 4 × n, 2 × n, 4 × n − 4) ; potager carré de 64 m² (carré parfait tiré), longueur du côté (erreurs : aire ÷ 2, aire ÷ 4, aire) — 5-029")],
  note="2 questions en situation : le carré comme aire, et retrouver le côté. Rien n’existe en 5e."),
 dict(p=P1, g=None, r=NC, t='Bilan', m=[('dfe8ca79', 1, [1]), ('3fe98dd9', 1, [0, 1]), ('d9f2003b', 1, [0, 1]), ('7b08589b', 1, [0]), ('be35cd63', 1), ('5edc1514', 1)], ecrire=[
  ('C2', 1, ''), ('M1', 1, ''), ('M2', 1, ''), ('A1', 1, ''), ('A2', 1, ''), ('P1', 1, ''), ('C4', 1, ''), ('P2', 1, '')],
  note="14 questions, une par geste ; aucun programme ni démonstration. Notion : « Nombres et calculs », nœud commun de « définition » (Puissances : sens et écritures) et « carrés » (Entiers : multiplication)."),
 # ── Partie 2 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P2, g=G3, r=CAL, t='Cours', m=[], ecrire=[
  ('C5', 1, "Carte « Calculer avec des carrés et des cubes » : on calcule d’abord les carrés et les cubes, puis les multiplications, puis les additions et soustractions ; les parenthèses passent avant tout ; exemples : 2 × 3² = 2 × 9 = 18 (pas 6² = 36) ; (2 × 3)² = 6² = 36 ; 2 + 3² = 11 — 5-032"),
  ('C6', 3, "Vrai ou faux, 4 var. : « 2 × 3² = 36 » (faux, nombres tirés) ; « (2 + 3)² = 2² + 3² » (faux) ; « 3² + 4² = 5² » (vrai : 9 + 16 = 25) ; « 10³ + 1 = 1 001 » (vrai) — 5-032")],
  note="1 carte + 3 questions : la priorité de la puissance, ses deux pièges (le facteur devant, le carré d’une somme), et une égalité vraie qui surprend."),
 dict(p=P2, g=G3, r=CAL, t='Méthodes', m=[], ecrire=[
  ('M3', 2, "« Pour calculer 5 + 2 × 3², par où commencer ? » choix simple, 3 var. (k × a² ; a + b × c² ; (a + b)²) : la puissance (ou la parenthèse pour la 3e) ; pièges : de gauche à droite, la multiplication, l’addition — 5-032"),
  ('M4', 1, "« Les étapes pour calculer a + b × c³ » : 3 étapes à ranger (calculer c³ ; multiplier par b ; ajouter a), nombres tirés — 5-032")],
  note="3 questions sans calcul : l’ordre des opérations quand une puissance s’y ajoute (le ch. 1 l’a fait sans puissance)."),
 dict(p=P2, g=G3, r=CAL, t='Applications', m=[('9d9b2301', 4)], ecrire=[
  ('A3', 3, "« Calculer avec des carrés et des cubes : sommes et différences », saisie, 3 var. : a² + b² ; (a + b)² ; a³ − b² (a³ > b²). Erreurs : (a + b)² → a² + b² ; a² + b² → (a + b)² ; 2 × a + 2 × b ; a × 3 − b × 2 — 5-032")],
  note="7 questions : un carré multiplié, le carré d’un produit, somme d’un carré et d’un cube, carré dans une somme (9d9b2301, ses 4 variations ; sans erreur prévue, à compléter), puis sommes, carré d’une somme et différence (A3)."),
 dict(p=P2, g=G3, r=CAL, t='Problèmes', m=[], ecrire=[
  ('P3', 3, "« Problème : carrés et cubes en situation », saisie, 3 var. : aire d’un cadre carré (grand carré de côté c moins carré de côté d : c² − d² ; erreurs (c − d)², 4c − 4d, c²) ; deux grands cubes de petits cubes de a et b par arête, nombre total (a³ + b³ ; erreurs (a + b)³, 3a + 3b, a² + b²) ; terrasse de 3 dalles carrées de c dm, aire (3 × c² ; erreurs (3c)², 3 × 2c, c² + 3) — 5-032"),
  ('P4', 2, "« Problème : quelle expression donne l’aire ? » choix simple, 2 var. : deux carrés de côtés a et b posés côte à côte (a² + b² ; pièges (a + b)², 2a + 2b, a × b) ; un carré dont on double le côté c (( 2 × c)² ; pièges 2 × c², c² + 2, 2 × c) — 5-032")],
  note="5 questions : calculer en situation (P3), puis choisir l’expression qui modélise (P4). Rien n’existe en 5e."),
 dict(p=P2, g=None, r=CAL, t='Bilan', m=[('9d9b2301', 2)], ecrire=[
  ('C6', 1, ''), ('M3', 1, ''), ('M4', 1, ''), ('A3', 1, ''), ('P3', 1, ''), ('P4', 1, '')],
  note="8 questions, une par geste ; aucun programme ni démonstration. Notion : « Puissances : calculs »."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["6", "CM2", "CM1"]).
PREPARATION = [
 dict(titre='Multiplier et calculer une aire avant la 5e',
  m=[('50a9d91c', 2), ('7caa084f', 1, [6, 9, 11]), ('819df2a9', 1, [0]), ('1cc0d48a', 1), ('6243c462', 1, [0, 1]), ('650dcfc6', 1, [3])],
  note="1 carte + 6 questions : les tables (CM1, CM2), 36, 64 ou 81 en produit de deux facteurs (CM1), multiplier par 10, 100, 1 000 (CM2), l’aire du carré (carte de 6e, puis CM2), le volume d’un pavé de petits cubes (6e)."),
]

ECARTES = {
 '3107454a (5e)': "carrés de 1 à 15 : doublon de be35cd63 (0 à 12, avec erreurs prévues)",
 '42101394, 7f0b4870, 9a5c9d14 (4e)': "puissances d’exposant quelconque, nombres négatifs ou a⁰ : hors 5e (carré et cube seulement)",
 '3fe98dd9, d9f2003b (autres variations)': "exposants 4 à 7 et bases négatives : 4e",
 '9f660581, 745b874b (4e)': "carré d’un négatif : le produit des relatifs est en 4e",
 'e1f18ff5, 027d1e21 (5e, 5-033), 7410800b (5e)': "expression littérale avec un carré, a × a = a² : ch. 11 (calcul littéral)",
 '0761124d (5e)': "volume du cube et du pavé : ch. 15",
 '01e205ed, 533bb8d0, 9f33998e (6e)': "aire du carré et côté d’après l’aire : P2 et la Préparation (6243c462, 1cc0d48a) le couvrent",
}

# Modèles publiés repris sans erreur prévue (à compléter dans le lot) : variations à saisie retenues.
SANS_ERREUR = {'7b08589b': 'v0', '5edc1514': 'v0', '9d9b2301': 'v0, v1, v2, v3'}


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
        print(f"  {s['p'][:12]:12} · {(s['g'] or '—')[:40]:40} · {s['t']:12} {qs:3} q {cs} c")
    if '--html' in sys.argv:
        sortie = sys.argv[sys.argv.index('--html') + 1]
        e = html.escape
        h = [f'<p><b>{len(S)} séries typées + {len(PREPARATION)} de Préparation</b> ; {q} questions + {c} cartes dans le bloc ; '
             f'<b>{len(a_ecrire())} modèles à écrire</b> (<code>grades: [\'5\']</code>) ; Préparation : {prep} items. '
             f'<b>{len(SANS_ERREUR)} modèles publiés de 5e à compléter</b> (erreurs prévues) : '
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
