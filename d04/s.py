# Youtube: https://youtu.be/zO00uVA7UOM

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

def solve_1(line):
	for ans in range(1, len(line) + 1):
		c = []
		for _ in range(ans):
			c.append(set())
		for index, i in enumerate(line):
			c[index % ans].add(i)
		for i in c:
			if '?' in i:
				i.remove('?')
			if len(i) > 1:
				break
		else:
			return ans
	assert 0

def part_1(lines):
	s = 0
	for i in lines:
		s += solve_1(i)
	return s

def part_2(lines):
	s = 0
	s = solve_1(''.join(lines))
	return s

if __name__ == '__main__':
	main()

