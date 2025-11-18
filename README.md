AIFA:-AI Feature Impact Analyzer

AIFA is a full-stack, AI-powered tool that transforms natural-language feature requests into detailed software architecture impact reports — similar to what a Senior Software Architect would produce.

This project showcases AI engineering, system design, full-stack development, LLM integration, prompt engineering, and API design, all running fully offline using Llama 3 via Ollama.

How It Works

1. User enters a natural-language feature
2. FastAPI loads a prompt template
3. The prompt is sent to Llama3 locally via subprocess
4. The LLM generates a deep architecture review
5. FastAPI returns structured JSON
6. React displays the formatted analysis
7. Analysis auto-saves as a Markdown doc

No cloud.
No API keys.
100% local.
100% private.
Zero cost.
