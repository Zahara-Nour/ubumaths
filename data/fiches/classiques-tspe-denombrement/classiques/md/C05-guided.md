Sur un quadrillage, on part du point $O(0\,;0)$ et on se déplace le long des lignes, d'un carreau à la fois, seulement vers la droite (D) ou vers le haut (H). Dans tout l'exercice, un **chemin** est un déplacement de ce type. La figure montre l'un des chemins qui vont de ~O~ à $B(6\,;4)$, et le point $A(4\,;2)$.

```figure
fenetre: -0.8 ; 6.8 ; -0.8 ; 4.8
taille: moyenne
description: Un quadrillage de 6 carreaux de large et 4 de haut. Le point O est en bas à gauche, B en haut à droite, et A est à 4 carreaux à droite et 2 au-dessus de O. Un chemin orange va de O à B le long des lignes, sans passer par A.
---
segment(point(0, 0, visible=faux), point(0, 4, visible=faux), couleur="gris")
segment(point(1, 0, visible=faux), point(1, 4, visible=faux), couleur="gris")
segment(point(2, 0, visible=faux), point(2, 4, visible=faux), couleur="gris")
segment(point(3, 0, visible=faux), point(3, 4, visible=faux), couleur="gris")
segment(point(4, 0, visible=faux), point(4, 4, visible=faux), couleur="gris")
segment(point(5, 0, visible=faux), point(5, 4, visible=faux), couleur="gris")
segment(point(6, 0, visible=faux), point(6, 4, visible=faux), couleur="gris")
segment(point(0, 0, visible=faux), point(6, 0, visible=faux), couleur="gris")
segment(point(0, 1, visible=faux), point(6, 1, visible=faux), couleur="gris")
segment(point(0, 2, visible=faux), point(6, 2, visible=faux), couleur="gris")
segment(point(0, 3, visible=faux), point(6, 3, visible=faux), couleur="gris")
segment(point(0, 4, visible=faux), point(6, 4, visible=faux), couleur="gris")
segment(point(0, 0, visible=faux), point(1, 0, visible=faux), couleur="orange", epaisseur=3)
segment(point(1, 0, visible=faux), point(1, 1, visible=faux), couleur="orange", epaisseur=3)
segment(point(1, 1, visible=faux), point(1, 2, visible=faux), couleur="orange", epaisseur=3)
segment(point(1, 2, visible=faux), point(2, 2, visible=faux), couleur="orange", epaisseur=3)
segment(point(2, 2, visible=faux), point(3, 2, visible=faux), couleur="orange", epaisseur=3)
segment(point(3, 2, visible=faux), point(3, 3, visible=faux), couleur="orange", epaisseur=3)
segment(point(3, 3, visible=faux), point(4, 3, visible=faux), couleur="orange", epaisseur=3)
segment(point(4, 3, visible=faux), point(5, 3, visible=faux), couleur="orange", epaisseur=3)
segment(point(5, 3, visible=faux), point(5, 4, visible=faux), couleur="orange", epaisseur=3)
segment(point(5, 4, visible=faux), point(6, 4, visible=faux), couleur="orange", epaisseur=3)
O = point(0, 0, etiquette="bas-gauche", couleur="noir")
A = point(4, 2, etiquette="bas-droite", couleur="bleu")
B = point(6, 4, etiquette="haut-droite", couleur="noir")
```

1. Compter les chemins.
   a. On code un chemin par la suite de ses pas, par exemple DDH. Écrire le code du chemin de la figure. Pourquoi tous les chemins de ~O~ à ~B~ ont-ils un code de ~10~ lettres, dont ~6~ lettres D ?
   b. En déduire le nombre de chemins de ~O~ à ~B~.
   c. Soit ~a~ et ~b~ deux entiers naturels. Combien de chemins vont de ~O~ au point de coordonnées $(a\,;b)$ ?
2. Passer par ~A~, ou l'éviter.
   a. Combien de chemins de ~O~ à ~B~ passent par ~A~ ?
   b. Combien évitent ~A~ ?
3. La formule de Vandermonde. Soit ~m~, ~n~ et ~r~ trois entiers naturels tels que $r\leqslant m$ et $r\leqslant n$. On s'intéresse aux chemins de ~m+n~ pas qui partent de ~O~ et dont exactement ~r~ pas vont vers le haut.
   a. Combien y a-t-il de chemins de ce type ?
   b. Soit ~k~ un entier de ~0~ à ~r~. Parmi ces chemins, combien ont exactement ~k~ pas vers le haut parmi leurs ~m~ premiers pas ?
   c. En déduire la formule de Vandermonde :

      $$\begin{align*} \dbinom{m+n}{r} &= \dbinom{m}{0}\dbinom{n}{r}+\dbinom{m}{1}\dbinom{n}{r-1} \\ &+\ldots+\dbinom{m}{r}\dbinom{n}{0} \end{align*}$$

   d. Vérifier cette formule pour ~m=6~, ~n=4~ et ~r=4~. Puis montrer que, pour tout entier naturel ~n~ :

      $$\dbinom{2n}{n}=\dbinom{n}{0}^2+\dbinom{n}{1}^2+\ldots+\dbinom{n}{n}^2$$

4. Le rendez-vous. Le quadrillage a maintenant ~n~ carreaux sur ~n~, avec $n\geqslant1$. Alice part de $O(0\,;0)$ et va vers le coin opposé $C(n\,;n)$, par des pas vers la droite ou vers le haut. Bob part de ~C~ au même moment et va vers ~O~, par des pas vers la gauche ou vers le bas. Chacun parcourt un carreau par minute, à vitesse constante. À chaque pas, chacun choisit entre ses deux directions à pile ou face, indépendamment de tout le reste. Une fois au bord du quadrillage, le choix peut être forcé.
   a. Pendant les ~n~ premières minutes, un choix peut-il être forcé ? Montrer que, au bout de ~n~ minutes, Alice et Bob sont chacun sur un point dont la somme des coordonnées est ~n~. Expliquer pourquoi ils ne peuvent se rencontrer qu'à cet instant.
   b. Soit ~k~ un entier de ~0~ à ~n~. Montrer que, au bout de ~n~ minutes, Alice est au point $(k\,;n-k)$ avec la probabilité $\dfrac{1}{2^n}\dbinom{n}{k}$. Même question pour Bob.
   c. On note $p(n)$ la probabilité qu'ils se rencontrent. En déduire que $p(n)=\dfrac{1}{4^n}\dbinom{2n}{n}$. Calculer $p(4)$.
5. Un très grand quadrillage.
   a. Montrer que $p(n+1)=\dfrac{2n+1}{2n+2}\,p(n)$ pour tout entier $n\geqslant1$.
   b. Développer $(2n+1)^2(n+2)$ et $4(n+1)^3$, puis les comparer. En déduire par récurrence que $p(n)\leqslant\dfrac{1}{\sqrt{n+1}}$ pour tout entier $n\geqslant1$.
   c. Quelle est la limite de $p(n)$ quand ~n~ tend vers $+\infty$ ? Interpréter.
