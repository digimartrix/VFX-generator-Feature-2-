import cv2
import numpy as np
import os
from datetime import datetime

# Try to import tkinter for file dialog
try:
    import tkinter as tk
    from tkinter import filedialog
    HAS_TKINTER = True
except ImportError:
    HAS_TKINTER = False

# ============== SETTINGS ==============
DEFAULT_IMAGE = r"FIRST_LOOK.webp"
DRAW_DELAY_MS = 1
LINE_THICKNESS = 1
POINT_SKIP = 4
COLOR_CLUSTERS = 10
DISPLAY_UPDATE_FREQ = 20
OUTPUT_FOLDER = "outputs"
RECORD_VIDEO = True
VIDEO_FPS = 30
FADE_STEPS = 30
# ======================================


def select_image():
    """Open file dialog to select an image"""
    if HAS_TKINTER:
        root = tk.Tk()
        root.withdraw()  # Hide the main window
        root.attributes('-topmost', True)
        
        file_path = filedialog.askopenfilename(
            title="Select an Image",
            filetypes=[
                ("Image files", "*.png *.jpg *.jpeg *.webp *.bmp *.gif"),
                ("All files", "*.*")
            ]
        )
        root.destroy()
        
        if file_path:
            return file_path
    
    # Fallback to default
    print(f"Using default image: {DEFAULT_IMAGE}")
    return DEFAULT_IMAGE


def create_output_folder():
    """Create output folder if it doesn't exist"""
    if not os.path.exists(OUTPUT_FOLDER):
        os.makedirs(OUTPUT_FOLDER)
    return OUTPUT_FOLDER


def get_output_filename(prefix, extension):
    """Generate unique filename with timestamp"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return os.path.join(OUTPUT_FOLDER, f"{prefix}_{timestamp}.{extension}")


def auto_detect_edges(image):
    """
    Smart adaptive edge detection that works for ANY image.
    Analyzes image and adjusts thresholds automatically.
    """
    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    # Apply Gaussian blur to reduce noise
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    
    # Calculate image statistics to determine thresholds
    median_val = np.median(blurred)
    std_val = np.std(blurred)
    
    # Adaptive thresholds based on image content
    # High contrast images (logos, graphics) -> higher thresholds
    # Low contrast images (portraits, soft photos) -> lower thresholds
    
    if std_val > 60:  # High contrast image (like logos)
        canny_low = 80
        canny_high = 180
        print(f"   -> Detected: High contrast image")
    elif std_val > 40:  # Medium contrast
        canny_low = 50
        canny_high = 120
        print(f"   -> Detected: Medium contrast image")
    else:  # Low contrast (portraits, soft images)
        canny_low = 30
        canny_high = 80
        print(f"   -> Detected: Low contrast/portrait image")
    
    # Apply Canny edge detection
    edges = cv2.Canny(blurred, canny_low, canny_high)
    
    # For portraits/soft images, also add some enhancement
    if std_val <= 40:
        # Apply CLAHE for better edge visibility
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
        enhanced = clahe.apply(gray)
        enhanced_blur = cv2.GaussianBlur(enhanced, (5, 5), 0)
        edges2 = cv2.Canny(enhanced_blur, canny_low, canny_high)
        edges = cv2.bitwise_or(edges, edges2)
    
    print(f"   -> Thresholds: Low={canny_low}, High={canny_high}")
    
    return edges


def add_text_overlay(image, text, position="bottom"):
    """Add text overlay on image with stylish background"""
    img_copy = image.copy()
    h, w = img_copy.shape[:2]
    
    # Calculate text size
    font = cv2.FONT_HERSHEY_SIMPLEX
    font_scale = min(w, h) / 500  # Scale based on image size
    font_scale = max(0.8, min(font_scale, 2.5))  # Clamp between 0.8 and 2.5
    thickness = max(2, int(font_scale * 2))
    
    (text_w, text_h), _ = cv2.getTextSize(text, font, font_scale, thickness)
    
    # Position text
    if position == "bottom":
        x = (w - text_w) // 2
        y = h - 30
    else:  # center
        x = (w - text_w) // 2
        y = (h + text_h) // 2
    
    # Draw semi-transparent background
    overlay = img_copy.copy()
    padding = 15
    cv2.rectangle(overlay, 
                  (x - padding, y - text_h - padding), 
                  (x + text_w + padding, y + padding), 
                  (0, 0, 0), -1)
    cv2.addWeighted(overlay, 0.6, img_copy, 0.4, 0, img_copy)
    
    # Draw text
    cv2.putText(img_copy, text, (x, y), font, font_scale, (255, 255, 255), thickness)
    
    return img_copy


def main():
    # Select image
    print("=" * 50)
    print("   SPIRIT CODE - Sketch Animation Generator")
    print("=" * 50)
    
    image_path = select_image()
    
    img = cv2.imread(image_path)
    if img is None:
        raise FileNotFoundError(f"Cannot load image: {image_path}")
    
    print(f"\n1 Loaded: {os.path.basename(image_path)}")
    
    # Get custom text from user
    print("\n" + "-" * 50)
    user_text = input("4dd Enter text to display on final image: ").strip()
    if not user_text:
        user_text = "Spirit Code"  # Default text
    print(f"1 Text set: \"{user_text}\"")
    print("-" * 50)
    
    h, w = img.shape[:2]
    
    # Create output folder
    create_output_folder()
    
    # Setup video writer if enabled
    video_writer = None
    video_path = None
    if RECORD_VIDEO:
        video_path = get_output_filename("sketch_animation", "mp4")
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        video_writer = cv2.VideoWriter(video_path, fourcc, VIDEO_FPS, (w, h))
        print(f"1 Recording to: {os.path.basename(video_path)}")
    
    # Color quantization
    print("\n3 Processing image...")
    data = img.reshape((-1, 3)).astype(np.float32)
    criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 20, 1.0)
    _, labels, centers = cv2.kmeans(
        data, COLOR_CLUSTERS, None, criteria, 10, cv2.KMEANS_RANDOM_CENTERS
    )
    centers = np.uint8(centers)
    color_img = centers[labels.flatten()].reshape(img.shape)
    
    # Edge detection (adaptive - works for any image)
    print("3 Detecting edges...")
    edges = auto_detect_edges(img)
    contours, _ = cv2.findContours(edges, cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
    print(f"   0 Found {len(contours)} contours")
    
    # Canvas setup
    sketch_canvas = np.ones((h, w, 3), dtype=np.uint8) * 255
    reveal_mask = np.zeros((h, w), dtype=np.uint8)
    
    cv2.namedWindow("Spirit Code - Sketch Animation", cv2.WINDOW_NORMAL)
    cv2.resizeWindow("Spirit Code - Sketch Animation", min(w, 1200), min(h, 800))
    
    print("1 Starting animation... (Press ESC to skip)")
    
    line_count = 0
    final_frame = sketch_canvas.copy()
    
    # Drawing animation
    for contour in contours:
        if len(contour) < 2:
            continue
        
        for i in range(POINT_SKIP, len(contour), POINT_SKIP):
            p1 = contour[i - POINT_SKIP][0]
            p2 = contour[i][0]
            
            cv2.line(sketch_canvas, tuple(p1), tuple(p2), (0, 0, 0), LINE_THICKNESS)
            cv2.line(reveal_mask, tuple(p1), tuple(p2), 255, LINE_THICKNESS + 2)
            
            line_count += 1
            
            if line_count % DISPLAY_UPDATE_FREQ == 0:
                mask_3ch = cv2.cvtColor(reveal_mask, cv2.COLOR_GRAY2BGR)
                revealed_color = cv2.bitwise_and(color_img, mask_3ch)
                final_frame = cv2.addWeighted(sketch_canvas, 1.0, revealed_color, 1.0, 0)
                
                cv2.imshow("Spirit Code - Sketch Animation", final_frame)
                
                # Write frame to video
                if video_writer:
                    video_writer.write(final_frame)
                
                if cv2.waitKey(DRAW_DELAY_MS) == 27:  # ESC to skip
                    break
    
    # Final frame
    mask_3ch = cv2.cvtColor(reveal_mask, cv2.COLOR_GRAY2BGR)
    revealed_color = cv2.bitwise_and(color_img, mask_3ch)
    final_frame = cv2.addWeighted(sketch_canvas, 1.0, revealed_color, 1.0, 0)
    
    # Write final frames to video (hold for 2 seconds)
    if video_writer:
        for _ in range(VIDEO_FPS * 2):
            video_writer.write(final_frame)
        video_writer.release()
        print(f"\n1 Video saved: {video_path}")
    
    # Save final image
    image_output_path = get_output_filename("sketch_output", "png")
    cv2.imwrite(image_output_path, final_frame)
    print(f"1 Image saved: {image_output_path}")
    
    # Show final sketch
    cv2.imshow("Spirit Code - Sketch Animation", final_frame)
    print("\n1 Sketch complete! Press any key to reveal original...")
    cv2.waitKey(0)
    
    # Fade transition to original image
    print("3 Revealing original image...")
    for step in range(FADE_STEPS + 1):
        alpha = step / FADE_STEPS
        blended = cv2.addWeighted(final_frame, 1 - alpha, img, alpha, 0)
        cv2.imshow("Spirit Code - Sketch Animation", blended)
        cv2.waitKey(30)
    
    # Show original image with text overlay
    img_with_text = add_text_overlay(img, user_text)
    cv2.imshow("Spirit Code - Sketch Animation", img_with_text)
    print(f"1 Original image revealed with text: \"{user_text}\"")
    print("Press any key to close.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    
    # Save final image with text
    final_with_text_path = get_output_filename("final_with_text", "png")
    cv2.imwrite(final_with_text_path, img_with_text)
    print(f"1 Final image with text saved: {final_with_text_path}")
    
    print("\n" + "=" * 50)
    print("   Output files saved to:", OUTPUT_FOLDER)
    print("=" * 50)


if __name__ == "__main__":
    main()
