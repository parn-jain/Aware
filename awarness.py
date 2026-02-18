import os
import json
import re
import streamlit as st
from dotenv import load_dotenv
from tavily import TavilyClient
from langchain_google_genai import ChatGoogleGenerativeAI

# -----------------------------
# Load environment variables
# -----------------------------
load_dotenv()

# -----------------------------
# Initialize LLM
# -----------------------------
model = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    temperature=0
)

opportunity_types = st.multiselect(
    "Select opportunity types",
    ["Workshops", "Competitions", "Events", "Meetups", "Festivals", "Bootcamps"],
    default=["Workshops", "Events"]
)


# -----------------------------
# Tavily client
# -----------------------------
tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

# -----------------------------
# Streamlit UI
# -----------------------------
st.set_page_config(page_title="Opportunity Awareness Agent", layout="wide")

st.title("Opportunity Awareness Agent")

hobbies = st.multiselect(
    "Select your hobbies",
    ["Animation", "Story telling", "Art", "Music", "Film making"]
)


location = st.text_input(
    "Enter location",
    "Delhi NCR"
)

max_results_per_hobby = st.slider(
    "Number of opportunities per hobby",
    1,
    10,
    5
)


# -----------------------------
# Extract structured data safely
# -----------------------------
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
No explanation.
No markdown.

Example format:

[
  {{
    "Title": "Event name",
    "Short Description": "Short summary",
    "Location": "City",
    "Date": "YYYY-MM-DD",
    "URL": "https://example.com",
    "Relevance Score": 8
  }}
]

Search Results:
{results}
"""

    response = model.invoke(prompt).content

    print("\nRAW LLM RESPONSE:\n", response)

    try:
        cleaned = re.sub(r"```json|```", "", response).strip()
        data = json.loads(cleaned)

        # ---- Safe Date Handling ----
        for event in data:
            if "Date" not in event or not event["Date"]:
                event["Date"] = "Date not available"

        return data

    except Exception as e:
        print("JSON PARSE ERROR:", e)
        return None



# -----------------------------
# Deduplicate events
# -----------------------------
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


# -----------------------------
# Main logic
# -----------------------------
if st.button("Find Opportunities"):

    if not hobbies:
        st.warning("Please select at least one hobby.")
        st.stop()
    if not opportunity_types:
        st.warning("Please select at least one opportunity type.")
        st.stop()
    type_query = " OR ".join(opportunity_types)
    


    all_events = []

    with st.spinner("Searching opportunities..."):

        for hobby in hobbies:

            # query = f"{hobby} workshops OR competitions OR events OR meetups in {location} 2026"
            query = f"{hobby} {type_query} in {location} 2026"

            search_response = tavily.search(
                query=query,
                max_results=max_results_per_hobby
            )

            results = search_response.get("results", [])

            if not results:
                continue

            clean_results = [
                {
                    "title": r.get("title"),
                    "content": r.get("content"),
                    "url": r.get("url")
                }
                for r in results
            ]

            structured_data = extract_opportunities(clean_results)

            if structured_data:
                # Add hobby tag (VERY USEFUL)
                for event in structured_data:
                    event["Hobby"] = hobby
                    event["Opportunity Type"] = ", ".join(opportunity_types)

                all_events.extend(structured_data)

    if not all_events:
        st.warning("No opportunities found.")
        st.stop()

    # Deduplicate
    all_events = deduplicate(all_events)

    # Sort by relevance
    all_events = sorted(
        all_events,
        key=lambda x: x.get("Relevance Score", 0),
        reverse=True
    )

    st.success(f"Found {len(all_events)} opportunities")

    # Display grouped by hobby
    for hobby in hobbies:

        st.subheader(f"🎯 {hobby}")

        hobby_events = [e for e in all_events if e.get("Hobby") == hobby]

        if not hobby_events:
            st.write("No opportunities found.")
            continue

        for event in hobby_events:

            st.markdown(f"### {event.get('Title','No title')}")

            st.write("📍 Location:", event.get("Location", "Not specified"))
            st.write("📅 Date:", event.get("Date", "Date not available"))
            st.write("⭐ Relevance:", event.get("Relevance Score", "N/A"))
            st.write(event.get("Short Description", ""))

            url = event.get("URL")
            if url:
                st.markdown(f"[Open Link]({url})")

            st.divider()
