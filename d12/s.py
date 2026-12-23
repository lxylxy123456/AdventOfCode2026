# Youtube: https://youtu.be/Bj32PjHXJT8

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

def vec_add(a, b):
	return (a[0] + b[0], a[1] + b[1])

def vec_valid(v, N):
	return v[0] in range(N) and v[1] in range(N)

def vec_neg(a):
	return (-a[0], -a[1])

ADJACENT = [(0, -1), (-1, 0), (1, 0), (0, 1)]	# l u d r

def build_mundane(m, N, Nh):
	#print(*m, sep='\n')
	ends = [(Nh, 0), (0, Nh), (N - 1, Nh), (Nh, N - 1)]	# l u d r
	ans = []
	for start in ends:
		assert m[start[0]][start[1]] == '.'
		dist = {}
		boundary = [(1, start)]
		while boundary:
			d, p = heapq.heappop(boundary)
			if p in dist:
				assert dist[p] <= d
				continue
			dist[p] = d
			for i in ADJACENT:
				q = vec_add(p, i)
				if vec_valid(q, N) and m[q[0]][q[1]] == '.':
					heapq.heappush(boundary, (d + 1, q))
		ans.append([])
		for i in ends:
			ans[-1].append(dist.get(i, float('inf')))
	return ans

def build_recursive(r, old_dist, N, Nh):
	#print(*r, sep='\n')
	# N=5, M=11
	#   0123456789a
	# 0  . . . . .
	# 1 .9.2.t.t.9.
	# 2  . . . . .
	# 3 .2.9.2.9.t.
	# 4  . . . . .
	# 5 .T.T.t.2.T.
	# 6  . . . . .
	# 7 .t.t.t.2.9.
	# 8  . . . . .
	# 9 .9.9.t.9.t.
	# a  . . . . .
	M = N * 2 + 1
	ends = [(N, 0), (0, N), (N * 2, N), (N, N * 2)]	# l u d r
	edges = []
	for i in range(1, N * 2 + 1, 2):
		edges.append((i, 0))
	for i in range(1, N * 2 + 1, 2):
		edges.append((0, i))
	for i in range(1, N * 2 + 1, 2):
		edges.append((N * 2, i))
	for i in range(1, N * 2 + 1, 2):
		edges.append((i, N * 2))

	ends_dists = {}
	for start in edges:
		dist = {}
		boundary = [(0, start)]
		while boundary:
			d, p = heapq.heappop(boundary)
			if p in dist:
				assert dist[p] <= d
				continue
			dist[p] = d
			if p[0] % 2 == 0:
				assert p[1] % 2 == 1
				firsts = [(-1, 0), (1, 0)]
			else:
				assert p[1] % 2 == 0
				firsts = [(0, -1), (0, 1)]
			for first in firsts:
				q = vec_add(p, first)
				for second in ADJACENT:
					if second == vec_neg(first):
						continue
					qq = vec_add(q, second)
					if not vec_valid(qq, M):
						continue
					fi = ADJACENT.index(vec_neg(first))
					si = ADJACENT.index(second)
					dd = old_dist[r[q[0]//2][q[1]//2]][fi][si]
					if dd != float('inf'):
						heapq.heappush(boundary, (d + dd, qq))
		for i in edges:
			if i == start:
				assert dist[i] == 0
			elif dist.get(i, float('inf')) != float('inf'):
				assert start in ends and i in ends
		if start in ends:
			for i in ends:
				ends_dists[start, i] = dist.get(i, float('inf'))

	ans = []
	for i in ends:
		ans.append([])
		for j in ends:
			ans[-1].append(ends_dists[i, j])
	return ans

def build_recursive_slow(r, old_dist, N, Nh):
	#print(*r, sep='\n')
	# N=5
	#   0123456789a
	# 0  . . . . .
	# 1 .9.2.t.t.9.
	# 2  . . . . .
	# 3 .2.9.2.9.t.
	# 4  . . . . .
	# 5 .T.T.t.2.T.
	# 6  . . . . .
	# 7 .t.t.t.2.9.
	# 8  . . . . .
	# 9 .9.9.t.9.t.
	# a  . . . . .
	points = []
	for i in range(N * 2 + 1):
		for j in range(N * 2 + 1):
			if (i % 2) != (j % 2):
				points.append((i, j))
	l = defaultdict(lambda: float('inf'))
	for i in points:
		l[i, i] = 0
	for i in range(N):
		for j in range(N):
			p = (i * 2 + 1, j * 2 + 1)
			for dx, ods in zip(ADJACENT, old_dist[r[i][j]]):
				for dy, od in zip(ADJACENT, ods):
					x = vec_add(p, dx)
					y = vec_add(p, dy)
					l[x, y] = min(l[x, y], od)
	for k in points:
		for i in points:
			for j in points:
				l[i, j] = min(l[i, j], l[i, k] + l[k, j])

	edges = []
	for i in range(1, N * 2 + 1, 2):
		edges.append((i, 0))
	for i in range(1, N * 2 + 1, 2):
		edges.append((0, i))
	for i in range(1, N * 2 + 1, 2):
		edges.append((N * 2, i))
	for i in range(1, N * 2 + 1, 2):
		edges.append((i, N * 2))

	ends = [(N, 0), (0, N), (N * 2, N), (N, N * 2)]	# l u d r
	for i in edges:
		for j in edges:
			if i == j:
				assert l[i, j] == 0
			elif l[i, j] != float('inf'):
				assert i in ends and j in ends
			#print('% 4s' % str(l[i, j]), end='')
		#print()

	ans = []
	for i in ends:
		ans.append([])
		for j in ends:
			ans[-1].append(l[i, j])
	return ans

def part_1(lines):
	lines.append('')
	lines = iter(lines)
	rooms = []
	while True:
		n, = re.fullmatch('Room "(.)":', next(lines)).groups()
		assert next(lines) == ''
		r = []
		while l := next(lines):
			r.append(l)
		m = []
		while l := next(lines):
			m.append(l)
		rooms.append((n, r, m))
		try:
			assert next(lines) == ''
		except StopIteration:
			break
	# Check dimensions
	N = len(rooms[0][1])
	for r in rooms:
		for i in r[1:]:
			assert len(i) == N
			for j in i:
				assert len(j) == N
	# Check mundane
	assert N % 2 == 1
	Nh = (N - 1) // 2
	for r in rooms:
		for i in range(N):
			if i == Nh:
				c = '.'
			else:
				c = '#'
			assert r[2][0][i] == c
			assert r[2][-1][i] == c
			assert r[2][i][0] == c
			assert r[2][i][-1] == c
	# Build dict for rooms
	recursive = {}
	mundane = {}
	for c, r, m in rooms:
		assert c not in recursive
		assert c not in mundane
		recursive[c] = r
		mundane[c] = m
	# Build mundane
	dist = {}
	for c, m in mundane.items():
		assert c not in dist
		dist[c] = build_mundane(m, N, Nh)
	# Recursion
	for _ in range(9):
		old_dist = dist
		dist = {}
		for c, r in recursive.items():
			assert c not in dist
			dist[c] = build_recursive(r, old_dist, N, Nh)
		#print(dist['T'][0][3] - 1)
	s = dist['T'][0][3] - 1
	return s

def part_2(lines):
	s = 0
	for i in lines:
		i
	return s

if __name__ == '__main__':
	main()

