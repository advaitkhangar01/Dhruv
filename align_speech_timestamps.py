import asyncio
import json
import edge_tts

VOICE = "en-US-ChristopherNeural"
OUTPUT_MP3 = r"d:\Dhruv\reel\dhruv_voiceover.mp3"
OUTPUT_JSON = r"d:\Dhruv\reel\exact_timestamps.json"

# List of exact phrase lines to generate and measure
PHRASES = [
  {"id": 1, "text": "“Sit down. We need to talk.”", "shot": 1, "pos": "pos-bottom", "eyebrow": True},
  {"id": 2, "text": "My name is Dhruv.", "shot": 1, "pos": "pos-bottom", "eyebrow": True},
  {"id": 3, "text": "And I’ve heard there’s a family looking for someone who knows how to handle pressure…", "shot": 2, "pos": "pos-bottom", "eyebrow": False},
  {"id": 4, "text": "someone who understands people…", "shot": 2, "pos": "pos-bottom", "eyebrow": False},
  {"id": 5, "text": "and most importantly—", "shot": 2, "pos": "pos-bottom", "eyebrow": False},
  {"id": 6, "text": "someone who knows good ice cream.", "shot": 2, "pos": "pos-bottom", "eyebrow": False, "highlight": True},
  {"id": 7, "text": "Now, I could come here and give you the usual speech.", "shot": 3, "pos": "pos-bottom", "eyebrow": False},
  {"id": 8, "text": "“I’m passionate. I’m hardworking. I’m a team player.”", "shot": 3, "pos": "pos-bottom", "eyebrow": False},
  {"id": 9, "text": "But that’s not how the family does business. We show. We don’t tell.", "shot": 3, "pos": "pos-bottom", "class": "hero-serve", "eyebrow": False},
  {"id": 10, "text": "So let me make you an offer you can’t refuse.", "shot": 4, "pos": "pos-bottom", "eyebrow": False},
  {"id": 11, "text": "Take one scoop of chocolate. Add one scoop of coffee. Then bring in a little salted caramel.", "shot": 4, "pos": "pos-gesture-area", "eyebrow": False},
  {"id": 12, "text": "Chocolate gives you the power. Coffee keeps you moving.", "shot": 4, "pos": "pos-gesture-area", "eyebrow": False},
  {"id": 13, "text": "And salted caramel? That’s the personality.", "shot": 4, "pos": "pos-gesture-area", "eyebrow": False, "hero_loyalty": True},
  {"id": 14, "text": "Together, they’re not just three flavors. They’re a deal.", "shot": 4, "pos": "pos-bottom", "eyebrow": False},
  {"id": 15, "text": "And me? I’m not looking to walk into your brand just to be another face.", "shot": 5, "pos": "pos-bottom", "eyebrow": False},
  {"id": 16, "text": "I want to bring energy. Ideas. And a whole lot of flavor.", "shot": 5, "pos": "pos-bottom", "eyebrow": False},
  {"id": 17, "text": "So… you can give the scoop to somebody else. Or… you can make me part of the family.", "shot": 5, "pos": "pos-bottom", "eyebrow": False},
  {"id": 18, "text": "I’ll bring the flavor. You bring the ice cream.", "shot": 5, "pos": "pos-bottom", "eyebrow": False},
  {"id": 19, "text": "“Welcome to the family.”", "shot": 5, "pos": "pos-center-bottom", "class": "hero-deal", "eyebrow": False}
]

async def generate_aligned():
    submaker = edge_tts.SubMaker()
    
    full_text = " ".join([p["text"].replace("“", "").replace("”", "") for p in PHRASES])
    
    communicate = edge_tts.Communicate(full_text, VOICE, rate="-5%", pitch="-6Hz")
    
    with open(OUTPUT_MP3, "wb") as file:
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                file.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                submaker.feed(chunk)
                
    print("Audio written successfully.")
    
    # Extract cues
    cues = submaker.cues
    print(f"Total Cues: {len(cues)}")
    
    # Process cues into sentence / phrase boundaries
    phrase_events = []
    
    # Map cues to our phrases based on word matching
    current_cue_idx = 0
    for phrase in PHRASES:
        p_text = phrase["text"].replace("“", "").replace("”", "")
        p_words = p_text.split()
        num_words = len(p_words)
        
        if current_cue_idx < len(cues):
            start_sec = cues[current_cue_idx].start.total_seconds()
            end_idx = min(current_cue_idx + num_words - 1, len(cues) - 1)
            end_sec = cues[end_idx].end.total_seconds() + 0.5 # hold slightly
            current_cue_idx = end_idx + 1
        else:
            start_sec = 0
            end_sec = 0
            
        phrase_events.append({
            "start": round(start_sec, 2),
            "end": round(end_sec, 2),
            "text": phrase["text"],
            "pos": phrase.get("pos", "pos-bottom"),
            "class": phrase.get("class", ""),
            "eyebrow": phrase.get("eyebrow", False)
        })

    with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
        json.dump(phrase_events, f, indent=2)

    print("Aligned JSON saved successfully!")
    print(json.dumps(phrase_events, indent=2))

if __name__ == "__main__":
    asyncio.run(generate_aligned())
