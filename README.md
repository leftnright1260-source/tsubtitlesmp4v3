🎬 GABRIEL'S WORK Text to Subtitles MP4 v3.6.0
Create Full HD (16:9) and Vertical (9:16) MP4 subtitle videos with custom text and background color palettes from plain text in 76 languages (including full Right-to-Left / RTL support) with automated reading speed calculations.

Text-to-Subtitles MP4 Generator automatically calculates reading time from your text, lets you adjust the reading pace by ±50%, provides a live preview, and exports Full HD 1920×1080 and Vertical 9:16 MP4 videos ready for use in video editors.

The green-screen output can be used with Clipchamp, CapCut, Premiere Pro, DaVinci Resolve, and other video editing software.

🚀 What's New in v3.6.0
Full RTL (Right-to-Left) Script Support: Re-introduced complete support for 7 RTL languages (Arabic, Persian, Urdu, Hebrew, Pashto, Kurdish, and Punjabi-Pakistan), expanding the supported language library back to 76 languages.

Complex Text Shaping Integration: Text rendering pipeline updated to correctly shape and connect complex Arabic script glyphs and handle bidirectional layout rendering.

Enhanced Python Dependency Stack: Detailed requirements and automated setup instructions for environments running the source code directly.

📋 Overview
Text-to-Subtitles MP4 Generator is a free Windows desktop application designed to automate subtitle video creation.

Unlike traditional subtitle tools that require pre-recorded audio to synchronize text, this application calculates the subtitle timeline directly from a plain text file (.txt).

It generates a 30 FPS MP4 video in:

Full HD 1920×1080 (16:9)

Vertical 9:16

The application allows you to select custom text and background colors directly from a color palette.

The background defaults to a green chroma-key color (#126e47), allowing you to remove or customize the background quickly in your preferred video editor.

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
Adjust the overall reading pace by ±50% using the speed slider.
This allows you to adapt subtitle timing to different voiceovers and video formats without modifying the original text.

👀 Live Preview
Preview your subtitle blocks before exporting.
The application includes:

Live preview

Play / Pause / Resume / Reset

Timeline navigation

Progress indicator

🧠 Automatic Reading Pace
The application automatically calculates reading time based on the text and provides additional pauses for:

Punctuation

Line breaks

🎬 Full HD & Vertical MP4 Export
Export your subtitles locally as:

1920 × 1080 (16:9)

Vertical (9:16)

30 FPS

MP4

The generated video uses a customizable background color selected through the color picker, with green-screen as the default option for chroma-key workflows.
No cloud processing, subscription, watermark, or online rendering service is required.

🎨 Custom Text & Background Colors
Choose your preferred text color and background color directly from the built-in color palette.
This allows you to create subtitle videos for different visual styles and workflows.

The default background color is:
#126e47

This green chroma-key color is suitable for removing the background in video editing software.

🔤 Windows Font Verification
Different writing systems require different fonts.
Before generating an MP4, the application checks whether the required Windows font is available.

If a required font cannot be found or loaded, the application stops the export and displays an informative message instead of silently generating a defective video.
This helps prevent:

Missing characters

Square boxes

Incorrectly rendered text

🛠️ How It Works
Select a language

Choose your language from the alphabetically organized list of 76 supported languages (including RTL scripts).
The application automatically selects the appropriate typography configuration.

Load a text file

Import a plain .txt file.
The application automatically processes the text and divides it into subtitle blocks.

Adjust the pace

Use the ±50% speed adjustment slider if you need to match a particular voiceover or video duration.

Preview

Use the Live Preview to check the subtitle sequence and timing.

Select colors

Select your preferred text and background colors from the built-in color palette.
The background can be set to the default green-screen color or customized according to your needs.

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
The application relies on native fonts available in Windows for different writing systems.
If a required font is missing, the application will notify you before MP4 generation and indicate the required font file name.

The application does not redistribute third-party Windows fonts.

🌐 Supported Languages (76)
Spanish, English, Italian, French, Portuguese, German, Polish, Ukrainian, Russian, Dutch, Chinese, Japanese, Korean, Arabic, Turkish, Persian, Indonesian, Bengali, Urdu, Filipino, Vietnamese, Hindi, Swahili, Romanian, Punjabi-Pakistan, Punjabi-India, Telugu, Malay, Tamil, Hausa, Thai, Greek, Yoruba, Pashto, Sundanese, Kurdish, Burmese, Amharic, Nepali, Zulu, Afrikaans, Hungarian, Serbian, Czech, Swedish, Hebrew, Bulgarian, Albanian, Belarusian, Armenian, Croatian, Danish, Mongolian, Finnish, Slovak, Norwegian, Lombard, Bosnian, Lithuanian, Pangasinan, Macedonian, Slovenian, Galician, Irish, Estonian, Latin, Catalan, Marathi, Sinhala, Gujarati, Quechua, Georgian, Azerbaijani, Lao, Kazakh, and Malayalam.

🧪 Multilingual Testing
The application has been extensively tested across multiple writing systems, including:

Latin

Cyrillic

CJK

RTL Scripts (Arabic, Persian, Urdu, Hebrew, Pashto, Kurdish, Punjabi-Pakistan)

Indic

Thai

Lao

Georgian

Ethiopic

Additional language testing is ongoing to ensure consistent rendering across different Windows font configurations.

📄 Copyright & Credits
© 2026 José Galindo. All rights reserved.

Developed as a professional tool for subtitle automation and multilingual content creation.

Developer: José Galindo

Website: GABRIELS.WORK
