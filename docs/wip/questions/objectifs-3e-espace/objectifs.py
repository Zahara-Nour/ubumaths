# Étape 4 : écrit le fichier des objectifs depuis les paquets validés (journal) et les `id` des modèles neufs, et ôte
# du fichier des séries celles que les objectifs remplacent.
# Depuis la racine du worktree :
#   python3 docs/wip/questions/objectifs-3e-espace/objectifs.py scripts/objectifs/chapitres/3-espace.json
import glob, json, sys

REPRIS = {i[:8]: (i, t) for i, t in [
    ("33d2af21-b9ce-4b0c-bd6b-de0328f81e28", "Largeur de la section d'un cylindre parallèle à son axe"),
    ("3a22f8b7-639d-423c-b8f7-34857c11eb12", "Problème : l'eau monte dans le verre"),
    ("3d996f57-461a-42bf-9028-2c60bccd62fb", "Longueur d'un grand cercle"),
    ("48e489f0-3f06-4ea5-8517-fd9b2c79d403", "Distance du centre au plan d'une section de boule"),
    ("56ea5a2b-390d-4203-9fc8-209c266ea8ae", "Aire de la section d'un pavé"),
    ("5f965c4c-613b-4dfb-9996-55ddd19f68b1", "Problème : la surface de l'eau dans un bol"),
    ("6bcb3535-6632-4659-9a83-23a740b8e685", "Boule ou sphère ?"),
    ("6bffab1b-6107-4593-b15f-d3011c28276b", "Méthode : dimensions d'une section de pavé ou de cylindre"),
    ("7bb95104-9256-4bdb-a481-bdd2aae66a67", "Sections de solides"),
    ("85da741b-9366-47db-a680-7363af94424d", "Problème : combien de boules de glace ?"),
    ("87f79961-03c8-44af-98b5-438165d2f689", "Volume d'une boule"),
    ("936f5f36-fbf9-440e-be47-c38895b8ea88", "Volume d'une boule en litres ou en cm³"),
    ("bc10dc8d-fe4d-4fab-873e-98168d50f1ed", "Méthode : avant et après la formule du volume d'une boule"),
    ("cbf16d31-6d64-4750-8e72-1918ec82fc6c", "Méthode : le triangle rectangle d'une section de boule"),
    ("cd756e21-af71-4922-8106-8387658a45e1", "Grands cercles et diamètre d'une sphère"),
    ("d4ab52f9-7291-4433-93b0-842dfbba45ff", "Méthode : les étapes pour le rayon d'une section de boule"),
    ("e3cd2a18-23dd-4f5b-8286-094a9de9268c", "Problème : le rayon d'un parallèle terrestre"),
]}
# Séries en double : à faire confirmer par David à l'étape 5
SERIES = [dict(id=i, titre=t) for i, t in [
    ("5b7d276b-78b0-444c-869d-0b49446f6b1f", "3e · Sphère et boule · Applications"),
    ("a8a71209-56f1-49f9-ba08-3ca8d2d7aec5", "3e · Sections du pavé et du cylindre · Applications"),
    ("262d0a8e-7c6a-4d04-bfc0-9e5d465067de", "3e · Section d'une boule · Applications"),
    ("ece1bf3d-c9a4-46f1-882b-a2a24e60eb67", "3e · Section d'une boule · Problèmes"),
    ("7e1b88f9-5e92-4a74-98a6-e7018294e858", "3e · Volume d'une boule · Applications"),
    ("4bd117df-d278-44c1-975b-e5164ff7fa8b", "3e · Volume d'une boule · Problèmes"),
]]
# (énoncé, entraînement seulement, les deux paquets)
GROUPES = {
    "Reconnaître une sphère et une boule": [
        ("Distinguer une sphère d'une boule", "", "O1a O1b"),
        ("Dire si un point est sur une sphère, à l'intérieur ou à l'extérieur", "6bcb3535", "O2a O2b"),
        ("Reconnaître un rayon, un diamètre et un grand cercle d'une sphère", "cd756e21", "O3a O3b"),
        ("Calculer la longueur d'un grand cercle", "3d996f57", "O4a O4b"),
    ],
    "Couper un pavé droit ou un cylindre": [
        ("Reconnaître la forme de la section d'un pavé droit ou d'un cylindre", "7bb95104", "O5a O5b O5c"),
        ("Donner les dimensions de la section d'un pavé droit ou d'un cylindre", "7bb95104 6bffab1b", "O6a O6b O6c"),
        ("Calculer l'aire d'une section", "56ea5a2b", "O7a O7b O7c"),
        ("Calculer la largeur de la section d'un cylindre coupé parallèlement à son axe", "6bffab1b 33d2af21", "O8a O8b"),
    ],
    "Couper une boule": [
        ("Reconnaître la section d'une boule par un plan", "", "O9a O9b"),
        ("Calculer le rayon de la section d'une boule", "d4ab52f9 cbf16d31 7bb95104", "O10a O10b"),
        ("Calculer la distance entre le centre d'une boule et le plan qui la coupe", "cbf16d31 48e489f0", "O11a O11b"),
        ("Résoudre un problème avec la section d'une boule", "5f965c4c e3cd2a18", "O12a O12b O12c"),
    ],
    "Calculer le volume d'une boule": [
        ("Calculer le volume d'une boule", "bc10dc8d 87f79961", "O13a O13b"),
        ("Calculer le volume d'une demi-boule ou d'un solide qui en contient une", "bc10dc8d 87f79961", "O14a O14b"),
        ("Calculer un volume de boule en litres", "bc10dc8d 936f5f36", "O15a O15b"),
        ("Résoudre un problème avec le volume d'une boule", "85da741b 3a22f8b7 87f79961", "O16a O16b O16c"),
    ],
}
neufs = {}
for f in glob.glob("scripts/questions/3-objectifs-espace-*/*.json"):
    d = json.load(open(f))
    neufs[f.split("/")[-1].split("-")[0]] = (d["id"], d["title"])
tous, vus, objectifs = {**REPRIS, **neufs}, set(), []


def paquet(cles):
    vus.update(cles)
    return [dict(templateId=tous[k][0], modele=tous[k][1]) for k in cles]


for groupe, lignes in GROUPES.items():
    for content, seul, deux in lignes:
        objectifs.append(dict(content=content, group_name=groupe, entrainer=paquet(seul.split() + deux.split()),
                              tester=paquet(deux.split())))
assert len(neufs) == 37 and len(objectifs) == 16 and set(tous) == vus, set(tous) - vus
journal = " ".join(open("docs/archive/wip/objectifs-3e-espace-progress.md").read().split())
for n, o in enumerate(objectifs, 1):
    assert f"{n}. {o['content']} " in journal, o["content"]
    print(n, len(o["entrainer"]), len(o["tester"]), o["content"])
chapitre = dict(titre="Couper un solide : la sphère et les sections", id="6bb6a024-982b-4a1d-9e96-0790bbdb29e3")
json.dump(dict(modeleDeChapitre=chapitre, section="Les exercices", seriesRemplacees=SERIES, objectifs=objectifs),
          open(sys.argv[1], "w"), ensure_ascii=False, indent="\t")

fichier = "scripts/series/chapitres/3-espace.json"
series = json.load(open(fichier))
retirees = {s["id"] for s in SERIES}
for s in series["series"]:
    if s["id"] in retirees:
        for i in s["items"]:
            print("  ", s["title"], "|", i["modele"], "→", "objectifs" if i["templateId"][:8] in REPRIS else "⚠️ NULLE PART")
series["series"] = [s for s in series["series"] if s["id"] not in retirees]
json.dump(series, open(fichier, "w"), ensure_ascii=False, indent="\t")
