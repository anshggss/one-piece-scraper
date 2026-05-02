# 🏴‍☠️ One Piece Manga Downloader

A Python script that scrapes One Piece manga chapters from the web and saves each chapter as a PDF file.

## Features

- 🔍 Scrapes manga page images from chapter URLs
- 📄 Automatically detects and collects all page images
- 🧹 Removes duplicate images while preserving page order
- 📊 Displays a progress bar during downloads (via `tqdm`)
- 📕 Saves each chapter as a single PDF file

## Requirements

- Python 3.7+

### Dependencies

| Package | Purpose |
|---|---|
| `beautifulsoup4` | HTML parsing to extract image URLs |
| `requests` | HTTP requests to fetch pages and images |
| `Pillow` | Image processing and PDF creation |
| `tqdm` | Download progress bars |

## Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/<your-username>/OnePieceDownloader.git
   cd OnePieceDownloader
   ```

2. **Install dependencies**

   ```bash
   pip install beautifulsoup4 requests Pillow tqdm
   ```

## Usage

1. Open `main.py` and edit the chapter range to download the chapters you want:

   ```python
   for i in range(1130, 1169):
       url = f"https://w061.1piecemanga.com/manga/one-piece-chapter-{i}/"
       download_manga(url, i)
   ```

2. Run the script:

   ```bash
   python main.py
   ```

3. PDFs will be saved in the current directory as `chapter-<number>.pdf`.

### Example Output

```
🔍 Fetching Chapter 1130
📄 Found 18 pages
⬇️ Downloading pages: 100%|██████████| 18/18 [00:12<00:00,  1.44page/s]
📕 Creating PDF...
PDF created: chapter-1130.pdf
```

## Project Structure

```
OnePieceDownloader/
├── main.py          # Main downloader script
├── download.ipynb   # Jupyter notebook version
└── README.md
```

## Disclaimer

This tool is intended for **personal and educational use only**. Please support the official release of One Piece by purchasing from authorized sources.

## License

This project is open source and available under the [MIT License](LICENSE).
