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

def get_neighbors_c(c, i, j):
	if c == '|':
		return {(i - 1, j), (i + 1, j)}
	elif c == '-':
		return {(i, j - 1), (i, j + 1)}
	elif c == 'F':
		return {(i + 1, j), (i, j + 1)}
	elif c == '7':
		return {(i + 1, j), (i, j - 1)}
	elif c == 'L':
		return {(i - 1, j), (i, j + 1)}
	elif c == 'J':
		return {(i - 1, j), (i, j - 1)}
	else:
		return None

def get_neighbors(board, i, j):
	return get_neighbors_c(board[i][j], i, j)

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

class Lines:
	def __init__(self):
		# (peer, length, self_extend, peer_extend)
		# When length == 1, self_extend and peer_extend are exchangable
		self.lines = {}
		# Can add record capability
	def add_line(self, a, b, length, ae, be):
		assert a not in self.lines
		assert b not in self.lines
		self.lines[a] = (b, length, ae, be)
		if a != b:
			self.lines[b] = (a, length, be, ae)
	def remove_line(self, a, b):
		assert self.lines[a][0] == b
		assert self.lines[b][0] == a
		del self.lines[a]
		if a != b:
			del self.lines[b]
	def get_lines(self, a, ij):
		ra, la, ae1, ae2 = self.lines[a]
		if ae1 != ij:
			assert ae2 == ij and la == 1
			ae1, ae2 = ae2, ae1
		assert ae1 == ij
		return ra, la, ae1, ae2
	def add_trace(self, board, index, jndex):
		# Returns whether a cycle is formed
		a, b = get_neighbors(board, index, jndex)
		if a in self.lines:
			ra, la, ae1, ae2 = self.get_lines(a, (index, jndex))
			if b in self.lines:
				rb, lb, be1, be2 = self.get_lines(b, (index, jndex))
				if ra == b:
					assert rb == a
					assert ae1 == ae2 == be1 == be2
					assert la == lb
					return la + 1
				self.remove_line(a, ra)
				self.remove_line(b, rb)
				self.add_line(ra, rb, la + lb + 1, ae2, be2)
			else:
				self.remove_line(a, ra)
				self.add_line(ra, (index, jndex), la + 1, ae2, b)
		else:
			if b in self.lines:
				rb, lb, be1, be2 = self.get_lines(b, (index, jndex))
				self.remove_line(b, rb)
				self.add_line((index, jndex), rb, lb + 1, a, be2)
			else:
				self.add_line((index, jndex), (index, jndex), 1, a, b)
		return None
	#def copy(self):
	#	ans = Lines()
	#	ans.lines = self.lines.copy()
	#	return ans

def solve_2(board, check, Bi, Bj, dots, ntrace, lines):
	while check:
		# Part-1 style repairing
		while check:
			ci, cj = check.pop()
			assert ci in Bi and cj in Bj
			assert board[ci][cj] == '.'
			remove = set()
			for di, dj in DIRECTIONS:
				ic = is_connectable(board, ci, cj, ci + di, cj + dj)
				for d in dots[(ci, cj)]:
					n = (ci + di, cj + dj) in get_neighbors_c(d, ci, cj)
					if (n == True and ic == 0) or (n == False and ic == 2):
						remove.add(d)
			dots[(ci, cj)].difference_update(remove)
			assert len(dots[(ci, cj)]) > 0
			if len(dots[(ci, cj)]) == 1:
				trace, = dots.pop((ci, cj))
				board[ci][cj] = trace
				cycle = lines.add_trace(board, ci, cj)
				assert cycle is None or cycle == ntrace
				for di, dj in DIRECTIONS:
					if (ci + di in Bi and cj + dj in Bj and
						board[ci + di][cj + dj] == '.'):
						check.add((ci + di, cj + dj))
		# Cut loops
		for (ci, cj), dot in dots.items():
			for di, dj in DIRECTIONS:
				si, sj = ci + di, cj + dj
				if is_connectable(board, ci, cj, si, sj) != 2:
					continue
				t, l, se, (tei, tej) = lines.get_lines((si, sj), (ci, cj))
				if (tei - ci, tej - cj) not in DIRECTIONS:
					continue
				remove = set()
				for d in dot:
					if (tei, tej) in get_neighbors_c(d, ci, cj):
						remove.add(d)
				if remove:
					dot.difference_update(remove)
					check.add((ci, cj))
	assert not dots
	return True
	breakpoint()

	while 0:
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
			else:
				assert 0
			#print(xi, xj, board[xi][xj])
			dots.remove((xi, xj))
			check.add((xi, xj))
			cycle = lines.add_trace(board, xi, xj)
			assert cycle is None or cycle == ntrace
	0/0
	if not dots:
		#print(*map(''.join, board), sep='\n', end='\n\n')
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
	# https://github.com/Fadi88/AoC/blob/master/2026/days/day09/solution.py
	board = list(map(list, lines))
	check = set()
	Bi = range(len(board))
	Bj = range(len(board[0]))
	dots = {}
	ntrace = 0
	lines = Lines()
	for index, i in enumerate(board):
		for jndex, j in enumerate(i):
			if j == '.':
				dots[(index, jndex)] = set('|-JLF7')
				check.add((index, jndex))
			if j in '|-JLF7':
				assert lines.add_trace(board, index, jndex) is None
			if j != '#':
				ntrace += 1
	assert solve_2(board, check, Bi, Bj, dots, ntrace, lines)
	s = get_time(board)
	return s

if __name__ == '__main__':
	main()

