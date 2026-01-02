# YOLOv5

Author: Patrick Stingley

## Overview

This repository provides a simple demonstration of using the YOLOv5 deep learning model for object detection in images, as well as a utility script for automating the creation of a GitHub repository with helpful checks and documentation generation.

---

## What This Repository Does

- **YOLOv5.py**: Demonstrates how to use a pre-trained YOLOv5 model to detect and visualize objects in images using Python.
- **create_github_repo.py**: Automates the process of setting up a GitHub repository from the current folder. It includes features such as checking for large files, generating a professional README (with OpenAI integration), and managing GitHub authentication via the CLI.

---

## Simple Explanation

- **YOLOv5.py**: Runs object detection on an image (e.g., finding people, cars, etc.), then displays the image with bounding boxes around detected objects.
- **create_github_repo.py**: Saves you time by guiding you through creating a GitHub repo, detecting issues (like large files), and automatically writing a README for you.

---

## Usage Ideas

- **YOLOv5.py**:  
  - Quickly test how YOLOv5 works on your own images.
  - Serve as a starting point for building more complex computer vision or AI-powered applications.
  - Integrate object detection with other Python workflows.

- **create_github_repo.py**:  
  - Instantly prepare any project for GitHub with a single script.
  - Avoid pushing giant files you didn’t intend to upload.
  - Automatically generate a professional README using OpenAI models.

---

## File Summaries

### YOLOv5.py

A direct example of using the official YOLOv5 model via PyTorch Hub.

**Key steps:**
- Loads the YOLOv5s (small) pre-trained model.
- Loads an image using Pillow.
- Runs object detection on the image.
- Visualizes results with Matplotlib, drawing bounding boxes and labels.

**Requirements:**  
You need Python and the following packages:  
```
pip install torch torchvision ultralytics matplotlib pillow opencv-python
```

**Basic usage:**
1. Place your image in the current directory and update the `image_path` variable.
2. Run the script:
   ```
   python YOLOv5.py
   ```
3. The script will display your image with detected objects highlighted.

---

### create_github_repo.py

A utility for seamlessly creating a GitHub repository from your local project folder.

**Features:**
- Checks that the GitHub CLI (`gh`) is installed and that you are authenticated.
- Scans for large files and blocks files ≥100MB from being added (adds them to `.gitignore`), warns for files ≥50MB.
- Ensures the OpenAI Python package is installed, used to auto-generate a professional README.
- Summarizes your `.py` files and includes them in the README.
- Initializes a git repo (if needed), commits, links or creates the remote, and pushes to GitHub.

**Basic usage:**
1. Run the script from your project folder:
   ```
   python create_github_repo.py
   ```
2. Follow prompts for repository name and visibility (public/private).
3. Script scans for large files, generates a README, initializes git, and pushes the repo.

---

## Summary Table

| File                  | Purpose                                               |
|-----------------------|-------------------------------------------------------|
| `YOLOv5.py`           | Detects and visualizes objects in images using YOLOv5 |
| `create_github_repo.py` | Automates GitHub repo creation and README generation   |

---

## Notes

- **YOLOv5.py**: For best results, make sure your input image exists and is specified in `image_path`.
- **create_github_repo.py**: Requires the [GitHub CLI](https://cli.github.com) and (optionally) OpenAI API access for README generation.
- Both scripts are stand-alone and can be adapted for your own workflows or extended as needed.

---

### License

This project is provided as-is and may be used or modified according to your needs. For YOLOv5 model licensing and more details, see the [official Ultralytics YOLOv5 repository](https://github.com/ultralytics/yolov5).

---

## Contact

For questions or suggestions, please contact **Patrick Stingley** via the repository's GitHub page.