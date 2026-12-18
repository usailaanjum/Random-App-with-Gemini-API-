# Random App with Gemini API

A Streamlit web app that shows what Google's Gemini models can do through the Gemini API on Vertex AI. It covers text generation and multimodal tasks, where the model takes images or video along with a text prompt.

Built while working through a Google Skills lab on developing a Gemini app with Streamlit.

## What the app does

The app has four tabs:

| Tab | What it does |
|---|---|
| **Story** | Writes a short or long story from a character you describe (name, type, personality, location), with the premises you pick (love, adventure, mystery, and so on). The creativity level sets the model's temperature. |
| **Marketing Campaign** | Writes a marketing campaign for a product from its category, target audience, campaign goals, brand voice and budget. |
| **Video Playground** | Sends sample videos to Gemini to describe a scene and suggest similar places, pick out product highlights from an ad, and work out where a street video was filmed. |
| **Image Playground** | Sends sample images to Gemini to recommend a chair that suits a living room, explain how to reset an oven clock from a photo of its control panel, document an ER diagram, and explain a math formula. |

Each result also has a **Prompt** tab that shows exactly what was sent to the model.

### How it works

- `app.py` sets up the Gemini client (`google-genai`, with Vertex AI as the backend), sends logs to Cloud Logging, and builds the four tabs.
- `app_tab1.py` to `app_tab4.py` each build one tab's UI and prompt.
- `response_utils.py` streams the model's response back, using safety settings that block only content rated high-risk.
- The sample images and videos come from the public `gs://cloud-training/OCBL447/gemini-app/` Cloud Storage bucket.

## Running the app

### Prerequisites

- A Google Cloud project with the **Vertex AI API** and **Cloud Logging API** turned on
- Python 3.9 or later
- The [gcloud CLI](https://cloud.google.com/sdk/docs/install), signed in to your account

### 1. Clone the repo

```bash
git clone https://github.com/usailaanjum/Random-App-with-Gemini-API-.git
cd Random-App-with-Gemini-API-
```

### 2. Install dependencies

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install streamlit google-genai google-cloud-logging
```

### 3. Authenticate and set your project

```bash
gcloud auth application-default login
gcloud services enable aiplatform.googleapis.com logging.googleapis.com
export GOOGLE_CLOUD_PROJECT="your-project-id"
```

### 4. Set the model

In `response_utils.py`, set `model=` to a Gemini model ID that your project can use, for example:

```python
model="gemini-2.5-flash",
```

### 5. Start the app

```bash
streamlit run app.py --server.port 8080
```

Then open http://localhost:8080 in your browser. In Cloud Shell, use **Web Preview → Preview on port 8080** instead.
