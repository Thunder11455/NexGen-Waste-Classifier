import cv2
import torch
from transformers import CLIPProcessor, CLIPModel
import numpy as np
import pyttsx3
import time

class WasteClassifierApp:
    def __init__(self):
        # Device
        self.device = "cuda" if torch.cuda.is_available() else "cpu"

        # Load CLIP model
        self.model = CLIPModel.from_pretrained("openai/clip-vit-base-patch32").to(self.device)
        self.processor = CLIPProcessor.from_pretrained("openai/clip-vit-base-patch32")

        # Define custom labels
        self.labels = [
            "book", "wrist watch", "marker", "headphones",
            "plastic bottle", "paper", "banana", "mobile phone",
            "computer mouse", "wallet", "pen", "charger", "keyboard",
            "juice carton", "plastic cup", "wire", "human"
        ]

        # Map products to waste categories (standardized)
        self.product_to_waste = {
            "book": "Recyclable",
            "wrist watch": "E-Waste",
            "marker": "Non-Biodegradable",
            "headphones": "E-Waste",
            "plastic bottle": "Recyclable",
            "paper": "Recyclable",
            "banana": "Biodegradable",
            "mobile phone": "E-Waste",
            "computer mouse": "E-Waste",
            "wallet": "Recyclable",
            "pen": "Non-Biodegradable",
            "charger": "E-Waste",
            "keyboard": "E-Waste",
            "juice carton": "Recyclable",
            "plastic cup": "Non-Biodegradable",
            "wire": "E-Waste",
            "human": "Human"
        }

        # Voice engine
        self.tts = pyttsx3.init()
        self.tts.setProperty("rate", 160)
        self.tts.setProperty("volume", 1.0)

    def classify_clip(self, frame):
        """Classify an object using CLIP"""
        inputs = self.processor(
            text=self.labels,
            images=frame,
            return_tensors="pt",
            padding=True
        ).to(self.device)

        outputs = self.model(**inputs)
        probs = outputs.logits_per_image.softmax(dim=1).detach().cpu().numpy()[0]

        best_idx = int(np.argmax(probs))
        label = self.labels[best_idx]
        confidence = probs[best_idx] * 100
        category = self.product_to_waste.get(label, "Unknown")
        return label, confidence, category

    def speak(self, text):
        """General purpose speech"""
        self.tts.say(text)
        self.tts.runAndWait()

    def speak_result(self, label, category):
        """Voice feedback for classification"""
        text = f"Detected: {label}, Category: {category}"
        self.speak(text)

    def get_category_color(self, category):
        if category == "Biodegradable":
            return (0, 255, 0)  # Green
        elif category == "Recyclable":
            return (0, 255, 255)  # Yellow
        elif category == "Non-Biodegradable":
            return (0, 165, 255)  # Orange
        elif category == "E-Waste":
            return (255, 0, 0)  # Blue
        elif category == "Human":
            return (255, 0, 255)  # Pink for human
        return (200, 200, 200)  # Default gray

    def draw_instructions(self, frame):
        instructions = [
            ("Controls:", (255, 255, 0)),
            ("S - Capture & Classify", (0, 255, 0)),
            ("R - Reset or Refresh", (0, 165, 255)),
            ("Q - Quit", (0, 0, 255))
        ]
        x, y0, dy = 10, 30, 30
        for i, (text, color) in enumerate(instructions):
            y = y0 + i * dy
            cv2.putText(frame, text, (x, y),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.8, color, 2, cv2.LINE_AA)

    def draw_info_panel(self, frame, last_label, last_category, last_conf, last_time):
        overlay = frame.copy()
        cv2.rectangle(overlay, (0, 430), (480, 480), (0, 0, 0), -1)
        alpha = 0.5
        frame[430:480, 0:480] = cv2.addWeighted(
            overlay[430:480, 0:480], alpha,
            frame[430:480, 0:480], 1 - alpha, 0
        )

        if last_label:
            cv2.putText(frame, f"Detected: {last_label} ({last_conf:.1f}%)",
                        (10, 450), cv2.FONT_HERSHEY_SIMPLEX,
                        0.6, (0, 255, 255), 2)
            cv2.putText(frame, f"Category: {last_category}", (10, 470),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6,
                        self.get_category_color(last_category), 2)

        if last_time > 0:
            cv2.putText(frame, f"{last_time:.2f}s", (380, 470),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 2)

    def run(self):
        cap = cv2.VideoCapture(0)
        cv2.namedWindow("NexGen Waste Classifier Model", cv2.WINDOW_NORMAL)

        # 🔊 Speak startup instructions
        self.speak("Welcome to NexGen Waste Classifier Models. "
                   "Press S to capture and classify. "
                   "Press R to reset or refresh. "
                   "Press Q to quit.")

        last_label, last_category, last_conf, last_time = "", "", 0, 0

        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            frame = cv2.resize(frame, (480, 480))
            frame = cv2.flip(frame, 1)  # Mirror horizontally

            # UI
            self.draw_instructions(frame)
            self.draw_info_panel(frame, last_label, last_category, last_conf, last_time)

            cv2.imshow("NexGen Waste Classifier Model", frame)

            key = cv2.waitKey(1) & 0xFF

            if key == ord('q'):
                break
            elif key == ord('s'):  # Manual capture & classify
                start = time.time()
                label, conf, category = self.classify_clip(frame)
                elapsed = time.time() - start

                self.speak_result(label, category)
                last_label, last_category, last_conf, last_time = label, category, conf, elapsed

            elif key == ord('r'):  # Reset
                last_label, last_category, last_conf, last_time = "", "", 0, 0

        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    app = WasteClassifierApp()
    app.run()
