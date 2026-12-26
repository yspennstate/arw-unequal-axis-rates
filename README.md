# The critical density of activated random walk with unequal axis rates on the square lattice

Yitzchak Shmalo

Zenodo: https://doi.org/10.5281/zenodo.24473704

Consider activated random walk on Z^2 in which each active particle steps along the horizontal axis with probability h
and along the vertical axis with probability 1 - h, in either direction with equal chance, for a fixed h in (0, 1). The
critical density is strictly less than one for every finite sleep rate, and it tends to zero as the sleep rate tends to
zero. Every unbiased nearest-neighbour jump law on Z^2 has this form, which answers a question of Rolla. For the simple
walk (h = 1/2) both statements are due to Forien and Gaudilliere, Hu, and Asselah, Forien and Gaudilliere.

- `main.tex`, [`main.pdf`](main.pdf): the paper.
- `checks/torus_check.py`: an exact rational computation, on the 3 x 3 and 4 x 4 tori and for h in {1/5, 1/50, 4/5},
  of the probability that the walk started at the origin reaches each other site before returning, compared with the
  same probability for the simple walk. The ratio is at least 2 min(h, 1 - h) in every case, as Lemma 3.1 states. It
  needs Python 3 and nothing else.

See `CREDITS.md` for the work this paper builds on.
