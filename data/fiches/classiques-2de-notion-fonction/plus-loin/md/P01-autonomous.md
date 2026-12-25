Quand un vélo avance, quel chemin suit un point du pneu ? Ce n'est ni une droite ni un cercle : c'est une courbe appelée **cycloïde**.

Une roue de rayon ~1~ roule vers la droite sur l'axe des abscisses d'un repère orthonormé d'origine ~O~. On note ~C~ son centre et ~M~ un point fixé sur son bord. Au départ, ~M~ touche le sol en ~O~. On note ~a~ l'angle, en degrés, dont la roue a tourné depuis le départ. Elle tourne dans le sens des aiguilles d'une montre.

**Rouler sans glisser.** En tournant, la roue déroule son bord sur le sol, comme un ruban. La distance parcourue sur le sol est donc égale à la longueur de l'arc déroulé. *Exemples.* Un tour complet déroule tout le cercle : la roue avance de $2\pi$. Un quart de tour la fait avancer de $\dfrac{2\pi}{4}=\dfrac{\pi}{2}\approx1.57$. Dans le cas général, la longueur de l'arc est proportionnelle à l'angle. Pour un angle ~a~, la roue avance de $2\pi\times\dfrac{a}{360}=\dfrac{\pi a}{180}$. Le centre reste toujours juste au-dessus du point de contact avec le sol.

**Décrire une courbe par deux fonctions.** Pour chaque angle ~a~, le point ~M~ a une abscisse $x(a)$ et une ordonnée $y(a)$. Ce sont deux fonctions de la même variable ~a~. La courbe est formée de tous les points $M(x(a)\,;y(a))$. Le nombre ~a~ sert à calculer la position, mais on ne le lit pas sur les axes. *Exemple, avec une autre courbe.* On choisit ~x=2a~ et ~y=a+1~. Pour ~a=0~, ~a=1~ et ~a=2~, on obtient les points $(0\,;1)$, $(2\,;2)$ et $(4\,;3)$. Ils sont alignés.

1. Les formules. Sur la figure, ~0<a<90~. Le point ~I~ est le point de contact avec le sol. Le point ~H~ est sur le segment $[CI]$, et le triangle ~CHM~ est rectangle en ~H~. L'arc déroulé et la distance parcourue sont en trait épais orange.

   ```figure
   fenetre: -0.5 ; 2.4 ; -0.35 ; 2.25
   taille: grande
   axes: oui
   graduations: non
   description: Une roue posée sur l'axe des abscisses, son centre C, le point de contact I et un point M du bord, en bas à gauche. Le triangle CHM est rectangle en H, sur le segment CI ; l'angle en C est noté a. L'arc de M à I et le segment de O à I sont de la même couleur.
   ---
   C = point(\pi/3, 1, couleur="noir", etiquette="haut-droite")
   I = point(\pi/3, 0, couleur="noir", etiquette="bas")
   M = point(\pi/3 - sin(60), 1 - cos(60), couleur="rouge", etiquette="gauche")
   H = point(\pi/3, 1 - cos(60), couleur="noir", etiquette="droite")
   cercle(C, rayon=1, couleur="bleu", epaisseur=2)
   segment(C, I, couleur="noir")
   segment(C, M, couleur="noir")
   segment(M, H, couleur="noir", trait="pointilles")
   angle(M, H, C, marque="carre", couleur="noir")
   angle(M, C, I, couleur="noir")
   texte(0.9, 0.75, "a", couleur="noir")
   arc(M, C, I, couleur="orange", epaisseur=4)
   segment(point(0, 0, visible=faux), I, couleur="orange", epaisseur=4)
   ```

   a. Donner les coordonnées de ~C~ pour un angle ~a~ quelconque. En déduire, sans trigonométrie, les coordonnées de ~M~ pour ~a=0~, ~a=90~ et ~a=180~.
   b. On suppose ~0<a<90~. Exprimer $x(a)$ et $y(a)$ à l'aide de ~a~, de $\sin a$ et de $\cos a$.
   c. On suppose ~90<a<180~. Exprimer $x(a)$ et $y(a)$ à l'aide de ~a~, de $\sin(180-a)$ et de $\cos(180-a)$.
2. Une arche entière.
   a. On rappelle que $\sin30^\circ=\cos60^\circ=\dfrac{1}{2}$ et $\cos30^\circ=\sin60^\circ=\dfrac{\sqrt{3}}{2}$. Calculer les coordonnées exactes de ~M~ pour ~a=30~, ~a=60~, ~a=120~ et ~a=150~. Les arrondir au centième.
   b. En passant le film du mouvement à l'envers, on voit la même arche. On admet donc qu'elle est symétrique par rapport à la droite verticale qui passe par $(\pi\,;0)$. Les positions pour ~a~ et pour ~360-a~ ont la même ordonnée, et leurs abscisses ont pour somme $2\pi$. Placer les treize positions de ~M~, de $30^\circ$ en $30^\circ$, puis tracer l'arche (unité : ~2~ cm).
3. Longueur et aire d'une arche.

   **Un outil nouveau : tous les angles.** Le sinus et le cosinus existent aussi pour un angle de plus de $90^\circ$ : on les définit en Première, et Python les connaît. *Exemple.* Le sinus de $180^\circ$ vaut ~0~ et son cosinus vaut ~-1~. On admet qu'avec eux, les formules de la question 1) b) sont vraies pour tous les angles.

   **En Python.** Les fonctions `sin` et `cos` n'attendent pas des degrés. Elles attendent la longueur de l'arc sur un cercle de rayon ~1~, c'est-à-dire $\dfrac{\pi a}{180}$. La fonction `radians` calcule ce nombre. *Exemple.* `radians(180)` vaut environ ~3.14~, et `sin(radians(30))` vaut environ ~0.5~.

   **La méthode.** On partage le tour en ~n~ angles égaux et on relie les positions de ~M~ par des segments. Quand l'angle passe de ~a~ à ~b~, on additionne la longueur du segment et l'aire du trapèze situé entre ce segment et le sol. Ce trapèze a deux côtés verticaux, de longueurs $y(a)$ et $y(b)$. Son aire est le produit de sa largeur par la moyenne de ces deux longueurs. Au début et à la fin de l'arche, c'est un triangle, mais le même calcul convient.

   a. Écrire une fonction `arche(n)` qui affiche la longueur totale, puis l'aire totale. L'exécuter pour ~n=12~, ~n=100~ et ~n=1000~.
   b. Comparer la longueur au diamètre de la roue, et l'aire à celle du disque. Quelles conjectures peut-on faire ?
   c. Une roue de vélo a un rayon de ~35~ cm : toutes les longueurs sont multipliées par ~35~. On admet la conjecture sur la longueur. Le vélo avance de ~10~ km. Quelle distance un point du pneu parcourt-il ?
4. Le train qui recule. Une roue de train, de rayon ~1~, roule sans glisser sur un rail. Elle a un rebord qui descend plus bas que le rail. Soit ~N~ un point de ce rebord, situé sur la demi-droite $[CM)$, à la distance ~1.2~ de ~C~.
   a. Donner les coordonnées de ~N~ au départ, puis exprimer ses coordonnées à l'aide de ~a~ lorsque ~0<a<90~.
   b. Étudier les positions de ~N~ pour ~a=0~, ~a=30~ et ~a=60~. Expliquer la phrase : « Dans un train qui avance, il y a toujours des points qui reculent. »
