In 1929, the astronomer Edwin Hubble publishes the distance ~d~ and the velocity ~v~ of ~24~ "nebulae", which are in fact galaxies. The distance is in megaparsecs (Mpc): ~1~ Mpc is $3.09\times10^{19}$ km, or about ~3.26~ million light years. The velocity is in km/s: it is positive if the galaxy is moving away from us, negative if it is coming closer.

Here are his measurements. The calculator gives the least squares lines and the correlation coefficients ~r~.

| $d$ | $v$ | $d$ | $v$ | $d$ | $v$ |
| --- | --- | --- | --- | --- | --- |
| $0.032$ | $170$ | $0.5$ | $270$ | $1.1$ | $450$ |
| $0.034$ | $290$ | $0.63$ | $200$ | $1.1$ | $500$ |
| $0.214$ | $-130$ | $0.8$ | $300$ | $1.4$ | $500$ |
| $0.263$ | $-70$ | $0.9$ | $-30$ | $1.7$ | $960$ |
| $0.275$ | $-185$ | $0.9$ | $650$ | $2$ | $500$ |
| $0.275$ | $-220$ | $0.9$ | $150$ | $2$ | $850$ |
| $0.45$ | $200$ | $0.9$ | $500$ | $2$ | $800$ |
| $0.5$ | $290$ | $1$ | $920$ | $2$ | $1\,090$ |

```nuage
titre: The 24 galaxies of Hubble
nom x: d (Mpc)
nom y: v (km/s)
x: 0.032 ; 0.034 ; 0.214 ; 0.263 ; 0.275 ; 0.275 ; 0.45 ; 0.5 ; 0.5 ; 0.63 ; 0.8 ; 0.9 ; 0.9 ; 0.9 ; 0.9 ; 1 ; 1.1 ; 1.1 ; 1.4 ; 1.7 ; 2 ; 2 ; 2 ; 2
y: 170 ; 290 ; -130 ; -70 ; -185 ; -220 ; 200 ; 290 ; 270 ; 200 ; 300 ; -30 ; 650 ; 150 ; 500 ; 920 ; 450 ; 500 ; 500 ; 960 ; 500 ; 850 ; 800 ; 1090
description: 24 scattered points.
```

1. Find the least squares line of ~v~ on ~d~ (coefficients to one decimal place) and ~r~ (to three decimal places). Estimate the velocity of a galaxy at a distance of ~1.5~ Mpc. What does this line give for ~d=0~? Comment.
2. We prefer a line through the origin, with equation $v=Hd$. We write $(d_1\,;v_1)$, …, $(d_{24}\,;v_{24})$ for the points. We look for the ~H~ that makes the sum of the squares of the differences as small as possible:

   $$S(H)=(v_1-Hd_1)^2+\ldots+(v_{24}-Hd_{24})^2$$

   A spreadsheet gives $d_1^2+\ldots+d_{24}^2\approx29.518$, then $d_1\times v_1+\ldots+d_{24}\times v_{24}\approx12\,513.7$, and $v_1^2+\ldots+v_{24}^2=6\,511\,425$. Find ~H~, rounded to the nearest whole number.
3. We assume that each galaxy has been moving away from us since the beginning of the Universe, at constant velocity, following the law $v=Hd$. Express the time taken by this journey, in years, in terms of ~H~. A year is about $3.16\times10^7$ seconds. Calculate this time for ~H=424~, then for ~H=500~, the value that Hubble settles on by also taking the motion of the Sun into account. The Earth is ~4.5~ billion years old: what do you notice?
4. We multiply all the distances by the same number ~k>0~, without changing the velocities. We accept that ~r~ does not change: the scatter plot is only stretched horizontally.
   a. What happens to the ~H~ of question 2)?
   b. Today, ~H~ is measured to be close to ~70~. What error had Hubble made on the distances? Could the coefficient ~r~ reveal it? Calculate the time of question 3) with ~H=70~, and compare it with the age accepted today for the Universe, ~13.8~ billion years. Which assumption calls for caution?
