Hippocrate de Chios est un mathématicien grec du Vᵉ siècle av. J.-C. (ce n'est pas le médecin, qui porte le même nom). Il s'est intéressé à des surfaces en forme de croissant de lune, les **lunules**.

Le triangle $ABC$ est rectangle en $A$. On trace un demi-cercle de diamètre $[BC]$ du côté de $A$, et des demi-cercles de diamètres $[AB]$ et $[AC]$ à l'extérieur du triangle. Les deux lunules sont en orange.

```figure
fenetre: -2 ; 11.6 ; -1.2 ; 7.2
taille: moyenne
description: Un triangle ABC rectangle en A, en bleu. Le demi-cercle de diamètre BC est tracé du côté de A. Les demi-cercles de diamètres AB et AC sont tracés à l'extérieur du triangle. Entre chaque petit demi-cercle et le grand, une surface en forme de croissant est coloriée en orange.
---
A = point(3.6, 4.8, etiquette="aucune")
B = point(0, 0, etiquette="aucune")
C = point(10, 0, etiquette="aucune")
texte(3.35, 5.8, "A")
texte(-0.55, -0.55, "B")
texte(10.55, -0.55, "C")
I = point(1.8, 2.4, visible=faux)
J = point(6.8, 2.4, visible=faux)
K = point(5, 0, visible=faux)
petit = arc(A, I, B, couleur="orange", epaisseur=2)
moyen = arc(C, J, A, couleur="orange", epaisseur=2)
grand = arc(C, K, B, couleur="noir", epaisseur=2)
zone(A, petit, B, grand, remplissage="orange", opacite_fond=0.4)
zone(C, moyen, A, grand, remplissage="orange", opacite_fond=0.4)
polygone(A, B, C, couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
angle(B, A, C, marque="carre", couleur="bleu")
```

1. Un exemple. On prend $AB=6$ cm et $AC=8$ cm.
   a. Pourquoi le grand demi-cercle passe-t-il par le point $A$ ?
   b. Calculer $BC$.
2. Les aires, dans cet exemple. Donner les valeurs exactes, en cm².
   a. Calculer l'aire du triangle $ABC$, puis celle de chacun des trois demi-disques.
   b. Toute la figure est formée du triangle et des deux petits demi-disques. Que reste-t-il quand on lui retire le grand demi-disque ?
   c. En déduire l'aire totale des deux lunules. Que remarque-t-on ?
3. Le cas général. Les longueurs $AB$ et $AC$ sont maintenant quelconques.
   a. Montrer que l'aire d'un demi-disque construit sur un côté de longueur ~d~ est $\dfrac{\pi d^2}{8}$.
   b. Montrer que l'aire totale des deux lunules est égale à l'aire de $ABC$ augmentée de $\dfrac{\pi}{8}(AB^2+AC^2-BC^2)$.
   c. Conclure.
4. Les lunules du carré. On trace le cercle qui passe par les sommets d'un carré de côté ~s~, puis un demi-cercle à l'extérieur sur chaque côté.

   ```figure
   fenetre: -2.15 ; 2.15 ; -2.15 ; 2.15
   taille: petite
   description: Un carré bleu de côté s et le cercle qui passe par ses quatre sommets. À l'extérieur du carré, un demi-cercle est tracé sur chaque côté. Entre chaque demi-cercle et le cercle, une surface en forme de croissant est coloriée en orange.
   ---
   N1 = point(1, 1, visible=faux)
   N2 = point(-1, 1, visible=faux)
   N3 = point(-1, -1, visible=faux)
   N4 = point(1, -1, visible=faux)
   O = point(0, 0, visible=faux)
   T1 = point(0, 1, visible=faux)
   T2 = point(-1, 0, visible=faux)
   T3 = point(0, -1, visible=faux)
   T4 = point(1, 0, visible=faux)
   rond = cercle(O, passant=N1, couleur="noir", epaisseur=2)
   arc1 = arc(N1, T1, N2, couleur="orange", epaisseur=2)
   zone(N1, arc1, N2, rond, remplissage="orange", opacite_fond=0.4)
   arc2 = arc(N2, T2, N3, couleur="orange", epaisseur=2)
   zone(N2, arc2, N3, rond, remplissage="orange", opacite_fond=0.4)
   arc3 = arc(N3, T3, N4, couleur="orange", epaisseur=2)
   zone(N3, arc3, N4, rond, remplissage="orange", opacite_fond=0.4)
   arc4 = arc(N4, T4, N1, couleur="orange", epaisseur=2)
   zone(N4, arc4, N1, rond, remplissage="orange", opacite_fond=0.4)
   polygone(N1, N2, N3, N4, couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
   texte(0, -0.78, "s")
   texte(0.83, 0, "s")
   ```

   a. Exprimer la diagonale du carré en fonction de ~s~. Montrer que l'aire du disque est $\dfrac{\pi s^2}{2}$.
   b. Calculer l'aire totale des quatre demi-disques.
   c. En déduire l'aire totale des quatre lunules, puis l'aire d'une seule.
5. D'autres figures sur les côtés. On construit maintenant un triangle équilatéral sur chaque côté de $ABC$, à l'extérieur.
   a. Montrer qu'un triangle équilatéral de côté ~d~ a pour hauteur $\dfrac{d\sqrt{3}}{2}$ et pour aire $\dfrac{\sqrt{3}}{4}d^2$.
   b. Montrer que l'aire du triangle équilatéral construit sur $[BC]$ est la somme des aires des deux autres.
   c. On remplace les triangles équilatéraux par une autre figure. Son aire est $k\times d^2$, où ~d~ est la longueur du côté et ~k~ un nombre qui ne dépend pas du côté. Le résultat est-il encore vrai ?
