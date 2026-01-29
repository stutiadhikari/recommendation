from ultralytics import YOLO

# Load classification model
model = YOLO("models/classify_best.pt")

def classify_skin_type(image_path):
    """
    Takes an image path as input
    Returns skin type as text: oily / dry / normal
    """

    results = model(image_path)

    # YOLO classification result
    probs = results[0].probs

    if probs is None:
        return "unknown"

    # Get top predicted class index
    class_id = int(probs.top1)

    # Get class name using model labels
    skin_type = model.names[class_id]

    return skin_type


# OPTIONAL: run this file directly to test
if __name__ == "__main__":
    test_image = "test.jpg"
    result = classify_skin_type(test_image)
    print("Predicted Skin Type:", result)
