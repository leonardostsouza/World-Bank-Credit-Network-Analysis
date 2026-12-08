# Convert World Bank dataset into country-level data
from graph_tool.all import *
import csv
import os

######## INFORMATION INDEX ########

FISCAL_YEAR = 0
BORROWER_COUNTRY = 1
BORROWER_COUNTRY_CODE = 2
SUPPLIER_COUNTRY = 3
SUPPLIER_COUNTRY_CODE = 4
AMOUNT = 5

######## USEFUL VARIABLES ########

data_file = '../data/Major_Contract_Awards.csv'
output_file = '../out/wb_data.gml'
output_graph = '../out/g.png'

node_list = []
edge_list = []
aux_edge_list = []

g = Graph(directed=True)


######## READ CSV ########
with open(data_file, 'rb') as wb_data:
	fileReader = csv.reader(wb_data)
	for row in fileReader:

		borrowerId = -1
		supplierId = -1

		# look for countries
		newCountry = True
		for country in node_list:
			if (country['code'] == row[BORROWER_COUNTRY_CODE]):
				newCountry = False
				borrowerId = country['id']
		if(newCountry):
			country_entry = {'id':len(node_list), 'name':row[BORROWER_COUNTRY], 'code':row[BORROWER_COUNTRY_CODE]}
			node_list.append(country_entry)
			borrowerId = country_entry['id']


		if(row[BORROWER_COUNTRY_CODE] != row[SUPPLIER_COUNTRY_CODE]):
			newCountry = True
			for country in node_list:
				if (country['code'] == row[SUPPLIER_COUNTRY_CODE]):
					newCountry = False
					supplierId = country['id']
			if(newCountry):
				country_entry = {'id':len(node_list), 'name':row[SUPPLIER_COUNTRY], 'code':row[SUPPLIER_COUNTRY_CODE]}
				node_list.append(country_entry)
				supplierId = country_entry['id']
		else:
			supplierId = borrowerId

			
		#include edges
		edge = {'source':supplierId, 'target':borrowerId, 'weight':row[AMOUNT], 'year':row[FISCAL_YEAR]}
		aux_edge_list.append(edge)


######## JOIN EDGES ########
for n1 in node_list:
	for n2 in node_list:

		w = 0.0
		supplierId = n1['id']
		borrowerId = n2['id']

		for edge in aux_edge_list:
			if ((edge['source'] == supplierId) and (edge['target'] == borrowerId)):
				w = w + float(edge['weight'])

		if (w > 0):
			new_edge = {'source':supplierId, 'target':borrowerId, 'weight':w}
			edge_list.append(new_edge)


######## WRITE GRAPH ########
country_name = g.new_vertex_property("string")
country_code = g.new_vertex_property("string")
edge_weight = g.new_edge_property("double")

g.vertex_properties["name"] = country_name
g.vertex_properties["code"] = country_code
g.edge_properties["weight"] = edge_weight

for node in node_list:
	n = g.add_vertex()
	country_name[n] = node['name']
	country_code[n] = node['code']

for edge in edge_list:
	e = g.add_edge(g.vertex(edge['source']), g.vertex(edge['target']))
	edge_weight[e] = edge['weight']/1000000



######## WRITE GML ########
g.save(output_file)



######## DRAW GRAPH ########

graph_draw(g, vertex_text=country_code, edge_text=edge_weight, vertex_font_size=18, output_size=(5000, 5000), output= output_graph)
# graph_draw(g, vertex_text=g.vertex_index, vertex_font_size=40, output_size=(5000, 5000), output= "../out/g.png")


######## DEBUG LOGS ########
edge_list = aux_edge_list
for edge in edge_list:
	print(edge)
print(aux_edge_list)
print('\n\n')
for node in node_list:
	print(node)
print(node_list)

print("done")