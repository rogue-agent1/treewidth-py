#!/usr/bin/env python3
"""Treewidth estimation — greedy min-degree elimination."""

def treewidth_greedy(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges: adj[u].add(v); adj[v].add(u)
    tw = 0; eliminated = [False]*n
    for _ in range(n):
        # Pick vertex with min degree among remaining
        best = -1; best_deg = float('inf')
        for v in range(n):
            if not eliminated[v] and len(adj[v]) < best_deg:
                best_deg = len(adj[v]); best = v
        tw = max(tw, best_deg)
        # Eliminate: make neighbors a clique
        nbrs = [u for u in adj[best] if not eliminated[u]]
        for i in range(len(nbrs)):
            for j in range(i+1, len(nbrs)):
                adj[nbrs[i]].add(nbrs[j]); adj[nbrs[j]].add(nbrs[i])
        eliminated[best] = True
        for u in adj[best]: adj[u].discard(best)
    return tw

def main():
    # Path: tw=1, Cycle: tw=2, K4: tw=3
    print(f"Path tw: {treewidth_greedy(4, [(0,1),(1,2),(2,3)])}")
    print(f"K4 tw: {treewidth_greedy(4, [(i,j) for i in range(4) for j in range(i+1,4)])}")

if __name__ == "__main__": main()
