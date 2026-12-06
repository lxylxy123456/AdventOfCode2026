# Youtube: https://youtu.be/nQoBDMOB__A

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

class Graph:
	E = defaultdict(set)
	def add_edge(self, s, d):
		assert d not in self.E[s]
		assert s not in self.E[d]
		self.E[d].add(s)
		self.E[s].add(d)
	def remove_edge(self, s, d):
		self.E[d].remove(s)
		self.E[s].remove(d)
	def get_edges(self, s):
		return self.E[s]

def common(lines):
	g = Graph()
	for i in lines:
		s, ds = i.split('-')
		for d in ds.split(','):
			g.add_edge(int(s), int(d))
	# Find a corner
	for k, v in g.E.items():
		if len(v) == 2:
			break
	else:
		assert(0)
	v1 = k
	v2 = next(iter(v))
	# Build grid
	L = round(math.sqrt(len(g.E)))
	assert len(g.E) == L**2
	grid = []
	# First line
	grid.append([])
	grid[-1].append(v1)
	for count2 in range(L - 1):
		grid[-1].append(v2)
		g.remove_edge(v1, v2)
		v1 = v2
		if count2 < L - 2:
			v2 = sorted(g.get_edges(v2),
						key=lambda x: len(g.get_edges(x)))[0]
		else:
			v2 = None
	# Rest lines
	for _ in range(1, L):
		grid.append([])
		for i in grid[-2]:
			v, = g.get_edges(i)
			grid[-1].append(v)
			g.remove_edge(i, v)
		for s, d in zip(grid[-1][1:], grid[-1][:-1]):
			g.remove_edge(s, d)
	# Check all edges are used
	for i in g.E.values():
		assert not i
	return grid, L

def part_1(lines):
	grid, L = common(lines)
	s = grid[L//2][L//2]
	return s

def transpose(grid, L):
	new_grid = []
	for i in range(L):
		new_grid.append([])
		for j in range(L):
			new_grid[-1].append(grid[j][i])
	return new_grid

def rotate(grid, L):
	new_grid = []
	for i in range(L):
		new_grid.append([])
		for j in range(L):
			new_grid[-1].append(grid[j][L - 1 - i])
	return new_grid

C1 = (47, 30)
C2 = (29, 59)
C3 = (56, 35)

def find_orientation(grid, L):
	for _ in range(2):
		for _ in range(4):
			for index, i in enumerate(grid):
				for jndex, j in enumerate(i):
					if j == 1:
						c1 = (index, jndex)
					if j == 2:
						c2 = (index, jndex)
					if j == 3:
						c3 = (index, jndex)
			if (c1[0] - c2[0] == C1[0] - C2[0] and
				c1[1] - c2[1] == C1[1] - C2[1] and
				c1[0] - c3[0] == C1[0] - C3[0] and
				c1[1] - c3[1] == C1[1] - C3[1]):
				return grid, c1
			grid = rotate(grid, L)
		grid = transpose(grid, L)

def part_2(lines):
	grid, L = common(lines)
	grid, c1 = find_orientation(grid, L)
	assert grid[c1[0]][c1[1]] == 1
	offset = (C1[0] - c1[0], C1[1] - c1[1])
	for index, i in enumerate(grid):
		for jndex, j in enumerate(i):
			if j == 2026:
				return '%d,%d' % (offset[0] + index, offset[1] + jndex)

if __name__ == '__main__':
	main()

