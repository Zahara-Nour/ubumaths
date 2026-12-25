The idea: a total mixes different groups. If men and women are not split between these groups in the same way, the total can be misleading.

1. We use subtractions: $2\,691-1\,198=1\,493$ rejected for the men, $4\,526-2\,691=1\,835$ applications from women, then $1\,835-1\,278=557$ admitted for the women.

   | | Admitted | Rejected | Total |
   | --- | --- | --- | --- |
   | Men | $1\,198$ | $1\,493$ | $2\,691$ |
   | Women | $557$ | $1\,278$ | $1\,835$ |
   | Total | $1\,755$ | $2\,771$ | $4\,526$ |

   Now $\dfrac{1\,198}{2\,691}\approx0.445$ and $\dfrac{557}{1\,835}\approx0.304$. **The frequency of admissions is about ~44.5~ % among the men's applications and ~30.4~ % among the women's.** First impression: women are admitted clearly less often than men.

2.
   a. We divide the number admitted by the number of applications. For example, in department A: $\dfrac{512}{825}\approx0.621$ for the men and $\dfrac{89}{108}\approx0.824$ for the women.

      | Dept | Men | Women |
      | --- | --- | --- |
      | A | ~62.1~ % | ~82.4~ % |
      | B | ~63.0~ % | ~68.0~ % |
      | C | ~36.9~ % | ~34.1~ % |
      | D | ~33.1~ % | ~34.9~ % |
      | E | ~27.7~ % | ~23.9~ % |
      | F | ~5.9~ % | ~7.0~ % |

      **Women are admitted more often in four departments out of six: A, B, D and F.**

   b. We add up the counts of the departments in each group.

      | | App. | Adm. | Frequency |
      | --- | --- | --- | --- |
      | Men, A and B | $1\,385$ | $865$ | ~62.5~ % |
      | Women, A and B | $133$ | $106$ | ~79.7~ % |
      | Men, C to F | $1\,306$ | $333$ | ~25.5~ % |
      | Women, C to F | $1\,702$ | $451$ | ~26.5~ % |

      **In each of the two groups, women are admitted more often than men. In total, it is the opposite.** The order changes when the two groups are put together: this is surprising.

3.
   a. For the men: $\dfrac{1\,385}{2\,691}\approx0.515$. For the women: $\dfrac{133}{1\,835}\approx0.072$. **About ~51.5~ % of the men's applications are to A or B, compared with ~7.2~ % of the women's.**

      ```barres
      titre: Split of the applications (in %)
      couches: A and B ; C to F
      Men = 51.5 % ; 48.5 %
      Women = 7.2 % ; 92.8 %
      description: Two bars, one for men and one for women, split between the applications to A and B and those to C to F.
      ```

      Now admission is much more frequent in A and B than in the other departments, for men as for women. **Almost all the women's applications are where most applications are rejected.** So their overall frequency stays close to ~26.5~ %. Half of the men's applications are where admission is more frequent.

   b. We take $1\,385$ applications to A and B, and $1\,306$ to C to F:

      $$\begin{align*} 1\,385\times\dfrac{106}{133} &\approx 1\,103.8 \\ 1\,306\times\dfrac{451}{1\,702} &\approx 346.1 \end{align*}$$

      The sum is about $1\,450$. Now $\dfrac{1\,450}{2\,691}\approx0.539$. **The frequency would be about ~53.9~ %, above the men's ~44.5~ %.** With the same split, the order is the same as in each group.

   c. The proportion of applications to C to F is ~1-p~. The overall frequencies are $p\times a+(1-p)\times b$ for the men and $p\times c+(1-p)\times d$ for the women. The difference, women minus men, is:

      $$p\times(c-a)+(1-p)\times(d-b)$$

      Since ~a<c~ and ~b<d~, the numbers ~c-a~ and ~d-b~ are strictly positive. Since $0\leqslant p\leqslant1$, the numbers ~p~ and ~1-p~ are positive or zero. Moreover, they are not zero at the same time, because their sum is ~1~. So at least one of the two products is strictly positive, and the other is positive or zero. **The difference is strictly positive: with the same split, the paradox is impossible.**

4.
   a. Team 1: $\dfrac{63}{90}=0.7$, that is ~70~ % of the easy shots, and $\dfrac{3}{10}=0.3$, that is ~30~ % of the difficult shots. **With ~80~ % and ~40~ %, team 2 is better for each kind of shot.** Over all the shots, team 1 scores ~63+3=66~ out of ~100~, that is ~66~ %. For ~x=10~, team 2 scores ~0.8*10+0.4*90=44~, that is ~44~ %. **Team 1 is ahead in total: this is a Simpson's paradox.**
   b. Team 2 takes ~100-x~ difficult shots. Its number of successful shots is:

      $$\begin{align*} 0.8x+0.4(100-x) &= 0.8x+40-0.4x \\ &= 0.4x+40 \end{align*}$$

      It is behind team 1 if ~0.4x+40<66~, that is ~0.4x<26~, so ~x<65~, because ~26/0.4=65~. **There is a paradox for ~0<x<65~, that is for the multiples of ~5~ from ~5~ to ~60~.** For ~x=65~, the two teams are level. For ~x=90~, team 2 scores ~0.4*90+40=76~ shots, that is ~76~ %: **it is ahead again**. The two teams then have the same split between easy and difficult shots.

To conclude with caution about Berkeley: these tables do not show that the departments put women at a disadvantage. Nor do they say why so few women apply to A and B. The question shifts.
