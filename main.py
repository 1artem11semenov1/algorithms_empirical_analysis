import analysis
import learn_and_plot

from Algorithm import Algorithm
import floyd_warshall
import kosaraju
import graph_utils as gu


kosaraju_impl = Algorithm(kosaraju.kosaraju, name="Kosaraju")
floyd_warshall_impl_matrix = Algorithm(floyd_warshall.floyd_warshall_matrix, name="FW-matrix")
floyd_warshall_impl_list = Algorithm(floyd_warshall.floyd_warshall_adjlist, name="FW-adjlist")

analysis.analyze_algo(floyd_warshall_impl_matrix, gu.generate_random_graph_matrix_with_weight)
learn_and_plot.run()