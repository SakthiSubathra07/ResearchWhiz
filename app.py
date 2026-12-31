import os
import tempfile

import gradio as gr
from dotenv import load_dotenv

load_dotenv()
from agents import Orchestrator  # noqa: E402  (must load .env first)


def research(topic, max_results):
    topic = (topic or "").strip()
    if not topic:
        raise gr.Error("Enter a research topic first.")
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise gr.Error("GEMINI_API_KEY is missing. Add it to your .env file and restart.")

    hidden = gr.update(value=None, visible=False)
    try:
        for state in Orchestrator(api_key).run(topic, int(max_results)):
            links = "\n".join(f"{s['id']}. <{s['url']}>" for s in state["sources"])
            download = hidden
            if state["report"]:
                with tempfile.NamedTemporaryFile(
                    "w", suffix=".md", prefix="report_", delete=False, encoding="utf-8"
                ) as f:
                    f.write(state["report"])
                download = gr.update(value=f.name, visible=True)
            yield state["status"], state["report"], state["findings"], links, download
    except Exception as e:
        raise gr.Error(f"Research stopped: {e}")


with gr.Blocks(title="ResearchWhiz") as demo:
    gr.Markdown("# ResearchWhiz\nAsk a question and get a cited research report.")
    topic = gr.Textbox(label="Research topic", lines=2,
                       placeholder="How is satellite radar used to monitor rice crops?")
    count = gr.Slider(3, 10, value=6, step=1, label="Number of sources")
    button = gr.Button("Research", variant="primary")
    status = gr.Textbox(label="Progress", interactive=False)
    with gr.Tab("Report"):
        report = gr.Markdown()
        download = gr.DownloadButton("Download report", visible=False)
    with gr.Tab("Findings"):
        findings = gr.Markdown()
    with gr.Tab("Sources"):
        sources = gr.Markdown()

    outputs = [status, report, findings, sources, download]
    gr.on([button.click, topic.submit], research, [topic, count], outputs)

if __name__ == "__main__":
    demo.queue().launch(theme=gr.themes.Soft(primary_hue="teal"))
