import cv2
import numpy as np
import argparse
import os

def order_points(pts: np.ndarray) -> np.ndarray:
    """
    Ensure the coordinates of our bounding box are always ordered consistently:
    top-left, top-right, bottom-right, bottom-left.
    """
    rect = np.zeros((4, 2), dtype="float32")
    
    # The top-left point will have the smallest sum, whereas
    # the bottom-right point will have the largest sum
    s = pts.sum(axis=1)
    rect[0] = pts[np.argmin(s)]
    rect[2] = pts[np.argmax(s)]
    
    # Calculate the difference between the points;
    # the top-right point will have the smallest difference,
    # whereas the bottom-left will have the largest difference
    diff = np.diff(pts, axis=1)
    rect[1] = pts[np.argmin(diff)]
    rect[3] = pts[np.argmax(diff)]
    
    return rect

def four_point_transform(image: np.ndarray, pts: np.ndarray) -> np.ndarray:
    """
    Applies a perspective transform to obtain a top-down, "birds-eye" view of an image.
    """
    rect = order_points(pts)
    (tl, tr, br, bl) = rect

    # Calculate width of the new image (max distance between bottom-right/bottom-left or top-right/top-left)
    widthA = np.sqrt(((br[0] - bl[0]) ** 2) + ((br[1] - bl[1]) ** 2))
    widthB = np.sqrt(((tr[0] - tl[0]) ** 2) + ((tr[1] - tl[1]) ** 2))
    maxWidth = max(int(widthA), int(widthB))

    # Calculate height of the new image (max distance between top-right/bottom-right or top-left/bottom-left)
    heightA = np.sqrt(((tr[0] - br[0]) ** 2) + ((tr[1] - br[1]) ** 2))
    heightB = np.sqrt(((tl[0] - bl[0]) ** 2) + ((tl[1] - bl[1]) ** 2))
    maxHeight = max(int(heightA), int(heightB))

    # Construct the set of destination points to obtain a "birds-eye" view
    dst = np.array([
        [0, 0],
        [maxWidth - 1, 0],
        [maxWidth - 1, maxHeight - 1],
        [0, maxHeight - 1]], dtype="float32")

    # Compute the perspective transform matrix and then apply it
    M = cv2.getPerspectiveTransform(rect, dst)
    warped = cv2.warpPerspective(image, M, (maxWidth, maxHeight))

    return warped

def scan_document(image_path: str, output_path: str) -> None:
    """
    Main pipeline to process an image and extract a document from it.
    """
    if not os.path.exists(image_path):
        print(f"Error: Could not locate the input image at {image_path}")
        return

    # Load image and keep a copy of the original
    image = cv2.imread(image_path)
    if image is None:
        print(f"Error: Failed to read {image_path}. Ensure it is a valid image format.")
        return

    orig = image.copy()
    
    # Calculate resizing ratio. We resize to height=500 for easier contour processing
    orig_height = image.shape[0]
    ratio = orig_height / 500.0
    new_width = int(image.shape[1] * (500.0 / orig_height))
    image = cv2.resize(image, (new_width, 500))

    # Preprocessing
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (5, 5), 0)
    edged = cv2.Canny(gray, 75, 200)

    # Find contours
    contours, _ = cv2.findContours(edged.copy(), cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
    
    # Sort contours by area, keep only the largest ones
    contours = sorted(contours, key=cv2.contourArea, reverse=True)[:5]
    
    screen_cnt = None
    for c in contours:
        # Approximate the contour
        peri = cv2.arcLength(c, True)
        approx = cv2.approxPolyDP(c, 0.02 * peri, True)
        
        # If our approximated contour has four points, we assume we found the document
        if len(approx) == 4:
            screen_cnt = approx
            break

    if screen_cnt is None:
        print("Error: Could not detect document outline in the image.")
        return

    # Apply the four-point perspective transform on the ORIGINAL image scale
    warped = four_point_transform(orig, screen_cnt.reshape(4, 2) * ratio)

    # Convert the warped image to grayscale and apply adaptive thresholding for a black-and-white paper feel
    warped_gray = cv2.cvtColor(warped, cv2.COLOR_BGR2GRAY)
    # The 21 and 10 are block size and C-constant adjustment params
    T = cv2.adaptiveThreshold(warped_gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                              cv2.THRESH_BINARY, 21, 10)

    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Save the processed image
    cv2.imwrite(output_path, T)
    print(f"Success! Scanned document saved to: {output_path}")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Command Line Document Scanner")
    parser.add_argument("-i", "--image", required=True, help="Path to the input image file")
    parser.add_argument("-o", "--output", required=True, help="Path where the scanned result will be saved")
    
    args = parser.parse_args()
    scan_document(args.image, args.output)
