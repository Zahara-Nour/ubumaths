# Étape 4 : écrit le fichier des objectifs depuis les paquets validés (journal) et les `id` des modèles neufs.
# Depuis la racine du worktree :
#   python3 docs/wip/questions/objectifs-3e-racine-carree/objectifs.py scripts/objectifs/chapitres/3-racine-carree.json
import glob, json, sys

REPRIS = {i[:8]: (i, t) for i, t in [
    ("0e696da4-eb55-4a3a-9df2-84a853c59525", "Approcher une racine carrée par balayage"),
    ("3806ee3d-efc7-4f7d-ba23-966101aff103", "Résoudre x² = a"),
    ("3ba04fe9-6ebc-46fa-ba20-96254d15d742", "Méthode : les étapes pour résoudre une équation avec x²"),
    ("4aaa75c0-835b-43c4-bd19-19b03fba0fcd", "Calculer des images puis placer les points de la courbe"),
    ("4ce8eb3c-e00a-4a26-adf7-d4f215b8cc3b", "Boucle « répéter jusqu'à ce que »"),
    ("66a4eee1-eae2-4c5d-95bc-ccf1b131d04a", "Résoudre une équation x² = a : cas 2"),
    ("70449b92-5917-4aa1-97db-2ae9774ce8e7", "Problèmes avec la racine carrée"),
    ("88052bb9-4f38-475a-9bb6-9096a025d05c", "Problème : la chute d'un objet et le périmètre d'un carré"),
    ("8cb2cdfd-d905-4e37-bff4-cceeb774fdc9", "Résoudre x² = a graphiquement"),
    ("94cf0030-b3e1-49a0-ac69-67e36fb59f3c", "Se ramener à x² = a : cas 2"),
    ("9fa43ab4-12a1-49f4-8ecc-f44383c073c4", "Une droite et un cercle"),
    ("b14419e7-d24f-4e82-a564-a48723b2dd24", "Échelle contre un mur"),
    ("b66aef33-ebe4-4722-9b4f-149c6db18ebb", "Placer les points d'un tableau de valeurs"),
    ("bc48e3aa-b662-4c00-92cf-54f87ab390bd", "Résoudre une équation x² = a : cas 3"),
    ("c86cc8ab-5598-4623-88c2-7b29bb7afc58", "Valeurs approchées des solutions de x² = a sur la courbe"),
    ("ca10d441-b0c6-49eb-a79f-f76f4e71c80a", "Problème : Pythagore en situation"),
    ("d91dd44b-35cc-490d-9abb-1581ffd3b1c3", "Se ramener à x² = a : cas 1"),
    ("d9eb247d-70e3-49f2-b96a-1f5686cb7e66", "Agrandir une aire"),
    ("db6c7a1b-e395-4f5f-8007-60bf6d4fc343", "Résoudre une équation x² = a : cas 1"),
    ("ec7a6b9d-7d6b-4b98-9e44-e1fb02f82e7e", "Méthode : quel calcul donne la longueur ?"),
    ("ed48ea34-ea47-4292-a4d8-6ab31dd70676", "Méthode : résoudre x² = a avec la courbe"),
    ("ee0bb30c-5d44-4edb-9c64-6244751b0976", "Balayage : la condition d'arrêt de la boucle"),
    ("ee87b7b1-5c23-465d-b506-d00d18bfc96b", "Boucle « répéter jusqu'à » en blocs"),
    ("f398f591-9919-473e-bf25-01055a6b6138", "Méthode : par quoi commencer pour résoudre une équation avec x² ?"),
    ("f60a19d4-298c-4a78-847d-8506c4d9612e", "Cours : combien de solutions pour x² = a ?"),
]}
# Séries en double : à faire confirmer par David à l'étape 5
SERIES = [dict(id=i, titre=t) for i, t in [
    ("3daa40f6-2d78-45ed-b6a1-dead9f618598", "3e · Résoudre x² = a · Applications"),
    ("55a494f2-89b1-42d8-8115-88d2d1f3709b", "3e · Racine carrée en situation · Problèmes"),
    ("b7bf840a-b474-4f39-9b9d-30eb64a41258", "3e · La fonction carré · Applications"),
    ("be3305ea-abcb-4a00-b3c6-4879602ff1b5", "3e · Résoudre graphiquement · Applications"),
    ("9966a49c-649f-497a-aa36-c42587caaeab", "3e · Approcher une racine carrée · Algorithmes"),
]]
# (énoncé, entraînement seulement, les deux paquets)
GROUPES = {
    "Équation x² = a": [
        ("Donner le nombre de solutions d'une équation du type x² = a", "f60a19d4", "O1a"),
        ("Résoudre une équation du type x² = a", "", "db6c7a1b 66a4eee1 bc48e3aa"),
        ("Donner une valeur approchée des solutions d'une équation du type x² = a", "", "O3a"),
        ("Choisir la première étape pour résoudre une équation avec x²", "f398f591 3ba04fe9", "O4a O4b O4c"),
        ("Résoudre une équation qui se ramène à x² = a", "3806ee3d", "d91dd44b 94cf0030"),
    ],
    "Fonction carré": [
        ("Calculer l'image d'un nombre par la fonction carré", "", "O6a O6b"),
        ("Reconnaître la courbe de la fonction carré", "", "O7a"),
        ("Dire si un point est sur la courbe de la fonction carré", "", "O8a"),
        ("Placer des points de la courbe de la fonction carré", "b66aef33 4aaa75c0", "O9a"),
        ("Résoudre graphiquement une équation du type x² = a", "ed48ea34 8cb2cdfd", "O10a O10b c86cc8ab"),
    ],
    "Problèmes avec la racine carrée": [
        ("Choisir le calcul qui donne une longueur", "ec7a6b9d", "O11a O11b"),
        ("Calculer le côté d'un carré ou le rayon d'un disque dont on connaît l'aire", "70449b92", "O12a O12b"),
        ("Calculer une longueur dans un triangle rectangle", "b14419e7 ca10d441", "O13a O13b"),
        ("Utiliser une formule qui contient un carré", "", "O14a O14b"),
        ("Résoudre un problème en plusieurs étapes avec une racine carrée", "88052bb9 d9eb247d 9fa43ab4", "O15a O15b"),
    ],
    "Boucle « répéter jusqu'à ce que »": [
        ("Trouver le résultat d'un programme avec une boucle « répéter jusqu'à ce que »", "4ce8eb3c 0e696da4", "O16a O16b"),
        ("Trouver combien de fois une boucle « répéter jusqu'à ce que » est exécutée", "", "O17a"),
        ("Choisir la condition d'arrêt d'une boucle", "ee0bb30c", "O18a"),
        ("Écrire un programme avec une boucle « répéter jusqu'à ce que »", "ee87b7b1", "O19a O19b"),
    ],
}
neufs = {}
for f in glob.glob("scripts/questions/3e-objectifs-racine-carree-*/*.json"):
    d = json.load(open(f))
    neufs[f.split("/")[-1].split("-")[0]] = (d["id"], d["title"])
tous, vus, objectifs = {**REPRIS, **neufs}, set(), []


def paquet(cles):
    vus.update(cles)
    return [dict(templateId=tous[k][0], modele=tous[k][1]) for k in cles]


for groupe, lignes in GROUPES.items():
    for content, seul, deux in lignes:
        objectifs.append(dict(content=content, group_name=groupe,
                              entrainer=paquet(seul.split() + deux.split()), tester=paquet(deux.split())))
assert len(neufs) == 28 and len(objectifs) == 19 and set(tous) == vus, set(tous) - vus
journal = open("docs/wip/objectifs-3e-racine-carree-progress.md").read()
for n, o in enumerate(objectifs, 1):
    assert f"{n}. {o['content']}\n" in journal, o["content"]
    print(n, len(o["entrainer"]), len(o["tester"]), o["content"])
json.dump(dict(modeleDeChapitre=dict(titre="Résoudre x² = a : racine carrée et fonction carré",
                                     id="4cdc72a5-0938-48ea-93f0-d570232dfb8b"),
               section="Les exercices", seriesRemplacees=SERIES, objectifs=objectifs),
          open(sys.argv[1], "w"), ensure_ascii=False, indent="\t")
