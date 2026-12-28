#このテンプレートは
#https://github.com/chasoyawarakai/chasoyawarakai.github.io
#に公開しています
#コンテスト中にはAIを使っていません!!

from collections import deque
n,m=map(int,input().split())
graph=[[]for _ in range(n)]
for _ in range(m):
    u,v=map(int,input().split())
    graph[u-1].append(v-1)
    graph[v-1].append(u-1)
def bfs(start):
    kyori=[-1]*n
    q=deque([start])
    kyori[start]=0
    while q:
        now=q.popleft()
        for next in graph[now]:
            if kyori[next]==-1:
                kyori[next]=kyori[now]+1
                q.append(next)
    return kyori
memo=bfs(0)
print(memo[-1])
