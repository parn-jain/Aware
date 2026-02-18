from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from opportunity_service import find_opportunities

app = FastAPI(title="Opportunity Awareness API")


class OpportunityRequest(BaseModel):
    hobbies: List[str]
    opportunity_types: List[str]
    location: str = "Delhi NCR"
    max_results: int = 5


@app.get("/")
def home():
    return {"message": "Opportunity API is running"}


@app.post("/find-opportunities")
def get_opportunities(req: OpportunityRequest):

    events = find_opportunities(
        hobbies=req.hobbies,
        opportunity_types=req.opportunity_types,
        location=req.location,
        max_results=req.max_results
    )

    return {
        "total_events": len(events),
        "events": events
    }
