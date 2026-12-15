"""Independent verification of the Kerr uniqueness constants, Eqs. (7)-(9).

Run python3 scalars.py (Python >=3.9). Only the standard library is needed.
All decimals used as proof inputs are exact rationals. The earlier analytic
inequalities and scalar enclosures in the paper are inputs to this calculation.
The matrix part assembles the negative of (9) by entries and tests leading
minors with an additional 1/25 identity margin. There is no eigensolver.
"""
from fractions import Fraction as F
from math import isqrt, lcm

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")


def checks():
    # Bounds on the whole segment between the optimizers. For k and lambda
    # use the enclosing box from the scalar enclosures preceding (7).
    g, sr, e = F(1, 5), F(".4473"), F(".8")
    p, h = F(".329"), F(".334")
    A, Ahi, k, kh, lam = map(F, [".816", ".82", ".816", ".838", ".953"])
    tau, Z, kap, a = map(F, [".715", ".902", ".975", ".999"])
    blo, bhi = F("1.47"), F("2.37")
    z, tail, R, S = map(F, [".58", ".221", ".364", ".7"])
    assert sr**2 > g and tau**2 < e**3 and F(".894")**2 < e
    assert A**2 < 1-h and 1-p < Ahi**2 and h < z**2
    assert F(".042")+3*F(".047")**2 < tail**2
    assert F(".81")*sr+F(".0006") < R and R*sr < F(".163")
    assert 3*e*g+F(".0001") < S**2 and 1-F(".008")**2 > a**2
    # Bounds proportional to g. The polynomial correction to -1/3 in
    # (lambda_0-1)/g is nonnegative on [0,.2].
    assert F(".49138")-g*(F(".50724")+F(".45996")*g) > 0
    assert F(1,3)+F(".056") < F(".39")
    assert 3*F(".39") == F("1.17")
    assert h*F(".78")/((k+A)*k) < F(".197")

    # Eq. (7). Use both upper bounds on the tail, splitting at g=.19.
    U, V, I = map(F, [".108", ".17", ".025"])
    assert F(".436")**2 > F(".19")
    assert F(".237")*F(".436")+F(".0021") < U
    assert F(".047")**2 < F(".19")*U**2
    # u*tau + const/tau is convex, hence maximal at one endpoint.
    assert all((U*w+R*tail/(blo*w))/F(".992") < V for w in (tau, F(1)))
    ib, im = F(".29"), F(".18")
    assert z*R/(A*lam) < ib and ib/((1+kap)*k) < im
    assert (im*g**2+U*V*sr)/(tau*F(".998")) < I
    assert F(".10")/k < F(".123") and tau-F(".123")*g > U*V*g
    # Bounds on real components from subtracting the sphere identities.
    du, dy = F(".109"), F(".175")
    assert U/F(".998") < du
    assert (V**2+I**2)/(1-(V**2+I**2)*g) < dy**2
    m = F("1.11")
    assert e**3*(1+e+e**2) == F("1.24928")
    assert F("1.24928")*(1-du**2*g) > m**2
    assert du**2 < e**2  # eta^2-eta^3=g*eta^2
    assert 3*g-2*g**2 == F(".52")
    assert 1/e**3+F(".52")*du**2*g/m**2 < F("1.4")**2
    assert max(dy+U, du+V) < F(".285")
    print("Eq. (7), sphere estimates, weighted distances and Eq. (8) passed")

    # Energy penalty. Y_+ <= 3.05 and the lower bound 1.22 in Eq. (6)
    # come from the interval enclosure for the symmetric recovery.
    width = F(".00196")/F(".55")
    assert width < F(".0036") and 1/(F(1,3)-width)-3 < F(".033")
    assert 4*F(".033")/81 < F(".00163")
    assert g/(4*p*k**2) < F(".23") and F("1.22")-F(".23") > F(".98")
    assert F(".04")**2/(1+a) < F(".0017")
    assert (h*F("3.05")/(1+Z)+F(".0017")*g)**2/(a*Z) < F(".35")
    pen = F(".98")*(p**2/F(".00163")-1/p)-F(".35")/p**3
    assert pen > 52 and 52-F("4.1") > 46
    print("Energy penalty exceeds 52 before the scalar Taylor remainder")

    # Eq. (9), normals and overlap terms.
    assert blo*k*tau > F(".85") and bhi*kh < 2 and 1+kap > F("1.97")
    # The lower polynomial for the u normal decreases: its positive
    # derivative part is at most .953*.998*1.16, dominated by 3*(1-2g).
    assert F(".953")*F(".998")*F("1.16") < 3*(1-2*g)
    diagonal = lam*F(".998")*(1-F(".58")*e**2)*(1-du**2*g)
    diagonal -= (z*g*F(".163")+3*e*g+F(".0001"))/F(".998")
    assert diagonal > F(".096")
    kl, kp = F(".41"), F(".614")
    assert h/k < kl and 1/(2*k) < kp
    # (1-g)(1 + coeff*g + const) <= 1.004-.9g.
    assert kl*F(".112")/k < F(".1") and kp*F(".0036")/k < F(".004")
    assert F(".008")/a < F(".0081")
    assert (1+1/a)*F(".0081")**2/p < F(".001")
    assert (e+F(".894")*Z)/h-F(".51")*g-F(".001") > F("4.55")
    assert (1+1/a)*F(".08")/p**2 < F("1.6")
    assert 2*S*F("1.4") == F("1.96")

    # At fixed overlap. mf denotes a lower bound on the real scalar m-hat.
    br = F("1.46")
    assert blo**2-(ib*g)**2*g > br**2
    assert ib*im*g**3/br < F(".002")
    mf = tau-F(".125")*g
    mhi = 1+F(".002")*g
    assert p*mf/kh**3 > F(".38")
    assert mf*lam/kh > 1/(2*A)
    assert mhi*(1+h/(2*k**2))/k-1/(2*Ahi) < F(".96")
    # 1 - mhat*lambda^3*(A/k)^3 <= (1.625+1.17+3*.197)*g,
    # by multiplying the lower bounds on each factor.
    assert (F("1.625")+F("1.17")+3*F(".197"))/(4*A**3) < F("1.7")
    assert 1+F("1.148")/lam-br*F(".38") < F("1.75")
    assert 2*bhi*F(".96") < F("4.7") and bhi*F("1.7") < F("4.1")
    bm = bhi*F(".285")+ib*g
    assert 2*kl*bm < F(".65") and 2*kp*bm < F(".91")
    # Negative square, using the real part and the adverse signs only.
    assert A+p*lam*(tau-F(".123")*g)/kh > F("1.06")
    assert F("1.035")+kh*F(".123") < F("1.14")
    assert (F(".78")/A+F("1.14"))/(2*k**2) < F("1.62")
    assert kh*F(".285") < F(".24")
    print("Eq. (9) normals, mixed terms and leakage derivative bounds passed")

    # Mixed loss and (z,k) Taylor terms.
    assert h/k**2 < F(".72")**2 and 1/(4*p*k**2) < F("1.08")**2
    coeff = 2*R*F("1.4")
    assert coeff*kh < F(".87") and coeff*F(".72") < F(".75")
    assert coeff*F("1.08") < F("1.13")
    assert 1/(64*p**3) < F(".67")**2 and 1/(4*p) < F(".88")**2
    assert 1/(8*k**3) < F(".24") and 1/k+h/(2*k**3) < F("1.54")
    assert h/(2*k**3) < F(".31")
    assert (R+z*sr)/k < F(".77") and g**2+tail**2 < F(".30")**2
    assert 2*R*F(".77")*g*F(".31") < F(".06")
    assert 2*R*(sr*g*F(".88")+F(".77")*g*F("1.54")) < F(".35")
    assert 2*R*(sr*F(".67")+F(".77")*F(".24")) < F(".5")
    assert 2*R*F(".30")*kl < F(".12") and 2*R*F(".30")*kp < F(".14")
    print("Eq. (9) mixed loss and all five Taylor residual coefficients passed")


def majorant_matrix(i, c, aligned):
    """Negative of the boxed form after adding .5*(M^2-1.11^2*X^2).

    If the positive-part argument is negative, raise D to its zero first.
    All terms outside that square are nondecreasing in D on the orthant.
    This substitution also increases the sum of squares of the variables.
    """
    l, h = F(i,100), F(i+1,100)
    s = F(1+isqrt((i+1)*10**6), 10000)
    assert s*s >= h
    # Coordinates X,Y,W,D,P,M. Off-diagonal table gives the coefficient
    # of the mixed monomial, twice the matrix entry.
    diag = [F(".08")+F(".994")*c+F("1.11")**2/2, F(".992")*c,
            F("4.55"), -F("1.81")*h, F("45.5"), F(".475")]
    off = {(0,1):-2*c*(F("1.004")-F(".9")*l),
           (0,3):-F(".65")*h, (0,4):-F(".91"),
           (1,3):-F(".77")*h, (1,4):-F("1.05"), (1,5):-F(".87")*s,
           (2,4):-F("1.6"), (2,5):-F("1.96")*s,
           (3,4):-F(".35")-(0 if aligned else F("4.7")),
           (3,5):-F(".75")*h, (4,5):-F("1.13")}
    a = [[F(0)]*6 for _ in range(6)]
    for j,v in enumerate(diag):
        a[j][j] = v
    for (j,k),v in off.items():
        a[j][k] = a[k][j] = v/2
    r = [F("-.24"), F("-.24"), 0, F("1.06"), F("-1.62") if aligned else 0, 0]
    return [[a[j][k]+F("1.97")*r[j]*r[k] for k in range(6)] for j in range(6)]


def minors(a, shift):
    """Exact leading minors by fraction-free integer elimination."""
    n = len(a)
    d = lcm(shift.denominator, *(x.denominator for row in a for x in row))
    m = [[int(d*(a[j][k]-(shift if j==k else 0))) for k in range(n)] for j in range(n)]
    last = 1
    for j in range(n):
        det = m[j][j]
        assert det > 0
        yield F(det,d**(j+1))
        for k in range(j+1,n):
            for t in range(j+1,n):
                m[k][t], rem = divmod(det*m[k][t]-m[k][j]*m[j][t],last)
                assert rem == 0
        last = det


if __name__ == "__main__":
    checks()
    pivots = []
    for aligned in (False, True):
        for endpoint in (F(".85"),F(2)):
            for i in range(20):
                a = majorant_matrix(i, endpoint, aligned)
                det = [F(1), *minors(a,F(0))]
                pivots.extend(y/x for x,y in zip(det,det[1:]))
                assert len(list(minors(a,F(1,25)))) == 6
    assert len(pivots) == 480 and min(pivots) > F(".16")
    print("Unshifted pivots checked", len(pivots), "minimum floored to 1e-6",
          int(10**6*min(pivots)))
    print("All 80 negative comparison matrices remain positive definite after subtracting I/25")
