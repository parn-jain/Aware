import os
import json
import re
from tavily import TavilyClient
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    temperature=0
)

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))


def extract_opportunities(results):

    prompt = f"""
You are an assistant that extracts structured event data.

From the search results below, extract:

- Title
- Short Description (max 30 words)
- Location (if available)
- Date (Event date. If not available return null)
- URL
- Relevance Score (1-10)

Return ONLY a JSON array.

Search Results:
{results}
"""

    response = model.invoke(prompt).content

    try:
        cleaned = re.sub(r"```json|```", "", response).strip()
        data = json.loads(cleaned)

        for event in data:
            if not event.get("Date"):
                event["Date"] = "Date not available"

        return data

    except:
        return []


def deduplicate(events):
    seen = set()
    unique_events = []

    for event in events:
        identifier = (
            event.get("Title", "").lower(),
            event.get("URL", "")
        )

        if identifier not in seen:
            seen.add(identifier)
            unique_events.append(event)

    return unique_events


def find_opportunities(hobbies, opportunity_types, location, max_results):

    type_query = " OR ".join(opportunity_types)
    all_events = []

    for hobby in hobbies:

        query = f"{hobby} {type_query} in {location} 2026"

        search_response = tavily.search(
            query=query,
            max_results=max_results
        )

        results = search_response.get("results", [])

        clean_results = [
            {
                "title": r.get("title"),
                "content": r.get("content"),
                "url": r.get("url")
            }
            for r in results
        ]

        structured = extract_opportunities(clean_results)

        for event in structured:
            event["Hobby"] = hobby
            event["Opportunity Type"] = ", ".join(opportunity_types)

        all_events.extend(structured)

    all_events = deduplicate(all_events)

    all_events = sorted(
        all_events,
        key=lambda x: x.get("Relevance Score", 0),
        reverse=True
    )

    return all_events
