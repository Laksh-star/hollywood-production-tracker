"""
Test script for Hollywood Production News Tracker
Validates agent functionality without requiring full ADK web interface
"""

import os
from datetime import datetime
from pathlib import Path

# Mock test - validates schemas and functions without API calls
def test_schemas():
    """Test that Pydantic schemas are properly defined"""
    print("Testing Pydantic schemas...")

    from agent import ProductionUpdate, IndustryReport

    # Test ProductionUpdate
    test_update = ProductionUpdate(
        project_title="Test Movie",
        studio_streamer="Test Studios",
        talent="Dir: Test Director, Cast: Test Actor",
        production_status="Greenlit",
        genre="Action",
        production_context="Test context information",
        source_publication="deadline.com",
        process_log="Test log entry"
    )

    assert test_update.project_title == "Test Movie"
    print("✓ ProductionUpdate schema validated")

    # Test IndustryReport
    test_report = IndustryReport(
        title="Test Report",
        report_date="2024-12-04",
        report_summary="Test summary",
        updates=[test_update]
    )

    assert len(test_report.updates) == 1
    print("✓ IndustryReport schema validated")


def test_production_context():
    """Test production context enrichment function"""
    print("\nTesting production context enrichment...")

    from agent import get_production_context

    # Test with various project types
    projects = [
        "Avengers 6",
        "Stranger Things Season 5",
        "The Conjuring 4",
        "Unknown Project"
    ]

    context = get_production_context(projects)

    assert len(context) == len(projects)
    assert "Superhero" in context["Avengers 6"]
    assert "Streaming" in context["Stranger Things Season 5"]
    assert "Horror" in context["The Conjuring 4"]
    print(f"✓ Context enrichment working for {len(projects)} projects")

    for project, ctx in context.items():
        print(f"  - {project}: {ctx[:50]}...")


def test_save_function():
    """Test markdown save functionality"""
    print("\nTesting markdown save function...")

    from agent import save_report_to_markdown

    test_content = """# Test Report

## Summary
This is a test report.

## Updates
- Project 1
- Project 2
"""

    result = save_report_to_markdown("test_report", test_content)

    assert result["status"] == "success"
    assert Path("test_report.md").exists()
    print("✓ Markdown save function validated")

    # Cleanup
    Path("test_report.md").unlink()
    print("✓ Test file cleaned up")


def test_callbacks():
    """Test callback functions (without actual API calls)"""
    print("\nTesting callback functions...")

    from agent import (
        filter_trade_publications_callback,
        enforce_production_focus_callback,
        enforce_recency_callback,
        TRADE_PUBLICATIONS
    )

    # Mock tool and args
    class MockTool:
        name = "google_search"

    tool = MockTool()
    args = {"query": "test query"}
    tool_context = None

    # Test trade publication filter
    filter_trade_publications_callback(tool, args, tool_context)
    assert any(pub in args['query'] for pub in TRADE_PUBLICATIONS)
    print("✓ Trade publication filter callback validated")

    # Test production focus
    args = {"query": "test query"}
    enforce_production_focus_callback(tool, args, tool_context)
    assert any(keyword in args['query'].lower() for keyword in ["greenlit", "cast", "announced"])
    print("✓ Production focus callback validated")

    # Test recency filter
    args = {"query": "test query"}
    enforce_recency_callback(tool, args, tool_context)
    assert "tbs=qdr:" in args['query']
    print("✓ Recency filter callback validated")


def test_agent_configuration():
    """Test that agents are properly configured"""
    print("\nTesting agent configuration...")

    from agent import root_agent, audio_producer_agent

    # Test root agent
    assert root_agent.name == "hollywood_production_tracker"
    assert len(root_agent.tools) == 4  # search, context, save, audio agent
    assert len(root_agent.before_tool_callback) == 3
    assert len(root_agent.after_tool_callback) == 1
    print("✓ Root agent configured correctly")

    # Test audio producer agent
    assert audio_producer_agent.name == "audio_producer_agent"
    assert len(audio_producer_agent.tools) == 1
    print("✓ Audio producer agent configured correctly")


def test_wave_file_helper():
    """Test wave file helper function"""
    print("\nTesting wave file helper...")

    from agent import wave_file

    # Create dummy PCM data (1 second of silence)
    sample_rate = 24000
    dummy_pcm = b'\x00' * (sample_rate * 2)  # 2 bytes per sample

    test_file = "test_audio.wav"
    wave_file(test_file, dummy_pcm)

    assert Path(test_file).exists()
    file_size = Path(test_file).stat().st_size
    assert file_size > 0
    print(f"✓ Wave file helper validated (created {file_size} byte file)")

    # Cleanup
    Path(test_file).unlink()
    print("✓ Test audio file cleaned up")


def run_all_tests():
    """Run all test functions"""
    print("=" * 60)
    print("Hollywood Production News Tracker - Test Suite")
    print("=" * 60)

    tests = [
        test_schemas,
        test_production_context,
        test_save_function,
        test_callbacks,
        test_agent_configuration,
        test_wave_file_helper,
    ]

    passed = 0
    failed = 0

    for test in tests:
        try:
            test()
            passed += 1
        except Exception as e:
            print(f"\n✗ {test.__name__} FAILED: {str(e)}")
            failed += 1

    print("\n" + "=" * 60)
    print(f"Test Results: {passed} passed, {failed} failed")
    print("=" * 60)

    if failed == 0:
        print("\n🎉 All tests passed! Agent is ready to use.")
        print("\nNext steps:")
        print("1. Set up your .env file with GEMINI_API_KEY")
        print("2. Run: adk web --host 0.0.0.0 --port 8001")
        print("3. Open browser to http://localhost:8001")
        print("4. Ask: 'Get me the latest Hollywood production news'")
    else:
        print(f"\n⚠️  {failed} test(s) failed. Please review errors above.")

    return failed == 0


if __name__ == "__main__":
    # Change to script directory
    os.chdir(Path(__file__).parent)

    success = run_all_tests()
    exit(0 if success else 1)
