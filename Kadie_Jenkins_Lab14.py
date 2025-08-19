class UndirectedGraph:
  def __init__(self):
    self.adj_list = {}
  def add_edge(self, u, v):
    if u not in self.adj_list:
      self.adj_list[u] = []
    if v not in self.adj_list:
      self.adj_list[v]=[]
    if v not in self.adj_list[u]:
      self.adj_list[u].append(v)
    if u not in self.adj_list[v]:
      self.adj_list[v].append(u)
  def node_exists(self, u):
    if u in self.adj_list:
      return True
    else:
      return False
  def edge_exists(self, u, v):
    if u in self.adj_list and v in self.adj_list[u]:
      return True
    else:
      return False
  def get_neighbors(self, u):
    if u in self.adj_list:
      return self.adj_list[u]
  def get_edge_destiny(self):
    n = len(self.adj_list)
    if n <= 1:
      return 0
    total_possible_edges = (n * (n-1)) // 2
    actual_edges = sum(len(values) for values in self.adj_list.values()) // 2
    return actual_edges / total_possible_edges
  def is_complete(self):
    if self.get_edge_destiny() == 1.0:
      return True
    else:
      return False

graph = UndirectedGraph()
graph.add_edge(0,1)
graph.add_edge(0,2)
graph.add_edge(1,2)
graph.add_edge(2,3)

print()

print(graph.node_exists(1))
print(graph.node_exists(10))

print(graph.edge_exists(1,2))
print(graph.edge_exists(1,3))

print(graph.get_neighbors(1))

print(graph.get_edge_destiny())

print(graph.is_complete())

print()