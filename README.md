# Automated Video Dubbing App

A Python-based automated video dubbing project that converts Hindi speech into English audio and combines the generated English audio with the original video.

## Project Overview

This project demonstrates an automated video dubbing workflow:

1. Extract audio from a video.
2. Convert speech into a Hindi transcript.
3. Translate the Hindi transcript into English.
4. Generate English audio from the translated text.
5. Combine the English audio with the original video.
6. Export the final dubbed video.

## Technologies Used

- Python
- FFmpeg
- Speech-to-Text
- Machine Translation
- Text-to-Speech
- Audio Processing
- Video Processing

## Project Files

- `main.py` - Main project workflow
- `translate.py` - Translates the Hindi transcript into English
- `transcript.txt` - Hindi speech transcript
- `english_translation.txt` - English translated transcript
- `video.mp4` - Input video
- `hindi_audio.wav` - Extracted Hindi audio
- `english_audio_5min58.wav` - Generated English audio
- `FINAL_SUBMISSION_FIXED.mp4` - Final dubbed video
- `settings.json` - Project configuration

## Requirements

- Python 3.11 or later
- FFmpeg
- Required Python libraries

Install Python dependencies using:

```bash
pip install -r requirements.txt
