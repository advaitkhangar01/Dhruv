import asyncio
import os
import edge_tts

# Selection of deep, authoritative neural male voice
VOICE = "en-US-ChristopherNeural"
OUTPUT_FILE = r"d:\Dhruv\reel\dhruv_voiceover.mp3"

SCRIPT = """
Sit down. We need to talk.

My name is Dhruv.

And I’ve heard there’s a family looking for someone who knows how to handle pressure…
someone who understands people…
and most importantly—
someone who knows good ice cream.

Now, I could come here and give you the usual speech.

I’m passionate. I’m hardworking. I’m a team player.

But that’s not how the family does business.

We show. We don’t tell.

So let me make you an offer you can’t refuse.

Take one scoop of chocolate.
Add one scoop of coffee.
Then bring in a little salted caramel.

Chocolate gives you the power.
Coffee keeps you moving.
And salted caramel?

That’s the personality.

Together, they’re not just three flavors.

They’re a deal.

And me?

I’m not looking to walk into your brand just to be another face.

I want to bring energy.
Ideas.
And a whole lot of flavor.

So… you can give the scoop to somebody else.

Or…

you can make me part of the family.

I’ll bring the flavor. You bring the ice cream.

Welcome to the family.
"""

async def generate():
    print(f"Generating neural voiceover using voice: {VOICE}...")
    communicate = edge_tts.Communicate(SCRIPT, VOICE, rate="-8%", pitch="-6Hz")
    await communicate.save(OUTPUT_FILE)
    print(f"Voiceover generated successfully: {OUTPUT_FILE}")

if __name__ == "__main__":
    asyncio.run(generate())
