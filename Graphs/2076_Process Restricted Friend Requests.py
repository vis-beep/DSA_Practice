
class Solution:
    def friendRequests(self, n, restrictions, requests):

        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            root_x = find(x)
            root_y = find(y)

            if root_x != root_y:
                parent[root_y] = root_x

        result = []

        for u, v in requests:

            ru = find(u)
            rv = find(v)

            # Already in the same group
            if ru == rv:
                result.append(True)
                continue

            can_merge = True

            # Check all restrictions
            for x, y in restrictions:

                rx = find(x)
                ry = find(y)

                if ((rx == ru and ry == rv) or
                    (rx == rv and ry == ru)):

                    can_merge = False
                    break

            if can_merge:
                union(ru, rv)
                result.append(True)
            else:
                result.append(False)

        return result
