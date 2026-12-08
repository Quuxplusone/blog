import random
import statistics
from collections import deque

COLORS = "abcdefg"
SIZES = "123"

# The 40 board positions, numbered 0 through 39.
#
# Positions 0..29 are the 30 outer/side spaces.
# Positions 30..39 are the 10 inner spaces.
NEIGHBORS = [
  [29, 1],
  [0, 2, 30],
  [1, 3],
  [2, 4],
  [3, 5, 31],
  [4, 6],
  [5, 7],
  [6, 8, 32],
  [7, 9],
  [8, 10],
  [9, 11, 33],
  [10, 12],
  [11, 13],
  [12, 14, 34],
  [13, 15],
  [14, 16],
  [15, 17, 35],
  [16, 18],
  [17, 19],
  [18, 20, 36],
  [19, 21],
  [20, 22],
  [21, 23, 37],
  [22, 24],
  [23, 25],
  [24, 26, 38],
  [25, 27],
  [26, 28],
  [27, 29, 39],
  [28, 0],
  [39, 31, 1],
  [30, 32, 4],
  [31, 33, 7],
  [32, 34, 10],
  [33, 35, 13],
  [34, 36, 16],
  [35, 37, 19],
  [36, 38, 22],
  [37, 39, 25],
  [38, 30, 28],
]
EDGES = [(a,b) for a in range(40) for b in NEIGHBORS[a] if a < b]

def generate_hamiltonian_paths():
  path = [0] * 40

  def walk(vertex, used, seen):
    path[used - 1] = vertex
    if used == 40:
      if path[0] < path[39]:
        yield path.copy()
      return
    for nxt in NEIGHBORS[vertex]:
      if nxt not in seen:
        yield from walk(nxt, used + 1, seen | {nxt})

  for i in range(40):
    yield from walk(i, 1, {i})

HAMILTONIAN_PATHS = list(generate_hamiltonian_paths())
assert len(HAMILTONIAN_PATHS) == 60


# ============================================================
# Pieces
# ============================================================

def color(piece):
  return piece[0]

def size(piece):
  return piece[1]

def parse_state(text):
  state = tuple(text.split())
  assert len(state) == 40
  for piece in state:
    assert len(piece) == 2 and piece[0] in COLORS and piece[1] in SIZES
  return state

def print_board(state):
  return " ".join(state)


# ============================================================
# Components
# ============================================================

def components(state):
  """
  Return the connected components, grouped by color.
  result[c] is a list of sets of positions.
  """

  result = {c: [] for c in COLORS}
  seen = set()

  for start in range(40):
    if start in seen:
      continue

    c = color(state[start])
    component = set()
    queue = [start]
    seen.add(start)

    while queue:
      p = queue.pop()
      component.add(p)
      for n in NEIGHBORS[p]:
        if n not in seen and color(state[n]) == c:
          seen.add(n)
          queue.append(n)
    result[c].append(component)
  return result

def component_count(state):
  return sum(len(x) for x in components(state).values())

def is_solved(state):
  return all(len(x) <= 1 for x in components(state).values())

def color_positions(state, c):
  return {i for i, piece in enumerate(state) if color(piece) == c}


# ============================================================
# Moves
# ============================================================

def legal_move(state, a, b):
  return color(state[a]) == color(state[b]) or size(state[a]) == size(state[b])

def legal_moves(state):
  for a in range(40):
    for b in range(a + 1, 40):
      if legal_move(state, a, b):
        yield a, b

def swap(state, a, b):
  assert legal_move(state, a, b)
  state = list(state)
  state[a], state[b] = state[b], state[a]
  return tuple(state)


# ============================================================
# Target generation and scoring
# ============================================================

def target_score(state, target, present, inventory):
  fixed = 0
  destination_sizes = [[0] * 3 for _ in range(7)]
  flow = [[[0] * 3 for _ in range(7)] for _ in range(7)]
  for i, piece in enumerate(state):
    c = COLORS.index(color(piece))
    s = int(size(piece)) - 1
    w = COLORS.index(target[i])
    destination_sizes[w][s] += 1
    if c == w:
      fixed += 1
    else:
      flow[c][w][s] += 1
  surplus = sum(
    max(0, destination_sizes[c][s] - inventory[c][s])
    for c in present for s in range(3)
  )
  reciprocal = 0
  any_size = 0
  for c in present:
    for d in present:
      if c >= d:
        continue
      forward = sum(flow[c][d])
      backward = sum(flow[d][c])
      reciprocal += sum(min(flow[c][d][s], flow[d][c][s]) for s in range(3))
      any_size += min(forward, backward)
  return 9 * fixed - 4 * surplus + 5 * reciprocal + 2 * any_size

def target_candidates(state):
  counts = [sum(color(p) == c for p in state) for c in COLORS]
  present = [i for i, n in enumerate(counts) if n]
  inventory = [[0] * 3 for _ in range(7)]
  for p in state:
    inventory[COLORS.index(color(p))][int(size(p)) - 1] += 1
  candidates = {}
  for path in HAMILTONIAN_PATHS:
    for size_penalty in (1, 4):
      score = [[0] * 41 for _ in range(7)]
      for c in present:
        for pos in range(41 - counts[c]):
          matches = 0
          count_size = [0] * 3
          for j in range(pos, pos + counts[c]):
            p = state[path[j]]
            if color(p) == COLORS[c]:
              matches += 1
            count_size[int(size(p)) - 1] += 1
          shortage = sum(
            max(0, count_size[s] - inventory[c][s])
            for s in range(3)
          )
          score[c][pos] = 8 * matches - size_penalty * shortage
      orders = []
      def visit(order, offset, value):
        if len(order) == len(present):
          orders.append((value, order[:]))
          return
        for c in present:
          if c not in order:
            visit(order + [c], offset + counts[c], value + score[c][offset])
      visit([], 0, 0)
      orders.sort(key=lambda x: x[0], reverse=True)
      for _, order in orders[:10]:
        target = [''] * 40
        offset = 0
        for c in order:
          for _ in range(counts[c]):
            target[path[offset]] = COLORS[c]
            offset += 1
        target = tuple(target)
        value = target_score(state, target, present, inventory)
        if target not in candidates or value > candidates[target]:
          candidates[target] = value
  return sorted(candidates.items(), key=lambda x: x[1], reverse=True)


# ============================================================
# Moving pieces toward a target
# ============================================================

def target_matches(state, target):
  return sum(color(state[i]) == target[i] for i in range(40))

def move_to_target(state, target, route):
  while not is_solved(state):
    current = target_matches(state, target)
    candidates = []
    for a, b in legal_moves(state):
      new_state = swap(state, a, b)
      gain = target_matches(new_state, target) - current
      if gain > 0:
        candidates.append((gain, component_count(new_state), [(a, b)], new_state))
    for a in range(40):
      if color(state[a]) == target[a]:
        continue
      wanted = target[a]
      for b in range(40):
        if a == b or color(state[b]) != wanted:
          continue
        if size(state[a]) == size(state[b]):
          continue
        for d in range(40):
          if d == a or d == b:
            continue
          if color(state[d]) != color(state[a]):
            continue
          if size(state[d]) != size(state[b]):
            continue
          first = swap(state, a, d)
          second = swap(first, a, b)
          gain = target_matches(second, target) - current
          if gain > 0:
            candidates.append((gain, component_count(second), [(a, d), (a, b)], second))
    if not candidates:
      return None
    best_gain = max(x[0] for x in candidates)
    candidates = [x for x in candidates if x[0] == best_gain]
    best_components = min(x[1] for x in candidates)
    candidates = [x for x in candidates if x[1] == best_components]
    _, _, moves, state = random.choice(candidates)
    route.extend(moves)
  return state


# ============================================================
# Route validation and shortening
# ============================================================

def replay(initial, route):
  state = tuple(initial)
  for a, b in route:
    if not legal_move(state, a, b):
      return None
    state = swap(state, a, b)
  return state

def shorten_route(initial, route):
  route = route[:]
  changed = True
  while changed:
    changed = False
    for i in range(len(route)):
      candidate = route[:i] + route[i + 1:]
      result = replay(initial, candidate)
      if result is not None and is_solved(result):
        route = candidate
        changed = True
        break
  return route


# ============================================================
# Complete heuristic solver
# ============================================================

def solve(initial):
  assert not is_solved(initial)
  initial = tuple(initial)
  candidates = target_candidates(initial)
  if not candidates:
    return None
  print("found", len(candidates), "candidates")
  best_route = None
  for target, _ in candidates[:100]:
    route = []
    result = move_to_target(initial, target, route)
    if result is None or not is_solved(result):
      continue
    route = shorten_route(initial, route)
    if best_route is None or len(route) < len(best_route):
      best_route = route
  return best_route


# ============================================================
# Main
# ============================================================

def generate_random_board(seed):
  random.seed(seed)
  bag = [c+s for c in 'abcdefg' for s in '123' for i in '123']
  while True:
    random.shuffle(bag)
    initial = parse_state(' '.join(bag[:40]))
    if component_count(initial) == 40:
      break
  return initial


if __name__ == "__main__":
  initial_boards = [
    generate_random_board(i) for i in range(1000)
  ]

  successes = []
  failures = 0
  for i in range(1000):
    initial = initial_boards[i]
    random.seed(0)

    # Here's a board that definitely takes 24 moves (this solver solves it in 26 moves):
    # initial = parse_state('d1 c1 e1 d1 a1 g1 f1 c1 e2 c2 b2 a2 b2 f2 d2 a2 d2 g3 f3 e3 f3 g3 b3 d3 b3 e3 a3 c3 b1 g1 f1 b1 f2 g2 e2 c2 a3 d3 c3 a1')
    # The 24-move solution: (18,23) (4,29) (8,35) (28,39) (25,36) (25,27) (1,8) (1,11) (0,14) (0,15) (6,20) (6,21) (10,22) (10,25) (22,32) (12,24) (12,38) (13,30) (24,30) (4,33) (2,33) (3,37) (3,17) (13,37)

    print("Initial board:", print_board(initial))
    print("Initial components:", component_count(initial))

    route = solve(initial)

    if route is None:
      print("No solution found by the heuristic.")
      failures += 1
    else:
      successes += [len(route)]
      print("=" * 60)
      print(f"BEST SOLUTION: {len(route)} moves")
      print("=" * 60)
      state = initial
      for number, (a, b) in enumerate(route, 1):
        print("%2d. swap %02d (%s) <-> %02d (%s)" % (number, a, state[a], b, state[b]))
        state = swap(state, a, b)
      print("Solved:", is_solved(state))
      print("Final components:", component_count(state))

    print("So far: %d/%d solved, in %.02f moves (std=%.02f), worst case %d moves\nvalues=%r" % (
      len(successes), len(successes)+failures,
      statistics.mean(successes), statistics.stdev(successes) if len(successes) >= 3 else 0.0,
      max(successes), successes)
    )
