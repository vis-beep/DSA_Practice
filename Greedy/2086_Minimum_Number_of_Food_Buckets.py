
class Solution:
    def minimumBuckets(self, hamsters: str) -> int:

        n = len(hamsters)
        buckets = 0
        arr = list(hamsters)

        for i in range(n):

            if arr[i] == 'H':

                # Already fed by left bucket
                if i > 0 and arr[i - 1] == 'B':
                    continue

                # Already fed by right bucket
                if i < n - 1 and arr[i + 1] == 'B':
                    continue

                # Place bucket on right
                if i < n - 1 and arr[i + 1] == '.':
                    arr[i + 1] = 'B'
                    buckets += 1

                # Otherwise place bucket on left
                elif i > 0 and arr[i - 1] == '.':
                    arr[i - 1] = 'B'
                    buckets += 1

                # Cannot feed this hamster
                else:
                    return -1

        return buckets
