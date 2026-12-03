# Youtube: https://youtu.be/l8tzZDhTc5g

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

def part_1(lines):
	s = 0
	L = len(lines)
	assert L == len(lines[0])
	for index, i in enumerate(lines):
		for jndex, j in enumerate(i):
			if j != '#':
				continue
			for k in range(1, min(L - index, L - jndex)):
				if lines[index][jndex + k] != '#':
					continue
				if lines[index + k][jndex] != '#':
					continue
				if lines[index + k][jndex + k] != '#':
					continue
				s += 1
	return s

def part_2(lines):
	s = 0
	L = len(lines)
	assert L == len(lines[0])
	def get(x, y):
		if x not in range(L) or y not in range(L):
			raise IndexError
		return lines[x][y]
	for index, i in enumerate(lines):
		for jndex, j in enumerate(i):
			if j != '#':
				continue
			for k in range(1, min(L - index, L - jndex)):
				for l in range(0, L - index):
					try:
						if get(index + l, jndex + k) != '#':
							continue
						if get(index + k + l, jndex + k - l) != '#':
							continue
						if get(index + k, jndex - l) != '#':
							continue
						s += 1
					except IndexError:
						continue
	return s

if __name__ == '__main__':
	main()

