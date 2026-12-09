# Youtube: https://youtu.be/eSL9-vEKpHo

import argparse, math, sys, re, functools, operator, itertools, heapq
from collections import defaultdict, Counter, deque
#sys.setrecursionlimit(100000000)
#A = list(map(int, input().split()))
#T = int(input())

def read_lines(f):
	while True:
		line = f.readline()
		if not line:
			break
		assert line[-1] == '\n'
		yield line[:-1]

def main():
	parser = argparse.ArgumentParser()
	parser.add_argument('-1', '--one', action='store_true', help='Only part 1')
	parser.add_argument('-2', '--two', action='store_true', help='Only part 2')
	parser.add_argument('input_file', nargs='?')
	args = parser.parse_args()
	if args.input_file is not None:
		f = open(args.input_file)
	else:
		f = sys.stdin
	lines = list(read_lines(f))
	if not args.two:
		print(part_1(lines))
	if not args.one:
		print(part_2(lines))

DIRECTIONS = [(0, 1), (1, 0), (0, -1), (-1, 0)]

def get_time(board):
	base_dict = {
		'|': 2,
		'-': 3,
		'F': 5,
		'7': 7,
		'L': 11,
		'J': 13,
		'.': 0,
		'#': 0,
	}
	ans = 0
	for index, i in enumerate(board):
		for jndex, j in enumerate(i):
			ans += (1 + index + 1000 * jndex) * base_dict[j]
	return ans

def get_neighbors(board, i, j):
	if board[i][j] == '|':
		return {(i - 1, j), (i + 1, j)}
	elif board[i][j] == '-':
		return {(i, j - 1), (i, j + 1)}
	elif board[i][j] == 'F':
		return {(i + 1, j), (i, j + 1)}
	elif board[i][j] == '7':
		return {(i + 1, j), (i, j - 1)}
	elif board[i][j] == 'L':
		return {(i - 1, j), (i, j + 1)}
	elif board[i][j] == 'J':
		return {(i - 1, j), (i, j - 1)}
	else:
		return None

def is_connectable(board, si, sj, di, dj):
	# Whether di connects to si ('.')
	# 2: always connects; 1: can connect; 0: never connects
	Bi = range(len(board))
	Bj = range(len(board[0]))
	assert si in Bi and sj in Bj
	assert board[si][sj] == '.'
	if not (di in Bi and dj in Bj):
		return 0
	elif board[di][dj] == '.':
		return 1
	elif board[di][dj] == '#':
		return 0
	elif (si, sj) in get_neighbors(board, di, dj):
		return 2
	else:
		return 0

def part_1(lines):
	board = list(map(list, lines))
	check = set()
	Bi = range(len(board))
	Bj = range(len(board[0]))
	for index, i in enumerate(board):
		for jndex, j in enumerate(i):
			if j != '.':
				check.add((index, jndex))
	check.add((0, 1))
	check.add((1, len(board[0]) - 1))
	check.add((len(board) - 1, 1))
	check.add((len(board) - 1, len(board[0]) - 2))
	while check:
		ci, cj = check.pop()
		for di, dj in DIRECTIONS:
			xi, xj = ci + di, cj + dj
			if xi not in Bi or xj not in Bj:
				continue
			if board[xi][xj] != '.':
				continue
			conn_map = {}
			for yi, yj in DIRECTIONS:
				conn_map[(yi, yj)] = \
					is_connectable(board, xi, xj, xi + yi, xj + yj)
			c = Counter(conn_map.values())
			assert c[2] <= 2
			assert c[0] <= 2
			conn_dirs = set()
			if c[2] == 2:
				for k, v in conn_map.items():
					if v == 2:
						conn_dirs.add(k)
			elif c[0] == 2:
				for k, v in conn_map.items():
					if v != 0:
						conn_dirs.add(k)
			else:
				continue
			assert len(conn_dirs) == 2
			if conn_dirs == {(1, 0), (-1, 0)}:
				board[xi][xj] = '|'
			elif conn_dirs == {(0, 1), (0, -1)}:
				board[xi][xj] = '-'
			elif conn_dirs == {(1, 0), (0, 1)}:
				board[xi][xj] = 'F'
			elif conn_dirs == {(1, 0), (0, -1)}:
				board[xi][xj] = '7'
			elif conn_dirs == {(-1, 0), (0, 1)}:
				board[xi][xj] = 'L'
			elif conn_dirs == {(-1, 0), (0, -1)}:
				board[xi][xj] = 'J'
			#print(xi, xj, board[xi][xj])
			check.add((xi, xj))
	#print(*map(''.join, board), sep='\n')
	s = get_time(board)
	return s

def is_connectable_2(board, si, sj, di, dj):
	# Whether di connects to si ('.')
	# 2: always connects; 1: can connect; 0: never connects
	Bi = range(len(board))
	Bj = range(len(board[0]))
	assert si in Bi and sj in Bj
	#assert board[si][sj] == '.'
	if not (di in Bi and dj in Bj):
		return 0
	elif board[di][dj] == '.':
		return 1
	elif board[di][dj] == '#':
		return 0
	elif (si, sj) in get_neighbors(board, di, dj):
		return 2
	else:
		return 0

def get_connected(board, seed):
	Bi = range(len(board))
	Bj = range(len(board[0]))
	area = set()
	border = {seed}
	use_count = Counter()
	while border:
		xi, xj = border.pop()
		area.add((xi, xj))
		for di, dj in DIRECTIONS:
			yi, yj = xi + di, xj + dj
			if (yi, yj) in area:
				continue
			if (is_connectable_2(board, xi, xj, yi, yj) == 2 and
				is_connectable_2(board, yi, yj, xi, xj) == 2):
				border.add((yi, yj))
				use_count[(xi, xj)] += 1
				use_count[(yi, yj)] += 1
	ends = set()
	for i in area:
		if use_count[i] != 2:
			ends.add(i)
	return ends, area

class Lines:
	def __init__(self):
		# (peer, length)
		self.lines = {}
		# Can add record capability
	def add_line(self, a, b, length):
		assert a not in self.lines
		assert b not in self.lines
		self.lines[a] = (b, length)
		self.lines[b] = (a, length)
	def remove_line(self, a, b):
		assert self.lines[a][0] == b
		assert self.lines[b][0] == a
		del self.lines[a]
		if a != b:
			del self.lines[b]
	def add_trace(self, board, index, jndex):
		# Returns whether a cycle is formed
		a, b = get_neighbors(board, index, jndex)
		if a in self.lines:
			ra, la = self.lines[a]
			if b in self.lines:
				rb, lb = self.lines[b]
				if ra == b:
					assert rb == a
					assert la == lb
					return la + 1
				self.remove_line(a, ra)
				self.remove_line(b, rb)
				self.add_line(ra, rb, la + lb + 1)
			else:
				self.remove_line(a, ra)
				self.add_line(ra, (index, jndex), la + 1)
		else:
			if b in self.lines:
				rb, lb = self.lines[b]
				self.remove_line(b, rb)
				self.add_line((index, jndex), rb, lb + 1)
			else:
				self.add_line((index, jndex), (index, jndex), 1)
		return None
	def copy(self):
		ans = Lines()
		ans.lines = self.lines.copy()
		return ans

def solve_2(board, check, Bi, Bj, dots, ntrace, lines):
	# lines is caller-saved argument.
	changed = set()
	try:
		while check:
			ci, cj = check.pop()
			for di, dj in DIRECTIONS:
				xi, xj = ci + di, cj + dj
				if xi not in Bi or xj not in Bj:
					continue
				if board[xi][xj] != '.':
					continue
				conn_map = {}
				for yi, yj in DIRECTIONS:
					conn_map[(yi, yj)] = \
						is_connectable(board, xi, xj, xi + yi, xj + yj)
				c = Counter(conn_map.values())
				if not c[2] <= 2:
					raise RuntimeError
				if not c[0] <= 2:
					raise RuntimeError
				conn_dirs = set()
				if c[2] == 2:
					for k, v in conn_map.items():
						if v == 2:
							conn_dirs.add(k)
				elif c[0] == 2:
					for k, v in conn_map.items():
						if v != 0:
							conn_dirs.add(k)
				else:
					continue
				assert len(conn_dirs) == 2
				if conn_dirs == {(1, 0), (-1, 0)}:
					board[xi][xj] = '|'
				elif conn_dirs == {(0, 1), (0, -1)}:
					board[xi][xj] = '-'
				elif conn_dirs == {(1, 0), (0, 1)}:
					board[xi][xj] = 'F'
				elif conn_dirs == {(1, 0), (0, -1)}:
					board[xi][xj] = '7'
				elif conn_dirs == {(-1, 0), (0, 1)}:
					board[xi][xj] = 'L'
				elif conn_dirs == {(-1, 0), (0, -1)}:
					board[xi][xj] = 'J'
				else:
					assert 0
				#print(xi, xj, board[xi][xj])
				changed.add((xi, xj))
				check.add((xi, xj))
				cycle = lines.add_trace(board, xi, xj)
				if cycle is not None and cycle != ntrace:
					raise RuntimeError
	except RuntimeError:
		for i, j in changed:
			board[i][j] = '.'
		return False
	assert not changed.difference(dots)
	dots.difference_update(changed)
	if not dots:
		#print(*map(''.join, board), sep='\n', end='\n\n')
		if len(get_connected(board, (0, 0))[1]) == ntrace:
			return True
	else:
		# Start trying
		xi, xj = dots.pop()
		for trace in '|-F7LJ':
			board[xi][xj] = trace
			for di, dj in DIRECTIONS:
				c1 = is_connectable_2(board, xi, xj, xi + di, xj + dj)
				if (xi + di not in Bi) or (xj + dj not in Bj):
					c2 = 0
				else:
					c2 = is_connectable_2(board, xi + di, xj + dj, xi, xj)
				if {c1, c2} == {0, 2}:
					break
			else:
				new_lines = lines.copy()
				cycle = new_lines.add_trace(board, xi, xj)
				if cycle is None or cycle == ntrace:
					if solve_2(board, {(xi, xj)}, Bi, Bj, dots, ntrace,
							   new_lines):
						return True
			board[xi][xj] = '.'
		dots.add((xi, xj))
	dots.update(changed)
	for i, j in changed:
		board[i][j] = '.'
	return False

def part_2(lines):
	# Got hint from: https://www.reddit.com/r/adventofcode/s/dvUDSm3Tbh
	board = list(map(list, lines))
	check = set()
	Bi = range(len(board))
	Bj = range(len(board[0]))
	dots = set()
	ntrace = 0
	lines = Lines()
	for index, i in enumerate(board):
		for jndex, j in enumerate(i):
			if j != '.':
				check.add((index, jndex))
			else:
				dots.add((index, jndex))
			if j in '|-JLF7':
				assert lines.add_trace(board, index, jndex) is None
			if j != '#':
				ntrace += 1
	check.add((0, 1))
	check.add((1, len(board[0]) - 1))
	check.add((len(board) - 1, 1))
	check.add((len(board) - 1, len(board[0]) - 2))
	assert solve_2(board, check, Bi, Bj, dots, ntrace, lines)
	s = get_time(board)
	return s

if __name__ == '__main__':
	main()

