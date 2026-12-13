subject="Literature"
author="James Baldwin"
project_name="James_Baldwin_RAG"
# print (f"{project_name} explores the writing of {author}? ")

# question= input(f"WHat would you like to ask about {author}? ")
# question =question.strip()


# while question =="":
#     print("Please enter a question")
#     question= input(f"WHat would you like to ask about {author}? ")
#     question =question.strip()

# print(f"You asked: {question}")

# def get_question(author):
#     question= input(f"WHat would you like to ask about {author}? ")
#     question =question.strip()

#     while question =="":
#         question=input(f"WHat would you like to ask about {author}")
#         question=question.strip()
        
#     return question

# question = get_question(author)
# print(f"You asked: {question}")


# matches = []

# for passa in passages:
#     if keyword.lower() in passa.lower():
#         matches.append(passa)
       

# print(matches)

# first for my agent i need to build a retrival fucntion 
# basicallty this function retreiview keywords found in the lists even if cases dont match
# passages = ["Veginning", "visiting prison","church"]
# keyword = "PRISON"


# results = find_passages(passages,keyword)
# print(results)

# def find_passages(passage,keyword):
#     matches =[]
#     for passa in passage:
#         if keyword.lower() in passa.lower():
#             matches.append(passa)
#     return matches



# how to print value from dictionary
# print(sample_passage["text"])
# print(sample_passage["source"])
import json
# records
# sample_passage = {
#     "text":"visiting prison",
#     "source":"Practice Text",
#     "page" :1
# }
# second_passage = {"text": "church", "source":"Practice Text","page":2}

#lsit

# try:
#     with open("passages.json","r",encoding="utf-8") as file:
#         passage_records = json.load(file)
# except FileNotFoundError:
#     print("Could not find passages.json")
#     raise SystemExit
# except json.JSONDecodeError:
#     print("invalid JSON file")
#     raise SystemExit


# def get_question(author):
#     question= input(f"WHat would you like to ask about {author}? ")
#     question =question.strip()

#     while question =="":
#         question=input(f"WHat would you like to ask about {author}")
#         question=question.strip()
#     else:
#         print("Please enter a question")
        
#     return question


# keyword = get_question()

# def search_records(record, keyword):
#     matches = []
#     for rec in record:
#         if keyword.lower() in rec["text"].lower():
#             matches.append(rec)
            
#     return matches

# results = search_records(passage_records, "PRISON")
# print(results)

# first i need to load json file then enter a keyword that then searches a list containing records. this will then 
# returning everthing in the record. 


# function to search keyword
def search_keyword(passage_record):
    keyword=input("Please enter a keyword to search: ")
    keyword = keyword.strip().lower()
    matches =[]
    while keyword=="":
         keyword=input("Please enter a keyword to search: ")
         keyword = keyword.strip().lower()

    for record in passage_record:
        if keyword in  record["text"].lower():
            matches.append(record)

    return matches



# loading json file

try:
    with open("book_pages.json","r",encoding="utf-8") as file:
        passage_records = json.load(file)
        print("JSON Loaded")
except FileNotFoundError:
    print("File is not here")
    raise SystemExit
except json.JSONDecodeError:
    print("Decoding error json")
    raise SystemExit

user_search= search_keyword(passage_records)

if user_search == []:
    print("No match")
else:
    for record in user_search:
        print (f"Passage: {record["text"]}")
        print (f"Source: {record["source"]}")
        print(f"PDF page: {record['pdf_page']}")
        print (f"Page: {record["page"]}")


