import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import CubicSpline

def bump(z):
    out=np.zeros_like(z)
    ix=np.abs(z)<1
    out[ix]=np.exp(-1/(1-z[ix]**2))
    return out
def step(z):
    out=np.zeros_like(z);out[z>=1]=1
    ix=(z>0)&(z<1)
    a=np.exp(-1/z[ix]);b=np.exp(-1/(1-z[ix]))
    out[ix]=a/(a+b)
    return out
def plateau(x,inner,outer):return 1-step((np.abs(x)-inner)/(outer-inner))

def run(n,c,time):
    left=-4.;right=4.;x=np.linspace(left,right,n,endpoint=False);dx=x[1]-x[0]
    fine=np.linspace(left-1,right+1,160001)
    up=np.sqrt(2*c*np.maximum(1+fine,0))*plateau(fine,.25,.5)
    neg=bump((fine-1.4)/.3)
    un=up-np.trapezoid(up,fine)/np.trapezoid(neg,fine)*neg
    Pminus=1+np.interp(0,fine,cumulative_trapezoid(un*un/2,fine,initial=0))
    Pf=Pminus-cumulative_trapezoid(un*un/2,fine,initial=0)
    Af=cumulative_trapezoid(un,fine,initial=0)
    Ff=cumulative_trapezoid(Pf,fine,initial=0)
    Uf=CubicSpline(fine,un);Pfun=CubicSpline(fine,Pf);Ffun=CubicSpline(fine,Ff);Alphaf=CubicSpline(fine,Af)
    yL=x-time;yR=x+time
    PL=Pfun(yL);PR=Pfun(yR);uL=Uf(yL);uR=Uf(yR)
    B=1-(Ffun(yR)-Ffun(yL))
    A=(PR/PL)/np.sqrt(B)
    P=(PL+PR)/(2*A)
    dotlogA=-uR*uR/(2*PR)-uL*uL/(2*PL)+(PL+PR)/(2*B)
    R=A*P/(2*B)-dotlogA/4
    alpha=Alphaf(yL);pi=-uL
    g=Pminus;b=-2/(3*g);ct=2/(3*g)
    N=plateau(x,.22,.45);M=bump(x/.18)
    d=lambda z:(np.roll(z,2)-8*np.roll(z,1)+8*np.roll(z,-1)-np.roll(z,-2))/(12*dx)
    dd=lambda z:(-np.roll(z,2)+16*np.roll(z,1)-30*z+16*np.roll(z,-1)-np.roll(z,-2))/(12*dx*dx)
    def H0():
        u=d(alpha)
        C=-2*dd(B)/np.sqrt(A)+d(B)**2/(2*np.sqrt(A)*B)+d(A)*d(B)/A**1.5
        return A**1.5*P*P/B-4*np.sqrt(A)*P*R-C/2+(pi*pi+u*u)/(2*np.sqrt(A))
    def K(A,B,P,R,alpha,pi,repair):
        Gamma=2*A**1.5*P/B-4*np.sqrt(A)*R
        S=lambda a:dd(a)/(2*a)-5*d(a)**2/(8*a*a)
        W1=dd(Gamma)/(2*A)-dd(A)*Gamma/(2*A*A)-5*d(A)*d(Gamma)/(4*A*A)+5*d(A)**2*Gamma/(4*A**3)
        T=A*(Gamma/A-g)**3/(24*g)
        Ctr=A*np.exp(-P*np.sqrt(A)*(B-1))
        old=(-S(A)+b*W1+T+ct*(S(Ctr)-S(A)))/np.sqrt(A)
        if not repair:return old
        q=(pi*pi+d(alpha)**2)/(2*A)
        c0=-(4*g+33)/24
        c1=-1/(6*g)
        Cref=A*np.exp((B-1)*Gamma/(2*A**1.5*P))
        return old+S(Cref)/np.sqrt(A)+c0*np.sqrt(A)*(B-1)*q+c1*(B-1)*d(q)
    def flow(smear):
        Q=(pi*pi+d(alpha)**2)/2
        a=smear*(2*A**1.5*P/B-4*np.sqrt(A)*R)
        bb=-2*smear*np.sqrt(A)*P
        p=-smear*(1.5*np.sqrt(A)*P*P/B-2*P*R/np.sqrt(A))+smear*Q/(2*A**1.5)-smear*d(B)**2/(8*A**1.5*B)-d(smear)*d(B)/(2*A**1.5)
        r=smear*A**1.5*P*P/(2*B*B)-.5*(dd(smear/np.sqrt(A))+smear*d(B)**2/(4*np.sqrt(A)*B*B)+d(smear*d(B)/(2*np.sqrt(A)*B))+d(smear*d(A)/(2*A**1.5)))
        dalpha=smear*pi/np.sqrt(A)
        dpi=d(smear*d(alpha)/np.sqrt(A))
        return a,bb,p,r,dalpha,dpi
    def dk(smear,repair):
        h=1e-22;z=flow(smear)
        return np.imag(K(A+1j*h*z[0],B+1j*h*z[1],P+1j*h*z[2],R+1j*h*z[3],alpha+1j*h*z[4],pi+1j*h*z[5],repair))/h
    defect=dx*np.sum(N*dk(M,False)-M*dk(N,False))
    repaired=dx*np.sum(N*dk(M,True)-M*dk(N,True))
    D=P*d(A)+2*R*d(B)+pi*d(alpha)-2*d(P*A)
    pred=-11*c*time*dx*np.sum(M)
    ix=np.abs(x)<.18
    print(n,c,time,'Hmax',np.max(np.abs(H0()[ix])),'Dmax',np.max(np.abs(D[ix])),
          'old/pred',defect/pred if pred else None,'new/pred',repaired/pred if pred else None,flush=True)
if __name__=='__main__':
    for c in (.001,.0005):
        for n in (4096,8192):
            for t in (0,.01,.005,.0025):run(n,c,t)
