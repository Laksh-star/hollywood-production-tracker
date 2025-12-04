# Hollywood Production News Tracker - Quick Start

Get up and running in 5 minutes.

## Prerequisites

- Python 3.9 or higher
- Google Gemini API key

## Installation

```bash
# 1. Navigate to project directory
cd hollywood_tracker

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set up environment
cp .env.example .env
```

## Configuration

Edit `.env` and add your API key:

```bash
GEMINI_API_KEY=your_actual_api_key_here
```

**Get API Key:** Visit [Google AI Studio](https://makersuite.google.com/app/apikey)

## Run

```bash
# Start the agent
adk web --host 0.0.0.0 --port 8001
```

## Use

1. Open browser to `http://localhost:8001`
2. Type: `Get me the latest Hollywood production news`
3. Wait 30-60 seconds
4. Check outputs:
   - Report: `hollywood_production_brief_YYYY-MM-DD.md`
   - Audio: `industry_briefing.wav`

## Example Query

```
Get me the latest Hollywood production news
```

## Expected Output

The agent will:
1. Acknowledge your request
2. Search Deadline, Variety, Hollywood Reporter, The Wrap
3. Extract production announcements
4. Enrich with industry context
5. Generate structured Markdown report
6. Create professional audio briefing
7. Confirm completion

## Outputs

### Markdown Report Structure
```markdown
# Hollywood Production Brief
**Date:** 2024-12-04

## Executive Summary
[Brief overview of key announcements]

## Production Updates
[List of projects with details]

## Data Sourcing Notes
[Transparency log of sources used]
```

### Audio Briefing
- Duration: 60-90 seconds
- Speakers: Alex (Analyst) + Morgan (Anchor)
- Format: Professional industry briefing
- File: WAV, 24kHz

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `command not found: adk` | Run `pip install google-adk>=1.12.0` |
| API key error | Check `.env` file has correct key |
| No search results | Try broader query, check internet |
| Audio generation failed | Verify API key has TTS access |

## Next Steps

- Read [USER_GUIDE.md](USER_GUIDE.md) for detailed usage
- Review [README.md](README.md) for architecture details
- Check [TEST_CASES.md](TEST_CASES.md) for example scenarios
- Customize `agent.py` for your specific needs

## Quick Validation

Run validation before starting:
```bash
python3 validate.py
```

Should see:
```
✓ Project Structure: PASS
✓ Agent Code: PASS
✓ Documentation: PASS
```

---

**Need Help?** See USER_GUIDE.md or README.md for detailed documentation.
