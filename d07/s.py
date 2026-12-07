# Youtube: https://youtu.be/wXX9iANKgks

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

def avg2(x, y):
	xy = x + y
	return xy / 2

def part_2_old(lines):
	s = 0
	# target: (code, [dependencies], offset)
	# code: 'at', 'rel', 'x2', 'h'
	rules = defaultdict(list)
	for i in lines:
		if m := re.fullmatch(r'(\w+) is at (-?\d+),(-?\d+)', i):
			a, b, c = m.groups()
			rules[a].append(('at', set(), (int(b), int(c))))
		elif m := re.fullmatch(r'(\w+) is ([\+\-]\d+),([\+\-]\d+) from (\w+)',
							   i):
			a, b, c, d = m.groups()
			rules[a].append(('rel', [d], (int(b), int(c))))
			rules[d].append(('rel', [a], (-int(b), -int(c))))
		elif m := re.fullmatch(r'(\w+) is between (\w+) and (\w+)', i):
			a, b, c = m.groups()
			rules[a].append(('h', [b, c], None))
			rules[b].append(('x2', [c, a], None))
			rules[c].append(('x2', [b, a], None))
		else:
			assert 0
	# Compute dependencies
	location = {}
	ready = set()
	depended = defaultdict(set)
	for t, r in rules.items():
		for c, ds, o in r:
			if not ds:
				ready.add(t)
			else:
				for d in ds:
					depended[d].add(t)
	# Compute all
	while ready:
		t = ready.pop()
		for r in rules[t]:
			c, ds, o = r
			try:
				ls = list(map(location.__getitem__, ds))
			except KeyError:
				continue
			if c == 'at':
				location[t] = o
			elif c == 'rel':
				l, = ls
				location[t] = (l[0] + o[0], l[1] + o[1])
			elif c == 'x2':
				location[t] = (ls[1][0] * 2 - ls[0][0], ls[1][1] * 2 - ls[0][1])
			elif c == 'h':
				location[t] = (avg2(ls[0][0], ls[1][0]), avg2(ls[0][1], ls[1][1]))
			else:
				assert 0
			break
		else:
			assert 0
		for i in depended[t]:
			if i in location:
				continue
			for r in rules[i]:
				for j in r[1]:
					if j not in location:
						break
				else:
					ready.add(i)
					break
	if 'remove rules':
		for k, r in rules.items():
			r_new = []
			for c, ds, o in r:
				if k in location and all(map(lambda x: x in location, ds)):
					pass
				else:
					r_new.append((c, ds, o))
			rules[k] = r_new
	if 1:
		v = set()
		e = set()
		for k, r in rules.items():
			for c, ds, o in r:
				if not ds:
					ds = {'KNOWN'}
				for d in ds:
					e.add(tuple(sorted([k, d])))
					v.add(k)
					v.add(d)
		print('graph {')
		for i, j in e:
			print('\t%s -- %s' % (i, j))
		print('\tKNOWN [color=red]')
		print('\tX [color=red]')
		for i in location:
			if i in v:
				print('\t%s [color=green]' % i)
		print('}')
	return ''
#	print(len(location))
#	print(len(rules))
#	print(location['X'])

def part_2(lines):
	eqs_x = []
	eqs_y = []
	vs_x = set()
	vs_y = set()
	for i in lines:
		if m := re.fullmatch(r'(\w+) is at (-?\d+),(-?\d+)', i):
			a, b, c = m.groups()
			eqs_x.append('%s_x = %s' % (a, b))
			eqs_y.append('%s_y = %s' % (a, c))
			vs_x.add('%s_x' % a)
			vs_y.add('%s_y' % a)
		elif m := re.fullmatch(r'(\w+) is ([\+\-]\d+),([\+\-]\d+) from (\w+)',
							   i):
			a, b, c, d = m.groups()
			eqs_x.append('%s_x = %s_x + (%s)' % (a, d, b))
			eqs_y.append('%s_y = %s_y + (%s)' % (a, d, c))
			vs_x.add('%s_x' % a)
			vs_y.add('%s_y' % a)
			vs_x.add('%s_x' % d)
			vs_y.add('%s_y' % d)
		elif m := re.fullmatch(r'(\w+) is between (\w+) and (\w+)', i):
			a, b, c = m.groups()
			eqs_x.append('%s_x * 2 = %s_x + %s_x' % (a, b, c))
			eqs_y.append('%s_y * 2 = %s_y + %s_y' % (a, b, c))
			vs_x.add('%s_x' % a)
			vs_y.add('%s_y' % a)
			vs_x.add('%s_x' % b)
			vs_y.add('%s_y' % b)
			vs_x.add('%s_x' % c)
			vs_y.add('%s_y' % c)
		else:
			assert 0
	if 0:
		# Can solve quickly using fast_linsolve (needs "load(affine)$").
		print('solve([%s], [%s]);' % (', '.join(eqs_x), ', '.join(vs_x)))
		print('solve([%s], [%s]);' % (', '.join(eqs_y), ', '.join(vs_y)))
		print(len(eqs_x))
		print(len(vs_x))
		print(len(eqs_y))
		print(len(vs_y))
	# Ask Maxima to solve ...
	return '15699,13150'

if __name__ == '__main__':
	main()

