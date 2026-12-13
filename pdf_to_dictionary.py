import pymupdf
import json


# converts pdf to json file for me
records = []
with pymupdf.open("book.pdf") as book:
    for page in book:
        text = page.get_text()
        pdf_page =page.number+1

        book_dictionary = {"text":text,"source":"If Beale Street Could Talk","pdf_page":pdf_page,"page":None}
        records.append(book_dictionary)
   
    

with open("book_pages.json", "w", encoding="utf-8") as file:
    json.dump(records, file, ensure_ascii=False, indent=2)
