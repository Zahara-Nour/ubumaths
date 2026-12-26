À un guichet, une entrée coûte ~5~ €. Une file de ~2n~ clients attend, avec $n\geqslant1$ : ~n~ clients ont un seul billet, de ~5~ €, et les ~n~ autres ont un seul billet, de ~10~ €. La caisse est vide au départ. Chaque client qui paie avec ~10~ € doit recevoir un billet de ~5~ €. On écrit une lettre par client : M (« monte ») pour un billet de ~5~ €, D (« descend ») pour un billet de ~10~ €. On trace le chemin qui part de la hauteur ~0~, monte de ~1~ pour chaque M et descend de ~1~ pour chaque D : la hauteur est le nombre de billets de ~5~ € dans la caisse. La file **passe** si la hauteur n'est jamais négative ; sinon, elle est **bloquée**. On note $c(n)$ le nombre de files qui passent. Par exemple, $c(2)=2$ : MMDD et MDMD passent, mais MDDM est bloquée au troisième client.

**L'outil : la réflexion.** On trace en entier le chemin d'une file bloquée. Comme il varie de ~1~ à chaque pas, il passe par la hauteur $-1$. On garde le début du chemin jusqu'à son **premier** passage à $-1$ ; dans toute la suite, on échange les M et les D. La suite du chemin est ainsi remplacée par son symétrique par rapport à la droite de hauteur $-1$. Sur la figure, la file MDDMMMDD (en bleu) devient MDDDDDMM (fin en pointillés orange).

```figure
fenetre: -1 ; 8.5 ; -4.5 ; 2.5
grille: oui
description: Un chemin bleu part de la hauteur 0, monte une fois, descend deux fois et touche la hauteur -1, puis monte trois fois et descend deux fois ; il finit à la hauteur 0. En pointillés orange, après le premier passage à -1, la suite du chemin est remplacée par son symétrique, qui finit à la hauteur -2.
---
segment(point(0, 0, visible=faux), point(8, 0, visible=faux), couleur="noir", epaisseur=2)
segment(point(0, -1, visible=faux), point(8, -1, visible=faux), couleur="gris", epaisseur=2)
segment(point(0, 0, visible=faux), point(1, 1, visible=faux), couleur="bleu", epaisseur=3)
segment(point(1, 1, visible=faux), point(2, 0, visible=faux), couleur="bleu", epaisseur=3)
segment(point(2, 0, visible=faux), point(3, -1, visible=faux), couleur="bleu", epaisseur=3)
segment(point(3, -1, visible=faux), point(4, 0, visible=faux), couleur="bleu", epaisseur=3)
segment(point(4, 0, visible=faux), point(5, 1, visible=faux), couleur="bleu", epaisseur=3)
segment(point(5, 1, visible=faux), point(6, 2, visible=faux), couleur="bleu", epaisseur=3)
segment(point(6, 2, visible=faux), point(7, 1, visible=faux), couleur="bleu", epaisseur=3)
segment(point(7, 1, visible=faux), point(8, 0, visible=faux), couleur="bleu", epaisseur=3)
segment(point(3, -1, visible=faux), point(4, -2, visible=faux), couleur="orange", trait="pointilles", epaisseur=3)
segment(point(4, -2, visible=faux), point(5, -3, visible=faux), couleur="orange", trait="pointilles", epaisseur=3)
segment(point(5, -3, visible=faux), point(6, -4, visible=faux), couleur="orange", trait="pointilles", epaisseur=3)
segment(point(6, -4, visible=faux), point(7, -3, visible=faux), couleur="orange", trait="pointilles", epaisseur=3)
segment(point(7, -3, visible=faux), point(8, -2, visible=faux), couleur="orange", trait="pointilles", epaisseur=3)
texte(-0.5, 0, "0", couleur="noir")
texte(-0.5, -1, "-1", couleur="noir")
```

1. **Compter les files.** Écrire toutes les files qui passent pour ~n=3~. Montrer que le chemin obtenu à partir d'une file bloquée finit à la hauteur $-2$, et que tout chemin de ~2n~ pas qui finit à $-2$ provient d'une file bloquée et d'une seule. En déduire que :

   $$\begin{align*} c(n) &= \dbinom{2n}{n}-\dbinom{2n}{n+1} \\ &= \dfrac{1}{n+1}\dbinom{2n}{n} \end{align*}$$

2. **Une probabilité.** Les clients se rangent au hasard : tous les ordres de M et de D sont équiprobables. Calculer la probabilité que la file passe, puis sa valeur pour ~20~ clients. Que devient-elle pour une file de plus en plus longue ?
3. **Une relation.** On pose $c(0)=1$ : une file vide passe. En coupant une file de ~2n+2~ clients à son premier retour à la hauteur ~0~ après le départ, montrer que, pour tout entier naturel ~n~ :

   $$\begin{align*} c(n+1) &= c(0)\times c(n) \\ &+c(1)\times c(n-1) \\ &+\ldots+c(n)\times c(0) \end{align*}$$

4. **Découper un polygone.** On découpe un polygone convexe en triangles en traçant des diagonales qui ne se coupent pas à l'intérieur du polygone. Les sommets sont numérotés. On note $t(m)$ le nombre de découpages d'un polygone à ~m~ côtés. Ainsi $t(3)=1$ et $t(4)=2$ ; on convient que $t(2)=1$, car un segment n'a rien à découper. En étudiant le triangle qui contient un côté fixé, trouver une relation analogue à celle de la question 3). En déduire que $t(n+2)=c(n)$ pour tout entier naturel ~n~, puis le nombre de découpages d'un hexagone.
