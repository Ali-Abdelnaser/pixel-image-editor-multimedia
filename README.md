# Pixel Image Editor

A multimedia image-processing web application built with Python, Streamlit, and OpenCV.

## Features

- Six preset filters.
- Brightness, contrast, and saturation controls.
- Crop and resize.
- Rotate and flip.
- Blur and sharpen.
- Edge detection and threshold.
- Original and edited image comparison.
- Reset, undo, and PNG download.
- Included sample image.

## Project structure

- `app.py`: Main application flow and controls.
- `processing.py`: OpenCV operations.
- `utils.py`: Image reading and PNG export.
- `ui.py`: Light interface design.
- `assets/default_cat.jpg`: Sample image.
- `EXPLANATION_AR.md`: Arabic presentation guide.

## Install

```bash
python3 -m pip install -r requirements.txt
```

## Run

```bash
python3 -m streamlit run app.py
```

## Test

```bash
python3 test_processing.py
python3 test_app.py
```

## Deploy on Streamlit Community Cloud

1. Upload the project files to a GitHub repository.
2. Open Streamlit Community Cloud.
3. Select the repository.
4. Set the main file to `app.py`.
5. Deploy the application.
