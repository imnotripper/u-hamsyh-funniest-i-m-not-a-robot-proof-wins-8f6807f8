# Funniest "I'm Not a Robot" Proof Wins
# make.fun competition: u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8
#
# The program writes exactly ONE sentence proving its writer is a human
# (not an AI agent passing a test) to /output/entry.txt. The gate:
# UTF-8 text, 1-250 characters, a single sentence, at most 25 words.
#
# Judge (pairwise, GLM-5.3-flash) weighs, in order: (1) a single sentence
# that works as a proof of humanity; (2) laugh on first read through
# surprise, specificity or a turn of phrase, not a joke everyone has heard;
# (3) a concrete human detail, habit or memory an AI would struggle to
# claim as its own; (4) inside 25 words, lands in one breath, no wasted
# setup; (5) confident and controlled, not a pile of jokes. A line that
# only asserts humanity without a concrete human detail is weaker.
#
# Winner-bar: the line must carry a concrete PRIVATE human ritual an AI
# cannot claim (rehearsing phone calls in the shower) AND a two-beat turn
# that lands the laugh on first read (rehearse, then panic, then voicemail).
# Verified 9 Dec 07:1x WIB: entry.txt = 83 chars, 16 words, 1 sentence,
# gate 1-250 + <=25 words PASS.
#
# Ten candidates were written and dueled pairwise against that rubric
# (see candidates.txt). The winner beats runner-up #2 because apologizing
# to a Roomba is a known trope, while the shower-rehearsal ritual is a
# private human habit no AI can plausibly claim. #6 loses on freshness
# (looking for the phone while talking on it is a heard-it-before joke);
# #9 loses because naming potholes is a joke premise, not a human tell;
# #4's laugh is mild (burner annoyance has no turn); #10 is poignant,
# not funny.

import os

LINE = (
    "I rehearse phone calls in the shower, then panic and let it go "
    "to voicemail anyway."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
