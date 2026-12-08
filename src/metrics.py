from graph_tool.all import *

# Calculate traditional centrality measures 
def give_index(centrality_array):
    indexed_array = []
    for v in range(0, len(centrality_array)):
        indexed_array.append([v, centrality_array[v]])
    return indexed_array
    
def degree_centrality(graph):
    degrees = []
    if (graph.is_directed()):
        print("DIRECTED!")
        for v in graph.vertices():
            degrees.append(v.in_degree() + v.out_degree())
    else:
        for v in graph.vertices():
            degrees.append(v.out_degree())
    return degrees


def print_vertices(centrality_array):
    #order centrality
    indexed_centrality_array = sorted(give_index(centrality_array), key=lambda item: item[1])
    #print 10 first
    print("\t10 more central:")
    print("\t\t"),
    for i in range(len(indexed_centrality_array)-1, len(indexed_centrality_array)-11, -1):
        print(indexed_centrality_array[i][0]),
        print(","),
    print("\n")
    #print 10 last
    print("\t10 least central:")
    print("\t\t"),
    for i in range(0, 10):
        print(indexed_centrality_array[i][0]),
        print(","),
    print("\n")


######################## 
### print centrality ###
######################## 
myGraph = load_graph("../out/wb_data.gml")
print("\n")

# Degree
print("Degree Centrality")
degree_centrality_array = degree_centrality(myGraph)
print_vertices(degree_centrality_array)
print(degree_centrality_array)

# Betweeness
vert_cent, edge_cent = graph_tool.centrality.betweenness(myGraph)
print("Betweeness Centrality")
print_vertices(vert_cent.a)

# Closeness
vert_closeness = graph_tool.centrality.closeness(myGraph)
print("Closeness Centrality")
print_vertices(vert_closeness.a)

# Katz
vert_katz = graph_tool.centrality.katz(myGraph)
print("Katz Centrality")
print_vertices(vert_katz.a)

# PageRank
vert_pagerank = graph_tool.centrality.pagerank(myGraph)
print("PageRank Centrality")
print_vertices(vert_pagerank.a)