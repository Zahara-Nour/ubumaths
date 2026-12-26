At the beginning of an epidemic, nobody is protected. The number $R_0$ is the average number of people that one infected person infects. We study an **imaginary** disease for which $R_0=3$. There are ~10~ first cases: this is generation ~0~. The cases of one generation infect the next one within ~5~ days. Let ~c(n)~ be the number of new cases in generation ~n~. So ~c(0)=10~.

The figure shows the first two generations that come from a single case.

```figure
fenetre: -1.6 ; 9.6 ; -5.2 ; 4.2
taille: moyenne
description: One red dot is joined to three orange dots. Each orange dot is joined to three blue dots. From left to right: generation 0, generation 1, generation 2.
---
segment(point(0, 0, visible=faux), point(4, 2.7, visible=faux), couleur="gris", epaisseur=1.5)
segment(point(0, 0, visible=faux), point(4, 0, visible=faux), couleur="gris", epaisseur=1.5)
segment(point(0, 0, visible=faux), point(4, -2.7, visible=faux), couleur="gris", epaisseur=1.5)
segment(point(4, 2.7, visible=faux), point(8, 3.6, visible=faux), couleur="gris", epaisseur=1.5)
segment(point(4, 2.7, visible=faux), point(8, 2.7, visible=faux), couleur="gris", epaisseur=1.5)
segment(point(4, 2.7, visible=faux), point(8, 1.8, visible=faux), couleur="gris", epaisseur=1.5)
segment(point(4, 0, visible=faux), point(8, 0.9, visible=faux), couleur="gris", epaisseur=1.5)
segment(point(4, 0, visible=faux), point(8, 0, visible=faux), couleur="gris", epaisseur=1.5)
segment(point(4, 0, visible=faux), point(8, -0.9, visible=faux), couleur="gris", epaisseur=1.5)
segment(point(4, -2.7, visible=faux), point(8, -1.8, visible=faux), couleur="gris", epaisseur=1.5)
segment(point(4, -2.7, visible=faux), point(8, -2.7, visible=faux), couleur="gris", epaisseur=1.5)
segment(point(4, -2.7, visible=faux), point(8, -3.6, visible=faux), couleur="gris", epaisseur=1.5)
point(0, 0, etiquette="aucune", couleur="rouge")
point(4, 2.7, etiquette="aucune", couleur="orange")
point(4, 0, etiquette="aucune", couleur="orange")
point(4, -2.7, etiquette="aucune", couleur="orange")
point(8, 3.6, etiquette="aucune", couleur="bleu")
point(8, 2.7, etiquette="aucune", couleur="bleu")
point(8, 1.8, etiquette="aucune", couleur="bleu")
point(8, 0.9, etiquette="aucune", couleur="bleu")
point(8, 0, etiquette="aucune", couleur="bleu")
point(8, -0.9, etiquette="aucune", couleur="bleu")
point(8, -1.8, etiquette="aucune", couleur="bleu")
point(8, -2.7, etiquette="aucune", couleur="bleu")
point(8, -3.6, etiquette="aucune", couleur="bleu")
texte(0, -4.6, "generation 0")
texte(4, -4.6, "generation 1")
texte(8, -4.6, "generation 2")
```

1. The start.
   a. Work out ~c(1)~, ~c(2)~ and ~c(3)~.
   b. What type of sequence is ~c~? Express ~c(n)~ in terms of ~n~.
   c. How many new cases are there after ~30~ days?
2. A model for the beginning only.
   a. With a calculator, find the first generation with at least one million new cases. After how many days is this?
   b. Work out ~c(15)~. Compare with the population of France, about ~69~ million people.
   c. Why does this model stop being true after some time?
3. The threshold ~1~. After some measures, each infected person now infects only ~0.8~ people on average. There are then $1\,000$ cases. Let ~d(n)~ be the number of new cases ~n~ generations later. So $d(0)=1\,000$.
   a. What does this number ~0.8~ mean? Answer by imagining a group of ~10~ infected people.
   b. Express ~d(n)~ in terms of ~n~. Is the sequence ~d~ increasing or decreasing? What would happen if each infected person infected exactly ~1~ person?
   c. With a calculator, find the first generation with fewer than ~10~ new cases. After how many days is this?
4. Protecting one another. A fraction ~x~ of the population is protected: these people are vaccinated or have already recovered. We assume that their protection is total. An infected person then infects only $R_0\times(1-x)$ people on average.
   a. With $R_0=3$, work out this number when ~50~ % of people are protected, then ~70~ %. Does the epidemic decline?
   b. Above what fraction of protected people does the epidemic decline?
   c. For measles, $R_0$ is close to ~15~. Answer the same question. What do you notice?
