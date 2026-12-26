def clip(name, w, h, frames, fps, steps=40, layers=40, width=5120, gpus=8):
    latent = (1 + (frames - 1) // 4, h // 8, w // 8)      # what the VAE leaves over
    tokens = latent[0] * (latent[1] // 2) * (latent[2] // 2)
    raw = frames * w * h * 3 / 1e6                        # MB, 8 bits per color
    share = tokens * width * 2 / gpus                     # bytes per GPU, 16 bits
    moved = share * 4 * (gpus - 1) / gpus * layers * steps * 2 / 1e12
    print(f"{name:5} {frames / fps:5.2f} s  raw {raw:5.0f} MB  latent {str(latent):14}"
          f" {tokens:6} tokens  {moved:4.1f} TB per GPU")
    return tokens

small = clip("480p", 832, 480, 81, 16)
large = clip("720p", 1280, 720, 81, 16)
clip("10 s", 1280, 720, 161, 16)
print(f"720p has {large / small:.1f} times the tokens, "
      f"attention alone {(large / small) ** 2:.1f} times the work")
print(f"measured by the authors: {1041.5 / 326.9:.1f} times the time")
