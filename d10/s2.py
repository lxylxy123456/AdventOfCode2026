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

def move(lines, robot_locations, di, dj):
	ans = []
	for ri, rj in robot_locations:
		si, sj = ri + di, rj + dj
		if lines[si][sj] != '#':
			ans.append((si, sj))
		else:
			ans.append((ri, rj))
	return tuple(ans)

def solve_robot_1(lines, robot_location):
	counts = {}
	cur = 0
	boundary = {(robot_location,)}
	while boundary:
		for i in boundary:
			assert i not in counts
			counts[i] = cur
			if lines[i[0][0]][i[0][1]] == 'S':
				#print(counts[i])
				return counts[i]
		cur += 1
		new_boundary = set()
		for i in boundary:
			for di, dj in [(0, -1), (-1, 0), (0, 1), (1, 0)]:
				new_i = move(lines, i, di, dj)
				if new_i not in counts:
					new_boundary.add(new_i)
		boundary = new_boundary
	assert 0

def solve_region_1(lines):
	robot_locations = []
	for index, i in enumerate(lines):
		for jndex, j in enumerate(i):
			if j == '@':
				robot_locations.append((index, jndex))
	ans = 0
	for i in robot_locations:
		ans += solve_robot_1(lines, i)
	return ans

def part_1(lines):
	s = 1
	regions = [[]]
	for i in lines:
		if not i:
			regions.append([])
		else:
			regions[-1].append(list(i))
	for lines in regions:
		s *= solve_region_1(lines)
	return s

def build_heuristics_2(lines, shelter_locations):
	heuristics = []
	for i in lines:
		heuristics.append([None] * len(i))
	for i, j in shelter_locations:
		heuristics[i][j] = 0
	check = deque(shelter_locations)
	while check:
		i, j = check.popleft()
		for di, dj in [(0, -1), (-1, 0), (0, 1), (1, 0)]:
			ni, nj = i + di, j + dj
			if lines[ni][nj] != '#':
				if heuristics[ni][nj] is None:
					heuristics[ni][nj] = heuristics[i][j] + 1
					check.append((ni, nj))
				else:
					assert heuristics[ni][nj] < heuristics[i][j]
	return heuristics

def solve_region_2(lines):
	# Find robots' start points and shelters.
	robot_locations = []
	shelter_locations = []
	for index, i in enumerate(lines):
		for jndex, j in enumerate(i):
			if j == '@':
				robot_locations.append((index, jndex))
			elif j == 'S':
				shelter_locations.append((index, jndex))
	robot_locations = tuple(robot_locations)
	shelter_locations = tuple(shelter_locations)
	# Build heuristics map.
	heuristics = build_heuristics_2(lines, shelter_locations)
	def get_h(rls):
		nonlocal heuristics
		return max(map(lambda x: heuristics[x[0]][x[1]], rls))
	counts = {}
	# A* search
	# heuristics, cur_length, robot_locations
	boundary = [(get_h(robot_locations), 0, tuple(robot_locations))]
	while boundary:
		h, length, rls = heapq.heappop(boundary)
		#print(h, length, counts.get(shelter_locations))
		if (shelter_locations in counts and
			length >= counts.get(shelter_locations)):
			break
		if rls in counts and counts[rls] <= length:
			continue
		counts[rls] = length
		for di, dj in [(0, -1), (-1, 0), (0, 1), (1, 0)]:
			new_i = move(lines, rls, di, dj)
			heapq.heappush(boundary,
						   (get_h(new_i) + length + 1, length + 1, new_i))
	return counts[shelter_locations]

def part_2(lines):
	# Got some hints from Reddit
	s = 1
	regions = [[]]
	for i in lines:
		if not i:
			regions.append([])
		else:
			regions[-1].append(list(i))
	for index, lines in enumerate(regions):
		s *= solve_region_2(lines)
	return s

if __name__ == '__main__':
	main()

