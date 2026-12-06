import gradio as gr
import spaces

def health_check():
    return "SUDOGOAT7 Server Online"

with gr.Blocks() as demo:
    gr.Markdown("## SUDOGOAT7 Control Node")
    status = gr.Textbox(value=health_check(), label="Status", interactive=False)
    btn = gr.Button("Ping")
    btn.click(fn=health_check, outputs=status)

demo.launch()
