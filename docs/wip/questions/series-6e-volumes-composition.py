# Découpage et composition des séries de « Voir dans l'espace : cubes et volumes » (6e)
# m = (id8, quantité[, variations retenues, numérotées depuis 0]) ; « ecrire » = modèles à écrire ;
# « note » = recommandation ; dans les notes, les variations sont numérotées depuis 1, comme dans l'appli.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = bilan).
# Arbre (prod, 2026-12-15) : 6-181, 6-208, 6-209 sur « Géométrie › Solides » (e567352e) ; 6-154, 6-155 sur
# « Grandeurs et mesures › Volumes » (773d6f5c) ; 6-153 sur « … › Volumes › conversions » (84d96a67).
# Partie 1 → Solides ; partie 2 → Volumes (le groupe « Le centimètre cube » → conversions).
# Ni démonstration, ni algorithme, ni approfondissement au BO de 6e pour ces deux rubriques.
# Les neufs évaluables (cartes exclues) entrent chacun une fois dans le bilan de leur partie.
P1, P2 = "Voir dans l'espace", 'Mesurer des volumes'
SOL, VOL, CONV = 'Solides', 'Volumes', 'conversions'
S = [
 # ── Partie 1 : Voir dans l'espace ───────────────────────────────────────────────────────
 dict(p=P1, g='Compter les cubes', r=SOL, t='Cours', m=[], ecrire=[
  "C1. Carte « Compter les cubes d'un assemblage » : un cube est toujours posé sur le sol ou sur un autre cube, donc sous le dessus d'une pile il y a toute la pile, même cachée ; on compte pile par pile (ou rangée par rangée) ; un pavé plein : cubes d'un étage × nombre d'étages ; un pavé auquel il manque des cubes : pavé complet moins les cubes manquants — 6-209",
  "C2. Vrai ou faux, 4 var. : « on ne compte que les cubes que l'on voit » (faux) ; « en haut d'une pile de 3 cubes, on voit 1 cube et 2 sont cachés dessous » (vrai) ; « un pavé de 3 étages de 2 rangées de 4 cubes compte 24 cubes » (vrai) ; « un grand cube de 3 petits cubes sur chaque arête compte 9 petits cubes » (faux) ×2 — 6-209"],
  note="1 carte + 2 questions : aucun Cours n'existe ; l'oubli des cubes cachés est l'erreur du chapitre."),
 dict(p=P1, g='Compter les cubes', r=SOL, t='Méthodes', m=[], ecrire=[
  "M1. « Pour compter les cubes de cet assemblage, que fait-on ? » choix simple, 3 var. (assemblage dessiné) : piles de hauteurs différentes → additionner les hauteurs des piles ; pavé plein → cubes d'un étage × nombre d'étages ; pavé auquel il manque quelques cubes → pavé complet moins les cubes manquants (pièges : compter les cubes que l'on voit ; additionner les trois dimensions ; multiplier les trois dimensions d'un assemblage qui n'est pas un pavé) ×2 — 6-209",
  "M2. « Combien de cubes faut-il ajouter pour obtenir un grand cube ? » 3 étapes à ranger : compter les cubes du grand cube (3 × 3 × 3 = 27) ; compter les cubes déjà là, pile par pile ; soustraire ×1 — 6-209"],
  note="3 questions : choisir la façon de compter, sans compter."),
 dict(p=P1, g='Compter les cubes', r=SOL, t='Applications', m=[('ce3c4e11', 3, [0, 1, 2])], ecrire=[],
  note="3 questions : une rangée, deux rangées, trois rangées (ce3c4e11 v1 à v3). La v4 (compléter en grand cube) va aux Problèmes. Série courte : rien d'autre ne vérifie le même geste."),
 dict(p=P1, g="Les vues d'un assemblage", r=SOL, t='Cours', m=[], ecrire=[
  "C3. Carte « Les vues d'un assemblage de cubes » : vue de face, de dessus, de droite, de gauche ; la vue de dessus montre un carré par pile, quelle que soit sa hauteur (le fond en haut du dessin) ; la vue de face montre, colonne par colonne, la pile la plus haute ; la vue de droite, rangée par rangée ; une seule vue ne suffit pas à connaître l'assemblage — 6-181",
  "C4. Vrai ou faux, 4 var. : « la vue de dessus montre la hauteur des piles » (faux) ; « deux assemblages différents peuvent avoir la même vue de face » (vrai) ; « la vue de face montre, pour chaque colonne, la pile la plus haute » (vrai) ; « avec la vue de face seule, on connaît le nombre de cubes » (faux) ×2 — 6-181"],
  note="1 carte + 2 questions."),
 dict(p=P1, g="Les vues d'un assemblage", r=SOL, t='Méthodes', m=[], ecrire=[
  "M3. « On veut savoir … : quelle vue regarder ? » choix simple, 3 var. : quelles cases du sol sont occupées → vue de dessus ; la pile la plus haute de chaque colonne, de gauche à droite → vue de face ; la pile la plus haute de chaque rangée, du devant au fond → vue de droite (pièges : les deux autres vues, et « la perspective suffit ») ×2 — 6-181",
  "M4. « Retrouver un assemblage d'après sa vue de dessus et sa vue de face » : 4 étapes à ranger (placer les piles d'après la vue de dessus ; lire sur la vue de face la hauteur la plus grande de chaque colonne ; écrire ces piles-là ; compléter les autres sans les dépasser) ×1 — 6-208"],
  note="3 questions : la démarche de 37c6852c, écrite dans sa correction, devient une question."),
 dict(p=P1, g="Les vues d'un assemblage", r=SOL, t='Applications', m=[('763d1183', 4), ('37c6852c', 3)], ecrire=[],
  note="7 questions : colorier la vue de face, de dessus, de droite ou de gauche (763d1183 v1 à v3), reconnaître la vue de face parmi quatre (v4) ; retrouver l'assemblage parmi trois d'après trois vues (37c6852c v1), écrire les hauteurs d'après la vue de face (v2), d'après la vue de face et la vue de droite (v3). Plus longue que les autres : les deux sens du passage (dessiner une vue, retrouver l'assemblage) sont deux points du BO (6-181, 6-208)."),
 dict(p=P1, g="Problèmes d'assemblages", r=SOL, t='Problèmes', m=[('ce3c4e11', 1, [3])], ecrire=[
  "P1. « Au plus combien de cubes ? » : vue de face et vue de droite d'un assemblage posé sur un quadrillage 3 × 3 (tables fixes, 6 var. tirées) ; réponse = Σ min(face, droite) ; 3 erreurs prévues (somme des deux vues ; produit des plus grandes hauteurs ; cubes d'une seule vue) ×1 — 6-208",
  "P2. « Au moins combien de cubes ? » : mêmes vues ; réponse = le plus petit assemblage qui a ces vues (tables fixes) ; 3 erreurs prévues (le nombre au plus ; somme des deux vues ; somme d'une vue) ×1 — 6-208",
  "P3. « Le cube peint » : un grand cube de n petits cubes sur chaque arête (n = 3 ou 4, dessiné) est peint dehors, puis démonté ; combien de petits cubes ont 3 faces peintes, 2, 1, aucune ? 2 var. (une question par variation, deux cases tirées parmi les quatre) ; 3 erreurs prévues par case (8 coins oubliés ; arêtes comptées avec les coins ; faces comptées n² ; cube intérieur oublié) ×2 — 6-209",
  "P4. « L'escalier » : un escalier de n marches (n de 3 à 6), une marche de plus à chaque fois, sur w cubes de large (w de 1 à 3), dessiné ; combien de cubes ? ; 3 erreurs prévues (n × w ; dernière marche seule × n ; 1 + 2 + … + n sans la largeur) ×1 — 6-209"],
  note="6 questions : compléter en grand cube (ce3c4e11 v4) ; au plus et au moins de cubes d'après deux vues (P1, P2), problème classique de 6e ; le cube peint (P3) ; l'escalier (P4)."),
 dict(p=P1, g=None, r=SOL, t='Bilan', m=[('ce3c4e11', 1, [1, 2]), ('763d1183', 2), ('37c6852c', 1, [0, 1])], ecrire=[],
  note="4 de l'existant (compter, dessiner une vue ×2, retrouver) + les 10 neufs évaluables de la partie (C2, M1, M2, C4, M3, M4, P1 à P4) → 14."),
 # ── Partie 2 : Mesurer des volumes ──────────────────────────────────────────────────────
 dict(p=P2, g='Le centimètre cube', r=CONV, t='Cours', m=[('5db370fc', 3, [0, 2, 3])], ecrire=[
  "C5. Carte « Le centimètre cube » : le volume d'un solide, c'est la place qu'il occupe ; le centimètre cube (cm³) est le volume d'un cube de 1 cm d'arête ; cm pour une longueur, cm² pour une aire, cm³ pour un volume ; un assemblage de n cubes de 1 cm d'arête a un volume de n cm³ — 6-153",
  "C6. Vrai ou faux, 4 var. : « un cube de 2 cm d'arête a un volume de 2 cm³ » (faux, 8 cm³) ; « 1 cm³ est le volume d'un cube de 1 cm d'arête » (vrai) ; « le cm² sert à mesurer un volume » (faux) ; « un pavé formé de 12 cubes de 1 cm d'arête a un volume de 12 cm³ » (vrai) ×2 — 6-153"],
  note="1 carte + 5 questions : volume d'un cube de 1 cm, l'unité d'un volume, la définition à trous (5db370fc v1, v3, v4 : « À savoir » à choix, donc en Cours) ; C6."),
 dict(p=P2, g='Déterminer un volume', r=VOL, t='Méthodes', m=[], ecrire=[
  "M5. « Comment trouver le volume, en cm³, de cet assemblage de cubes de 1 cm d'arête ? » choix simple, 2 var. : assemblage de piles → compter les cubes (pièges : mesurer sa hauteur ; additionner ses trois dimensions ; compter les faces que l'on voit) ; pavé de l rangées de p cubes sur h étages → p × l × h (pièges : p + l + h ; p × l ; p × l × h cm²) ×2 — 6-155"],
  note="2 questions."),
 dict(p=P2, g='Déterminer un volume', r=VOL, t='Applications', m=[('5db370fc', 1, [1]), ('650dcfc6', 4)], ecrire=[],
  note="5 questions : n cubes de 1 cm → n cm³ (5db370fc v2) ; volume d'un assemblage, d'un pavé, d'un pavé auquel il manque des cubes, d'un pavé plein (650dcfc6, ses 4 var.)."),
 dict(p=P2, g='Déterminer un volume', r=VOL, t='Problèmes', m=[], ecrire=[
  "P5. « Ranger des cubes dans une boîte » : boîte en forme de pavé, L × l × h cm (entiers de 2 à 8), remplie de cubes de 1 cm d'arête ; quel est son volume en cm³ ? (une case) ; 3 erreurs prévues (L + l + h ; L × l, un seul étage ; cubes de la face de devant L × h) ×1 — 6-155",
  "P6. « La boîte de sucres » : 3 couches de a × b morceaux de sucre de 1 cm³ (a, b de 3 à 6) ; on en utilise n ; quel volume de sucre reste-t-il ? ; 3 erreurs prévues (volume de départ ; une couche − n ; a × b × 3 + n) ×1 — 6-155"],
  note="2 questions : modéliser une boîte par un pavé de cubes."),
 dict(p=P2, g='Comparer des volumes', r=VOL, t='Cours', m=[], ecrire=[
  "C7. Vrai ou faux, 4 var. : « l'assemblage le plus haut a toujours le plus grand volume » (faux) ; « deux assemblages de 8 cubes identiques ont le même volume, même s'ils n'ont pas la même forme » (vrai) ; « pour comparer deux assemblages de cubes identiques, on compte leurs cubes » (vrai) ; « 10 gros cubes et 10 petits cubes font le même volume » (faux) ×2 — 6-154"],
  note="2 questions, sans carte : la carte C5 dit déjà ce qu'est un volume."),
 dict(p=P2, g='Comparer des volumes', r=VOL, t='Méthodes', m=[], ecrire=[
  "M6. « Pour savoir lequel de ces deux assemblages (cubes identiques) a le plus grand volume, que fait-on ? » choix simple (deux assemblages dessinés) : compter les cubes de chacun et comparer (pièges : comparer leurs hauteurs ; comparer la place qu'ils prennent au sol ; comparer les cubes que l'on voit) ×1 — 6-154"],
  note="1 question."),
 dict(p=P2, g='Comparer des volumes', r=VOL, t='Applications', m=[('0464c3f6', 4)], ecrire=[],
  note="4 questions : lequel a le plus grand volume (0464c3f6 v1), deux formes très différentes (v2), combien de cubes ajouter (v3), lequel a le plus petit volume face à un pavé (v4)."),
 dict(p=P2, g=None, r=VOL, t='Bilan', m=[('5db370fc', 1, [0, 1, 2]), ('650dcfc6', 2), ('0464c3f6', 2)], ecrire=[],
  note="5 de l'existant + les 6 neufs évaluables de la partie (C6, M5, P5, P6, C7, M6) → 11."),
]

PREPARATION = [
 dict(titre="Les solides et les assemblages de cubes au CM1 et au CM2", niveaux=['CM1', 'CM2'],
  m=[('b80d1619', 2, [0, 2]), ('af2d7e03', 1, [1]), ('281ad02d', 1, [2]), ('08337d34', 1, [1])],
  note="5 questions : nommer un solide, prisme droit compris (b80d1619 v1, v3 : l'automatisme de 6e « identifier les solides », sans point de 6e) ; cube ou pavé d'après ses faces (af2d7e03 v2) ; faces carrées ou rectangulaires d'un cube, d'un pavé (281ad02d v3, CM1) ; compter les petits cubes de deux rangées (08337d34 v2)."),
]

ERREURS_A_ECRIRE = {
 '5db370fc v2': "n cubes → n cm² ou n cm (case de nombre : nombre de faces visibles, n × 6, n × 3)",
 '0464c3f6 v3': "nombre de cubes de B (au lieu de la différence) ; différence de signe inversé ; différence des cubes visibles",
 '650dcfc6 v1, v2, v3': "cubes visibles seulement ; un seul étage ; somme des dimensions ; pavé complet sans retirer les manquants (v3)",
 'ce3c4e11 v1, v2, v3': "nombre de piles ; cubes visibles seulement ; rangée de devant comptée seule",
 'Préparation : 08337d34 v2': "nombre de piles ; cubes visibles seulement ; rangée du fond seule",
}

ECARTES = {
 '08337d34 v1, v3': "doublent ce3c4e11 v1 et v3 de 6e ; la v2 seule va en Préparation",
 'patrons de cube (0da1780b, 9fe0fee6, ebc05cbb, 0a155341)': "hors des points du chapitre (le BO de 6e ne reprend pas les patrons)",
 'af2d7e03 v1, v3 ; b80d1619 v2, v4, v5 ; 281ad02d v1, v2': "prisme, pyramide, mesures des faces : hors de ce qui sert les assemblages de cubes",
 '0761124d (5e), e2419609 (5e)': "formule du volume du pavé et perspective cavalière : programme de 5e",
}


def nb_questions(s):
    return sum(q for _, q, *_ in s['m'])


def neuf(e):
    if e.split('. ', 1)[1].startswith('Carte'):
        return 0
    for k in (3, 2):
        if f'×{k}' in e:
            return k
    return 1


def total_serie(s):
    if s['t'] == 'Bilan':
        neufs = [e for x in S if x['p'] == s['p'] for e in x['ecrire'] if neuf(e)]
        return nb_questions(s) + len(neufs)
    return nb_questions(s) + sum(neuf(e) for e in s['ecrire'])


if __name__ == '__main__':
    tot = 0
    for s in S:
        k = total_serie(s)
        tot += k
        print(f"{s['p'][:24]:24} {str(s['g']):36} {s['t']:12} {k:3}")
    prep = sum(q for _, q, *_ in PREPARATION[0]['m'])
    print('Préparation', prep, '— total', tot + prep, '— séries', len(S) + 1,
          '— à écrire', sum(len(s['ecrire']) for s in S))
