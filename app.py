import gradio as gr

# Create a simple Gradio interface with just a title
def greet(name):
    return "Hello " + name + "!"

demo = gr.Interface(
    fn=greet,
    inputs="text",
    outputs="text",
    title="My Gradio App"
)

if __name__ == "__main__":
    demo.launch()
