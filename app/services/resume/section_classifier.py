# MAJOR_KEYWORDS_MAP = {
#     "skills": ["skill", "framework", "tools"],
#     "experience": ["experience", "intern", "work"],
#     "projects": ["project"],
#     "education": ["education"],
#     "summary": ["summary", "objective"],
#     "certifications": ["certification", "award", "achievement"]
# }

# def classify_sections(sections):
#     for section in sections:
#         header = section["header"].lower()
#         canonical_type = "other"
#         confidence = 0.5
#         level = "subsection"

#         for key, keywords in MAJOR_KEYWORDS_MAP.items():
#             if any(keyword in header for keyword in keywords):
#                 canonical_type = key
#                 confidence = 0.9
#                 level = "main"
#                 break

#         # If high score but no major keyword → likely subsection
#         if canonical_type == "other" and section.get("score", 0) >= 4:
#             level = "main"
#             confidence = 0.6

#         section["canonical_type"] = canonical_type
#         section["level"] = level
#         section["confidence"] = confidence

#     return sections

# Version 2 with improved keyword mapping and confidence scoring
MAJOR_KEYWORDS_MAP = {
    "skills": ["skill", "framework", "tools"],
    "experience": ["experience", "intern", "work"],
    "projects": ["project"],
    "education": ["education"],
    "summary": ["summary", "objective"],
    "certifications": ["certification", "award", "achievement"]
}


def classify_sections(sections):

    structured = {
        "executive_summary": "",
        "skills": "",
        "projects": "",
        "experience": "",
        "education": "",
        "certifications": "",
        "other": []
    }

    for section in sections:
        header = section["header"].lower()
        content = section.get("content", "").strip()

        matched = False

        for key, keywords in MAJOR_KEYWORDS_MAP.items():
            if any(keyword in header for keyword in keywords):
                if key == "summary":
                    structured["executive_summary"] += content + "\n"
                else:
                    structured[key] += content + "\n"

                matched = True
                break

        if not matched:
            structured["other"].append(section)

    return structured