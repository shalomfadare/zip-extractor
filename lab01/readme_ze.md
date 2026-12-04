# In-Memory Cloud Archive Pipeline (Google Drive to Dropbox)

A lightweight Python automation script that downloads a zipped archive from Google Drive, extracts PDF files entirely in memory without writing temporary files to disk, and uploads them directly to Dropbox via the Dropbox SDK.

## How It Works

1. **Google Drive Confirmation Handling:** Uses `requests.Session()` and `BeautifulSoup` to parse Google Drive's large-file virus-scan confirmation form and retrieve the underlying download URL and parameters.
2. **In-Memory Archive Processing:** Streams the downloaded `.zip` bytes into an `io.BytesIO` buffer and inspects/extracts contents with `zipfile.ZipFile`—leaving zero temporary files on local disk.
3. **Selective Filtering & Upload:** Filters out directory entries and non-PDF files, then uploads each extracted `.pdf` directly to Dropbox (`WriteMode.overwrite`) using credentials loaded from environment variables.

## Tech Stack

- **Python 3**
- `requests` & `beautifulsoup4` — HTTP session handling and HTML confirmation form parsing
- `io` & `zipfile` (standard library) — in-memory binary stream and archive extraction
- `dropbox` — official Dropbox Python SDK
- `python-dotenv` — environment variable management

## Setup & Usage

1. **Clone the repository and install dependencies:**
   ```bash
   pip install requests beautifulsoup4 dropbox python-dotenv
   ```

2. **Configure environment variables:**
   Create a `.env` file in the project root with your Dropbox access token:
   ```env
   ACCESS_CODE=your_dropbox_access_token
   ```

3. **Run the script:**
   ```bash
   python main.py
   ```
   *(Update the Google Drive file ID in `url` as needed for your target archive.)*

## Planned Improvements

- Refactor download and upload steps into modular functions with a `__main__` entry point.
- Load the Google Drive file ID from environment variables or CLI arguments.
- Add handling for smaller Google Drive files that download immediately without an HTML confirmation page.