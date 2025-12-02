# main.py

import os
from dotenv import load_dotenv

# Load environment variables first to ensure EURI_API_KEY is available
load_dotenv()

from agents.research_agent import research_topic
from agents.outline_agent import generate_outline
from agents.writer_agent import write_draft
from agents.editor_agent import edit_content
from agents.image_agent import generate_image
from utils.exporter import save_as_markdown, save_as_pdf

def main():
    print("🚀 Welcome to AgentX - AI-Powered Content Creator (Powered by Euri)")
    topic = input("🔍 Enter your content topic or brief: ")

    print("\n📚 Researching...")
    background = research_topic(topic)
    print(f"\n🔎 Background Info (First 200 chars):\n{background[:200]}...")

    print("\n🧠 Generating Outline...")
    outline = generate_outline(topic, background)
    print("\n📝 Content Outline Generated.")

    print("\n✍️ Writing First Draft...")
    draft = write_draft(topic, outline)
    print(f"\n📄 Draft Generated ({len(draft.split())} words).")

    print("\n🧹 Editing & Optimizing...")
    final_content = edit_content(draft)
    print("\n✅ Final Edited Content Generated.")

    print("\n🖼️ Generating Visual...")
    image_result = generate_image(topic)
    
    # Check if the result is a URL or the "Upgrade" message we added earlier
    if image_result.startswith("http"):
        print("\n🌄 Image URL:\n", image_result)
    else:
        print("\n⚠️ Image Status:\n", image_result)

    print("\n💾 Exporting Final Content...")
    try:
        md_path = save_as_markdown(final_content, topic)
        pdf_path = save_as_pdf(final_content, topic)

        print(f"\n📄 Markdown saved to: {md_path}")
        print(f"📄 PDF saved to: {pdf_path}")
    except Exception as e:
        print(f"\n❌ Export Warning: Could not save files. ({str(e)})")

if __name__ == "__main__":
    main()