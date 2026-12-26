Le physicien George Gamow a raconté ce problème dans un livre de 1947. Un vieux parchemin indique où se trouve un trésor, sur une île :

> Partir du puits. Marcher jusqu'au chêne en comptant ses pas. Au chêne, tourner d'un quart de tour à droite, faire le même nombre de pas, puis planter un piquet. Revenir au puits. Marcher jusqu'au pin en comptant ses pas. Au pin, tourner d'un quart de tour à gauche, faire le même nombre de pas, puis planter un second piquet. Le trésor est au milieu des deux piquets.

Sur l'île, le chêne et le pin sont toujours là, mais le puits a disparu. Peut-on encore trouver le trésor ?

On choisit un repère orthonormé où une unité représente ~10~ pas. Le chêne est en $A(0\,;0)$ et le pin en $B(10\,;0)$. On note $G$ le puits, $M$ le piquet planté près du chêne, $N$ le piquet planté près du pin et $T$ le trésor. La figure montre une position possible du puits.

```figure
fenetre: -2 ; 12 ; -5 ; 2
taille: moyenne
axes: oui
grille: 1
graduations: 2
description: Un repère orthonormé. Le chêne est au point A(0 ; 0), le pin au point B(10 ; 0). Le puits G est dessiné en (2 ; -4).
---
A = point(0, 0, couleur="noir", etiquette="haut-gauche")
B = point(10, 0, couleur="noir", etiquette="haut-droite")
G = point(2, -4, couleur="bleu", etiquette="droite")
texte(0.4, 0.9, "chêne", ancre="gauche")
texte(9.6, 0.9, "pin", ancre="droite")
texte(3, -4, "(puits)", ancre="gauche", couleur="bleu")
```

**Un outil : le quart de tour d'un vecteur.** Le vecteur $\vec{u}(3\,;1)$ avance de ~3~ vers la droite et de ~1~ vers le haut. On le fait tourner d'un quart de tour à gauche : les ~3~ unités vers la droite deviennent ~3~ unités vers le haut, et l'unité vers le haut devient une unité vers la gauche. On obtient le vecteur de coordonnées $(-1\,;3)$. À droite, on obtient l'opposé, $(1\,;-3)$.

```figure
fenetre: -2 ; 6 ; -3.5 ; 4
taille: moyenne
grille: 1
description: Trois vecteurs de même origine : u de coordonnées (3 ; 1), en bleu ; son quart de tour à gauche (-1 ; 3), en orange ; son quart de tour à droite (1 ; -3), en rouge. Deux angles droits sont marqués.
---
segment(point(0, 0, visible=faux), point(3, 0, visible=faux), couleur="bleu", trait="tirets")
segment(point(3, 0, visible=faux), point(3, 1, visible=faux), couleur="bleu", trait="tirets")
segment(point(0, 0, visible=faux), point(0, 3, visible=faux), couleur="orange", trait="tirets")
segment(point(0, 3, visible=faux), point(-1, 3, visible=faux), couleur="orange", trait="tirets")
angle(point(3, 1, visible=faux), point(0, 0, visible=faux), point(-1, 3, visible=faux), marque="carre", couleur="gris")
angle(point(3, 1, visible=faux), point(0, 0, visible=faux), point(1, -3, visible=faux), marque="carre", couleur="gris")
vecteur(point(0, 0, visible=faux), point(3, 1, visible=faux), couleur="bleu", epaisseur=2)
vecteur(point(0, 0, visible=faux), point(-1, 3, visible=faux), couleur="orange", epaisseur=2)
vecteur(point(0, 0, visible=faux), point(1, -3, visible=faux), couleur="rouge", epaisseur=2)
texte(3.25, 1.05, "u⃗ (3 ; 1)", ancre="gauche", couleur="bleu")
texte(-1.15, 3.3, "à gauche : (-1 ; 3)", ancre="gauche", couleur="orange")
texte(1.25, -2.9, "à droite : (1 ; -3)", ancre="gauche", couleur="rouge")
texte(1.6, -0.3, "3", couleur="bleu")
texte(3.25, 0.4, "1", couleur="bleu")
texte(0.25, 2.2, "3", couleur="orange")
texte(-0.5, 2.68, "1", couleur="orange")
```

Plus généralement, à partir d'un vecteur de coordonnées $(a\,;b)$ :

- un quart de tour à **gauche** donne $(-b\,;a)$ ;
- un quart de tour à **droite** donne $(b\,;-a)$.

La norme ne change pas : c'est toujours $\sqrt{a^2+b^2}$.

1. Un essai. On suppose que le puits est en $G(2\,;-4)$.
   a. Calculer les coordonnées de $\overrightarrow{GA}$. Le vecteur $\overrightarrow{AM}$ est le quart de tour à droite de $\overrightarrow{GA}$. En déduire les coordonnées de $\overrightarrow{AM}$, puis celles de $M$.
   b. Calculer les coordonnées de $\overrightarrow{GB}$. Le vecteur $\overrightarrow{BN}$ est le quart de tour à gauche de $\overrightarrow{GB}$. En déduire les coordonnées de $\overrightarrow{BN}$, puis celles de $N$.
   c. Calculer les coordonnées de $T$. Faire une figure.
2. Un autre essai. On suppose que le puits est en $G(6\,;2)$. Calculer les coordonnées de $M$, de $N$, puis de $T$. Que remarque-t-on ?
3. Le cas général. Le puits est en $G(x\,;y)$.
   a. Montrer que $M$ a pour coordonnées $(-y\,;x)$.
   b. Montrer que $N$ a pour coordonnées $(10+y\,;10-x)$.
   c. Calculer les coordonnées de $T$. Peut-on trouver le trésor sans connaître le puits ? Décrire un trajet qui part du chêne et mène au trésor.
4. Le triangle $ATB$.
   a. Calculer $AT^2$, $BT^2$ et $AB^2$. Quelle est la nature du triangle $ATB$ ?
   b. À combien de pas du chêne se trouve le trésor ? Arrondir à l'unité.
5. Des erreurs de lecture. Le puits est toujours en $G(x\,;y)$.
   a. On échange droite et gauche : quart de tour à gauche au chêne, à droite au pin. Calculer les coordonnées de $M$, de $N$, puis du milieu $T'$ de $[MN]$. Ce point dépend-il du puits ?
   b. On tourne deux fois à droite, au chêne et au pin. Calculer les coordonnées du milieu de $[MN]$. Peut-on encore trouver ce point sans connaître le puits ?
   c. On ne sait plus si l'on a échangé droite et gauche. À combien d'endroits faut-il creuser, au plus ?
