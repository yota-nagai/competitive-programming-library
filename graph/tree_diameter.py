# 木の直径：木の中で最も離れた2頂点間の距離 
# 任意の頂点vについて, 木の直径の端点 p1,p2 のいずれかはvから最も遠い

def tree_diameter(graph,weighted):
    """ 
    (木の直径, それを構成するパス) を返す   ※ 辺の重みは非負が前提
    weighted = True : 重み付き木 
    weighted = False: 重みなし木
    """
    def dfs(start):
        parent=[-1]*n
        dist=[-1]*n
        dist[start]=0
        stack=[start]
        if weighted:
            while len(stack)>0:
                i=stack.pop()
                for j,w in graph[i]:
                    if j==parent[i]:
                        continue
                    parent[j]=i
                    dist[j]=dist[i]+w
                    stack.append(j)
        else:
            while len(stack)>0:
                i=stack.pop()
                for j in graph[i]:
                    if j==parent[i]:
                        continue
                    parent[j]=i
                    dist[j]=dist[i]+1
                    stack.append(j)           
        return dist,parent       

    n=len(graph)
    dist1,parent1=dfs(0)
    p1=dist1.index(max(dist1))
    dist2,parent2=dfs(p1)
    p2=dist2.index(max(dist2))

    path=[]
    i=p2
    while True:
        path.append(i)
        if i==p1:
            break
        i=parent2[i]

    return dist2[p2],path



# ------------------------------------------------------------
N=int(input())
graph=[[] for _ in range(N)]
for _ in range(N-1):
    # 重み付きケース
    u,v,w=map(int,input().split())
    u-=1
    v-=1
    graph[u].append((v,w))
    graph[v].append((u,w))

    # 重みなしケース
    # u,v=map(int,input().split())
    # u-=1
    # v-=1
    # graph[u].append(v)
    # graph[v].append(u)