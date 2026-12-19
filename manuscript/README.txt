Answering Dingying Ma's distinct-powers question for generator classes of size at most seven
Haobo Ma and Wenlin Zhang
Creative Commons Attribution 4.0 International (CC BY 4.0)
https://creativecommons.org/licenses/by/4.0/

Build the complete manuscript with Tectonic 0.17.0 using
    tectonic note.tex
Alternatively run pdflatex note.tex twice with Latin Modern and the packages
in the preamble. The bibliography is part of note.tex.

Run python3 verify.py with Python 3.9 or later and compare the lines with
checker-output.txt. Each line gives the left list, its matched right list
and the coordinate sums modulo d. The script checks the three odd-order
identity matchings, the order-six witness and all ten entries of the
order-eight table in Proposition 4. It reads the latter eleven witnesses
from note.tex. The Latin-array bounds come from Best et al., Section 4,
Table 1. The reduction to these cyclic cases and the allocation of exponents
are proved in the text.

Corollary 2 has the following formal coverage.
MaDistinctPowersFour.result gives the bound four for every positive n.
https://github.com/the-omega-institute/trureturing/blob/63b025c1ec4b0af76a3f9fa50ef642af16f8d1bf/D5/S3/FiniteGroups/SubsetProducts/MaDistinctPowersFour.lean
MaDistinctPowersSeven.result gives the unrestricted case n = 7.
https://github.com/the-omega-institute/trureturing/blob/34d48b5e4a983719246581137825d3dfd8d0a45c/D5/S3/FiniteGroups/SubsetProducts/MaDistinctPowersSeven.lean
Theorem 1 gives the bound seven for all n by a written proof.
