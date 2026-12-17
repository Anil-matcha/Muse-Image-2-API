import sys; sys.path.insert(0, "..")
from muse_image import MuseImage
prompt = sys.argv[1] if len(sys.argv) > 1 else "Warm morning sunlight across a minimalist wooden cafe table with latte art and a croissant, film photography"
print(MuseImage().text_to_image(prompt, aspect_ratio="16:9", resolution="2K"))
