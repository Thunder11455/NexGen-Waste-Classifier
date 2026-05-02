
*******ABOUT THE NEXGEN CLASSIFIER*******

NexGen Waste Classifier (CLIP + OpenCV)
An AI-powered real-time object classification system that detects everyday items
using OpenAI CLIP model and categorizes them into Waste Management classes such 
as Recyclable, E-Waste, Biodegradable, and Non-Biodegradable. It also provides 
voice feedback using text-to-speech (TTS).


Tech Stack
-> Python 3.8+
-> PyTorch
-> OpenAI CLIP (transformers)
-> OpenCV
-> NumPy
-> pyttsx3 (Text-to-Speech)

//INSTRUCTION TO USE THE NEXGEN WASTE CLASSIFIER 

Che


NexGen-Waste-Classifier/
│
├── tetra.py              # Main application file
├── README.md             # Project documentation
└── requirements.txt      # Dependencies (optional)

#Installation PART 

1. Clone the Repository

git clone https://github.com/your-username/NexGen-Waste-Classifier.git
cd NexGen-Waste-Classifier

2. Create Virtual Environment 

python -m venv venv
venv\Scripts\activate   # Windows
# source venv/bin/activate  # Mac/Linux

3. Install Dependencies

pip install torch torchvision
pip install transformers
pip install opencv-python
pip install numpy
pip install pyttsx3

4. Run the project 

python tetra.py

# CONTROLS OF THE USER INTERFACE

| Key | Action                          |
| --- | ------------------------------- |
| `S` | Capture frame & classify object |
| `R` | Reset last detection            |
| `Q` | Quit application                |


# Waste Classification Mapping 

| Item           | Category          |
| -------------- | ----------------- |
| Plastic bottle | Recyclable        |
| Banana         | Biodegradable     |
| Mobile phone   | E-Waste           |
| Pen            | Non-Biodegradable |
| Book           | Recyclable        |


Important Note *** :

-> Requires webcam access
-> First run may take time (model download ~500MB)
-> Works better with clear lighting conditions
