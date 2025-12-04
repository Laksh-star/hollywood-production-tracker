# Hollywood Production News Tracker

An AI-powered multi-agent system that monitors Hollywood trade publications for film and TV production announcements, compiles structured intelligence reports, and generates professional audio briefings for industry professionals.

## Overview

This system uses Google's Agent Development Kit (ADK) to create a two-tier agent architecture:

- **Root Agent (Production Tracker)**: Searches trade publications, enriches data with context, structures findings
- **Audio Producer Agent**: Converts reports into professional audio briefings with multiple speakers

## Key Features

- **Trade Publication Monitoring**: Automatically searches Deadline, Variety, Hollywood Reporter, and The Wrap
- **Intelligent Filtering**: Focuses on production announcements (greenlit projects, casting, development)
- **Context Enrichment**: Adds industry context about comparable projects and talent track records
- **Structured Output**: Generates both Markdown reports and audio briefings
- **Production-Grade**: Uses callbacks for source validation, recency filters, and process transparency

## Architecture

```
User Query
    ↓
Root Agent (hollywood_production_tracker)
    ├─> Google Search (filtered to trade publications)
    ├─> Context Enrichment (production history)
    ├─> Structure Report (Pydantic schemas)
    ├─> Save Markdown Report
    └─> Audio Producer Agent
            └─> Generate TTS Briefing (multi-speaker)
```

## Target Audience

- **Producers & Executives**: Stay informed on competitor projects and market activity
- **Agents & Managers**: Track casting opportunities and talent movements
- **Development Teams**: Monitor genre trends and studio slate composition
- **Industry Analysts**: Compile market intelligence from verified sources

## What Makes This Different

Unlike consumer entertainment apps or celebrity gossip aggregators, this system:

1. **Professional Sources Only**: Trade publications with editorial standards
2. **Forward-Looking**: New announcements, not retrospective reviews
3. **Structured Data**: Consistent schemas for downstream analysis
4. **Audio-First**: Briefings designed for busy executives on-the-go
5. **Context-Aware**: Enriches announcements with relevant industry context

## Installation

### Prerequisites

- Python 3.9+
- Google ADK 1.12.0+
- Google Gemini API Key

### Setup

1. Clone or download this repository

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure environment variables:
```bash
cp .env.example .env
# Edit .env and add your GEMINI_API_KEY
```

4. Run the agent:
```bash
cd hollywood_tracker
adk web --host 0.0.0.0 --port 8001
```

5. Open browser to `http://localhost:8001`

## Usage

### Quick Start

Simply ask the agent:
```
"Get me the latest Hollywood production news"
```

The agent will:
1. Search trade publications for recent announcements
2. Extract project details (title, studio, talent, status)
3. Enrich with production context
4. Save a Markdown report (e.g., `hollywood_production_brief_2024-12-04.md`)
5. Generate an audio briefing (e.g., `industry_briefing.wav`)

### Output Files

- **Markdown Report**: Structured industry brief with sourcing transparency
- **Audio Briefing**: 60-90 second professional summary with analyst commentary

See [USER_GUIDE.md](USER_GUIDE.md) for detailed usage instructions.

## Technical Details

### Data Sources

- **Search**: Google Search API filtered to trade publications
- **Context**: Intelligent defaults (can be extended with OMDb/TMDb APIs)
- **Audio**: Gemini 2.5 Flash Preview TTS with multi-speaker support

### Pydantic Schemas

```python
ProductionUpdate:
  - project_title: str
  - studio_streamer: str
  - talent: str
  - production_status: str
  - genre: str
  - production_context: str
  - source_publication: str

IndustryReport:
  - title: str
  - report_date: str
  - report_summary: str
  - updates: List[ProductionUpdate]
```

### Callbacks

- **Trade Publication Filter**: Enforces source whitelist
- **Production Focus**: Adds keywords (greenlit, cast, announced)
- **Recency Filter**: Limits to last month
- **Process Logging**: Tracks sourcing for transparency

## Customization

### Extending Context Enrichment

Replace the placeholder in `get_production_context()` with real API calls:

```python
# Add OMDb API integration
import requests
omdb_response = requests.get(f"http://www.omdbapi.com/?t={project_title}&apikey={key}")
```

### Adding More Publications

Edit `TRADE_PUBLICATIONS` list in `agent.py`:

```python
TRADE_PUBLICATIONS = [
    "deadline.com",
    "variety.com",
    "hollywoodreporter.com",
    "thewrap.com",
    "producersguild.org",  # Add more
]
```

### Changing Voice Personas

Modify speaker configs in `generate_briefing_audio()`:

```python
speaker_voice_configs=[
    types.SpeakerVoiceConfig(speaker='Alex', voice_name='Aoede'),  # Different voice
    types.SpeakerVoiceConfig(speaker='Morgan', voice_name='Charon'),
]
```

Available voices: Puck, Charon, Kore, Fenrir, Aoede

## Limitations

- **Search API Costs**: Google Search API has usage limits
- **Context Data**: Current version uses intelligent defaults; full context requires external APIs
- **Audio Length**: Briefings capped at ~90 seconds for optimal listening
- **English Only**: Current TTS supports English language only

## Future Enhancements

- [ ] Integration with Box Office Mojo API for historical context
- [ ] Webhook/email delivery for scheduled briefings
- [ ] Trend analysis across multiple reports
- [ ] Custom alert filters (specific studios, genres, talent)
- [ ] Export to podcast RSS feed format

## License

This is an educational project based on Google ADK tutorials. Adapt as needed for your use case.

## Support

For issues or questions:
- Review the [USER_GUIDE.md](USER_GUIDE.md)
- Check Google ADK documentation
- File issues if extending this project

---

**Built with Google Agent Development Kit (ADK)**
