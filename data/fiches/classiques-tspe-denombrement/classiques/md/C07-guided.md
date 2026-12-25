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

1. Observer.
   a. Donner $R(2)$, $R(3)$ et $R(4)$.
   b. Tracer un grand cercle, y placer ~5~ points et tracer toutes les cordes. Compter les régions.
   c. Quelle formule simple peut-on conjecturer pour $R(n)$ ? Que prévoit-elle pour ~6~ points ? Faire la figure avec soin, en évitant des points trop réguliers, et compter.
2. Compter les cordes et les croisements.
   a. Exprimer le nombre de cordes en fonction de ~n~, pour $n\geqslant2$.
   b. On suppose $n\geqslant4$. Parmi les ~n~ points, on en choisit ~4~. Combien de croisements, à l'intérieur du disque, ont les cordes qui relient ces ~4~ points ? En déduire le nombre total de croisements à l'intérieur du disque.
3. Démontrer la formule. On part du disque sans corde, et on trace les cordes une à une.
   a. Une nouvelle corde coupe ~j~ cordes déjà tracées, en ~j~ points distincts à l'intérieur du disque. En combien de morceaux ces points la partagent-ils ? Expliquer pourquoi le nombre de régions augmente de ~j+1~.
   b. On convient que $\dbinom{n}{k}=0$ si ~k>n~. En ajoutant les augmentations, montrer que, pour tout entier $n\geqslant1$ :

      $$R(n)=1+\dbinom{n}{2}+\dbinom{n}{4}$$

   c. Calculer $R(6)$, $R(7)$ et $R(8)$. Que penser de la conjecture ?
4. D'où viennent les puissances de ~2~ ?
   a. À l'aide de la relation de Pascal, montrer que, pour tout entier $n\geqslant2$, $R(n)$ est la somme :

      $$\begin{align*} &\dbinom{n-1}{0}+\dbinom{n-1}{1}+\dbinom{n-1}{2} \\ &+\dbinom{n-1}{3}+\dbinom{n-1}{4} \end{align*}$$

   b. En déduire que $R(n)=2^{n-1}$ pour ~n~ de ~2~ à ~5~. Que manque-t-il pour ~n=6~ ?
   c. Calculer $R(10)$. Expliquer ce résultat avec la symétrie de la ligne ~9~ du triangle de Pascal.
5. Très loin.
   a. Montrer que, pour tout entier $n\geqslant1$ :

      $$R(n)=\dfrac{n^4-6n^3+23n^2-18n+24}{24}$$

   b. On rappelle que $\dfrac{x^4}{\mathrm{e}^x}$ tend vers ~0~ quand ~x~ tend vers $+\infty$. En écrivant $2^n=\mathrm{e}^{n\ln(2)}$, montrer que $\dfrac{R(n)}{2^{n-1}}$ tend vers ~0~. Que peut-on retenir de cet exercice ?
