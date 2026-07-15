from app.services.vision.obstacle_detection import navigator

tests = [

    # 1. No objects
    [],

    # 2. Person directly ahead
    [
        {
            "label": "person",
            "position": "center",
            "distance": "very close"
        }
    ],

    # 3. Chair ahead
    [
        {
            "label": "chair",
            "position": "center",
            "distance": "close"
        }
    ],

    # 4. Chair on left
    [
        {
            "label": "chair",
            "position": "left",
            "distance": "close"
        }
    ],

    # 5. Cup on right
    [
        {
            "label": "cup",
            "position": "right",
            "distance": "far"
        }
    ],

    # 6. Person ahead + Chair left
    [
        {
            "label": "person",
            "position": "center",
            "distance": "very close"
        },
        {
            "label": "chair",
            "position": "left",
            "distance": "close"
        }
    ],

    # 7. Car ahead + Chair left + Person right
    [
        {
            "label": "car",
            "position": "center",
            "distance": "very close"
        },
        {
            "label": "chair",
            "position": "left",
            "distance": "close"
        },
        {
            "label": "person",
            "position": "right",
            "distance": "close"
        }
    ],

    # 8. Left and right only
    [
        {
            "label": "chair",
            "position": "left",
            "distance": "far"
        },
        {
            "label": "cup",
            "position": "right",
            "distance": "far"
        }
    ],
]

for i, detections in enumerate(tests, start=1):
    print("=" * 60)
    print(f"Test {i}")
    print("Input:", detections)
    print("Output:", navigator.analyze(detections))