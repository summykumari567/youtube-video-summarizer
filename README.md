# 🎥 YouTube Video Summarizer

An AI-powered web application that extracts transcripts from YouTube videos and generates concise summaries using Google's Gemini AI model.

## 🚀 Features

* Extracts transcripts directly from YouTube videos
* Generates AI-powered summaries using Gemini
* Simple and user-friendly Streamlit interface
* Fast and lightweight application
* Supports educational, technical, and informational videos

## 🛠️ Tech Stack

* Python
* Streamlit
* Google Gemini API
* YouTube Transcript API

## 📂 Project Structure

```text
youtube-video-summarizer/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── src/
│   ├── transcript.py
│   ├── summarizer.py
│   └── utils.py
│
├── screenshots/
│   ├── home_page.png
│   └── result_page.png
│
└── sample/
    └── demo_video.txt
```

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/youtube-video-summarizer.git
cd youtube-video-summarizer
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Mac/Linux

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

## 🔑 Gemini API Setup

1. Visit Google AI Studio.
2. Create a Gemini API key.
3. Open `src/summarizer.py`.
4. Replace:

```python
genai.configure(api_key="YOUR_GEMINI_API_KEY")
```

with

```python
genai.configure(api_key="YOUR_API_KEY")
```

## ▶️ Run the Application

```bash
streamlit run app.py
```

The application will open automatically in your browser.

## 📖 How to Use

1. Copy a YouTube video URL.
2. Paste it into the input field.
3. Click **Generate Summary**.
4. View the AI-generated summary instantly.

## 📸 Screenshots

Add screenshots inside the `screenshots` folder.

Example:

* Home Page
* Generated Summary Result

## 💡 Example Use Cases

* Summarize educational lectures
* Extract key points from tutorials
* Review long podcasts quickly
* Create notes from YouTube content
* Save time while learning

## 📦 Requirements

```text
streamlit
google-generativeai
youtube-transcript-api
```

## 🔮 Future Improvements

* Multi-language support
* Download summary as PDF
* Timestamp-based summaries
* Video keyword extraction
* Topic classification
* Audio upload support

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a new branch
3. Commit your changes
4. Push the branch
5. Open a Pull Request

## 📜 License

This project is licensed under the MIT License.

## 👨‍💻 Author

Summy Kumari

GitHub: https://github.com/summykumari567

If you found this project helpful, consider giving it a ⭐ on GitHub.
