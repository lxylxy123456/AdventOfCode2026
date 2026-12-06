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

def part_1(lines):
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
	if 1:
		v1 = 4
		v2 = 9
	# Build grid
	L = round(math.sqrt(len(g.E)))
	assert len(g.E) == L**2
	grid = []
	for count1 in range(L):
		grid.append([])
		grid[-1].append(v1)
		if count1 < L - 1:
			next_v1, = g.get_edges(v1).difference({v2})
		else:
			next_v1 = None
		next_v2 = None
		for count2 in range(L - 1):
			grid[-1].append(v2)
			g.remove_edge(v1, v2)
			v1 = v2
			if count1 == L - 1:
				0/0
			if count2 < L - 2:
				if count2 == 0:
					next_v2 = sorted(g.get_edges(v2),
									 key=lambda x: len(g.get_edges(x)))[1]
				v2 = sorted(g.get_edges(v2),
							key=lambda x: len(g.get_edges(x)))[0]
			else:
				v2 = None
		v1 = next_v1
		v2 = next_v2
	s = 0
	return s

def part_2(lines):
	s = 0
	for i in lines:
		i
	return s

if __name__ == '__main__':
	main()

