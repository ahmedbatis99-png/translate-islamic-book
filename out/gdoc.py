"""Put a book's .docx in Google Drive as a Google Doc, or refresh the one made before.

    python -m out.gdoc runs/<slug>/output/<slug>.docx --title "Book Title"

Auth is the user's own gcloud login with Drive access, run once by the user:
    gcloud auth login --enable-gdrive-access
The doc's id and link are kept beside the .docx in <slug>.gdoc.json, so a re-run replaces that
doc's content instead of making a duplicate. The doc stays private to the account: nothing is shared.
"""
import argparse
import json
import pathlib
import subprocess
import urllib.error
import urllib.request
import uuid

DOCX = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
UPLOAD = "https://www.googleapis.com/upload/drive/v3/files"
LOGIN = "gcloud auth login --enable-gdrive-access"
_FIELDS = "fields=id,webViewLink"


def _token():
    try:
        out = subprocess.run(["gcloud", "auth", "print-access-token"],
                             capture_output=True, text=True)
    except FileNotFoundError:
        raise SystemExit("gcloud is not installed; install it, then run: " + LOGIN)
    if out.returncode:
        raise SystemExit("no gcloud login; run: " + LOGIN)
    return out.stdout.strip()


def _send(method, url, body, content_type, token):
    req = urllib.request.Request(url, data=body, method=method, headers={
        "Authorization": "Bearer " + token, "Content-Type": content_type})
    with urllib.request.urlopen(req) as r:
        return json.load(r)


def upload(docx, title, token):
    """Create the Google Doc, or replace the content of the one recorded in <slug>.gdoc.json."""
    docx = pathlib.Path(docx)
    record = docx.with_suffix(".gdoc.json")
    data = docx.read_bytes()
    if record.exists():
        doc_id = json.loads(record.read_text(encoding="utf-8"))["id"]
        try:
            return _send("PATCH", "%s/%s?uploadType=media&%s" % (UPLOAD, doc_id, _FIELDS),
                         data, DOCX, token)
        except urllib.error.HTTPError as e:
            if e.code != 404:  # 404: the user deleted that doc, so make a new one
                raise
    boundary = uuid.uuid4().hex
    meta = json.dumps({"name": title, "mimeType": "application/vnd.google-apps.document"})
    body = ("--%s\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n%s\r\n"
            "--%s\r\nContent-Type: %s\r\n\r\n" % (boundary, meta, boundary, DOCX)).encode()
    body += data + ("\r\n--%s--\r\n" % boundary).encode()
    doc = _send("POST", "%s?uploadType=multipart&%s" % (UPLOAD, _FIELDS), body,
                "multipart/related; boundary=" + boundary, token)
    record.write_text(json.dumps({"id": doc["id"], "url": doc["webViewLink"]}), encoding="utf-8")
    return doc


def publish(docx, title):
    """upload() with the gcloud token, turning Drive errors into a plain message."""
    try:
        return upload(docx, title, _token())
    except urllib.error.HTTPError as e:
        hint = "; the login lacks Drive access, run: " + LOGIN if e.code in (401, 403) else ""
        raise SystemExit("Google Drive refused the upload (%s)%s\n%s"
                         % (e.code, hint, e.read().decode("utf-8", "replace")[:500]))


def main():
    ap = argparse.ArgumentParser(description="see module docstring")
    ap.add_argument("docx")
    ap.add_argument("--title", required=True)
    args = ap.parse_args()
    print("google doc %s" % publish(args.docx, args.title)["webViewLink"])


if __name__ == "__main__":
    main()
