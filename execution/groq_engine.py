import os
import re
import json
from dotenv import load_dotenv

load_dotenv()

# OWNER: Intent parsing — uses Groq to classify what the user wants to DO (open/close/search/question).
# Called by executor.py on EVERY command. NOT used for answering questions or web search.
# If the Groq key is missing/invalid, a simple local rule-based parser is used so commands still work.

GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")


class GroqEngine:
    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")
        if self.api_key:
            try:
                from groq import Groq
                self.client = Groq(api_key=self.api_key)
                print("[GroqEngine] Groq initialized successfully.")
            except Exception as e:
                print(f"[GroqEngine] Groq init failed ({e}); using local fallback parser.")
                self.client = None
        else:
            print("[GroqEngine] Warning: GROQ_API_KEY not found in .env; using local fallback parser.")
            self.client = None

    def _local_parse(self, text):
        """Simple rule-based intent parser used when Groq is unavailable."""
        t = text.lower().strip()
        question_words = ["what", "who", "when", "where", "how", "why", "tell me", "define", "explain"]
        if t.startswith("open ") or t.startswith("launch "):
            target = t.replace("open", "").replace("launch", "").strip()
            return {"intent": "open", "type": "website", "target": target, "parameters": ""}
        if "search" in t:
            query = t.replace("search for", "").replace("search", "").strip()
            return {"intent": "search", "type": "information", "target": "google", "parameters": query}
        if t.startswith("close ") or t.startswith("quit "):
            target = t.replace("close", "").replace("quit", "").strip()
            return {"intent": "close", "type": "website", "target": target, "parameters": ""}
        if any(w in t for w in question_words):
            return {"intent": "question", "type": "information", "target": t, "parameters": ""}
        return {"intent": "open", "type": "website", "target": t, "parameters": ""}

    def get_intent(self, text):
        """Uses Groq (Llama) to parse intent, target, and parameters from a natural language command.
        Falls back to the local rule-based parser if Groq fails."""
        if not self.client:
            return self._local_parse(text)

        prompt = f"""
Analyze the following user command for a voice assistant named Edith:
"{text}"

Return a JSON object with:
- "intent": The primary action (open, search, close, question, automate)
- "type": The target category (website, application, information, task)
- "target": The specific name of the site or app
- "parameters": Any extra search terms or details

Examples:
"open youtube" -> {{"intent": "open", "type": "website", "target": "youtube", "parameters": ""}}
"search for quantum physics" -> {{"intent": "search", "type": "information", "target": "google", "parameters": "quantum physics"}}
"what is the capital of France" -> {{"intent": "question", "type": "information", "target": "france capital", "parameters": ""}}

Only return the JSON, no markdown.
"""

        try:
            chat_completion = self.client.chat.completions.create(
                model=GROQ_MODEL,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.2
            )
            response_text = chat_completion.choices[0].message.content
            clean_json = re.sub(r'```json|```', '', response_text).strip()
            return json.loads(clean_json)
        except Exception as e:
            print(f"[GroqEngine] Error getting intent: {e}; using local fallback parser.")
            return self._local_parse(text)


groq_engine = GroqEngine()
