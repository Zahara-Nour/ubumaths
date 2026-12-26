"""Écrit les 4 modèles neufs du chantier series-tspe-integrales (Terminale spécialité, « Mesurer une aire, mesurer
une variation : le calcul intégral ») dans scripts/questions/tspe-series-integrales/.

Phase 0 : docs/archive/wip/series-tspe-integrales-progress.md, section « Lot des modèles : phase 0 », N1 à N4 (validée par
David le 2026-12-15). Briques reprises de docs/wip/questions/series-tspe-equa-diff.py.

Formes : cartes (`courseCard`, modèle à part) ; Méthodes = choix simple, sans calcul (pas d'erreur prévue : le
piège de chaque option est dit dans la correction). Un coup de pouce par variation.

Usage : python3 docs/wip/questions/series-tspe-integrales.py scripts/questions/tspe-series-integrales
"""
import json
import os
import sys

DOSSIER = sys.argv[1]


def spec(desc, vi, answers, status):
    return {'description': desc, 'variationIndex': vi, 'variables': {},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': {'status': status}}


def modele(title, noeud, point, level, variations, specs, description, cours=False, carte=False, delay=30):
    opts = {}
    if cours:
        opts['courseQuestion'] = True
    if carte:
        opts['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title, 'description': description,
         'grades': ['T_SPE'], 'level': level, 'delay': delay, 'status': 'draft'}
    if opts:
        m['options'] = opts
    m.update({'shared': {}, 'variations': variations, 'testSpecs': specs})
    return m


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def choix(enonce, bonne, autres, steps, hint):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps}, 'hint': hint}


def specs_choix(vi, juste, erreurs):
    out = [spec(juste, vi, '0', 'correct')]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect'))
    return out


N_LIN = "Intégration > Calcul d'intégrales > linéarité"
N_IPP = "Intégration > Calcul d'intégrales > intégration par parties"
N_SUITES = "Intégration > Calcul d'intégrales > suites d'intégrales"

MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


I = r'\displaystyle\int'

# =============================================================================================
# N1 — Carte : linéarité et positivité de l'intégrale
# =============================================================================================

VERSO_N1 = [
    r"$f$ et $g$ sont continues sur un intervalle $I$, $a$ et $b$ sont dans $I$, $\alpha$ et $\beta$ sont"
    r" des réels.",
    r"**Linéarité** : $" + I + r"_a^b\left(\alpha f(x)+\beta g(x)\right)\mathrm{d}x=\alpha" + I
    + r"_a^b f(x)\,\mathrm{d}x+\beta" + I + r"_a^b g(x)\,\mathrm{d}x$.",
    r"**Positivité** : si $a\leqslant b$ et $f(x)\geqslant0$ pour tout $x$ de $[a;b]$, alors $" + I
    + r"_a^b f(x)\,\mathrm{d}x\geqslant0$.",
    r"**Intégration des inégalités** : si $a\leqslant b$ et $f(x)\leqslant g(x)$ pour tout $x$ de $[a;b]$,"
    r" alors $" + I + r"_a^b f(x)\,\mathrm{d}x\leqslant" + I + r"_a^b g(x)\,\mathrm{d}x$.",
    r"Attention : il faut $a\leqslant b$ ; et la réciproque est fausse, une intégrale positive ne dit pas que"
    r" $f$ est positive.",
    r"Exemple : si $" + I + r"_a^b f=3$ et $" + I + r"_a^b g=-1$, alors $" + I
    + r"_a^b\left(2f-g\right)=2\times3-(-1)=7$.",
    r"Exemple : sur $[0;1]$, $0\leqslant x^2\leqslant x$, donc $0\leqslant" + I
    + r"_0^1 x^2\,\mathrm{d}x\leqslant" + I + r"_0^1 x\,\mathrm{d}x=\dfrac{1}{2}$."]
ajouter('N1-cours-carte-linearite-positivite', modele(
    "Cours : linéarité et positivité de l'intégrale (carte)", N_LIN, 'TSPE-480', 1,
    [carte_v(r"Énonce la linéarité de l'intégrale, sa positivité et l'intégration des inégalités. Quelle"
             r" condition sur les bornes faut-il ?", VERSO_N1,
             r"Pense à l'aire : une fonction positive a une aire positive, si l'on va de gauche à droite."),
     carte_v(r"On sait que $" + I + r"_a^b f(x)\,\mathrm{d}x=3$ et $" + I + r"_a^b g(x)\,\mathrm{d}x=-1$."
             r" Que vaut $" + I + r"_a^b\left(2f(x)-g(x)\right)\mathrm{d}x$ ? Et que dire de $" + I
             + r"_0^1 x^2\,\mathrm{d}x$, sachant que $0\leqslant x^2\leqslant x$ sur $[0;1]$ ?", VERSO_N1,
             r"Sépare l'intégrale en deux, puis intègre l'inégalité.")],
    [], "Carte de cours : linéarité, positivité (a ⩽ b), intégration des inégalités, réciproque fausse ;"
    " exemples ∫(2f − g) = 7 et 0 ⩽ ∫₀¹ x² ⩽ 1/2", cours=True, carte=True))

# =============================================================================================
# N2 — Carte : l'intégration par parties
# =============================================================================================

VERSO_N2 = [
    r"$u$ et $v$ sont dérivables sur $[a;b]$, de dérivées $u'$ et $v'$ **continues**. Alors :",
    r"$" + I + r"_a^b u(x)v'(x)\,\mathrm{d}x=\big[u(x)v(x)\big]_a^b-" + I
    + r"_a^b u'(x)v(x)\,\mathrm{d}x$.",
    r"D'où vient la formule : $(uv)'=u'v+uv'$, donc $uv'=(uv)'-u'v$ ; on intègre de $a$ à $b$, et $" + I
    + r"_a^b(uv)'=\big[uv\big]_a^b$.",
    r"On choisit $u$ pour que $u'$ soit plus simple ($u(x)=x$, $u(x)=\ln x$), et $v'$ dont on connaît une"
    r" primitive $v$.",
    r"Exemple : $" + I + r"_0^1 xe^{x}\,\mathrm{d}x$ avec $u(x)=x$, $v'(x)=e^{x}$, donc $u'(x)=1$ et"
    r" $v(x)=e^{x}$ :",
    r"$" + I + r"_0^1 xe^{x}\,\mathrm{d}x=\big[xe^{x}\big]_0^1-" + I + r"_0^1 e^{x}\,\mathrm{d}x=e-(e-1)=1$."]
ajouter('N2-cours-carte-integration-par-parties', modele(
    "Cours : l'intégration par parties (carte)", N_IPP, 'TSPE-484', 1,
    [carte_v(r"Énonce la formule d'intégration par parties, avec ses hypothèses. D'où vient-elle ?", VERSO_N2,
             r"Pars de la dérivée d'un produit $uv$."),
     carte_v(r"Calcule $" + I + r"_0^1 xe^{x}\,\mathrm{d}x$ par une intégration par parties. Que poses-tu"
             r" pour $u$ et $v'$ ?", VERSO_N2,
             r"Choisis $u$ dont la dérivée est plus simple.")],
    [], "Carte de cours : formule ∫ uv′ = [uv] − ∫ u′v, hypothèses (dérivées continues), origine (uv)′ = u′v +"
    " uv′, choix de u et v′ ; exemple ∫₀¹ x eˣ dx = 1", cours=True, carte=True))

# =============================================================================================
# N3 — Méthode : intégration par parties, que poser ?
# =============================================================================================

H_N3 = r"On prend pour $u$ le facteur que la dérivation simplifie, et pour $v'$ celui dont on connaît une primitive."
Q_N3 = r" Sans calculer, que pose-t-on ?"


def p(u, vp):
    return r"$u(x)=" + u + r"$ et $v'(x)=" + vp + r"$"


ajouter('N3-methode-ipp-que-poser', modele(
    'Méthode : intégration par parties, que poser ?', N_IPP, 'TSPE-488', 2,
    [choix(r"On veut calculer $" + I + r"_0^1 xe^{x}\,\mathrm{d}x$ par une intégration par parties." + Q_N3,
           p('x', 'e^{x}'),
           [p('e^{x}', 'x'), p('xe^{x}', '1'), r"aucune intégration par parties : une primitive est $xe^{x}$"],
           [r"Avec $u(x)=x$, $u'(x)=1$ : il reste $" + I + r"_0^1 e^{x}\,\mathrm{d}x$, que l'on sait calculer.",
            r"Le piège : $u(x)=e^{x}$ et $v'(x)=x$ donne $v(x)=\dfrac{x^2}{2}$, et l'intégrale qui reste,"
            r" $" + I + r"\dfrac{x^2}{2}e^{x}\,\mathrm{d}x$, est plus compliquée. Et $xe^{x}$ a pour dérivée"
            r" $(x+1)e^{x}$, pas $xe^{x}$."], H_N3),
     choix(r"On veut calculer $" + I + r"_1^e\ln(x)\,\mathrm{d}x$ par une intégration par parties." + Q_N3,
           p(r'\ln(x)', '1'),
           [p('1', r'\ln(x)'), p(r'\ln(x)', r'\ln(x)'), r"aucune intégration par parties : une primitive de"
            r" $\ln$ est $\dfrac{1}{x}$"],
           [r"Avec $u(x)=\ln(x)$ et $v'(x)=1$ : $u'(x)=\dfrac{1}{x}$, $v(x)=x$, et il reste $" + I
            + r"_1^e 1\,\mathrm{d}x$.",
            r"Le piège : $v'(x)=\ln(x)$ demande une primitive de $\ln$, celle que l'on cherche. Et"
            r" $\dfrac{1}{x}$ est la **dérivée** de $\ln$, pas une primitive."], H_N3),
     choix(r"On veut calculer $" + I + r"_1^e x\ln(x)\,\mathrm{d}x$ par une intégration par parties." + Q_N3,
           p(r'\ln(x)', 'x'),
           [p('x', r'\ln(x)'), p(r'x\ln(x)', '1'), p('1', r'x\ln(x)')],
           [r"Avec $u(x)=\ln(x)$ et $v'(x)=x$ : $u'(x)=\dfrac{1}{x}$, $v(x)=\dfrac{x^2}{2}$, et il reste $" + I
            + r"_1^e\dfrac{x}{2}\,\mathrm{d}x$.",
            r"Le piège : $u(x)=x$ simplifie $x$, mais demande une primitive de $\ln$. Ici c'est $\ln$ que la"
            r" dérivation simplifie."], H_N3),
     choix(r"On veut calculer $" + I + r"_0^{\pi}x\cos(x)\,\mathrm{d}x$ par une intégration par parties."
           + Q_N3,
           p('x', r'\cos(x)'),
           [p(r'\cos(x)', 'x'), p('x', r'\sin(x)'), p(r'x\cos(x)', '1')],
           [r"Avec $u(x)=x$ et $v'(x)=\cos(x)$ : $u'(x)=1$, $v(x)=\sin(x)$, et il reste $" + I
            + r"_0^{\pi}\sin(x)\,\mathrm{d}x$.",
            r"Le piège : $v'(x)=\sin(x)$ ne figure pas dans l'intégrale ; et $u(x)=\cos(x)$ fait monter la"
            r" puissance de $x$."], H_N3),
     choix(r"On veut calculer $" + I + r"_0^1 2xe^{x^2}\,\mathrm{d}x$. Quelle démarche choisir ?",
           r"aucune intégration par parties : c'est la forme $u'e^{u}$, de primitive $e^{x^2}$",
           [p('x', r'2e^{x^2}'), p(r'e^{x^2}', '2x'), p('2x', r'e^{x^2}')],
           [r"Avec $u(x)=x^2$, $u'(x)=2x$ : l'intégrande est $u'e^{u}$, et une primitive est $e^{x^2}$. Donc"
            r" $" + I + r"_0^1 2xe^{x^2}\,\mathrm{d}x=e-1$.",
            r"Le piège : une intégration par parties demande une primitive de $e^{x^2}$ ou de $2e^{x^2}$, que"
            r" l'on ne connaît pas. On reconnaît d'abord une forme connue."], H_N3)],
    specs_choix(0, 'u = x, v′ = eˣ', ['u = eˣ, v′ = x', 'u = x eˣ, v′ = 1', 'primitive x eˣ'])
    + specs_choix(1, 'u = ln x, v′ = 1', ['u = 1, v′ = ln x', 'u = v′ = ln x', 'primitive 1/x'])
    + specs_choix(2, 'u = ln x, v′ = x', ['u = x, v′ = ln x', 'u = x ln x, v′ = 1', 'u = 1, v′ = x ln x'])
    + specs_choix(3, 'u = x, v′ = cos x', ['u = cos x, v′ = x', 'u = x, v′ = sin x', 'u = x cos x, v′ = 1'])
    + specs_choix(4, 'forme u′eᵘ', ['u = x, v′ = 2e^(x²)', 'u = e^(x²), v′ = 2x', 'u = 2x, v′ = e^(x²)']),
    "Choisir u et v′ sans calculer : x eˣ, ln x, x ln x, x cos x ; et 2x e^(x²), forme u′eᵘ, sans intégration"
    " par parties", delay=45))

# =============================================================================================
# N4 — Méthode : étudier une suite d'intégrales
# =============================================================================================

H_N4 = r"Chaque question sur $(I_n)$ a sa démarche : signe d'une différence, encadrement, ou intégration par parties."
DEF_N4 = r"Pour tout entier naturel $n$, on pose $I_n=" + I + r"_0^1 x^n e^{-x}\,\mathrm{d}x$. "
ajouter('N4-methode-etudier-suite-integrales', modele(
    "Méthode : étudier une suite d'intégrales", N_SUITES, 'TSPE-491', 2,
    [choix(DEF_N4 + r"On veut le sens de variation de $(I_n)$. Quelle démarche choisir ?",
           r"écrire $I_{n+1}-I_n=" + I + r"_0^1 x^n(x-1)e^{-x}\,\mathrm{d}x$ et trouver son signe par la"
           r" positivité de l'intégrale",
           [r"calculer $I_0$ et $I_1$, puis conclure",
            r"dériver $x\mapsto x^n e^{-x}$ et étudier son signe",
            r"montrer que $I_n\geqslant0$ pour tout $n$"],
           [r"Par linéarité, $I_{n+1}-I_n=" + I + r"_0^1 x^n(x-1)e^{-x}\,\mathrm{d}x$. Sur $[0;1]$,"
            r" $x-1\leqslant0$, donc l'intégrande est négatif et $I_{n+1}-I_n\leqslant0$ : $(I_n)$ est"
            r" décroissante.",
            r"Le piège : deux termes ne donnent pas le sens de variation ; le signe de $I_n$ non plus ; et le"
            r" sens de variation de l'intégrande en $x$ ne dit rien de la suite en $n$."], H_N4),
     choix(DEF_N4 + r"On veut la limite de $(I_n)$. Quelle démarche choisir ?",
           r"encadrer $I_n$, par exemple $0\leqslant I_n\leqslant" + I + r"_0^1 x^n\,\mathrm{d}x"
           r"=\dfrac{1}{n+1}$, puis le théorème des gendarmes",
           [r"calculer la limite de $x^n e^{-x}$ quand $n$ tend vers $+\infty$, pour tout $x$, et l'intégrer",
            r"montrer que $(I_n)$ est décroissante : elle tend alors vers $0$",
            r"calculer $I_n$ par une primitive de $x^n e^{-x}$"],
           [r"Sur $[0;1]$, $0\leqslant e^{-x}\leqslant1$, donc $0\leqslant x^n e^{-x}\leqslant x^n$. En"
            r" intégrant : $0\leqslant I_n\leqslant\dfrac{1}{n+1}$, et par les gendarmes $I_n\to0$.",
            r"Le piège : une suite décroissante et minorée converge, mais pas forcément vers $0$ ; et passer à"
            r" la limite sous l'intégrale n'est pas au programme."], H_N4),
     choix(DEF_N4 + r"On veut une relation entre $I_{n+1}$ et $I_n$. Quelle démarche choisir ?",
           r"une intégration par parties sur $I_{n+1}$, avec $u(x)=x^{n+1}$ et $v'(x)=e^{-x}$",
           [r"la linéarité : $I_{n+1}=" + I + r"_0^1 x\times x^n e^{-x}\,\mathrm{d}x=xI_n$",
            r"la relation de Chasles entre $[0;n]$ et $[n;n+1]$",
            r"la positivité de l'intégrale"],
           [r"Avec $u(x)=x^{n+1}$, $u'(x)=(n+1)x^n$, et $v(x)=-e^{-x}$ : $I_{n+1}=\big[-x^{n+1}e^{-x}\big]_0^1"
            r"+(n+1)" + I + r"_0^1 x^n e^{-x}\,\mathrm{d}x=-e^{-1}+(n+1)I_n$.",
            r"Le piège : $x$ est la variable d'intégration, on ne peut pas le sortir de l'intégrale ; et"
            r" Chasles découpe les bornes, ici fixes."], H_N4)],
    specs_choix(0, 'signe de Iₙ₊₁ − Iₙ', ['deux termes', "signe de la dérivée de l'intégrande", 'Iₙ ⩾ 0'])
    + specs_choix(1, 'encadrer puis gendarmes', ['limite sous l\'intégrale', 'décroissante donc 0',
                                                 'primitive de xⁿe⁻ˣ'])
    + specs_choix(2, 'intégration par parties', ['x sorti de l\'intégrale', 'Chasles', 'positivité']),
    "Choisir la démarche sur Iₙ = ∫₀¹ xⁿe⁻ˣ dx : sens de variation (signe de Iₙ₊₁ − Iₙ), limite (encadrement et"
    " gendarmes), relation de récurrence (intégration par parties)", delay=45))


def sans_echappement(x):
    """Les chaînes brutes r'…\\'…' gardent la barre oblique devant l'apostrophe : on la retire."""
    if isinstance(x, str):
        return x.replace("\\'", "'")
    if isinstance(x, list):
        return [sans_echappement(v) for v in x]
    if isinstance(x, dict):
        return {k: sans_echappement(v) for k, v in x.items()}
    return x


def ecrire(nom, m):
    m = sans_echappement(m)
    os.makedirs(DOSSIER, exist_ok=True)
    chemin = os.path.join(DOSSIER, nom + '.json')
    if os.path.exists(chemin):
        with open(chemin, encoding='utf-8') as f:
            ancien = json.load(f)
        if 'id' in ancien:
            m = {'id': ancien['id'], **m}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


for nom, m in MODELES:
    ecrire(nom, m)
print(len(MODELES), 'modèles écrits dans', DOSSIER)
