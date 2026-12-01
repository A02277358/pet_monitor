import json

from model_client import ask_model

def build_activity_handoff(result):
    detections = result["dog_detections"]
    movement = result["average_movement_pixels"]

    if detections < 2:
        status = "insufficient_evidence"
        confidence = "LOW"
        movement = None
    else:
        status = (
            "above_alert_threshold"
            if result["activity_alert"]
            else "at_or_below_alert_threshold"
        )
        confidence = "ENOUGH_TO_COMPARE"

    return {
        "status": status,
        "confidence": confidence,
        "dog_detections": detections,
        "average_movement_pixels": movement,
    }

def choose_report_focus(handoff):
    expected_focus = {
        "above_alert_threshold": "movement_alert",
        "at_or_below_alert_threshold": "movement_summary",
        "insufficient_evidence": "limited_visibility",
    }[handoff["status"]]

    reply = ask_model(
        "Choose one report focus based on the status field. "
        "For above_alert_threshold, return movement_alert. "
        "For at_or_below_alert_threshold, return movement_summary. "
        "For insufficient_evidence, return limited_visibility. "
        "Return only the label.",
        json.dumps(handoff),
    )

    if reply == expected_focus:
        return {"focus": reply, "focus_source": "model"}

    return {"focus": expected_focus, "focus_source": "rule_fallback"}