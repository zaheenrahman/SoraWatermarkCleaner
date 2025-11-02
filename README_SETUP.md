# Quick Setup Guide

## Installation

1. **Double-click `install.bat`** to create virtual environment and install dependencies
   - This creates a `venv` folder
   - Installs all required packages

## Running the App

### Option 1: Easy Way
Double-click **`run_app.bat`** to start the Streamlit app

### Option 2: Manual Way
```bash
# Activate virtual environment
venv\Scripts\activate

# Run the app
streamlit run app.py
```

## Using the App

1. Upload one or multiple videos (`.mp4`, `.avi`, `.mov`, `.mkv`)
2. Click "Remove Watermarks"
3. Wait for processing (progress bars show status)
4. Download:
   - Individual videos (one by one)
   - All videos as ZIP file (if 2+ videos)

## Batch Processing (Python Script)

```python
from batch_process import batch_process_videos

# Process all videos in a folder
batch_process_videos(
    input_folder="input_videos",
    output_folder="output_videos",
    preserve_structure=True  # Keeps subfolder structure
)
```

## Troubleshooting

If models don't download automatically:
- Check internet connection
- Models download to:
  - YOLO: `resources/best.pt`
  - LaMa: PyTorch cache directory

## What's Included

- ✅ Virtual environment (`venv`)
- ✅ Multi-file upload in web UI
- ✅ Batch processing script
- ✅ ZIP download for multiple videos
- ✅ Easy run scripts (`.bat` files)


