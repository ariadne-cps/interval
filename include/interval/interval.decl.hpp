/***************************************************************************
 *            interval/interval.decl.hpp
 *
 *  Copyright  2008-20  Alberto Casagrande, Pieter Collins
 *
 ****************************************************************************/

/*
 *  This file is part of Ariadne Interval.
 *
 *  Ariadne Interval is free software: you can redistribute it and/or modify
 *  it under the terms of the GNU General Public License as published by
 *  the Free Software Foundation, either version 3 of the License, or
 *  (at your option) any later version.
 *
 *  Ariadne Interval is distributed in the hope that it will be useful,
 *  but WITHOUT ANY WARRANTY; without even the implied warranty of
 *  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 *  GNU General Public License for more details.
 *
 *  You should have received a copy of the GNU General Public License
 *  along with Ariadne Interval.  If not, see <https://www.gnu.org/licenses/>.
 */

/** @file interval/interval.decl.hpp
 *  @brief Forward declarations, concepts, and standard interval type aliases.
 */
#ifndef ARIADNE_INTERVAL_DECL_HPP
#define ARIADNE_INTERVAL_DECL_HPP

#include "numeric/float.decl.hpp"
#include "numeric/number.decl.hpp"

namespace Ariadne {

/** @brief Closed numeric interval parameterized by its endpoint representation. */
template<class U>
class Interval;
/** @brief Interval whose endpoints may be changed after construction. */
template<class U>
class VariableInterval;

/** @brief Compile-time predicate testing whether a type is interval. */
template<class IVL>
struct IsInterval : False {};
/** @brief Compile-time predicate testing whether a type is interval. */
template<class UB>
struct IsInterval<Interval<UB>> : True {};

/** @brief Identifies specializations of the Interval class template. */
template<class IVL>
concept AnInterval = IsInterval<IVL>::value;

//!@{
//! \relates Interval
//! \name Type shorthands
template<class F>
using ExactInterval = Interval<F>; //!< Interval with exact floating-point endpoints when F is an exact float.
template<class F>
using BallInterval = Interval<Ball<F>>; //!< Interval with ball-valued endpoints.
template<class F>
using BoundsInterval = Interval<Bounds<F>>; //!< Interval with bounded numerical endpoints.
template<class F>
using UpperInterval = Interval<UpperBound<F>>; //!< Interval with outward-bound endpoints.
template<class F>
using LowerInterval = Interval<LowerBound<F>>; //!< Interval with inward-bound endpoints.
template<class F>
using ApproximateInterval = Interval<Approximation<F>>; //!< Interval with approximate endpoints.

template<class PR>
using FloatExactInterval = Interval<Float<PR>>; //!< Exact floating-point interval at precision type PR.
template<class PR>
using FloatBallInterval = Interval<FloatBall<PR>>; //!< Ball-endpoint interval at precision type PR.
template<class PR>
using FloatBoundsInterval = Interval<FloatBounds<PR>>; //!< Bounds-endpoint interval at precision type PR.
template<class PR>
using FloatUpperInterval = Interval<FloatUpperBound<PR>>; //!< Upper interval at precision type PR.
template<class PR>
using FloatLowerInterval = Interval<FloatLowerBound<PR>>; //!< Lower interval at precision type PR.
template<class PR>
using FloatApproximateInterval = ApproximateInterval<Float<PR>>; //!< Approximate interval at precision type PR.
//!@}

//!@{
//! \relates Interval
//! \name Type synonyms
using DyadicInterval = Interval<Dyadic>;     //!< Interval with dyadic endpoints.
using DecimalInterval = Interval<Decimal>;   //!< Interval with decimal endpoints.
using RationalInterval = Interval<Rational>; //!< Interval with rational endpoints.
using RealInterval = Interval<Real>;         //!< Interval with effective-real endpoints.

using FloatDPExactInterval = FloatExactInterval<DoublePrecision>;             //!< Double-precision exact interval type.
using FloatDPBallInterval = FloatBallInterval<DoublePrecision>;               //!< Double-precision ball interval type.
using FloatDPBoundsInterval = FloatBoundsInterval<DoublePrecision>;           //!< Double-precision bounds interval type.
using FloatDPUpperInterval = FloatUpperInterval<DoublePrecision>;             //!< Double-precision upper interval type.
using FloatDPLowerInterval = FloatLowerInterval<DoublePrecision>;             //!< Double-precision lower interval type.
using FloatDPApproximateInterval = FloatApproximateInterval<DoublePrecision>; //!< Double-precision approximate interval type.

using FloatMPExactInterval = FloatExactInterval<MultiplePrecision>;             //!< Multiple-precision exact interval type.
using FloatMPBallInterval = FloatBallInterval<MultiplePrecision>;               //!< Multiple-precision ball interval type.
using FloatMPBoundsInterval = FloatBoundsInterval<MultiplePrecision>;           //!< Multiple-precision bounds interval type.
using FloatMPUpperInterval = FloatUpperInterval<MultiplePrecision>;             //!< Multiple-precision upper interval type.
using FloatMPLowerInterval = FloatLowerInterval<MultiplePrecision>;             //!< Multiple-precision lower interval type.
using FloatMPApproximateInterval = FloatApproximateInterval<MultiplePrecision>; //!< Multiple-precision approximate interval type.
//!@}

//!@{
//! \ingroup IntervalModule
//! \name Type definitions

//! The type used for the domain of a univariate function. \ingroup IntervalModule
typedef FloatDPExactInterval IntervalDomainType;
//! The type used for an over-approximation to the range of a validated scalar function. \ingroup IntervalModule
typedef FloatDPUpperInterval IntervalValidatedRangeType;
//! The type used for an approximation to the range of an approximate scalar function. \ingroup IntervalModule
typedef FloatDPApproximateInterval IntervalApproximateRangeType;

//! \brief The type used for testing characteristics of one-dimensional sets. \ingroup IntervalModule
typedef FloatDPExactInterval ExactIntervalType;
//! \brief The type used for the bounding interval of validated one-dimensional sets. \ingroup IntervalModule
typedef FloatDPUpperInterval UpperIntervalType;
//! \brief The type used for testing boundedness of validated one-dimensional sets. \ingroup IntervalModule
typedef FloatDPLowerInterval LowerIntervalType;
//! \brief The type used for the bounding interval of approximate one-dimensional sets. \ingroup IntervalModule
typedef FloatDPApproximateInterval ApproximateIntervalType;
//!@}

} // namespace Ariadne

#endif
