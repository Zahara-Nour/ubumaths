# Découpage et composition des séries de « Ajouter des parts différentes : les fractions » (5e)
# m = (id8, quantité[, variations retenues]) ; « ecrire » = modèles à écrire (id provisoire, quantité, texte) ;
# « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Lancer : python3 docs/wip/questions/series-5e-fractions-composition.py [--html <sortie>] → totaux (et intro HTML).
import html
import sys

P1, P2 = 'Comparer des fractions', 'Additionner et soustraire des fractions'
G1, G2, G3, G4 = ('Mettre deux fractions au même dénominateur', 'Comparer des fractions',
                  'Additionner et soustraire des fractions', "Problèmes d'addition et de soustraction de fractions")
OR, AS = 'ordre', 'addition et soustraction'
S = [
 # ── Partie 1 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P1, g=G1, r=OR, t='Cours', m=[('7e9646e1', 1, [0])], ecrire=[
  ('C1', 1, "Carte « Dénominateur commun » : un dénominateur commun à $\\frac{a}{b}$ et $\\frac{c}{d}$ est un multiple commun de b et de d ; si d est un multiple de b, c'est d ; sinon on cherche dans la table du plus grand (3/4 et 5/6 → 12) ; le produit b × d convient toujours, mais n'est pas toujours le plus petit ; on multiplie numérateur et dénominateur par le même nombre — 5-025"),
  ('C2', 3, "Vrai ou faux, 4 var. : « le produit des dénominateurs est toujours un dénominateur commun » (vrai) ; « 4 + 6 = 10 est un dénominateur commun à 1/4 et 1/6 » (faux, nombres tirés) ; « 24 est le plus petit dénominateur commun à 1/4 et 1/6 » (faux, nombres tirés) ; « 12 est un dénominateur commun à 1/4 et 1/6 » (vrai, nombres tirés) — 5-025")],
  note="1 carte + 4 questions : le dénominateur commun est un multiple commun (lien avec le ch. 5), le produit marche mais pas toujours le plus petit, et le piège « ajouter le même nombre en haut et en bas » (7e9646e1 v0, 6e)."),
 dict(p=P1, g=G1, r=OR, t='Méthodes', m=[('7760e9be', 1)], ecrire=[
  ('M1', 2, "« Quel dénominateur commun choisir pour 3/4 et 5/6 ? » choix simple, 3 var. (l'un multiple de l'autre → le plus grand ; premiers entre eux → le produit ; ni l'un ni l'autre, 4 et 6 → 12) ; pièges : la somme des dénominateurs, le plus grand quand ce n'est pas un multiple de l'autre, la différence — 5-025"),
  ('M2', 1, "« Les étapes pour écrire 3/4 et 5/6 avec le même dénominateur » : 4 étapes à ranger (chercher un multiple commun à 4 et 6 ; trouver par combien multiplier chaque dénominateur ; multiplier numérateur et dénominateur par ce nombre ; écrire les deux fractions), nombres tirés — 5-025")],
  note="4 questions sans calcul : choisir le dénominateur commun (M1, le geste neuf de la 5e) et l'ordre des gestes (M2) ; « multiplier par k, pas ajouter » (7760e9be, 6e)."),
 dict(p=P1, g=G1, r=OR, t='Applications', m=[('5aa1d44c', 1, [0]), ('eae76a51', 2, [1])], ecrire=[
  ('A1', 2, "« Le plus petit dénominateur commun », saisie, « Le plus petit dénominateur commun à 1/6 et 1/8 est ? », 2 var. : dénominateurs qui ne sont pas multiples l'un de l'autre (≤ 12, plus petit multiple commun < produit) ; dénominateurs premiers entre eux. Erreurs prévues : le produit (v0), la somme, le plus grand des deux — 5-025"),
  ('A2', 2, "« Écrire deux fractions avec le même dénominateur », saisie, $\\frac{a}{b} = \\frac{?}{L}$ et $\\frac{c}{d} = \\frac{?}{L}$, L donné, 2 var. : dénominateurs de 6 à 15 (12 et 18 → 36 ; 9 et 15 → 45) ; l'un premier, l'autre pas (4 et 7 → 28). Erreurs prévues : a + (L − b) (ajouter au lieu de multiplier), a × L ÷ d (mauvais facteur), le numérateur inchangé — 5-025")],
  note="7 questions : compléter une égalité (5aa1d44c v0, 6e), écrire deux fractions avec un dénominateur donné (eae76a51 v1, 6e, dénominateurs déjà quelconques), puis trouver soi-même le plus petit dénominateur commun (A1) et l'utiliser sur des dénominateurs plus grands (A2), ce que la 6e ne fait pas."),
 dict(p=P1, g=G2, r=OR, t='Cours', m=[('ded942cf', 2, [0, 1])], ecrire=[
  ('C3', 1, "Carte « Comparer deux fractions » : même dénominateur → on compare les numérateurs ; même numérateur → la plus grande a le plus petit dénominateur ; une fraction plus grande que 1 et une plus petite ; sinon, on les écrit avec un même dénominateur ; exemple du BO : 3/4 et 7/18 → 27/36 et 14/36 — 5-025"),
  ('C4', 2, "Vrai ou faux, 3 var. : « de deux fractions, la plus grande est celle qui a le plus grand numérateur » (faux, contre-exemple tiré) ; « pour comparer 2/3 et 3/5, on peut les écrire avec le dénominateur 15 » (vrai, nombres tirés) ; « 2/3 et 8/12 sont égales » (vrai, nombres tirés) — 5-025")],
  note="1 carte + 4 questions : les quatre cas de comparaison, et deux pièges (le plus grand dénominateur, ded942cf v0, 6e ; le plus grand numérateur, C4)."),
 dict(p=P1, g=G2, r=OR, t='Méthodes', m=[('afcce2a3', 3)], ecrire=[
  ('M3', 1, "« Les étapes pour comparer 3/4 et 7/18 » : 4 étapes à ranger (chercher un dénominateur commun ; écrire chaque fraction avec ce dénominateur ; comparer les numérateurs ; conclure pour les fractions de départ), nombres tirés — 5-025")],
  note="4 questions : la méthode la plus rapide selon le cas (afcce2a3, ses trois variations, 6e) et les étapes du cas général (M3)."),
 dict(p=P1, g=G2, r=OR, t='Applications', m=[('afebbb91', 1, [1]), ('6818662d', 1, [0]), ('259a0b26', 1), ('514dab07', 2), ('83c835bb', 1, [1])], ecrire=[
  ('A3', 2, "« Comparer deux fractions de dénominateurs quelconques », choix < = >, 2 var. : dénominateurs premiers entre eux (2/5 et 3/7) ; plus petit multiple commun plus petit que le produit (3/4 et 7/18, 5/6 et 7/9) ; fractions jamais égales, numérateurs et dénominateurs tirés pour qu'aucune ne soit à comparer à 1 — 5-025"),
  ('A4', 2, "« Ranger trois fractions de dénominateurs différents », bloc ranger, ordre croissant, 2 var. : dénominateurs 3, 4, 6 (multiple commun 12) ; 5, 10, 4 (20) — 5-025")],
  note="10 questions : les exemples du BO, même numérateur 8/12 et 8/21 (afebbb91 v1), comparer à 1 8/3 et 6/7 (6818662d v0), dénominateur commun (259a0b26, 6e), dénominateurs multiples (514dab07, 5e, ses deux variations), ranger (83c835bb v1), puis le cas que la 6e ne fait pas : dénominateurs quelconques (A3) et ranger trois fractions de dénominateurs différents (A4)."),
 dict(p=P1, g=G2, r=OR, t='Problèmes', m=[], ecrire=[
  ('P1', 2, "« Problème : qui en a le plus ? », choix entre les deux personnes, 2 var. : Ana a lu les 3/4 de son livre, Hugo les 5/6 du même livre ; deux bouteilles identiques remplies aux 2/3 et aux 5/8 ; options nommées (« Ana », « Hugo », « autant l'un que l'autre ») — 5-025")],
  note="2 questions en contexte. Rien n'existe en 5e."),
 dict(p=P1, g=None, r=OR, t='Bilan', m=[('7760e9be', 1), ('afcce2a3', 1), ('afebbb91', 1, [1]), ('6818662d', 1, [0])], ecrire=[
  ('C2', 1, ''), ('M1', 1, ''), ('M2', 1, ''), ('A1', 1, ''), ('A2', 1, ''), ('C4', 1, ''), ('M3', 1, ''), ('A3', 1, ''), ('A4', 1, ''), ('P1', 1, '')],
  note="14 questions, une par geste ; aucun programme ni démonstration. Notion : « ordre » (les deux groupes)."),
 # ── Partie 2 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P2, g=G3, r=AS, t='Cours', m=[('ec3a7e7d', 2, [0, 2])], ecrire=[
  ('C5', 1, "Carte « Additionner ou soustraire des fractions » : même dénominateur → on ajoute (ou on retranche) les numérateurs, on garde le dénominateur ; sinon on écrit d'abord les deux fractions avec un même dénominateur ; un entier s'écrit comme une fraction (3 = 15/5) ; exemples du BO : 2/3 + 1/4 = 8/12 + 3/12 = 11/12 ; 1 − 2/3 = 1/3 ; on simplifie le résultat si on peut — 5-026, 5-123"),
  ('C6', 2, "Vrai ou faux, 3 var. : « 2/3 + 1/4 = 3/7 » (faux, nombres tirés) ; « 2/5 + 1/4 = 8/20 + 5/20 » (vrai, nombres tirés) ; « 5/6 − 1/4 = 4/2 » (faux, numérateurs et dénominateurs soustraits) — 5-026, 5-123")],
  note="1 carte + 4 questions : la règle, et le piège d'ajouter les dénominateurs (ec3a7e7d v0, 6e, et C6, sur des dénominateurs quelconques), puis l'entier écrit comme une fraction (ec3a7e7d v2)."),
 dict(p=P2, g=G3, r=AS, t='Méthodes', m=[('ed1681f3', 1), ('fabab9f8', 1)], ecrire=[
  ('M4', 2, "« Pour calculer 2/3 + 1/4, que fait-on d'abord ? » choix simple, 2 var. (+, −) : écrire les deux fractions avec le dénominateur 12 ; pièges : ajouter numérateurs et dénominateurs, écrire 2/3 avec le dénominateur 4, multiplier les deux fractions — 5-026, 5-123"),
  ('M5', 1, "« Les étapes pour calculer 5/6 − 3/8 » : 4 étapes à ranger (chercher un dénominateur commun ; écrire chaque fraction avec ce dénominateur ; soustraire les numérateurs ; simplifier si on peut), nombres tirés — 5-123")],
  note="5 questions : que faire d'abord quand les dénominateurs sont multiples (ed1681f3, 6e), quelconques (M4), avec un entier (fabab9f8, 6e), puis les étapes (M5)."),
 dict(p=P2, g=G3, r=AS, t='Applications', m=[('71ee6212', 1), ('e100ea6c', 1), ('176e619d', 1), ('2ff6e717', 1), ('79a9aaa1', 1)], ecrire=[
  ('A5', 2, "« Additionner deux fractions de dénominateurs quelconques », saisie, 2 var. : dénominateurs premiers entre eux (2/5 + 1/4) ; plus petit multiple commun < produit (5/6 + 3/8), résultat simplifié accepté sous toute forme égale. Erreurs prévues : (a + c)/(b + d), (a + c)/L (numérateurs sans multiplier), a·c/(b·d) — 5-026"),
  ('A6', 2, "« Soustraire deux fractions de dénominateurs quelconques », saisie, 2 var. : dénominateurs premiers entre eux (2/3 − 1/4) ; plus petit multiple commun < produit (5/6 − 3/8). Erreurs prévues : (a − c)/(b − d) (si b ≠ d), (a − c)/L, la soustraction dans l'autre sens — 5-123")],
  note="9 questions : dénominateurs multiples (71ee6212, e100ea6c : l'exemple du BO 4/7 − 2/21), entier + fraction (176e619d : 3 + 2/5), 1 − 2/3 (2ff6e717, 6e), simplifier d'abord (79a9aaa1), puis le cœur de la 5e : dénominateurs quelconques (A5, A6, qui manquent)."),
 dict(p=P2, g=G4, r=AS, t='Méthodes', m=[('c848b5a4', 2, [1, 2]), ('8a1aa881', 1, [1])], ecrire=[
  ('M6', 2, "« Quel calcul répond à la question ? » choix simple, 2 var. : il reste quelle fraction après deux parts (1 − (1/3 + 1/4)) ; de combien la part de l'un dépasse celle de l'autre (3/4 − 2/3) ; pièges : 1 − 1/3 + 1/4, 1/3 + 1/4, 1/3 × 1/4 ; v1 : 3/4 + 2/3, 2/3 − 3/4, 1 − 3/4 — 5-027")],
  note="5 questions sans calcul : quel calcul pour quel énoncé (c848b5a4 v1, v2 et 8a1aa881 v1, 6e), puis deux situations de 5e, avec deux parts retranchées du tout et un écart (M6)."),
 dict(p=P2, g=G4, r=AS, t='Problèmes', m=[('b30d199c', 3)], ecrire=[
  ('P2', 2, "« Problème : de combien de plus ? », saisie, 2 var. : Paul a fait les 3/4 du trajet, Léa les 2/3, de quelle fraction du trajet Paul est-il en avance ; un réservoir passe des 5/6 aux 1/4 de sa capacité, quelle fraction a été utilisée. Erreurs prévues : (a − c)/(b − d), la somme, la soustraction dans l'autre sens — 5-027"),
  ('P3', 2, "« Problème : ce qui reste après trois parts », saisie, 2 var. : budget (1/3 loyer, 1/4 courses, 1/6 loisirs), quelle fraction reste ; temps d'une journée (1/3 sommeil, 1/4 école, 1/8 repas). Erreurs prévues : la somme des trois parts (sans retrancher de 1), 1 − la première part seulement, 1 − (a + c + e)/(b + d + f) ; toutes vérifiées par script sur les tirages — 5-027")],
  note="7 questions : les trois problèmes de 5e à dénominateurs quelconques (b30d199c), puis un écart (P2) et trois parts (P3), qui manquent."),
 dict(p=P2, g=None, r=AS, t='Bilan', m=[('e100ea6c', 1), ('176e619d', 1), ('2ff6e717', 1), ('79a9aaa1', 1), ('c848b5a4', 1, [1]), ('b30d199c', 1)], ecrire=[
  ('C6', 1, ''), ('M4', 1, ''), ('M5', 1, ''), ('A5', 1, ''), ('A6', 1, ''), ('M6', 1, ''), ('P2', 1, ''), ('P3', 1, '')],
  note="14 questions, une par geste ; aucun programme ni démonstration. Notion : « addition et soustraction » (les deux groupes)."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["6"]).
PREPARATION = [
 dict(titre='Fractions égales, comparer et additionner en 6e',
  m=[('e4a21734', 1, [0]), ('c6fe3cbf', 1, [0]), ('afebbb91', 1, [0]), ('228b1620', 1), ('7ff1ac44', 1, [0]), ('58bbee5d', 1, [0]), ('c99be374', 1, [0]), ('ddf5d292', 1, [0])],
  note="1 carte + 7 questions : fractions égales (carte, simplifier), comparer à même dénominateur et à dénominateurs multiples, encadrer par deux entiers (17/5 = 3 + 2/5, automatisme du BO), additionner à même dénominateur et à dénominateurs multiples, soustraire à même dénominateur ; tous de 6e, avec erreurs prévues pour les saisies."),
]

ECARTES = {
 '7abb09ef (5e)': "une fraction plus grande que 1 contre une plus petite : la comparaison à 1 (6818662d v0, 6e, avec le signe) le couvre",
 'ae988cc8, 2af592ca, 7d12a172, f92d63a6, 4e1ed43e (5e)': "même dénominateur (niveau 6e), sans erreur prévue ; la 6e les couvre déjà avec erreurs (58bbee5d, ddf5d292)",
 'a6e5acf2 (5e)': "problèmes à dénominateurs multiples, sans erreur prévue ; b30d199c fait les mêmes problèmes à dénominateurs quelconques",
 'c99be374 v1, ddf5d292 v2 (6e)': "dénominateurs quelconques mais sans erreur prévue ; A5 et A6 (neufs) les remplacent avec erreurs prévues",
 '86b80159 (4e), ac63bdae (3e)': "niveaux suivants",
 'a913a8ff, eff1e5f7 (6e, cartes)': "cartes de 6e sans le cas des dénominateurs quelconques ; C3 et C5 les remplacent",
}

# Modèles publiés repris sans erreur prévue (à compléter dans le lot).
SANS_ERREUR = {'71ee6212': 2, 'e100ea6c': 1, '176e619d': 2, '79a9aaa1': 2}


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
          f' {len(a_ecrire())} modèles à écrire ; Préparation : {prep} items')
    for s in S:
        qs, cs = total([s])
        print(f"  {s['p'][:12]:12} · {(s['g'] or '—')[:40]:40} · {s['t']:12} {qs:3} q {cs} c")
    if '--html' in sys.argv:
        sortie = sys.argv[sys.argv.index('--html') + 1]
        e = html.escape
        h = [f'<p><b>{len(S)} séries typées + {len(PREPARATION)} de Préparation</b> ; {q} questions + {c} cartes dans le bloc ; '
             f'<b>{len(a_ecrire())} modèles à écrire</b> (<code>grades: [\'5\']</code>) ; Préparation : {prep} items. '
             f'<b>{len(SANS_ERREUR)} modèles publiés de 5e à compléter</b> (erreurs prévues) : {", ".join(SANS_ERREUR)}. '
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
