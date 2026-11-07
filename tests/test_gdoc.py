import io
import json
import urllib.error
import zipfile

from out import gdoc

_STYLES = ('<w:styles><w:style w:styleId="QuranArabic" w:type="paragraph"><w:pPr><w:bidi /><w:jc w:val="center" />'
           '</w:pPr><w:rPr><w:rtl /><w:rFonts w:ascii="Amiri Quran" w:cs="Amiri Quran" /><w:sz w:val="30" />'
           '</w:rPr></w:style></w:styles>')
_DOC = ('<w:body><w:p><w:pPr><w:pStyle w:val="BodyText" /></w:pPr><w:r><w:t>Prose</w:t></w:r></w:p>'
        '<w:p><w:pPr><w:pStyle w:val="QuranArabic" /><w:bidi /></w:pPr>'
        '<w:r><w:rPr><w:rtl /><w:lang w:val="ar" /></w:rPr><w:t>نص</w:t></w:r><w:r><w:t>[1:1]</w:t></w:r></w:p></w:body>')


def _docx(path):
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("word/styles.xml", _STYLES)
        z.writestr("word/document.xml", _DOC)


class _Drive:
    """Stands in for urlopen: records each request, answers like Drive v3. A GET is the folder
    lookup and finds `folders`; every other successful call creates "doc<n>"."""

    def __init__(self, fail_patch=None, folders=({"id": "fold1"},)):
        self.calls, self.fail_patch, self.folders, self.n = [], fail_patch, list(folders), 0

    def __call__(self, req):
        self.calls.append(req)
        if req.get_method() == "GET":
            return io.BytesIO(json.dumps({"files": self.folders}).encode())
        if req.get_method() == "PATCH" and self.fail_patch:
            raise urllib.error.HTTPError(req.full_url, self.fail_patch, "x", {}, io.BytesIO(b"{}"))
        self.n += 1
        return io.BytesIO(json.dumps({"id": "doc%d" % self.n,
                                      "webViewLink": "https://docs/doc%d" % self.n}).encode())


def test_create_in_folder_then_refresh_same_doc(tmp_path, monkeypatch):
    docx = tmp_path / "book.docx"
    _docx(docx)
    drive = _Drive()
    monkeypatch.setattr(gdoc.urllib.request, "urlopen", drive)

    doc = gdoc.upload(docx, "The Book", "tok")
    lookup, create = drive.calls
    assert lookup.get_method() == "GET" and "English+books" in lookup.full_url
    assert create.get_method() == "POST" and "uploadType=multipart" in create.full_url
    assert create.get_header("Authorization") == "Bearer tok"
    assert b'"mimeType": "application/vnd.google-apps.document"' in create.data
    assert b'"parents": ["fold1"]' in create.data
    assert b'"name": "The Book"' in create.data and b"PK\x03\x04" in create.data
    assert json.loads((tmp_path / "book.gdoc.json").read_text()) == {
        "id": "doc1", "url": "https://docs/doc1"}
    assert doc["webViewLink"] == "https://docs/doc1"

    gdoc.upload(docx, "The Book", "tok")  # second run: same doc, new content, not moved
    refresh = drive.calls[2]
    assert len(drive.calls) == 3 and refresh.get_method() == "PATCH"
    assert "/files/doc1?uploadType=media" in refresh.full_url
    assert refresh.data == gdoc._inline_styles(docx.read_bytes())


def test_missing_folder_is_made_first(tmp_path, monkeypatch):
    docx = tmp_path / "book.docx"
    _docx(docx)
    drive = _Drive(folders=())
    monkeypatch.setattr(gdoc.urllib.request, "urlopen", drive)

    gdoc.upload(docx, "T", "tok")
    make_folder, create = drive.calls[1:]
    assert b'"name": "English books"' in make_folder.data and b"folder" in make_folder.data
    assert b'"parents": ["doc1"]' in create.data      # the folder the fake just made


def test_deleted_doc_is_recreated(tmp_path, monkeypatch):
    docx = tmp_path / "book.docx"
    _docx(docx)
    (tmp_path / "book.gdoc.json").write_text('{"id": "gone", "url": "u"}')
    drive = _Drive(fail_patch=404)
    monkeypatch.setattr(gdoc.urllib.request, "urlopen", drive)

    gdoc.upload(docx, "T", "tok")
    assert [c.get_method() for c in drive.calls] == ["PATCH", "GET", "POST"]
    assert json.loads((tmp_path / "book.gdoc.json").read_text())["id"] == "doc1"


def test_scripture_styles_become_direct_formatting(tmp_path):
    # Google Docs drops custom paragraph styles; their formatting must sit on the paragraph.
    docx = tmp_path / "book.docx"
    _docx(docx)
    out = zipfile.ZipFile(io.BytesIO(gdoc._inline_styles(docx.read_bytes())))
    body = out.read("word/document.xml").decode("utf-8")
    prose, verse = body.split("</w:p>")[:2]
    assert "Amiri" not in prose and "jc" not in prose            # other paragraphs untouched
    assert '<w:jc w:val="center" />' in verse and verse.count("<w:bidi />") == 1
    assert verse.count('w:ascii="Amiri Quran"') == 2               # both runs, incl. the bare one
    assert verse.count("<w:rtl />") == 2 and '<w:sz w:val="30" />' in verse
