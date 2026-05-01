from supabase import create_client
from dotenv import load_dotenv
import os
from datetime import datetime
import uuid

load_dotenv()

url = os.getenv("STORAGE_HOST")
key = os.getenv("STORAGE_KEY")
supabase = create_client(url, key)

MIME_MAP = {
    "image/jpeg": "jpg",
    "image/png": "png"
}

def upload_file(binary, content_type, username=None, path=None):
    ext = MIME_MAP.get(content_type, "bin")
    timestamp = str(int(datetime.now().timestamp()))
    if path is not None:
        filename = f"{path}/{timestamp}/{str(uuid.uuid4())}.{ext}"
    else:
        filename = f"{username}/{timestamp}/{str(uuid.uuid4())}.{ext}"

    # upload
    supabase.storage.from_("files").upload(
        path=filename,
        file=binary,
        file_options={"content-type": content_type}
    )

    # trả URL
    url = supabase.storage.from_("files").get_public_url(filename)

    return {
        "url": url
    }