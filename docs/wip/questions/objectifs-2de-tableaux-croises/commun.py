"""Brique commune à g1.py et g2.py : `poser` avec des guillemets jamais séparés de leur mot en bout de ligne."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

from objectifs_ajustement_commun import EFFECTIFS, FREQUENCES, bon, choix, croise, ev, gras, ouvrir, rep  # noqa: E402,F401
from objectifs_ajustement_commun import poser as _poser  # noqa: E402


def lier(t):
    return t.replace('« ', '«\u00a0').replace(' »', '\u00a0»')


def poser(enonce, variables, cases, etapes, hint, conditions=()):
    return _poser(lier(enonce), variables, cases, [lier(x) for x in etapes], lier(hint), conditions)
