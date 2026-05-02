from bs4 import BeautifulSoup
import requests
from PIL import Image
from io import BytesIO
import re
from tqdm import tqdm



def download_manga(url, chapter) :
    print(f"🔍 Fetching Chapter {chapter}")
    response = requests.get(url)
    soup = BeautifulSoup(response.content, "html.parser")

    # Extract chapter number
    chapter_match = re.search(r"chapter-(\d+)", url)
    chapter_number = chapter_match.group(1)

    # Collect image links
    image_links = []
    for img in soup.find_all("img"):
        src = img.get("src")
        if src and src.endswith((".jpg", ".jpeg", ".png", ".webp")):
            image_links.append(src)

    # Remove duplicates while preserving order
    image_links = list(dict.fromkeys(image_links))

    print(f"📄 Found {len(image_links)} pages")

    images = []

    # Download images with progress bar
    for link in tqdm(image_links, desc="⬇️ Downloading pages", unit="page"):
        img_data = requests.get(link).content
        img = Image.open(BytesIO(img_data)).convert("RGB")
        images.append(img)

    # Save as PDF
    pdf_name = f"chapter-{chapter_number}.pdf"
    print("📕 Creating PDF...")

    images[0].save(
        pdf_name,
        save_all=True,
        append_images=images[1:]
    )

    print(f"PDF created: {pdf_name}")

url = "https://w061.1piecemanga.com/manga/one-piece-chapter-1126/"

for i in range(1130, 1169) :
    url = f"https://w061.1piecemanga.com/manga/one-piece-chapter-{i}/"
    download_manga(url, i)

