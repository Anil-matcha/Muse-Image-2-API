import sys; sys.path.insert(0, "..")
from muse_image import MuseImage
if len(sys.argv) < 3:
    sys.exit("usage: python3 examples/edit.py IMAGE_URL [IMAGE_URL ...] 'instruction'")
*images, prompt = sys.argv[1:]
print(MuseImage().edit(prompt, images, resolution="2K"))
