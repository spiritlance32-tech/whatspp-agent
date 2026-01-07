from langgraph.graph import StateGraph

def build_graph():
    graph = StateGraph(dict)
    graph.add_node("extract", lambda s: s)
    graph.add_node("confirm", lambda s: s)
    graph.add_node("execute", lambda s: s)
    graph.set_entry_point("extract")
    return graph.compile()
