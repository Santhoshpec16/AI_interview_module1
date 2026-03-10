
# import re

# def is_header_candidate(line):
#     line_clean = line.strip()

#     if not line_clean:
#         return False

#     lower_line = line_clean.lower()

#     # Rule 1: Too long? Not header
#     if len(line_clean) > 60:
#         return False

#     # Rule 2: Avoid bullet or sentence lines
#     if re.search(r"[●]", line_clean):
#         return False

#     if "." in line_clean:
#         return False

#     # Rule 3: Avoid lines containing ":" unless it's a pure header
#     if ":" in line_clean and not lower_line.startswith(("education", "experience", "skills", "projects")):
#         return False

#     # Rule 4: Avoid lines starting with numbers (project numbering)
#     if re.match(r"^\d+\.", line_clean):
#         return False

#     # Rule 5: Avoid lines starting with "Role"
#     if lower_line.startswith("role"):
#         return False

#     # Rule 6: Header should not look like tech list
#     if "," in line_clean and len(line_clean.split(",")) > 2:
#         return False

#     # Rule 7: Must contain alphabetic characters
#     if not re.search(r"[a-zA-Z]", line_clean):
#         return False

#     return True


# def segment_sections(text):
#     lines = text.split("\n")
#     sections = []
#     current_section = None

#     for i, line in enumerate(lines):
#         prev_line = lines[i-1].strip() if i > 0 else ""

#         header_candidate = is_header_candidate(line)

#         if header_candidate:

#             strong_signal = (
#                 prev_line.strip() == "" or
#                 line.strip().isupper() or
#                 any(keyword in line.lower() for keyword in ["skill", "experience", "project", "education"])
#             )

#             if strong_signal:
#                 current_section = {
#                     "header": line.strip(),
#                     "content": ""
#                 }
#                 sections.append(current_section)
#                 continue

#         if current_section:
#             current_section["content"] += line + "\n"

#     return sections


# import re


# MAJOR_KEYWORDS = [
#     "skill", "experience", "project",
#     "education", "summary", "objective",
#     "certification", "achievement"
# ]


# def score_header(line, prev_line):
#     line_clean = line.strip()
#     lower_line = line_clean.lower()
#     score = 0

#     if not line_clean:
#         return 0

#     # ------------------
#     # POSITIVE SIGNALS
#     # ------------------

#     # Reasonable length
#     if 3 <= len(line_clean) <= 60:
#         score += 1

#     # No bullet
#     if "●" not in line_clean:
#         score += 1

#     # Not sentence-like
#     if "." not in line_clean:
#         score += 1

#     # Has alphabets
#     if re.search(r"[a-zA-Z]", line_clean):
#         score += 1

#     # Uppercase = strong header signal
#     if line_clean.isupper():
#         score += 2

#     # Contains major section keyword
#     if any(keyword in lower_line for keyword in MAJOR_KEYWORDS):
#         score += 3

#     # Blank line before → structural separation
#     if prev_line.strip() == "":
#         score += 1

#     # ------------------
#     # NEGATIVE SIGNALS
#     # ------------------

#     # Numbered projects
#     if re.match(r"^\d+\.", line_clean):
#         score -= 2

#     # Role lines
#     if lower_line.startswith("role"):
#         score -= 2

#     # Tech list style
#     if "," in line_clean and len(line_clean.split(",")) > 3:
#         score -= 2

#     # Contains date
#     if re.search(r"\b(19|20)\d{2}\b", line_clean):
#         score -= 1

#     # Contains email or phone
#     if "@" in line_clean or re.search(r"\b\d{10}\b", line_clean):
#         score -= 3

#     # Contains CGPA or %
#     if "%" in line_clean or "cgpa" in lower_line:
#         score -= 2

#     return score


# def segment_sections(text):
#     lines = text.split("\n")
#     sections = []
#     current_section = None

#     for i, line in enumerate(lines):
#         prev_line = lines[i - 1] if i > 0 else ""
#         header_score = score_header(line, prev_line)

#         strong_structure = (
#             prev_line.strip() == "" or
#             line.strip().isupper() or
#             any(keyword in line.lower() for keyword in MAJOR_KEYWORDS)
#         )

#         if header_score >= 5 and strong_structure:
#             current_section = {
#                 "header": line.strip(),
#                 "content": "",
#                 "score": header_score
#             }
#             sections.append(current_section)
#             continue

#         if current_section:
#             current_section["content"] += line + "\n"

#     return sections


import re


MAJOR_KEYWORDS = [
    "skill", "experience", "project",
    "education", "summary", "objective",
    "certification", "achievement","details","publication"
]


def score_header(line, prev_line):
    line_clean = line.strip()
    lower_line = line_clean.lower()
    score = 0

    if not line_clean:
        return 0

    # ------------------
    # HARD REJECTION RULES (NEW)
    # ------------------

    # Too many words → likely sentence
    if len(line_clean.split()) > 8:
        return 0

    # Starts with lowercase → likely continuation
    if line_clean and line_clean[0].islower():
        return 0

    # Contains sentence connectors
    if re.search(r"\b(with|and|that|where|who|which|including|using|based|developed|built)\b", lower_line):
        return 0

    # Ends with period
    if line_clean.endswith("."):
        return 0

    # ------------------
    # POSITIVE SIGNALS
    # ------------------

    if 3 <= len(line_clean) <= 60:
        score += 1

    if "●" not in line_clean:
        score += 1

    if re.search(r"[a-zA-Z]", line_clean):
        score += 1

    if line_clean.isupper():
        score += 2

    if any(keyword in lower_line for keyword in MAJOR_KEYWORDS):
        score += 3

    if prev_line.strip() == "":
        score += 1

    # ------------------
    # NEGATIVE SIGNALS
    # ------------------

    if re.match(r"^\d+\.", line_clean):
        score -= 2

    if lower_line.startswith("role"):
        score -= 2

    if "," in line_clean and len(line_clean.split(",")) > 3:
        score -= 2

    if re.search(r"\b(19|20)\d{2}\b", line_clean):
        score -= 1

    if "@" in line_clean or re.search(r"\b\d{10}\b", line_clean):
        score -= 3

    if "%" in line_clean or "cgpa" in lower_line:
        score -= 2

    return score


def segment_sections(text):
    lines = text.split("\n")
    sections = []
    current_section = None

    for i, line in enumerate(lines):
        prev_line = lines[i - 1] if i > 0 else ""
        header_score = score_header(line, prev_line)

        strong_structure = (
            prev_line.strip() == "" or
            line.strip().isupper() or
            any(keyword in line.lower() for keyword in MAJOR_KEYWORDS)
        )

        if header_score >= 5 and strong_structure:
            current_section = {
                "header": line.strip(),
                "content": "",
                "score": header_score
            }
            sections.append(current_section)
            continue

        if current_section:
            current_section["content"] += line + "\n"

    return sections
