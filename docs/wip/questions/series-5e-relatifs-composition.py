# Découpage et composition des séries de « Aller sous zéro : les nombres relatifs » (5e)
# m = (id8, quantité[, variations retenues]) ; « ecrire » = modèles à écrire (id provisoire, quantité, texte) ;
# « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Lancer : python3 docs/wip/questions/series-5e-relatifs-composition.py [--html <sortie>] → totaux (et intro HTML).
import html
import sys

P1, P2 = 'Les nombres relatifs', 'Se repérer dans le plan'
G1, G2, G3, G4, G5 = ('Signe, opposé, distance à zéro', 'Des nombres sous zéro', 'Droite graduée',
                      'Comparer et ranger', 'Coordonnées d’un point')
S = [
 # ── Partie 1 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P1, g=G1, r='définition', t='Cours', m=[('fc8fb430', 3)], ecrire=[
  ('C1', 1, "Carte « Les nombres relatifs » : un nombre relatif a un signe et une distance à zéro ; positif, négatif, 0 est les deux ; strictement ; l'opposé de 3,5 est −3,5 (même distance à zéro, signe contraire) ; la distance à zéro de −7 est 7 — 5-012"),
  ('C2', 3, "Vrai ou faux, 4 var. : « l'opposé de −a est a » (vrai) ; « 0 est strictement positif » (faux) ; « la distance à zéro de −a est −a » (faux) ; « un nombre et son opposé ont la même distance à zéro » (vrai), nombres tirés — 5-013")],
  note="1 carte + 6 questions : la carte qui manque, puis positif/négatif/strictement (fc8fb430, « À savoir » à choix, donc en Cours) et 3 vrai/faux sur l'opposé et la distance à zéro."),
 dict(p=P1, g=G1, r='définition', t='Applications', m=[('0f182533', 2), ('3b9d3ec2', 3), ('f7f22023', 1), ('756bdbb7', 1)], ecrire=[],
  note="7 questions, toutes les variations : opposé d'un positif, d'un négatif ; distance à zéro (entiers, décimal) ; 0 − a, et −a écrit comme une soustraction (5-012). Pas de Méthodes : rien à choisir avant de calculer."),
 dict(p=P1, g=G2, r='Relatifs : sens et écritures', t='Problèmes', m=[('c52836ad', 4)], ecrire=[
  ('P1', 2, "« Que veut dire ce nombre ? » choix simple, 3 var. : plongeur à −12 m (12 m sous la surface ; pièges : 12 m au-dessus, à 12 m du fond, à −12 m de la plage) ; étage −2 (deuxième sous-sol) ; −3 °C (3 degrés sous zéro) ; nombres tirés — 5-015")],
  note="6 questions : de la situation au nombre (température, altitude, frise, étage : c52836ad, toutes les variations), puis du nombre à la situation (P1, qui manque)."),
 dict(p=P1, g=G3, r='droite graduée', t='Cours', m=[], ecrire=[
  ('C3', 1, "Carte « La droite graduée » : origine 0, une unité, un sens ; les négatifs à gauche de 0 ; l'abscisse d'un point ; les points d'abscisses 3 et −3 sont à la même distance de l'origine ; −2,5 est entre −3 et −2 — 5-016"),
  ('C4', 3, "Vrai ou faux, 4 var. : « −a est à droite de −b » (a < b, vrai) ; « le point d'abscisse −a,5 est entre −a et −(a+1) » (vrai) ; « −1,5 est plus près de 0 que −1 » (faux) ; « A(−a) et B(a) sont à la même distance de l'origine » (vrai), nombres tirés — 5-016")],
  note="1 carte + 3 questions : où vont les négatifs, et le piège de −2,5 placé entre −2 et −1."),
 dict(p=P1, g=G3, r='droite graduée', t='Méthodes', m=[], ecrire=[
  ('M1', 1, "« Pour lire l'abscisse de A sur cette droite, que fait-on d'abord ? » choix simple : chercher ce que vaut une graduation entre 0 et 1 (pièges : compter les traits depuis le bord gauche ; lire le nombre écrit le plus proche ; compter vers la droite depuis 0), 2 var. (pas 0,5 ; pas 0,25) — 5-016"),
  ('M2', 2, "« Entre quels entiers placer −a,b ? » choix simple : entre −(a+1) et −a (pièges : entre a et a+1 ; entre −a et −(a−1) ; entre −a et 0), 3 var. (−2,7 ; −0,4 ; −5,5), nombres tirés — 5-121"),
  ('M3', 1, "« Placer −2,7 sur une droite graduée en dixièmes » : 3 étapes à ranger (repérer 0 ; aller jusqu'à −2 vers la gauche ; avancer encore de 7 dixièmes vers la gauche), 2 var., nombres tirés — 5-121")],
  note="4 questions sans placer : ce que vaut une graduation, entre quels entiers, l'ordre des gestes."),
 dict(p=P1, g=G3, r='droite graduée', t='Applications', m=[('2f1302fe', 4), ('64a067cf', 3), ('a5418354', 2), ('e4d1ea01', 2)], ecrire=[],
  note="11 questions : lire (entiers, demis, quarts, tiers, dixièmes) et placer (entiers, demis, quarts, dixièmes, deux points). a5418354 et e4d1ea01 sont rangés sous « coordonnées dans le plan » (5-046, 5-127, doublons du BO), la série garde la notion de son groupe."),
 dict(p=P1, g=G4, r='ordre', t='Cours', m=[], ecrire=[
  ('C5', 1, "Carte « Comparer deux nombres relatifs » : un négatif est plus petit qu'un positif ; de deux négatifs, le plus petit est celui qui a la plus grande distance à zéro (le plus à gauche sur la droite graduée) ; −7 < −3 ; −2,5 < −2,15 — 5-017"),
  ('C6', 3, "Vrai ou faux, 4 var. : « −a < −b » avec a > b (vrai) ; « −a,b > −a,c » piège des chiffres (faux) ; « −a < 0 < b » (vrai) ; « de deux négatifs, le plus grand est celui qui a la plus grande distance à zéro » (faux), nombres tirés — 5-017")],
  note="1 carte + 3 questions : le piège « −7 > −3 parce que 7 > 3 »."),
 dict(p=P1, g=G4, r='ordre', t='Méthodes', m=[], ecrire=[
  ('M4', 2, "« Pour comparer −a et −b, que regarde-t-on ? » choix simple : leurs distances à zéro, la plus grande donne le plus petit nombre (pièges : le plus grand chiffre gagne ; le nombre écrit avec le plus de chiffres ; on ne peut pas comparer deux négatifs), 2 var. (entiers ; décimaux −3,7 et −3,25) — 5-017")],
  note="2 questions."),
 dict(p=P1, g=G4, r='ordre', t='Applications', m=[('e0b6d00a', 3), ('12e27dba', 2), ('8683328e', 2)], ecrire=[
  ('A1', 2, "Encadrer un relatif entre deux entiers consécutifs (… < −4,3 < …), deux cases, 2 var. (décimal négatif ; positif et négatif mêlés : −0,6), erreurs prévues : encadrement de l'opposé (4 < … < 5), sens inversé (−4 < … < −5), −4 et −3 — 5-017")],
  note="9 questions : le plus petit de deux relatifs (positif/négatif, deux négatifs, décimaux), ranger dans les deux sens, puis encadrer (A1, qui manque : les modèles de 5e ne demandent que des choix et des rangements)."),
 dict(p=P1, g=G4, r='ordre', t='Problèmes', m=[], ecrire=[
  ('P2', 2, "Comparer en contexte, 3 var. : la ville la plus froide (−7 °C, −12 °C, 3 °C) ; le plongeur le plus profond (altitudes négatives) ; ranger des températures relevées dans la semaine ; nombres tirés — 5-122")],
  note="2 questions : rien n'existait pour comparer en contexte."),
 dict(p=P1, g=None, r='Relatifs : sens et écritures', t='Bilan', m=[('fc8fb430', 1), ('0f182533', 1), ('3b9d3ec2', 1), ('f7f22023', 1), ('c52836ad', 2), ('2f1302fe', 2), ('64a067cf', 1), ('a5418354', 1), ('e4d1ea01', 1), ('e0b6d00a', 1), ('12e27dba', 1), ('8683328e', 1)], ecrire=[
  ('C2', 1, ''), ('P1', 1, ''), ('C4', 1, ''), ('M2', 1, ''), ('M3', 1, ''), ('C6', 1, ''), ('M4', 1, ''), ('A1', 1, ''), ('P2', 1, '')],
  note="14 de l'existant + 9 neufs évaluables → 23. Aucun programme."),
 # ── Partie 2 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P2, g=G5, r='coordonnées dans le plan', t='Cours', m=[], ecrire=[
  ('C7', 1, "Carte « Le repère du plan » : origine, axe des abscisses (horizontal), axe des ordonnées (vertical) ; A(3 ; −2) : l'abscisse d'abord, puis l'ordonnée ; un point de l'axe des abscisses a une ordonnée nulle — 5-047"),
  ('C8', 3, "Vrai ou faux, 4 var. : « A(a ; −b) est sous l'axe des abscisses » (vrai) ; « le point (0 ; b) est sur l'axe des abscisses » (faux) ; « dans A(a ; b), a se lit sur l'axe vertical » (faux) ; « (−a ; b) est à gauche de l'axe des ordonnées » (vrai), nombres tirés — 5-047")],
  note="1 carte + 3 questions : l'ordre des coordonnées, les points sur les axes, les signes."),
 dict(p=P2, g=G5, r='coordonnées dans le plan', t='Méthodes', m=[], ecrire=[
  ('M5', 2, "« Pour placer A(−a ; b), que fait-on ? » choix simple : a unités vers la gauche sur l'axe des abscisses, puis b vers le haut (pièges : a vers le bas ; b vers la gauche puis a vers le haut ; a vers la droite), 2 var. (signes tirés) — 5-128"),
  ('M6', 1, "« Lire les coordonnées de A » : 3 étapes à ranger (descendre ou monter jusqu'à l'axe des abscisses : lire l'abscisse ; aller jusqu'à l'axe des ordonnées : lire l'ordonnée ; écrire A(abscisse ; ordonnée)) — 5-047")],
  note="3 questions sans repère : dans quel sens partir, et l'ordre des lectures."),
 dict(p=P2, g=G5, r='coordonnées dans le plan', t='Applications', m=[('d4f38d30', 4, [0, 1, 2, 3, 4]), ('d4d56c1b', 4)], ecrire=[],
  note="8 questions : lire (point quelconque, sur un axe, axes gradués différemment, abscisses en demis) et placer (mêmes cas). d4f38d30 v5 (coordonnées en fractions irréductibles, unité en 3 à 5 parts) écartée : hors des attendus de 5e."),
 dict(p=P2, g=None, r='coordonnées dans le plan', t='Bilan', m=[('d4f38d30', 2, [0, 1, 2, 3, 4]), ('d4d56c1b', 2)], ecrire=[
  ('C8', 1, ''), ('M5', 1, ''), ('M6', 1, '')],
  note="4 de l'existant + 3 neufs → 7 questions : la partie ne couvre que deux points du BO."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["6", "CM2", "CM1"]).
PREPARATION = [
 dict(titre='Repérer et comparer des décimaux en 6e', m=[('85bd1a70', 2), ('ef73bd99', 1), ('a1b46489', 2, [0, 2]), ('92db5823', 1), ('6dba93c8', 1, [1]), ('03c5df14', 1, [0]), ('a434bd68', 1)],
  note="9 questions de 6e (et CM) : comparer deux décimaux (vrai/faux, raisonnement, signe), ranger, lire une abscisse au centième par zoom, placer un décimal, placer des points dans un repère (CM1, premier quart du plan)."),
]

ECARTES = {
 'd4f38d30 v5': "coordonnées en fractions irréductibles, unité en 3 à 5 parts : hors des attendus de 5e",
 '6dba93c8 v0, v2 à v5': "grands nombres ou trois zooms : la Préparation ne garde que le décimal au centième",
}

# Modèles publiés à compléter d'erreurs prévues (question:specs, 2026-12-18)
SANS_ERREUR = ['0f182533', '2f1302fe', '3b9d3ec2', '756bdbb7', 'a5418354', 'c52836ad', 'd4f38d30', 'f7f22023']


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
    print(f'{len(S)} séries typées + {len(PREPARATION)} de Préparation ; {q} questions + {c} cartes dans le bloc ;'
          f' {len(a_ecrire())} modèles à écrire ; Préparation : {sum(it[1] for p in PREPARATION for it in p["m"])} questions')
    for s in S:
        qs, cs = total([s])
        print(f"  {s['p'][:12]:12} · {(s['g'] or '—')[:30]:30} · {s['t']:12} {qs:3} q {cs} c")
    if '--html' in sys.argv:
        sortie = sys.argv[sys.argv.index('--html') + 1]
        e = html.escape
        h = []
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
