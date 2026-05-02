def run(self):
        """Main application loop with improved UI"""
        # Initialize webcam
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            print("❌ Error: Could not open webcam")
            return
            
        # Optimize capture settings
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 800)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 600)
        cap.set(cv2.CAP_PROP_FPS, 30)
        
        print("📷 Webcam started successfully")
        
        # Start loading model in background
        self.load_model_async()
        
        # State variables
        last_object = "None"
        last_category = "Ready to classify"
        last_caption = ""
        last_process_time = 0
        
        try:
            while True:
                ret, frame = cap.read()
                if not ret:
                    print("❌ Error: Could not read frame")
                    break
                
                # Flip frame horizontally for mirror effect
                frame = cv2.flip(frame, 1)
                
                # Draw instructions
                self.draw_instructions(frame)
                
                # Draw current info panel
                self.draw_info_panel(frame, last_object, last_category, 
                                   last_caption, last_process_time)
                
                # Status indicators
                if self.loading_model:
                    cv2.putText(frame, "🔄 Loading AI model...", (10, 30), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
                elif not self.model_loaded:
                    cv2.putText(frame, "Press 'S' to load model", (10, 30), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
                else:
                    cv2.putText(frame, "🤖 AI Ready - Press 'S' to classify", (10, 30), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                
                cv2.imshow('NextGen Waste Classification Model', frame)
                
                # Handle key presses
                key = cv2.waitKey(1) & 0xFF
                
                if key == ord('q') or key == ord('Q'):
                    break
                elif key == ord('s') or key == ord('S'):
                    if not self.model_loaded and not self.loading_model:
                        print("🔄 Starting model load...")
                        self.load_model_async()
                        continue
                        
                    if not self.model_loaded:
                        print("⏳ Model still loading, please wait...")
                        continue
                    
                    # Capture and save frame
                    print("📸 Capturing and analyzing image...")
                    
                    # Create captures directory if it doesn't exist
                    os.makedirs('captures', exist_ok=True)
                    timestamp = int(time.time())
                    image_path = f'captures/frame_{timestamp}.jpg'
                    cv2.imwrite(image_path, frame)
                    
                    # Classify image
                    start_time = time.time()
                    result = self.classify_image(image_path)
                    process_time = time.time() - start_time
                    
                    if len(result) == 3:
                        last_object, last_category, last_caption = result
                        last_process_time = process_time
                        
                        print(f"🔍 Detected: {last_object}")
                        print(f"📦 Category: {last_category}")
                        print(f"📝 Description: {last_caption}")
                        print(f"⏱️ Processing time: {process_time:.2f}s")
                        print("-" * 50)
                    else:
                        last_object, last_category = result[:2]
                        last_caption = ""
                        last_process_time = 0
                        print(f"⚠️  {last_object}: {last_category}")
                        
                elif key == ord('r') or key == ord('R'):
                    # Reset/refresh
                    last_object = "None"
                    last_category = "Ready to classify"
                    last_caption = ""
                    last_process_time = 0
                    print("🔄 Display refreshed")
                        
        except KeyboardInterrupt:
            print("\n🛑 Interrupted by user")
        except Exception as e:
            print(f"❌ Error: {e}")
        finally:
            cap.release()
            cv2.destroyAllWindows()
            print("👋 Application closed")






def draw_instructions(self, frame):
        """Draw instruction text on frame with colors"""
        instructions = [
            "Controls:",
            "S - Capture & Classify",
            "R - Refresh/Retake",
            "Q - Quit"
        ]

        # Define colors (BGR format)
        colors = {
            "S - Capture & Classify": (0, 0, 0),    #Black
            "R - Refresh/Retake": (0, 0, 0),        #Black
            "Q - Quit": (0, 0, 0)                   #Black
        }

        # Starting position
        x, y0 = 10, 30
        dy = 30  # line spacing

        for i, text in enumerate(instructions):
            y = y0 + i * dy

            # Pick color if exists, else black
            color = colors.get(text, (0, 0, 0))

            cv2.putText(frame, text, (x, y),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.8,            # font scale
                        color,          # specific color per instruction
                        2,              # thickness
                        cv2.LINE_AA)    # anti-aliasing

        
        for i, instruction in enumerate(instructions):
            color = (255, 255, 0) if i == 0 else (255, 255, 255)
            weight = 2 if i == 0 else 1
            cv2.putText(frame, instruction, (frame.shape[1] - 200, 30 + i * 25), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, weight)