import math
import os
import re
import sys
from collections import Counter, defaultdict, deque
for path in os.scandir('/input'):
    sys.stdout = open(path.path.replace('in', 'out'), 'w')
    for rows in open(path).read().split(' ')[1:]:
        w = int(rows.split()[0]) + 1
        dist = [-(row in '.ES') for row in rows] + [0] * w
        start = rows.find('E')
        dist[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in node + w, node - w, node - 1, node + 1:
                if dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[rows.find('S')])