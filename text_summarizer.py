import os
import requests


def summarize(text):
    api_key = os.getenv("ANTHROPIC_API_KEY")

    if not api_key:
        print("Error: ANTHROPIC_API_KEY is not set.")
        return None

    url = "https://api.anthropic.com/v1/messages"

    headers = {
        "x-api-key": api_key,
        "anthropic-version": "2023-06-01",
        "content-type": "application/json"
    }

    payload = {
        "model": "claude-sonnet-4-6",
        "max_tokens": 200,
        "messages": [
            {
                "role": "user",
                "content": f"Summarize this text:\n\n{text}"
            }
        ]
    }

    try:
        response = requests.post(
            url,
            headers=headers,
            json=payload,
            timeout=30
        )

        response.raise_for_status()

        data = response.json()
        return data["content"][0]["text"]

    except requests.exceptions.Timeout:
        print("Error: Request timed out.")

    except requests.exceptions.RequestException as e:
        print(f"API request failed: {e}")

    except (KeyError, IndexError):
        print("Error: Unexpected API response.")

    return None


def main():
    print("===================================")
    print("       AI TEXT SUMMARIZER")
    print("===================================")

    text = input("\nEnter text to summarize:\n")

    if not text.strip():
        print("Text cannot be empty.")
        return

    summary = summarize(text)

    if summary:
        print("\n========== SUMMARY ==========")
        print(summary)
        print("=============================")


if __name__ == "__main__":
    main()