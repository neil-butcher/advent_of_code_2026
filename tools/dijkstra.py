
def dijkstra(edges_of_node, start_node,  end_node=None):

    reached_nodes = {}
    unresolved_reached_nodes = []

    reached_nodes[start_node] = 0
    unresolved_reached_nodes.append(start_node)

    while len(unresolved_reached_nodes) > 0:
        unresolved_reached_nodes.sort(
            key=lambda node: reached_nodes[node])
        node = unresolved_reached_nodes[0]
        if (node is end_node):
            break
        unresolved_reached_nodes.remove(node)
        for c, next_node in edges_of_node(node):
            if next_node in reached_nodes:
                reached_nodes[next_node] = min(reached_nodes[next_node], reached_nodes[node] +c)
            else:
                reached_nodes[next_node] = reached_nodes[node] +c
                unresolved_reached_nodes.append(next_node)

    return reached_nodes

def astar(edges_of_node, start_node,  end_node=None, heuristic =(lambda node: 0)):
    import heapq

    reached_nodes = {}
    reached_nodes[start_node] = 0

    def sort_method(node):
        return heuristic(node)+reached_nodes[node]

    unresolved_reached_nodes = [(sort_method(start_node), 0, start_node)]

    while unresolved_reached_nodes:
        sort_key, cost, node = heapq.heappop(unresolved_reached_nodes)
        if cost > reached_nodes[node]:
            continue  # stale entry, a cheaper route to node was found later
        if (node == end_node):
            break
        for c, next_node in edges_of_node(node):
            new_cost = cost + c
            if next_node not in reached_nodes or new_cost < reached_nodes[next_node]:
                reached_nodes[next_node] = new_cost
                heapq.heappush(unresolved_reached_nodes,
                               (sort_method(next_node), new_cost, next_node))

    return reached_nodes