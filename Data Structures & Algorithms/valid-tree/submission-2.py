from collections import defaultdict, deque

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:


        if len(edges) != n-1:
            return False

        adjacency = defaultdict(list)


        for n1, n2 in edges:
            adjacency[n1].append(n2)
            adjacency[n2].append(n1)


        print(adjacency)


        visited = [False] * n
        visited[0] = True
        to_visit = deque([0])

        print(visited)

        while to_visit:
            visiting = to_visit.popleft()


            
            for nei in adjacency[visiting]:
                if not visited[nei]:
                    visited[nei] = True
                    to_visit.append(nei)
        
        return all(visited)



