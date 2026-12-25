Avant les calculatrices, les ingénieurs multipliaient en faisant glisser deux règles l'une contre l'autre. Pour ~x>0~, on pose $\log(x)=\dfrac{\ln(x)}{\ln(10)}$ : c'est le **logarithme décimal** de ~x~. Pour tout réel ~y~, on pose $10^y=\mathrm{e}^{y\ln(10)}$.

Sur une règle de ~25~ cm, chaque nombre ~x~ de $[1\,;10]$ est gravé à la distance $p(x)=25\log(x)$ du trait ~1~, en centimètres. Une **règle à calcul** est formée de deux règles ainsi graduées : l'une est fixe, l'autre, mobile, glisse contre elle. Sur la figure, le ~1~ de la règle mobile est en face du ~2~ de la règle fixe.

```figure
fenetre: -0.7 ; 13.71 ; -1.9 ; 2.1
taille: grande
description: Deux règles accolées, graduées chacune de 1 à 10 par des traits de plus en plus serrés. Le 1 de la règle mobile, en haut, est en face du 2 de la règle fixe, en bas.
---
segment(point(-0.55, 0, visible=faux), point(10.55, 0, visible=faux), couleur="bleu")
segment(point(-0.55, -1.1, visible=faux), point(10.55, -1.1, visible=faux), couleur="bleu")
segment(point(-0.55, 0, visible=faux), point(-0.55, -1.1, visible=faux), couleur="bleu")
segment(point(10.55, 0, visible=faux), point(10.55, -1.1, visible=faux), couleur="bleu")
segment(point(0, 0, visible=faux), point(0, -0.45, visible=faux), couleur="bleu")
texte(0, -0.75, "1", couleur="bleu")
segment(point(3.01, 0, visible=faux), point(3.01, -0.45, visible=faux), couleur="bleu")
texte(3.01, -0.75, "2", couleur="bleu")
segment(point(4.771, 0, visible=faux), point(4.771, -0.45, visible=faux), couleur="bleu")
texte(4.771, -0.75, "3", couleur="bleu")
segment(point(6.021, 0, visible=faux), point(6.021, -0.45, visible=faux), couleur="bleu")
texte(6.021, -0.75, "4", couleur="bleu")
segment(point(6.99, 0, visible=faux), point(6.99, -0.45, visible=faux), couleur="bleu")
texte(6.99, -0.75, "5", couleur="bleu")
segment(point(7.782, 0, visible=faux), point(7.782, -0.45, visible=faux), couleur="bleu")
texte(7.782, -0.75, "6", couleur="bleu")
segment(point(8.451, 0, visible=faux), point(8.451, -0.45, visible=faux), couleur="bleu")
texte(8.451, -0.75, "7", couleur="bleu")
segment(point(9.031, 0, visible=faux), point(9.031, -0.45, visible=faux), couleur="bleu")
texte(9.031, -0.75, "8", couleur="bleu")
segment(point(9.542, 0, visible=faux), point(9.542, -0.45, visible=faux), couleur="bleu")
texte(9.542, -0.75, "9", couleur="bleu")
segment(point(10, 0, visible=faux), point(10, -0.45, visible=faux), couleur="bleu")
texte(10.18, -0.75, "10", couleur="bleu")
segment(point(2.46, 0.08, visible=faux), point(13.56, 0.08, visible=faux), couleur="rouge")
segment(point(2.46, 1.18, visible=faux), point(13.56, 1.18, visible=faux), couleur="rouge")
segment(point(2.46, 0.08, visible=faux), point(2.46, 1.18, visible=faux), couleur="rouge")
segment(point(13.56, 0.08, visible=faux), point(13.56, 1.18, visible=faux), couleur="rouge")
segment(point(3.01, 0.08, visible=faux), point(3.01, 0.53, visible=faux), couleur="rouge")
texte(3.01, 0.83, "1", couleur="rouge")
segment(point(6.021, 0.08, visible=faux), point(6.021, 0.53, visible=faux), couleur="rouge")
texte(6.021, 0.83, "2", couleur="rouge")
segment(point(7.782, 0.08, visible=faux), point(7.782, 0.53, visible=faux), couleur="rouge")
texte(7.782, 0.83, "3", couleur="rouge")
segment(point(9.031, 0.08, visible=faux), point(9.031, 0.53, visible=faux), couleur="rouge")
texte(9.031, 0.83, "4", couleur="rouge")
segment(point(10, 0.08, visible=faux), point(10, 0.53, visible=faux), couleur="rouge")
texte(10, 0.83, "5", couleur="rouge")
segment(point(10.792, 0.08, visible=faux), point(10.792, 0.53, visible=faux), couleur="rouge")
texte(10.792, 0.83, "6", couleur="rouge")
segment(point(11.461, 0.08, visible=faux), point(11.461, 0.53, visible=faux), couleur="rouge")
texte(11.461, 0.83, "7", couleur="rouge")
segment(point(12.041, 0.08, visible=faux), point(12.041, 0.53, visible=faux), couleur="rouge")
texte(12.041, 0.83, "8", couleur="rouge")
segment(point(12.553, 0.08, visible=faux), point(12.553, 0.53, visible=faux), couleur="rouge")
texte(12.553, 0.83, "9", couleur="rouge")
segment(point(13.01, 0.08, visible=faux), point(13.01, 0.53, visible=faux), couleur="rouge")
texte(13.19, 0.83, "10", couleur="rouge")
texte(5, -1.6, "règle fixe", couleur="bleu")
texte(8.01, 1.7, "règle mobile", couleur="rouge")
```

1. Graver la règle.
   a. Montrer que $\log(ab)=\log(a)+\log(b)$ pour ~a>0~ et ~b>0~. En déduire que ~p(ab)=p(a)+p(b)~ quand ~a~, ~b~ et ~ab~ sont dans $[1\,;10]$.
   b. Calculer ~p(1)~ et ~p(10)~. Sans calculer d'autre logarithme, utiliser $p(2)\approx7.526$ et $p(3)\approx11.928$ pour trouver ~p(4)~, ~p(5)~, ~p(6)~, ~p(8)~ et ~p(9)~, au centième près. Que manque-t-il pour graver tous les entiers de ~1~ à ~10~ ?
   c. Calculer $p'(x)$. Pourquoi les traits se serrent-ils quand on avance sur la règle ?
2. Multiplier. Soit ~a~ et ~b~ deux nombres de $[1\,;10]$.
   a. On place le ~1~ de la règle mobile en face du ~a~ de la règle fixe. Montrer que, si $ab\leqslant10$, on lit le produit ~ab~ sur la règle fixe, en face du ~b~ de la règle mobile. Comment faire pour calculer $3\times2$ ?
   b. Que se passe-t-il pour $4\times5$ ? On place alors le ~10~ de la règle mobile en face du ~4~ de la règle fixe. Quel nombre lit-on en face du ~5~ de la règle mobile ? Conclure.
3. Diviser et extraire une racine.
   a. On place le ~5~ de la règle mobile en face du ~8~ de la règle fixe. Quel nombre de la règle fixe est en face du ~1~ de la règle mobile ?
   b. Sous la règle fixe, on grave une seconde échelle, de même longueur et de même origine, qui porte les nombres de ~1~ à ~100~ : le nombre ~x~ y est à la distance $12.5\log(x)$ du trait ~1~. Montrer que, en face d'un nombre ~x~ de la première échelle, on lit ~x^2~ sur la seconde.
   c. Comment lire $\sqrt{50}$ ?
4. La précision. On veut lire le nombre ~x~, mais on se trompe de ~0.1~ mm vers la droite.
   a. Montrer qu'on lit le nombre $x\times10^{0.0004}$.
   b. En déduire l'erreur relative, en pourcentage. Dépend-elle de l'endroit de la règle ?
   c. Quelle est l'erreur de lecture près de ~2~ ? près de ~9~ ?
