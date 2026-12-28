"""Exact, stand-alone checks. Python 3.10+, standard library, assertions on."""
from itertools import product
from math import gcd
from collections import Counter

if not __debug__:
    raise SystemExit("Use Python without -O.")


def val(n,p):
    assert n
    j=0
    while n%p==0:
        n//=p
        j+=1
    return j


def primitive(w):
    t=bytes(w)
    return (t+t).find(t,1)==len(t)


def convolution(weights,mask):
    # One integer product packs the linear convolution with reversed weights.
    # The strict bound on every coefficient prevents carries between slots.
    n=len(mask)
    assert n==len(weights) and min(weights)>=0 and set(mask)<={0,1}
    size=max(1,((n*max(weights)).bit_length()+7)//8)
    def pack(x):
        return int.from_bytes(b''.join(v.to_bytes(size,'little') for v in x),'little')
    raw=(pack(reversed(weights))*pack(mask+mask)).to_bytes(3*n*size,'little')
    return [int.from_bytes(raw[j*size:(j+1)*size],'little') for j in range(n-1,2*n-1)]


def from_scratch(s):
    # Literal F_i and literal tags. No rotation recursion or block expansion.
    n=len(s)
    D=2**n-3**sum(s)
    assert D>0 and primitive(s)
    fs=[]
    for i in range(n):
        f=0
        for j,b in enumerate(s[i:]+s[:i]):
            if b:
                f=3*f+(1<<j)
        fs.append(f)
    tags=[sum(fs[i]*s[(i+t)%n] for i in range(n)) for t in range(n)]
    g=gcd(D,fs[0])
    B=gcd(D,sum(fs))//g
    M=gcd(D,sum(fs),*tags)//g
    assert all(gcd(f,D)==g for f in fs)
    assert convolution([f%101 for f in fs],s)==[sum((fs[i]%101)*s[(i+t)%n] for i in range(n)) for t in range(n)]
    return g,D//g,B,M


def all_small():
    counts=Counter()
    for n in range(2,16):
        for tail in product((0,1),repeat=n-1):
            s=(0,)+tail
            if not 0<sum(s) or 3**sum(s)>=2**n: continue
            if any(s[i:]+s[:i]<=s for i in range(1,n)): continue
            g,Q,B,M=from_scratch(s)
            D=g*Q
            u=[pow(3,sum(s[:i]),D)*pow(2,-i,D)%D for i in range(n)]
            v=sum(pow(z,-1,D) for z in u)
            assert gcd(v,D)==g
            assert B==gcd(Q,sum(u))
            assert M==gcd(B,*convolution(u,s))
            counts['words']+=1
            counts['nonintegral']+=int(Q>1)
            counts['FC6 hits']+=int(M==Q>1)
    print("primitive classes through length 15",dict(counts))
    assert counts['FC6 hits']==0


def powers(p,coeff):
    # Coordinates in F_p[X]/(X^d-sum coeff[i] X^i).
    # A full orbit of 1 certifies both the field and its generator.
    d=len(coeff); one=(1,)+(0,)*(d-1)
    u=one
    for i in range(p**d-1):
        assert i==0 or u!=one
        yield u
        u=tuple((a+u[-1]*c)%p for a,c in zip((0,)+u,coeff))
    assert u==one


def tiny_field(p,d):
    for l in product(range(p),repeat=d-1):
        for c in range(1,p):
            try: a=[x[0] for x in powers(p,(c,)+l)]
            except AssertionError: continue
            return [int(x!=0) for x in a[:len(a)//(p-1)]]
    raise ArithmeticError


def selector(p,e,base):
    L=len(base)
    rows=[base[(i+(i%p**e==0))%L] for i in range(p**e*L)]
    assert primitive(rows)
    assert sum(rows)%p**(e+1)==0 and sum(i*b for i,b in enumerate(rows))%p==0
    assert all(t%p**e==0 for t in convolution(rows,rows))
    return rows


def join(bits,x,y):
    return [int(t) for b in bits for t in (y if b else x)]


def large(s):
    # Exact full integers for F_0 and sum F_i, then all tags by packed product.
    n=len(s); D=2**n-3**sum(s)
    assert D>0 and primitive(s)
    f=0
    for j,x in enumerate(s):
        if x:f=f*3+(1<<j)
    start=f; g=gcd(D,f); Q=D//g
    total=0
    for bit in s:
        total+=f
        f,rem=divmod(3*f+D if bit else f,2)
        assert rem==0
    assert f==start
    B=gcd(total,D)//g
    resid=[(start//g)%B]
    for x in s:
        resid.append((resid[-1]*(3 if x else 1)*pow(2,-1,B))%B)
    assert resid.pop()==resid[0]
    tags=convolution(resid,s)
    for t in (0,1,17,n//2,n-1):
        assert tags[t]==sum(y*s[(i+t)%n] for i,y in enumerate(resid))
    return g,Q,B,gcd(B,*tags)


def streamed_tags(s,m,R):
    # Reconstruct F_i/R modulo R directly from the bits. If R^2 divides
    # D and gcd(F_0/R,R)=1, this is a unit times the reduced numerator.
    n=len(s); N,rem=divmod(n,m); assert not rem
    mod=R*R
    assert pow(2,n,mod)==pow(3,sum(s),mod)
    f,three=0,1
    for b in reversed(s):
        f=(2*f+b*three)%mod
        three=three*(1+2*b)%mod
    w,rem=divmod(f,R)
    assert not rem and gcd(w,R)==1
    start=w; inv=pow(2,-1,R)
    weights=bytearray()
    for b in s:
        weights.append(w)
        w=w*(1+2*b)*inv%R
    assert w==start and sum(weights)%R==0
    # Exact cyclic correlation by splitting the actual arrays into columns.
    # Detect constants from the data, without assuming a selector formula.
    rows=[bytes(weights[i::m]) for i in range(m)]
    cols=[bytes(s[i::m]) for i in range(m)]
    stats={a:(sum(a),a[0] if a.count(a[0])==N else None) for a in rows+cols}
    cache={}; tested=0
    for shift in range(m):
        fixed=0; variable=[]
        for i,a in enumerate(rows):
            carry,t=divmod(i+shift,m)
            b=cols[t]
            if stats[a][1] is not None:
                fixed+=a[0]*stats[b][0]
            elif stats[b][1] is not None:
                fixed+=b[0]*stats[a][0]
            else:
                if (a,b) not in cache: cache[a,b]=convolution(a,b)
                variable.append((cache[a,b],carry))
        if not variable:
            assert fixed%R==0
        else:
            assert all((fixed+sum(c[(j+d)%N] for c,d in variable))%R==0 for j in range(N))
        tested+=N
    assert tested==n
    print("actual numerator columns, modulus, tags checked",R,tested)


def simultaneous(k,m,bits,targets):
    x='1'*(k-1)+'01'+'0'*(m-k-1)
    y='1'*k+'0'*(m-k)
    s=join(bits,x,y); n=len(s); N=len(bits)
    assert primitive(bits) and primitive(s) and 2**m-3**k>N**2
    cc=convolution(bits,bits)
    R=1
    for p,e in targets:
        R*=p**e
        assert sum(bits)%p**(e+1)==sum(i*b for i,b in enumerate(bits))%p==0
        assert val(2**m-3**k,p)==val(N,p)==e
        assert sum(bits)%p**e==0 and all(x%p**e==0 for x in cc)
        # Instead of the reciprocal V formula, compute F0 from the actual bits.
        mod=p**(2*e+1)
        D=(pow(2,n,mod)-pow(3,sum(s),mod))%mod
        F=0; power=1
        for bit in s:
            if bit:F=(F*3+power)%mod
            power=(2*power)%mod
        assert val(F,p)==e and val(D,p)==2*e
        print("selector test, n,p,vp(D),vp(g),vp(Q)",n,p,2*e,e,e)
    streamed_tags(s,m,R)
    return s


def trace_mask(p,co,h,nu,r):
    d=h*nu
    assert len(co)==d
    N=(p**d-1)//(p**nu-1)
    # Newton sums give the absolute trace of successive powers of theta.
    # theta^N generates the subfield. Test relative trace via its trace pairing.
    t=[d%p]
    for i in range(1,N*nu):
        z=sum(co[d-j]*t[i-j] for j in range(1,min(d,i-1)+1))
        if i<=d:z+=i*co[d-i]
        t.append(z%p)
    for i,u in enumerate(powers(p,co)):
        if i==(p**d-1)//h: assert u==(r%p,)+(0,)*(d-1)
    b=[int(any(t[i+N*j] for j in range(nu))) for i in range(N)]
    assert primitive(b) and sum(b)==p**(nu*(h-1))
    mod=p**nu
    assert pow(r,h,mod)==1
    forward=[z*pow(r,i,mod)%mod for i,z in enumerate(b)]
    assert sum(bi*pow(r,-i,p) for i,bi in enumerate(b))%p
    assert sum(forward)%mod==0
    assert all(v%mod==0 for v in convolution(forward,b))
    return b


def main():
    all_small()
    b5=selector(5,1,tiny_field(5,3))
    b7=selector(7,1,tiny_field(7,3))
    mixed=[b5[i%155]*b7[i%399] for i in range(155*399)]
    assert len(mixed)==61845 and sum(mixed)==42875
    simultaneous(12,48,mixed,[(5,1),(7,1)])
    b25=selector(5,2,tiny_field(5,4))
    # 2^8-3^4=175; use the progression m=8+100j.
    s=simultaneous(4,108,b25,[(5,2)])
    assert len(s)==421200
    raw=[int(bool(x[0])) for x in powers(5,(2,1,0))][:31]
    ref=join(selector(5,1,raw),'100','010')
    u=trace_mask(5,(2,0,2,1),4,1,3*pow(16,-1,5)%5)
    v=trace_mask(5,(3,0,0,0,0,0,2,2),4,2,3*pow(4,-1,25)%25)
    for s,e in [(ref,1),(join(u,'1000','0100'),1),(join(v,'10','01'),2)]:
        data=large(s)
        if len(s)<=624: assert data==from_scratch(s)
        g,Q,B,M=data
        print("literal cycles, n,K,g,B,M,bitlength(Q1)",len(s),sum(s),g,B,M,(Q//M).bit_length())
        assert val(Q,5)==val(M,5)==e and Q>M
        assert B==M==5**e and g==(6505 if len(s)==465 else 1)
        if len(s)!=465:assert len(s)*sum(s)*g%5
    # A control where one layer survives after cancellation of the first.
    g,Q,B,M=from_scratch(join(u[::-1],'10','01'))
    print("partial loss control, n,v5(Q),B,M",312,val(Q,5),B,M)
    assert val(Q,5)==2 and (B,M)==(25,5)
    for p,h,r,coeff in [(7,6,3,(4,0,0,0,3,2)),(13,4,5,(6,0,1,2))]:
        trace=trace_mask(p,coeff,h,1,r)
        print("further trace checks, p,h,N",p,h,len(trace))
    # Count the five possible length lifts at each step.
    m=2
    for j in range(2,17):
        choices=[m+4*t*5**(j-1) for t in range(5)]
        good=[a for a in choices if (pow(2,4*a,5**(j+1))-81)%5**(j+1)==0]
        assert len(good)==1 and good[0]%5==2
        m=good[0]
    print("base-five lifts verified through modulus 5^17")
    # An incorrect orientation of the frequency need not preserve the prime.
    g,Q,B,M=from_scratch(join(u[::-1],'1000','0100'))
    print("reversed selector, n,v5(Q),v5(M)",624,val(Q,5),val(M,5))
    assert Q%5 or M%5
    print("PASS")


if __name__=='__main__':
    main()
