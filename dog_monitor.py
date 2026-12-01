# Dog Movement Monitor
# ECE 5540 - AI Architecture
#
# This prototype detects a dog in a video, tracks its position,
# measures movement, and logs the results.

import cv2
import json
import logging
import sys
import time
from pathlib import Path
from ultralytics import YOLO


# Set up logging so we can see what happens during each run.
logging.basicConfig(
    filename="dog_monitor.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def validate_video(video_path):
    """Check that the video exists and can be opened."""

    video_path = Path(video_path)

    if not video_path.exists():
        raise FileNotFoundError(f"Video not found: {video_path}")

    if video_path.suffix.lower() not in [".mp4", ".avi", ".mov", ".mkv"]:
        raise ValueError("Unsupported video format.")

    video = cv2.VideoCapture(str(video_path))

    if not video.isOpened():
        raise ValueError("Video exists but could not be opened.")

    video.release()
    return str(video_path)


def play_audio_alert():
    """Tool call: simulate playing the owner's recorded message."""

    print("\n[AUDIO TOOL] Movement alert triggered!")
    print("[AUDIO TOOL] Owner's recorded message would play here.")

    logging.info("Audio alert tool called.")


def main():
    start_time = time.time()

    # Get the video filename from the command line.
    if len(sys.argv) != 2:
        print("Usage: python dog_monitor.py <video_filename>")
        return

    video_path = sys.argv[1]

    try:
        print("Stage 1: Validating video...")
        video_path = validate_video(video_path)
        logging.info("Validation passed. Input: %s", video_path)

    except (FileNotFoundError, ValueError) as error:
        logging.error("Validation failed: %s", error)
        print(f"Input error: {error}")
        return

    # Load the pretrained AI model.
    print("Stage 2: Loading AI model...")
    model = YOLO("yolo11n.pt")
    logging.info("Model loaded: YOLO11n")

    # Open the video for processing.
    video = cv2.VideoCapture(video_path)

    previous_position = None
    total_frames = 0
    dog_detections = 0
    movement_total = 0.0

    # Process every second frame to keep the prototype simple.
    print("Stage 3: Detecting dog movement...")

    while True:
        success, frame = video.read()

        if not success:
            break

        total_frames += 1

        if total_frames % 2 != 0:
            continue

        # Run AI inference on the current frame.
        results = model.predict(frame, verbose=False)

        for result in results:
            for box in result.boxes:

                # COCO class 16 is dog.
                if int(box.cls[0]) != 16:
                    continue

                dog_detections += 1

                # Calculate the center of the dog's bounding box.
                x1, y1, x2, y2 = box.xyxy[0].tolist()
                current_position = (
                    (x1 + x2) / 2,
                    (y1 + y2) / 2
                )

                # Measure movement between consecutive detections.
                if previous_position is not None:
                    dx = current_position[0] - previous_position[0]
                    dy = current_position[1] - previous_position[1]

                    movement = (dx**2 + dy**2) ** 0.5
                    movement_total += movement

                previous_position = current_position

    video.release()

    # Stage 4: Postprocess the results.
    average_movement = (
        movement_total / max(dog_detections - 1, 1)
    )

    # This is a demonstration threshold, not a validated anxiety threshold.
    movement_threshold = 30.0 #15.0 was the initial setting
    alert_triggered = average_movement > movement_threshold

    output = {
        "video": Path(video_path).name,
        "frames_processed": total_frames,
        "dog_detections": dog_detections,
        "average_movement_pixels": round(average_movement, 2),
        "activity_alert": alert_triggered
    }

    print("\nStage 4: Results")
    print(json.dumps(output, indent=4))


    # Log run information.
    elapsed_time = time.time() - start_time

    logging.info(
        "Run complete | input_size_bytes=%s | frames=%s | "
        "detections=%s | movement=%.2f | elapsed_seconds=%.2f | output=%s",
        Path(video_path).stat().st_size,
        total_frames,
        dog_detections,
        average_movement,
        elapsed_time,
        json.dumps(output)
    )

    print(f"\nTotal runtime: {elapsed_time:.2f} seconds")
    print("Log saved to dog_monitor.log")
    return output

if __name__ == "__main__":
    main()