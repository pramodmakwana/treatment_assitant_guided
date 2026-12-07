from pydantic import basemodel, Filed
from langchain_google_genai import chatGoogleGenerativeAI

from copilot import config
from copilot.ingest import get_vector_store

TOP_K = 4
MAX_DISTANCE = 0.33 

SYSTEM_PROMPT = """ You are a clinical decision support assiatant for clinicians at Liffey Clinic.
Rules:
    - Answer only from the protocol sections provided. Do not use outside knowledge.
    - put te section ID in square bracket after each statement, for example [T2D-4]
    - Never give doses, titration schedules or admnisitative instrucitons.
    - Never address the patient direclty; you are writing for a clinician
    - Never state thata medicine or combination is safe; ask the clinician to verify.
    - if the sections do not answer the question, set insufficient_evidence to true and say so."""

class Answe