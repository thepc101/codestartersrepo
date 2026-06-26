"""
youtube_summarizer.py

Downloads the transcript of a YouTube video using `youtube-transcript-api` and
summarizes the content using the Google Gemini API (or OpenAI API).

Dependencies:
    pip install youtube-transcript-api google-generativeai python-dotenv
"""

import os
import re
from dotenv import load_dotenv

# Load API keys from environment
load_dotenv()


def extract_video_id(url: str) -> str:
    """
    Extracts the YouTube 11-character video ID from a variety of URL formats.
    """
    # Regex to handle regular watch links, share links, embed links, etc.
    pattern = r'(?:youtube\.com\/(?:[^\/]+\/.+\/|(?:v|e(?:mbed)?)\/|.*[?&]v=)|youtu\.be\/)([^"&?\/\s]{11})'
    match = re.search(pattern, url)
    if match:
        return match.group(1)
    else:
        raise ValueError("Could not extract a valid 11-character YouTube video ID from the provided URL.")


def get_youtube_transcript(video_id: str) -> str:
    """
    Fetches the transcript of a YouTube video using youtube-transcript-api.
    Returns a combined string of the transcript text.
    """
    try:
        from youtube_transcript_api import YouTubeTranscriptApi
    except ImportError:
        raise ImportError("Please install youtube-transcript-api: pip install youtube-transcript-api")

    try:
        print(f"Fetching transcript for video ID: {video_id}...")
        transcript_list = YouTubeTranscriptApi.get_transcript(video_id)
        
        # Combine list of transcript objects into a single block of text
        full_text = " ".join([entry['text'] for entry in transcript_list])
        return full_text
        
    except Exception as e:
        raise RuntimeError(
            f"Failed to fetch YouTube transcript. Verify that closed captions/transcripts "
            f"are enabled on this video. Error: {e}"
        )


def summarize_text_with_gemini(text: str) -> str:
    """
    Calls Google Gemini 1.5 Flash to summarize the provided transcript block.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY is missing from environment. Please define it in your .env file.")

    import google.generativeai as genai
    genai.configure(api_key=api_key)
    
    # 1.5 Flash has a massive 1 million token context window, perfect for long transcripts!
    model = genai.GenerativeModel("gemini-1.5-flash")
    
    system_instruction = (
        "You are an expert educational synthesizer. Read the provided video transcript and generate "
        "a comprehensive, highly readable Markdown summary. Structure the output as follows:\n"
        "1. Executive Summary: A concise paragraph outlining the video's core message.\n"
        "2. Key Takeaways: 4-6 bullet points summarizing main conceptual ideas.\n"
        "3. Detailed Section Breakdown: Logical headings corresponding to topics discussed, with summaries of each section.\n"
        "4. Actionable Advice / Conclusions: What can the viewer implement from this video."
    )
    
    prompt = f"Please summarize the following YouTube transcript:\n\n{text}"
    
    print("Calling Gemini model for summarization...")
    response = model.generate_content(
        prompt,
        generation_config={"temperature": 0.3},
        # We pass system instructions to configure behavior
        system_instruction=system_instruction
    )
    
    return response.text


def main():
    # Example video: "How Large Language Models Work"
    default_url = "https://www.youtube.com/watch?v=zjkBMFhNj_g"
    
    print("=== CodeStarters YouTube Video Summarizer ===")
    user_url = input(f"Enter YouTube URL (Press Enter for default: {default_url}): ").strip()
    
    url_to_use = user_url if user_url else default_url
    
    try:
        video_id = extract_video_id(url_to_use)
        transcript = get_youtube_transcript(video_id)
        
        # Clip transcript size if it's excessively large for demo purposes,
        # but Gemini 1.5 Flash easily supports up to ~700,000 words.
        print(f"Transcript fetched! (Characters count: {len(transcript)}). Generating summary...")
        
        summary = summarize_text_with_gemini(transcript)
        
        # Save output to a markdown file
        output_filename = f"summary_{video_id}.md"
        with open(output_filename, "w", encoding="utf-8") as f:
            f.write(summary)
            
        print("\n" + "="*50)
        print("📝 SUMMARY PREVIEW:")
        print("="*50)
        print(summary[:1000] + "\n... [Output truncated. Full summary saved!]")
        print("="*50)
        print(f"✅ Success! Full summary saved to: {output_filename}")
        
    except Exception as e:
        print(f"❌ Error encountered: {e}")


if __name__ == "__main__":
    main()
