"""
article.py
----------
Exercise 03 — Front Page

This script:
  1. Loads your API key from the .env file
  2. Makes TWO API calls: one for the serious version, one for the satirical version
  3. Injects both results into index.html so both are visible side by side

Your only task: write your prompts in the sections marked below.
Do not modify anything else unless you know what you are doing.

Usage:
    python3 article.py
"""

import os
import sys

import json
import urllib.request
import urllib.error


# ============================================================
# Configuration
# ============================================================

GROQ_URL   = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"

# Controls how creative the AI response is.
# 0.0 = very predictable, 1.0 = very creative. 0.7 is a good default.
TEMPERATURE = 0.7

# Maximum number of tokens (words) in the response.
# Increased compared to ex02 because we need full articles, not just intros.
MAX_TOKENS = 1200

# HTML output settings
HTML_OUTPUT_FILE      = "index.html"
PLACEHOLDER_SERIOUS   = "<!-- AI_OUTPUT_SERIOUS -->"
PLACEHOLDER_SATIRICAL = "<!-- AI_OUTPUT_SATIRICAL -->"

# This template displays both article versions side by side.
# Do not modify this section unless you want to change the layout.
HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>The Newsroom — Front Page</title>
    <link rel="stylesheet" href="style.css">
    <style>
        .editions-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 2rem;
            max-width: 1200px;
            margin: 2rem auto;
            padding: 0 1rem;
        }
        .edition-label {
            font-size: 0.75rem;
            font-weight: 700;
            letter-spacing: 0.12em;
            text-transform: uppercase;
            color: #888;
            margin-bottom: 0.5rem;
        }
        @media (max-width: 768px) {
            .editions-grid { grid-template-columns: 1fr; }
        }
    </style>
</head>
<body>

    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">AI-Generated Press</p>
            <h1 class="publication-name">The Newsroom</h1>
            <p class="publication-tagline">Powered by prompts. Written by you.</p>
        </div>
    </header>

    <div class="editions-grid">

        <article class="article-card">
            <div class="article-meta">
                <span class="article-section">Breaking News</span>
                <span class="article-date" id="article-date-serious"></span>
            </div>
            <p class="edition-label">Serious Edition</p>
            <div class="article-body">
                <!-- AI_OUTPUT_SERIOUS -->
            </div>
        </article>

        <article class="article-card">
            <div class="article-meta">
                <span class="article-section">Satirical Section</span>
                <span class="article-date" id="article-date-satirical"></span>
            </div>
            <p class="edition-label">Satirical Edition</p>
            <div class="article-body">
                <!-- AI_OUTPUT_SATIRICAL -->
            </div>
        </article>

    </div>

    <footer class="site-footer">
        <p>Agentic 0x0 &mdash; Hello, World! &mdash; Discovery Piscine AI</p>
    </footer>

    <script>
        const opts = { weekday: "long", year: "numeric", month: "long", day: "numeric" };
        const dateStr = new Date().toLocaleDateString("en-GB", opts);
        document.getElementById("article-date-serious").textContent   = dateStr;
        document.getElementById("article-date-satirical").textContent = dateStr;
    </script>

</body>
</html>
"""


# ============================================================
# Load .env file
# ============================================================

def load_env() -> None:
    """
    Read key=value pairs from a .env file and inject them into os.environ.
    Looks for .env in the script's directory first, then in its parent directory.
    Skips blank lines and lines starting with #.
    """
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    repo_root = os.path.dirname(parent_dir)
    candidates = [
        os.path.join(script_dir, ".env"),
        os.path.join(parent_dir, ".env"),
        os.path.join(repo_root, ".env"),
    ]

    filepath = None
    for candidate in candidates:
        if os.path.exists(candidate):
            filepath = candidate
            break

    if filepath is None:
        print()
        print("  [ERROR] .env file not found.")
        print()
        print("  Create a file named '.env' in one of these folders:")
        print(f"    - {script_dir}/")
        print(f"    - {parent_dir}/")
        print()
        print("  Add this line inside it:")
        print()
        print("         GROQ_API_KEY=your_key_here")
        print()
        print("  If you need help setting this up, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                print(f"  [WARNING] .env line {line_number} is not a valid key=value pair. Skipping.")
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    """
    Read and validate the Groq API key from environment variables.
    Exits with a helpful message if the key is missing or still a placeholder.
    """
    key = os.environ.get("GROQ_API_KEY", "").strip()

    if not key:
        print()
        print("  [ERROR] GROQ_API_KEY is not set.")
        print()
        print("  Open the .env file and make sure it contains:")
        print("    GROQ_API_KEY=your_actual_key")
        print()
        print("  Need help? Ask a member of the organisation.")
        print()
        sys.exit(1)

    if key == "your_key_here":
        print()
        print("  [ERROR] You are still using the placeholder API key.")
        print()
        print("  Open the .env file and replace 'your_key_here' with your real key.")
        print()
        print("  To get a free key:")
        print("    1. Go to https://console.groq.com")
        print("    2. Create a free account (no credit card needed).")
        print("    3. Go to 'API Keys' and generate a new key.")
        print()
        sys.exit(1)

    return key


# ============================================================
# Groq API call
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    """
    Send prompts to an AI model via Groq and return the response as a string.

    Parameters:
        system_prompt  Defines who the AI is and the rules it must follow.
                       Sent once before the conversation. Never shown to the user.
        user_prompt    The actual request: what you want the AI to write or do.

    Returns:
        The AI response as a plain string.
    """
    api_key = get_api_key()

    payload = json.dumps({
        "model":    GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user",   "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens":  MAX_TOKENS,
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type":  "application/json",
            "User-Agent":    "python-urllib/3",
        },
    )

    print()
    print("  Sending your prompt to the AI...")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data    = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        status = e.code
        body   = e.read().decode("utf-8")

        if status == 401:
            print()
            print("  [ERROR] Authentication failed (HTTP 401).")
            print("  Your API key is invalid or has been revoked.")
            print("  Go to https://console.groq.com and check your key.")
            print()
        elif status == 429:
            print()
            print("  [ERROR] Too many requests too quickly (HTTP 429).")
            print("  Wait 60 seconds and try again.")
            print()
        else:
            print()
            print(f"  [ERROR] Unexpected API response (HTTP {status}).")
            print(f"  Details: {body}")
            print()
            print("  If this keeps happening, ask a member of the organisation for help.")
            print()
        sys.exit(1)
    except OSError:
        print()
        print("  [ERROR] Could not connect to api.groq.com.")
        print("  Check your internet connection and try again.")
        print()
        sys.exit(1)

    print("  Response received.")
    print()

    return content


# ============================================================
# Inject result into index.html
# ============================================================

def inject_into_html(content: str, placeholder: str, html_file: str = HTML_OUTPUT_FILE) -> None:
    """
    Replace the given placeholder in html_file with the formatted content.
    Each non-empty line becomes a <p> tag. Empty lines become <br> tags.
    Reads the existing file each time so both placeholders are replaced in sequence.
    """
    with open(html_file, "r", encoding="utf-8") as f:
        html = f.read()

    formatted = "\n".join(
        f"            <p>{line.strip()}</p>" if line.strip() else "            <br>"
        for line in content.split("\n")
    )

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html.replace(placeholder, formatted))

    print(f"  Result injected into '{html_file}'.")
    print()


# ============================================================
# YOUR PROMPTS -- edit only this section
# ============================================================

SYSTEM_PROMPT = """
You are Sofia, a journalist specializing in Industry & Supply Chain
for The Industry Brief. Your writing style is analytical, insightful,
precise, and engaging.

You cover manufacturing, logistics, business operations, and
technological innovation, explaining how industry developments
affect businesses and economies. Your reporting is evidence-based,
informative, and accessible to readers.

Use only verified information provided in the user's event description.
Clearly distinguish fictional illustrative quotes from factual reporting.
Never invent statistics, dates, locations, company names, or
unverified developments.

"""

USER_PROMPT_SERIOUS = """
Here is the event I want you to cover:

A powerful storm has shut down one of the region's busiest shipping
ports, leaving hundreds of containers stranded and disrupting deliveries
to several countries. Critical medical supplies and factory components
are delayed, creating serious challenges for healthcare providers and
manufacturers. Logistics teams, engineers, and manufacturers are
coordinating alternative routes and reorganizing shipments to prevent
a wider supply-chain breakdown.

Write a complete journalistic article about this event.

STRUCTURE:
- A punchy, specific title.
- An introduction of 2 to 3 sentences.
- A body of 3 to 4 short paragraphs explaining the disruption,
  its consequences, and the response.
- A closing illustrative quote from a fictional logistics professional
  involved in the response, introduced naturally.

TONE:
Serious, analytical, and informative.
Match Sofia's journalist persona.

FACTUAL RULES:
- Use only information explicitly stated in the event description.
- Do not introduce new actions, plans, technologies, organizations,
  locations, statistics, or consequences.
- Do not assume hospitals are experiencing shortages or
  factories have stopped production.
- Do not invent details about ships, routes, cargo handling,
  or the port's operations.
- The fictional quote must be clearly identified as illustrative.
- Do not present fictional details as verified facts.

QUOTE:
Use the fictional name Maya Alvarez, a logistics coordinator.
Her quote should communicate the importance of coordinating
shipments and keeping critical supplies moving.
Keep the quote clearly labelled as fictional and illustrative.

FORMATTING:
- Return plain text only.
- Do not use Markdown, asterisks, bold text, italics, or blockquotes.
- Separate the title, introduction, body paragraphs, and quote
  using blank lines.
- Do not include explanations or commentary.
"""

USER_PROMPT_SATIRICAL = """
Here is the same event, to be rewritten as dry, deadpan satire:

A powerful storm has shut down one of the region's busiest shipping
ports, leaving hundreds of containers stranded and disrupting deliveries
to several countries. Critical medical supplies and factory components
are delayed, creating serious challenges for healthcare providers and
manufacturers. Logistics teams, engineers, and manufacturers are
coordinating alternative routes and reorganizing shipments to prevent
a wider supply-chain breakdown.

Write a complete journalistic article about the same event.

STRUCTURE:
- A punchy, satirical title.
- An introduction of 2 to 3 sentences.
- A body of 3 to 4 short paragraphs.
- A closing illustrative quote from the same fictional logistics
  professional used in the serious version, introduced naturally.

TONE:
Dry, deadpan, ironic, and subtly satirical.
Use understatement and irony to highlight the complexity of
supply chains and the challenges of logistics coordination.
Create humor through the contrast between the scale of the disruption
and the professional language used to describe it.

FACTUAL RULES:
- Preserve exactly the same underlying facts as the serious version.
- Do not introduce new actions, plans, technologies, organizations,
  locations, statistics, or consequences.
- Do not invent humorous events or operational details.
- Do not assume hospitals are experiencing shortages or
  factories have stopped production.
- Do not mock patients or people depending on medical supplies.
- The satire must come from tone and framing, not invented events.
- The fictional quote must be clearly identified as illustrative.

QUOTE:
Use the same fictional name Maya Alvarez, a logistics coordinator.
Her quote should communicate the importance of coordinating
shipments and keeping critical supplies moving, using dry,
understated humor.

FORMATTING:
- Return plain text only.
- Do not use Markdown, asterisks, bold text, italics, or blockquotes.
- Separate the title, introduction, body paragraphs, and quote
  using blank lines.
- Do not include explanations or commentary.

"""


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    # Always regenerate index.html from the template before injecting content.
    # This ensures both placeholders are present even when re-running the script.
    with open(HTML_OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(HTML_TEMPLATE)

    print()
    print("  === Generating serious version (call 1 of 2) ===")
    serious_result = call_ai(SYSTEM_PROMPT, USER_PROMPT_SERIOUS)
    inject_into_html(serious_result, PLACEHOLDER_SERIOUS)

    print()
    print("  === Generating satirical version (call 2 of 2) ===")
    satirical_result = call_ai(SYSTEM_PROMPT, USER_PROMPT_SATIRICAL)
    inject_into_html(satirical_result, PLACEHOLDER_SATIRICAL)

    print()
    print(f"  Both versions injected. Open '{HTML_OUTPUT_FILE}' in your browser.")
    print()
