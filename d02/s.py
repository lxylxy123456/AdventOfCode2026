# Youtube: https://youtu.be/U8cTISnWx00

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

def wps():
	while True:
		for i in 'roygbv':
			yield i

def part_1(lines):
	s = 0
	w = wps()
	l, = lines
	next(w)
	for i in l:
		while True:
			s += 1
			if next(w) == i:
				break
	return s

def part_2(lines):
	s = 0
	l, = lines
	ll = ''.join(sorted(l, key='rvbgyo'.index))
	return part_1([ll])

if __name__ == '__main__':
	main()

