def finish(clips, gpus_per_clip, seconds, gpus=8):
    lanes = gpus // gpus_per_clip
    return [(i // lanes + 1) * seconds for i in range(clips)]

for clips in (1, 8, 24):
    for name, per, sec in [("one clip on 8 GPUs", 8, 155.1),
                           ("two clips on 4 GPUs", 4, 288.7),
                           ("eight clips on 1 GPU", 1, 1041.5)]:
        t = finish(clips, per, sec)
        print(f"{clips:2} waiting, {name:20}  first {t[0]:5.0f} s   average "
              f"{sum(t) / len(t):5.0f} s   last {t[-1]:5.0f} s")
