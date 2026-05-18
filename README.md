# AI Notes Generator

AI Notes Generator is a Streamlit app that turns lecture audio or video into clean study notes. The app uses Whisper for transcription, a RAG pipeline for retrieving useful content, and OpenAI to generate structured notes.

I built this mainly to make studying from long classes or recorded sessions easier. Instead of manually writing everything down, you can upload an audio or video file and get a summary, key points, important concepts, and easy-to-remember points.

## Features

- Upload audio or video files
- Transcribe speech using Whisper
- Split the transcript into chunks
- Create embeddings and store them in FAISS
- Retrieve useful content from the transcript
- Generate notes using OpenAI
- Search inside the summary text
- Get point-wise memory tips
- Clean gold-themed Streamlit interface

## Tech Used

- Python
- Streamlit
- OpenAI API
- OpenAI Whisper
- LangChain
- Hugging Face embeddings
- FAISS
- MoviePy

## Project Structure

```text
ainotesrag/
├── app.py              # Streamlit frontend
├── generator.py        # OpenAI note generation
├── transcription.py    # Audio/video transcription
├── chunking.py         # Text splitting
├── embeddings.py       # Embedding model
├── vectorstore.py      # FAISS vector store
├── retrieval.py        # Document retrieval
├── requirements.txt    # Python dependencies
└── .streamlit/         # Streamlit config files
```

## How To Run

1. Install the requirements:

```bash
pip install -r requirements.txt
```

2. Run the Streamlit app:

```bash
streamlit run app.py
```

3. Open the local URL shown by Streamlit.

4. Enter your OpenAI API key, upload an audio or video file, and click **Submit**.

## Notes

- The app expects an OpenAI API key from the user interface.
- Do not commit real API keys.
- Large generated files, logs, cache folders, and local ffmpeg binaries are ignored.

## Supported File Types

- MP3
- WAV
- MP4
- MKV
- AVI
- MPEG4

## Output

After processing, the app shows:

- AI Notes Generator output
- Searchable summary text
- Easy point-wise memory tips

## Author

Shaik Imran Nazeer
