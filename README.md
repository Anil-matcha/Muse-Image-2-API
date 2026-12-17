# Muse Image 2 API

Python, JavaScript and curl examples for **Meta Muse Image 2** on Muapi: text-to-image and multi-reference image editing at 1K or 2K, in ten aspect ratios, for a flat $0.012 per image.

[Muse Image 2 API landing page](https://muapi.ai/muse-image-2) · [API reference](https://muapi.ai/docs/api-reference) · [Playground](https://muapi.ai/playground/muse-image-2-text-to-image) · [Create an API key](https://muapi.ai/access-keys) · [muapi.ai](https://muapi.ai)

## Related Projects

- [MuAPI](https://muapi.ai) — Unified API for image, video, and audio generation across hundreds of AI models.
- [Muse-Video-API](https://github.com/Anil-matcha/Muse-Video-API) — Meta Muse Video 2 examples on Muapi
- [AI-Image-Editing-API](https://github.com/Anil-matcha/AI-Image-Editing-API) — image editing endpoints on Muapi
- [Open-Generative-AI](https://github.com/Anil-matcha/Open-Generative-AI) — open-source generative media studio built on Muapi
- [muapi-cli](https://github.com/SamurAIGPT/muapi-cli) — call Muapi models from the terminal

## Endpoints

All endpoints are `POST https://api.muapi.ai/api/v1/<endpoint>` with an `x-api-key` header.

| Endpoint | Mode | Key fields |
|---|---|---|
| `muse-image-2-text-to-image` | Text to image | `prompt`, `aspect_ratio`, `resolution` |
| `muse-image-2-edit` | Image edit | `prompt`, `images_list` (1 to 10 public URLs), `aspect_ratio` (optional), `resolution` |

- `resolution`: `1K` (default) or `2K`.
- `aspect_ratio`: `1:1` (default), `2:3`, `3:2`, `3:4`, `4:3`, `4:5`, `5:4`, `9:16`, `16:9`, `21:9`. For edit, leave it unset to follow the reference images.
- One image per request. Send parallel requests for more.

## Pricing

| Resolution | Per image |
|---|---|
| 1K | $0.012 |
| 2K | $0.012 |

Check the [landing page](https://muapi.ai/muse-image-2) for current prices.

## Quick start

Muapi is asynchronous: submit a request, keep the returned `request_id`, then poll the result endpoint.

```bash
curl -X POST https://api.muapi.ai/api/v1/muse-image-2-text-to-image \
  -H "Content-Type: application/json" \
  -H "x-api-key: $MUAPI_API_KEY" \
  -d '{
    "prompt": "Warm morning sunlight across a minimalist wooden cafe table with latte art and a croissant, film photography",
    "aspect_ratio": "16:9",
    "resolution": "2K"
  }'

curl https://api.muapi.ai/api/v1/predictions/$REQUEST_ID/result \
  -H "x-api-key: $MUAPI_API_KEY"
```

The first call returns `{"request_id": "...", "status": "processing"}`. The poll returns `status` (`processing`, `completed`, `failed`) and, when completed, `outputs` with the image URL.

### Python client

```python
from muse_image import MuseImage

client = MuseImage()  # reads MUAPI_API_KEY

# Text to image
url = client.text_to_image("A cozy reading nook by a rain-streaked window, warm lamp light", aspect_ratio="4:5", resolution="2K")

# Edit or combine up to 10 reference images
url = client.edit(
    "Keep the product unchanged and replace the background with a sunlit coastal wooden table",
    images=["https://example.com/product.jpg"],
)
```

Pass `wait=False` to get the `request_id` back immediately and poll later with `client.wait(request_id)`. You can also set a webhook with the `?webhook=<url>` query parameter on submit.

Runnable scripts are in [`examples/`](examples):

```bash
pip install -r requirements.txt
export MUAPI_API_KEY=your_key
python3 examples/text_to_image.py "a lighthouse in a storm, oil painting"
python3 examples/edit.py IMAGE_URL "make it a snowy evening"
node examples/text_to_image.mjs "a lighthouse in a storm, oil painting"
```

## Choosing a mode

| You have | Use |
|---|---|
| Only an idea | `muse-image-2-text-to-image` |
| One or more images to restyle, composite or change | `muse-image-2-edit` |

## Resources

- Landing page: <https://muapi.ai/muse-image-2>
- API reference: <https://muapi.ai/docs/api-reference>
- Playground: <https://muapi.ai/playground/muse-image-2-text-to-image>
