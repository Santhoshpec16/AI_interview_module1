# STOPWORDS = {
#     "a","an","the","and","or","to","of","for","in","on","at",
#     "that","this","is","are","was","were","with","by","from"
# }


# def remove_stopwords(text: str):

#     words = text.split()

#     cleaned_words = [
#         word for word in words
#         if word.lower() not in STOPWORDS
#     ]

#     return " ".join(cleaned_words)



# def extract_project_title(line: str):

#     line = line.replace("●", "").strip()

#     words = line.split()

#     # take first 6 words as project title
#     title = " ".join(words[:6])

#     return title



# def clean_projects(project_text: str):

#     if not project_text:
#         return []

#     lines = project_text.split("\n")

#     lines = [l.strip() for l in lines if l.strip()]

#     projects = []

#     for line in lines:

#         title = extract_project_title(line)

#         title = remove_stopwords(title)

#         projects.append({"title": title})

#     return projects