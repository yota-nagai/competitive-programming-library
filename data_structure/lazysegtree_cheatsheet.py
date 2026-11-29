"""
遅延セグメント木（ac-library-python）チートシート   
https://github.com/not522/ac-library-python/blob/master/atcoder/lazysegtree.py
"""
from atcoder.lazysegtree import LazySegTree

A=list(map(int,input().split()))
INF=1<<60

# 区間加算（+f）・区間最小/最大値
lazyseg=LazySegTree(
    op=min,  # max
    e=INF,   # -INF
    mapping=lambda f,x:x+f,
    composition=lambda f,g:g+f,
    id_=0,
    v=A
)

# 区間加算（+f）・区間和
lazyseg=LazySegTree(
    op=lambda x,y:(x[0]+y[0],x[1]+y[1]),
    e=(0,0),
    mapping=lambda f,x:(x[0]+f*x[1],x[1]),
    composition=lambda f,g:g+f,
    id_=0,
    v=[(a,1) for a in A]  # (区間和,区間長)を保持
)

# 区間更新（fに置換）・区間最小/最大値
lazyseg=LazySegTree(
    op=min,  # max
    e=INF,   # -INF
    mapping=lambda f,x:x if f==None else f,
    composition=lambda f,g:g if f==None else f,
    id_=None,
    v=A
)

# 区間更新（fに置換）・区間和
lazyseg=LazySegTree(
    op=lambda x,y:(x[0]+y[0],x[1]+y[1]),
    e=(0,0),
    mapping=lambda f,x:x if f==None else (f*x[1],x[1]),
    composition=lambda f,g:g if f==None else f,
    id_=None,
    v=[(a,1) for a in A]  # (区間和,区間長)を保持
)

# 区間アフィン変換（x ↦ ax + b）・区間和（MODで割った余り）
# lazyseg.apply(l,r,(a,b)) で区間 [l,r) の各要素を変換
MOD=998244353
lazyseg=LazySegTree(
    op=lambda x,y:((x[0]+y[0])%MOD,x[1]+y[1]),         
    e=(0,0),
    mapping=lambda f,x:((f[0]*x[0]+f[1]*x[1])%MOD,x[1]),
    composition=lambda f,g:((f[0]*g[0])%MOD,(f[0]*g[1]+f[1])%MOD),
    id_=(1,0),
    v=[(a%MOD,1) for a in A]  # (区間和,区間長)を保持  
)

# 区間01反転・区間和
# lazyseg.apply(l,r,1) で区間 [l,r) の各要素を反転
lazyseg=LazySegTree(
    op=lambda x,y:(x[0]+y[0],x[1]+y[1]),
    e=(0,0),
    mapping=lambda f,x:(x[1]-x[0],x[1]) if f==1 else x,
    composition=lambda f,g:f^g,
    id_=0,
    v=[(a,1) for a in A]  # (区間和,区間長)を保持
)