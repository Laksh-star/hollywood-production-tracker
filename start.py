#!/usr/bin/env python3
"""
Simple startup script for Hollywood Production News Tracker
Compatible with ADK 1.20.0+
"""

import os
import sys
import asyncio
from pathlib import Path

# Load environment variables
from dotenv import load_dotenv
load_dotenv()

# Check API key
if not os.getenv('GEMINI_API_KEY'):
    print("❌ ERROR: GEMINI_API_KEY not found in .env file")
    print("\nPlease:")
    print("1. Copy .env.example to .env")
    print("2. Add your GEMINI_API_KEY")
    print("3. Get key from: https://makersuite.google.com/app/apikey")
    sys.exit(1)

print("=" * 70)
print("Hollywood Production News Tracker")
print("=" * 70)
print()

# Import the agent
try:
    from agent import root_agent
    print("✓ Agent loaded successfully")
except ImportError as e:
    print(f"❌ Failed to import agent: {e}")
    print("\nMake sure you're in the hollywood_tracker directory")
    print("and have installed dependencies: pip install -r requirements.txt")
    sys.exit(1)

print("✓ GEMINI_API_KEY configured")
print()
print("=" * 70)
print("Ready to track Hollywood production news!")
print("=" * 70)
print()
print("Example queries:")
print('  - "Get me the latest Hollywood production news"')
print('  - "What are Netflix\'s recent announcements?"')
print('  - "Show me new horror film projects"')
print()
print("Type 'quit' or 'exit' to stop")
print("=" * 70)
print()


async def run_query(query: str):
    """Run a query against the agent using the direct run method"""
    print("\n🤖 Agent working...\n")

    try:
        # Use the agent's run method directly with streaming
        async for chunk in root_agent.run(query):
            # Handle different chunk types
            if hasattr(chunk, 'text') and chunk.text:
                print(chunk.text, end='', flush=True)
            elif hasattr(chunk, 'content') and chunk.content:
                print(chunk.content, end='', flush=True)
            elif isinstance(chunk, str):
                print(chunk, end='', flush=True)

        print("\n\n✅ Done!\n")

        # Check for output files
        import datetime
        date_str = datetime.datetime.now().strftime("%Y-%m-%d")
        report_file = f"hollywood_production_brief_{date_str}.md"
        audio_file = "industry_briefing.wav"

        if Path(report_file).exists():
            size = Path(report_file).stat().st_size
            print(f"📄 Report saved: {report_file} ({size:,} bytes)")
        if Path(audio_file).exists():
            size = Path(audio_file).stat().st_size
            print(f"🔊 Audio saved: {audio_file} ({size:,} bytes)")
        print()

    except Exception as e:
        print(f"\n❌ Error during execution: {e}")
        print("\nThis might be a search or API issue. Try again or check your API key.\n")
        raise


# Main loop
if __name__ == "__main__":
    while True:
        try:
            query = input("Your query: ").strip()

            if not query:
                continue

            if query.lower() in ['quit', 'exit', 'q']:
                print("\nGoodbye! 👋\n")
                break

            # Run the query
            asyncio.run(run_query(query))

        except KeyboardInterrupt:
            print("\n\nInterrupted. Goodbye! 👋\n")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}\n")
            import traceback
            traceback.print_exc()
            print("\nTry again or type 'quit' to exit\n")
