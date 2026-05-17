# app.py

from fastapi import FastAPI
from pydantic import BaseModel

from mcps.local_mcp import get_local_person
from mcps.browser_mcp import fetch_celebrity_text

from llm_client import extract_hobbies

# -----------------------------------
# FastAPI App
# -----------------------------------

app = FastAPI(

    title="AI Hobby Extraction Agent",

    description=(
        "AI Agent using Local MCP + Browser MCP "
        "to extract hobbies/interests"
    ),

    version="1.0"
)

# -----------------------------------
# Request Models
# -----------------------------------

class FictionalRequest(BaseModel):

    name: str


class CelebrityRequest(BaseModel):

    name: str

# -----------------------------------
# Fictional Person Endpoint
# -----------------------------------

@app.post("/personal")

def personal(request: FictionalRequest):

    person = get_local_person(

        request.name
    )

    if not person:

        return {

            "error":
            "person not found."
            "possible hobbies are 'travel', 'fitness', 'music', 'gaming', 'sports', 'photography', 'movies', 'technology', 'entertainment'"
        }

    context = ""

    for key, value in person.items():

        if key != "name":

            context += value + "\n"

    return extract_hobbies(

        person["name"],
        context
    )

# -----------------------------------
# Celebrity Endpoint
# -----------------------------------

@app.post("/celebs")

def celebs(request: CelebrityRequest):

    context = fetch_celebrity_text(

        request.name
    )

    if not context:

        return {

            "error":
            "No hobby-related data found."
        }

    return extract_hobbies(

        request.name,
        context
    )