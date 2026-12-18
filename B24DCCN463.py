import re
from collections import Counter, defaultdict

with open("bai1.txt") as f:
    text = f.read().lower()
    words = re.findall(r"\S+", re.sub(r"[.,!:-]", " ", text))
    words = [w for w in words if re.fullmatch(r"[a-z]+", w)]

cnt = Counter(words)
groups = defaultdict(list)

for w in cnt:
    groups["".join(sorted(w))].append(w)

with open("B24DCCN463_result1.txt", "w") as f1, \
     open("B24DCCN463_exclude.txt", "w") as f2:

    for key in sorted(groups):
        group = sorted(groups[key])
        if len(group) >= 2:
            f1.write(", ".join(f"{w} ({cnt[w]})" for w in group) + "\n")
        else:
            w = group[0]
            f2.write(f"{w} ({cnt[w]})\n")