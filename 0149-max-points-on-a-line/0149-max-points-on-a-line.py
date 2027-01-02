from collections import Counter
from math import gcd

class Solution:
    def maxPoints(self, points):
        ans = 0
        for i, (x1, y1) in enumerate(points):
            slopes = Counter()
            for x2, y2 in points[i+1:]:
                dx, dy = x2-x1, y2-y1
                g = gcd(dx, dy)
                if g:
                    dx, dy = dx//g, dy//g
                if dx < 0 or (dx == 0 and dy < 0):
                    dx, dy = -dx, -dy
                slopes[(dx, dy)] += 1
            ans = max(ans, 1 + max(slopes.values(), default=0))
        return ans