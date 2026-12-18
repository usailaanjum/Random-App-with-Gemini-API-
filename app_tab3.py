import streamlit as st
from google import genai
from google.genai import types
from response_utils import *
import logging

# render the Video Playground tab with multiple child tabs
def render_video_playground_tab(client: genai.Client):

    video_desc, video_highlights, video_geoloc = st.tabs(["Video description", "Video highlights", "Video geolocation"])

    config = types.GenerateContentConfig(
            temperature=0.1,
            max_output_tokens=4096,
    )

    with video_desc:
        video_desc_uri = "gs://cloud-training/OCBL447/gemini-app/videos/mediterraneansea.mp4"
        video_desc_url = "https://storage.googleapis.com/"+video_desc_uri.split("gs://")[1]            

        video_desc_vid = types.Part.from_uri(file_uri=video_desc_uri, mime_type='video/mp4')
        st.video(video_desc_url)
        st.write("Generate a description of the video.")

        prompt = """Describe what is happening in the video and answer the following questions: \n
                - What am I looking at?
                - Where should I go to see it?
                - What are other top 5 places in the world that look like this?
                """

        tab1, tab2 = st.tabs(["Response", "Prompt"])
        video_desc_description = st.button("Generate video description", key="video_desc_description")
        with tab1:
            if video_desc_description and prompt:
                with st.spinner("Generating video description"):
                    response = get_gemini_response(client, [prompt, video_desc_vid], config)
                    st.markdown(response)
                    logging.info(response)
        with tab2:
            st.write("Prompt used:")
            st.write(prompt,"\n","{video_data}")
