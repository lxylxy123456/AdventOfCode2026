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

def avg(x, y):
	xy = x + y
	assert xy % 2 == 0
	return xy // 2

def part_1(lines):
	s = 0
	# target: ({dependencies}, offset)
	rules = {}
	for i in lines:
		if m := re.fullmatch(r'(\w+) is at (-?\d+),(-?\d+)', i):
			a, b, c = m.groups()
			rules[a] = (set(), (int(b), int(c)))
		elif m := re.fullmatch(r'(\w+) is ([\+\-]\d+),([\+\-]\d+) from (\w+)',
							   i):
			a, b, c, d = m.groups()
			rules[a] = ({d}, (int(b), int(c)))
		elif m := re.fullmatch(r'(\w+) is between (\w+) and (\w+)', i):
			a, b, c = m.groups()
			rules[a] = ({b, c}, None)
		else:
			assert 0
	# Compute dependencies
	location = {}
	ready = set()
	depended = defaultdict(set)
	for t, (ds, o) in rules.items():
		if not ds:
			ready.add(t)
		else:
			for d in ds:
				depended[d].add(t)
	# Compute all
	while ready:
		t = ready.pop()
		ds, o = rules[t]
		ls = list(map(location.__getitem__, ds))
		if len(ds) == 0:
			location[t] = o
		elif len(ds) == 1:
			l, = ls
			location[t] = (l[0] + o[0], l[1] + o[1])
		elif len(ds) == 2:
			location[t] = (avg(ls[0][0], ls[1][0]), avg(ls[0][1], ls[1][1]))
		else:
			assert 0
		for i in depended[t]:
			for j in rules[i][0]:
				if j not in location:
					break
			else:
				ready.add(i)
	s = '%d,%d' % location['SHOVEL']
	return s

def part_2(lines):
	s = 0
	for i in lines:
		i
	return s

if __name__ == '__main__':
	main()

