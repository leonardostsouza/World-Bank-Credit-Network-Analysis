from graph_tool.all import *

TOL = 0.0001

#WB Centrality
def wbCentrality():

    # get relevant properties    
    wb_centr = g.new_vertex_property("double")
    g.vertex_properties["centrality"] = wb_centr

    weight = g.edge_properties["weight"]

    # initialize parameters
    alpha0 = 0.1
    alpha1 = 0.00001
    alpha2 = 0.001

    beta = 1

    #initialize centrality
    for v in g.vertices():
        wb_centr[v] = beta

    # flag to tell if the algorithm must continue running
    continueFlag = True  
    i = 0

    while (continueFlag):
        continueFlag = False

        #computes centrality for all vertices
        for v in g.vertices():

            #computes sum of neighbors centrality
            vicinity_centrality = 0
            w_out = 0
            
            for e in v.out_edges():

                w_out = w_out + weight[e]

                #computes dividing factor
                target_in_weight = 0
                for e2 in e.target().in_edges():
                    target_in_weight = target_in_weight + weight[e2]

                #computes cumulative neighbours centrality
                vicinity_centrality = vicinity_centrality + (weight[e] * wb_centr[e.target()] / target_in_weight)


            #write new vertex centrality
            old_centrality = wb_centr[v]
            wb_centr[v] = beta + ((alpha0 + (alpha1 * w_out) + (alpha2 * e.target().out_degree())) * vicinity_centrality)

            if((wb_centr[v] - old_centrality) > TOL):
                continueFlag = True

    centr_list = [] 
    for v in g.vertices():
        centr_list.append([int(v), wb_centr[v]])

    return centr_list


############# MAIN METHOD #############
g = load_graph("../out/wb_data.gml")

# remove Marshal Islands for this assignment.
# This is the only separate vertex in the dataset, so it is not relevant 
# for centrality measurement
g.remove_vertex(g.vertex(220))


result = wbCentrality()
result.sort(key=lambda tup: tup[1], reverse=True)

itt = 1
for item in result:
    print str(itt) + " " + str(item[0]) + " " + str(item[1])
    itt = itt + 1

