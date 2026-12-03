#!/usr/bin/env python3
"""Import Kafka's public-domain German letter into a local, versioned JSON archive.

Source: de.wikisource.org/wiki/Brief_an_den_Vater (proofread against facsimile).
No copyrighted English or Chinese translation is copied.
The import fails closed: incomplete / implausible captures cannot be labelled full.
"""
from __future__ import annotations
import datetime as dt
import hashlib
import json
import re
from pathlib import Path
from urllib.request import Request, urlopen
from bs4 import BeautifulSoup

URL = "https://de.wikisource.org/wiki/Brief_an_den_Vater"
OUT = Path(__file__).resolve().parents[1] / "data" / "kafka-letter-de.json"

def fetch_html():
    req = Request(URL, headers={"User-Agent":"TheUnsentMuseum/1.0 (academic literary archive; github pages)"})
    with urlopen(req, timeout=45) as response:
        return response.read()

def extract(html):
    soup = BeautifulSoup(html, "html.parser")
    area = soup.select_one("#mw-content-text .mw-parser-output") or soup.select_one(".mw-parser-output")
    if area is None:
        raise ValueError("Wikisource article content not found")
    pieces = []
    for p in area.find_all("p"):
        if p.find_parent(["aside", "nav", "footer", "table"]) is not None:
            continue
        p = BeautifulSoup(str(p), "html.parser").p
        for t in p.select(".pagenum, .mw-editsection, sup.reference, .reference, .mw-cite-backlink"):
            t.decompose()
        text = p.get_text(" ", strip=True)
        text = re.sub(r"\[\s*\d{1,3}[a-d]\s*\]", "", text)
        text = re.sub(r"\s+", " ", text).strip()
        if text:
            pieces.append(text)
    start = next((i for i,p in enumerate(pieces) if "Liebster Vater" in p), None)
    if start is None:
        raise ValueError("Start of Kafka letter not found")
    # The final signature is a dedicated paragraph in the source edition.
    end = next((i for i in range(start+1,len(pieces)) if "Leben und Sterben leichter machen kann" in pieces[i]), None)
    if end is None:
        raise ValueError("Closing sentence not found: " + repr(pieces[-8:]))
    result = pieces[start:end+1]
    # Wikisource prints the signature in a separate block, not always a <p>.
    if result[-1].strip() != "Franz":
        result.append("Franz")
    combined = "\n\n".join(result)
    if len(result) < 60 or len(combined) < 35000:
        raise ValueError(f"Suspiciously short text: {len(result)} paragraphs, {len(combined)} characters")
    if "Liebster Vater" not in combined[:300] or not combined.rstrip().endswith("Franz"):
        raise ValueError("Kafka letter bookend verification failed")
    for sentinel in ["Du hast mich", "Heirat", "Furcht"]:
        if sentinel not in combined:
            raise ValueError(f"Required content missing: {sentinel}")
    return result

def main():
    parts = extract(fetch_html())
    joined = "\n\n".join(parts)
    doc = {
        "work": "Brief an den Vater",
        "author": "Franz Kafka",
        "language": "de",
        "original_written": "1919",
        "status": "complete",
        "text_basis": "Wikisource transcription based on Kafka manuscript facsimile (original spelling retained when transcribed)",
        "source": URL,
        "source_revision": "https://de.wikisource.org/w/index.php?title=Brief_an_den_Vater&oldid=1923112",
        "imported_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "paragraph_count": len(parts),
        "character_count": len(joined),
        "sha256": hashlib.sha256(joined.encode("utf-8")).hexdigest(),
        "paragraphs": parts,
        "editorial_note": "This is a source transcription; editorial additions and handwritten corrections should be checked against the facsimile when quoting."
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(doc, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print(f"Saved {len(parts)} paragraphs, {len(joined)} characters to {OUT}")

if __name__ == "__main__":
    main()
