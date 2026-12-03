"""Two-time absolute-flash transport checks; arbitrary finite pure-state isometries."""
from math import cos, sin, sqrt


def total_variation(a,b):
    return sum(abs(x-y) for x,y in zip(a,b))/2


def transport(psi,u,old,new,beta):
    xs,ys = list(dict.fromkeys(old)),list(dict.fromkeys(new))
    nx,ny = len(xs),len(ys)
    ix = [xs.index(x) for x in old]
    iy = [ys.index(y) for y in new]
    L = [[0. for _ in ys] for _ in xs]
    q = [0. for _ in ys]
    links = [[] for _ in range(nx+ny)]
    for j,row in enumerate(u):
        amps = [0j for _ in xs]
        for i,value in enumerate(row):
            amps[ix[i]] += value*psi[i]
            if abs(value)>1e-14:  # analytic zeros are exact in the examples
                links[ix[i]].append(nx+iy[j])
                links[nx+iy[j]].append(ix[i])
        q[iy[j]] += abs(sum(amps))**2
        for x,amp in enumerate(amps):
            L[x][iy[j]] += abs(amp)**2
    p = [sum(row) for row in L]
    bar = [sum(row[y] for row in L) for y in range(ny)]
    assert abs(sum(q)-1)<1e-12 and abs(sum(p)-1)<1e-12
    T = [[0. for _ in ys] for _ in ys]
    supply,demand = bar[:],q[:]
    for y in range(ny):
        taken = min(supply[y],demand[y])
        T[y][y] = taken
        supply[y] -= taken
        demand[y] -= taken

    def transfer(ids):
        den = max(sum(supply[j] for j in ids),sum(demand[j] for j in ids))
        if den==0:
            return
        s,d = supply[:],demand[:]
        for i in ids:
            for j in ids:
                mass = s[i]*d[j]/den
                T[i][j] += mass
                supply[i] -= mass
                demand[j] -= mass

    seen = set()
    for start in range(nx+ny):
        if start in seen: continue
        component,stack = set([start]),[start]
        while stack:
            i = stack.pop()
            for j in links[i]:
                if j not in component: component.add(j); stack.append(j)
        seen.update(component)
        ids = sorted(j-nx for j in component if j>=nx)
        for group in dict.fromkeys(beta(ys[j]) for j in ids):
            transfer([j for j in ids if beta(ys[j])==group])
        transfer(ids)
    F = [[sum(L[x][z]*T[z][y]/bar[z] for z in range(ny) if bar[z]>0)
          for y in range(ny)] for x in range(nx)]
    cost = sum(total_variation(a,b) for a,b in zip(F,L))
    assert abs(cost-total_variation(q,bar)) < 1e-12
    assert max(abs(sum(row)-px) for row,px in zip(F,p))<1e-12
    assert max(abs(sum(F[x][y] for x in range(nx))-v) for y,v in enumerate(q))<1e-12
    return xs,ys,F,q,bar,cost


def spectator(angle):
    # Input basis (friend bit a, spectator microstate s).
    # At zero error, an ideal copy into R and an interferometric
    # spectator readout: output (a, R=a, j); H acts on s.
    h = 1/sqrt(2)
    raw = [0.61,0.27,0.22,0.69]
    norm = sqrt(sum(x*x for x in raw))
    psi = [x/norm for x in raw]
    assert abs(psi[0]*psi[3]-psi[1]*psi[2])>.25
    old = [(a,s) for a in range(2) for s in range(2)]
    new = [(a,r,j) for a in range(2) for r in range(2) for j in range(2)]
    u = []
    for a,r,j in new:
        row = []
        for aa,s in old:
            rotation = ((cos(angle) if a==aa else (1 if a==1 else -1)*sin(angle))
                        if a==r else 0.)
            row.append(rotation*h*(-1 if j*s else 1))
        u.append(row)
    for i in range(4):
        for j in range(4):
            assert abs(sum(row[i]*row[j] for row in u)-(i==j))<1e-12
    xs,ys,F,_,_,cost = transport(psi,u,old,new,lambda y:y[:2])
    wrong = sum(F[i][j] for i,x in enumerate(xs) for j,y in enumerate(ys)
                if (x[0],x[0])!=y[:2])
    delta = 2*sin(abs(angle)/2)
    bound = delta+2*delta**2
    assert wrong<=bound+1e-12
    if angle==0: assert wrong==0 and cost>.3
    if angle>0: assert wrong>angle/5
    print(f"copy rotation {angle:.4f}, wrong historical bit {wrong:.9f}, "
          f"bound {bound:.9f}, sharp mean branch correction {cost:.9f}")


def reversal(overlap):
    # Populated logical input basis |S=a,O=a,R=h>. Erase the O copy
    # coherently, apply H to S, leave the possibly nonorthogonal tag R.
    # R microstates are not distinguished at the friend cut.
    psi = [1/sqrt(2),0.,overlap/sqrt(2),sqrt(1-overlap**2)/sqrt(2)]
    old = [0,0,1,1]
    new = [(s,r) for s in range(2) for r in range(2)]
    u = [[((-1)**(a*s)/sqrt(2) if h==r else 0.) for a in range(2) for h in range(2)]
         for s,r in new]
    # Wigner reports X only for the partial tag; separate check reads perfect R.
    xs,ys,F,q,bar,cost = transport(psi,u,old,[s for s,r in new],lambda y:0)
    assert abs(q[0]-(1+overlap)/2)<1e-12
    assert abs(cost-abs(overlap)/2)<1e-12
    if overlap==1: assert all(abs(row[0]-.5)<1e-12 for row in F)
    if overlap==0:
        # Restrict to the known prepared code where the old friend bit was copied
        # perfectly to R. Ordinary unitary matrix on that code is an isometry.
        code = [0,3]
        _,ys,F,_,_,_ = transport([psi[i] for i in code],[[row[i] for i in code] for row in u],
                                  [0,1],new,lambda y:y[1])
        assert all(F[x][j]<1e-15 for x in (0,1) for j,y in enumerate(ys) if x!=y[1])
    print(f"friend reversal, tag overlap {overlap:.2f}: P(+)={q[0]:.6f}, "
          f"dephased {bar[0]:.6f}, minimum change {cost:.6f}")


def supported_min_cost(p,q,L,allowed):
    """Minimum-cost bipartite flow, retaining exact rational data when supplied."""
    nx,ny = len(p),len(q)
    source,sink = nx+ny,nx+ny+1
    graph = [[] for _ in range(sink+1)]

    def edge(i,j,capacity,cost):
        forward = [j,len(graph[j]),capacity,cost]
        backward = [i,len(graph[i]),0,-cost]
        graph[i].append(forward)
        graph[j].append(backward)

    for i,prob in enumerate(p):
        edge(source,i,prob,0)
    for i in range(nx):
        for j in range(ny):
            if allowed[i][j]:
                edge(i,nx+j,L[i][j],0)
                edge(i,nx+j,1,1)
    for j,prob in enumerate(q):
        edge(nx+j,sink,prob,0)
    total = cost = 0
    while total<sum(p):
        previous = [None]*len(graph)
        distance = [float('inf')]*len(graph)
        distance[source] = 0
        # Reverse arcs in the residual network may have negative cost.
        for _ in range(len(graph)-1):
            changed = False
            for i,edges in enumerate(graph):
                for slot,(j,_,cap,price) in enumerate(edges):
                    if cap>0 and distance[i]+price<distance[j]:
                        distance[j] = distance[i]+price
                        previous[j] = (i,slot)
                        changed = True
            if not changed: break
        assert previous[sink] is not None
        path = []
        j = sink
        while j!=source:
            i,slot = previous[j]
            path.append((i,slot))
            j = i
        mass = min(graph[i][slot][2] for i,slot in path)
        for i,slot in path:
            j,rev,_,price = graph[i][slot]
            graph[i][slot][2] -= mass
            graph[j][rev][2] += mass
            cost += mass*price
        total += mass
    return cost


def strict_edge_example():
    from fractions import Fraction as Fr
    h = 1/sqrt(2)
    u = [[h,h,0,0],[h,-h,0,0],[0,0,h,h],[0,0,h,-h]]
    psi = [.5]*4
    _,_,F,q,bar,cost = transport(psi,u,[0,1,2,3],[0,1,1,2],lambda y:0)
    quarter,eighth = Fr(1,4),Fr(1,8)
    p = [quarter]*4
    target = [2*quarter,2*quarter,0]
    L = [[eighth,eighth,0],[eighth,eighth,0],[0,eighth,eighth],[0,eighth,eighth]]
    assert max(abs(a-b) for a,b in zip(q,target))<1e-14
    assert total_variation(bar,[quarter,2*quarter,quarter])<1e-14
    strict = supported_min_cost(p,target,L,[[v>0 for v in row] for row in L])
    minimum = supported_min_cost(p,target,L,[[True]*3 for _ in p])
    forbidden = F[2][0]+F[3][0]
    assert minimum==quarter and strict==2*quarter
    assert abs(cost-minimum)<1e-14 and abs(forbidden-quarter)<1e-14
    print(f"four-state exact min-cost flow: unrestricted {minimum}, supported {strict}; "
          f"unrestricted forbidden-edge mass {forbidden:.6f}")


def three_cuts():
    h = 1/sqrt(2)
    psi,u = [h,h],[[1.,0.],[0.,1.]]
    def agreement(middle):
        _,_,first,_,_,_ = transport(psi,u,[0,1],middle,lambda y:y)
        _,_,second,_,_,_ = transport(psi,u,middle,[0,1],lambda y:y)
        # Compose the two stochastic transitions; first already includes initial p.
        return sum(first[x][b]*second[b][x]/sum(second[b]) for x in range(2)
                   for b in range(len(second)) if sum(second[b])>0)
    kept = agreement([(0,'constant'),(1,'constant')])
    dropped = agreement(['constant','constant'])
    assert abs(kept-1)<1e-14 and abs(dropped-.5)<1e-14
    print(f"three-cut identity: stored bookkeeping bit agreement {kept:.6f}, "
          f"erroneous singleton agreement {dropped:.6f}")


if __name__=="__main__":
    for angle in [0.,.001,.01,.05]:
        spectator(angle)
    for overlap in [0.,.37,1.]:
        reversal(overlap)
    strict_edge_example()
    three_cuts()
    print("All checks passed.")
