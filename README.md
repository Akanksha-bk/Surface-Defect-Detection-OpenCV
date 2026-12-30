
# Surface Defect Detection Using OpenCV

## Project Overview
This project detects potential surface defect regions in an input image using OpenCV and image processing techniques.

It processes the image, detects edges and contours, and highlights candidate regions using green outlines.

## Technologies Used
- Python
- OpenCV
- NumPy

## Image Processing Techniques
1. Image Loading
2. Grayscale Conversion
3. Gaussian Blur
4. Canny Edge Detection
5. Morphological Closing
6. Contour Detection
7. Contour Filtering
8. Defect Region Highlighting

## Project Structure

Surface-Defect-Detection-OpenCV/
- images/
- outputs/
- main.py
- README.md
- requirements.txt

## Output
The program generates:
- Canny edge detection image
- Morphological closing image
- Final image with highlighted candidate regions and labels

## How to Run

Install dependencies:

pip install -r requirements.txt

Run the project:

python main.py

## Result
The current sample image produced 67 candidate regions after contour area filtering.

Note: These are image regions identified by classical image processing, not confirmed defects. The project is a basic prototype and does not use a trained machine learning model.

## Author
Akanksha
