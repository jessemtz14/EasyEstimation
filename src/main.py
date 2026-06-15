from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/", response_class = HTMLResponse)
def home():
    return """
    <html>
        <head>
            <title>EasyEstimation</title>
            </head>
            <body>
                <h1>EasyEstimation</h1>
                <p>Home Improvement Estimation Tool</p>

                <nav>
                    <a href = "/materials">Materials</a>
                    <br>
                    <a href = "/estimates/new">Create Estimate </a>
                </nav>
            </body>
    </html>
            
    """

