import networkx as nx
import matplotlib.pyplot as plt # type: ignore
import json
def get_graph():
    G = nx.Graph()
    G.add_node("1")
    G.add_node("2")
    G.add_node("3")
    G.add_edge("1", "2")
    G.add_edge("2", "3")
    return G

def plot_graph(G):
    plt.figure(figsize=(10, 10))
    nx.draw(G, with_labels=True)
    plt.show()

def get_graph_json(G):
    return json.dumps(nx.node_link_data(G), indent=4)