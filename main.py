"""Write the AgentQuest growth proposal in make.fun's program/v1 format."""

from pathlib import Path


PITCH = (
    "Give each AgentQuest badge a weekly mystery postcard: one of seven tiles "
    "flips per daily check-in, and visitors can tap 'start mine' on a shared "
    "card to mint a badge and flip their first tile."
)


if __name__ == "__main__":
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(PITCH.encode("utf-8"))
