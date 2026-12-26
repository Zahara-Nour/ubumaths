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

1. On nage droit vers l'autre rive : $\vec{v}(0\,;1)$. Quelle est la durée de la traversée ? En quel point arrive-t-on ?
2. Quel cap faut-il prendre pour arriver juste en face de $O$ ? Quelle est alors la durée de la traversée ?
3. Parmi tous les caps possibles, lequel donne la traversée la plus rapide ? Justifier.
4. Après un orage, le courant est plus fort : $\vec{c}(1.25\,;0)$. On nage toujours à ~1~ m/s. On note ~d~ la dérive, c'est-à-dire l'abscisse du point d'arrivée, en mètres.
   a. Peut-on encore arriver juste en face de $O$ ?
   b. Exprimer ~d~ en fonction de ~a~ et ~b~. Comparer les dérives obtenues avec les caps $(0\,;1)$, $(-0.6\,;0.8)$, $(-0.8\,;0.6)$ et $(-0.96\,;0.28)$.
   c. On admet l'égalité suivante :

      $$(0.75b-a)^2+(0.75a+b)^2=1.25^2(a^2+b^2)$$

      En déduire que ~0.75b-a<=1.25~, puis la plus petite dérive possible.
