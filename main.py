from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from graph import get_graph, plot_graph
app = FastAPI(
    title="Graph Chat",
    description="A simple chat application",
    version="0.1.0"
)



@app.get("/")
def read_root():
    return {"message": "Hello, World!"}


@app.get("/chat")
def chat():
    G = get_graph()
    plot_graph(G)
    return {"message": "Graph Chat!", "graph": G}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)