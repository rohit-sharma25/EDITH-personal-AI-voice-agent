"""Basic smoke tests for EDITH."""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def test_imports():
    from execution.groq_engine import GroqEngine
    from execution.research_agent import research_and_summarise
    from execution.executor import execute_command
    from execution.voice_engine import speak, classify_command
    from execution.hud_server import broadcast
    from execution.browser_control import open_url
    from execution.logger import log_info, log_error
    from execution.config import get_known_sites, get_known_apps, get_app_process_names
    assert True

def test_groq_local_parse():
    from execution.groq_engine import GroqEngine
    g = GroqEngine()
    result = g._local_parse("open youtube")
    assert result["intent"] == "open"
    assert result["target"] == "youtube"

    result = g._local_parse("search for quantum physics")
    assert result["intent"] == "search"

    result = g._local_parse("what is the capital of France")
    assert result["intent"] == "question"

def test_classify_command():
    from execution.voice_engine import classify_command
    assert classify_command("open youtube") == "open"
    assert classify_command("search for news") == "research"
    assert classify_command("what does edith stand for") == "system_acronym"

def test_config():
    from execution.config import get_known_sites, get_known_apps
    sites = get_known_sites()
    assert "youtube" in sites
    assert "google" in sites

if __name__ == "__main__":
    test_imports()
    test_groq_local_parse()
    test_classify_command()
    test_config()
    print("All tests passed.")
