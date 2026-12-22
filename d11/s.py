# Youtube: https://youtu.be/l0mVjHzSQo8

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
	acc = 2026
	for i in lines:
		exp = (r'acc = (acc|-?\d+) ([\+\-]) (acc|-?\d+)'
			   r'(?: if acc ([<>]) (-?\d+))?')
		op1, op2, op3, cond1, cond2 = re.fullmatch(exp, i).groups()
		if cond1 is not None:
			assert cond2 is not None
			if cond1 == '<':
				if not acc < int(cond2):
					continue
			elif cond1 == '>':
				if not acc > int(cond2):
					continue
			else:
				assert 0
		else:
			assert cond2 is None
		if op1 == 'acc':
			op1 = acc
		else:
			op1 = int(op1)
		if op3 == 'acc':
			op3 = acc
		else:
			op3 = int(op3)
		if op2 == '+':
			acc = op1 + op3
		elif op2 == '-':
			acc = op1 - op3
		else:
			assert 0
	return acc

def part_2(lines):
	domain = {2026}
	for i in reversed(lines):
		exp = (r'acc = (acc|-?\d+) ([\+\-]) (acc|-?\d+)'
			   r'(?: if acc ([<>]) (-?\d+))?')
		op1, op2, op3, cond1, cond2 = re.fullmatch(exp, i).groups()
		new_domain = set()
		if cond1 is not None:
			assert cond2 is not None
			cond2 = int(cond2)
			if cond1 == '<':
				cond = lambda x: x < cond2
			elif cond1 == '>':
				cond = lambda x: x > cond2
			else:
				assert 0
		else:
			assert cond2 is None
			cond = lambda x: True
		new_domain.update(itertools.filterfalse(cond, domain))

		if op1 == 'acc':
			assert op2 == '+' and op3 != 'acc'
			op3 = int(op3)
			inv_f = lambda x: x - op3
		else:
			assert op2 == '-' and op3 == 'acc'
			op1 = int(op1)
			inv_f = lambda x: op1 - x
		new_domain.update(filter(cond, map(inv_f, domain)))
		domain = new_domain
		#print(len(domain), min(domain), max(domain))
	#print(sorted(domain))
	return len(domain)

if __name__ == '__main__':
	main()

