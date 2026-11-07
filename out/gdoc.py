"""Put a book's .docx in Google Drive as a Google Doc, or refresh the one made before.

    python -m out.gdoc runs/<slug>/output/<slug>.docx --title "Book Title"

Auth is the user's own gcloud login with Drive access, run once by the user:
    gcloud auth login --enable-gdrive-access
The doc's id and link are kept beside the .docx in <slug>.gdoc.json, so a re-run replaces that
doc's content instead of making a duplicate. The doc stays private to the account: nothing is shared.
A new doc is filed in the "English books" folder of My Drive (made if missing); only newly
translated books go there, and a refresh never moves a doc.

Google Docs ignores custom paragraph styles, so the uploaded copy has the scripture styles'
formatting (font, size, alignment, spacing) written onto each of their paragraphs and runs.
"""
import argparse
import io
import json
import pathlib
import re
import subprocess
import urllib.error
import urllib.parse
import urllib.request
import uuid
import zipfile

DOCX = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
UPLOAD = "https://www.googleapis.com/upload/drive/v3/files"
LOGIN = "gcloud auth login --enable-gdrive-access"
_FIELDS = "fields=id,webViewLink"
FOLDER = "English books"
_INLINE_STYLES = ("QuranArabic", "QuranEnglish", "HadithArabic", "HadithEnglish")
_EMPTY = re.compile(r"<w:[^>]*/>")   # the styles' children are all self-closing elements


def _style_props(styles_xml, sid):
    """The self-closing pPr and rPr children of style `sid` (pStyle itself excluded)."""
    m = re.search(r'<w:style [^>]*w:styleId="%s".*?</w:style>' % sid, styles_xml, re.S)
    if not m:
        return [], []
    ppr = re.search(r"<w:pPr>(.*?)</w:pPr>", m.group(0), re.S)
    rpr = re.search(r"<w:rPr>(.*?)</w:rPr>", m.group(0), re.S)
    return (_EMPTY.findall(ppr.group(1)) if ppr else []), (_EMPTY.findall(rpr.group(1)) if rpr else [])


def _merge(existing, extra):
    """Append the `extra` elements whose tag `existing` does not already carry."""
    have = set(re.findall(r"<(w:\w+)", existing))
    return existing + "".join(e for e in extra if re.match(r"<(w:\w+)", e).group(1) not in have)


def _inline_styles(docx_bytes):
    """A copy of the docx with the scripture styles applied as direct formatting."""
    src = zipfile.ZipFile(io.BytesIO(docx_bytes))
    styles = src.read("word/styles.xml").decode("utf-8")
    props = {sid: _style_props(styles, sid) for sid in _INLINE_STYLES}

    def para(m):
        p = m.group(0)
        sid = next((s for s in _INLINE_STYLES if 'w:pStyle w:val="%s"' % s in p), None)
        if not sid:
            return p
        ppr, rpr = props[sid]
        p = re.sub(r"<w:pPr>(.*?)</w:pPr>", lambda x: "<w:pPr>%s</w:pPr>" % _merge(x.group(1), ppr), p, 1, re.S)
        return re.sub(r"<w:r>(?:<w:rPr>(.*?)</w:rPr>)?",
                      lambda x: "<w:r><w:rPr>%s</w:rPr>" % _merge(x.group(1) or "", rpr), p, flags=re.S)

    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as dst:
        for item in src.infolist():
            data = src.read(item.filename)
            if item.filename in ("word/document.xml", "word/footnotes.xml"):
                data = re.sub(r"<w:p[ >].*?</w:p>", para, data.decode("utf-8"), flags=re.S).encode("utf-8")
            dst.writestr(item, data)
    return out.getvalue()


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


def _folder_id(token):
    """Id of the FOLDER in My Drive, made on first use. New books go there; older ones are not moved."""
    files = "https://www.googleapis.com/drive/v3/files"
    q = ("name='%s' and mimeType='application/vnd.google-apps.folder' and trashed=false "
         "and 'root' in parents" % FOLDER)
    req = urllib.request.Request(files + "?" + urllib.parse.urlencode({"q": q, "fields": "files(id)"}),
                                 headers={"Authorization": "Bearer " + token})
    with urllib.request.urlopen(req) as r:
        found = json.load(r)["files"]
    if found:
        return found[0]["id"]
    meta = {"name": FOLDER, "mimeType": "application/vnd.google-apps.folder"}
    return _send("POST", files + "?fields=id", json.dumps(meta).encode(), "application/json", token)["id"]


def upload(docx, title, token):
    """Create the Google Doc in FOLDER, or replace the content of the one recorded in <slug>.gdoc.json."""
    docx = pathlib.Path(docx)
    record = docx.with_suffix(".gdoc.json")
    data = _inline_styles(docx.read_bytes())
    if record.exists():
        doc_id = json.loads(record.read_text(encoding="utf-8"))["id"]
        try:
            return _send("PATCH", "%s/%s?uploadType=media&%s" % (UPLOAD, doc_id, _FIELDS),
                         data, DOCX, token)
        except urllib.error.HTTPError as e:
            if e.code != 404:  # 404: the user deleted that doc, so make a new one
                raise
    boundary = uuid.uuid4().hex
    meta = json.dumps({"name": title, "mimeType": "application/vnd.google-apps.document",
                       "parents": [_folder_id(token)]})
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
