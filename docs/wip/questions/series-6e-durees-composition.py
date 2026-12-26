# Découpage et composition des séries de « Organiser son temps : horaires et durées » (6e)
# m = (id8, quantité[, variations retenues, numérotées depuis 0]) ; « ecrire » = modèles à écrire ;
# « note » = recommandation ; dans les notes, les variations sont numérotées depuis 1, comme dans l'appli.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = bilan).
# Arbre (prod, 2026-12-15) : « Grandeurs et mesures › Durées » ; 6-156 et 6-159 sur « conversions » (04611ba1),
# 6-157, 6-158 et 6-206 sur « calcul de durées » (04cc82a4). Partie 1 → conversions ; partie 2 → calcul de durées.
# Ni démonstration, ni algorithme, ni approfondissement au BO de 6e (les calendriers sont une « mise en perspective
# historique », sans capacité).
# Les neufs évaluables (cartes exclues) entrent chacun une fois dans le bilan de leur partie.
P1, P2 = 'Convertir des durées', 'Calculer avec des durées'
CONV, CALC = 'conversions', 'calcul de durées'
S = [
 # ── Partie 1 : Convertir des durées ─────────────────────────────────────────────────────
 dict(p=P1, g='Unités de durée', r=CONV, t='Cours', m=[('fa2e1ec0', 1, [1])], ecrire=[
  "C1. Carte « Les unités de durée » : 1 min = 60 s ; 1 h = 60 min ; 1 j = 24 h ; 1 semaine = 7 j ; 1 an = 365 j, 366 les années bissextiles (une tous les 4 ans) ; 1 siècle = 100 ans ; 1 millénaire = 1 000 ans ; un quart d'heure = 15 min, une demi-heure = 30 min, trois quarts d'heure = 45 min ; les durées ne se comptent pas par 100 — 6-159",
  "C2. Vrai ou faux, 4 var. : « une année compte toujours 365 jours » (faux) ; « un siècle, c'est 100 ans » (vrai) ; « une heure, c'est 100 minutes » (faux) ; « trois quarts d'heure, c'est 45 minutes » (vrai) ×2 — 6-156"],
  note="1 carte + 3 questions : la carte n'existe pas ; « quelle unité complète 1 … = 60 minutes ? » (fa2e1ec0 v2, « À savoir » à choix, donc en Cours)."),
 dict(p=P1, g='Unités de durée', r=CONV, t='Applications', m=[('ffca5b4a', 3), ('fa2e1ec0', 2, [0, 2]), ('fc244fa1', 3)], ecrire=[],
  note="8 questions : siècles, millénaires, jours d'une année (ffca5b4a, ses 3 var.) ; 1 jour = ? h, quart et demi-heure en minutes (fa2e1ec0 v1, v3) ; jours et heures, semaines et jours, ans et mois (fc244fa1, 3 de ses 6 var.)."),
 dict(p=P1, g='Heures, minutes et secondes', r=CONV, t='Méthodes', m=[], ecrire=[
  "M1. « Pour convertir … en …, que fait-on ? » choix simple, 3 var. : h → min : × 60 (pièges : × 100 ; ÷ 60 ; × 10) ; min → s : × 60 (pièges : × 100 ; ÷ 60 ; + 60) ; min → h : ÷ 60 (pièges : ÷ 100 ; × 60 ; − 60) ×2 — 6-159",
  "M2. « Convertir n minutes (plus de 60) en heures et minutes : que fait-on ? » choix simple : chercher combien de fois 60 dans n ; le quotient donne les heures, le reste les minutes (pièges : diviser par 100 ; mettre une virgule, n ÷ 60 = 2,93 donc 2 h 93 min ; retirer 60 une seule fois), n tiré ×1 — 6-159"],
  note="3 questions : la démarche sans le calcul. M2 relie la conversion à la division euclidienne (ch. 4), comme le BO (numération sexagésimale)."),
 dict(p=P1, g='Heures, minutes et secondes', r=CONV, t='Applications', m=[('0d7faf05', 1), ('018c28a6', 1), ('b409c04c', 1), ('ebdc9d34', 1), ('ed61b1c5', 1), ('4c1139bc', 1), ('d48bdef9', 2)], ecrire=[],
  note="8 questions, du plus simple au plus long : h → min (0d7faf05), min → h (018c28a6), h min → min (b409c04c), min → h min (ebdc9d34), min → s (ed61b1c5), s → min (4c1139bc), puis avec h, min et s (d48bdef9, 2 de ses 4 var.)."),
 dict(p=P1, g='Heures décimales', r=CONV, t='Cours', m=[], ecrire=[
  "C3. Carte « Durées et nombres décimaux » : 0,5 h = 30 min ; 0,25 h = 15 min ; 0,75 h = 45 min ; 0,1 h = 6 min ; 1,5 h = 1 h 30 min, pas 1 h 50 min ; heures décimales → minutes : partie décimale × 60 ; minutes → heures décimales : ÷ 60 (1 h 45 min = 1,75 h) — 6-159",
  "C4. Vrai ou faux, 4 var. : « 1,5 h = 1 h 50 min » (faux) ; « 0,5 h = 30 min » (vrai) ; « 2 h 30 min = 2,30 h » (faux) ; « 0,1 h = 6 min » (vrai) ×2 — 6-159"],
  note="1 carte + 2 questions : l'erreur 1,5 h = 1 h 50 min est la plus fréquente du chapitre ; aucun Cours n'existe."),
 dict(p=P1, g='Heures décimales', r=CONV, t='Méthodes', m=[], ecrire=[
  "M3. « Convertir 2,4 h en heures et minutes : que fait-on ? » choix simple : 2 h, puis 0,4 × 60 min (pièges : 2 h 4 min ; 2 h 40 min, on recopie les chiffres ; 0,4 × 100 min), durée tirée ×1 — 6-159",
  "M4. « Écrire 1 h 45 min en heures, avec un nombre décimal : que fait-on ? » choix simple : 1 + 45 ÷ 60 (pièges : 1,45 h ; 1 + 45 ÷ 100 ; 1 + 60 ÷ 45), durée tirée ×1 — 6-159"],
  note="2 questions : les deux sens de la conversion, sans le calcul."),
 dict(p=P1, g='Heures décimales', r=CONV, t='Applications', m=[('65c32979', 1), ('35ce2472', 1), ('38ba3458', 1), ('311bf024', 2), ('ee8d7130', 2, [0, 1, 2]), ('fa2e1ec0', 1, [3])], ecrire=[],
  note="8 questions : heures décimales → minutes (65c32979, dixièmes ; 35ce2472, quarts) ; → heures et minutes (38ba3458 ; 311bf024, ses 2 var.) ; minutes → heures décimales (ee8d7130 v1 à v3) ; minutes → fraction ou décimal d'heure (fa2e1ec0 v4). Écartée : ee8d7130 v4 (minutes décimales en min et s), hors du cœur du point."),
 dict(p=P1, g=None, r=CONV, t='Bilan', m=[('ffca5b4a', 1), ('fa2e1ec0', 1, [0, 2]), ('fc244fa1', 1), ('ebdc9d34', 1), ('b409c04c', 1), ('d48bdef9', 1), ('38ba3458', 1), ('ee8d7130', 1, [0, 1, 2])], ecrire=[],
  note="8 de l'existant (une par sorte de conversion) + les 6 neufs évaluables de la partie (C2, C4, M1 à M4) → 14."),
 # ── Partie 2 : Calculer avec des durées ─────────────────────────────────────────────────
 dict(p=P2, g='Ajouter et soustraire des durées', r=CALC, t='Cours', m=[], ecrire=[
  "C5. Carte « Ajouter et soustraire des durées » : on ajoute les heures aux heures, les minutes aux minutes ; 60 min ou plus → 1 h de plus (1 h 40 min + 2 h 35 min = 3 h 75 min = 4 h 15 min) ; pour soustraire, si les minutes ne suffisent pas, on échange 1 h contre 60 min (5 h 10 min − 2 h 40 min = 4 h 70 min − 2 h 40 min = 2 h 30 min) ; jamais de retenue de 100 — 6-206",
  "C6. Vrai ou faux, 4 var. : « 2 h 50 min + 20 min = 2 h 70 min, c'est le résultat final » (faux) ; « 1 h 45 min + 1 h 45 min = 3 h 30 min » (vrai) ; « 3 h − 1 h 20 min = 1 h 40 min » (vrai) ; « 4 h 10 min − 1 h 30 min = 2 h 80 min » (faux), durées tirées ×2 — 6-206"],
  note="1 carte + 2 questions."),
 dict(p=P2, g='Ajouter et soustraire des durées', r=CALC, t='Méthodes', m=[], ecrire=[
  "M5. « On trouve 1 h 75 min. Que faire ? » choix simple : retirer 60 min et ajouter 1 h → 2 h 15 min (pièges : c'est fini ; 1 h 75 min = 2 h 75 min ; retirer 100 min), durée tirée ×1 — 6-206",
  "M6. « Calculer 5 h 10 min − 2 h 40 min : les minutes ne suffisent pas. Que faire ? » choix simple : échanger 1 h contre 60 min, 4 h 70 min − 2 h 40 min (pièges : faire 40 − 10 ; échanger 1 h contre 100 min ; écrire −30 min), durées tirées ×1 — 6-206"],
  note="2 questions : la retenue et l'échange, en base 60."),
 dict(p=P2, g='Ajouter et soustraire des durées', r=CALC, t='Applications', m=[('de806bd6', 1), ('7a1bce0f', 1), ('66348f97', 1), ('4e63215d', 2, [0, 2])], ecrire=[
  "A1. « Soustraire des durées », 3 var. : h min − min ; h min − h min avec échange d'une heure ; h − h min ; 2 cases (h, min), 3 erreurs prévues par case (retenue de 100 ; minutes soustraites à l'envers ; heure échangée non retirée) ×3 — 6-206"],
  note="8 questions : ajouter, de plus en plus difficile (de806bd6 : h min + min ; 7a1bce0f : minutes rondes ; 66348f97 : toutes minutes ; 4e63215d v1, v3 : avec les secondes) ; soustraire (A1). Aucun modèle publié ne soustrait deux durées (663fafd3 et 0bb7a4ca partent de deux horaires : groupe suivant)."),
 dict(p=P2, g='Horaires et durées', r=CALC, t='Cours', m=[], ecrire=[
  "C7. Carte « Horaire et durée » : un horaire dit quand (9 h 40), une durée combien de temps (1 h 35 min) ; fin = début + durée ; durée = fin − début ; début = fin − durée ; pour une durée, compter par bonds jusqu'à l'heure pile ; après minuit, on repart de 0 h ; frise — 6-157",
  "C8. Vrai ou faux, 4 var. : « de 9 h 40 à 11 h 15, il s'écoule 1 h 35 min » (vrai) ; « 14 h 30 est une durée » (faux) ; « de 23 h à 1 h, il s'écoule 22 h » (faux) ; « un film de 1 h 50 min qui commence à 20 h 30 finit à 22 h 20 » (vrai), horaires tirés ×2 — 6-157"],
  note="1 carte + 2 questions."),
 dict(p=P2, g='Horaires et durées', r=CALC, t='Méthodes', m=[], ecrire=[
  "M7. « On connaît … Que calcule-t-on pour trouver … ? » choix simple, 3 var. : début et durée → fin = début + durée ; début et fin → durée = fin − début ; fin et durée → début = fin − durée (pièges : les deux autres calculs, et début − fin) ×2 — 6-157",
  "M8. « Calculer la durée de 9 h 40 à 11 h 15 en comptant par bonds » : 4 étapes à ranger (de 9 h 40 à 10 h : 20 min ; de 10 h à 11 h : 1 h ; de 11 h à 11 h 15 : 15 min ; ajouter : 1 h 35 min), horaires tirés ×1 — 6-157"],
  note="3 questions : choisir l'opération, puis la démarche par bonds (frise)."),
 dict(p=P2, g='Horaires et durées', r=CALC, t='Applications', m=[('c98a5fc6', 4), ('663fafd3', 1), ('0bb7a4ca', 1)], ecrire=[],
  note="6 questions : horaire de fin, de début, durée après minuit, fin après minuit (c98a5fc6, ses 4 var.) ; durée d'un épisode, d'un film (663fafd3, 0bb7a4ca : réponse avec l'unité)."),
 dict(p=P2, g="Problèmes d'horaires et de durées", r=CALC, t='Problèmes', m=[('ee82f057', 3)], ecrire=[
  "P1. « Problème : le train et sa correspondance » : départ, premier trajet, attente, second trajet ; heure d'arrivée (2 cases) ; erreurs : l'attente oubliée ; minutes au-delà de 60 laissées ; l'heure de retenue oubliée — 6-158",
  "P2. « Problème : la nuit de sommeil » : coucher entre 20 h 30 et 22 h 45, lever entre 6 h et 7 h 45 ; durée (2 cases) ; erreurs : coucher − lever (21 h 45 − 7 h 10) ; 24 h oubliées ; minutes soustraites à l'envers — 6-158",
  "P3. « Problème : la matinée de cours » : début, n cours de 55 min et une récréation de 15 min ; heure de fin (2 cases) ; erreurs : récréation oubliée ; n × 55 min laissées en minutes ; retenue de 100 — 6-158",
  "P4. « Problème : le gâteau pour le goûter » : prêt à une heure donnée, préparation et cuisson données ; à quelle heure commencer ? (2 cases) ; erreurs : durées ajoutées au lieu de retirées ; une des deux durées oubliée ; échange de 100 min — 6-158"],
  note="7 questions : durée totale, arrivée avec un arrêt, durée d'un film (ee82f057, ses 3 var.) ; 4 problèmes neufs à plusieurs étapes (correspondance, nuit, emploi du temps, horaire de début)."),
 dict(p=P2, g=None, r=CALC, t='Bilan', m=[('66348f97', 1), ('4e63215d', 1, [0, 2]), ('c98a5fc6', 2), ('0bb7a4ca', 1), ('ee82f057', 1)], ecrire=[],
  note="6 de l'existant + les 11 neufs évaluables de la partie (C6, M5, M6, A1, C8, M7, M8, P1 à P4) → 17."),
]

PREPARATION = [
 dict(titre="Lire l'heure et calculer des durées au CM1 et au CM2", niveaux=['CM1', 'CM2'],
  m=[('16d78592', 1, [0]), ('35ba6a94', 1, [0]), ('9e655e1a', 1, [2]), ('f3f00294', 1, [1]), ('2fda6db8', 1, [1]), ('68134013', 1, [0])],
  note="6 questions : lire l'heure à la seconde (16d78592 v1, CM2) ; placer les aiguilles (35ba6a94 v1, CM2) ; heure de l'après-midi (9e655e1a v3, CM1) ; durée entre deux horloges (f3f00294 v2, CM1) ; secondes en minutes et secondes (2fda6db8 v2, CM2) ; heure d'arrivée (68134013 v1, CM1). Lire l'heure et placer les aiguilles sont des automatismes de 6e sans point de 6e : la Préparation les reprend."),
]

ERREURS_A_ECRIRE = {
 'ffca5b4a v1, v2, v3': "siècles → ans (× 10, × 1 000) ; millénaires → ans ou siècles (× 100, × 10 ou × 100) ; jours d'une année (365 ↔ 366, 2 × 366)",
 '0d7faf05, 018c28a6, b409c04c, ebdc9d34 (2 cases), ed61b1c5, 4c1139bc': "× 100 ou ÷ 100 au lieu de 60 ; heures recopiées sans conversion ; cases inversées",
 '65c32979, 35ce2472, 38ba3458 (2 cases), 311bf024 v1 (2 cases)': "chiffres après la virgule recopiés en minutes (2,3 h → 2 h 3 min ou 2 h 30 min) ; × 100",
 'de806bd6, 7a1bce0f, 66348f97 (2 cases chacun)': "minutes au-delà de 60 laissées ; heure de retenue oubliée ; retenue de 100",
 '663fafd3, 0bb7a4ca (réponse avec unité)': "fin − début en base 100 ; minutes soustraites à l'envers",
 'ee82f057 v1, v2, v3 (2 cases chacune)': "selon la variation : minutes non converties, arrêt ou publicités oubliés, base 100",
 'Préparation : 16d78592 v1 (3), 9e655e1a v3 (2), f3f00294 v2 (2), 2fda6db8 v2 (2), 68134013 v1 (2)': "aiguilles confondues ; heure du matin ; minutes non converties ; ÷ 100",
}

ECARTES = {
 '90aaf9dd, 2f3b42a3, 75956b22': "« Ajouter des durées » à réponse libre (« sous la forme que tu veux ») : doublent de806bd6, 7a1bce0f, 66348f97, qui demandent h et min",
 '5c5b5d76, 3e21300d': "doublent b409c04c et ebdc9d34 avec des minutes rondes (dizaines) ; on garde les minutes quelconques",
 'ee8d7130 v4': "minutes décimales → min et s : hors du cœur du point",
 'modèles de CE1, CE2 ; cdec9199, 57846784, 99f80f5e': "niveaux trop bas pour la Préparation, ou comparaison de durées déjà couverte",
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
