On place ~n~ points sur un cercle, avec $n\geqslant1$, et on trace toutes les cordes qui les relient deux à deux. On suppose que trois cordes ne passent jamais par un même point à l'intérieur du disque : si cela arrive, on déplace un peu l'un des points. On note $R(n)$ le nombre de régions qui partagent alors le disque. Avec un seul point, il n'y a aucune corde : $R(1)=1$.

```figure
fenetre: -2.4 ; 7.4 ; -3 ; 2.4
taille: grande
description: Deux cercles côte à côte. Sur le premier, 3 points et les 3 cordes qui les relient. Sur le second, 4 points et les 6 cordes qui les relient.
---
cercle(point(0, 0, visible=faux), rayon=2, couleur="noir")
segment(point(0.347, 1.97, visible=faux), point(-1.879, -0.684, visible=faux), couleur="bleu")
segment(point(0.347, 1.97, visible=faux), point(1.532, -1.286, visible=faux), couleur="bleu")
segment(point(-1.879, -0.684, visible=faux), point(1.532, -1.286, visible=faux), couleur="bleu")
A1 = point(0.347, 1.97, etiquette="aucune", couleur="noir")
A2 = point(-1.879, -0.684, etiquette="aucune", couleur="noir")
A3 = point(1.532, -1.286, etiquette="aucune", couleur="noir")
cercle(point(5, 0, visible=faux), rayon=2, couleur="noir")
segment(point(6.286, 1.532, visible=faux), point(3.468, 1.286, visible=faux), couleur="bleu")
segment(point(6.286, 1.532, visible=faux), point(3.362, -1.147, visible=faux), couleur="bleu")
segment(point(6.286, 1.532, visible=faux), point(6.532, -1.286, visible=faux), couleur="bleu")
segment(point(3.468, 1.286, visible=faux), point(3.362, -1.147, visible=faux), couleur="bleu")
segment(point(3.468, 1.286, visible=faux), point(6.532, -1.286, visible=faux), couleur="bleu")
segment(point(3.362, -1.147, visible=faux), point(6.532, -1.286, visible=faux), couleur="bleu")
B1 = point(6.286, 1.532, etiquette="aucune", couleur="noir")
B2 = point(3.468, 1.286, etiquette="aucune", couleur="noir")
B3 = point(3.362, -1.147, etiquette="aucune", couleur="noir")
B4 = point(6.532, -1.286, etiquette="aucune", couleur="noir")
texte(0, -2.5, "n = 3", couleur="noir")
texte(5, -2.5, "n = 4", couleur="noir")
```

1. Faire des figures et déterminer $R(2)$, $R(3)$, $R(4)$ et $R(5)$. Quelle formule simple peut-on conjecturer ? La mettre à l'épreuve avec ~6~ points, placés de façon peu régulière.
2. On convient que $\dbinom{n}{k}=0$ si ~k>n~. Démontrer que, pour tout entier $n\geqslant1$ :

   $$R(n)=1+\dbinom{n}{2}+\dbinom{n}{4}$$

   *Indication.* Tracer les cordes une à une, et compter combien de régions chaque nouvelle corde ajoute. Pour compter les croisements, remarquer que ~4~ points du cercle en donnent un seul.
3. D'où viennent les puissances de ~2~ ?
   a. À l'aide de la relation de Pascal, écrire $R(n)$ comme une somme de termes de la ligne ~n-1~ du triangle de Pascal, pour $n\geqslant2$. En déduire pourquoi la conjecture est vraie jusqu'à ~n=5~ et fausse pour ~n=6~.
   b. Calculer $R(10)$ et expliquer le résultat avec la symétrie du triangle. Que peut-on retenir de cet exercice ?
