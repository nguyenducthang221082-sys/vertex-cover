import os
import sys
sys.setrecursionlimit(10000)

def solve_graph(n, adj):
    full = (1 << n) - 1
    cache = {}

    def mis(verts):
        # maximum independent set size within verts (bitmask)
        got = cache.get(verts)
        if got is not None:
            return got
        count = 0
        v = verts
        # reductions: isolated / leaf vertices can always be taken
        while True:
            m = v
            reduced = False
            while m:
                b = m & -m
                m ^= b
                if not (b & v):
                    continue
                i = b.bit_length() - 1
                nb = adj[i] & v
                d = nb.bit_count()
                if d == 0:
                    count += 1
                    v ^= b
                    reduced = True
                elif d == 1:
                    count += 1
                    v &= ~(b | nb)
                    reduced = True
            if not reduced or not v:
                break
        if not v:
            cache[verts] = count
            return count
        # branch on a highest-degree vertex
        best_i = -1
        best_d = -1
        best_nb = 0
        m = v
        while m:
            b = m & -m
            i = b.bit_length() - 1
            nb = adj[i] & v
            d = nb.bit_count()
            if d > best_d:
                best_d = d
                best_i = i
                best_nb = nb
            m ^= b
        bit = 1 << best_i
        take = 1 + mis(v & ~(bit | best_nb))
        skip = mis(v ^ bit)
        ans = count + (take if take > skip else skip)
        cache[verts] = ans
        return ans

    return n - mis(full)

def main():
    if os.path.isdir('/input'):
        name = os.listdir('/input')[0]
        with open('/input/' + name, 'rb') as f:
            data = f.read()
    else:
        name = None
        data = sys.stdin.buffer.read()
    nums = list(map(int, data.split()))
    if not nums:
        out = ''
    else:
        t = nums[0]
        p = 1
        answers = []
        for _ in range(t):
            n = nums[p]; m = nums[p + 1]; p += 2
            adj = [0] * n
            for _ in range(m):
                u = nums[p]; w = nums[p + 1]; p += 2
                adj[u] |= 1 << w
                adj[w] |= 1 << u
            answers.append(str(solve_graph(n, adj)))
        out = '\n'.join(answers) + '\n'
    if name is not None:
        os.makedirs('/output', exist_ok=True)
        with open('/output/' + name[:-3] + '.out', 'w') as f:
            f.write(out)
    else:
        sys.stdout.write(out)

main()
