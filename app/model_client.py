import json
import urllib.request
import urllib.error

from .config import (
    MODEL_BASE_URL,
    MODEL_NAME,
    MODEL_API_KEY,
    MODEL_TIMEOUT_SECONDS
)


def request_plan(
    system_prompt: str,
    instruction: str,
    image_data_uri: str,
    width: int,
    height: int
) -> str:

    if not MODEL_BASE_URL or not MODEL_NAME:
        raise RuntimeError(
            "Model not configured. Set MODEL_BASE_URL and MODEL_NAME in .env. "
            "A vision-capable model is required."
        )

    payload = {
        "model": MODEL_NAME,
        "temperature": 0.6,
        "top_p": 0.95,
        "max_tokens": 700,
        "stream": False,
        "messages": [
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": (
                            f"User request: {instruction}\n"
                            f"Screenshot dimensions: {width}x{height}. "
                            "Return JSON only."
                        )
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": image_data_uri
                        }
                    }
                ]
            }
        ]
    }

    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json"
    }

    if MODEL_API_KEY:
        headers["Authorization"] = f"Bearer {MODEL_API_KEY}"

    request = urllib.request.Request(
        MODEL_BASE_URL + "/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST"
    )

    try:
        with urllib.request.urlopen(
            request,
            timeout=MODEL_TIMEOUT_SECONDS
        ) as response:

            result = json.loads(
                response.read().decode("utf-8")
            )

        return result["choices"][0]["message"]["content"]

    except urllib.error.HTTPError as exc:

        detail = exc.read().decode(
            "utf-8",
            errors="replace"
        )[:1000]

        raise RuntimeError(
            f"Model endpoint returned HTTP {exc.code}: {detail}"
        ) from exc

    except urllib.error.URLError as exc:

        raise RuntimeError(
            f"Could not reach model endpoint: {exc.reason}"
        ) from exc

    except (KeyError, IndexError, TypeError) as exc:

        raise RuntimeError(
            "Unexpected response format from model endpoint."
        ) from exc
