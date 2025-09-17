# matching.py
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

def compute_match_scores(profiles):
    """
    Compute mutual compatibility scores between all users.
    Score = cosine_sim(A.skills, B.needed) + cosine_sim(B.skills, A.needed)
    """

    all_skills = [" ".join(p["skills"]) for p in profiles]
    all_needs = [" ".join(p["needed_skills"]) for p in profiles]

    vectorizer = TfidfVectorizer(stop_words='english', lowercase=True)
    skills_matrix = vectorizer.fit_transform(all_skills)
    needs_matrix = vectorizer.transform(all_needs)

    
    skill_to_need_sim = cosine_similarity(skills_matrix, needs_matrix)

    
    mutual_scores = skill_to_need_sim + skill_to_need_sim.T

    np.fill_diagonal(mutual_scores, 0)

    return mutual_scores