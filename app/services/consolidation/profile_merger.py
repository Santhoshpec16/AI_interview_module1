# from app.services.consolidation.profile_cleaner import clean_projects, remove_stopwords

def merge_profile(resume_data, transcript_data):


    profile = {
        "candidate_name": resume_data.get("name"),
        "skills": resume_data.get("skills"),
        # "education": resume_data.get("education"),
        "projects": resume_data.get("projects"),
        "Additional_Information": resume_data.get("raw_sections"),
        # "resume_summary": resume_data.get("summary"),
        "speech_transcript": transcript_data.text 
    }

    return profile

# def merge_profile(resume_data, transcript_data):

#     cleaned_projects = clean_projects(resume_data.get("projects"))

#     cleaned_skills = remove_stopwords(resume_data.get("skills", ""))

#     profile = {

#         "candidate_name": resume_data.get("name"),

#         "skills": cleaned_skills,

#         "education": resume_data.get("education"),

#         "projects": cleaned_projects,

#         "Additional_Information": resume_data.get("raw_sections"),

#         "speech_transcript": transcript_data.text
#     }

#     return profile