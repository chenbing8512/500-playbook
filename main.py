#!/usr/bin/env python3
"""The 72-Hour Zero-Capital $500 Playbook - make.fun bounty entry.

The program writes one short, step-by-step playbook to
/output/entry.txt: how a solo developer with $0 upfront capital uses
an AI coding assistant to earn a first $500 in 72 hours, naming the
platform, the buyer, the price and the outreach script at every step.
At most 1000 characters. The playbook is a constant in this file: no
input is read, no network is used, and every run writes the same
text, byte for byte.
"""

import os

TEXT = (
    "Hour 0-4: pick one painful, billable task: Shopify store owners "
    "losing sales to slow product pages. Hour 4-12: build a one-page "
    "speed-fix service with your AI assistant: audit, fix images and "
    "apps, show before/after Lighthouse scores. Price: $250 flat, paid "
    "on delivery. Hour 12-24: list it on Fiverr and Upwork as 'Shopify "
    "speed fix in 24 hours', and DM 30 store owners on X whose sites "
    "score under 50: 'I sped up a store like yours from 41 to 92, want "
    "the same for $250, pay only if faster?' Hour 24-72: deliver two "
    "fixes at $250 each, ask each buyer for a review and a referral, "
    "and re-list with proof. No blog, no audience, no course: two "
    "buyers, two deliveries, $500."
)


def main():
    # Gate: one text, 1-1000 characters.
    assert 1 <= len(TEXT) <= 1000, "playbook must be 1-1000 characters"
    assert TEXT == TEXT.strip(), "playbook must not have surrounding whitespace"
    assert "$250" in TEXT and "$500" in TEXT, "playbook must name the price and the goal"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
