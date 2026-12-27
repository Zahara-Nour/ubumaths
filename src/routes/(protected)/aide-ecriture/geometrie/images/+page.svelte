<script lang="ts">
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import DslDemo from '../DslDemo.svelte';

	const freePositionDsl = `A = point(-3, -1, couleur="bleu")
B = point(3, -1, couleur="bleu")
C = point(0, 3, couleur="bleu")
segment(A, B)
segment(B, C)
segment(C, A)
image("/game/monsters/dragon_tete.png", -0.5, 1.5, largeur=3)`;

	const anchoredDsl = `A = point(0, 0, couleur="rouge")
B = point(4, 2, couleur="bleu")
segment(A, B)
d = distance(A, B)
texte(2, 1.5, "AB = {d:.2f}")
image("/game/monsters/griffon_tete.png", A, largeur=2, dx=0.5, dy=0.5)
image("/game/monsters/lion_tete.png", B, largeur=2, dx=0.5, dy=0.5)`;

	const withHeightDsl = `A = point(-4, -2, couleur="bleu")
B = point(4, -2, couleur="bleu")
C = point(4, 3, couleur="bleu")
D = point(-4, 3, couleur="bleu")
segment(A, B)
segment(B, C)
segment(C, D)
segment(D, A)
image("/game/monsters/hydre_tete.png", 0, 0.5, largeur=7, hauteur=4)`;

	const draggableDsl = `image("/game/monsters/cyclope_tete.png", -1.5, 2.5, largeur=3)
image("/game/monsters/jaguar_tete.png", 2.5, 2.5, largeur=3)
A = point(0, -2, couleur="rouge")
texte(A, "Déplacez les images !", dx=0.5, dy=0.5)`;

	const constructionDsl = `O = point(0, 0, couleur="bleu")
r = slider(min=1, max=5, valeur=3, pas=0.5)
c = cercle(O, rayon=r, couleur="gris", trait="tirets")
P = point_sur(c, 45, couleur="rouge")
image("/game/monsters/aigle_tete.png", P, largeur=1.5, dx=-0.7, dy=0.3)
texte(P, "P", dx=0.5, dy=-0.5)`;

	const fondDsl = `image("/game/monsters/hydre_tete.png", 0, 0, largeur=10, hauteur=6, couche="fond")
A = point(-3, -1, couleur="rouge")
B = point(3, 1, couleur="rouge")
segment(A, B, couleur="jaune", epaisseur=3)
d = distance(A, B)
texte(0, 0.5, "{d:.2f}", couleur="jaune")
C = point(0, 3, couleur="vert")
segment(A, C, couleur="jaune", epaisseur=3)
segment(B, C, couleur="jaune", epaisseur=3)`;

	const twoPointDsl = `A = point(-3, -2, couleur="bleu")
B = point(3, 2, couleur="bleu")
image("/game/monsters/dragon_tete.png", A, B)
segment(A, B, couleur="gris", trait="tirets")
texte(-4, 3, "Déplacez A et B !")`;

	const rotationDsl = `A = point(2, -1, couleur="vert")
B = point(4, 1, couleur="vert")
rect = polygone(A, point(B.x, A.y), B, point(A.x, B.y), couleur="vert")
img = image("/game/monsters/griffon_tete.png", A, B)
O = point(0, 0, couleur="bleu")
r1 = rotation(centre=O, angle=45)
transforme(r1, img)
transforme(r1, rect)
r2 = rotation(centre=O, angle=90)
transforme(r2, img)
transforme(r2, rect)
r3 = rotation(centre=O, angle=135)
transforme(r3, img)
transforme(r3, rect)
r4 = rotation(centre=O, angle=180)
transforme(r4, img)
transforme(r4, rect)
r5 = rotation(centre=O, angle=225)
transforme(r5, img)
transforme(r5, rect)
r6 = rotation(centre=O, angle=270)
transforme(r6, img)
transforme(r6, rect)
r7 = rotation(centre=O, angle=315)
transforme(r7, img)
transforme(r7, rect)
cercle(O, rayon=3, couleur="gris", trait="tirets")`;

	const rotationAnchoredDsl = `A = point(3, 0, couleur="rouge")
img = image("/game/monsters/lion_tete.png", A, largeur=2, dx=-1, dy=-1)
O = point(0, 0, couleur="bleu")
r1 = rotation(centre=O, angle=45)
transforme(r1, img)
r2 = rotation(centre=O, angle=90)
transforme(r2, img)
r3 = rotation(centre=O, angle=135)
transforme(r3, img)
r4 = rotation(centre=O, angle=180)
transforme(r4, img)
r5 = rotation(centre=O, angle=225)
transforme(r5, img)
r6 = rotation(centre=O, angle=270)
transforme(r6, img)
r7 = rotation(centre=O, angle=315)
transforme(r7, img)
cercle(O, rayon=3, couleur="gris", trait="tirets")`;

	const rotationFreeDsl = `img = image("/game/monsters/cobra_tete.png", 3, 0, largeur=2, hauteur=2)
O = point(0, 0, couleur="bleu")
r1 = rotation(centre=O, angle=45)
transforme(r1, img)
r2 = rotation(centre=O, angle=90)
transforme(r2, img)
r3 = rotation(centre=O, angle=135)
transforme(r3, img)
r4 = rotation(centre=O, angle=180)
transforme(r4, img)
r5 = rotation(centre=O, angle=225)
transforme(r5, img)
r6 = rotation(centre=O, angle=270)
transforme(r6, img)
r7 = rotation(centre=O, angle=315)
transforme(r7, img)
cercle(O, rayon=3, couleur="gris", trait="tirets")`;

	// ── Translation ──────────────────────────────────────────

	const translation2PointDsl = `A = point(-4, -1, couleur="bleu")
B = point(-1, 1, couleur="bleu")
img = image("/game/monsters/griffon_tete.png", A, B)
U = point(0, 0, couleur="vert")
V = point(3, 2, couleur="vert")
v = vecteur(U, V, couleur="vert")
t = translation(vecteur=v)
img2 = transforme(t, img)`;

	const translationAnchoredDsl = `A = point(-3, 0, couleur="rouge")
img = image("/game/monsters/lion_tete.png", A, largeur=2, dx=-1, dy=-1)
U = point(0, 0, couleur="vert")
V = point(4, 1, couleur="vert")
v = vecteur(U, V, couleur="vert")
t = translation(vecteur=v)
img2 = transforme(t, img)`;

	const translationFreeDsl = `img = image("/game/monsters/cobra_tete.png", -3, 0, largeur=2, hauteur=2)
U = point(0, 0, couleur="vert")
V = point(4, 1, couleur="vert")
v = vecteur(U, V, couleur="vert")
t = translation(vecteur=v)
img2 = transforme(t, img)`;

	// ── Symetrie centrale ────────────────────────────────────

	const symCentrale2PointDsl = `A = point(-4, -1, couleur="bleu")
B = point(-1, 1, couleur="bleu")
img = image("/game/monsters/dragon_tete.png", A, B)
O = point(0, 0, couleur="rouge")
s = symetrie(centre=O)
img2 = transforme(s, img)
segment(A, O, couleur="gris", trait="tirets")`;

	const symCentraleAnchoredDsl = `A = point(-3, 1, couleur="rouge")
img = image("/game/monsters/griffon_tete.png", A, largeur=2, dx=-1, dy=-1)
O = point(0, 0, couleur="bleu")
s = symetrie(centre=O)
img2 = transforme(s, img)
segment(A, O, couleur="gris", trait="tirets")`;

	const symCentraleFreeDsl = `img = image("/game/monsters/lion_tete.png", -3, 1, largeur=2, hauteur=2)
O = point(0, 0, couleur="bleu")
s = symetrie(centre=O)
img2 = transforme(s, img)`;

	// ── Homothetie ───────────────────────────────────────────

	const homothetie2PointDsl = `A = point(-3, -1, couleur="bleu")
B = point(-1, 1, couleur="bleu")
img = image("/game/monsters/cobra_tete.png", A, B)
O = point(0, 0, couleur="rouge")
h = homothetie(centre=O, rapport=1.5)
img2 = transforme(h, img)
segment(O, A, couleur="gris", trait="tirets")`;

	const homothetieAnchoredDsl = `A = point(1, 1, couleur="rouge")
img = image("/game/monsters/lion_tete.png", A, largeur=1.5, dx=-0.75, dy=-0.75)
O = point(0, 0, couleur="bleu")
h = homothetie(centre=O, rapport=2)
img2 = transforme(h, img)
segment(O, A, couleur="gris", trait="tirets")`;

	const homothetieFreeDsl = `img = image("/game/monsters/dragon_tete.png", 1, 1, largeur=1.5, hauteur=1.5)
O = point(0, 0, couleur="bleu")
h = homothetie(centre=O, rapport=2)
img2 = transforme(h, img)`;

	const symetrie2PointDsl = `A = point(-4, -1, couleur="bleu")
B = point(-1, 1, couleur="bleu")
img = image("/game/monsters/cobra_tete.png", A, B)
P1 = point(0, -3, couleur="rouge")
P2 = point(0, 3, couleur="rouge")
d = droite(P1, P2, couleur="gris", trait="tirets")
s = symetrie(axe=d)
img2 = transforme(s, img)`;

	const symetrieAnchoredDsl = `A = point(-3, 0, couleur="rouge")
img = image("/game/monsters/lion_tete.png", A, largeur=2, dx=-1, dy=-1)
P1 = point(0, -3, couleur="rouge")
P2 = point(0, 3, couleur="rouge")
d = droite(P1, P2, couleur="gris", trait="tirets")
s = symetrie(axe=d)
img2 = transforme(s, img)`;

	const symetrieFreeDsl = `img = image("/game/monsters/dragon_tete.png", -3, 0, largeur=2, hauteur=2)
P1 = point(0, -3, couleur="rouge")
P2 = point(0, 3, couleur="rouge")
d = droite(P1, P2, couleur="gris", trait="tirets")
s = symetrie(axe=d)
img2 = transforme(s, img)`;
</script>

<svelte:head>
	<title>Geometry Demo — Images</title>
</svelte:head>

<div class="container mx-auto max-w-6xl space-y-10 p-4">
	<div>
		<BackLink href="/aide-ecriture/geometrie" label="Retour à la géométrie" />
		<h1 class="mt-2 text-2xl font-bold">Images dans les figures</h1>
		<p class="text-muted-foreground">
			Placement d'images sur les figures géométriques avec image(). Position libre ou ancrée à un
			point, avec largeur et hauteur configurables.
		</p>
	</div>

	<DslDemo
		dsl={freePositionDsl}
		title="Image en position libre"
		description="image(url, x, y, largeur=W) place une image centrée aux coordonnées (x, y) avec une largeur en unités mathématiques."
		width={600}
		height={400}
	/>

	<DslDemo
		dsl={anchoredDsl}
		title="Images ancrées à des points"
		description="image(url, point, largeur=W, dx=D, dy=E) ancre l'image à un point. L'image suit le point quand on le déplace."
		width={600}
		height={400}
	/>

	<DslDemo
		dsl={withHeightDsl}
		title="Largeur et hauteur explicites"
		description="Avec largeur et hauteur, l'image occupe exactement le rectangle spécifié. Sans hauteur, le ratio naturel est préservé."
		width={600}
		height={400}
	/>

	<DslDemo
		dsl={draggableDsl}
		title="Images déplaçables"
		description="Les images en position libre sont déplaçables à la souris, comme les éléments texte."
		width={600}
		height={400}
	/>

	<DslDemo
		dsl={constructionDsl}
		title="Image sur un point contraint"
		description="L'image suit un point_sur(cercle). Combinez avec un slider pour varier le rayon du cercle."
		width={600}
		height={400}
	/>

	<DslDemo
		dsl={fondDsl}
		title="Image de fond (couche=&quot;fond&quot;)"
		description="Avec couche=&quot;fond&quot;, l'image est rendue derrière toutes les constructions géométriques. Idéal pour les supports visuels."
		width={600}
		height={400}
	/>

	<DslDemo
		dsl={twoPointDsl}
		title="Image entre 2 points"
		description="image(&quot;url&quot;, A, B) remplit le rectangle défini par les deux points. L'image se redimensionne quand les points bougent."
		width={600}
		height={400}
	/>

	<h2 class="mt-8 text-xl font-bold">Rotation</h2>

	<DslDemo
		dsl={rotationDsl}
		title="Rotation — image 2 points"
		description="Image définie par 2 coins draggables. Les rotations préservent les dimensions et l'orientation visuelle."
		width={600}
		height={400}
	/>

	<DslDemo
		dsl={rotationAnchoredDsl}
		title="Rotation — image ancrée"
		description="Image ancrée au point A avec offset de centrage. Le point A tourne sur le cercle, l'image suit et tourne visuellement."
		width={600}
		height={400}
	/>

	<DslDemo
		dsl={rotationFreeDsl}
		title="Rotation — image libre"
		description="Image en position libre (x, y). Le centre de l'image est transformé et l'image tourne visuellement."
		width={600}
		height={400}
	/>

	<h2 class="mt-8 text-xl font-bold">Translation</h2>

	<DslDemo
		dsl={translation2PointDsl}
		title="Translation — image 2 points"
		description="Les deux coins sont translatés par le vecteur. Déplacez U ou V pour changer le vecteur."
		width={600}
		height={400}
	/>

	<DslDemo
		dsl={translationAnchoredDsl}
		title="Translation — image ancrée"
		description="L'image ancrée au point A est translatée. Déplacez A ou le vecteur."
		width={600}
		height={400}
	/>

	<DslDemo
		dsl={translationFreeDsl}
		title="Translation — image libre"
		description="L'image libre est translatée. Déplacez l'image ou le vecteur."
		width={600}
		height={400}
	/>

	<h2 class="mt-8 text-xl font-bold">Symétrie centrale</h2>

	<DslDemo
		dsl={symCentrale2PointDsl}
		title="Symétrie centrale — image 2 points"
		description="Les deux coins sont réfléchis par rapport au centre O. Équivalent à une rotation de 180°."
		width={600}
		height={400}
	/>

	<DslDemo
		dsl={symCentraleAnchoredDsl}
		title="Symétrie centrale — image ancrée"
		description="L'image ancrée est réfléchie par rapport à O. Déplacez A ou O."
		width={600}
		height={400}
	/>

	<DslDemo
		dsl={symCentraleFreeDsl}
		title="Symétrie centrale — image libre"
		description="L'image libre est réfléchie par rapport à O."
		width={600}
		height={400}
	/>

	<h2 class="mt-8 text-xl font-bold">Homothétie</h2>

	<DslDemo
		dsl={homothetie2PointDsl}
		title="Homothétie — image 2 points"
		description="Les deux coins sont dilatés par rapport à O avec rapport 1.5. L'image grandit et s'éloigne."
		width={600}
		height={400}
	/>

	<DslDemo
		dsl={homothetieAnchoredDsl}
		title="Homothétie — image ancrée"
		description="L'homothétie de rapport 2 déplace l'ancrage et double les dimensions de l'image."
		width={600}
		height={400}
	/>

	<DslDemo
		dsl={homothetieFreeDsl}
		title="Homothétie — image libre"
		description="L'image libre est agrandie par rapport à O avec rapport 2."
		width={600}
		height={400}
	/>

	<h2 class="mt-8 text-xl font-bold">Symétrie axiale</h2>

	<DslDemo
		dsl={symetrie2PointDsl}
		title="Symétrie axiale — image 2 points"
		description="Les deux coins A et B sont réfléchis par la symétrie. Déplacez A, B ou l'axe pour voir la mise à jour réactive."
		width={600}
		height={400}
	/>

	<DslDemo
		dsl={symetrieAnchoredDsl}
		title="Symétrie axiale — image ancrée"
		description="L'image ancrée au point A est réfléchie. Déplacez A ou l'axe pour vérifier la réactivité."
		width={600}
		height={400}
	/>

	<DslDemo
		dsl={symetrieFreeDsl}
		title="Symétrie axiale — image libre"
		description="L'image en position libre est réfléchie. Déplacez l'image ou l'axe."
		width={600}
		height={400}
	/>
</div>
