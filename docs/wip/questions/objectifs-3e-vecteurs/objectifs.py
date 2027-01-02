# Étape 4 : écrit le fichier des objectifs depuis les paquets validés (journal) et les `id` des modèles neufs, et ôte
# du fichier des séries celles que les objectifs remplacent.
# Depuis la racine du worktree :
#   python3 docs/wip/questions/objectifs-3e-vecteurs/objectifs.py scripts/objectifs/chapitres/3-vecteurs.json
import glob, json, sys

REPRIS = {i[:8]: (i, t) for i, t in [
    ("0150ef82-b5bf-4a87-8fa9-8144e4f3e284", "Effet d'une translation"),
    ("0b5e8250-a628-4565-97d0-deff65683c16", "Problème : translations dans un pavage"),
    ("1191f8d2-cba4-4dc0-accd-1d797842fac6", "Compléter une relation de Chasles"),
    ("21a47698-f798-4443-ab12-3648255fd401", "Placer un point défini par une égalité de vecteurs : cas 1"),
    ("35f4b5cb-42a2-4b99-bc94-782509b72ca1", "Méthode : démontrer avec des vecteurs égaux"),
    ("5cc5aa3b-18a0-4ecb-8af1-31c0cd85b129", "Méthode : reconnaître une translation"),
    ("787cc937-5bc7-435f-9a63-7d4d0f102ea1", "Somme de deux vecteurs"),
    ("8042b194-215d-409f-9368-837d50ffbb4a", "Reconnaître des vecteurs égaux sur une figure : cas 2"),
    ("89f3b8dd-9c38-4625-8b17-642b251be170", "Méthode : relation de Chasles, quelle écriture ?"),
    ("8b30506f-59b5-4113-9863-879b8f18d678", "Angle image par une translation"),
    ("900581a8-d0c4-4201-872f-77f536c9cde6", "Placer un point défini par une égalité de vecteurs : cas 2"),
    ("9373d0ae-152a-457d-a00a-91f50b52c8d1", "Image d'un point par deux translations à la suite"),
    ("a24bb462-c1e6-4c65-aed2-c781300ed8bb", "Méthode : translation, quelle démarche ?"),
    ("ac665f1e-7fcc-43ce-874f-deab4af6782b", "Problème : un courant qui déplace les bateaux"),
    ("b6f715bb-9dea-4b4f-ae79-94488e3251cc", "Méthode : construire la somme de deux vecteurs"),
    ("c06a09ce-30ed-489d-80ba-2ef973e6486f", "Rayon, périmètre et aire de l'image par une translation"),
    ("c30aba98-455d-47ba-9d7a-dcd875cb29a7", "Image d'un point par une translation dans un repère"),
    ("c6109b7d-6611-4856-9b76-1900b46a3575", "Reconnaître des vecteurs égaux sur une figure : cas 1"),
    ("c8306505-e030-4d65-8a56-3271669f28b5", "Translation et parallélogramme"),
    ("cfa9e691-1114-4a4d-a5b9-2b40c9eb35cf", "Problème : deux déplacements à la suite"),
    ("d157dfb2-3666-484d-93f9-9fe46a0e2fcf", "Relation de Chasles"),
    ("e7ef2835-a2c6-4666-b288-a56c2570e7a5", "Ce que conserve une translation"),
    ("f824c16e-372e-4a7e-aa3d-2c310e7244a1", "Simplifier une somme avec la relation de Chasles : cas 1"),
    ("fd7b5085-dee4-4169-b672-cab56779f27d", "Placer un point défini par une égalité de vecteurs"),
    ("ff3bd841-6d22-40f6-a4e3-4ddc7e017905", "Vecteurs égaux, opposés, nul"),
]}
# Séries en double : à faire confirmer par David à l'étape 5
SERIES = [dict(id=i, titre=t) for i, t in [
    ("012bdcb4-ac26-42a4-a25d-c990b5c99a85", "3e · Translation · Applications"),
    ("a33f90bc-7d9a-41cf-9ab3-fa5345f36658", "3e · Translation · Problèmes"),
    ("bf0f9ef8-a359-4b5d-9ace-6eb5913272d1", "3e · Vecteurs égaux, opposés, nul · Applications"),
    ("5a2502e8-8f3d-4458-b696-b8844d509112", "3e · Somme de deux vecteurs · Applications"),
    ("8870c581-895c-4001-b562-1fc265145c8e", "3e · Somme de deux vecteurs · Problèmes"),
    ("6d865638-e17f-4434-a1ae-e3ced69294fa", "3e · Relation de Chasles · Applications"),
]]
# (énoncé, entraînement seulement, les deux paquets)
GROUPES = {
    "Utiliser une translation": [
        ("Construire l'image d'un point par une translation", "a24bb462", "O1a O1b"),
        ("Construire l'image d'une figure par une translation", "0150ef82", "O2a O2b"),
        ("Calculer les coordonnées de l'image d'un point par une translation", "", "c30aba98 O3a"),
        ("Trouver une longueur, un angle ou une aire grâce à une translation", "e7ef2835 8b30506f c06a09ce", "O4a O4b O4c"),
        ("Reconnaître un parallélogramme à partir d'une translation", "c8306505", "O5a O5b"),
    ],
    "Reconnaître et utiliser des vecteurs égaux": [
        ("Reconnaître des vecteurs égaux sur une figure", "ff3bd841", "c6109b7d 8042b194"),
        ("Reconnaître des vecteurs opposés sur une figure", "ff3bd841", "O7a O7b"),
        ("Placer un point défini par une égalité de vecteurs", "fd7b5085", "21a47698 900581a8"),
        ("Passer d'une égalité de vecteurs à un parallélogramme, et inversement", "35f4b5cb ff3bd841", "O9a O9b"),
        ("Traduire « I est le milieu de [AB] » par une égalité de vecteurs", "35f4b5cb", "O10a"),
    ],
    "Ajouter des vecteurs": [
        ("Trouver l'image d'un point par deux translations à la suite", "787cc937 9373d0ae", "O11a O11b"),
        ("Construire la somme de deux vecteurs", "b6f715bb 787cc937", "O12a O12b O12c"),
        ("Trouver sur une figure un vecteur égal à une somme", "787cc937", "O13a O13b"),
        ("Simplifier une somme de vecteurs avec la relation de Chasles", "89f3b8dd d157dfb2", "f824c16e O14a O14b"),
        ("Compléter une égalité avec la relation de Chasles", "89f3b8dd", "1191f8d2 O15a"),
    ],
    "Résoudre un problème avec des translations ou des vecteurs": [
        ("Trouver l'image d'un motif dans une frise ou un pavage", "c8306505", "0b5e8250 O16a"),
        ("Trouver la translation qui transforme un motif en un autre", "5cc5aa3b", "O17a O17b"),
        ("Remplacer plusieurs déplacements par un seul, ou trouver celui qui ramène au départ", "cfa9e691", "O18a O18b"),
        ("Calculer la distance entre le départ et l'arrivée après deux déplacements", "cfa9e691", "O19a O19b"),
        ("Prouver avec des vecteurs qu'un quadrilatère est un parallélogramme ou qu'un point est un milieu", "35f4b5cb",
         "O20a O20b"),
    ],
}
# « M'entraîner » seulement, après les autres : le problème des bateaux (3), les étapes d'une preuve à ranger (20)
FIN_ENTRAINER = {"Calculer les coordonnées de l'image d'un point par une translation": ["ac665f1e"],
                 "Prouver avec des vecteurs qu'un quadrilatère est un parallélogramme ou qu'un point est un milieu": ["O20c"]}
neufs = {}
for f in glob.glob("scripts/questions/3e-objectifs-vecteurs-*/*.json"):
    d = json.load(open(f))
    neufs[f.split("/")[-1].split("-")[0]] = (d["id"], d["title"])
tous, vus, objectifs = {**REPRIS, **neufs}, set(), []


def paquet(cles):
    vus.update(cles)
    return [dict(templateId=tous[k][0], modele=tous[k][1]) for k in cles]


for groupe, lignes in GROUPES.items():
    for content, seul, deux in lignes:
        objectifs.append(dict(content=content, group_name=groupe,
                              entrainer=paquet(seul.split() + deux.split() + FIN_ENTRAINER.get(content, [])),
                              tester=paquet(deux.split())))
assert len(neufs) == 35 and len(objectifs) == 20 and set(tous) == vus, set(tous) - vus
journal = " ".join(open("docs/archive/wip/objectifs-3e-vecteurs-progress.md").read().split())
for n, o in enumerate(objectifs, 1):
    assert f"{n}. {o['content']} " in journal, o["content"]
    print(n, len(o["entrainer"]), len(o["tester"]), o["content"])
chapitre = dict(titre="Décrire un glissement : translations et vecteurs", id="8a50c265-45bf-4a78-830b-c321b00a7e70")
json.dump(dict(modeleDeChapitre=chapitre, section="Les exercices", seriesRemplacees=SERIES, objectifs=objectifs),
          open(sys.argv[1], "w"), ensure_ascii=False, indent="\t")

fichier = "scripts/series/chapitres/3-vecteurs.json"
series = json.load(open(fichier))
retirees = {s["id"] for s in SERIES}
gardes = {i["templateId"] for s in series["series"] if s["id"] not in retirees for i in s["items"]}
for s in series["series"]:
    if s["id"] in retirees:
        for i in s["items"]:
            ou = "objectifs" if i["templateId"][:8] in REPRIS else "séries gardées" if i["templateId"] in gardes else "⚠️ NULLE PART"
            print("  ", s["title"], "|", i["modele"], "→", ou)
series["series"] = [s for s in series["series"] if s["id"] not in retirees]
json.dump(series, open(fichier, "w"), ensure_ascii=False, indent="\t")
