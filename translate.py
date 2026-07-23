import requests
import time

print("Reading Hindi transcript...")

with open("transcript.txt", "r", encoding="utf-8") as file:
    hindi_text = file.read().strip()

print("Characters:", len(hindi_text))
print("Translating Hindi to English...")

chunk_size = 450
english_parts = []

for i in range(0, len(hindi_text), chunk_size):

    chunk = hindi_text[i:i + chunk_size]

    print(f"Translating part {i // chunk_size + 1}...")

    url = "https://api.mymemory.translated.net/get"

    params = {
        "q": chunk,
        "langpair": "hi|en"
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=60
        )

        data = response.json()

        if "responseData" in data:
            translated = data["responseData"]["translatedText"]

            english_parts.append(translated)

            print("Part translated successfully.")

        else:
            print("Translation failed.")
            print(data)
            break

    except Exception as e:
        print("Connection error:", e)
        break

    time.sleep(1)

english_text = " ".join(english_parts)

with open("english_translation.txt", "w", encoding="utf-8") as file:
    file.write(english_text)

print()
print("Translation completed.")
print("English characters:", len(english_text))
print("Saved: english_translation.txt")