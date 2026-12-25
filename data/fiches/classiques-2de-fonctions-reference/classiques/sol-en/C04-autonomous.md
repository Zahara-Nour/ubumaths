The idea is that the period and the distance are not proportional: the square of one is equal to the cube of the other.

1. For the Earth, $\dfrac{T}{a}=1$. For Jupiter, $\dfrac{T}{a}=\dfrac{11.86}{5.203}$, that is $\dfrac{T}{a}\approx2.28$. **The period is not proportional to the distance.**

   | | Mercury | Venus | Earth |
   | --- | --- | --- | --- |
   | $a^3$ | $0.0580$ | $0.378$ | $1$ |
   | $T^2$ | $0.0581$ | $0.378$ | $1$ |

   | | Mars | Jupiter | Saturn |
   | --- | --- | --- | --- |
   | $a^3$ | $3.54$ | $141$ | $867$ |
   | $T^2$ | $3.54$ | $141$ | $867$ |

   **We conjecture that ~T^2=a^3~.** Since ~T~ and ~a~ are positive:

   $$\begin{align*} T &= \sqrt{a^3} \\ &= \sqrt{a^2\times a} \\ &= a\sqrt{a} \end{align*}$$

   **$T=a\sqrt{a}$.**

2. Consider two planets at distances ~a~ and ~b~, with ~0<a<b~. The cube function is increasing, so ~a^3<b^3~. The square root function is increasing, so $\sqrt{a^3}<\sqrt{b^3}$. **The planet farther from the Sun has the longer period.**

   We replace ~a~ with ~4a~: $4a\sqrt{4a}=4a\times2\sqrt{a}$, that is $8a\sqrt{a}$. **When the distance is multiplied by ~4~, the period is multiplied by ~8~.**

   For Uranus, $19.2\sqrt{19.2}\approx84$. **Its period is about ~84~ years.**

   For the comet, $76^2=5\,776$, so $a^3=5\,776$. With a calculator, $17.94^3\approx5\,773.9$ and $17.95^3\approx5\,783.5$. So ~17.94^3<a^3<17.95^3~. The cube function is increasing, so **~17.94<a<17.95~**.

3. The orbit is a circle of length $2\pi a$ au, covered in $a\sqrt{a}$ years. So the average speed, in au per year, is:

   $$\dfrac{2\pi a}{a\sqrt{a}}=\dfrac{2\pi}{\sqrt{a}}$$

   For the Earth, ~a=1~: this speed is $2\pi$ au per year, that is about ~29.8~ km/s. For another planet, it is divided by $\sqrt{a}$. **So $w(a)=\dfrac{29.8}{\sqrt{a}}$.**

   Let ~0<a<b~. The square root function is increasing, so $0<\sqrt{a}<\sqrt{b}$. The reciprocal function is decreasing on $]0\,;+\infty[$, so $\dfrac{1}{\sqrt{a}}>\dfrac{1}{\sqrt{b}}$. We multiply by ~29.8~, which is positive: ~w(a)>w(b)~. **The farther a planet is from the Sun, the slower it is.**

   For Mercury, $\dfrac{29.8}{\sqrt{0.387}}\approx47.9$. For Jupiter, $\dfrac{29.8}{\sqrt{5.203}}\approx13.1$. **Mercury travels at about ~47.9~ km/s and Jupiter at about ~13.1~ km/s.**

4. For the Moon, ~27.3^2=c*r^3~, with $r=384\,400$. The satellite is at distance $\dfrac{r}{x}$ and its period is ~1~ day, so:

   $$1^2=c\times\left(\dfrac{r}{x}\right)^3$$

   That is $1=\dfrac{c\times r^3}{x^3}$, so $x^3=c\times r^3$. Now $c\times r^3=27.3^2$, so ~x^3=27.3^2=745.29~.

   With a calculator, $9.06^3\approx743.7$ and $9.07^3\approx746.1$. The cube function is increasing, so **~9.06<x<9.07~**.

   $\dfrac{384\,400}{9.06}\approx42\,428$ and $\dfrac{384\,400}{9.07}\approx42\,381$. The satellite is about $42\,400$ km from the centre of the Earth. Now $42\,400-6\,371=36\,029$. **Its altitude is about $36\,000$ km.**
