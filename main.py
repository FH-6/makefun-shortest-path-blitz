import gc
import heapq
import os


def main():
    gc.disable()
    input_dir = os.environ.get("SHORTEST_PATH_INPUT_DIR", "/input")
    output_dir = os.environ.get("SHORTEST_PATH_OUTPUT_DIR", "/output")
    name = next(name for name in os.listdir(input_dir) if name.endswith(".in"))
    with open(os.path.join(input_dir, name), "rb") as file:
        data = list(map(int, file.read().split()))
    n, m, q = data[:3]
    answers = ["-1"] * q

    if m == 0:
        for i in range(q):
            j = 3 + 2 * i
            if data[j] == data[j + 1]:
                answers[i] = "0"
    else:
        adj = [[] for _ in range(n)]
        end = 3 + 3 * m
        for j in range(3, end, 3):
            adj[data[j]].append((data[j + 1], data[j + 2]))

        groups = {}
        for i in range(q):
            j = end + 2 * i
            s, t = data[j], data[j + 1]
            if s == t:
                answers[i] = "0"
                continue
            if not adj[s]:
                continue
            targets = groups.get(s)
            if targets is None:
                groups[s] = {t: [i]}
            else:
                indices = targets.get(t)
                if indices is None:
                    targets[t] = [i]
                else:
                    indices.append(i)

        dist = [0] * n
        seen = [0] * n
        epoch = 0
        push = heapq.heappush
        pop = heapq.heappop
        for s, targets in groups.items():
            epoch += 1
            dist[s] = 0
            seen[s] = epoch
            heap = [(0, s)]
            target_pop = targets.pop
            while heap:
                d, u = pop(heap)
                if d != dist[u]:
                    continue
                indices = target_pop(u, None)
                if indices is not None:
                    answer = str(d)
                    for i in indices:
                        answers[i] = answer
                    if not targets:
                        break
                for v, w in adj[u]:
                    nd = d + w
                    if seen[v] != epoch or nd < dist[v]:
                        seen[v] = epoch
                        dist[v] = nd
                        push(heap, (nd, v))

    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, name[:-3] + ".out"), "wb") as file:
        file.write(("\n".join(answers) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
