"""Search Kaggle and download datasets into the Spark cluster's data folder.

    python tools/kaggle_data.py search tokyo train
    python tools/kaggle_data.py download <owner>/<dataset>

Your token: paste it into secrets/kaggle_token.txt (new style, starts with KGAT_), or save an old-style kaggle.json into secrets/.
secrets/ is never committed or packaged, and the token is sent to kaggle.com only. Nothing here prints it.
"""
import base64
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

# the project folder, also when this file is the copy kept in profiles/<name>/tools/
ROOT = next(p for p in Path(__file__).resolve().parents if (p / "spark_cluster" / "docker-compose.yml").is_file())
SECRETS = ROOT / "secrets"
DATA = ROOT / "spark_cluster" / "data" / "external" / "kaggle"     # Spark sees it as /data/external/kaggle
API = "https://www.kaggle.com/api/v1"


def credentials():
    token, old = SECRETS / "kaggle_token.txt", SECRETS / "kaggle.json"
    if token.is_file() and token.read_text(encoding="utf-8-sig").strip():
        return "Bearer " + token.read_text(encoding="utf-8-sig").strip()
    if old.is_file():
        key = json.loads(old.read_text(encoding="utf-8-sig"))
        return "Basic " + base64.b64encode(f"{key['username']}:{key['key']}".encode()).decode()
    sys.exit(f"No Kaggle token yet. Paste it into {token} and save the file.")


class KeepTokenAtKaggle(urllib.request.HTTPRedirectHandler):
    """Downloads redirect to a file host with its own signed link: the token must not travel with it."""
    def redirect_request(self, request, fp, code, msg, headers, newurl):
        new = super().redirect_request(request, fp, code, msg, headers, newurl)
        if new and urllib.parse.urlsplit(newurl).hostname != "www.kaggle.com":
            new.remove_header("Authorization")
        return new


def get(path):
    request = urllib.request.Request(API + path, headers={"Authorization": credentials(), "User-Agent": "de-master-roadmap"})
    try:
        return urllib.request.build_opener(KeepTokenAtKaggle).open(request, timeout=120)
    except urllib.error.HTTPError as error:
        sys.exit(f"Kaggle answered {error.code} {error.reason}." + (" Check the token, and accept the dataset's terms on its web page if it asks." if error.code in (401, 403) else ""))


def search(words):
    for d in json.load(get("/datasets/list?" + urllib.parse.urlencode({"search": " ".join(words)})))[:15]:
        size = d.get("totalBytes") or 0
        print(f"{d.get('ref', '?'):60} {size / 1e6:9.1f} MB  {d.get('licenseName', '')}\n    {d.get('title', '')}")


def download(ref):
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", ref) or ".." in ref:
        sys.exit("A dataset is written as owner/name, exactly as the search shows it.")
    folder = DATA / ref.split("/")[1]
    folder.mkdir(parents=True, exist_ok=True)
    archive = folder / "download.zip"
    with get(f"/datasets/download/{ref}") as response, open(archive, "wb") as out:
        while chunk := response.read(1 << 20):
            out.write(chunk)
    with zipfile.ZipFile(archive) as z:
        z.extractall(folder)                      # zipfile drops '..' and leading slashes, so files stay inside the folder
    archive.unlink()
    (folder / ".complete").touch()                # only a finished download gets this
    return sorted(p for p in folder.rglob("*") if p.is_file() and p.name != ".complete")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    command, rest = (sys.argv[1] if len(sys.argv) > 1 else ""), sys.argv[2:]
    if command == "search" and rest:
        search(rest)
    elif command == "download" and len(rest) == 1:
        for path in download(rest[0]):
            print(f"{path.stat().st_size / 1e6:9.1f} MB  /data/external/kaggle/{path.relative_to(DATA).as_posix()}")
    else:
        sys.exit(__doc__)
