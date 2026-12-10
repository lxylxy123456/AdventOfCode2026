import argparse, math, sys, re, functools, operator, itertools, heapq, getch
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

def part_1(lines):
	return 0

def read_command():
	while True:
		c = getch.getch()
		if c == 'z':
			return 'Z'
		elif c == '\x1b':
			if c := getch.getch() != '[':
				print('Unknown command 1', repr(c))
				continue
			c = getch.getch()
			if c == 'A':
				return 'U'
			elif c == 'B':
				return 'D'
			elif c == 'C':
				return 'R'
			elif c == 'D':
				return 'L'
			else:
				print('Unknown command 2', repr(c))
				continue
		else:
			print('Unknown command 3', repr(c))

def interact(lines):
	robot_locations = []
	for index, i in enumerate(lines):
		for jndex, j in enumerate(i):
			if j == '@':
				robot_locations.append((index, jndex))
	history = [(robot_locations, '')]
	while True:
		rls, cmds = history[-1]
		for index, i in enumerate(lines):
			for jndex, j in enumerate(i):
				if (index, jndex) in rls:
					print('\033[41m@\033[0m', end='')
				else:
					print(j.replace('@', '.'), end='')
			print()
		print(repr(cmds), len(cmds))
		print()
		cmd = read_command()
		if cmd == 'Z':
			if len(history) > 1:
				history.pop()
			continue
		if cmd == 'U':
			di, dj = (-1, 0)
		elif cmd == 'D':
			di, dj = (1, 0)
		elif cmd == 'L':
			di, dj = (0, -1)
		elif cmd == 'R':
			di, dj = (0, 1)
		new_rls = move(lines, rls, di, dj)
		history.append((new_rls, cmds + cmd))

def part_2(lines):
	s = 1
	regions = [[]]
	for i in lines:
		if not i:
			regions.append([])
		else:
			regions[-1].append(list(i))
	lines, = regions
	interact(lines)
	return s

if __name__ == '__main__':
	main()

