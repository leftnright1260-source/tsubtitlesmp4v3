🎬 GABRIEL'S WORK Text to Subtitles MP4 v3.7.0
Create Full HD (16:9) and Vertical (9:16) MP4 subtitle videos with custom text and background color palettes from plain text in 76 languages (including full Right-to-Left / RTL support) with automated reading speed calculations.

Text-to-Subtitles MP4 Generator automatically calculates reading time from your text, lets you adjust the reading pace by ±50%, provides a live preview, and exports Full HD 1920×1080 and Vertical 9:16 MP4 videos ready for use in video editors.

The green-screen output can be used with Clipchamp, CapCut, Premiere Pro, DaVinci Resolve, and other video editing software.

🚀 What's New in v3.7.0
Normalized Wrap Engine & Text Scaling: Fixed subtitle block splitting across aspect ratios (16:9 and 9:16) to ensure consistent line wrapping and exact reading timing recalculation.

Arabic & RTL Visual Font Balance: Adjusted baseline font sizing for Arabic, Persian, Urdu, and other script configurations to keep characters crisp, legible, and visual proportions accurate across formats.

Unified Live Preview & MP4 Rendering: Synchronized the frame-by-frame text shaping engine between live playback and local MP4 rendering, guaranteeing zero timing or visual discrepancy.

Interactive Hex & Palette Pickers: Instant background and text color customization through direct Hex string entry or color palette dialogs.

📋 Overview
Text-to-Subtitles MP4 Generator is a free Windows desktop application designed to automate subtitle video creation.

Unlike traditional subtitle tools that require pre-recorded audio to synchronize text, this application calculates the subtitle timeline directly from a plain text file (.txt).

It generates a 30 FPS MP4 video in:

Full HD 1920×1080 (16:9)

Vertical 9:16 (1080x1920)

The application allows you to select custom text and background colors directly from a color palette or Hex inputs.

The background defaults to a green chroma-key color (#126E47), allowing you to remove or customize the background quickly in your preferred video editor.

✨ Key Features
🌍 Multilingual Support — 76 Languages
Supports 76 languages and multiple writing systems, including:

Latin

Cyrillic

CJK (Chinese, Japanese, Korean)

RTL Scripts (Arabic, Persian, Urdu, Hebrew, Pashto, Kurdish, Punjabi-Pakistan)

Indic scripts

Thai

Lao

Burmese

Georgian

Armenian

Ethiopic (Amharic)

The application automatically selects the appropriate Windows font configuration and text-shaping engine for the selected writing system.

🎚️ Dynamic Time Adjustment
Adjust the overall reading pace by ±50% using the speed slider. This allows you to adapt subtitle timing to different voiceovers and video formats without modifying the original text.

👀 Live Preview
Preview your subtitle blocks before exporting. The application includes:

Live preview screen

Play / Pause / Resume / Reset controls

Timeline navigation slider

Block progress indicator

🧠 Automatic Reading Pace
The application automatically calculates reading time based on text character count and word density, incorporating additional pauses for:

Punctuation (periods, question marks, exclamation marks)

Commas and semicolons

Line breaks

Per-block reading time allowance

🎬 Full HD & Vertical MP4 Export
Export your subtitles locally as:

1920 × 1080 (16:9)

Vertical (9:16)

30 FPS

MP4 (H.264 / AVC)

The generated video uses a customizable background color selected through the color picker, with green-screen as the default option for chroma-key workflows. No cloud processing, subscription, watermark, or online rendering service is required.

🎨 Custom Text & Background Colors
Choose your preferred text color and background color directly from the built-in color palette or by typing explicit Hex codes (#RRGGBB).

The default background color is:
#126E47

This green chroma-key color is suitable for removing the background in video editing software.

🔤 Windows Font Verification
Different writing systems require different fonts. Before generating an MP4, the application checks whether the required Windows font is available in your system (C:\Windows\Fonts).

If a required font cannot be found or loaded, the application falls back gracefully to default system renderers or notifies the user.

🛠️ How It Works
Select a Language

Choose your language from the alphabetically organized list of 76 supported languages (including RTL scripts). The application automatically selects the appropriate typography configuration.

Select Video Output Format

Choose between 16:9 Horizontal (1920x1080) or 9:16 Vertical (1080x1920). Font sizing and pixel-width wrapping update automatically.

Load a Text File

Import a plain .txt file. The application automatically processes the text and divides it into optimal two-line subtitle blocks.

Adjust the Pace

Use the ±50% speed adjustment slider if you need to match a particular voiceover or video duration.

Preview

Use the Live Preview to check the subtitle sequence, typing simulation, and block timing.

Select Colors

Select your preferred text and background colors from the built-in color palette or Hex fields.

Export

Click EXPORT TO MP4 FILE to generate your Full HD or Vertical chroma-key video locally.

💻 Requirements & Dependencies
Operating System: Windows

Python: Version 3.8+ (only if running from source code)

Required Python Libraries
To run the source code directly, install the following required dependencies:

Bash
pip install opencv-python numpy Pillow arabic-reshaper python-bidi
Library Breakdown:
opencv-python: Used for writing and encoding 30 FPS MP4 video files (cv2.VideoWriter).

numpy: Handles array manipulations and frame conversions between PIL images and OpenCV matrix formats.

Pillow (PIL): Provides image drawing capabilities, custom typography layout, and font rendering.

arabic-reshaper: Reshapes Arabic, Persian, Urdu, Pashto, and Kurdish text so contextual letter glyphs connect correctly.

python-bidi: Implements the Unicode Bidirectional Algorithm to properly order Right-to-Left text lines before rendering.

Note: The standalone compiled executable (.exe) for Windows does not require Python or any manual library installation.

🔤 Font Requirements
The application relies on native fonts available in Windows for different writing systems (e.g., Segoe UI, Malgun Gothic, Microsoft YaHei, Leelawadee UI, Myanmar Text, Nirmala UI, Sylfaen, Ebrima).

The application does not redistribute third-party Windows fonts.

🌐 Supported Languages (76)
Spanish, English, Italian, French, Portuguese, German, Polish, Ukrainian, Russian, Dutch, Chinese, Japanese, Korean, Arabic, Turkish, Persian, Indonesian, Bengali, Urdu, Filipino, Vietnamese, Hindi, Swahili, Romanian, Punjabi-Pakistan, Punjabi-India, Telugu, Malay, Tamil, Hausa, Thai, Greek, Yoruba, Pashto, Sundanese, Kurdish, Burmese, Amharic, Nepali, Zulu, Afrikaans, Hungarian, Serbian, Czech, Swedish, Hebrew, Bulgarian, Albanian, Belarusian, Armenian, Croatian, Danish, Mongolian, Finnish, Slovak, Norwegian, Lombard, Bosnian, Lithuanian, Pangasinan, Macedonian, Slovenian, Galician, Irish, Estonian, Latin, Catalan, Marathi, Sinhala, Gujarati, Quechua, Georgian, Azerbaijani, Lao, Kazakh, and Malayalam.

📄 Copyright & Credits
© 2026 José Galindo. All rights reserved.

Developed as a professional tool for subtitle automation and multilingual content creation.
Developer: José Galindo

Website: GABRIELS.WORK
