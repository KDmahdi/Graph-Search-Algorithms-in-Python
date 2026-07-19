import heapq

graph = {
    'Ferdowsi Square': {'Delgosha': 0.7, 'Kashani': 1.2, 'Azadegan Square': 1.8, 'SarabGhanbar': 3.2},
    'Delgosha': {'Ferdowsi Square': 0.7, 'Pirozi': 1.5},
    'Kashani': {'Ferdowsi Square': 1.2, 'AshrafiEsfahani': 1.2, 'Rajaee': 1.4},
    'Azadegan Square': {'Ferdowsi Square': 1.8, 'Jalalieh': 2.3, 'Mahidasht': 14.6},
    'Pirozi': {'Delgosha': 1.5, 'ImamKhomaini': 9.6, 'SarabGhanbar': 3.3},
    'AshrafiEsfahani': {'Kashani': 1.2},
    'Rajaee': {'Kashani': 1.4, 'Jalalieh': 0.2},
    'SarabGhanbar': {'Ferdowsi Square': 3.2, 'Pirozi': 3.3, 'Halashi': 18.2},
    'ImamKhomaini': {'Pirozi': 9.6, 'SayadShirazi': 2.6},
    'Jalalieh': {'Rajaee': 0.2, 'Azadegan Square': 2.3, 'Beltway': 0.5},
    'Mahidasht': {'Azadegan Square': 14.6, 'Halashi': 16},
    'Halashi': {'SarabGhanbar': 18.2, 'Mahidasht': 16},
    'SayadShirazi': {'ImamKhomaini': 2.6, 'ZakariayRazi': 2.3},
    'Beltway': {'Jalalieh': 0.5, 'Rodaki': 9.3},
    'ZakariayRazi': {'SayadShirazi': 2.3, 'Rodaki': 2.6, 'RaziUniversity': 0.3},
    'Rodaki': {'Beltway': 9.3, 'ZakariayRazi': 2.6},
    'RaziUniversity': {'ZakariayRazi': 0.3}
}


heuristic = {
    'RaziUniversity': 0.0,
    'ZakariayRazi': 0.2,
    'Rodaki': 2.5,
    'SayadShirazi': 2.5,
    'ImamKhomaini': 5.0,
    'Beltway': 11.5,
    'Jalalieh': 12.0,
    'Rajaee': 12.5,
    'Kashani': 13.5,
    'Azadegan Square': 14.5,
    'AshrafiEsfahani': 15.0,
    'Pirozi': 14.0,
    'Delgosha': 15.0,
    'Ferdowsi Square': 16.0,
    'SarabGhanbar': 19.0,
    'Mahidasht': 28.0,
    'Halashi': 44.0
}


def bfs(graph, start, goal):
    queue = [(start, [start], 0)] 
    visited = set()
    
    while queue:
        node, path, cost = queue.pop(0) 
        if node == goal:
            return path, cost
            
        if node not in visited:
            visited.add(node)
            for neighbor, weight in graph[node].items():
                if neighbor not in visited:
                    queue.append((neighbor, path + [neighbor], cost + weight))
    return None, 0



def dfs(graph, start, goal):
    stack = [(start, [start], 0)]
    visited = set()
    
    while stack:
        node, path, cost = stack.pop() 
        if node == goal:
            return path, cost
            
        if node not in visited:
            visited.add(node)
            for neighbor, weight in graph[node].items():
                if neighbor not in visited:
                    stack.append((neighbor, path + [neighbor], cost + weight))
    return None, 0


def ucs(graph, start, goal):
    pq = [(0, start, [start])] 
    visited = set()
    
    while pq:
        cost, node, path = heapq.heappop(pq)
        
        if node == goal:
            return path, cost
            
        if node not in visited:
            visited.add(node)
            for neighbor, weight in graph[node].items():
                if neighbor not in visited:
                    heapq.heappush(pq, (cost + weight, neighbor, path + [neighbor]))
    return None, 0



def a_star(graph, start, goal, heuristic):
    pq = [(heuristic[start], 0, start, [start])]
    visited = set()
    
    while pq:
        f_cost, g_cost, node, path = heapq.heappop(pq)
        
        if node == goal:
            return path, g_cost
            
        if node not in visited:
            visited.add(node)
            for neighbor, weight in graph[node].items():
                if neighbor not in visited:
                    new_g_cost = g_cost + weight
                    new_f_cost = new_g_cost + heuristic[neighbor]
                    heapq.heappush(pq, (new_f_cost, new_g_cost, neighbor, path + [neighbor]))
    return None, 0


def hill_climbing(graph, start, goal, heuristic):
    current_node = start
    path = [current_node]
    total_cost = 0
    
    while current_node != goal:
        neighbors = graph[current_node]
        if not neighbors:
            break
            

        next_node = None
        min_h = heuristic[current_node] 
        step_cost = 0
        
        for neighbor, weight in neighbors.items():
            if heuristic[neighbor] < min_h:
                min_h = heuristic[neighbor]
                next_node = neighbor
                step_cost = weight
                
        if next_node is None:
            return path, total_cost, "Gire Karde (Local Maxima)"
            
        path.append(next_node)
        total_cost += step_cost
        current_node = next_node
        
    return path, total_cost, "Resid Be Hadaf"




start_node = 'Ferdowsi Square'
goal_node = 'RaziUniversity'

print("========================================================")

# BFS
path, cost = bfs(graph, start_node, goal_node)
print(f" BFS:\nMasir: {' -> '.join(path)}\nHazine: {cost}\n")

#DFS
path, cost = dfs(graph, start_node, goal_node)
print(f" DFS:\nMasir: {' -> '.join(path)}\nHazine: {cost}\n")

#UCS
path, cost = ucs(graph, start_node, goal_node)
print(f" UCS:\nMasir: {' -> '.join(path)}\nHazine: {round(cost, 2)}\n")

#A*
path, cost = a_star(graph, start_node, goal_node, heuristic)
print(f" A*:\nMasir: {' -> '.join(path)}\nHazine: {round(cost, 2)}\n")

# Hill Climbing
path, cost, status = hill_climbing(graph, start_node, goal_node, heuristic)
print(f" Hill Climbing:\nMasir: {' -> '.join(path)}\nHazine: {round(cost, 2)} \nVaziat: {status}\n")
print("=========================================================================================")