"""
Simple validation script that checks project structure without requiring ADK installation
"""

from pathlib import Path


def validate_project_structure():
    """Check that all required files exist"""
    print("Validating project structure...\n")

    required_files = {
        "agent.py": "Main agent implementation",
        "requirements.txt": "Python dependencies",
        ".env.example": "Environment configuration template",
        "README.md": "Project documentation",
        "USER_GUIDE.md": "User instructions",
        "test_agent.py": "Test suite",
    }

    missing = []
    for file, description in required_files.items():
        file_path = Path(file)
        if file_path.exists():
            size = file_path.stat().st_size
            print(f"✓ {file:20s} ({size:,} bytes) - {description}")
        else:
            print(f"✗ {file:20s} MISSING - {description}")
            missing.append(file)

    return len(missing) == 0


def validate_agent_code():
    """Validate that agent.py contains expected components"""
    print("\nValidating agent code structure...\n")

    agent_file = Path("agent.py")
    if not agent_file.exists():
        print("✗ agent.py not found")
        return False

    content = agent_file.read_text()

    checks = {
        "ProductionUpdate": "Pydantic schema for production updates",
        "IndustryReport": "Pydantic schema for reports",
        "generate_briefing_audio": "Audio generation function",
        "get_production_context": "Context enrichment function",
        "save_report_to_markdown": "Markdown save function",
        "filter_trade_publications_callback": "Trade publication filter",
        "enforce_production_focus_callback": "Production focus filter",
        "enforce_recency_callback": "Recency filter",
        "audio_producer_agent": "Audio producer agent",
        "root_agent": "Root agent configuration",
        "TRADE_PUBLICATIONS": "Trade publication whitelist",
    }

    all_present = True
    for item, description in checks.items():
        if item in content:
            print(f"✓ {item:40s} - {description}")
        else:
            print(f"✗ {item:40s} MISSING - {description}")
            all_present = False

    return all_present


def validate_documentation():
    """Check that documentation contains key sections"""
    print("\nValidating documentation...\n")

    readme = Path("README.md")
    if readme.exists():
        content = readme.read_text()
        sections = ["## Overview", "## Installation", "## Usage", "## Architecture"]
        readme_ok = all(section in content for section in sections)
        print(f"{'✓' if readme_ok else '✗'} README.md has all key sections")
    else:
        readme_ok = False
        print("✗ README.md not found")

    userguide = Path("USER_GUIDE.md")
    if userguide.exists():
        content = userguide.read_text()
        sections = ["## Getting Started", "## Using the Agent", "## Troubleshooting"]
        guide_ok = all(section in content for section in sections)
        print(f"{'✓' if guide_ok else '✗'} USER_GUIDE.md has all key sections")
    else:
        guide_ok = False
        print("✗ USER_GUIDE.md not found")

    return readme_ok and guide_ok


def print_next_steps():
    """Print instructions for user"""
    print("\n" + "=" * 70)
    print("NEXT STEPS - How to Use This Project")
    print("=" * 70)

    print("""
1. INSTALL DEPENDENCIES:
   $ pip install -r requirements.txt

2. CONFIGURE API KEY:
   $ cp .env.example .env
   $ nano .env  # Add your GEMINI_API_KEY

3. GET GEMINI API KEY:
   - Visit: https://makersuite.google.com/app/apikey
   - Create new API key
   - Copy to .env file

4. RUN TESTS (Optional):
   $ python3 test_agent.py

5. START THE AGENT:
   $ adk web --host 0.0.0.0 --port 8001

6. USE THE AGENT:
   - Open browser to http://localhost:8001
   - Ask: "Get me the latest Hollywood production news"
   - Wait 30-60 seconds for report generation

7. VIEW OUTPUTS:
   - Report: hollywood_production_brief_YYYY-MM-DD.md
   - Audio: industry_briefing.wav

For detailed instructions, see USER_GUIDE.md
For technical details, see README.md
""")


def main():
    print("=" * 70)
    print("Hollywood Production News Tracker - Project Validation")
    print("=" * 70)
    print()

    structure_ok = validate_project_structure()
    code_ok = validate_agent_code()
    docs_ok = validate_documentation()

    print("\n" + "=" * 70)
    print("VALIDATION SUMMARY")
    print("=" * 70)
    print(f"Project Structure: {'✓ PASS' if structure_ok else '✗ FAIL'}")
    print(f"Agent Code:        {'✓ PASS' if code_ok else '✗ FAIL'}")
    print(f"Documentation:     {'✓ PASS' if docs_ok else '✗ FAIL'}")

    all_ok = structure_ok and code_ok and docs_ok

    if all_ok:
        print("\n🎉 Project validation successful!")
        print_next_steps()
    else:
        print("\n⚠️  Some validations failed. Please review errors above.")

    return all_ok


if __name__ == "__main__":
    import os
    os.chdir(Path(__file__).parent)
    success = main()
    exit(0 if success else 1)
