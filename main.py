"""Entry for Cold Email Formula Any Sales Team Can Send on make.fun."""
import os

ENTRY = """Subject: [FirstName], quick idea for [Company]

Hi [FirstName],

Most teams at [Company]'s stage lose leads in the gap between first reply and booked meeting - not from lack of interest, but slow follow-up.

We help sales teams close that gap with same-day, personalized follow-up that sounds human, not automated.

Worth a 15-minute look at how it would work for [Company] this week?

P.S. No pitch deck - I will bring one example using your process."""

def main():
    assert 1 <= len(ENTRY) <= 1200, "entry must be 1-1200 characters"
    subject = ENTRY.splitlines()[0].removeprefix("Subject: ")
    assert len(subject.split()) <= 6, "subject line must be at most 6 words"
    body_words = len(ENTRY.split(":", 1)[1].split())
    assert body_words <= 75, "template must be at most 75 words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
