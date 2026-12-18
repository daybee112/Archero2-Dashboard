exec(open('proto.py').read())
import pickle, os, collections
G2=32
def gdesc(W, box, keep_r=0.36, thr=0.3):
    x0b,y0b,x1b,y1b=box; cx=(x0b+x1b)/2; cy=(y0b+y1b)/2; side=min(x1b-x0b,y1b-y0b); r=keep_r*side
    X0=int(max(0,cx-r)); Y0=int(max(0,cy-r)); X1=int(min(W.shape[1],cx+r)); Y1=int(min(W.shape[0],cy+r))
    sub=W[Y0:Y1,X0:X1]; m=(sub>thr).astype(np.uint8)
    n,lab,st,cen=cv2.connectedComponentsWithStats(m)
    if n<2: return None
    yy,xx=np.mgrid[0:sub.shape[0],0:sub.shape[1]]; dist=np.hypot(xx+X0-cx,yy+Y0-cy)
    big=max(st[1:,4]); kb=1+int(np.argmax(st[1:,4])); bx,by,bw,bh=st[kb,:4]; Lb=max(bw,bh)
    def gap(k):   # distance between this blob's box and the main blob's box
        x,y,w_,h_=st[k,:4]; gx=max(0,max(bx-(x+w_),x-(bx+bw))); gy=max(0,max(by-(y+h_),y-(by+bh))); return max(gx,gy)
    cd=lambda k: np.hypot(cen[k][0]+X0-cx,cen[k][1]+Y0-cy)
    keep=[k for k in range(1,n) if k==kb or (dist[lab==k].min()<0.9*r and cd(k)<0.7*r and (st[k,4]>=0.15*big or (st[k,4]>=max(3,0.01*big) and sub[lab==k].max()>=0.7 and gap(k)<=0.35*Lb)))]
    mk=np.isin(lab,keep)
    ys,xs=np.nonzero(mk)
    if len(xs)<5: return None
    a,b,c,d=xs.min(),ys.min(),xs.max()+1,ys.max()+1; L=max(c-a,d-b); mx=(a+c)/2; my=(b+d)/2
    g=np.where(cv2.dilate(mk.astype(np.uint8),np.ones((3,3),np.uint8))>0,sub,0).astype(np.float32)
    pad=int(L*0.6)+2; g=np.pad(g,pad); mx+=pad; my+=pad
    crop=g[int(my-L/2*1.08):int(my+L/2*1.08), int(mx-L/2*1.08):int(mx+L/2*1.08)]
    if crop.size==0: return None
    return area_resize(crop,G2)
def area_w(n,m):   # m x n matrix: output cell i covers source [i*n/m,(i+1)*n/m); weights = overlap, rows sum to 1
    A=np.zeros((m,n))
    for i in range(m):
        a=i*n/m; b=(i+1)*n/m
        for j in range(int(a),min(n,int(np.ceil(b)))):
            A[i,j]=min(b,j+1)-max(a,j)
        A[i]/=A[i].sum()
    return A
def area_resize(img,m):
    h,w=img.shape; return area_w(h,m)@img.astype(np.float64)@area_w(w,m).T
def nccs(p,q,R=1):
    bestv=-1
    for dy in range(-R,R+1):
        for dx in range(-R,R+1):
            a=p[max(0,dy):G2+min(0,dy), max(0,dx):G2+min(0,dx)]; b=q[max(0,-dy):G2+min(0,-dy), max(0,-dx):G2+min(0,-dx)]
            a=a-a.mean(); b=b-b.mean(); d=np.sqrt((a*a).sum()*(b*b).sum())
            if d: bestv=max(bestv,float((a*b).sum()/d))
    return bestv
