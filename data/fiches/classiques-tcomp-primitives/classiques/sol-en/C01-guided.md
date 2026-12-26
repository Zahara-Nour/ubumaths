We divide the water into thinner and thinner layers: this gives a differential equation of the form $y'=ay$. Its solutions are exponentials, and the logarithm gives the depths we are looking for.

1.
   a. Here, ~k h=0.1*1=0.1~: **each layer absorbs ~10~% of the light it receives**. It lets ~90~% through. The successive values form a geometric sequence with first term ~100~ and common ratio ~0.9~. **After ~n~ layers, ~100*0.9^n~ remains.**

      The depth ~10~ m corresponds to ~10~ layers: $100\times0.9^{10}\approx34.87$. **About ~34.87~% of the light remains.**

   b. For each layer, we multiply by ~1-0.1h~:

      | Thickness | Absorbed | Layers | Remaining at $10$ m |
      | --- | --- | --- | --- |
      | $0.5$ m | $5$% | $20$ | $100\times0.95^{20}\approx35.85$ |
      | $0.1$ m | $1$% | $100$ | $100\times0.99^{100}\approx36.60$ |

      **About ~35.85~% remains with layers ~0.5~ m thick, and ~36.60~% with layers ~0.1~ m thick.** The result changes less and less.

   c. The layer receives ~L(x)~ and absorbs approximately $0.1\,h\,L(x)$. The light decreases by this amount, so:

      $$L(x+h)-L(x)\approx-0.1\,h\,L(x)$$

      We divide by ~h~, which is strictly positive:

      $$\dfrac{L(x+h)-L(x)}{h}\approx-0.1\,L(x)$$

      The thinner the layer, the better the approximation. When ~h~ tends to ~0~, the quotient tends to $L'(x)$. **So the function ~L~ satisfies the differential equation $L'(x)=-0.1\,L(x)$.**

      The calculation by layers is **Euler's method**: we replace the curve with short line segments, moving forward by ~h~ each time.

2.
   a. The equation is of the form $y'=ay$, with ~a=-0.1~. Its solutions are the functions $x\mapsto C e^{-0.1x}$, where ~C~ is a real number. Now ~L(0)=100~, so $C e^0=100$ and ~C=100~. **For all ~x>=0~, $L(x)=100\,e^{-0.1x}$.**
   b. We have $L(10)=100\,e^{-1}$, that is **$L(10)\approx36.79$**. The three results of question 1), ~34.87~, ~35.85~ and ~36.60~, get closer to it as the layers get thinner. They are slightly too small: the calculation by layers assumes that the whole layer receives as much light as its top, so it absorbs too much.
   c. We have $L'(x)=-0.1\,L(x)=-10\,e^{-0.1x}$, which is strictly negative: **~L~ is strictly decreasing**. When ~x~ tends to $+\infty$, $-0.1x$ tends to $-\infty$, so $e^{-0.1x}$ tends to ~0~. **The limit of ~L~ at $+\infty$ is ~0~.**

      An exponential is always strictly positive. **In this model, the light decreases without ever reaching zero.**

   d. We solve ~L(x)=50~:

      $$\begin{align*} 100\,e^{-0.1x} &= 50 \\ e^{-0.1x} &= \dfrac{1}{2} \\ -0.1x &= -\ln(2) \\ x &= 10\ln(2) \end{align*}$$

      So **$a=10\ln(2)\approx6.93$ m**. For all ~x>=0~:

      $$\begin{align*} L(x+a) &= 100\,e^{-0.1x-0.1a} \\ &= 100\,e^{-0.1x}\times e^{-\ln(2)} \\ &= \dfrac{L(x)}{2} \end{align*}$$

      **Every ~6.93~ m, the light is divided by ~2~.** At depth ~2a~, about ~13.86~ m, half of the half remains: **~25~%, and not ~0~**.

3.
   a. We are looking for the values of ~x~ such that ~L(x)>=1~. The natural logarithm function is strictly increasing, so:

      $$\begin{align*} 100\,e^{-0.1x} &\geqslant 1 \\ e^{-0.1x} &\geqslant \dfrac{1}{100} \\ -0.1x &\geqslant -\ln(100) \\ x &\leqslant 10\ln(100) \end{align*}$$

      **In the clear lake, algae can live down to a depth of $10\ln(100)\approx46.05$ m.**

   b. We replace ~0.1~ with ~k~ in the reasoning of questions 1) and 2): at depth ~x~, $100\,e^{-kx}$ remains. The condition $100\,e^{-kx}\geqslant1$ is equivalent to $-kx\geqslant-\ln(100)$. Since ~k>0~, this gives $x\leqslant\dfrac{\ln(100)}{k}$. **The maximum depth is $\dfrac{\ln(100)}{k}$ metres.** The more the water absorbs, the smaller it is.
   c. We replace ~k~ with $\dfrac{1.7}{s}$. The maximum depth is:

      $$\dfrac{\ln(100)}{k}=\dfrac{\ln(100)}{1.7}\times s\approx2.7\,s$$

      **Algae can live down to about ~2.7~ times the depth at which the disc disappears.**

      At depth ~s~, we have ~k s=1.7~. So $100\,e^{-1.7}\approx18.3$ remains. **Whatever the water, about ~18.3~% of the light remains where the disc disappears.**

   d. We have $k=\dfrac{1.7}{2}$, that is **~k=0.85~**. The maximum depth is $\dfrac{\ln(100)}{0.85}\approx5.42$. **In this pond, algae can live down to about ~5.42~ m**, compared with ~46~ m in the clear lake.

4.
   a. On $[0\,;3]$, ~k=0.5~ and ~T(0)=100~, so **$T(x)=100\,e^{-0.5x}$**. At the bottom of the cloudy layer, $T(3)=100\,e^{-1.5}$, that is **$T(3)\approx22.3$**. Within ~3~ m, the cloudy water has absorbed more than three quarters of the light.
   b. For ~x>=3~, the water is clear: **$T'(x)=-0.1\,T(x)$**. So $T(x)=C e^{-0.1x}$, where ~C~ is a real number. The initial condition is given at ~3~:

      $$\begin{align*} C e^{-0.3} &= 100\,e^{-1.5} \\ C &= 100\,e^{-1.5}\times e^{0.3} \\ C &= 100\,e^{-1.2} \end{align*}$$

      **For all ~x>=3~, $T(x)=100\,e^{-1.2-0.1x}$.**

   c. For ~x>=3~, we solve ~T(x)>=1~:

      $$\begin{align*} e^{-1.2-0.1x} &\geqslant \dfrac{1}{100} \\ -1.2-0.1x &\geqslant -\ln(100) \\ 0.1x &\leqslant \ln(100)-1.2 \\ x &\leqslant 10\ln(100)-12 \end{align*}$$

      **After the storm, algae can live down to $10\ln(100)-12\approx34.05$ m. They have lost ~12~ m.**

      In clear water, $100\,e^{-1.5}$ remains when ~0.1x=1.5~, that is ~x=15~. **The ~3~ m of cloudy water absorb as much light as ~15~ m of clear water.** It is as if ~15-3=12~ m of clear water had been added above the algae.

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

      The curve of ~T~ is made of two pieces, which meet at depth ~3~. The second one is the curve of ~L~, shifted ~12~ m to the left.

5.
   a. We apply the law with each coefficient: **$R(x)=100\,e^{-0.35x}$ and $B(x)=100\,e^{-0.02x}$**.

      | Depth | Red | Blue |
      | --- | --- | --- |
      | $5$ m | $R(5)\approx17.4$ | $B(5)\approx90.5$ |
      | $20$ m | $R(20)\approx0.09$ | $B(20)\approx67.0$ |

      **At ~20~ m, about two thirds of the blue light remains, and almost no red light.**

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

   b. We use the properties of the exponential function:

      $$\dfrac{B(x)}{R(x)}=e^{-0.02x+0.35x}=e^{0.33x}$$

      This quotient is greater than or equal to ~100~ when $0.33x\geqslant\ln(100)$, so when $x\geqslant\dfrac{\ln(100)}{0.33}$. **From about ~13.96~ m, the proportion of blue light remaining is at least ~100~ times the proportion of red light.** This is why everything looks blue deep down.

   c. At ~20~ m, less than ~0.1~% of the red light at the surface remains. **The fish reflects only red light, and it now receives almost none: it reflects almost no light and looks almost black.**
   d. The light from the lamp travels ~1~ m to the fish and ~1~ m back, so ~2~ m through the water. The fraction of red light remaining is $e^{-0.35\times2}=e^{-0.7}\approx0.497$. **About ~49.7~% of the red light from the lamp remains after this journey.** This light has not passed through ~20~ m of water: **the diver sees the red colour of the fish reappear**.
