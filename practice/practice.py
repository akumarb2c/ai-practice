acronyms = {
    "API": "Application Programming Interface",
    "HTTP": "Hypertext Transfer Protocol",
    "JSON": "JavaScript Object Notation",
    "SQL": "Structured Query Language",
    "HTML": "Hypertext Markup Language"}
acronyms["CSS"] = "Cascading Style Sheets"
del acronyms["SQL"]

form = acronyms.get("ABC")

print(form)
