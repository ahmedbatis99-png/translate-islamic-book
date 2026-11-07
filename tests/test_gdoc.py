import io
import json
import urllib.error

from out import gdoc


class _Drive:
    """Stands in for urlopen: records each request, answers like Drive v3."""

    def __init__(self, fail_patch=None):
        self.calls, self.fail_patch = [], fail_patch

    def __call__(self, req):
        self.calls.append(req)
        if req.get_method() == "PATCH" and self.fail_patch:
            raise urllib.error.HTTPError(req.full_url, self.fail_patch, "x", {}, io.BytesIO(b"{}"))
        n = len(self.calls)
        return io.BytesIO(json.dumps({"id": "doc%d" % n,
                                      "webViewLink": "https://docs/doc%d" % n}).encode())


def test_create_then_refresh_same_doc(tmp_path, monkeypatch):
    docx = tmp_path / "book.docx"
    docx.write_bytes(b"PK\x03\x04 docx bytes")
    drive = _Drive()
    monkeypatch.setattr(gdoc.urllib.request, "urlopen", drive)

    doc = gdoc.upload(docx, "The Book", "tok")
    first = drive.calls[0]
    assert first.get_method() == "POST" and "uploadType=multipart" in first.full_url
    assert first.get_header("Authorization") == "Bearer tok"
    assert b'"mimeType": "application/vnd.google-apps.document"' in first.data
    assert b'"name": "The Book"' in first.data and b"PK\x03\x04 docx bytes" in first.data
    assert json.loads((tmp_path / "book.gdoc.json").read_text()) == {
        "id": "doc1", "url": "https://docs/doc1"}
    assert doc["webViewLink"] == "https://docs/doc1"

    gdoc.upload(docx, "The Book", "tok")  # second run: same doc, new content
    second = drive.calls[1]
    assert second.get_method() == "PATCH"
    assert "/files/doc1?uploadType=media" in second.full_url
    assert second.data == docx.read_bytes()


def test_deleted_doc_is_recreated(tmp_path, monkeypatch):
    docx = tmp_path / "book.docx"
    docx.write_bytes(b"PK")
    (tmp_path / "book.gdoc.json").write_text('{"id": "gone", "url": "u"}')
    drive = _Drive(fail_patch=404)
    monkeypatch.setattr(gdoc.urllib.request, "urlopen", drive)

    gdoc.upload(docx, "T", "tok")
    assert [c.get_method() for c in drive.calls] == ["PATCH", "POST"]
    assert json.loads((tmp_path / "book.gdoc.json").read_text())["id"] == "doc2"
