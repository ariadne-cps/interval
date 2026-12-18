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

## EOP-04 — Use native default precision for MP interval literals (18 December 2026)

EOP-03 passed Coverage, Sanitizers and Format, but the platform build
workflows failed. The supplied Clang 16 log reports nine instantiation
errors in interval_submodule.cpp: the literal and string constructors
try to default-construct MultiplePrecision, which requires a bit count.
The failure is in Interval's existing generic binding helpers exposed by
the new MP registrations, not in Numeric's precision type.
Replace all five default-construction sites with the corresponding
RawFloatType<PrecisionType<T>>::get_default_precision() lookup, matching
the C++ Interval conversion constructors. Preserve DP behavior and use
Numeric's current native MP default rather than an arbitrary bit count.
Explicit precision and typed endpoints retain their precision. Add tests
for all four MP interval representations, string/tuple/dict and Dyadic
literal construction, explicit precision, and typed tuples. Compare the
implicit default against the C++ DyadicInterval conversion and check
native endpoints. Keep the EOP-03 tests and all arithmetic unchanged.
No Gitlink, numerical kernel, format or workflow changes. CI pending;
no local build. The combined campaign remains in Interval until the
functional gate and maintainer format checkpoint are satisfied.

## EOP-05 — Avoid shadowing the global infinity constant (18 December 2026)

EOP-04 passed Ubuntu, macOS, Sanitizers, Coverage and Format. Windows
MSVC rejected the EOP-03 semantic test under /WX with C4459: the local
variable infinity hides Ariadne::infinity declared in numeric/real.hpp.
Rename only that test-local variable to infinite_endpoint, preserving
its type, initialization and all four references (declaration and three
uses). No numerical, binding, test expectation or Gitlink changes.
Keep the combined elementary-operation and dyadic-tag campaigns in
Interval until all six workflows pass; no local build or apply-format.
