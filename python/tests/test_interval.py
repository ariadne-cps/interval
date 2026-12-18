#!/usr/bin/python3

from pyariadne_interval import *

IntervalDomainTypeAlias = FloatDPExactInterval
IntervalRangeTypeAlias = FloatDPUpperInterval

def test_generics():
    assert Interval[FloatDP] == FloatDPExactInterval
    assert Interval[FloatDPUpperBound] == FloatDPUpperInterval
    assert Interval[FloatDPLowerBound] == FloatDPLowerInterval
    assert Interval[FloatDPApproximation] == FloatDPApproximateInterval

def test_interval():
    dp = DoublePrecision()

    xd = ExactDouble(0)
    w = Dyadic(0)

    wivl = DyadicInterval(-w,w)
    rivl = RealInterval(wivl)

    x = FloatDP(0,dp)
    u = FloatDPUpperBound(0,dp)
    l = FloatDPLowerBound(0,dp)
    a = FloatDPApproximation(0,dp)

    xivl = FloatDPExactInterval({-xd:xd})
    xivl = FloatDPExactInterval(-x,x)
    uivl = FloatDPUpperInterval(-u,u)
    livl = FloatDPLowerInterval(-l,l)
    aivl = FloatDPApproximateInterval(-a,a)

    xivl = FloatDPExactInterval(wivl)
    uivl = FloatDPUpperInterval(rivl)

    xivl.lower_bound()
    xivl.upper_bound()
    xivl.centre()
    xivl.midpoint()
    xivl.radius()
    xivl.width()
    xivl.contains(x)
    xivl.empty()

    contains(xivl,x)
    disjoint(xivl,xivl)
    subset(xivl,xivl)
    intersection(xivl,xivl)
    hull(xivl,xivl)
    (xivl,xivl) = split(xivl)

    assert type(subset(xivl,xivl)) == Boolean
    assert type(subset(livl,uivl)) == ValidatedUpperKleenean
    assert type(subset(uivl,livl)) == ValidatedLowerKleenean
    subset(livl,livl)
    subset(uivl,uivl)
    assert type(subset(aivl,aivl)) == ApproximateKleenean

    assert IntervalDomainType == FloatDPExactInterval
    assert IntervalValidatedRangeType == FloatDPUpperInterval
    assert IntervalApproximateRangeType == FloatDPApproximateInterval

def test_interval_arithmetic_and_repr():
    dp = DoublePrecision()
    l = FloatDPLowerBound(1,dp)
    u = FloatDPUpperBound(2,dp)
    ivl = FloatDPUpperInterval(l,u)

    assert type(ivl + ivl) == FloatDPUpperInterval
    assert type(sqr(ivl)) == FloatDPUpperInterval
    assert "FloatDPUpperInterval" in repr(ivl)

    exact = FloatDPExactInterval(FloatDP(0,dp),FloatDP(1,dp))
    approximate = FloatDPApproximateInterval(exact)
    cast_exact(approximate)


def test_interval_activations():
    dp = DoublePrecision()
    lower = FloatDPLowerBound(exact(-0.5), dp)
    upper = FloatDPUpperBound(exact(0.5), dp)
    interval = FloatDPUpperInterval(lower, upper)
    for activation in (tanh, sigmoid, softplus):
        result = activation(interval)
        assert type(result) is FloatDPUpperInterval
        assert result.lower_bound().raw() == activation(lower).raw()
        assert result.upper_bound().raw() == activation(upper).raw()

def test_mp_interval_generics():
    assert Interval[FloatMP] == FloatMPExactInterval
    assert Interval[FloatMPUpperBound] == FloatMPUpperInterval
    assert Interval[FloatMPLowerBound] == FloatMPLowerInterval
    assert Interval[FloatMPApproximation] == FloatMPApproximateInterval
    pr = MultiplePrecision(128)
    exact_interval = FloatMPExactInterval(FloatMP(0, pr), FloatMP(1, pr))
    upper_interval = FloatMPUpperInterval(exact_interval)
    approximate = FloatMPApproximateInterval(exact_interval)
    assert type(cast_exact(approximate)) is FloatMPExactInterval
    assert type(cast_singleton(upper_interval)) is FloatMPBounds
    assert upper_interval.upper_bound().raw().precision().bits() == 128


def test_mp_interval_literal_construction():
    # The existing C++ conversion supplies the library's default precision;
    # neither the binding nor the test should hard-code that default.
    default_interval = FloatMPExactInterval(DyadicInterval(Dyadic(1), Dyadic(2)))
    default_bits = default_interval.upper_bound().precision().bits()
    explicit_pr = MultiplePrecision(160)
    dyadic_pair = (Dyadic(1), Dyadic(2))

    def check(interval, interval_type, bits):
        assert type(interval) is interval_type
        for endpoint, expected in ((interval.lower_bound(), 1),
                                   (interval.upper_bound(), 2)):
            assert endpoint.precision().bits() == bits
            raw = endpoint if isinstance(endpoint, FloatMP) else endpoint.raw()
            assert raw == FloatMP(expected, MultiplePrecision(bits))

    for interval_type in (FloatMPExactInterval, FloatMPUpperInterval,
                          FloatMPLowerInterval, FloatMPApproximateInterval):
        check(interval_type("1", "2"), interval_type, default_bits)
        check(interval_type(("1", "2")), interval_type, default_bits)
        check(interval_type({"1": "2"}), interval_type, default_bits)
        check(interval_type(dyadic_pair), interval_type, default_bits)
        explicit_interval = interval_type("1", "2", explicit_pr)
        check(explicit_interval, interval_type, 160)
        typed_pair = (explicit_interval.lower_bound(), explicit_interval.upper_bound())
        check(interval_type(typed_pair), interval_type, 160)


def test_interval_elementary_operations():
    for raw, bounds, lower, upper, interval_type, pr in (
        (FloatDP, FloatDPBounds, FloatDPLowerBound, FloatDPUpperBound,
         FloatDPUpperInterval, DoublePrecision()),
        (FloatMP, FloatMPBounds, FloatMPLowerBound, FloatMPUpperBound,
         FloatMPUpperInterval, MultiplePrecision(128)),
    ):
        def interval(l, u):
            return interval_type(lower(exact(l), pr), upper(exact(u), pr))

        def check(actual, l, u):
            assert type(actual) is interval_type
            assert actual.lower_bound().raw() == raw(exact(l), pr)
            assert actual.upper_bound().raw() == raw(exact(u), pr)

        x, y, crossing = interval(1, 2), interval(2, 4), interval(-1, 2)
        check(nul(crossing), 0, 0)
        check(pos(crossing), -1, 2)
        check(neg(crossing), -2, 1)
        check(hlf(crossing), -0.5, 1)
        check(rec(x), 0.5, 1)
        check(sqr(crossing), 0, 4)
        check(abs(crossing), 0, 2)
        check(sqrt(interval(4, 9)), -3, 3)
        check(x + y, 3, 6)
        check(x - y, -3, 0)
        check(x * y, 2, 8)
        check(x / y, 0.25, 1)
        check(min(crossing, y), -1, 2)
        check(max(crossing, y), 2, 4)
        check(fma(x, y, interval(-1, 1)), 1, 9)
        check(pow(crossing, 2), 0, 4)
        check(pow(x, -2), 0.25, 1)
        check(pow(interval(0, 0), 0), 1, 1)
        check(sigmoid(interval(0, 0)), 0.5, 0.5)

        trig = interval(-0.5, 0.5)
        reference = bounds(raw(exact(-0.5), pr), raw(exact(0.5), pr))
        for op in (exp, sin, cos, tan, asin, acos, atan, tanh, sigmoid, softplus):
            actual, expected = op(trig), op(reference)
            assert type(actual) is interval_type
            assert actual.lower_bound().raw() == expected.lower().raw()
            assert actual.upper_bound().raw() == expected.upper().raw()
        actual, expected = log(x), log(bounds(1, 2, pr))
        assert type(actual) is interval_type
        assert actual.lower_bound().raw() == expected.lower().raw()
        assert actual.upper_bound().raw() == expected.upper().raw()
        for result in (sqrt(interval(-4, -1)), log(interval(-2, 0)),
                       asin(interval(2, 3)), acos(interval(-3, -2))):
            assert result.lower_bound().raw() > result.upper_bound().raw()
