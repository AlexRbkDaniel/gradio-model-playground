# Import the necessary packages
import os

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
import gradio as gr

load_dotenv()

# Initialize the OpenAI model
llm = ChatOpenAI(
    model=os.environ["OPENAI_MODEL_ID"],
    max_tokens=256,
    temperature=0.5
)

# Get the query from the user input
query = input("Please enter your query: ")

# Print the generated response
print(llm.invoke([HumanMessage(content=query)]).content)

# Function to generate a response from the model
def generate_response(prompt_txt):
    generated_response = llm.invoke(prompt_txt)
    return generated_response

# Create Gradio interface
chat_application = gr.Interface(
    fn=generate_response,
    flagging_mode="never",
    inputs=gr.Textbox(label="Input", lines=2, placeholder="Type your question here..."),
    outputs=gr.Textbox(label="Output"),
    title="Watsonx.ai Chatbot",
    description="Ask any question and the chatbot will try to answer."
)

# Launch the app
chat_application.launch(server_name="127.0.0.1", server_port= 7860)
