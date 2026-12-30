/*
    Copyright (C) 2019 D.H.J Polymath
    C4 amendment (ZC-1), Dec 26, 2026: block count replaced by the corrected
    bound of Amberger, "Bounding the integral of the argument of the Riemann
    Zeta function", arXiv:2512.23064v3, Theorem 2.3:

      K > (1/(3 pi)) (log(g/(2 pi)) + 0.048 pi^2 / g^2) (a + b log log g + c log g)

    taken at the larger of two admissible (a, b, c):
      (1.680, 0.186, 0.0314)  Amberger Theorem 2.1, t >= 653
      (2.067, 0,     0.059)   Trudgian 2011 Theorem 2.2, t > 168 pi
    and never below FLINT's original count. Evaluated in ball arithmetic;
    K = floor(upper bound) + 1, so the strict inequality holds.

    This file is part of FLINT.

    FLINT is free software: you can redistribute it and/or modify it under
    the terms of the GNU Lesser General Public License (LGPL) as published
    by the Free Software Foundation; either version 3 of the License, or
    (at your option) any later version.  See <https://www.gnu.org/licenses/>.
*/

#include "arb.h"
#include "acb_dirichlet.h"

static void
_mag_div_ui_ui(mag_t res, ulong a, ulong b)
{
    mag_set_ui(res, a);
    mag_div_ui(res, res, b);
}

/* original FLINT count: ceil(min(b1, b2)) with Trudgian's 2011 constants */
static ulong
_original_bound(const fmpz_t p)
{
    ulong result;
    arb_t t;
    fmpz_t k;
    mag_t m, b1, b2, c;

    arb_init(t);
    fmpz_init(k);
    mag_init(m);
    mag_init(b1);
    mag_init(b2);
    mag_init(c);

    acb_dirichlet_gram_point(t, p, NULL, NULL, FLINT_MAX(8, fmpz_bits(p)));
    arb_get_mag(m, t);
    mag_log(m, m);

    _mag_div_ui_ui(c, 61, 10000);
    mag_mul(b1, c, m);
    _mag_div_ui_ui(c, 8, 100);
    mag_add(b1, b1, c);
    mag_mul(b1, b1, m);

    _mag_div_ui_ui(c, 31, 10000);
    mag_mul(b2, c, m);
    _mag_div_ui_ui(c, 11, 100);
    mag_add(b2, b2, c);
    mag_mul(b2, b2, m);

    mag_min(m, b1, b2);
    mag_get_fmpz(k, m);
    result = fmpz_get_ui(k);

    arb_clear(t);
    fmpz_clear(k);
    mag_clear(m);
    mag_clear(b1);
    mag_clear(b2);
    mag_clear(c);

    return result;
}

/* upper bound of Theorem 2.3's right side for one (a, b, c), as a ball */
static void
_amberger_rhs(arb_t res, const arb_t g, ulong an, ulong bn, ulong cn,
        ulong den, slong prec)
{
    arb_t pi, lg, llg, s, u, v;

    arb_init(pi);
    arb_init(lg);
    arb_init(llg);
    arb_init(s);
    arb_init(u);
    arb_init(v);

    arb_const_pi(pi, prec);
    arb_log(lg, g, prec);
    arb_log(llg, lg, prec);

    /* s = a + b log log g + c log g, with a = an/den etc. */
    arb_set_ui(s, an);
    arb_mul_ui(u, llg, bn, prec);
    arb_add(s, s, u, prec);
    arb_mul_ui(u, lg, cn, prec);
    arb_add(s, s, u, prec);
    arb_div_ui(s, s, den, prec);

    /* u = log(g / (2 pi)) + 0.048 pi^2 / g^2 */
    arb_mul_2exp_si(v, pi, 1);
    arb_div(u, g, v, prec);
    arb_log(u, u, prec);
    arb_sqr(v, pi, prec);
    arb_mul_ui(v, v, 48, prec);
    arb_div_ui(v, v, 1000, prec);
    arb_div(v, v, g, prec);
    arb_div(v, v, g, prec);
    arb_add(u, u, v, prec);

    /* res = u s / (3 pi) */
    arb_mul(res, u, s, prec);
    arb_mul_ui(v, pi, 3, prec);
    arb_div(res, res, v, prec);

    arb_clear(pi);
    arb_clear(lg);
    arb_clear(llg);
    arb_clear(s);
    arb_clear(u);
    arb_clear(v);
}

static ulong
_floor_ubound_plus_one(const arb_t x)
{
    arf_t u;
    fmpz_t k;
    ulong r;
    arf_init(u);
    fmpz_init(k);
    arb_get_ubound_arf(u, x, 64);
    arf_get_fmpz(k, u, ARF_RND_FLOOR);
    fmpz_add_ui(k, k, 1);
    r = fmpz_get_ui(k);
    arf_clear(u);
    fmpz_clear(k);
    return r;
}

ulong
acb_dirichlet_turing_method_bound(const fmpz_t p)
{
    slong prec = 64 + fmpz_bits(p);
    ulong k0, k1, k2, r;
    arb_t g, x;

    arb_init(g);
    arb_init(x);

    k0 = _original_bound(p);

    acb_dirichlet_gram_point(g, p, NULL, NULL, prec);

    /* (a, b, c) = (1.680, 0.186, 0.0314) */
    _amberger_rhs(x, g, 16800, 1860, 314, 10000, prec);
    k1 = _floor_ubound_plus_one(x);

    /* (a, b, c) = (2.067, 0, 0.059) */
    _amberger_rhs(x, g, 2067, 0, 59, 1000, prec);
    k2 = _floor_ubound_plus_one(x);

    r = FLINT_MAX(k0, FLINT_MAX(k1, k2));

    arb_clear(g);
    arb_clear(x);
    return r;
}
