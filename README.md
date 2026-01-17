# Face Recognition Attendance System

A Python-based attendance system that uses OpenCV face detection and recognition to automatically mark student attendance with **name input functionality**.

## ✨ **Key Features**

- **Face Detection**: Uses OpenCV's Haar Cascade for reliable face detection
- **Face Recognition**: Simple but effective template matching for face recognition
- **Name Input System**: Choose from suggestions or enter custom names
- **Attendance Tracking**: Records attendance with date and time in Excel format
- **Duplicate Prevention**: Prevents marking attendance multiple times per day
- **Webcam Integration**: Uses your computer's camera to capture images
- **Windows Compatible**: Works reliably on Windows without complex dependencies

## 🚀 **Quick Start**

### **1. Install Required Packages**
```bash
py -m pip install opencv-python pandas openpyxl numpy
```

### **2. Prepare Student Photos**
1. Add student photos to the `know_faces` folder
2. Use clear, front-facing photos with good lighting
3. Supported formats: `.jpg`, `.jpeg`, `.png`

### **3. Run the System**
**Double-click**: `run_attendance.bat`

## 🎯 **How It Works**

1. **Load Known Faces**: System loads all student photos from `know_faces` folder
2. **Face Detection**: Uses OpenCV's Haar Cascade to detect faces in images
3. **Capture Image**: Press SPACEBAR to capture an image from your webcam
4. **Face Recognition**: Compares captured face with known faces using template matching
5. **Name Selection**: Choose from suggestions or enter custom name
6. **Mark Attendance**: Records attendance with the selected name in Excel

## 📁 **File Structure**

```
attendence/
├── 🎯 main.py                    # Main program with name input
├── 🚀 run_attendance.bat         # Easy launcher
├── 📸 know_faces/                # Student photos folder
├── 📊 attendance.xlsx            # Attendance records (auto-created)
└── 📖 README.md                  # This documentation
```

## 🎮 **Usage Instructions**

- **SPACEBAR**: Capture image from webcam
- **ESC**: Cancel and exit
- **Name Menu**: Choose from suggestions or enter custom name
- **Good Lighting**: Ensure faces are well-lit for better recognition

## 📊 **Name Input System**

The system provides a user-friendly menu for name selection:

```
ATTENDANCE RECORDING - NAME SELECTION
============================================================
Detected face from: [filename]

Choose a name option:
  1. John
  2. Jane
  3. Mike
  4. Sarah
  5. David
  6. Lisa
  7. Enter custom name
  8. Use detected name

Enter your choice (1-8):
```

## 🔧 **Troubleshooting**

- **No faces detected**: Ensure photos have clear, front-facing faces with good lighting
- **Camera not working**: Check if your webcam is connected and accessible
- **Low recognition accuracy**: Try adjusting the threshold value in the code (default: 0.15)
- **Package installation errors**: Use `py -m pip` instead of just `pip`

## 📈 **Output**

The system creates an Excel file (`attendance.xlsx`) with columns:
- **Name**: Student name (clean, not filenames)
- **Date**: Date of attendance (YYYY-MM-DD)
- **Time**: Time of attendance (HH:MM:SS)

## 🎯 **Requirements**

- Python 3.7+
- Webcam
- Good lighting for face recognition
- Clear student photos
- Windows 10/11 (tested and optimized)

## 🌟 **Advantages**

- ✅ **Easy Installation**: No complex dependencies like dlib
- ✅ **Windows Compatible**: Works reliably on Windows
- ✅ **Fast**: Uses OpenCV's optimized face detection
- ✅ **Professional**: Clean name input system
- ✅ **Flexible**: Custom names or suggestions
- ✅ **Reliable**: Built-in OpenCV models are well-tested

## 🎉 **Ready to Use!**

Your attendance system is now clean, professional, and ready for daily use. Simply:
1. Add student photos to `know_faces` folder
2. Double-click `run_attendance.bat`
3. Follow the on-screen instructions
4. Choose or enter names for attendance

Perfect for schools, offices, events, or personal use! 🚀 