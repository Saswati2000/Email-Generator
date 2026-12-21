"""Application entry point for the Email Generation Agent API."""


from fastapi import FastAPI  # FastAPI framework used to create the web application.
from fastapi.responses import HTMLResponse  # HTML response support for the browser demo.


from app.api.routes import router  # Import API endpoints defined in the routes module.
from ui.demo_page import get_demo_page  # Browser demonstration interface.




# Create the main FastAPI application instance.
app = FastAPI(
    title="Email Generation Agent",
    description="LangChain + LangGraph + FastAPI + GPT-OSS"
)




# Register all JSON API routes under the /api URL prefix.
app.include_router(
    router,
    prefix="/api"
)




# Serve the interactive browser demo from the application root.
@app.get("/", response_class=HTMLResponse, include_in_schema=False)
def home():
    """Return the interactive Email Agent demonstration page."""


    # Reuse the demo response builder to keep UI code separate from routes.
    return get_demo_page()



