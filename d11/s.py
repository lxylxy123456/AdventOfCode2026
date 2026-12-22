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

def ranges_lt(rs, op):
	# Filter rs by x < op
	ans = []
	for r in rs:
		if r.stop <= op:
			ans.append(r)
		elif r.start < op:
			ans.append(range(r.start, op))
	return ans

def ranges_gt(rs, op):
	# Filter rs by x > op
	ans = []
	for r in rs:
		if r.start > op:
			ans.append(r)
		elif r.stop > op + 1:
			ans.append(range(op + 1, r.stop))
	return ans

def ranges_combine(rs1, rs2):
	rs = sorted(rs1 + rs2, key=lambda x: (x.start, x.stop), reverse=True)
	r0 = rs.pop()
	ans = []
	while rs:
		r1 = rs.pop()
		assert r0.start <= r1.start
		if r0.stop >= r1.start:
			r0 = range(r0.start, max(r0.stop, r1.stop))
		else:
			ans.append(r0)
			r0 = r1
	ans.append(r0)
	return ans

def part_2(lines):
	# Got hint from Reddit, such as:
	#	https://www.reddit.com/r/adventofcode/s/kpLYmMMNMr
	#	https://www.reddit.com/r/adventofcode/s/ZBotD2a5Du
	domain = [range(2026, 2026 + 1)]
	for i in reversed(lines):
		exp = (r'acc = (acc|-?\d+) ([\+\-]) (acc|-?\d+)'
			   r'(?: if acc ([<>]) (-?\d+))?')
		op1, op2, op3, cond1, cond2 = re.fullmatch(exp, i).groups()

		new_domain0 = domain
		new_domain1 = []
		if op1 == 'acc':
			assert op2 == '+' and op3 != 'acc'
			op3 = int(op3)
			#inv_f = lambda x: x - op3
			for i in domain:
				new_domain1.append(range(i.start - op3, i.stop - op3))
		else:
			assert op2 == '-' and op3 == 'acc'
			op1 = int(op1)
			#inv_f = lambda x: op1 - x
			for i in reversed(domain):
				new_domain1.append(range(op1 - i.stop + 1, op1 - i.start + 1))

		if cond1 is not None:
			assert cond2 is not None
			cond2 = int(cond2)
			if cond1 == '<':
				#cond = lambda x: x < cond2
				new_domain1 = ranges_lt(new_domain1, cond2)
				new_domain0 = ranges_gt(new_domain0, cond2 - 1)
			elif cond1 == '>':
				#cond = lambda x: x > cond2
				new_domain1 = ranges_gt(new_domain1, cond2)
				new_domain0 = ranges_lt(new_domain0, cond2 + 1)
			else:
				assert 0
		else:
			assert cond2 is None
			#cond = lambda x: True
			new_domain1 = new_domain1
			new_domain0 = []

		domain = ranges_combine(new_domain0, new_domain1)
	#print(sorted(domain))
	return sum(map(len, domain))

if __name__ == '__main__':
	main()

