from collections import defaultdict

if __name__ == "__main__":
	with open("input.txt", "r") as fd:
		input = [int(x.strip()) for x in fd.readlines() if x.strip()]
	
	ids = defaultdict(int)

	for x in input:
		ids[x] += 1

	s = sorted(ids.items(), key=lambda item: item[1])
	
	# Part 1 answer
	print(s[-3:], s[-3][0]*s[-2][0]*s[-1][0])
	
	# Part 2 answer
	print(s[:3], s[0][0]*s[1][0]*s[2][0])


