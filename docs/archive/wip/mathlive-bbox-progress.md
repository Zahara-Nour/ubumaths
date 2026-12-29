---
title: MathLive, corrections de lecture reprises de la 0.112 — journal
---

# MathLive : corrections de lecture reprises de la 0.112

## Terminé le 2026-12-29

- Correction mergée (#4816), en prod avec la 0.191.0.
- Issue publiée : [arnog/mathlive#3199](https://github.com/arnog/mathlive/issues/3199), sans réponse à cette date.
- Reste ailleurs : montée en 0.112 (`docs/pratiques/environnement-de-dev.md`), exposants imbriqués (écart V438).

## Mesures (2026-12-29)

- Rendu identique avant et après sur 1 945 formules de `data/` et du Shtam.
- Environ 670 000 formules tirées au hasard, aucun blocage, 84 ms au pire.

## Texte de l'issue publiée

Titre : Feature request: export `convertLatexToMarkup()` again, for browser use only

```markdown
Thanks for merging #3108, and for the quick security fixes in 0.112.

0.112.0 removed `mathlive/ssr` and the standalone conversion functions. My guess is that this is related to GHSA-vcfc-fm7p-hvv2: on a server, one slow formula blocks every request. Dropping server support makes sense to me, and I am not asking for the Node.js entry point to come back.

Would you consider exporting `convertLatexToMarkup()` again, from the browser build only?

## Why the browser case is different

`<math-span>` already calls this function on the page's main thread, with the parsing limits added in 0.112.1. Exporting it would not add a new way to reach the parser: the same limits would apply.

## What `<math-span>` does not cover

We use `<math-span>` for most static formulas, and it works well. In two cases we need the markup itself:

- **Labels redrawn during a drag.** In an interactive geometry canvas, labels are inside SVG `<foreignObject>` elements and can be recreated on each pointer move. A new `<math-span>` waits for its `IntersectionObserver` before it renders, so the labels flicker. With `convertLatexToMarkup()`, the markup is inserted synchronously.
- **Interactive formulas.** We highlight, measure and move parts of a formula. This needs the markup in the light DOM, where the page's CSS can reach it. The content of `<math-span>` is in a shadow root.

A detached `<math-span>`, with a call to `render()` and a read of its shadow root, might work. But it would depend on the internal structure of the component, and generate the speakable text and the MathML each time.

## Why it matters for upgrades

These two cases are among the main reasons we are still on 0.111.4, so we have to backport the parser fixes ourselves. Other projects that call this function in the browser may be in the same situation.

## Proposal

Export the existing function from `src/public/mathlive.ts`, with `"node": null` unchanged. It is still in the bundle, so the size should barely change.

If you would rather not restore the old name, a static method such as `MathSpanElement.toMarkup(latex, options)` would work just as well for us.

I can open a pull request, with tests, if you agree with the idea.

_This request was written with the help of an AI assistant._
```
