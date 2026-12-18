import streamlit as st
from google import genai
from google.genai import types
from response_utils import *
import logging

# render the Image Playground tab with multiple child tabs
def render_image_playground_tab(client: genai.Client):

    recommendations, screens, diagrams, equations = st.tabs(["Furniture recommendation", "Oven instructions", "ER diagrams", "Math reasoning"])

    config = types.GenerateContentConfig(
        temperature=0.1,
        max_output_tokens=4096,
    )
    with recommendations:
        room_image_uri = "gs://cloud-training/OCBL447/gemini-app/images/living_room.jpeg"
        chair_1_image_uri = "gs://cloud-training/OCBL447/gemini-app/images/chair1.jpeg"
        chair_2_image_uri = "gs://cloud-training/OCBL447/gemini-app/images/chair2.jpeg"
        chair_3_image_uri = "gs://cloud-training/OCBL447/gemini-app/images/chair3.jpeg"
        chair_4_image_uri = "gs://cloud-training/OCBL447/gemini-app/images/chair4.jpeg"

        room_image_url = "https://storage.googleapis.com/"+room_image_uri.split("gs://")[1]
        chair_1_image_url = "https://storage.googleapis.com/"+chair_1_image_uri.split("gs://")[1]
        chair_2_image_url = "https://storage.googleapis.com/"+chair_2_image_uri.split("gs://")[1]
        chair_3_image_url = "https://storage.googleapis.com/"+chair_3_image_uri.split("gs://")[1]
        chair_4_image_url = "https://storage.googleapis.com/"+chair_4_image_uri.split("gs://")[1]        

        room_image = types.Part.from_uri(file_uri=room_image_uri, mime_type='image/jpeg')
        chair_1_image = types.Part.from_uri(file_uri=chair_1_image_uri,mime_type='image/jpeg')
        chair_2_image = types.Part.from_uri(file_uri=chair_2_image_uri,mime_type='image/jpeg')
        chair_3_image = types.Part.from_uri(file_uri=chair_3_image_uri,mime_type='image/jpeg')
        chair_4_image = types.Part.from_uri(file_uri=chair_4_image_uri,mime_type='image/jpeg')

        st.image(room_image_url,width=350, caption="Image of a living room")
        st.image([chair_1_image_url,chair_2_image_url,chair_3_image_url,chair_4_image_url],width=200, caption=["Chair 1","Chair 2","Chair 3","Chair 4"])

        st.write("Our expectation: Recommend a chair that would complement the given image of a living room.")
        prompt_list = ["Consider the following chairs:",
                    "chair 1:", chair_1_image,
                    "chair 2:", chair_2_image,
                    "chair 3:", chair_3_image, "and",
                    "chair 4:", chair_4_image, "\n",
                    "Determine which chair would be suitable for the following room:",
                    room_image
            ]

        tab1, tab2 = st.tabs(["Response", "Prompt"])
        generate_image_description = st.button("Generate recommendation", key="generate_image_description")
        with tab1:
            if generate_image_description and prompt_list:
                with st.spinner("Generating recommendation using Gemini..."):
                    response = get_gemini_response(client, prompt_list, config)
                    st.markdown(response)
                    logging.info(response)
        with tab2:
            st.write("Prompt used:")
            st.text(prompt_list)