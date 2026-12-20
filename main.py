"""One Line: The Funniest Excuse for Calling in Sick (max 160 chars).

Draft process (per tulisan-lucu.md): kill the first three ideas
(stomach flu / doctor said rest / migraine -- the generic excuses
hundreds of entries will use), generate 10+ candidates, then rank
them pairwise with the rubric (Surprise, Originality, Recognition,
Stakes, Delivery; 1-5 each, 25 max).

Candidates generated:
 1. My body filed a complaint, HR approved it, and now I am legally
    my own sick note.                       (21 -> clever, abstract)
 2. I woke up as the before photo in a flu-medicine ad, and the
    after is still loading.                 (19 -> visual, soft punch)
 3. My immune system unionized overnight and voted to strike.
                                            (21 -> personification+reversal)
 4. My thermometer texted my boss a photo of 103 and asked for
    hazard pay.                             (19 -> authority+money)
 5. Even my houseplants moved to the other room and left a tiny
    get-well card.                          (17 -> cute, no stakes)
 6. My cough has its own echo now, so legally that is two employees
    calling in sick.                        (18 -> wordplay, thin)
 7. My body updated overnight and the patch notes just say
    'known issues: everything.'             (19 -> clean, dev-niche)
 8. I sneezed so hard my smartwatch called my emergency contacts
    and my couch filed for custody.         (19 -> crowded, two jokes)
 9. I am so sick my cat, who ignores me professionally, brought me
    a dead mouse as medicine.               (20 -> visual, cat-joke field)
10. My fever dreams gave me a promotion, and waking up feels like
    a demotion.                             (17 -> neat, low stakes)
11. I called my doctor, she heard one cough and promoted it to a
    full orchestra.                         (16 -> doctor cliche)
12. I am contagious enough that my Wi-Fi renamed itself
    'Do Not Connect.'                       (17 -> tech gag, familiar)

Pairwise finals: #3 beats #9 (sharper conceptual snap, punch word
lands last, stakes borne by the speaker whose own body is striking
against him), #3 beats #7 (universal workplace logic vs dev niche),
#3 beats #1 (concrete action vs abstract legalism). Winner: #3,
polished so it opens as an unmistakable sick-day call-in and stacks
a second beat (the unanimous vote) before the final punch word.
"""

import os

# Polish pass: "held a vote / officially" was dead weight. "Voted
# unanimously" is the escalation beat (every cell agreed), it is
# shorter, and it leaves the single hardest word -- "strike" -- last.
ENTRY = (
    "Can't come in today: my immune system unionized overnight, "
    "voted unanimously, and is now on strike."
)


def main() -> None:
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
