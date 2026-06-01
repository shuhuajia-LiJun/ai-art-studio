#!/usr/bin/env python3
"""
AI Art Studio — Directory Submission Assistant
Helps automate submission to free AI tool directories
"""

import webbrowser
import subdetector
import sys
import time

DIRECTORIES = [
    {
        "name": "Futurepedia",
        "url": "https://www.futurepedia.io/submit-tool",
        "note": "Fill in: AI Art Studio, https://qybai.coze.site, Free AI image generator"
    },
    {
        "name": "EasyWithAI",
        "url": "https://easywithai.com/submit-ai-tool/",
        "note": "Submit with name, URL, description"
    },
    {
        "name": "AI Tool Hunt",
        "url": "https://aitoolhunt.com/submit",
        "note": "Submit as Free AI Image Generator"
    },
    {
        "name": "There's An AI For That",
        "url": "https://theresanaiforthat.com/submit/",
        "note": "Add tool listing"
    },
    {
        "name": "Toolpilot",
        "url": "https://www.toolpilot.ai/submit-tool",
        "note": "Free submission"
    },
    {
        "name": "AI Tool Board",
        "url": "https://aitoolboard.com/submit-tool",
        "note": "Free listing"
    },
]

# Tool description template
DESCRIPTION = (
    "AI Art Studio is a completely free online AI image generator. "
    "No sign-up required, no watermarks, no hidden limits. "
    "Just describe what you want and generate stunning images instantly. "
    "Works in any browser on desktop and mobile."
)

def open_submissions():
    """Open all directory submission pages in browser tabs"""
    print(f"🚀 Opening {len(DIRECTORIES)} directory submission pages...")
    print(f"\n📝 Use this description:\n{DESCRIPTION}\n")
    print("🔗 Site URL: https://qybai.coze.site\n")
    
    for i, directory in enumerate(DIRECTORIES):
        print(f"[{i+1}/{len(DIRECTORIES)}] Opening {directory['name']}...")
        webbrowser.open(directory['url'])
        time.sleep(1)
    
    print("\n✅ All pages opened! Fill in the details manually for each.")

def print_guide():
    """Print submission guide"""
    print("=" * 60)
    print("🎨 AI Art Studio — Directory Submission Guide")
    print("=" * 60)
    print(f"\n📌 Site: https://qybai.coze.site")
    print(f"📌 Name: AI Art Studio")
    print(f"📌 Description: {DESCRIPTION}")
    print(f"📌 Category: AI / Image Generation / Creative Tools")
    print(f"📌 Tags: ai image generator, free ai art, text to image\n")
    print("Submit to the following directories:\n")
    
    for i, directory in enumerate(DIRECTORIES):
        print(f"  {i+1}. {directory['name']}")
        print(f"     URL: {directory['url']}")
        print(f"     {directory['note']}\n")

def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--open":
        open_submissions()
    else:
        print_guide()
        print("\n💡 Run with --open to auto-open submission pages in your browser")

if __name__ == "__main__":
    main()
