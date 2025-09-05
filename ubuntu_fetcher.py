import requests
import os
import hashlib
from urllib.parse import urlparse

def download_image(url, seen_hashes):
    try:
        # Fetch image with timeout
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        # Check headers before saving
        content_type = response.headers.get("Content-Type", "")
        if "image" not in content_type:
            print(f"✗ Skipping {url} (not an image, content-type: {content_type})")
            return

        # Hash the image to avoid duplicates
        file_hash = hashlib.md5(response.content).hexdigest()
        if file_hash in seen_hashes:
            print(f"✗ Duplicate skipped: {url}")
            return
        seen_hashes.add(file_hash)

        # Extract filename
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:
            filename = f"image_{len(seen_hashes)}.jpg"

        # Save image
        filepath = os.path.join("Fetched_Images", filename)
        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ An error occurred for {url}: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    example_urls = [
        "https://picsum.photos/300/200",
        "https://upload.wikimedia.org/wikipedia/commons/3/3f/Fronalpstock_big.jpg",
        "https://www.python.org/static/community_logos/python-logo.png"
    ]

    print("Example URLs you can test with:")
    for i, url in enumerate(example_urls, 1):
        print(f"{i}. {url}")
    print()

    # Get input
    user_input = input("Please enter one or more image URLs (separated by space, press Enter to use examples): ").strip()

    if user_input:
        urls = user_input.split()
    else:
        print("\nNo input given. Using example URLs...")
        urls = example_urls

    # Create directory
    os.makedirs("Fetched_Images", exist_ok=True)

    # Download images
    seen_hashes = set()
    for url in urls:
        download_image(url, seen_hashes)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
