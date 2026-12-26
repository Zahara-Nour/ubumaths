# Découpage et composition des séries de « Mesurer ce que contient un solide : les volumes » (5e)
# m = (id8, quantité[, variations retenues]) ; « ecrire » = modèles à écrire (id provisoire, quantité, texte) ;
# « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Lancer : python3 docs/wip/questions/series-5e-volumes-composition.py [--html <sortie>] → totaux (et intro HTML).
import html
import sys

P1, P2, P3 = 'Représenter un solide', 'Pavés droits et unités de volume', 'Prismes, disques et cylindres'
G1, G2 = 'Perspective cavalière', "Patron d'un solide"
G3, G4 = "Volume d'un pavé droit", 'Convertir des volumes et des contenances'
G5, G6, G7 = "Volume d'un prisme droit", "Aire d'un disque", "Volume d'un cylindre"
PER, PAT, SOL = 'perspective cavalière', 'patrons', 'Solides'
CUB, CON, PRI, DIS, VOL = 'cube et pavé', 'conversions', 'prisme et cylindre', 'disque', 'Volumes'
CARTES = {'2bbf37c8', '1cc0d48a', '8cf3a394'}
S = [
 # ── Partie 1 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P1, g=G1, r=PER, t='Cours', m=[], ecrire=[
  ('C1', 1, "Carte « La perspective cavalière » : la face de devant est dessinée en vraie grandeur ; les arêtes qui partent vers l’arrière sont parallèles entre elles et raccourcies ; les arêtes cachées sont en pointillés — 5-048"),
  ('C2', 1, "Carte « Prisme droit et cylindre » : deux bases parallèles et superposables ; des rectangles pour faces latérales (prisme) ; deux disques et une surface qui s’enroule (cylindre) — 5-048"),
  ('C3', 2, "Vrai ou faux, 4 var. : « les arêtes cachées sont en pointillés » (vrai) ; « deux arêtes parallèles du solide sont dessinées parallèles » (vrai) ; « sur le dessin d’un cube, toutes les arêtes ont la même longueur » (faux) ; « sur le dessin, toutes les faces d’un cube sont des carrés » (faux) — 5-048")],
  note="2 cartes + 2 questions : les règles du dessin, et ce que le dessin déforme."),
 dict(p=P1, g=G1, r=PER, t='Méthodes', m=[], ecrire=[
  ('M1', 2, "« Méthode : dessiner un solide en perspective cavalière », 2 var. : pavé droit, étapes à ranger (la face de devant en vraie grandeur, les arêtes fuyantes parallèles, la face de derrière, les arêtes cachées en pointillés) ; choix : quelle face dessiner en vraie grandeur — 5-048")],
  note="2 questions : le BO demande de construire ces dessins ; à l’écran, on range les étapes du tracé."),
 dict(p=P1, g=G1, r=PER, t='Applications', m=[('e2419609', 2), ('9cc1336b', 3)], ecrire=[],
  note="5 questions (toutes les variations) : reconnaître un cube, un pavé, un prisme, un cylindre ; le même pavé posé autrement ; les arêtes cachées."),
 dict(p=P1, g=G2, r=PAT, t='Cours', m=[], ecrire=[
  ('C4', 1, "Carte « Patron d’un solide » : pavé, 6 rectangles deux à deux identiques ; prisme, 2 bases et autant de rectangles que la base a de côtés ; cylindre, 2 disques et un rectangle dont une dimension est la hauteur, l’autre le périmètre du disque — 5-049"),
  ('C5', 2, "Vrai ou faux, 3 var. : « un prisme à base triangulaire a un patron formé de 2 triangles et 3 rectangles » (vrai) ; « un solide n’a qu’un seul patron » (faux) ; « dans le patron d’un cylindre, une dimension du rectangle est le diamètre de la base » (faux : c’est le périmètre) — 5-049")],
  note="1 carte + 2 questions : de quoi un patron est fait."),
 dict(p=P1, g=G2, r=PAT, t='Méthodes', m=[], ecrire=[
  ('M2', 2, "« Méthode : du solide au patron », choix simple, 3 var. sans calcul : longueur du rectangle dans le patron d’un cylindre (quel calcul ?) ; combien de rectangles pour un prisme à base pentagonale ; vérifier qu’un dessin est un patron de pavé (que regarder ?) — 5-049")],
  note="2 questions sans calcul : relier chaque morceau du patron au solide."),
 dict(p=P1, g=G2, r=PAT, t='Applications', m=[('b4c9a2a1', 3)], ecrire=[
  ('A1', 2, "« Dimensions du patron d’un cylindre ou d’un prisme », saisie, 2 var. : les deux dimensions du rectangle du cylindre (π ≈ 3,14) ; la longueur de la bande de rectangles d’un prisme à base triangulaire (périmètre de la base). Trois erreurs prévues par case — 5-049")],
  note="5 questions : associer solide et patron (b4c9a2a1, 3 variations), puis calculer les dimensions d’un patron, que rien ne vérifie encore en 5e."),
 dict(p=P1, g=None, r=SOL, t='Bilan', m=[('e2419609', 1), ('9cc1336b', 2), ('b4c9a2a1', 2)], ecrire=[
  ('C3', 1, ''), ('M1', 1, ''), ('C5', 1, ''), ('M2', 1, ''), ('A1', 1, '')],
  note="10 questions. Notion : « Solides », nœud commun aux deux groupes."),
 # ── Partie 2 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P2, g=G3, r=CUB, t='Cours', m=[], ecrire=[
  ('C6', 1, "Carte « Volume du pavé droit et du cube » : V = longueur × largeur × hauteur ; cube d’arête a : a × a × a = a³ ; les trois longueurs dans la même unité (cm donne cm³) — 5-050"),
  ('C7', 2, "Vrai ou faux, 3 var. : « un cube de 3 cm d’arête a un volume de 9 cm³ » (faux : 27) ; « si la hauteur double, le volume double » (vrai) ; « on peut multiplier les trois dimensions dans l’ordre qu’on veut » (vrai) — 5-050")],
  note="1 carte + 2 questions : la formule, et le piège a³ ≠ 3a, a²."),
 dict(p=P2, g=G3, r=CUB, t='Méthodes', m=[], ecrire=[
  ('M3', 2, "« Méthode : calculer avec le volume d’un pavé », choix simple, 3 var. sans calcul : longueurs dans des unités différentes (que faire d’abord ?) ; trouver la hauteur connaissant le volume et la base (diviser) ; solide formé de deux pavés (découper, additionner) — 5-050")],
  note="2 questions sans calcul : que faire avant, ou au lieu, d’appliquer la formule."),
 dict(p=P2, g=G3, r=CUB, t='Applications', m=[('0761124d', 4)], ecrire=[],
  note="4 questions (les 4 variations ; erreurs prévues à ajouter à v0 et v2) : cube, pavé, piscine, longueurs en dm et en cm."),
 dict(p=P2, g=G3, r=CUB, t='Problèmes', m=[], ecrire=[
  ('P1', 2, "« Problème : cartons et pavés droits », saisie, 3 var. : la hauteur d’un carton dont on connaît le volume ; le volume d’une marche formée de deux pavés ; le nombre de boîtes qui remplissent un carton. Trois erreurs prévues par case — 5-050")],
  note="2 questions : se servir de la formule à l’envers, ou deux fois."),
 dict(p=P2, g=G4, r=CON, t='Cours', m=[], ecrire=[
  ('C8', 1, "Carte « Unités de volume » : 1 m³ = 1 000 dm³, 1 dm³ = 1 000 cm³ ; pourquoi 1 000 : 10 × 10 × 10 petits cubes — 5-051"),
  ('C9', 1, "Carte « Volume et contenance » : 1 L = 1 dm³, 1 mL = 1 cm³, 1 m³ = 1 000 L — 5-129"),
  ('C10', 3, "Vrai ou faux, 4 var. : « 1 m³ = 100 dm³ » (faux) ; « 1 dm³ contient 1 L » (vrai) ; « 1 m³ d’eau, c’est 1 000 L » (vrai) ; « 1 cL = 1 cm³ » (faux : 1 mL) — 5-129")],
  note="2 cartes + 3 questions : les deux chaînes d’unités et le lien 1 L = 1 dm³."),
 dict(p=P2, g=G4, r=CON, t='Méthodes', m=[], ecrire=[
  ('M4', 2, "« Méthode : convertir un volume ou une contenance », 3 var. : de dm³ en cm³, multiplier ou diviser, par combien (choix) ; de cm³ en m³ (choix) ; d’un volume en cm³ à une contenance en cL, étapes à ranger — 5-129")],
  note="2 questions sans calcul : le sens et le facteur, le passage par le litre."),
 dict(p=P2, g=G4, r=CON, t='Applications', m=[('b79d4cb7', 5), ('355bd41a', 6, [0, 1, 2, 4, 6, 7])], ecrire=[],
  note="11 questions : les 5 conversions entre m³, dm³ et cm³, puis 6 entre volumes et contenances (v3 et v5, qui répètent v2 et v4 dans l’autre sens, écartées). Erreurs prévues à ajouter partout : c’est là que les élèves mettent 10 ou 100."),
 dict(p=P2, g=G4, r=CON, t='Problèmes', m=[], ecrire=[
  ('P2', 2, "« Problème : combien de litres ? », saisie, 3 var. : aquarium en cm, contenance en L ; piscine en m, contenance en L ; citerne en m³, nombre d’arrosoirs de 10 L. Trois erreurs prévues par case — 5-129")],
  note="2 questions : un volume calculé, puis converti en litres."),
 dict(p=P2, g=None, r=VOL, t='Bilan', m=[('0761124d', 2), ('b79d4cb7', 2), ('355bd41a', 2, [0, 1, 2, 4, 6, 7])], ecrire=[
  ('C7', 1, ''), ('M3', 1, ''), ('P1', 1, ''), ('C10', 1, ''), ('M4', 1, ''), ('P2', 1, '')],
  note="12 questions. Notion : « Volumes », nœud commun aux deux groupes."),
 # ── Partie 3 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P3, g=G5, r=PRI, t='Cours', m=[], ecrire=[
  ('C11', 1, "Carte « Volume du prisme droit » : V = aire de la base × hauteur ; la hauteur est la distance entre les deux bases, même quand le prisme est couché ; un pavé est un prisme — 5-108"),
  ('C12', 2, "Vrai ou faux, 3 var. : « la base est toujours la face posée sur la table » (faux) ; « deux prismes de même hauteur et de même aire de base ont le même volume » (vrai) ; « base triangulaire : on multiplie les deux côtés de l’angle droit par la hauteur » (faux : moitié oubliée) — 5-108")],
  note="1 carte + 2 questions : reconnaître la base, surtout quand le prisme est couché."),
 dict(p=P3, g=G5, r=PRI, t='Méthodes', m=[], ecrire=[
  ('M5', 2, "« Méthode : volume d’un prisme droit », 2 var. : étapes à ranger (repérer la base, calculer son aire, repérer la hauteur du prisme, multiplier) ; choix : sur une tente couchée, quelle longueur est la hauteur du prisme — 5-108")],
  note="2 questions sans calcul : ne pas confondre la hauteur du triangle et celle du prisme."),
 dict(p=P3, g=G5, r=PRI, t='Applications', m=[('9dea9199', 3)], ecrire=[],
  note="3 questions (les 3 variations ; erreurs prévues à ajouter à v0 et v1) : base d’aire connue, base triangulaire, unités différentes."),
 dict(p=P3, g=G5, r=PRI, t='Problèmes', m=[], ecrire=[
  ('P3', 2, "« Problème : tente, rampe et abreuvoir », saisie, 3 var. : volume d’air d’une tente ; béton d’une rampe ; contenance en litres d’un abreuvoir à base triangulaire. Trois erreurs prévues par case — 5-108")],
  note="2 questions : prismes couchés, en situation."),
 dict(p=P3, g=G6, r=DIS, t='Cours', m=[], ecrire=[
  ('C13', 1, "Carte « Aire d’un disque » : A = π × R × R ; à ne pas confondre avec le périmètre 2 × π × R ; valeur exacte (avec π) et valeur approchée — 5-052"),
  ('C14', 2, "Vrai ou faux, 3 var. : « l’aire d’un disque de rayon R est 2 × π × R » (faux) ; « l’aire d’un disque de rayon 3 cm est 9π cm² » (vrai) ; « si le rayon double, l’aire double » (faux : 4 fois plus) — 5-052")],
  note="1 carte + 2 questions : aire et périmètre, les deux formules que les élèves échangent."),
 dict(p=P3, g=G6, r=DIS, t='Méthodes', m=[], ecrire=[
  ('M6', 2, "« Méthode : quel calcul pour un disque ? », choix simple, 3 var. sans calcul : on connaît le diamètre (diviser par 2 d’abord) ; clôture ou gazon, périmètre ou aire ; une couronne (grand disque moins petit) — 5-052")],
  note="2 questions sans calcul : choisir la formule, et partir du rayon."),
 dict(p=P3, g=G6, r=DIS, t='Applications', m=[('8db109a5', 2), ('28d7ad74', 4)], ecrire=[],
  note="6 questions (toutes les variations ; erreurs prévues à ajouter à 8db109a5 et à 28d7ad74 v0, v1) : valeur exacte, valeur approchée, valeur à choisir, demi-disque."),
 dict(p=P3, g=G6, r=DIS, t='Problèmes', m=[], ecrire=[
  ('P4', 2, "« Problème : pizzas, allée et massif », saisie, 3 var. (π ≈ 3,14) : combien de fois plus de pizza quand le diamètre double ; aire d’une allée autour d’un bassin rond ; carré de gazon percé d’un disque. Trois erreurs prévues par case — 5-052")],
  note="2 questions : comparer ou soustraire des aires."),
 dict(p=P3, g=G7, r=PRI, t='Cours', m=[], ecrire=[
  ('C15', 1, "Carte « Volume du cylindre » : V = aire de la base × hauteur = π × R × R × h, comme pour le prisme — 5-053"),
  ('C16', 2, "Vrai ou faux, 3 var. : « si la hauteur double, le volume double » (vrai) ; « si le rayon double, le volume double » (faux : 4 fois plus) ; « on calcule π × diamètre × hauteur » (faux : c’est l’aire de la surface latérale) — 5-053")],
  note="1 carte + 2 questions : la même formule que le prisme, avec un disque pour base."),
 dict(p=P3, g=G7, r=PRI, t='Méthodes', m=[], ecrire=[
  ('M7', 2, "« Méthode : volume d’un cylindre », 2 var. : étapes à ranger à partir du diamètre (rayon, aire du disque, multiplier par la hauteur) ; choix : lequel de ces calculs donne le volume — 5-053")],
  note="2 questions sans calcul : passer par le rayon, puis par l’aire de la base."),
 dict(p=P3, g=G7, r=PRI, t='Applications', m=[('47971d3d', 3), ('55b26d32', 1)], ecrire=[],
  note="4 questions (erreurs prévues à ajouter à 55b26d32) : valeur exacte à partir du rayon, du diamètre, d’unités différentes, puis valeur approchée."),
 dict(p=P3, g=G7, r=PRI, t='Problèmes', m=[], ecrire=[
  ('P5', 2, "« Problème : canette, citerne et verres », saisie, 3 var. (π ≈ 3,14) : contenance d’une canette en mL ; contenance d’une citerne en L ; deux verres, lequel contient le plus et de combien. Trois erreurs prévues par case — 5-053")],
  note="2 questions : volume d’un cylindre et contenance réunis."),
 dict(p=P3, g=None, r=VOL, t='Bilan', m=[('9dea9199', 2), ('8db109a5', 1), ('28d7ad74', 1), ('47971d3d', 1), ('55b26d32', 1)], ecrire=[
  ('C12', 1, ''), ('M5', 1, ''), ('P3', 1, ''), ('C14', 1, ''), ('M6', 1, ''), ('P4', 1, ''), ('C16', 1, ''), ('M7', 1, ''), ('P5', 1, '')],
  note="15 questions. Notion : voir la question 2 (« disque » est sous « Aires », les deux autres groupes sous « Volumes »)."),
]

PREPARATION = [
 dict(titre='5e · Préparation · Solides, aires, cercles et contenances avant la 5e',
      m=[('b80d1619', 1, [0]), ('0a155341', 1, [1]), ('2bbf37c8', 1), ('650dcfc6', 1, [3]), ('1cc0d48a', 1), ('8cf3a394', 1), ('cfb4c692', 1, [0]), ('e297293d', 1, [5])],
      note="8 items de CM et de 6e : nommer un prisme droit, choisir le patron d’un pavé, le centimètre cube (carte), le volume d’un pavé en petits cubes, l’aire du rectangle (carte), le périmètre d’un disque (carte et calcul), des litres en centilitres. Tous publiés."),
]

ECARTES = {
 '235df57a (4e, « Passer d’une représentation à l’autre »)': "d’un niveau postérieur, avec des pyramides ; b4c9a2a1 et A1 couvrent le point en 5e",
 '6a770d04, 35002b15 (4e, pyramide et cône), boule (3e)': "hors programme de 5e",
 '355bd41a v3 et v5': "« a L = ? dm³ » et « a mL = ? cm³ » : même égalité que v2 et v4",
 'Assemblages de cubes de 6e (vues, dénombrement)': "déjà travaillés en 6e ; un seul gardé en Préparation (650dcfc6 v3, le pavé plein)",
}

# Modèles publiés repris sans erreur prévue (à compléter dans le lot) : variations à saisie retenues.
SANS_ERREUR = {'0761124d': 'v0, v2', 'b79d4cb7': 'v0 à v4', '355bd41a': 'v0, v1, v2, v4, v6, v7', '9dea9199': 'v0, v1',
               '8db109a5': 'v0, v1', '28d7ad74': 'v0, v1', '55b26d32': 'v0'}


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
