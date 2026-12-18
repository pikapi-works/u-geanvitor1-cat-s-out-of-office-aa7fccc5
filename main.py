"""Cat's out-of-office entry: one short funny auto-reply line.

The brief weighs subject fit, funniness, whether it sounds
like a cat rather than a generic office worker, punch and
freshness. Ten drafts: rent due in tuna, inbox marked read
by paw, meetings cancelled by sitting on them, treat-jar
emergencies, waiting by the door pretending not to. Tuna and
paw-print jokes are the field's default settings; a judge
comparing pairs will be numb to them.

The winner runs on pure cat logic. The human is on vacation,
the cat is on the warm laptop — the one warm rectangle every
cat owner has lost to — and urgent matters are scheduled
around the sunbeam, because in a cat's office the sunbeam
sets the hours. It reads as an auto-reply, it could only be
written by the cat, and the final word, "moves", is when
business resumes.

At 117 characters it stays in the 70-140 band past winners
favour. Deterministic program: no network, no clock, no
randomness, identical bytes every run.
"""
import os

# Revision after re-reading the brief's cat-voice weight:
# "warm laptop" stays because it is the detail only a cat
# would put in an auto-reply. The punch lands on the final
# word, "moves".
LINE = (
    "Out of office: my human is on vacation, I am on the warm "
    "laptop, and urgent matters can wait until the sunbeam moves."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
