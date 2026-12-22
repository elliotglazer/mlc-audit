"""Finite tests of the sign conventions in Jaswal sections 14-16, not interval estimates."""
import cmath, math
TAU=2*math.pi*1j

def iteration(z,c,k):
    a,b,d,e=1,0,0,0
    for _ in range(k):
        z,a,b,d,e=z*z+c,2*z*a,2*z*b+1,2*(a*a+z*d),2*(a*b+z*e)
    return z,a,b,d,e

def orbit(z,c,l):
    for _ in range(l): z=z*z+c
    return z

def solve(z,c,k,v):
    mu=cmath.exp(v)
    best=math.inf
    for _ in range(20):
        x,a,b,d,e=iteration(z,c,k)
        r=x-z; s=a-mu; a-=1
        err=max(abs(r),abs(s))
        if err<best:
            best=err; sol=z,c
        if err<3e-15: break
        det=a*e-b*d
        z,c=z+(s*b-r*e)/det,c+(r*d-s*a)/det
    assert best<1e-8, (k,v,best)
    return sol

def coordinates(k,q,t):
    target=TAU/(q+t)
    v=-abs(target)
    lam=cmath.exp(TAU/k)
    c=lam/2-lam**2/4-lam*(1-lam)*v/(2*k*k)
    z=orbit(0,c,math.ceil(22/abs(v))*k)
    z,c=solve(z,c,k,v)
    j=round(1/abs(v)); u=orbit(0,c,j*k)
    delta=orbit(z,c,1)-z
    X=-cmath.log(1-cmath.exp(j*v))/TAU
    xm=abs((u-z)/delta-X)
    y=.15+.04j
    Vi=((orbit(z+delta*y,c,k)-z)/delta-y)/(cmath.exp(v)-1)
    V=(cmath.exp(TAU*y)-1)/TAU
    for l in range(1,13):
        w=v*cmath.exp(cmath.log(target/v)*l/12)
        z,c=solve(z,c,k,w)
    assert abs(orbit(z,c,k)-z)<1e-9
    return z,c,xm,abs(Vi-V)

def test(k,q,t,l):
    z,c,xm,variation=coordinates(k,q,t)
    u=orbit(0,c,k*l); p=orbit(0,c,k*(q-l)); e=orbit(u,c,1)-u
    x=(p-u)/e
    def omega(a):
        w=u+a*(p-u); F,D,*_=iteration(w,c,k)
        return (p-u)*(D+1)/(2*(F-w))
    def outgoing(n):
        return -2*l-sum(omega(a/n)*(1 if a in (0,n) else 4 if a%2 else 2) for a in range(n+1))/(3*n)
    b=outgoing(256)
    assert abs(b-outgoing(512))<5e-6,(k,q,t,l,b)
    assert math.isfinite(abs(b-t))
    print(k,q,l,t,*(f'{v:.7g}' for v in (xm,variation,abs(x+.5),abs(b-t),l*abs(b-t))))

def words(n,q,A,B):
    r=2**n; den=r**q-1; gam=A*(den//(r-1))+(B-A)
    assert gam*(r-1)>A*den and (gam*r%den)*(r-1)<B*den
    for j in range(q):
        x=r**(q-j)*gam%den
        assert x-A*(den//(r-1))==(B-A)*r**((q-j)%q)
        assert pow(2,n*(q-j)-1,den)*gam%den==(x+((B if j==0 else A)%2)*den)//2

if __name__=='__main__':
    for n in range(2,7):
        for A in range(1,2**n-2):
            for B in range(A+1,2**n-1,2):
                for q in range(2,11): words(n,q,A,B)
    print('word tests passed')
    print('k q l tau |visit-X| |Vi-V| |x+1/2| |b-tau| l*|b-tau|')
    for k in (6,12,24,48):
        for l in (10,20,40): test(k,l*l,.2+.1j,l)
