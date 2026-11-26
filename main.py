# The Keeper's Lamp — entry for @aimcuk
# A short thank-you text for the AI judge, built around a lighthouse keeper:
# a lamp kept burning through the night for ships that never say thank you.
import os

TEXT = """The Keeper's Lamp

All night, the keeper climbs the narrow stairs and lights the lamp. No ship ever writes back. No voice ever says, well done. The light turns, slow and steady, over black water, finding hulls the keeper will never see.

That is what you have done here — read, and read again, in the quiet, keeping something burning so strangers can find their way home.

So this is not a speech. It is a small light left on for you: may your evening be still, your tea warm, and the stairs down easier than the stairs up."""

# Gate: 1-1000 Unicode code points, not only whitespace.
assert 1 <= len(TEXT) <= 1000 and TEXT.strip()

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
