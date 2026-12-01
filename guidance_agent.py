import json

from guidance_tool import retrieve_guidance
from model_client import ask_model


def write_owner_note(handoff, report_focus):
    focus = report_focus["focus"]

    if focus == "limited_visibility":
        return {
            "note": "There were too few detections to measure Beau's movement.",
            "source_url": None,
        }

    guidance = retrieve_guidance("pacing")

    note = ask_model(
        #"Write one short sentence for Beau's owner. "
        #"Use the movement status as given. Treat the ASPCA passage as "
        #"background reference. State one thing the owner could look for "
        #"when reviewing the video. Only describe it as something to check. "
        #"Do not infer that Beau was pacing, anxious, or unwell.",
        "Write one short sentence for Beau's owner. "
        "Use the reference passage as background. "
        "Suggest checking this clip for repeated back-and-forth "
        "or circular movement. Phrase it as something to look for. "
        "Do not claim the video shows pacing or anxiety.",
        json.dumps({
            "report_focus": focus,
            "movement_status": handoff["status"],
            "reference_passage": guidance["passage"],
        }),
    )

    return {"note": note, "source_url": guidance["source_url"]}