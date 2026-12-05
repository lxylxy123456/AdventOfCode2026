# Youtube: https://youtu.be/jUbtnecAdpU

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
	line, = lines
	fs = []
	for i in line.split():
		if i == '[oct]':
			fs.append((lambda x: int(oct(x)[2:]), ))
		elif i == '[bksp]':
			fs.append((lambda x: int(str(x)[:-1] or '0'), ))
		elif m := re.fullmatch(r'\[(\d)\]', i):
			a = m.group(1)
			fs.append((lambda x, y: int(str(x) + y), a))
		elif m := re.fullmatch(r'\[\*(\d)\]', i):
			a = int(m.group(1))
			fs.append((lambda x, y: x * y, a))
		elif m := re.fullmatch(r'\[/(\d)\]', i):
			a = int(m.group(1))
			fs.append((lambda x, y: x // y, a))
		elif m := re.fullmatch(r'\[(\d)\-\>(\d)\]', i):
			a, b = m.groups()
			fs.append((lambda x, y, z: int(str(x).replace(y, z)), a, b))
		else:
			assert(0)
	ans = {0}
	cur = {0}
	for _ in range(3):
		nxt = set()
		for i in cur:
			for jf, *ja in fs:
				nxt.add(jf(i, *ja))
		ans.update(nxt)
		cur = nxt
	s = sum(ans)
	return s

def part_2(lines):
	s = 0
	line, = lines
	fs = []
	for i in line.split():
		if i == '[oct]':
			fs.append((lambda x: int(oct(x)[2:]), ))
		elif i == '[bksp]':
			fs.append((lambda x: int(str(x)[:-1] or '0'), ))
		elif m := re.fullmatch(r'\[(\d)\]', i):
			a = m.group(1)
			fs.append((lambda x, y: int(str(x) + y), a))
		elif m := re.fullmatch(r'\[\*(\d)\]', i):
			a = int(m.group(1))
			fs.append((lambda x, y: x * y, a))
		elif m := re.fullmatch(r'\[/(\d)\]', i):
			a = int(m.group(1))
			fs.append((lambda x, y: x // y, a))
		elif m := re.fullmatch(r'\[(\d)\-\>(\d)\]', i):
			a, b = m.groups()
			fs.append((lambda x, y, z: int(str(x).replace(y, z)), a, b))
		else:
			assert(0)
	ans = set()
	frontier = {0}
	while frontier:
		i = frontier.pop()
		ans.add(i)
		for jf, *ja in fs:
			n = jf(i, *ja)
			if len(str(n)) < 5 and n not in ans:
				frontier.add(n)
	s = sum(ans)
	return s

if __name__ == '__main__':
	main()

