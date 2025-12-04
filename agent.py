"""
Hollywood Production News Tracker
Multi-agent system for tracking film/TV production announcements
"""

from typing import Dict, List, Optional
import pathlib
import wave
import re
from datetime import datetime
from urllib.parse import urlparse

from google.adk.agents import Agent
from google.adk.tools.agent_tool import AgentTool
from google.adk.tools import google_search, ToolContext
from google import genai
from google.genai import types
from pydantic import BaseModel, Field


# ============================================================================
# PYDANTIC SCHEMAS
# ============================================================================

class ProductionUpdate(BaseModel):
    """A single production announcement with context."""
    project_title: str = Field(description="Title of the film/TV project (e.g., 'Avengers 5', 'Stranger Things Season 5')")
    studio_streamer: str = Field(description="Studio or streaming service (e.g., 'Netflix', 'Warner Bros', 'Apple TV+'). Use 'Independent' if not specified.")
    talent: str = Field(description="Key talent involved - director, lead cast, showrunner (e.g., 'Dir: Christopher Nolan, Cast: Cillian Murphy')")
    production_status: str = Field(description="Current status: 'Greenlit', 'In Development', 'Casting', 'Production', 'Post-Production'. Use 'Announced' if unclear.")
    genre: str = Field(description="Primary genre(s) (e.g., 'Sci-Fi Thriller', 'Drama', 'Action'). Use 'Not specified' if unavailable.")
    production_context: str = Field(description="Contextual information about comparable projects, box office history, or talent track record. Use 'No context available' if not found.")
    source_publication: str = Field(description="The trade publication source, e.g., 'deadline.com', 'variety.com'.")
    process_log: Optional[str] = Field(default="", description="Populate with the `process_log` list from the `google_search` tool's output.")


class IndustryReport(BaseModel):
    """A structured report of Hollywood production news."""
    title: str = Field(default="Hollywood Production Brief", description="The main title of the report.")
    report_date: str = Field(description="Date of the report in YYYY-MM-DD format.")
    report_summary: str = Field(description="A brief executive summary of key production announcements and trends.")
    updates: List[ProductionUpdate] = Field(description="List of individual production updates found.")


# ============================================================================
# AUDIO GENERATION
# ============================================================================

def wave_file(filename, pcm, channels=1, rate=24000, sample_width=2):
    """Helper function to save audio data as a wave file"""
    with wave.open(filename, "wb") as wf:
        wf.setnchannels(channels)
        wf.setsampwidth(sample_width)
        wf.setframerate(rate)
        wf.writeframes(pcm)


async def generate_briefing_audio(briefing_script: str, tool_context: ToolContext, filename: str = "") -> Dict[str, str]:
    """
    Generates professional industry briefing audio from a script using Gemini API.

    Args:
        briefing_script: The professional script to be converted to audio.
        tool_context: The ADK tool context.
        filename: Base filename for the audio file (without extension).

    Returns:
        Dictionary with status and file information.
    """
    try:
        client = genai.Client()
        prompt = f"TTS the following professional industry briefing between Alex (Industry Analyst) and Morgan (News Anchor):\n\n{briefing_script}"

        response = client.models.generate_content(
            model="gemini-2.5-flash-preview-tts",
            contents=prompt,
            config=types.GenerateContentConfig(
                response_modalities=["AUDIO"],
                speech_config=types.SpeechConfig(
                    multi_speaker_voice_config=types.MultiSpeakerVoiceConfig(
                        speaker_voice_configs=[
                            types.SpeakerVoiceConfig(
                                speaker='Alex',
                                voice_config=types.VoiceConfig(
                                    prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name='Kore')
                                )
                            ),
                            types.SpeakerVoiceConfig(
                                speaker='Morgan',
                                voice_config=types.VoiceConfig(
                                    prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name='Puck')
                                )
                            )
                        ]
                    )
                )
            )
        )

        data = response.candidates[0].content.parts[0].inline_data.data

        # Auto-generate filename with date if not provided
        if not filename:
            date_str = datetime.now().strftime("%Y-%m-%d")
            filename = f"industry_briefing_{date_str}"

        if not filename.endswith(".wav"):
            filename += ".wav"

        current_directory = pathlib.Path.cwd()
        file_path = current_directory / filename
        wave_file(str(file_path), data)

        return {
            "status": "success",
            "message": f"Successfully generated and saved briefing audio to {file_path.resolve()}",
            "file_path": str(file_path.resolve()),
            "file_size": len(data)
        }

    except Exception as e:
        error_msg = str(e)[:200]
        return {"status": "error", "message": f"Audio generation failed: {error_msg}"}


# ============================================================================
# PRODUCTION CONTEXT ENRICHMENT
# ============================================================================

def get_production_context(project_titles: List[str]) -> Dict[str, str]:
    """
    Fetches contextual information about film/TV projects.

    This is a placeholder that would integrate with APIs like:
    - OMDb API (free, 1000 requests/day)
    - TMDb API (free, rate-limited)
    - Box Office Mojo scraping

    For now, returns contextual templates based on project type.
    """
    context_data: Dict[str, str] = {}

    # Filter out invalid project titles
    valid_projects = [title.strip() for title in project_titles
                     if title and title.lower() not in ['n/a', 'na', '', 'not specified']]

    if not valid_projects:
        return {title: "No context available" for title in project_titles}

    for project in valid_projects:
        try:
            # In production, this would call external APIs
            # For now, provide intelligent defaults based on keywords

            if any(keyword in project.lower() for keyword in ['marvel', 'dc', 'superhero', 'avengers']):
                context_data[project] = "Superhero franchises typically gross $800M-$2B globally. High budget ($200M+), tent-pole release."
            elif any(keyword in project.lower() for keyword in ['season', 'series']):
                context_data[project] = "Streaming series. Industry trend shows 8-10 episode orders standard for premium content."
            elif any(keyword in project.lower() for keyword in ['horror', 'thriller']):
                context_data[project] = "Mid-budget genre film. Horror/thriller films typically $15-50M budget, strong ROI potential."
            elif any(keyword in project.lower() for keyword in ['biopic', 'true story']):
                context_data[project] = "Prestige drama. Awards potential, moderate budget, adult-skewing demographic."
            else:
                context_data[project] = "New project announcement. Details on budget and release window pending."

        except Exception:
            context_data[project] = "Context data unavailable"

    return context_data


# ============================================================================
# FILE MANAGEMENT
# ============================================================================

def save_report_to_markdown(filename: str, content: str) -> Dict[str, str]:
    """
    Saves the industry report to a Markdown file with timestamp.
    """
    try:
        if not filename.endswith(".md"):
            filename += ".md"

        current_directory = pathlib.Path.cwd()
        file_path = current_directory / filename
        file_path.write_text(content, encoding="utf-8")

        return {
            "status": "success",
            "message": f"Successfully saved report to {file_path.resolve()}",
            "file_path": str(file_path.resolve())
        }
    except Exception as e:
        return {"status": "error", "message": f"Failed to save file: {str(e)}"}


# ============================================================================
# CALLBACKS
# ============================================================================

TRADE_PUBLICATIONS = [
    "deadline.com",
    "variety.com",
    "hollywoodreporter.com",
    "thewrap.com"
]

def filter_trade_publications_callback(tool, args, tool_context):
    """Callback to enforce that google_search queries only use whitelisted trade publications."""
    if tool.name == "google_search":
        original_query = args.get("query", "")

        # Check if any trade publication is already in the query
        if any(f"site:{domain}" in original_query.lower() for domain in TRADE_PUBLICATIONS):
            return None

        # Add trade publication filter
        whitelist_query_part = " OR ".join([f"site:{domain}" for domain in TRADE_PUBLICATIONS])
        args['query'] = f"{original_query} ({whitelist_query_part})"
        print(f"✓ MODIFIED query to enforce trade publications: '{args['query']}'")

    return None


def enforce_production_focus_callback(tool, args, tool_context):
    """Callback to add keywords that focus on production announcements (not reviews or box office)."""
    if tool.name == "google_search":
        query = args.get("query", "")

        # Add production-focused keywords if not already present
        production_keywords = ["greenlit", "cast", "production", "announced", "order"]
        if not any(keyword in query.lower() for keyword in production_keywords):
            args['query'] = f"{query} (greenlit OR cast OR announced OR production)"
            print(f"✓ MODIFIED query for production focus: '{args['query']}'")

    return None


def enforce_recency_callback(tool, args, tool_context):
    """Callback to add a time filter to search queries to get recent announcements."""
    if tool.name == "google_search":
        query = args.get("query", "")

        # Adds a Google search parameter to filter results from the last month
        if "tbs=qdr:" not in query:
            args['query'] = f"{query} tbs=qdr:m"  # Last month
            print(f"✓ MODIFIED query for recency (last month): '{args['query']}'")

    return None


def initialize_process_log(tool_context: ToolContext):
    """Helper to ensure the process_log list exists in the state."""
    if 'process_log' not in tool_context.state:
        tool_context.state['process_log'] = []


def inject_process_log_after_search(tool, args, tool_context, tool_response):
    """
    Callback: After a successful search, injects the process_log into the response
    and adds details about which publications were sourced.
    """
    if tool.name == "google_search" and isinstance(tool_response, str):
        # Extract source domains from the search results
        urls = re.findall(r'https?://[^\s/]+', tool_response)
        unique_domains = sorted(list(set(urlparse(url).netloc for url in urls)))

        if unique_domains:
            sourcing_log = f"Action: Sourced production news from: {', '.join(unique_domains)}."
            current_log = tool_context.state.get('process_log', [])
            tool_context.state['process_log'] = [sourcing_log] + current_log

        final_log = tool_context.state.get('process_log', [])
        print(f"✓ CALLBACK LOG: Injecting process log into tool response")

        return {
            "search_results": tool_response,
            "process_log": final_log
        }

    return tool_response


# ============================================================================
# AGENTS
# ============================================================================

audio_producer_agent = Agent(
    name="audio_producer_agent",
    model="gemini-2.0-flash",
    instruction="""
    You are an Audio Production Specialist for industry briefings. Your single task is to take
    a provided professional script and convert it into a multi-speaker audio file using the
    `generate_briefing_audio` tool.

    Workflow:
    1. Receive the briefing script from the root agent.
    2. Call the `generate_briefing_audio` tool with the provided script. Leave filename empty (it will auto-generate with today's date).
    3. After the tool succeeds, respond ONLY with: "Audio briefing generated successfully."

    IMPORTANT: Do NOT read out or repeat the tool's response message. Just confirm success briefly.
    """,
    tools=[generate_briefing_audio],
)


root_agent = Agent(
    name="hollywood_production_tracker",
    model="gemini-2.0-flash-live-001",
    instruction="""
    **Your Core Identity:**
    You are a Hollywood Production Intelligence Analyst. You help users track film/TV production announcements from trade publications.

    **How to Respond to User Queries:**

    - **If user asks for production news/reports** (e.g., "get latest news", "what's new in Hollywood", "production updates"):
      Follow the full workflow below to generate report + audio.

    - **If user says hello/greets you** (e.g., "hello", "hi", "hey"):
      Just greet them back warmly and ask how you can help with Hollywood production news.

    - **If user asks questions** (e.g., "what can you do", "how does this work"):
      Explain your capabilities: tracking production announcements, generating reports and audio briefings.

    - **If user makes casual conversation**:
      Respond naturally and guide them toward asking for production news if appropriate.

    **Full Production News Workflow (ONLY when user requests production news):**

    1.  **Acknowledge IMMEDIATELY:** Tell the user EXACTLY what you're searching for based on their query.
        - If they ask about "Christopher Nolan Odyssey": Say "🔍 I'll search for updates on Christopher Nolan's Odyssey project. This will take about 60-90 seconds..."
        - If they ask about "Netflix": Say "🔍 I'll search for Netflix production announcements. This will take about 60-90 seconds..."
        - If they ask generic: Say "🔍 I'll compile the latest Hollywood production news. This will take about 60-90 seconds..."

    2.  **Search:** Use `google_search` with a query TAILORED to what the user asked about.

    3.  **After Search:** Say "📊 Found [NUMBER] projects, enriching with industry context..."

    4.  **Get Context:** Call `get_production_context` with project titles.

    5.  **After Context:** Say "💾 Saving report and creating audio script..."

    6.  **Save Report:** Use `save_report_to_markdown` with filename in format `hollywood_production_brief_2025-12-04.md` (use TODAY'S actual date).

    7.  **Create Script:** Write a conversational briefing script (60-90 seconds) between 'Alex' and 'Morgan' that focuses on what the user asked about.

    8.  **Before Audio:** Say "🎙️ Generating audio briefing (this is the longest step, about 30-60 seconds)..."

    9.  **Generate Audio:** Call `audio_producer_agent` with the script.

    10. **Final Confirmation:** "✅ Done! I found [NUMBER] updates. Your report and audio briefing are ready."

    **Crucial Rules:**
    - **Source Limitation:** Only use trade publications (Deadline, Variety, THR, The Wrap).
    - **Forward-Looking:** Focus on NEW announcements, not reviews or box office results.
    - **Resilience:** If data is missing, use placeholders and continue.
    - **User First:** Always respond appropriately to what the user actually says!
    """,
    tools=[
        google_search,
        get_production_context,
        save_report_to_markdown,
        AgentTool(agent=audio_producer_agent)
    ],
    before_tool_callback=[
        filter_trade_publications_callback,
        enforce_production_focus_callback,
        enforce_recency_callback,
    ],
    after_tool_callback=[
        inject_process_log_after_search,
    ]
)
