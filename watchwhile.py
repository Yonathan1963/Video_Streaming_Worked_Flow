def head_start(length, chunk, ratio):
    """ratio = seconds of work per second of video"""
    n = round(length / chunk)
    ready = [(i + 1) * chunk * ratio for i in range(n)]       # chunk i is finished
    return max(r - i * chunk for i, r in enumerate(ready))    # and must not be late

for name, ratio in [("live model, 17 fps for 16 fps", 16 / 17), ("just too slow", 1.1),
                    ("8 GPUs, large model", 155.1 / 5.0625),
                    ("1 GPU, large model", 1041.5 / 5.0625)]:
    waits = [head_start(60, c, ratio) for c in (1, 5)]
    print(f"{name:30} ratio {ratio:6.2f}   wait {waits[0]:7.1f} s   "
          f"with 5 s chunks {waits[1]:7.1f} s")
