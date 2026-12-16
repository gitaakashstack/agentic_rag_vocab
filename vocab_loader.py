import re
from pathlib import Path

from docx import Document as DocxFile
from langchain_core.documents import Document

# optional numbering "1." / "1)" or bullet "•", then "word - meaning"
# (the dash needs spaces around it, so "E-Mail" is not split)
LINE_PATTERN = re.compile(r"^\s*(?:\d+[.)]|•)?\s*(.+?)\s+[-–—]\s+(.+)$")

# words that are not the lemma: articles, reflexive, grammar patterns
SKIP_WORDS = {"der", "die", "das", "sich", "jdn", "jdm", "etw", "jdn/etw"}


def get_lemma(entry: str) -> str:
    """'beladen jdn/etw mit etw' -> 'beladen', 'der Apfel' -> 'apfel'"""
    for word in entry.split():
        word = word.strip(",;").lower()
        if word not in SKIP_WORDS:
            return word
    return entry.lower()


def load_vocab_file(path: str) -> list[Document]:
    docs = []
    for para in DocxFile(path).paragraphs:
        text = para.text.strip()
        if not text:
            continue

        match = LINE_PATTERN.match(text)
        if not match:
            print(f"Skipped: {text!r}")
            continue

        entry, meaning = match.group(1).strip(), match.group(2).strip()
        docs.append(Document(
            page_content=f"{entry} - {meaning}",
            metadata={
                "lemma": get_lemma(entry),
                "entry": entry,
                "meaning": meaning,
                "source": Path(path).name,
            },
        ))
    return docs


def load_vocab_folder(folder: str) -> list[Document]:
    docs = []
    for file in Path(folder).glob("*.docx"):
        docs.extend(load_vocab_file(str(file)))
    return docs


# if __name__ == "__main__":
    # for d in load_vocab_folder("docs"):
        # print(f"{d.metadata['lemma']:<14} | {d.page_content}")