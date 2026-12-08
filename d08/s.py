# Youtube: https://youtu.be/A60hPMOzOlM

import argparse, math, sys, re, functools, operator, itertools, heapq, bisect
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
	matched = re.fullmatch(
		r'Seed: (\w+)\nPassword start: (\d+)\nPassword length: (\d+)',
		'\n'.join(lines)
	)
	s, ps, pl = matched.groups()
	ps = int(ps)
	pl = int(pl)
	# Extend
	step = 0
	while len(s) < ps + pl:
		step += 1
		s += ''.join(reversed(s[step-1:step-1+step]))
		#print(s)
	# Read
	s = s[ps - 1: ps - 1 + pl]
	return s

def read_2(data, seed, index):
	while True:
		b = bisect.bisect_right(data, (index, 1))
		if b == 0:
			assert index in range(len(seed))
			return seed[index]
		x, _, l, y = data[b - 1]
		assert x <= index < x + l
		#return read_2(data, seed, y + l - 1 - (index - x))
		index = y + l - 1 - (index - x)

def part_2(lines):
	s = 0
	matched = re.fullmatch(
		r'Seed: (\w+)\nPassword start: (\d+)\nPassword length: (\d+)',
		'\n'.join(lines)
	)
	seed, ps, pl = matched.groups()
	ps = int(ps) + 100000000000000
	pl = int(pl)
	# Extend
	# (x, _, l, y): s[x: x+l] == s[y+l: y: -l]
	data = []
	ls = len(seed)
	step = 0
	while ls < ps + pl:
		step += 1
		x = ls
		l = step
		y = step - 1
		data.append((x, 0, l, y))
		ls += l
		if step % 100000 == 0:
			print(step, data[-1])
	print(len(data))
	# Read
	s = []
	for i in range(ps - 1, ps - 1 + pl):
		s.append(read_2(data, seed, i))
	return ''.join(s)

if __name__ == '__main__':
	main()

