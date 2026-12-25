On connaît le cosinus de $\dfrac{\pi}{3}$ et celui de $\dfrac{\pi}{4}$. Peut-on en déduire celui de leur somme, $\dfrac{7\pi}{12}$ ? Les formules démontrées ici, étudiées après la 1re, répondent à cette question.

Soit ~a~ et ~b~ deux réels, $M$ et $N$ leurs images sur le cercle trigonométrique de centre $O$. On note $I(1\,;0)$.

```figure
fenetre: -1.45 ; 4.9 ; -1.35 ; 1.4
taille: grande
description: Deux cercles trigonométriques côte à côte. À gauche, les points M et N, images de a et de b, et la corde [MN]. À droite, la même corde après la rotation : elle joint I et le point M', image de a − b.
---
O = point(0, 0, etiquette="bas-gauche")
I = point(1, 0, etiquette="bas-droite")
M = point(-0.5885, 0.8085, etiquette="haut-gauche")
N = point(0.6967, 0.7174, etiquette="haut-droite")
cercle(O, 1, couleur="noir")
segment(point(-1.3, 0, visible=faux), point(1.4, 0, visible=faux), couleur="gris")
segment(point(0, -1.25, visible=faux), point(0, 1.25, visible=faux), couleur="gris")
segment(O, M, couleur="noir")
segment(O, N, couleur="noir")
segment(M, N, couleur="orange", epaisseur=2)
arc(O, rayon=0.5, debut=0, fin=45.837, couleur="bleu")
arc(O, rayon=0.25, debut=0, fin=126.051, couleur="vert")
texte(0.62, 0.24, "b", couleur="bleu")
texte(0.17, 0.46, "a", couleur="vert")
O2 = point(3.3, 0, visible=faux)
I2 = point(4.3, 0, etiquette="aucune")
M2 = point(3.47, 0.9854, etiquette="aucune")
cercle(O2, 1, couleur="noir")
segment(point(2, 0, visible=faux), point(4.7, 0, visible=faux), couleur="gris")
segment(point(3.3, -1.25, visible=faux), point(3.3, 1.25, visible=faux), couleur="gris")
segment(O2, M2, couleur="noir")
segment(M2, I2, couleur="orange", epaisseur=2)
arc(O2, rayon=1, debut=0, fin=80.214, couleur="violet", epaisseur=2)
texte(4.5, 0.74, "a − b", couleur="violet")
texte(4.43, -0.17, "I", couleur="noir")
texte(3.62, 1.16, "M′", couleur="noir")
texte(3.15, -0.17, "O", couleur="noir")
```

**L'idée : faire tourner la figure.** On fait tourner le cercle autour de $O$ pour amener $N$ sur $I$. L'image d'un réel ~t~ vient alors sur l'image de ~t-b~ : le point $N$ vient bien sur l'image de ~b-b=0~, qui est $I$, et le point $M$ vient sur l'image $M'$ de ~a-b~ (figure de droite). *Exemple.* Si $b=\dfrac{\pi}{2}$, on fait un quart de tour dans le sens des aiguilles d'une montre : l'image de $\pi$ vient sur l'image de $\dfrac{\pi}{2}$. Une rotation conserve les distances, donc $IM'=NM$.

1. Un piège. Donner deux réels ~a~ et ~b~ tels que $\cos(a+b)\neq\cos a+\cos b$.
2. La formule de base.
   a. Donner les coordonnées de $M$ et de $N$. Démontrer que :

      $$MN^2=2-2(\cos a\cos b+\sin a\sin b)$$

   b. Donner les coordonnées de $M'$. Démontrer que $IM'^2=2-2\cos(a-b)$.
   c. En déduire que, pour tous réels ~a~ et ~b~ :

      $$\cos(a-b)=\cos a\cos b+\sin a\sin b$$

3. Les autres formules.
   a. En remplaçant ~b~ par ~-b~, exprimer $\cos(a+b)$.
   b. On rappelle que $\sin t=\cos\left(\dfrac{\pi}{2}-t\right)$ et $\cos t=\sin\left(\dfrac{\pi}{2}-t\right)$ pour tout réel ~t~. En écrivant $\dfrac{\pi}{2}-(a+b)=\left(\dfrac{\pi}{2}-a\right)-b$, démontrer que :

      $$\sin(a+b)=\sin a\cos b+\cos a\sin b$$

   c. En déduire $\sin(a-b)$.
   d. Vérifier que $\dfrac{7\pi}{12}=\dfrac{\pi}{3}+\dfrac{\pi}{4}$, puis calculer les valeurs exactes de $\cos\dfrac{7\pi}{12}$ et de $\sin\dfrac{7\pi}{12}$.
4. Les formules de **duplication**, et une somme.
   a. En prenant ~b=a~, démontrer que $\sin(2a)=2\sin a\cos a$ et que :

      $$\cos(2a)=2\cos^2a-1=1-2\sin^2a$$

   b. Démontrer que $\cos x+\sin x=\sqrt{2}\cos\left(x-\dfrac{\pi}{4}\right)$ pour tout réel ~x~. En déduire le maximum de $\cos x+\sin x$ et une valeur de ~x~ où il est atteint.
5. Le ballon. On frappe un ballon posé sur un sol horizontal, à la vitesse ~v~ (en m/s), dans une direction qui fait avec le sol un angle $\alpha$, où $0<\alpha<\dfrac{\pi}{2}$. Sans frottement, il retombe à la distance, en mètres :

   $$d(\alpha)=\dfrac{2v^2\sin\alpha\cos\alpha}{g}\text{, où }g=9.81$$

   a. Exprimer $d(\alpha)$ en fonction de $\sin(2\alpha)$. Pour quel angle le ballon va-t-il le plus loin ?
   b. Démontrer que les angles $\alpha$ et $\dfrac{\pi}{2}-\alpha$ donnent la même distance.
   c. Pour ~v=20~, calculer la distance, au dixième près, pour des angles de $45^\circ$, $30^\circ$ et $60^\circ$.
6. Partager un angle en trois.
   a. En écrivant ~3a=2a+a~, démontrer que $\cos(3a)=4\cos^3a-3\cos a$.
   b. En déduire que $c=\cos\dfrac{\pi}{9}$ est une solution de l'équation ~8x^3-6x-1=0~.

      Partager un angle de $60^\circ$ en trois angles égaux revient à construire un segment de longueur ~c~. En étudiant cette équation, on démontre après le lycée que c'est impossible avec une règle non graduée et un compas (résultat admis).
