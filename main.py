import math
import os
import re
import sys
from collections import Counter, defaultdict, deque
for path in os.scandir('/input'):
    sys.stdout = open(path.path.replace('in', 'out'), 'w')
    for rows in open(path).read().split(' ')[1:]:
        rows = rows[rows.find('\n') + 1:]
        dist = [-(row in '.S') for row in rows + '\n' * rows.find('\n')]
        queue = deque([rows.find('E')])
        while queue:
            node = queue.popleft()
            for nxt in rows.find('\n') + node + 1, node + 1, node - rows.find('\n') - 1, node - 1:
                if dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[rows.find('S')])