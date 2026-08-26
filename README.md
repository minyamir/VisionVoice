<<<<<<< HEAD
.\venv\Scripts\Activate.ps1      

What happened during training?
1. YOLO downloaded a classification model

You saw:

Downloading yolo11n-cls.pt

This is the base AI model.

It is not object detection. It is image classification.

Meaning:

Input:

(image of money)

Output:

class name
confidence


dataset/
└── currency/
    ├── birr_10/
    │   ├── 001.jpg
    │   ├── 002.jpg
    │   ├── 003.jpg
    │   ├── ...
    │   └── 150.jpg
    │
    ├── birr_50/
    │   ├── 001.jpg
    │   ├── ...
    │   └── 150.jpg
    │
    ├── birr_100/
    │   ├── ...
    │   └── 150.jpg
    │
    └── birr_200/
        ├── ...
        └── 150.jpg  After collecting the images

Run your training script again:

python train_currency.py

The model will learn from all the new images.

Then test it

Run:

python test_currency_detection.py

Point your camera at a real banknote.


######### 

Add a confidence filter + sentence cleanup

Right now OCR may produce:

Practical Englist Grommar
BOY
4

The voice assistant should not read every bad detection.

We will improve:

OCR Result
     ↓
Remove low confidence text
     ↓
Remove repeated text
     ↓
Clean sentence
     ↓
Speak

Example:

Camera sees:

A Practical English Grammar
Fourth Edition

AI says:

🔊 "A Practical English Grammar Fourth Edition"
The goal is to stop the AI from speaking garbage like:

BOY
bOr
4
Grommar

and make it speak only useful text.

We will add a text processing layer:

EasyOCR
    ↓
Raw OCR Results
    ↓
Confidence Filter
    ↓
Duplicate Filter
    ↓
Text Cleaner
    ↓
Voice Output
Step 1: Create text cleaner service

Create:

app/services/vision/text_processor.py




─ text_memory.py 
Add speech memory + cooldown

Example:

Camera sees:

Oxford Dictionary of English

AI says:

🔊 "Oxford Dictionary of English"

For the next 10 seconds:

Do not repeat.

Next upgrade:

Create:

app/
 └── services/
      └── vision/
          └── text_memory.py

Purpose:

OCR Result
     |
     ↓
Is this already spoken?
     |
     ├── Yes → ignore
     |
     └── No → speak

Then the behavior becomes:

Before:

Oxford Dictionary of English
(speak)

Oxford Dictionary of English
(speak)

Oxford Dictionary of English
(speak)

After:

Oxford Dictionary of English
(speak)

(wait)

(wait)

(no repeat)

After that, OCR module is strong enough.

Then roadmap:

✅ YOLO Object Detection
✅ Currency Recognition
✅ OCR Text Reading
✅ OCR Voice Output
➡ OCR Speech Memory
➡ Face Recognition
➡ Full AI Agent Decision Layer
➡ FastAPI Backend
=======
Vision-Voice AI for person with disability
>>>>>>> dc941cbaf5ffc1176ce5f471d94d3247a05d48e6
