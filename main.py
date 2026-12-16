import math
import os
import re
import sys
from collections import Counter, defaultdict, deque
for path in os.scandir('/input'):
    for rows in open(path).read().split(' ')[1:]:
        rows = rows[rows.find('\n') + 1:]
        dist = [-(row in '.ES') for row in rows + '\n' * rows.find('\n')]
        start = rows.find('E')
        dist[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in node + rows.find('\n') + 1, node - rows.find('\n') - 1, node - 1, node + 1:
                if dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[rows.find('S')], file=open(path.path.replace('in', 'out'), 'a'))