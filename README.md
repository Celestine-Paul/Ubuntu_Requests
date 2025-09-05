# 🌍 Ubuntu Image Fetcher

> *"I am because we are"* — The Wisdom of Ubuntu
> 
This project is inspired by Ubuntu’s principles of **community**, **respect**, and **sharing**.  
It’s a simple Python tool that mindfully fetches images from the internet, saves them locally, and handles errors gracefully.

## ✨ Features
- Prompts the user for one or more image URLs.  
- Creates a **Fetched_Images/** directory automatically if it doesn’t exist.  
- Downloads images using the `requests` library.  
- Extracts filenames from URLs (or generates one if missing).  
- Handles errors respectfully (connection issues, forbidden access, etc.).  
- Prevents downloading duplicate images.  
- Demonstrates Ubuntu values in coding practice.  

## 📂 Project Structure
Ubuntu_Requests/
│-- ubuntu_fetcher.py # Main Python script
│-- Fetched_Images/ # Folder where downloaded images are saved
│-- README.md # Documentation

## ▶️ How to Run
1. Install dependencies:
   ```bash
   pip install requests
2. Run the script:

python ubuntu_fetcher.py

3. Enter one or more image URLs separated by spaces, or press Enter to use the built-in examples.

💻**Example Output**

Welcome to the Ubuntu Image Fetcher
A tool for mindfully collecting images from the web

Example URLs you can test with:
1. https://picsum.photos/300/200
2. https://upload.wikimedia.org/wikipedia/commons/3/3f/Fronalpstock_big.jpg
3. https://www.python.org/static/community_logos/python-logo.png

4. Please enter one or more image URLs (separated by space, press Enter to use examples):

No input given. Using example URLs...
✓ Successfully fetched: 200
✓ Image saved to Fetched_Images\200
✗ Connection error for https://upload.wikimedia.org/...: 403 Client Error: Forbidden
✓ Successfully fetched: python-logo.png
✓ Image saved to Fetched_Images\python-logo.png

Connection strengthened. Community enriched.
🔒**Precautions**

1. Only download from trusted sources.

2. Some servers may block requests without headers (e.g., User-Agent).

3. Duplicate files are skipped to avoid overwriting.

🎯 **Learning Outcomes**

By completing this project, you will:

1. Use the requests library to fetch resources from the web.

2. Practice file management with Python (os.makedirs, binary write mode).

3. Implement error handling to build robust, user-friendly programs.

4. Apply the spirit of Ubuntu — community, respect, sharing, and practicality — in coding.

📝 **Challenge Questions & Solutions**

1. Handle Multiple URLs

The script accepts multiple URLs at once, separated by spaces.

This saves time and reflects Ubuntu’s principle of community — handling many inputs together.

2. Precautions for Unknown Sources

Check the Content-Type header to ensure the file is an image.

Download only from trusted domains.

Consider setting a maximum file size using the Content-Length header to avoid malicious large files.

3. Duplicate Prevention

Before downloading, the script checks if the filename already exists in Fetched_Images/.

If it exists, the file is skipped to prevent overwriting.

4. Important HTTP Headers to Check

Content-Type: ensures the file is an image (e.g., image/jpeg, image/png).

Content-Length: ensures the file is not excessively large.

User-Agent: some servers require this to allow downloads.

**📌 Repository**

Save your work in a repo called Ubuntu_Requests and share the link.
