# Document Scanner (CV CLI Tool)

A command-line interface (CLI) application that acts as a classic document scanner. It takes an image of a document (e.g., a piece of paper, a receipt), detects its edges, performs a perspective transform to mock a top-down view, and applies adaptive thresholding to produce a clean, scanned-looking black and white document.

## Syllabus Coverage

This project actively demonstrates fundamental concepts typically taught in a Computer Vision syllabus:

1. **Image Preprocessing:** Grayscale conversion and Gaussian Blurring for noise reduction.
2. **Edge Detection:** Canny Edge Detection to find high-intensity gradients.
3. **Contour Extraction:** Using topological structural analysis to isolate prominent shapes.
4. **Geometric Transformations:** Perspective Transformation (Homography) to mathematically map points into a top-down planar view.
5. **Image Segmentation:** Adaptive local thresholding to convert the cropped image into a clean binary output.

---

## Environment Setup & Installation

### Prerequisites

- Python 3.8 or above installed on your system.

### 1. Create a Virtual Environment (Recommended)

Creating a virtual environment isolates project dependencies from your system python packages.

**On Linux / macOS:**

```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows:**

```cmd
python -m venv venv
venv\Scripts\activate
```

### 2. Install Dependencies

Install the required packages using pip.

```bash
pip install -r requirements.txt
```

---

## Execution: How to Run the Project

The tool is completely executed via the command line interface (CLI). No Graphical User Interface (GUI) is required.

**General syntax:**

```bash
python src/scanner.py -i <path_to_input_image> -o <path_to_output_image>
```

**Steps to run a test:**

1. Place your target image in the `data/` folder (e.g., `data/sample.jpg`).
2. Run the processing script:

```bash
python src/scanner.py -i data/sample.jpg -o output/scanned_result.png
```

3. Check the `output/` folder for your processed document.

### Jupyter Notebook (Interactive Evaluation Mode)

For a step-by-step visual breakdown of the algorithms (Edge Detection, Contour Mapping, and Perspective Transformation), please check the **`Document_Scanner.ipynb`** file included in the root of the repository. It contains inline plotted results for each stage of the pipeline, which vividly demonstrates the applied Computer Vision syllabus concepts. Wait, it doesn't need to be run, just viewed. You can view the output directly within GitHub or by opening the notebook locally or via Google Colab.

---

## Project Structure

```
.
├── README.md                          # Project documentation and setup instructions
├── requirements.txt                   # Dependency list
├── src/                               # Application source code
│   └── scanner.py                     # Main execution script
├── data/                              # Directory for input experimental images
│   └── (place images here)
├── output/                            # Directory for processed scanned results
└── docs/                              # Project report collateral
    └── PROJECT_REPORT.md              # Project Report
```
