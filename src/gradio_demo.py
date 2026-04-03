import gradio

def add_two_numbers(num1: int, num2: int):
    return num1 + num2

def add_two_texts(text1: str, text2: str):
    return text1 + ' ' + text2


numbers_interface = gradio.Interface(
    fn=add_two_numbers,
    inputs=[gradio.Number(), gradio.Number()],
    outputs=gradio.Number()
)

texts_interface = gradio.Interface(
    fn=add_two_texts,
    inputs=[gradio.Textbox(), gradio.Textbox()],
    outputs=gradio.Textbox()
)

demo = gradio.TabbedInterface(
    [numbers_interface, texts_interface],
    tab_names=["Add Numbers", "Add Texts"]
)

demo.launch(server_name="127.0.0.1", server_port=7860)
