from ultralytics import YOLO

# Load detection model
model = YOLO("models/detects_best.pt")

def detect_skin_problem(image_path):
    """
    Takes an image path
    Returns detected skin problem as text
    """

    results = model(image_path, conf=0.25)

    # If nothing detected
    if len(results[0].boxes) == 0:
        return "unknown"

    # Take the first detected object
    box = results[0].boxes[0]

    # Get class id
    class_id = int(box.cls[0])

    # Get class name
    problem = model.names[class_id]

    return problem


# OPTIONAL: test detection visually
if __name__ == "__main__":
    image = "test2.jpg"

    results = model(image, conf=0.25)
    results[0].show()  # show bounding boxes

    detected_problem = detect_skin_problem(image)
    print("Detected Skin Problem:", detected_problem)
