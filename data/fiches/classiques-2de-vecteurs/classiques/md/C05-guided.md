Une rivière a deux rives parallèles, distantes de ~40~ m. Partout, le courant avance à ~0.6~ m/s. On part d'un point $O$ et on veut traverser à la nage. Dans une eau sans courant, on nage à ~1~ m/s.

Ce modèle est très simplifié : une vraie rivière est dangereuse, il ne faut pas essayer.

On choisit un repère orthonormé d'origine $O$, d'unité ~1~ m. L'axe des abscisses suit la rive de départ, dans le sens du courant. Les points de l'autre rive ont pour ordonnée ~40~.

```figure
fenetre: -10 ; 50 ; -7 ; 47
taille: moyenne
description: Une rivière vue de dessus, entre deux rives parallèles et horizontales, distantes de 40 m. Le point de départ O est sur la rive du bas. Des flèches bleues montrent le courant, vers la droite.
---
polygone(point(-10, 0, visible=faux), point(50, 0, visible=faux), point(50, 40, visible=faux), point(-10, 40, visible=faux), couleur="cyan", epaisseur=0, remplissage="cyan", opacite_fond=0.15)
segment(point(-10, 0, visible=faux), point(50, 0, visible=faux), couleur="noir", epaisseur=2)
segment(point(-10, 40, visible=faux), point(50, 40, visible=faux), couleur="noir", epaisseur=2)
vecteur(point(-5, 28, visible=faux), point(4, 28, visible=faux), couleur="bleu", epaisseur=2)
vecteur(point(20, 28, visible=faux), point(29, 28, visible=faux), couleur="bleu", epaisseur=2)
vecteur(point(8, 12, visible=faux), point(17, 12, visible=faux), couleur="bleu", epaisseur=2)
vecteur(point(42, 20, visible=faux), point(42, 39.4, visible=faux), couleur="gris")
vecteur(point(42, 20, visible=faux), point(42, 0.6, visible=faux), couleur="gris")
texte(40.5, 20, "40 m", ancre="droite")
texte(20, 20, "courant", couleur="bleu")
texte(20, -4, "rive de départ")
texte(20, 43.5, "autre rive")
O = point(0, 0, couleur="noir", etiquette="bas")
```

**Le principe.** En une seconde, deux déplacements s'enchaînent : la nage déplace d'un vecteur $\vec{v}(a\,;b)$, et le courant déplace d'un vecteur $\vec{c}(0.6\,;0)$. Vu de la rive, le déplacement en une seconde est donc le vecteur somme $\vec{w}=\vec{v}+\vec{c}$. Les normes de ces vecteurs sont les vitesses, en m/s. Le **cap**, c'est-à-dire la direction dans laquelle on nage, est donné par $\vec{v}$. Comme on nage à ~1~ m/s vers l'autre rive, deux relations sont vraies : ~a^2+b^2=1~ et ~b>0~.

1. On nage droit vers l'autre rive : $\vec{v}(0\,;1)$.
   a. Construire $\vec{w}$ sur une figure, avec ~5~ cm pour ~1~ m/s. Calculer ses coordonnées, puis sa norme, arrondie au centième.
   b. De combien l'ordonnée augmente-t-elle chaque seconde ? En déduire la durée de la traversée, puis les coordonnées du point d'arrivée. De combien de mètres a-t-on dérivé ?
   c. Calculer la distance parcourue par rapport à la rive, arrondie au dixième.
2. On veut arriver juste en face de $O$.
   a. Quelle doit être l'abscisse de $\vec{w}$ ? En déduire ~a~, puis ~b~. Construire $\vec{w}$.
   b. Calculer la durée de la traversée.
   c. De quel angle le cap s'écarte-t-il de la perpendiculaire à la rive ? Arrondir au degré.
3. On nage avec un cap quelconque $\vec{v}(a\,;b)$.
   a. Montrer que la durée de la traversée est $\dfrac{40}{b}$ secondes.
   b. Montrer que ~b<=1~. Quel cap donne la traversée la plus rapide ? Le chemin le plus court est-il le plus rapide ?
4. Après un orage, le courant est plus fort : $\vec{c}(1.25\,;0)$. On nage toujours à ~1~ m/s.
   a. Montrer qu'il est impossible d'arriver juste en face de $O$.
   b. On note ~d~ la dérive, c'est-à-dire l'abscisse du point d'arrivée, en mètres. Montrer que $d=\dfrac{40(a+1.25)}{b}$.
   c. Calculer ~d~ pour les caps $(0\,;1)$, $(-0.6\,;0.8)$, $(-0.8\,;0.6)$ et $(-0.96\,;0.28)$. Lequel donne la plus petite dérive ?
5. On garde le courant de ~1.25~ m/s. On veut montrer qu'aucun cap ne fait mieux que ~30~ m.
   a. Développer ~(0.75b-a)^2+(0.75a+b)^2~. En utilisant ~a^2+b^2=1~, montrer que cette somme vaut toujours ~1.5625~, c'est-à-dire ~1.25^2~.
   b. En déduire que ~(0.75b-a)^2<=1.25^2~, puis que ~0.75b-a<=1.25~.
   c. En déduire que ~a+1.25>=0.75b~, puis que ~d>=30~. Conclure.
