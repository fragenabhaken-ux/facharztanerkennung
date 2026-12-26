from pathlib import Path
import pymupdf as pdf
root = Path(__file__).resolve().parent
target = root/'working'/'DOC-001_rotated.pdf'
target.parent.mkdir(exist_ok=True)
with pdf.open(root.parent/'original_certificates'/'00004614.pdf') as source:
    assert len(source)==52 and all(page.rotation==0 for page in source)
    for page in source:
        if page.number:
            page.set_rotation(270)
    source.save(target)
    with pdf.open(target) as copy:
        assert len(copy)==len(source)
        for a,b in zip(source,copy):
            assert a.rotation==b.rotation
            assert a.get_images()==b.get_images()
            for img in a.get_images():
                assert source.xref_stream_raw(img[0])==copy.xref_stream_raw(img[0])
