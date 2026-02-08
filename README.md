# 🎨 Spirit Code - VFX Animation Generator

Transform any image into an artistic animated sketch with smooth color reveal and fade transitions. Perfect for creating stunning visual effects for presentations, social media content, or artistic projects.

![Spirit Code Demo](FIRST_LOOK.webp)

## ✨ Features

- **🖼️ Universal Image Support** - Works with any image type (portraits, logos, landscapes, graphics)
- **🤖 Smart Adaptive Edge Detection** - Automatically adjusts thresholds based on image content
- **✏️ Real-time Sketch Animation** - Progressive drawing effect with animated lines
- **🎨 Color Fill Effect** - Posterized colors reveal behind sketch lines
- **🌈 Smooth Fade Transition** - Beautiful fade from sketch to original image
- **📝 Custom Text Overlay** - Add personalized text with stylish semi-transparent background
- **🎬 Video Recording** - Exports animation as MP4 video
- **💾 Multiple Output Formats** - Saves sketch PNG, final PNG with text, and animation video
- **📁 File Picker** - Easy image selection dialog

## 🎯 How It Works

1. **Edge Detection**: Uses adaptive Canny algorithm + CLAHE enhancement
2. **Color Quantization**: K-means clustering for artistic posterization (10 colors)
3. **Progressive Drawing**: Animated sketch effect with line-by-line rendering
4. **Color Reveal**: Masked color fill behind sketch lines
5. **Fade Transition**: Smooth blend to original image
6. **Text Overlay**: Custom text with semi-transparent background

## 🚀 Quick Start

### Prerequisites

- Python 3.7+
- OpenCV
- NumPy
- Tkinter (usually pre-installed with Python)

### Installation

1. Clone the repository:
```bash
git clone https://github.com/digimartrix/VFX-generator-Feature-2-.git
cd "VFX-generator-Feature-2-"
```

2. Create virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install opencv-python numpy
```

### Usage

Run the script:
```bash
python Spirit_code.py
```

**Workflow:**
1. File picker opens → Select your image
2. Enter custom text for overlay
3. Watch the sketch animation
4. Press any key to reveal original with text
5. Find outputs in `outputs/` folder

### Output Files

- `sketch_animation_YYYYMMDD_HHMMSS.mp4` - Full animation video
- `sketch_output_YYYYMMDD_HHMMSS.png` - Final sketch image
- `final_with_text_YYYYMMDD_HHMMSS.png` - Original with text overlay

## ⚙️ Configuration

Edit these settings in `Spirit_code.py` (lines 14-27):

```python
DEFAULT_IMAGE = r"FIRST_LOOK.webp"  # Default image path
LINE_THICKNESS = 1                   # Sketch line width (1-5)
POINT_SKIP = 4                       # Detail level (lower = more detail)
COLOR_CLUSTERS = 10                  # Number of colors (2-20)
RECORD_VIDEO = True                  # Enable/disable video recording
VIDEO_FPS = 30                       # Video frame rate
FADE_STEPS = 30                      # Fade transition smoothness
```

## 🎨 Adaptive Edge Detection

The algorithm automatically detects image type:

| Image Type | Auto Detection | Thresholds | Enhancement |
|------------|----------------|------------|-------------|
| **High Contrast** (logos, graphics) | std > 60 | 80/180 | None |
| **Medium Contrast** | std 40-60 | 50/120 | None |
| **Low Contrast** (portraits) | std < 40 | 30/80 | CLAHE |

## 🛠️ Technical Stack

- **OpenCV (cv2)** - Image processing, edge detection, video encoding
- **NumPy** - Array operations, mathematical computations
- **Tkinter** - File selection dialog
- **K-Means Clustering** - Color quantization
- **Canny Edge Detection** - Adaptive edge finding
- **CLAHE** - Contrast enhancement for portraits

## 📚 Use Cases

- Social media content creation
- Presentation visuals
- Artistic photo effects
- Logo animations
- Profile picture enhancements
- Marketing materials
- Educational demonstrations

## 🎬 Example Output

**Input:** Any image (JPG, PNG, WEBP, BMP, GIF)

**Output:**
1. Animated sketch drawing on white canvas
2. Progressive color fill behind lines
3. Smooth fade to original image
4. Custom text overlay

**Processing Time:** 15-30 seconds (depending on image size and detail)

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests
- Improve documentation

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**DigiMartrix**
- GitHub: [@digimartrix](https://github.com/digimartrix)

## 🌟 Acknowledgments

- Built with OpenCV computer vision library
- Inspired by artistic sketch effects and pencil drawing techniques
- Thanks to the open-source community

---

Made with ❤️ by DigiMartrix | [Report Issues](https://github.com/digimartrix/VFX-generator-Feature-2-/issues)
