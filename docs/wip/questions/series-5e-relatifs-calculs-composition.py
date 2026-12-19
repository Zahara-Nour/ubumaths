# Découpage et composition des séries de « Calculer sous zéro : additionner et soustraire des relatifs » (5e)
# m = (id8, quantité[, variations retenues]) ; « ecrire » = modèles à écrire (id provisoire, quantité, texte) ;
# « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Lancer : python3 docs/wip/questions/series-5e-relatifs-calculs-composition.py [--html <sortie>] → totaux (et intro HTML).
import html
import sys

P1, P2 = 'Additionner et soustraire', 'Enchaîner les calculs'
G1, G2, G3, G4, G5, G6 = ('Additionner deux relatifs', 'Additionner plusieurs relatifs', 'Soustraire un relatif',
                          'Parenthèses et écriture simplifiée', 'Enchaîner additions et soustractions',
                          'Calculer des écarts et des variations')
S = [
 # ── Partie 1 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P1, g=G1, r='sommes', t='Cours', m=[], ecrire=[
  ('C1', 1, "Carte « Additionner deux nombres relatifs » : mêmes signes → on ajoute les distances à zéro et on garde le signe ((−3) + (−5) = −8) ; signes contraires → on soustrait les distances à zéro et on prend le signe de celui qui a la plus grande ((−7,5) + 3,2 = −4,3) ; deux opposés ont pour somme 0 — 5-018"),
  ('C2', 3, "Vrai ou faux, 4 var. : « la somme de deux nombres négatifs est négative » (vrai) ; « la somme d'un positif et d'un négatif est toujours négative » (faux) ; « $(-a) + b$ est du signe de celui des deux qui a la plus grande distance à zéro » (vrai, nombres tirés) ; « $(-a) + (-b) = a + b$ » (faux, nombres tirés) — 5-018")],
  note="1 carte + 3 questions : les deux règles (mêmes signes, signes contraires) et le piège « un négatif dans la somme rend tout négatif »."),
 dict(p=P1, g=G1, r='sommes', t='Méthodes', m=[('6e44d741', 3)], ecrire=[
  ('M1', 2, "« Pour calculer $(-7{,}5) + 3{,}2$, que fait-on ? » choix simple, 3 var. (signes contraires, le négatif plus loin de 0 ; signes contraires, le positif plus loin ; deux négatifs) : soustraire les distances à zéro et prendre le signe de celui qui a la plus grande (pièges : ajouter les distances et garder le signe − ; soustraire et prendre le signe + ; soustraire et prendre le signe du premier nombre), nombres tirés — 5-018"),
  ('M2', 1, "« Les étapes pour calculer $(-a) + b$ » : 3 étapes à ranger (comparer les distances à zéro ; soustraire la plus petite de la plus grande ; mettre le signe de celui qui a la plus grande distance), 2 var. (décimaux tirés) — 5-018")],
  note="6 questions sans calcul : trouver le signe d'abord (6e44d741, « déterminer le signe d'une somme » : c'est la première étape de la méthode, d'où sa place en Méthodes et non en Applications), puis choisir et ranger les gestes (M1, M2)."),
 dict(p=P1, g=G1, r='sommes', t='Applications', m=[('32469cec', 3), ('31144f5f', 1), ('3c0464a3', 1), ('b896b6ce', 1), ('347eb0d0', 1, [0]), ('5b53b1be', 1, [0])], ecrire=[
  ('A1', 2, "« Additionner deux décimaux relatifs », saisie, 3 var. : $(-a{,}b) + c{,}d$ ; $a{,}b + (-c{,}d)$ ; $(-a{,}b) + (-c{,}d)$ (décimaux à une ou deux décimales). Erreurs prévues : distances ajoutées au lieu de soustraites ; signe du mauvais nombre ; signe oublié ; virgules mal alignées (2,5 + 0,35 → 2,85 vs 2,6) — 5-018")],
  note="10 questions : sur la droite graduée (347eb0d0 v0, 5b53b1be v0), passer 0 (3c0464a3), deux négatifs, deux opposés, le cas général (32469cec), puis les décimaux (A1, qui manque : tout l'existant est en entiers ou en demis, le BO dit « décimaux relatifs »)."),
 dict(p=P1, g=G2, r='sommes', t='Méthodes', m=[], ecrire=[
  ('M3', 2, "« Pour calculer $(-7) + 4 + 7 + (-2)$, quel regroupement rend le calcul le plus simple ? » choix simple, 2 var. (deux opposés à repérer ; positifs d'un côté, négatifs de l'autre) : réponse = les deux opposés (ou les positifs entre eux et les négatifs entre eux) (pièges : de gauche à droite deux par deux ; les deux premiers ; les deux plus grands nombres), nombres tirés — 5-019")],
  note="2 questions : regrouper avant de calculer (opposés, puis positifs et négatifs)."),
 dict(p=P1, g=G2, r='sommes', t='Applications', m=[('b92b4b51', 2), ('d5d1f676', 2)], ecrire=[
  ('A2', 2, "« Additionner cinq relatifs en regroupant », saisie, 2 var. : cinq entiers relatifs (deux opposés parmi eux) ; cinq décimaux à une décimale. Erreurs prévues : un signe perdu (somme des distances) ; un terme oublié ; somme des positifs seule — 5-019")],
  note="6 questions : trois ou quatre termes, en entiers (b92b4b51) puis en décimaux (d5d1f676), puis cinq termes (A2, qui manque)."),
 dict(p=P1, g=G3, r='différences', t='Cours', m=[], ecrire=[
  ('C3', 1, "Carte « Soustraire un nombre relatif » : soustraire un nombre, c'est ajouter son opposé ; $a - b = a + (-b)$ ; $3 - 8 = 3 + (-8) = -5$ ; $(-2) - (-6) = (-2) + 6 = 4$ — 5-020"),
  ('C4', 3, "Vrai ou faux, 4 var. : « soustraire $-a$, c'est ajouter $a$ » (vrai) ; « $b - (-a) = b - a$ » (faux) ; « $a - b = b - a$ » (faux, nombres tirés) ; « $(-a) - b$ est négatif » (vrai, a et b positifs tirés) — 5-020")],
  note="1 carte + 3 questions : la règle « ajouter l'opposé » et ses deux pièges (le signe du nombre soustrait oublié, l'ordre)."),
 dict(p=P1, g=G3, r='différences', t='Méthodes', m=[], ecrire=[
  ('M4', 2, "« Pour calculer $(-4) - (-9)$, que fait-on d'abord ? » choix simple, 2 var. (soustraire un négatif ; soustraire un positif plus grand) : remplacer la soustraction par l'addition de l'opposé (pièges : soustraire les distances à zéro ; changer le signe du premier nombre ; enlever les parenthèses sans rien changer), nombres tirés — 5-020"),
  ('M5', 1, "« Les étapes pour calculer $a - b$ » : 3 étapes à ranger (écrire l'addition de l'opposé ; regarder les signes et comparer les distances à zéro ; calculer la somme), 2 var. — 5-020")],
  note="3 questions : transformer d'abord la soustraction, sans calculer."),
 dict(p=P1, g=G3, r='différences', t='Applications', m=[('1b866448', 2), ('1d41e370', 4), ('26cfe6ef', 1), ('347eb0d0', 1, [1, 2]), ('5b53b1be', 1, [1, 2])], ecrire=[
  ('A3', 2, "« Soustraire deux décimaux relatifs », saisie, 3 var. : $a{,}b - (-c{,}d)$ ; $(-a{,}b) - c{,}d$ ; $a{,}b - c{,}d$ avec $c{,}d > a{,}b$. Erreurs prévues : soustraction gardée sans changer le signe ($a{,}b - c{,}d$ au lieu de $a{,}b + c{,}d$) ; signe du résultat oublié ; opposé du résultat — 5-020")],
  note="11 questions : sur la droite graduée (347eb0d0, 5b53b1be v1-v2), passer sous 0 (26cfe6ef), réécrire en addition (1b866448), le cas général (1d41e370, toutes variations), puis les décimaux (A3, qui manque). 11 au lieu d'une dizaine : la soustraction est le gros morceau du chapitre."),
 dict(p=P1, g=None, r='Relatifs : calculs', t='Bilan', m=[('6e44d741', 1), ('32469cec', 2), ('b92b4b51', 1), ('d5d1f676', 1), ('1b866448', 1), ('1d41e370', 2)], ecrire=[
  ('C2', 1, ''), ('M1', 1, ''), ('A1', 1, ''), ('M3', 1, ''), ('C4', 1, ''), ('M4', 1, ''), ('A3', 1, '')],
  note="8 de l'existant + 7 neufs → 15 questions. Notion : nœud commun de « sommes » et « différences » = « Relatifs : calculs »."),
 # ── Partie 2 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P2, g=G4, r='sommes algébriques', t='Cours', m=[], ecrire=[
  ('C5', 1, "Carte « Parenthèses et écriture simplifiée » : les parenthèses sont indispensables quand deux signes se suivent ($5 + (-3)$) ; en tête de calcul, on peut écrire $-3 + 5$ ; écriture simplifiée : $5 + (-3) = 5 - 3$ et $5 - (-3) = 5 + 3$ ; $5 - 3 + 2$ se lit comme la somme $5 + (-3) + 2$ — 5-021, 5-022"),
  ('C6', 3, "Vrai ou faux, 4 var. : « dans $a + (-b)$, on peut enlever les parenthèses et écrire $a + -b$ » (faux) ; « $a - (-b) = a + b$ » (vrai) ; « $a + (-b) = a - b$ » (vrai) ; « dans $(-a) + b$, les parenthèses sont indispensables » (faux, nombres tirés) — 5-021")],
  note="1 carte + 3 questions : quand les parenthèses comptent, et les deux simplifications « +(−) » et « −(−) »."),
 dict(p=P2, g=G4, r='sommes algébriques', t='Méthodes', m=[], ecrire=[
  ('M6', 2, "« Pour écrire $7 - (-4) + (-2)$ sans parenthèses, que fait-on ? » choix simple, 2 var. : remplacer « $-(-4)$ » par « $+4$ » et « $+(-2)$ » par « $-2$ » (pièges : enlever les parenthèses en gardant les deux signes ; changer seulement le premier double signe ; tout écrire avec des +), nombres tirés — 5-022")],
  note="2 questions : la règle des doubles signes, sans calculer."),
 dict(p=P2, g=G4, r='sommes algébriques', t='Applications', m=[('7f9d7df5', 4), ('8c7942e4', 4)], ecrire=[
  ('A4', 2, "« Écrire une suite de calculs comme une somme de relatifs », saisie, 2 var. : $a - b + c - d$ → $a + (-b) + c + (-d)$ (entiers tirés) ; avec un premier terme négatif. Erreurs prévues : un signe − oublié ; le signe d'un terme positif changé ; le premier terme changé — 5-022")],
  note="10 questions : les parenthèses sont-elles indispensables (7f9d7df5, 4 des 6 variations tirées), simplifier les doubles signes (8c7942e4), puis le sens inverse (A4, qui manque : lire $5 - 3$ comme $5 + (-3)$ prépare l'enchaînement)."),
 dict(p=P2, g=G5, r='sommes algébriques', t='Méthodes', m=[], ecrire=[
  ('M7', 2, "« Dans $8 - 13 + 4 - 6$, quels sont les termes ? » choix simple, 2 var. : $8$, $-13$, $4$, $-6$ (pièges : $8$, $13$, $4$, $6$ ; $8$, $-13$, $-4$, $-6$ ; on ne peut pas le dire sans parenthèses), nombres tirés — 5-023"),
  ('M8', 1, "« Les étapes pour calculer $8 - 13 + 4 - 6$ » : 4 étapes à ranger (lire la somme $8 + (-13) + 4 + (-6)$ ; ajouter les termes positifs ; ajouter les termes négatifs ; additionner les deux résultats), 2 var. — 5-023")],
  note="3 questions : voir les termes avec leur signe, puis regrouper."),
 dict(p=P2, g=G5, r='sommes algébriques', t='Applications', m=[('abc5d417', 3)], ecrire=[
  ('A5', 3, "« Enchaîner additions et soustractions de décimaux relatifs », saisie, 3 var. : $a{,}b - c{,}d + f{,}g$ ; $-a{,}b + c - d{,}e$ ; avec une parenthèse $a - (-b{,}c) + d$ (décimaux tirés). Erreurs prévues : calcul de droite à gauche ; un signe perdu ; somme des distances à zéro — 5-023")],
  note="6 questions : quatre entiers relatifs (abc5d417, une seule variation), puis des décimaux (A5, qui manque)."),
 dict(p=P2, g=G6, r='Relatifs : calculs', t='Problèmes', m=[('469f1c9d', 4), ('0b491d0e', 3)], ecrire=[
  ('P1', 2, "« Problème : le solde d'un compte », saisie, 2 var. : solde de −a,b € ; dépense puis dépôt → nouveau solde ; « de combien a-t-il varié ? » (écart entre deux soldes dont un négatif). Erreurs prévues : signe du solde oublié ; dépense ajoutée ; écart = différence des distances à zéro — 5-024"),
  ('P2', 2, "« Problème : dates avant notre ère », saisie, 2 var. : né en −a, mort en −b → âge ; né en −a, mort en +b → âge (sans année 0, dit dans l'énoncé). Erreurs prévues : somme au lieu de différence (ou l'inverse) ; signe du résultat ; année 0 comptée — 5-024")],
  note="11 questions : température et altitude (469f1c9d, 4 variations), écarts de températures (0b491d0e), puis deux contextes qui manquent : l'argent (P1) et la frise du temps (P2, en lien avec le prolongement historique du BO)."),
 dict(p=P2, g=None, r='Relatifs : calculs', t='Bilan', m=[('7f9d7df5', 2), ('8c7942e4', 2), ('abc5d417', 2), ('469f1c9d', 1), ('0b491d0e', 1)], ecrire=[
  ('C6', 1, ''), ('M6', 1, ''), ('A4', 1, ''), ('M7', 1, ''), ('A5', 1, ''), ('P1', 1, '')],
  note="8 de l'existant + 6 neufs → 14 questions. Notion : nœud commun de « sommes algébriques » et « Relatifs : calculs » = « Relatifs : calculs »."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["6", "CM2"]).
PREPARATION = [
 dict(titre='Additionner et soustraire des décimaux en 6e', m=[('e5f7989a', 0), ('a8565b30', 2), ('b586bdf8', 2, [0, 1]), ('4b0b03b7', 2, [0, 1]), ('7d57fb3b', 1), ('6a16303a', 1), ('6661b9ae', 1)],
  note="9 questions + 1 carte : poser une addition ou une soustraction de décimaux (carte, vrai/faux), additionner, soustraire, et l'automatisme du BO « une addition à trou se complète par une soustraction » (6661b9ae, CM2). Les distances à zéro des relatifs sont des décimaux : c'est ce calcul qu'on refait."),
]

ECARTES = {
 '0a34e472, db4f1dde': "doublons de 347eb0d0 (mêmes calculs, ou droite graduée plus courte)",
 'fd2c3e4b, a7ba721b': "ajouter ou enlever 1 ou 2 à un négatif : couverts par 3c0464a3 et 26cfe6ef, qui passent 0",
 '7f9d7df5 : 4 sur 6': "la série en tire 4 parmi les 6 variations (toutes gardées)",
 '9f2b3bdf, a4b9d310, 003813b8, 50d4e1d8, bd299659, 0726bbf4, 92be516e': "modèles de 4e (niveau suivant) : enchaînements avec produits et quotients, ou doublons de modèles de 5e",
 'b586bdf8 v2, 4b0b03b7 v2': "Préparation : une question par idée",
}

# Modèles publiés à compléter d'erreurs prévues (question:specs, 2026-12-19) : cases à saisie sans erreur prévue.
SANS_ERREUR = {'0b491d0e': 'v0 à v2', '1b866448': 'v0 à v3', '26cfe6ef': 'v0', '31144f5f': 'v0',
               '347eb0d0': 'v0 à v2', '3c0464a3': 'v0', '469f1c9d': 'v0 à v3', '5b53b1be': 'v0 à v2',
               'abc5d417': 'v0', 'b896b6ce': 'v0, v1', 'd5d1f676': 'v0, v1', '6661b9ae (Préparation)': 'v0'}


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
    prep_c = sum(1 for p in PREPARATION for it in p['m'] if it[1] == 0)
    print(f'{len(S)} séries typées + {len(PREPARATION)} de Préparation ; {q} questions + {c} cartes dans le bloc ;'
          f' {len(a_ecrire())} modèles à écrire ; Préparation : {prep} questions + {prep_c} cartes')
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
                h.append(f'<li><code>{it[0]}</code> ' + ('carte' if it[1] == 0 else f'×{it[1]}') + f'{v}</li>')
            h.append(f'</ul><p><i>Recommandation :</i> {e(p["note"])}</p>')
        h.append('<h2>Écartés</h2><ul>' + ''.join(f'<li><code>{e(k)}</code> : {e(v)}</li>' for k, v in ECARTES.items()) + '</ul>')
        h.append('<h2>Erreurs prévues à ajouter (modèles publiés repris)</h2><ul>' + ''.join(f'<li><code>{k}</code> : {v}</li>' for k, v in SANS_ERREUR.items()) + '</ul>')
        open(sortie, 'w').write('\n'.join(h))
