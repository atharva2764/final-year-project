import cv2
import pandas as pd 
from datetime import datetime
import os
import numpy as np

# Get the directory where this script is located
script_dir = os.path.dirname(os.path.abspath(__file__))

# Directory containing known face images (relative to script directory)
known_faces_dir = os.path.join(script_dir, 'know_faces')

# Ensure known_faces_dir is a string
if not isinstance(known_faces_dir, str):
    known_faces_dir = str(known_faces_dir)

# Load OpenCV's pre-trained face detection model
try:
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    if face_cascade.empty():
        raise Exception("Failed to load face cascade classifier")
except Exception as e:
    print(f"Error loading face detection model: {e}")
    exit(1)

# Load known faces using OpenCV
known_faces = []
known_names = []

# Check if the directory exists, create it if it doesn't
try:
    if not os.path.exists(known_faces_dir):
        print(f"Directory '{known_faces_dir}' not found. Creating it...")
        os.makedirs(known_faces_dir, exist_ok=True)
        print(f"✓ Directory '{known_faces_dir}' created successfully.")
        print(f"\nPlease add student photos (jpg, jpeg, or png format) to the '{known_faces_dir}' directory.")
        print("Then run the program again.")
        exit(0)
except (TypeError, OSError) as e:
    print(f"Error with directory '{known_faces_dir}': {e}")
    print(f"known_faces_dir type: {type(known_faces_dir)}, value: {known_faces_dir}")
    exit(1)

# Check if directory is empty
try:
    files = os.listdir(known_faces_dir)
    image_files = [f for f in files if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    if len(image_files) == 0:
        print(f"⚠ Warning: No image files found in '{known_faces_dir}' directory.")
        print(f"Please add student photos (jpg, jpeg, or png format) to the '{known_faces_dir}' directory.")
        print("The program will exit now. Add photos and run again.")
        exit(0)
except Exception as e:
    print(f"Error reading directory '{known_faces_dir}': {e}")
    exit(1)

# Load known faces from the directory
print(f"Loading faces from '{known_faces_dir}' directory...")
for filename in os.listdir(known_faces_dir):
    if filename.lower().endswith(('.jpg', '.jpeg', '.png')):
        try:
            image_path = os.path.join(known_faces_dir, filename)
            image = cv2.imread(image_path)
            if image is not None:
                # Convert to grayscale for face detection
                gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
                faces = face_cascade.detectMultiScale(gray, 1.1, 4)
                
                if len(faces) > 0:
                    # Get the first detected face
                    (x, y, w, h) = faces[0]
                    face_roi = gray[y:y+h, x:x+w]
                    # Resize to standard size for comparison
                    face_roi = cv2.resize(face_roi, (100, 100))
                    # Normalize the face for better recognition
                    face_roi = cv2.equalizeHist(face_roi)
                    face_roi = cv2.normalize(face_roi, None, 0, 255, cv2.NORM_MINMAX)
                    known_faces.append(face_roi)
                    known_names.append(filename.split('.')[0])
                    print(f"✓ Loaded face: {filename.split('.')[0]}")
                else:
                    print(f"⚠ No face detected in {filename}")
            else:
                print(f"⚠ Could not load image: {filename}")
        except Exception as e:
            print(f"⚠ Error loading {filename}: {e}")

if len(known_faces) == 0:
    print(f"\nError: No faces were successfully loaded from '{known_faces_dir}' directory.")
    print("Please ensure:")
    print("1. The directory contains image files (jpg, jpeg, or png)")
    print("2. The images contain clearly visible faces")
    print("3. The images are not corrupted")
    exit(1)

print(f"\n✓ Successfully loaded {len(known_faces)} known face(s)")

# Function to capture image
def capture_image():
    global face_cascade
    
    cam = cv2.VideoCapture(0)
    if not cam.isOpened():
        print("Error: Could not open camera")
        return None
        
    while True:
        ret, frame = cam.read()
        if not ret:
            print("Failed to grab frame")
            break
        
        # Convert to grayscale for face detection
        gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Detect faces in real-time
        faces = face_cascade.detectMultiScale(gray_frame, 1.1, 3, minSize=(30, 30))
        
        # Draw rectangle around detected faces
        face_detected = False
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
            face_detected = True
        
        # Draw instructions on frame
        if face_detected:
            cv2.putText(frame, "Face detected! Press SPACE to capture", (10, 30), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        else:
            cv2.putText(frame, "Position your face - Press SPACE to capture", (10, 30), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 165, 255), 2)
        cv2.putText(frame, "Press ESC to cancel", (10, 60), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        
        cv2.imshow('Face Recognition Attendance System', frame)
        
        key = cv2.waitKey(1) & 0xFF
        if key == ord(' '):  # Spacebar
            break
        elif key == 27:  # ESC key
            frame = None
            break
            
    cam.release()
    cv2.destroyAllWindows()
    return frame

# Function to normalize and enhance face image
def normalize_face(face_img):
    """Normalize face image for better comparison"""
    # Apply histogram equalization for better contrast
    face_img = cv2.equalizeHist(face_img)
    # Normalize to 0-255 range
    face_img = cv2.normalize(face_img, None, 0, 255, cv2.NORM_MINMAX)
    return face_img

# Function to recognize face using OpenCV
def recognize_face(captured_image):
    global known_faces, known_names, face_cascade
    
    if captured_image is None:
        return None
    
    # Check if known_faces is available
    if not known_faces or len(known_faces) == 0:
        print("Error: No known faces loaded. Cannot perform recognition.")
        return None
        
    # Convert to grayscale
    gray = cv2.cvtColor(captured_image, cv2.COLOR_BGR2GRAY)
    
    # Detect faces in the captured image with improved parameters
    # Try multiple detection scales for better sensitivity
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=3, minSize=(30, 30))
    
    if len(faces) == 0:
        # Try with more sensitive parameters
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.05, minNeighbors=2, minSize=(20, 20))
    
    if len(faces) == 0:
        print("No faces detected in the image.")
        print("Please ensure:")
        print("- Your face is clearly visible in the frame")
        print("- Good lighting conditions")
        print("- Face the camera directly")
        return None
    
    # Get the first detected face
    (x, y, w, h) = faces[0]
    face_roi = gray[y:y+h, x:x+w]
    face_roi = cv2.resize(face_roi, (100, 100))
    face_roi = normalize_face(face_roi)
    
    # Compare with known faces using improved methods
    best_match = None
    best_score = 0
    
    for i, known_face in enumerate(known_faces):
        try:
            # Normalize known face too
            known_face_norm = normalize_face(known_face.copy())
            
            # Method 1: Histogram correlation (good for overall similarity)
            hist1 = cv2.calcHist([face_roi], [0], None, [256], [0, 256])
            hist2 = cv2.calcHist([known_face_norm], [0], None, [256], [0, 256])
            hist_corr = cv2.compareHist(hist1, hist2, cv2.HISTCMP_CORREL)
            if np.isnan(hist_corr) or hist_corr < 0:
                hist_corr = 0.0
            
            # Method 2: Structural Similarity Index (SSIM-like)
            # Normalize both images
            face1_float = face_roi.astype(np.float32) / 255.0
            face2_float = known_face_norm.astype(np.float32) / 255.0
            
            # Calculate mean and std
            mean1 = np.mean(face1_float)
            mean2 = np.mean(face2_float)
            std1 = np.std(face1_float)
            std2 = np.std(face2_float)
            
            # Cross-correlation
            cross_corr = np.mean((face1_float - mean1) * (face2_float - mean2))
            ssim_score = (2 * mean1 * mean2 + 0.01) * (2 * cross_corr + 0.03) / \
                        ((mean1**2 + mean2**2 + 0.01) * (std1**2 + std2**2 + 0.03))
            ssim_score = max(0.0, min(1.0, ssim_score))
            
            # Method 3: Normalized cross-correlation
            face1_centered = face1_float - mean1
            face2_centered = face2_float - mean2
            norm1 = np.linalg.norm(face1_centered)
            norm2 = np.linalg.norm(face2_centered)
            if norm1 > 0 and norm2 > 0:
                ncc_score = np.dot(face1_centered.flatten(), face2_centered.flatten()) / (norm1 * norm2)
                ncc_score = max(0.0, min(1.0, (ncc_score + 1) / 2))  # Normalize to 0-1
            else:
                ncc_score = 0.0
            
            # Combine methods with weights
            score = (hist_corr * 0.25 + ssim_score * 0.5 + ncc_score * 0.25)
            
            if score > best_score:
                best_score = score
                best_match = known_names[i]
        except Exception as e:
            print(f"Error comparing with {known_names[i]}: {e}")
            continue
    
    # Set threshold for recognition (lowered for better sensitivity)
    threshold = 0.25  # Adjusted threshold
    if best_score > threshold:
        print(f"Recognition confidence: {best_score:.2f}")
        return best_match
    else:
        print(f"Best match score ({best_score:.2f}) below threshold ({threshold})")
        print("Try to:")
        print("- Ensure good lighting")
        print("- Face the camera directly")
        print("- Use a clearer reference photo")
        return None

# Function to get person's name with menu
def get_person_name(detected_name):
    """Get the person's name with a user-friendly menu"""
    
    print("\n" + "="*60)
    print("ATTENDANCE RECORDING - NAME SELECTION")
    print("="*60)
    
    # Common name suggestions based on detected name
    suggestions = []
    
    # Try to extract a meaningful name from the detected filename
    if "whatsapp" in detected_name.lower():
        suggestions = ["John", "Jane", "Mike", "Sarah", "David", "Lisa"]
    else:
        # Try to clean up the detected name
        clean_name = detected_name.replace("_", " ").replace("-", " ").title()
        suggestions = [clean_name, "John", "Jane", "Mike", "Sarah", "David", "Lisa"]
    
    print("Detected face from:", detected_name)
    print("\nChoose a name option:")
    
    # Show suggestions
    for i, name in enumerate(suggestions, 1):
        print(f"  {i}. {name}")
    
    print(f"  {len(suggestions) + 1}. Enter custom name")
    print(f"  {len(suggestions) + 2}. Use detected name")
    
    while True:
        try:
            choice = input(f"\nEnter your choice (1-{len(suggestions) + 2}): ").strip()
            
            if choice.isdigit():
                choice_num = int(choice)
                
                if 1 <= choice_num <= len(suggestions):
                    selected_name = suggestions[choice_num - 1]
                    print(f"Selected: {selected_name}")
                    return selected_name
                    
                elif choice_num == len(suggestions) + 1:
                    # Custom name
                    custom_name = input("Enter the person's name: ").strip()
                    if custom_name:
                        print(f"Custom name entered: {custom_name}")
                        return custom_name
                    else:
                        print("Please enter a valid name.")
                        continue
                        
                elif choice_num == len(suggestions) + 2:
                    # Use detected name
                    print(f"Using detected name: {detected_name}")
                    return detected_name
                    
                else:
                    print(f"Please enter a number between 1 and {len(suggestions) + 2}")
                    
            else:
                print("Please enter a valid number.")
                
        except ValueError:
            print("Please enter a valid number.")
        except KeyboardInterrupt:
            print("\nOperation cancelled.")
            return None

# Function to mark attendance
def mark_attendance(student_name, file='attendance.xlsx'):
    global script_dir
    
    # Make file path relative to script directory
    if not os.path.isabs(file):
        file = os.path.join(script_dir, file)
    
    now = datetime.now()
    current_date = now.strftime("%Y-%m-%d")
    current_time = now.strftime("%H:%M:%S")
    
    try:
        # Check if file exists and read it
        if os.path.exists(file):
            try:
                df = pd.read_excel(file, engine='openpyxl')
            except Exception as read_error:
                print(f"Warning: Could not read existing file: {read_error}")
                print("Creating new attendance file...")
                df = pd.DataFrame(columns=["Name", "Date", "Time"])
        else:
            # Create new DataFrame if file doesn't exist
            df = pd.DataFrame(columns=["Name", "Date", "Time"])
            print(f"Created new attendance file: {file}")
        
        # Check if attendance already marked for today
        today_attendance = df[(df['Name'] == student_name) & (df['Date'] == current_date)]
        if len(today_attendance) > 0:
            print(f"⚠️  Attendance already marked for {student_name} today at {today_attendance.iloc[0]['Time']}")
            overwrite = input("Do you want to overwrite? (y/n): ").strip().lower()
            if overwrite != 'y':
                print("Attendance not updated.")
                return
            # Remove old entry if overwriting
            df = df[~((df['Name'] == student_name) & (df['Date'] == current_date))]
        
        # Add new attendance record
        new_record_df = pd.DataFrame({"Name": [student_name], "Date": [current_date], "Time": [current_time]})
        df = pd.concat([df, new_record_df], ignore_index=True)
        
        # Write to Excel with openpyxl engine
        df.to_excel(file, index=False, engine='openpyxl')
        print(f"✅ Attendance marked successfully for {student_name} at {current_time}")
        print(f"📊 Data saved to {file}")
        
    except ImportError as import_error:
        print(f"❌ Error: Missing required package. Please install openpyxl:")
        print("   pip install openpyxl")
        print(f"   Original error: {import_error}")
    except PermissionError:
        print(f"❌ Error: Cannot write to {file}. File may be open in Excel.")
        print("Please close the Excel file and try again.")
    except Exception as e:
        print(f"❌ Error marking attendance: {e}")
        # Try to create a simple backup
        try:
            backup_data = pd.DataFrame({"Name": [student_name], "Date": [current_date], "Time": [current_time]})
            backup_file = f"attendance_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
            backup_data.to_excel(backup_file, index=False, engine='openpyxl')
            print(f"Created backup attendance file: {backup_file}")
        except Exception as backup_error:
            print(f"Could not create backup file: {backup_error}")

# Main execution
def main():
    global known_faces, known_names
    
    print("Face Recognition Attendance System - Enhanced Version")
    print("="*60)
    
    # Check if faces are loaded
    if not known_faces or len(known_faces) == 0:
        print("Error: No known faces loaded. Cannot start attendance system.")
        return
    
    print(f"Loaded {len(known_faces)} known face(s): {', '.join(known_names)}")
    print("\nInstructions:")
    print("- Press SPACE to capture image")
    print("- Press ESC to cancel")
    print("- Make sure your face is clearly visible")
    
    image = capture_image()
    if image is None:
        print("No image captured. Exiting...")
        return
        
    print("Processing image...")
    student_name = recognize_face(image)
    
    if student_name is None:
        print("Student not recognized!")
        print("Possible reasons:")
        print("- Face not clearly visible")
        print("- low  light")
        print("- Student not in database")
        return
        
    print(f"✅ Student recognized: {student_name}")
    
    # Get the person's actual name
    actual_name = get_person_name(student_name)
    
    if actual_name is None:
        print("No name selected. Exiting...")
        return
    
    # Mark attendance with the actual name
    mark_attendance(actual_name)
    
    print("\n" + "="*60)
    print("🎉 ATTENDANCE RECORDED SUCCESSFULLY!")
    print(f"📝 Name: {actual_name}")
    print(f"📅 Date: {datetime.now().strftime('%Y-%m-%d')}")
    print(f"⏰ Time: {datetime.now().strftime('%H:%M:%S')}")
    print("="*60)

if __name__ == "__main__":
    main() 