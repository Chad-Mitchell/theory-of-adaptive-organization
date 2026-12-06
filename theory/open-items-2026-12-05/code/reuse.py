"""Independent Born probabilities for the pulse, tagged readout and late X decision."""
from itertools import product
from math import asin, sin, cos, sqrt, isclose
x,z=.8,.6;g=2;lam=3;setup=.2;late=.4
for v in [0,.25,.6,.8,1]:
    t=asin(v)/(2*g);th=g*t;early=last=mass=0
    for a,b,s,r in product((-1,1),repeat=4):
        d0=(cos(th)+s*sin(th))/sqrt(2);d1=(cos(th)-s*sin(th))/sqrt(2)
        # Minus outcome has an immaterial overall phase with this convention.
        tr=d0*d0*(1+a*z)/2+d1*d1*(1-a*z)/2
        prob=(tr+r*d0*d1*b*x)/2/4
        assert prob>=-1e-14
        mass+=prob;early+=prob*(s==a);last+=prob*(r==b)
    assert isclose(mass,1) and isclose(early,(1+z*v)/2) and isclose(last,(1+x*sqrt(1-v*v))/2)
    print(f'v={v:.2f} early={early:.6f} late={last:.6f} time={t:.7f} bill={late+lam*t+(setup if v else 0):.7f}')
