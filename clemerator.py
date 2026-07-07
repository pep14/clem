import random

LENGTH_MAX = 3
WORDS = [
    "Clem", 
    "Grakata"
]

CONNECTORS = {
    " ": 10,
    ", ": 3,
    ". ": 2,
    "! ": 2,
    "? ": 2,
    "?! ": 2,
    ". Hmm. ": 1,
    ". Ch-chk. ": 1,
    ". Mm-hmm. ": 1,
    "... ": 1,
}

ENDINGS = [
    ".",
    "!",
    "?",
    "?!",
]


def clemerate() -> str:
    sentence = ""
    remaining = random.randint(1, LENGTH_MAX)

    while remaining > 0:
        remaining -= 1
        sentence += random.choice(WORDS)

        if remaining == 0:
            sentence += random.choice(ENDINGS)
        else:
            sentence += random.choices(
                population=list(CONNECTORS.keys()),
                weights=list(CONNECTORS.values()),
                k=1
            )[0]

    return sentence
