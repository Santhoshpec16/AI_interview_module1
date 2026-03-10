
# from app.services.resume.file_loader import extract_text
# from app.services.resume.section_segmenter import segment_sections


# async def parse_resume(file):
#     # STEP 0 — Extract raw text
#     text = await extract_text(file)

#     # STEP 1 — Dynamic Section Segmentation
#     raw_sections = segment_sections(text)

#     # Remove internal scoring before returning API response
#     sections = []
#     for sec in raw_sections:
#         sections.append({
#             "header": sec.get("header"),
#             "content": sec.get("content", "").strip()
#         })

#     # FINAL RETURN
#     return {
#         "schema_version": "1.0",
#         "sections": sections,
#         "text_length": len(text)
#     }   


# version 2 with improved section classification and confidence scoring

from app.services.resume.file_loader import extract_text
from app.services.resume.section_segmenter import segment_sections
from app.services.resume.section_classifier import classify_sections



async def parse_resume(file):

    # STEP 1 — Extract Text
    text = await extract_text(file)

    # STEP 2 — Dynamic Segmentation
    raw_sections = segment_sections(text)

    # Clean sections before classification
    cleaned_sections = []
    for sec in raw_sections:
        cleaned_sections.append({
            "header": sec.get("header"),
            "content": sec.get("content", "").strip()
        })

    # STEP 3 — Structured Classification
    structured = classify_sections(cleaned_sections)

    # FINAL RETURN (Production Format)
    return {
        "schema_version": "1.0",
        "executive_summary": structured["executive_summary"].strip(),
        "skills": structured["skills"].strip(),
        "projects": structured["projects"].strip(),
        "experience": structured["experience"].strip(),
        "education": structured["education"].strip(),
        "certifications": structured["certifications"].strip(),
        "raw_sections": structured["other"],
        "text_length": len(text)
    }