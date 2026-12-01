import json
import os
import random

from requests import RequestException
from pathlib import Path
from dog_monitor import main as run_detector
from activity_agent import build_activity_handoff, choose_report_focus
from guidance_agent import write_owner_note

RECORDINGS = ("voice_1.m4a", "voice_2.m4a", "voice_3.m4a")


def play_calming_message(handoff):
    if handoff["status"] != "above_alert_threshold":
        print("No calming message played.")
        return

    filename = random.choice(RECORDINGS)
    recording = Path(__file__).resolve().parent / filename

    if not recording.is_file():
        raise SystemExit(f"Recording missing: {filename}")

    print(f"Selected recording: {filename}")
    os.startfile(str(recording))


if __name__ == "__main__":
    result = run_detector()
    if result is None:
        raise SystemExit(1)

    handoff = build_activity_handoff(result)
    print("\nActivity handoff:")
    print(json.dumps(handoff, indent=4))
    play_calming_message(handoff)

    try:
        focus = choose_report_focus(handoff)
        print(f"\nReport focus: {focus['focus']} ({focus['focus_source']})")

        report = write_owner_note(handoff, focus)
        print(f"Owner note: {report['note']}")
        if report["source_url"]:
            print(f"Background source: {report['source_url']}")
    except (RequestException, ValueError) as error:
        print(f"Owner note unavailable: {error}")