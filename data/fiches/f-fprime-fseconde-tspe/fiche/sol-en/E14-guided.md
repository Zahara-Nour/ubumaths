The two rows do not say the same thing: I read the **sign** of ~f'~, so I get the **variations** of ~f~ (and its extrema); I read the **sign** of ~f''~, so I get the **convexity** of ~f~ (and its points of inflection). In both cases, what matters is not that a row is zero, but that it **changes sign**.

1.

   | | ~x=0~ | ~x=3~ | ~x=5~ |
   | --- | --- | --- | --- |
   | ~f'~ is zero? | yes | no | yes |
   | ~f'~ changes sign? | yes | no | no |
   | local extremum of ~f~? | **yes** | **no** | **no** |
   | ~f''~ is zero? | yes | yes | yes |
   | ~f''~ changes sign? | no | yes | yes |
   | point of inflection? | **no** | **yes** | **yes** |

   I read the row of ~f'~ around each value, so I get the extrema of ~f~; I read the row of ~f''~, so I get the points of inflection. At ~0~: ~f'~ goes from $-$ to $+$, ~f''~ stays $+$. At ~3~: ~f'~ stays $+$, ~f''~ goes from $+$ to $-$. At ~5~: ~f'~ stays $+$, ~f''~ goes from $-$ to $+$.

2. I read the **sign** of ~f'~, so I get the **variations** of ~f~: ~f'(x)<0~ on $]-1\,;0[$, so ~f~ is decreasing on $[-1\,;0]$; ~f'(x)>=0~ on $[0\,;6]$ (it is zero only at ~0~ and ~5~), so ~f~ is increasing on $[0\,;6]$. ~f'~ changes sign only at ~0~, from $-$ to $+$: on $]-1\,;6[$, ~f~ has **only one local extremum, a minimum at ~0~**.

   I read the **sign** of ~f''~, so I get the **convexity** of ~f~: ~f~ is convex on $[-1\,;3]$, concave on $[3\,;5]$, convex on $[5\,;6]$. ~f''~ changes sign at ~3~ and at ~5~: the curve of ~f~ has **two points of inflection, with ~x~-coordinates ~3~ and ~5~**.

   > [!attention] **A zero is not enough: there must be a change of sign.** An extremum of ~f~ is a change of sign of ~f'~; a point of inflection is a change of sign of ~f''~.

   At ~0~, we have both ~f'(0)=0~ and ~f''(0)=0~, and yet it is a **minimum** and **not** a point of inflection: ~f'~ changes sign, ~f''~ does not.

3.
   a. ~f'(5)=0~, but ~f'~ is positive just before ~5~ and just after: it **does not change sign**. ~f~ is increasing on $[3\,;5]$ and on $[5\,;6]$, so increasing on $[3\,;6]$: **no extremum at ~5~**. Trap: a zero of ~f'~ is not enough.
   b. ~f''(0)=0~, but ~f''~ is positive just before ~0~ and just after: it **does not change sign**. ~f~ is convex on $[-1\,;0]$ and on $[0\,;3]$, so convex on $[-1\,;3]$: **no point of inflection at ~0~** (it is even a minimum of ~f~). Trap: a zero of ~f''~ is not enough.

4. ~f'(5)=0~: the tangent at the point with ~x~-coordinate ~5~ is **horizontal**. And ~f''~ changes sign at ~5~: it is a point of inflection, the curve **crosses** its horizontal tangent. It is a **point of inflection with a horizontal tangent**: the curve goes up, flattens out at ~5~, then goes up again, with no extremum.

For information, a suitable function is ~f(x)=x^6/6-2x^5+(25x^4)/4~, with ~f'(x)=x^3(x-5)^2~ and ~f''(x)=5x^2(x-3)(x-5)~.
