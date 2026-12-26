import math, random

COLORS = {"red": (1, 0, 0), "green": (0, 1, 0), "blue": (0, 0, 1)}

def denoise(frames, together, steps=40, seed=4):
    rnd = random.Random(seed)
    x = [[rnd.gauss(0, 1) for _ in range(3)] for _ in range(frames)]    # pure noise
    for i in range(steps):
        t0, t1 = i / steps, (i + 1) / steps            # 0 is noise, 1 is the picture
        s = 1 - t0
        votes = []                                     # how well does each color fit?
        for f in x:
            votes.append([-sum((v - t0 * c) ** 2 for v, c in zip(f, col)) / (2 * s * s)
                          for col in COLORS.values()])
        if together:                                   # every frame sees all the others
            total = [sum(v[k] for v in votes) for k in range(3)]
            votes = [total] * frames
        for f, vote in zip(x, votes):
            top = max(vote); w = [math.exp(v - top) for v in vote]
            guess = [sum(wk * col[d] for wk, col in zip(w, COLORS.values())) / sum(w)
                     for d in range(3)]                # the model's idea of the picture
            for d in range(3):
                f[d] += (t1 - t0) * (guess[d] - f[d]) / s      # one small step toward it
    return [max(COLORS, key=lambda n: sum(a * b for a, b in zip(f, COLORS[n]))) for f in x]

print("each frame alone:   ", " ".join(denoise(8, together=False)))
print("all frames together:", " ".join(denoise(8, together=True)))
