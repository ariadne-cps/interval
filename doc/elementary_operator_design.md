# Elementary operator compatibility and interval semantics

## EOP-03 — Native interval operations and Numeric propagation (18 December 2026)

Numeric EOP-01 and EOP-02, followed by the maintainer's formatting
commit 168bee126bed5aba2850b3e73346dc3f2ef7d1bd, correct the shared
operator derivatives, extend the transcendental variant with Asin/Acos,
and remove the global dyadic tags. This increment adopts that dependency.
The existing DP/MP upper-interval C++ operations already cover the
elementary unary, binary, integer power and fused multiply-add operations.
Do not reinterpret Interval as a numerical Bounds object: notably its
geometric sqrt returns the hull of both inverse branches of sqr, while
the principal root used in a derivative certificate belongs to Bounds.
Log restricts to positive arguments, Asin/Acos clip to [-1,1], and the
interval hull can be unbounded when reciprocal/tangent cross a pole.
An enclosure of a partially defined function does not certify regularity
over the original model range; Function must separately enforce domains.

Keep the existing kernels and no-throw tests. Add DP/MP128 endpoint tests,
native scalar comparisons, analytic arithmetic and boundary references,
and explicit instantiation of the expanded unary variants, binary
elementary variant, integer powers and ternary arithmetic dispatch.
Python previously registered the DP interval classes but not MP interval
classes, and omitted direct abs/min/max/fma on upper intervals. Register
the corresponding MP exact/upper/lower/approximate interval types with
native precision, generic template keys and conversions, plus the same
implemented elementary arithmetic for both upper interval types. Do not
claim arithmetic parity for the other interval representations.
Retain existing DP aliases and Python signatures. Correct the C++ MP
exact-interval class name. Add DP/MP Python semantic tests and matched
tutorial examples. No new numerical kernel or approximation algorithm.

The two/_2 migration audit identifies only local variables two in the
C++ and Python Interval tutorials; preserve them. No global tag use
identified in the indexed Interval sources. No other dependency changes.
The formatted Numeric gate is mandatory before publication; Interval
functional gates and the maintainer's apply-format checkpoint precede
Algebra. No local build or apply-format.
