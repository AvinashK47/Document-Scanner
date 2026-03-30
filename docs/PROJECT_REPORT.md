# Project Report: Document Scanner (CV CLI Tool)

## 1. Project Title

Command-Line Document Scanner

## 2. Objective

To build a tool that extracts a clean, top-down, black-and-white scan of a document from an unaligned or angled photograph, relying strictly on traditional Computer Vision algorithms without the overhead of deep learning models.

## 3. Syllabus Concepts Applied

- **Image Filtering & Smoothing:** Applied Gaussian kernels to reduce high-frequency noise that impedes feature extraction.
- **Edge Detection:** Employed the Canny edge detector to identify structural bounds within the image.
- **Contour & Geometric Analysis:** Iterated over shapes based on arc lengths and approximations to restrict target items to quadrilateral shapes.
- **Geometric Transformations:** Derived a homography matrix dynamically to map bounding-box coordinates to a planar top-down rectangular plane via a perspective warp.
- **Thresholding:** Applied Adaptive Gaussian Thresholding to segment textual artifacts from paper shadows efficiently.

## 4. Implementation Details

The project is built entirely in Python utilizing OpenCV and NumPy.

- It loads an image and rescales it computationally for rapid contour evaluation.
- After contour approximation finds the defining 4 points of the target document, it maps these points mathematically back into the original HD image.
- A perspective warp produces the flat top-down viewpoint.
- A final binary adapter cleans up illumination discrepancies to ensure strong contrast.

*Note for Evaluators: Please refer to the **`Document_Scanner.ipynb`** file in the root repository. It contains a fully interactive run-through of the code along with visual graph outputs at each step (Edge Detection, Thresholding, etc.), explicitly visualizing the pipeline in action.*

## 5. Challenges Encountered & Limitations

- **Challenge:** Detecting edges natively on high-resolution images can result in false positive detection from background noise.
- **Solution:** We downsample the image scale temporarily to perform contour checks effectively before re-mapping coordinates to its original size.
- **Limitation:** The document edge must be high contrast relative to its background environment (e.g., a white piece of paper on a dark wooden table). If the paper blends into the table, the Canny edge detection fails to create a continuous contour.

## 6. Conclusion

The CLI scanner effectively covers the foundational blocks of Computer Vision while remaining lightweight. It transforms messy input data into pristine readable assets utilizing strict classical linear algebra and computer vision primitives.
