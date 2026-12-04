import requests
import os
from dotenv import load_dotenv
from bs4 import BeautifulSoup
import io
import zipfile
import dropbox

load_dotenv()
session = requests.Session()
url = "https://drive.google.com/uc?export=download&id=1OgVbmw9EsIcH0-x_GN-_kdLLp-ybrooZ"
response = session.get(url)
soup = BeautifulSoup(response.text, "html.parser")
download_link = soup.form["action"]
param = {}
access_token = os.environ["ACCESS_CODE"]
dbx = dropbox.Dropbox(access_token)
for i in soup.find_all("input"):
    if i.get("name"):
        param[str(i["name"])] = i.get("value")

response = session.get(url=str(download_link), params=param)
zip_bytes = response.content
memory_file = io.BytesIO(zip_bytes)

with zipfile.ZipFile(memory_file, "r") as zf:
    all_files = zf.namelist()
    for file in all_files:
        if not file.endswith("/") and file.lower().endswith(".pdf"):
            pdf_byte = zf.read(file)
            dropbox_path = f"/{file}"
            try:
                dbx.files_upload(pdf_byte, dropbox_path, mode=dropbox.files.WriteMode.overwrite)
                print(f"Successfully uploaded {file}")
            except Exception as e:
                print(f"Failed to upload {file}: {e}")