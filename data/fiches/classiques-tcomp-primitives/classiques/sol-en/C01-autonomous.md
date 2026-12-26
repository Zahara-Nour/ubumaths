We apply the principle to a thinner and thinner layer: this gives a differential equation of the form $y'=ay$. Its solutions are exponentials, and the logarithm gives the depths we are looking for.

1. The layer receives ~L(x)~ and absorbs approximately $0.1\,h\,L(x)$. The light decreases by this amount:

   $$L(x+h)-L(x)\approx-0.1\,h\,L(x)$$

   We divide by ~h~, which is strictly positive:

   $$\dfrac{L(x+h)-L(x)}{h}\approx-0.1\,L(x)$$

   The thinner the layer, the better the approximation. When ~h~ tends to ~0~, the quotient tends to $L'(x)$. **So $L'(x)=-0.1\,L(x)$.**

   This equation is of the form $y'=ay$, with ~a=-0.1~. Its solutions are the functions $x\mapsto C e^{-0.1x}$, where ~C~ is a real number. Now ~L(0)=100~, so ~C=100~. **For all ~x>=0~, $L(x)=100\,e^{-0.1x}$.**

2. We solve ~L(x)=50~:

   $$\begin{align*} e^{-0.1x} &= \dfrac{1}{2} \\ -0.1x &= -\ln(2) \\ x &= 10\ln(2) \end{align*}$$

   **Half of the light remains at $10\ln(2)\approx6.93$ m.** At twice that depth:

   $$L(20\ln(2))=100\,e^{-2\ln(2)}=100\times\dfrac{1}{4}=25$$

   **~25~% remains, and not ~0~**: each slice of ~6.93~ m divides the light by ~2~.

   Algae can live if ~L(x)>=1~. The natural logarithm function is strictly increasing, so:

   $$\begin{align*} e^{-0.1x} &\geqslant \dfrac{1}{100} \\ -0.1x &\geqslant -\ln(100) \\ x &\leqslant 10\ln(100) \end{align*}$$

   **In this lake, algae can live down to a depth of $10\ln(100)\approx46.05$ m.**

   An exponential is always strictly positive. **In this model, the light is never zero**: it gets closer to ~0~ as the depth increases.

3. In water with coefficient ~k~, the same reasoning gives the light $100\,e^{-kx}$ at depth ~x~. It is greater than or equal to ~1~ when $-kx\geqslant-\ln(100)$. Since ~k>0~, this is equivalent to $x\leqslant\dfrac{\ln(100)}{k}$. We replace ~k~ with $\dfrac{1.7}{s}$:

   $$\dfrac{\ln(100)}{k}=\dfrac{\ln(100)}{1.7}\times s\approx2.7\,s$$

   **The maximum depth is about ~2.7~ times the depth at which the disc disappears.** For ~s=2~, it is $\dfrac{2\ln(100)}{1.7}\approx5.42$. **In the pond, algae can live down to about ~5.42~ m.**

   At depth ~s~, we have ~k s=1.7~. So $100\,e^{-1.7}\approx18.3$ remains. **Whatever the water, about ~18.3~% of the light remains where the disc disappears.**

4. On $[0\,;3]$, ~k=0.5~ and ~T(0)=100~, so **$T(x)=100\,e^{-0.5x}$**. In particular, $T(3)=100\,e^{-1.5}\approx22.3$.

   For ~x>=3~, the water is clear: $T'(x)=-0.1\,T(x)$, so $T(x)=C e^{-0.1x}$, where ~C~ is a real number. The initial condition is the value at ~3~:

   $$\begin{align*} C e^{-0.3} &= 100\,e^{-1.5} \\ C &= 100\,e^{-1.2} \end{align*}$$

   **For all ~x>=3~, $T(x)=100\,e^{-1.2-0.1x}$.** We solve ~T(x)>=1~:

   $$\begin{align*} -1.2-0.1x &\geqslant -\ln(100) \\ x &\leqslant 10\ln(100)-12 \end{align*}$$

   The new maximum depth is $10\ln(100)-12\approx34.05$ m, instead of $10\ln(100)$. **The algae have lost ~12~ m.**

   In clear water, $100\,e^{-1.5}$ remains when ~0.1x=1.5~, so at ~15~ m. **The ~3~ m of cloudy water absorb as much light as ~15~ m of clear water.** It is as if ~15-3=12~ m of clear water had been added above the algae.

   ```courbe
   x: 0 ; 50
   y: 0 ; 100
   grille: 5 ; 10
   axes: x = Depth (m) ; y = Light (%)
   f(x) = 100*e^(-0.1*x) sur [0 ; 50]   bleu nom=L
   g(x) = 100*e^(-0.5*x) sur [0 ; 3]   orange
   h(x) = 100*e^(-1.2-0.1*x) sur [3 ; 50]   orange nom=T
   taille: grande
   description: Two curves start from the point (0 ; 100) and go down towards the x-axis. In blue, the light L in the clear lake. In orange, the light T after the storm: it drops very quickly down to depth 3, where it is about 22.3, then goes down more slowly, always below the blue curve.
   ```

5. The law gives $R(x)=100\,e^{-0.35x}$ and $B(x)=100\,e^{-0.02x}$. We calculate the quotient:

   $$\dfrac{B(x)}{R(x)}=e^{-0.02x+0.35x}=e^{0.33x}$$

   It is greater than or equal to ~100~ when $x\geqslant\dfrac{\ln(100)}{0.33}$. **This is the case from about ~13.96~ m.**

   ```courbe
   x: 0 ; 25
   y: 0 ; 100
   grille: 5 ; 10
   axes: x = Depth (m) ; y = Light (%)
   f(x) = 100*e^(-0.35*x) sur [0 ; 25]   rouge pointillé nom=R
   g(x) = 100*e^(-0.02*x) sur [0 ; 25]   bleu nom=B
   taille: grande
   description: Two curves start from the point (0 ; 100). The one for red, R, dotted, drops very quickly and almost touches the x-axis from depth 15 onwards. The one for blue, B, solid, goes down slowly and is still about 61 at depth 25.
   ```

   At ~20~ m, $R(20)=100\,e^{-7}\approx0.09$: less than ~0.1~% of the red light remains, while about ~67.0~% of the blue light remains. **The fish reflects only red light, and it now receives almost none: it looks almost black.**

   The light from the lamp travels ~2~ m through the water, ~1~ m to the fish and ~1~ m back. The fraction of red light remaining is $e^{-0.35\times2}=e^{-0.7}\approx0.497$. **About ~49.7~% of the red light from the lamp remains: the diver sees the red colour of the fish reappear.**
