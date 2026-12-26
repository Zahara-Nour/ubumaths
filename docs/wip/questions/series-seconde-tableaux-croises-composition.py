# Découpage et composition des séries de « Croiser deux caractères : les tableaux croisés » (2de)
# m = (id8, quantité[, variations retenues, depuis 0]) ; « ecrire » = modèles à écrire (nom, quantité, texte) ;
# « note » = recommandation. Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Niveau d'emprunt : [1G] = modèle de 1re G (`1_GEN`), [1T] = de 1re techno (`1_TECHNO`) → niveauxAcceptes.
# « compléter » = modèle publié retenu sans erreur prévue sur une case d'écriture (complété dans le lot).
# Une carte de cours compte pour un item, pas pour une question.
P1, P2 = "Tableau croisé d'effectifs", 'Fréquences conditionnelles et marginales'
TCE, FMC, TC = "tableau croisé d'effectifs", 'fréquences marginales et conditionnelles', 'Tableaux croisés'
S = [
 # ── Partie 1 : tableau croisé d'effectifs ─────────────────────────────────────────────────
 dict(p=P1, g="Tableau croisé d'effectifs", r=TCE, t='Cours', m=[('82ffb442', 3)], ecrire=[
  ('C1', 1, "Carte « Le tableau croisé d'effectifs » : deux caractères qualitatifs, l'un en lignes, l'autre en colonnes ; une case compte les individus qui ont à la fois la modalité de sa ligne ET celle de sa colonne ; les marges (totaux des lignes, des colonnes) comptent une seule modalité ; le total général est l'effectif de la population, somme des totaux des lignes = somme des totaux des colonnes ; un petit tableau dessiné en exemple — 2-383")],
  note="Carte + 3 questions : la carte est neuve (aucun Cours de tableau croisé en 2de) ; le vrai/faux de 1re G [1G] (une case = « filles ET internes », total d'une ligne, total général ≠ total des filles + total des internes, sommes des marges égales)."),
 dict(p=P1, g="Tableau croisé d'effectifs", r=TCE, t='Méthodes', m=[], ecrire=[
  ('M1', 2, "« Compléter un tableau croisé : quel calcul pour cette case ? » (une case cachée, signalée, dans un tableau dessiné) : case d'une ligne dont on a le total → total de la ligne moins les autres cases ; total d'une colonne → somme de ses cases ; case dont la ligne a deux cases cachées → passer par sa colonne ; total général → somme des totaux des lignes (ou des colonnes) ; vérifier un tableau complété → les deux sommes de marges sont égales (pièges : additionner le total avec les cases, prendre la mauvaise ligne, total général = total ligne + total colonne) (choix simple, 5 var.) — 2-386")],
  note="2 questions, sans calcul : la démarche avant 89e928a4, qui la fait faire."),
 dict(p=P1, g="Tableau croisé d'effectifs", r=TCE, t='Applications', m=[('eb0dcd85', 3), ('89e928a4', 2)], ecrire=[
  ('A1', 3, "« Compter avec ET, OU, NON » dans un tableau croisé sexe × régime : filles OU internes (total filles + total internes − filles internes) ; élèves NON externes (total − externes) ; filles NON internes (total filles − filles internes) (saisie, 3 var., 3 erreurs prévues : compter deux fois la case commune, ET au lieu de OU, prendre la colonne au lieu de son complément) — 2-383")],
  note="8 questions : lire une case, une marge, le total général (eb0dcd85, 2-383) ; compléter des cases cachées par les effectifs (89e928a4, 2-386) ; A1 neuf : ET, OU, NON lus dans le tableau, que le BO demande dans ses exemples d'algorithme et qui resservent au ch. 14 (A ∪ B, contraire)."),
 dict(p=P1, g='Fichier des individus', r=TCE, t='Applications', m=[('2405ca31', 3)], ecrire=[],
  note="3 questions [1T] : dresser le tableau croisé de 12 individus (élèves, adhérents, clients) à la main, avant de le faire faire par Python (2-388, « à partir du fichier des individus ») ; les mêmes listes que la série Algorithmes."),
 dict(p=P1, g='Fichier des individus', r=TCE, t='Algorithmes', m=[('82101744', 3), ('e5da67bb', 3)], ecrire=[],
  note="6 questions, les deux exemples d'algorithme du BO : filtrer avec ET, OU, NON (82101744 : compter, compléter la condition, lire ce que renvoie la fonction, 2-387) ; fréquence conditionnelle à partir de deux listes (e5da67bb, même progression, 2-388). Faire tourner, compléter, lire : une progression, on garde tout. À compléter : 82101744 v0, e5da67bb v0 (la case du nombre calculé)."),
 dict(p=P1, g=None, r=TCE, t='Bilan', m=[('82ffb442', 1), ('eb0dcd85', 1), ('89e928a4', 2), ('2405ca31', 1)],
  ecrire=[('M1', 1, ''), ('A1', 2, '')],
  note="5 de l'existant + 3 neufs → 8. Sans les modèles Python (règle du bilan) ; sans la carte."),
 # ── Partie 2 : fréquences conditionnelles et marginales ────────────────────────────────────
 dict(p=P2, g='Fréquences marginales et conditionnelles', r=FMC, t='Cours', m=[('0757d69d', 3)], ecrire=[
  ('C2', 1, "Carte « Fréquence marginale, fréquence conditionnelle » : fréquence marginale d'une modalité = son total (ligne ou colonne) ÷ effectif total ; fréquence conditionnelle de B parmi A = effectif de la case « A et B » ÷ effectif de A ; « parmi les A », « des A » : on divise par l'effectif de A ; la fréquence de B parmi A n'est pas celle de A parmi B ; un exemple chiffré sur le tableau de la carte C1 — 2-384"),
  ('C3', 2, "Vrai ou faux : « la fréquence des internes parmi les filles est égale à celle des filles parmi les internes » (faux) ; « les fréquences conditionnelles d'une même ligne, parmi les filles, ont pour somme 1 » (vrai) ; « une fréquence marginale se calcule en divisant le total d'une ligne par l'effectif total » (vrai) ; « 30 % des filles et 40 % des garçons sont internes, donc 70 % des élèves sont internes » (faux) ; « une fréquence conditionnelle est toujours plus petite que la fréquence marginale de la même modalité » (faux) (vrai/faux, 5 var.) — 2-384")],
  note="Carte + 5 questions : carte et vrai/faux neufs ; « marginale ou conditionnelle ? » de 1re G [1G] (« X % des élèves », « parmi les internes », « des filles sont internes », « des élèves sont des filles internes »)."),
 dict(p=P2, g='Fréquences marginales et conditionnelles', r=FMC, t='Méthodes', m=[('ba16b4f4', 2), ('d64946e4', 2)], ecrire=[
  ('M2', 2, "« Une phrase des médias : on divise par l'effectif de qui ? » : « 12 % des conducteurs contrôlés étaient alcoolisés » → les conducteurs contrôlés ; « parmi les blessés graves, 30 % n'avaient pas de ceinture » → les blessés graves ; « 45 % des internes sont des filles » → les internes ; « 8 % des élèves sont des filles internes » → tous les élèves ; « la moitié des garçons sont externes » → les garçons (pièges : la population citée en second, l'effectif total) (choix simple, 5 var.) — 2-385")],
  note="6 questions, sans calcul : choisir la bonne fraction, conditionnelle ou marginale (ba16b4f4, d64946e4, 2de) ; M2 neuf : traduire les formulations des médias, que le BO demande (« un travail sur la langue française »)."),
 dict(p=P2, g='Fréquences marginales et conditionnelles', r=FMC, t='Applications', m=[('62105594', 2), ('ed96107e', 2), ('b6ab5599', 1)], ecrire=[],
  note="5 questions : fréquence marginale en % et en fraction (62105594, 2-486) ; fréquence conditionnelle (ed96107e, 2-385) ; compléter un tableau croisé à partir de « 25 % des filles sont internes » (b6ab5599, une seule variation, 2-487)."),
 dict(p=P2, g='Fréquences marginales et conditionnelles', r=FMC, t='Problèmes', m=[], ecrire=[
  ('P1', 3, "« Un tableau croisé à partir d'un texte » : « un lycée de N élèves, p % de filles ; q % des filles et r % des garçons sont internes » : nombre de filles internes, nombre d'internes, part des filles parmi les internes (en %) ; même démarche pour un sondage (clients satisfaits selon le magasin) et un dépistage (personnes testées, malades, tests positifs, sans parler de probabilité) (saisie, 3 var., 3 erreurs prévues par case : q % de l'effectif total, p % + q %, fréquence lue à l'envers) — 2-487")],
  note="3 questions, toutes neuves : modéliser un texte par un tableau croisé (aucun problème de ce type en 2de hors probabilités : 23ceafb0, rangé au ch. 14, finit par une probabilité)."),
 dict(p=P2, g='Comparer deux groupes', r=TC, t='Cours', m=[('bb9b2cc5', 3)], ecrire=[],
  note="3 questions [1G] : comparer des proportions et non des effectifs (« 30 filles et 20 garçons à vélo », « p % des filles et q % des garçons »)."),
 dict(p=P2, g='Comparer deux groupes', r=TC, t='Méthodes', m=[('f60a9ce4', 3)], ecrire=[],
  note="3 questions [1G] : quelle fréquence comparer (cyclistes selon le sexe, malades selon la vaccination, emploi selon le diplôme), sans calcul."),
 dict(p=P2, g='Comparer deux groupes', r=TC, t='Problèmes', m=[('b08b60c8', 3), ('9bedbaf4', 1, [1, 2])], ecrire=[
  ('P2', 3, "« Lire une statistique dans les deux sens » : « 70 % des blessés graves portaient leur ceinture » ; le tableau croisé ceinture × blessure donné : part des blessés graves parmi les conducteurs avec ceinture, parmi ceux sans ceinture, puis conclure (choix : la ceinture protège / elle ne protège pas / on ne peut rien dire) ; même démarche pour un vaccin (« la plupart des malades étaient vaccinés ») et une alarme (saisie + choix, 3 var., 3 erreurs prévues par case de pourcentage : diviser par l'effectif de la colonne, par l'effectif total, comparer les effectifs) — 2-385")],
  note="7 questions : comparer deux groupes par des fréquences conditionnelles, en contexte (b08b60c8 [1G] : vaccination, diplôme, âge) ; à partir de deux diagrammes en barres d'effectifs (9bedbaf4 [1G] v1, v2) ; P2 neuf : le piège des médias, qui prépare les faux positifs du ch. 14."),
 dict(p=P2, g=None, r=TC, t='Bilan',
  m=[('0757d69d', 1), ('ba16b4f4', 1), ('d64946e4', 1), ('62105594', 1), ('ed96107e', 1), ('b6ab5599', 1), ('bb9b2cc5', 1), ('f60a9ce4', 1), ('b08b60c8', 1)],
  ecrire=[('C3', 1, ''), ('M2', 1, ''), ('P1', 1, ''), ('P2', 1, '')],
  note="9 de l'existant + 4 neufs → 13. Nœud commun lu en base : « fréquences marginales et conditionnelles » et « Tableaux croisés » → « Tableaux croisés »."),
]

# Préparation (section « Préparation » ; niveauxPreparation : ["6", "5"]) : modèles publiés du collège.
PREPARATION = [
 dict(titre='Fréquences et pourcentages (6e, 5e)', m=[('278487f5', 1), ('ade95ae4', 2), ('21ebfb57', 2, [0, 1, 2]), ('c382e240', 1, [3])],
  note="Carte + 5 questions : carte « exprimer une proportion en pourcentage » (6e) ; pourcentage d'une partie (5e) ; fréquence d'une modalité dans un tableau d'effectifs, en fraction, en décimal, en % (5e, v0 à v2) ; lire un tableau à double entrée (CM2-6e, v3). Aucun Cours de fréquence au collège hors probabilités."),
]

if __name__ == '__main__':
    tot = 0
    for s in S:
        q = sum(x[1] for x in s['m']) + sum(x[1] for x in s['ecrire'])
        tot += q
        print(f"{s['p'][:12]:12} · {s['g'] or '—':42} · {s['t']:12} · {q}")
    prep = sum(x[1] for p in PREPARATION for x in p['m'])
    neufs = sorted({e[0] for s in S for e in s['ecrire'] if e[2]})
    print('séries', len(S), '+', len(PREPARATION), '; items', tot, '+', prep, '; neufs', len(neufs), neufs)
